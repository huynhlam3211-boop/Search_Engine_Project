# 2. Indexing pipeline

Goal: trace a saved document into term keys, sorted postings, frequencies, positional arrays, and the persisted index.

These lessons follow actual source declarations and call paths. Examples are source/test-derived walkthroughs, not live-crawl or benchmark claims. Follow each linked method in source; supporting data structures are explained within its pipeline.

## 2. Follow one document into the index

Start at [IndexBuilder.build](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:93>). It copies the input list, sorts by existing `docId`, then **reassigns** contiguous IDs `0..N-1`. IDs belong to this index generation rather than being permanent identities of web pages. Sorting and reassignment avoid duplicate/nonmonotonic IDs supplied by corpus files.

For fewer than 2,000 documents, `build` calls `InvertedIndex.addDocument` sequentially. For larger corpora, [IndexBuilder.buildInBatches](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:119>) divides the sorted list into batches of 512. It tokenizes each batch with `parallelStream().map(...).toList()` and inserts the results sequentially in encounter order. Parallelism accelerates independent text work; sequential insertion preserves the posting invariant. Temporary token lists exist for one batch rather than the whole corpus.

[InvertedIndex.indexableText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:98>) concatenates **title + meta-description + body**, separated by spaces. Therefore document length and occurrence positions describe that combined token stream. A title occurrence contributes to term frequency before the title decorator applies its separate boost. Metadata/body boundaries are not recorded as separate fields in the positional index, so phrase checking follows combined normalized positions.

[InvertedIndex.addDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:115>) performs these steps:

1. Reject a document whose ID is not strictly larger than `lastDocId`.
2. Compress the body through [CompressedText.compress](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedText.java:54>) and save the byte array separately.
3. Store `doc.withoutBodyText()` in the document map; this avoids retaining a second full body string there.
4. Record token count and increment `totalTokens`.
5. Group each token's positions by its accented key and, when different, its accentless key.
6. Convert temporary boxed position lists into primitive `int[]` arrays.
7. Append one `Posting(docId, frequency, positions)` to each affected term list.

The method receives either raw text through its one-argument overload or precomputed tokens through its two-argument overload. Both enforce ID ordering. Grouping positions before creating postings prevents several postings for the same `(term, docId)` pair.

### The index data structures

| Field/type | Meaning | Why it exists |
|---|---|---|
| `Map<String,List<Posting>> index` | Vocabulary key to ordered occurrences by document | Direct retrieval of matching documents |
| `Posting` | `docId`, `termFrequency`, `int[] positions` | Frequency scoring and phrase checks |
| `Map<Integer,WebDocument> documents` | Metadata without body text | Titles, URLs, outlinks and timestamps |
| `Map<Integer,Integer> docLength` | Number of retained tokens | Length normalization |
| `Map<Integer,byte[]> bodyTexts` | Compressed UTF-8 bodies | Lazy snippet generation |
| `TermDictionary` | Index-local canonical term strings | Reuses equal vocabulary strings |
| `long totalTokens` | Running corpus token total | Constant-time average length |

`LinkedHashMap` supplies expected constant-time key lookup and deterministic insertion traversal. The arrays in postings matter: occurrence positions consume space proportional to occurrences, even when the number of term/document pairs is small. The body byte arrays also consume memory. A correct model is `O(V + N + P + Z + Bc + metadata)`, where `V` is stored vocabulary size including aliases, `N` documents, `P` posting objects, `Z` stored positions including aliases, and `Bc` compressed body bytes. It is incomplete to count only `P`.

[InvertedIndex.getPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:162>) and `getDocumentFrequency` are expected `O(1)` lookups. [InvertedIndex.getTermFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:182>) and [InvertedIndex.getPositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:202>) use [InvertedIndex.binarySearchPosting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:228>) over a sorted list, costing `O(log(df(t)+1))`. Returned occurrence arrays are internal read-only-by-contract data, not copies. `getAverageDocLength` computes `totalTokens / numberOfDocuments` without scanning the corpus.

For document text containing `L` characters and `T` emitted tokens, normalization and compression must process the text as well as tokens. Treat adding a document as expected linear work in text/token/position size under fixed dictionary word-length bounds and ordinary hash behavior. Building all documents additionally includes `O(N log N)` sorting and a temporary `O(N)` list copy. Compression and JVM scheduling have real constants that Big-O does not predict.

## 3. Learn the tokenizer before interpreting search behavior

The main entry is [VietnameseTokenizer.tokenize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:234>). Its helper `splitIntoSyllables` converts to NFC Unicode, lowercases in Vietnamese locale, replaces punctuation with spaces, normalizes whitespace and splits syllables. NFC ensures visually identical accent encodings share the same keys.

The tokenizer delegates segmentation to [MaxWeightSegmenter.segment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:92>), removes single-syllable stopwords, joins compound syllables with underscores, and creates `Token(term, noDiacriticTerm, position)`. Position increments **only for retained tokens**. Consequently quoted phrase matching means consecutive normalized retained tokens, not byte-exact or punctuation-exact original text. Removed stopwords do not leave position gaps. Compounds are never removed merely because each component is a stopword.

