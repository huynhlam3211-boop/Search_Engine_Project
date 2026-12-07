# Indexing, query processing and ranking: source-code lessons

Read this chapter after the crawling/backend chapter. The end-to-end goal is to turn saved `WebDocument` objects into a small, ordered list of useful search results. Follow a single document first, a single query second, and the optimizations third. Links below point to actual declarations in this checkout. Examples are source/test-derived walkthroughs; they are not claims of a newly executed benchmark or a measured production result.

## 1. Start with the three different questions

An index answers **which documents contain a term?** A query evaluator answers **which documents satisfy the constraints?** A scorer answers **how useful is each candidate?** These responsibilities appear in different files. [InvertedIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:45>) owns stored search information, [CandidateResolver.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:90>) computes candidate IDs, and [ResultRanker.rank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:88>) selects and formats the highest scores. The facade coordinates them rather than implementing their algorithms.

```mermaid
flowchart LR
    D[WebDocument objects] --> B[IndexBuilder.build]
    B --> I[InvertedIndex]
    Q[Raw query] --> P[QueryParser.parse]
    P --> C[CandidateResolver.resolve]
    I --> C
    C --> R[ResultRanker.rank]
    I --> R
    F[ScorerFactory.create] --> R
    R --> H[MinHeap.topK]
    H --> S[SnippetBuilder.build]
    S --> A[SearchResponse page]
```

The index and query layers communicate through [SearchIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:42>), an interface whose sorted-posting invariant is essential. Relevance implementations communicate through [RelevanceScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:30>), whose `prepare` method returns a query-bound `DocumentScorer`. An interface is a promise about available operations; an implementation supplies their concrete behavior. Here those boundaries make it possible for evaluation code to reuse the real retrieval pipeline while swapping scoring strategies.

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

## 5. Trace a query from REST to candidates

The controller delegates to [SearchEngineFacade.search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:264>). The facade trims the query, takes local references to the current cache/index/scorer/PageRank map, and builds a lowercase query plus page/size cache key. On a cache hit it returns the saved response. On a miss:

1. [QueryParser.parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:79>) extracts syntax and tokenizes it.
2. [CandidateResolver.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:90>) builds query term frequencies and the AST.
3. `QueryNode.evaluate` retrieves sorted document IDs.
4. Domain and candidate-count filters run in sequence.
5. If empty, eligible implicit-AND terms may be relaxed.
6. The original positive scoring term map accompanies the final candidate IDs.

Local references avoid rereading replaced fields later in the same request. They do **not** form an atomic transaction across all separate volatile fields: a reindex can interleave while references are being captured. Treat the source's snapshot comments as intent with this concurrency boundary.

### Actual syntax, without inventing a general parser

[QueryParser.parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:79>) extracts quoted strings first so phrase words are not counted again as ordinary words. It then scans remaining whitespace words for `site:`, an uppercase exact `OR` keyword, and leading minus. Ordinary positive words are rejoined and tokenized together to preserve compound context. Each phrase is tokenized separately.

The implementation is a focused scanner, not a conventional full Boolean grammar. It does not implement grouping parentheses or arbitrary operator precedence. `OR` connects adjacent whitespace words before segmentation. For multiword intent, read the parser tests rather than assuming an expression such as `laptop OR máy tính` means two multiword alternatives. Multiple OR groups become separate positive children combined by AND. Exclusions are tokenized together. A last encountered nonempty site constraint replaces an earlier one.

[QueryParser.buildAst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:194>) creates an AND root with term, phrase, OR and NOT children. A purely negative query has no positive retrieval anchor and returns no AST rather than enumerating the whole corpus.

```mermaid
flowchart TD
    A[AndNode] --> T[TermNode for each must term]
    A --> P[PhraseNode for each quoted phrase]
    A --> O[OrNode for each OR group]
    A --> N[NotNode for each exclusion]
    O --> O1[TermNode alternative 1]
    O --> O2[TermNode alternative 2]
```

[AndNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/AndNode.java:29>) separates positive from negative children, sorts positives by `estimatedSize`, materializes the smallest child's result, then intersects with subsequent results. Empty intermediate output stops evaluation early. Finally [NotNode.evaluateAgainst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:40>) subtracts excluded IDs with two pointers. [OrNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/OrNode.java:22>) unions sorted child lists. [TermNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/TermNode.java:17>) copies doc IDs from the term posting list through `PostingListMerger.docIdsOf`.

For sorted lists `A=[1,3,5,7]` and `B=[2,3,5,8]`, the existing `PostingListMerger.main` example returns intersection `[3,5]` and union `[1,2,3,5,7,8]`. At every comparison, the smaller ID cannot equal any remaining ID in the other list, so advancing its pointer is safe. Intersection/union take `O(|A|+|B|)` time and output-size space. Sorting `k` AST children adds `O(k log k)`, and materializing term IDs costs `O(df)` time/space.

### Available galloping algorithms versus the executed path

[ArrayPostingCursor.skipTo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:69>) expands a bracket by exponentially growing jumps, then binary-searches the bracket. The useful cost is `O(log(gap+1))` for a forward skip distance, not linear traversal of every skipped posting. [PostingListMerger.intersectCursors](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:123>) and [PostingListMerger.intersectAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:148>) expose cursor intersections and shortest-first posting-list helpers.

However, the live AST code calls `PostingListMerger.intersect` on materialized lists. [PhraseNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:22>) also constructs an `AndNode` for its rough filtering. Source call-site inspection finds the cursor helpers used inside their helper/demo code and tests, rather than wired into these live AST calls. Understanding an implemented optimization includes checking whether callers actually use it. Do not describe every ordinary search as using galloping intersection.

### Phrases and post-retrieval filters

[PhraseNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:22>) first retrieves documents containing every term, then calls [PostingListMerger.matchesPhrase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:207>). The latter loads each term's position array once. For each first-term start position `p`, it checks whether term `i` contains `p+i` with `Arrays.binarySearch`. With phrase length `h`, first-term frequency `f0`, and other position counts `fi`, the per-document bound is `O(sum log(df_i+1) + f0 * sum(i>0) log(fi+1))`, plus `O(h)` array-reference storage. It does not scan every document's raw body.

[DomainFilter.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:34>) parses document URLs and accepts the exact host or hosts ending in `.` plus the requested domain. Matching a suffix with a preceding dot avoids treating `badexample.com` as a subdomain of `example.com`. Its cost is proportional to candidate URL parsing/host length. [MaxCandidatesFilter.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:49>) retains the first 10,000 IDs by default. Since IDs are sorted by document ID rather than score, truncation can remove a better-scoring late document. This cap bounds scoring work, not the earlier cost of fully retrieving/post-filtering a large candidate set.

### Empty-result relaxation is part of the product behavior

The fixture in [CandidateResolverTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:1>) indexes:

```text
doc 0: sách xe
doc 1: sách
doc 2: sách
doc 3: hoa
```

Its assertions establish `df(sách)=3`, `df(xe)=1`, `df(hoa)=1` despite each test document also having a title. `sách xe` returns `[0]` without relaxation. `sách khongtontai` removes the unknown term and returns `[0,1,2]`. `sách hoa` has an empty full intersection, drops the more common `sách`, and returns `[3]` with that term reported in `droppedTerms`.

[CandidateResolver.relaxAndRetry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:156>) removes all unknown implicit terms at once, then sorts remaining implicit terms by decreasing document frequency and drops common terms one at a time. Phrases, OR groups, site restrictions and exclusions survive retries. Query frequencies still come from the original positive query, so retrieval relaxation does not silently redefine the score vector. At most `O(k)` retries occur; each re-evaluates an AST and filters it. Sorting costs `O(k log k)` and front removals from ArrayList can total `O(k²)` shifting in addition to retrieval work. The fast path pays none of those retries.

## 6. Learn relevance scoring from the exact equations

[ScorerFactory.createBase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:79>) chooses `tfidf` or `bm25`. The checked-in application properties default to **TF-IDF**, with the environment able to select BM25. Treat comment-reported quality figures as historical evidence, not fresh measurements.

### TF-IDF in this repository

[TfIdfScorer.tf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:41>) returns `1 + log10(f)` for positive frequency and zero otherwise. `idf(N,df)` returns `log10(N/df)` when both counts are positive. [TfIdfScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:89>) computes:

```text
wq(t) = tf(queryFrequency(t)) * idf(t)
queryNorm = sqrt(sum_t wq(t)^2)
dot(doc) = sum_t wq(t) * tf(f(t,doc)) * idf(t)
score(doc) = dot(doc) / (queryNorm * sqrt(max(docTokenLength,1)))
```