[VietnameseTokenizer.stripDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:177>) explicitly replaces `đ/Đ`, uses NFD decomposition, and removes combining marks. The index stores both forms. This supports accentless lookup without forcing an accented query to use loose matching. Actual segmentation still matters: if two inputs segment into different compound boundaries, aliasing by itself cannot guarantee a match.

### From beginner loops to dynamic programming

A greedy segmenter commits to the longest dictionary word at the current position. The actual implementation compares complete segmentation scores. In [MaxWeightSegmenter.segment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:92>), `best[i]` means the best score for the first `i` syllables and `trace[i]` records its predecessor.

```text
best[0] = 0
for i = 0..n-1:
    allow one unknown syllable from i to i+1
    walk dictionary trie for lengths 1..MAX_SYLLABLES
    for each dictionary word ending at j:
        best[j] = max(best[j], best[i] + wordWeight)
reconstruct boundaries by following trace backward
```

This is a longest-path problem on an acyclic graph whose vertices are text positions. Every edge goes forward, so position order is already a topological order. [MaxWeightSegmenter.relax](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:136>) changes a predecessor only on a strictly greater score; ties keep the earlier selected path. [MaxWeightSegmenter.traceBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:144>) first counts boundaries and then allocates/fills the exact output array.

The real test `resolvesAmbiguityThatGreedyLongestMatchingGetsWrong` in [MaxWeightSegmenterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:1>) constructs these weights:

| Segmentation of `nhà hàng xóm` | Score |
|---|---:|
| `nhà_hàng` + `xóm` | 9.59 + 3.46 = 13.05 |
| `nhà` + `hàng_xóm` | 3.69 + 9.44 = 13.13 |

The DP chooses the second path. These are explicit test weights rather than frequencies inferred by this analysis. The same test file includes unknown syllables, maximum four-syllable merging and a real-dictionary check.

[VietnameseWordDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:64>) loads `vietnamese-words.txt` with frequencies and `vietnamese-bigrams.txt` with a fixed curated frequency. `weightOf` computes:

```text
spaceCount = syllables - 1
weight = log2(frequency + 3)^param[2*spaceCount]
         * syllables^param[2*spaceCount + 1]
```

Dictionary counts mentioned in older comments describe different historical versions. Inspect the resource and `name()`/count accessors for the current loaded content. The dictionary trie is shared via the lazy `DictionaryHolder`; DP work arrays remain local to each call.

[SyllableTrie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:63>) maps syllables to integer IDs and stores `(node, syllableId)` transitions in an open-addressed hash table with primitive arrays. This differs from the character trie used for suggestions. It avoids constructing every possible compound string merely to test dictionary membership. With maximum segment length `M=4`, segmentation takes expected `O(nM)` transition work and `O(n)` working arrays, plus text-character processing. Shared dictionary storage is additional persistent space. Open-addressing lookup is expected constant time under ordinary load/hash assumptions, not a worst-case constant-time theorem.

## 4. Understand persistence separately from live memory

[IndexPersistence.save](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:51>) serializes `index.exportData()` with Jackson. [InvertedIndex.exportData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:377>) converts each live posting list to [CompressedPostings.of](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:87>). The runtime posting lists remain normal `List<Posting>` objects; this is not an on-disk lazy posting engine.

For postings with document IDs `[3, 10, 12]` and position counts `[2,1,3]`, the encoded representation contains:

```text
doc IDs before delta:       [3,10,12]
doc-ID deltas:              [3,7,2]
cumulative position offsets:[0,2,3,6]
```

Each posting's positions reset their delta base, because positions restart for each document. [VByteCodec.encodeSorted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:66>) encodes nonnegative deltas using variable bytes; [VByteCodec.encodeSegments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:126>) resets that base per position segment. Frequencies are omitted because `tf == positions.length`; `CompressedPostings.of` validates this invariant. [CompressedPostings.toPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:127>) reconstructs frequencies by adjacent offset differences and restores primitive position arrays. Encode/decode work is linear in posting count plus position count, with a bounded number of bytes per Java integer.

[IndexPersistence.load](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:74>) reads version 3 data, checks the stored tokenizer `name()` against the current tokenizer, and imports it. [InvertedIndex.importData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:388>) fully decodes all posting lists and calls `recomputeDerivedState`. That recomputes `totalTokens` and `lastDocId`; otherwise BM25 average length would be wrong after loading. Bodies stay compressed until `getBodyText` is called.

The fingerprint is a descriptive name with dictionary counts, not a cryptographic content hash. Equal-size dictionary edits can evade this comparison. This is a practical boundary of the current implementation, not an invented validation mechanism. Old data with no fingerprint emits a warning; a mismatching nonnull fingerprint throws an IOException so facade fallback can rebuild from corpus data. Raw crawl JSON is the durable document source; the saved search index is derived cache data.


## Practice: beginner to advanced

1. Draw the index maps for two documents using the explicit Posting examples in source.
2. Trace both InvertedIndex.addDocument overloads and explain increasing IDs.
3. Fill MaxWeightSegmenter best/trace arrays for a test-supplied dictionary.
4. Distinguish term frequency, document frequency, document length, and positional alias memory.
5. Trace CompressedPostings.of → VByteCodec → toPostings; distinguish disk encoding from live query storage.
6. Derive build time including sorting, text normalization, compression, and bounded parallel batches. Read InvertedIndexTest, MaxWeightSegmenterTest and CompressedPostingsTest as executable specifications.