Here `f(t,d)` is frequency *inside this document*, supplied by `getTermFrequency`; it must not be confused with corpus document frequency `df(t)`. This code approximates the document vector norm by `sqrt(length)`; it does not calculate an exact full-vector cosine denominator. Terms occurring in every corpus document have zero IDF and are dropped during preparation. If every query term is dropped, score is zero even for a matching document. Because later boosts multiply, they cannot rescue that zero.

Preparation costs expected `O(q)` and stores parallel arrays of query terms/weights/IDFs. Per-document work is `O(sum_t log(df(t)+1))`, often summarized `O(q log N)`, with `q` distinct retained query terms. Query term frequency affects TF-IDF; repeating a query term can change its vector weight.

### BM25 in this repository

[BM25Scorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:95>) computes average document length once and precomputes:

```text
idf(t) = ln(1 + (N - df(t) + 0.5)/(df(t) + 0.5))
K(d) = k1 * (1 - b + b * length(d)/averageLength)
score(d) = sum_t idf(t) * f(t,d)*(k1+1) / (f(t,d)+K(d))
```

The defaults are `k1=1.2`, `b=0.75`. Repeated document occurrences saturate rather than growing without bound. Increasing `b` increases length normalization. The implementation iterates the query map's **keys**, so query-frequency values are not used as a BM25 query boost. Its preparation/per-document asymptotic costs match TF-IDF's binary-search approach.

The hand-computed test [BM25ScorerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:1>) checks `idf(10,5)=ln(2)=0.6931472`, `idf(10,10)=0.0465200`, absent terms, saturation, shorter-document preference and disabling length normalization with `b=0`. Unlike TF-IDF, a term in every document still has a small positive IDF. The source comment claiming `log(N/df)` can become negative for common terms is inaccurate when valid `df<=N`; the formula in this TF-IDF implementation remains nonnegative.

### Decorators combine independent signals

[ScorerFactory.create](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:99>) wraps enabled components in this order:

```mermaid
flowchart LR
    B[TF-IDF or BM25] --> P[PageRankBoostScorer]
    P --> T[TitleBoostScorer]
    T --> R[RecencyBoostScorer]
```

All wrappers call inner `prepare` once and wrap its `DocumentScorer`. With supplied normalized signals, the total score is:

```text
base * (1 + beta * normalizedPageRank)
     * (1 + gamma * titleMatchRatio)
     * (1 + delta * normalizedCrawlRecency)
```

The checked-in weights are `beta=.30`, `gamma=.10`, `delta=.20`; wrappers can be omitted for zero weights or absent PageRank/timestamp data. [PageRankBoostScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:95>) uses `log1p(pr/minPositivePR) / log1p(maxPR/minPositivePR)`. This bounds the corpus-provided signal while compressing its skew. [QuerySyllables.titleMatchRatio](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:103>) counts matching title words, divides by distinct query syllables and clamps at 1. An unaccented query syllable allows accent-insensitive matching; an accented one requires the exact accented syllable. This highlighting/title policy is explicit and differs from simply stripping every input.

[RecencyBoostScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:65>) linearly scales `crawledAt` between corpus minimum/maximum times and clamps the result. Crawl time is not publication time. Missing timestamps contribute no extra multiplier; if every timestamp is equal, normalized recency is zero. PageRank/title/recency preserve zero base relevance. Constructor min/max scans cost `O(N)` during derived-state refresh; per-document PageRank/recency lookup is expected `O(1)`, while title matching scans title text.

## 7. Understand PageRank as graph computation

[PageRankService.computePageRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/PageRankService.java:51>) receives document metadata/outlinks. It sorts document IDs, builds URL-to-matrix-index lookup, counts only in-corpus nonself links, and creates an incoming sparse matrix with `set(target,source,1/outDegree(source))`. This orientation lets multiplication yield incoming probability contributions directly.

```text
PR_new(j) = (1-.85)/N
            + .85 * sum_i incoming[j,i] * PR_old(i)
            + .85 * danglingMass/N
```

A dangling node has no eligible internal outgoing edges. Its mass is redistributed uniformly so probability is not lost. Starting ranks are `1/N`. Iteration stops when L1 difference is below `1e-6` or after 100 iterations.

[SparseMatrix.freeze](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:122>) converts row adjacency entries into CSR: `rowPtr[r]..rowPtr[r+1]` bounds entries of row `r`, while `colIdx` and `values` store only nonzero entries. Each multiply traverses rows **and** entries, so its accurate bound is `O(N+E)` time and result/CSR storage `O(N+E)`, including row pointers. Building also scans all outlink strings, including those later rejected as outside the corpus. Total PageRank work includes `O(N log N + allOutlinks + I*(N+E))` under expected map lookup, with `I<=100`. It runs when derived state is refreshed, not on every query.

The `PageRankService.main` demonstration supplies six nodes and explicit edges, including two dangling nodes. [PageRankServiceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:1>) is a better next stop for assertions about distribution/convergence than assuming illustrative numbers in comments are current observations. Note that matrix `set` appends entries, and `WebDocument.outlinks` is a List. Normal crawler extraction deduplicates links upstream, but PageRank construction itself does not create a separate adjacency set: externally supplied duplicate links count as repeated weighted edges.

## 8. Top-N, pagination and snippets

[ResultRanker.rank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:88>) first calls `scorer.prepare`, then allocates one `ScoredCandidate` for every valid candidate. [MinHeap.topK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:187>) keeps a bounded heap whose root is the worst currently retained score, replacing it when a better candidate arrives. It then polls/extracts and reverses the output to descending order. Thus selection plus ordered extraction costs `O(C log(K+1) + K log(K+1))` for `K=min(topN,C)`; the ranker still uses `O(C+K+q)` temporary storage because of its full scored list. It is not an `O(K)`-space streaming ranker end to end.

Only selected bodies are decompressed through `index.getBodyText` and passed to [SnippetBuilder.build](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:49>). The builder splits words, builds a boolean match array, uses [SnippetBuilder.findBestWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:71>) to find the densest window, then renders up to 25 words with escaped text and `<mark>` tags. Sliding a window removes one match contribution and adds one rather than recounting every word. Per body, text normalization/splitting, matches and decompression cost linear work in body character size with `O(body size)` temporary storage; rendering adds only the chosen window. It is body text, not title-plus-description text, that generates snippets.

The facade computes `topN=max(page*size,size)` **before** slicing the requested page. For page 3 of size 10 it may generate 30 snippets, then return the third set of ten. The optimization avoids snippets for all candidates, but it does not limit work to exactly the current page's ten documents. Deep pages increase `K` and snippet/decompression work; the cache key includes pagination, so different pages have separate cached responses.

## 9. Practice in increasing depth

1. Read `WebDocument`, `Posting` and `SearchIndex`; draw the maps for two documents. Identify token count versus stored alias position count.
2. Read `IndexBuilder.build` and both `addDocument` overloads. Explain why sorting once removes the need to sort each posting list afterward.
3. Work through `MaxWeightSegmenterTest`'s weighted three-syllable example by hand. Fill `best` and `trace` arrays, then reconstruct the boundaries.
4. Trace `CandidateResolverTest`'s `sách hoa` query through parse, AND, failed intersection, relaxation and `droppedTerms`. Keep the original query frequency map visible.
5. Reproduce the two-pointer intersection in `PostingListMerger.main` on paper. Compare it with `skipTo` and find the actual call sites before claiming a speedup.
6. Derive one TF-IDF term's contribution and the BM25 `ln(2)` test. Explain why repeated query frequency affects one implementation and not the other.
7. Trace `ScorerFactory.create` from configured TF-IDF to all three wrappers. Calculate the multipliers for given normalized values; distinguish PageRank from relevance.
8. Read CSR storage and PageRank power iteration. Explain why a sparse graph with zero edges still needs `O(N)` arrays and per-iteration work.
9. Inspect ranking-quality tests/evaluation runners. `EvaluationHarness.search` uses the actual parser/resolver/ranker, reducing drift between measured and served retrieval. Known-item queries generated from titles are useful diagnostics but are not the same evidence as independent graded user queries. `PoolBuilder` and `QrelsEvaluationRunner` provide the graded-relevance route.
10. Investigate concurrency and invariants: separate volatile field publication, borrowed mutable position arrays, approximate candidate truncation, tokenizer descriptive fingerprints, and retained `O(C)` scoring data. Explain each existing tradeoff before proposing a change.

Useful test files for this progression are [InvertedIndexTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:1>), [CompressedPostingsTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:1>), [PostingCursorTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:1>), [QueryParserTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:1>), [CandidateResolverTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:1>), [ScorerDecoratorTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:1>) and [ResultRankerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:1>). Their assertions are source evidence; whether the test suite currently passes must come from an actual test run, not this reading exercise.
