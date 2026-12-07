# Data structures: derive the costs from this implementation

Read this after following the pipelines once. Bounds below assume expected hash-table behavior and count string-processing work explicitly where it matters. They exclude lock waiting and network/disk latency unless stated. These are source-derived bounds, not fresh performance measurements.

## 1. A heap is an array with an ordering invariant

Source: [MinHeap.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:52>).

`heap` is an `ArrayList<T>`, and `comparator` defines what smallest means. For position i, children are 2i+1 and 2i+2. `insert` appends and calls `siftUp`; `extractMin` replaces the root with the final element and calls `siftDown`. Both walk at most a tree height: O(log n). `peek` reads position zero: O(1).

The collection constructor invokes `heapify`, which runs `siftDown` backward from the last parent. Most nodes are near the leaves and travel a short distance. Summing work over heights gives O(n), rather than n independent O(log n) insertions. `siftUp` and `siftDown` retain one displaced value and move surrounding values into the hole.

`topK` keeps the K largest values in a min-heap: the root is the weakest selected item, so a stronger arrival replaces it. Let H=min(K,n), with K positive. Building the seed costs O(H), scanning costs O(n log(H+1)) in the worst case, and extracting the sorted selected results costs O(H log(H+1)). Memory is O(H), excluding input. If K>=n, returning sorted output still costs O(n log n).

```mermaid
flowchart LR
  INPUT[Candidate score] --> FULL{Heap has K items?}
  FULL -- No --> ADD[Collect seed then heapify]
  FULL -- Yes --> BETTER{Score exceeds heap minimum?}
  BETTER -- Yes --> REPLACE[extractMin then insert]
  BETTER -- No --> SKIP[Discard candidate]
```

**Practical check:** `MinHeap.main` feeds `[5,3,8,1,9,2,7]` and asks for top 3. The selected values are `[9,8,7]`. Walk through the root after each arrival. `ResultRanker.rank` uses this helper after allocating an O(C) list of scored candidates, so the whole ranker does not have O(K) auxiliary space.

## 2. LRU combines address lookup with recency ordering

Source: [LRUCache.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:42>).

The `HashMap<K,Node<K,V>>` finds a node without traversing the list. Each node stores both `prev` and `next`, so `removeNode` can unlink any known node in O(1). `head` and `tail` are sentinel nodes. The first real node is most recent; the last is least recent.

`get` looks up a node and calls `moveToFront`. `put` updates an existing node or inserts a new front node, then removes `tail.prev` when capacity is exceeded. These operations are expected O(1) with fixed-size keys; hashing a new string key can depend on its length. Cache structure space is O(capacity), plus keys and retained response payloads. A response containing snippets is not a constant-sized object independent of its content.

`get` takes a write lock because it changes recency. A read lock would allow simultaneous pointer mutations. `containsKey` and `size` use read locks because they do not reorder nodes.

**Practical check from `main`:** capacity 2; put A, put B, get A, put C. B is evicted. Draw `head ↔ A ↔ B ↔ tail` after the get, then `head ↔ C ↔ A ↔ tail` after the final put. The facade cache key includes normalized query, page, and size, so page 1 and page 2 occupy separate entries.

## 3. A Bloom filter remembers bits, not URLs

Source: [BloomFilter.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:44>) and [UrlSeenFilter.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:42>).

`bits` is `long[]`. `setBit` ORs a mask into one word; `getBit` reads that mask. `add` and `mightContain` compute two base hashes and derive k indices. If any required bit is zero, the item was not added. If all are set, several different strings might have set them: this is a possible false positive.

For expected n items and desired false-positive rate p, the constructor chooses m≈−n ln(p)/(ln 2)^2 bits and k≈(m/n)ln 2 hashes. Space is O(m) bits. For a string of length L, hashing and UTF-8 conversion take O(L); k probes add O(k). Thus the full operation is O(L+k), while comments quoting O(k) isolate bit-probe work.

The raw filter is not synchronized. `UrlSeenFilter.markSeenIfNew` combines check, add, count update, and storage append under one lock. This both prevents two workers admitting the same URL and prevents lost bit updates. The no-false-negative property assumes correct synchronized usage and no removal/corruption. False positives can skip an unseen URL; this is a deliberate recall tradeoff.

URL-level Bloom state differs from `ContentSeenFilter`: content uses normalized text, SHA-256, and a concurrent set of fingerprints. Hashing content costs O(text length); fingerprints take O(number of accepted distinct fingerprints) space. This detects exact normalized-content equality, not near duplicates. Hash collisions are theoretically possible; the implementation does not perform a second text equality check.

## 4. The autocomplete trie visits an entire prefix subtree

Source: [Trie.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:53>) and [SuggestionService.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:47>).

Each `TrieNode` has `Map<Character,TrieNode> children`, a terminal flag, a frequency, and an optional display string. NFC normalization makes canonically equivalent Vietnamese strings follow the same path. `insert` and `findNode` traverse a key character by character: expected O(L), plus normalization. Trie storage scales with distinct prefix nodes and the display strings retained.

`getSuggestions` finds the prefix node, then `collectWords` recursively traverses every descendant. It materializes candidates, deduplicates display text in a map, and calls `MinHeap.topK`. Let S be visited subtree nodes, M terminal entries, D distinct displayed candidates, and H=min(limit,D). A useful bound is O(L+S+string-copy/hash work+D log(H+1)+H log(H+1)). Auxiliary memory includes all materialized candidates and the deduplication structures, not just the heap; recursion depth is the longest suffix below the prefix.

This is more precise than O(L+M log K): a subtree can contain many intermediate nodes per terminal word. The implementation ranks by frequency; it does not stop DFS after K matches.

`SuggestionService.rebuild` tokenizes eligible document titles, counts compound terms and adjacent-token phrases, keeps corpus phrases with frequency at least 3, and inserts accented and unaccented keys sharing a display phrase. `learnFromQuery` adds successful user queries. Follow the facade's early cache-hit return: learning occurs on a successful cache miss path, not on every repeated cached request.

## 5. The segmentation trie operates on syllable IDs

Source: [SyllableTrie.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:63>).

This is a separate data structure from autocomplete. `syllableIds` maps strings to positive IDs. A node is an integer; terminal weight is in `weight[]`. An edge key packs parent node and syllable ID into one `long`. `edgeKey[]` and `edgeValue[]` form a linear-probing hash table. Zero denotes an empty slot because syllable IDs start at 1.

`child` hashes the packed key and probes until it finds that edge or an empty slot. This is expected O(1), not a worst-case guarantee. `insert` follows one edge per syllable, with occasional array/table growth; expected amortized O(syllables plus string hashing). `idOf` is used at query time instead of `intern`, so unknown input syllables do not enlarge the dictionary. A load factor of 0.55 limits typical probe length.

The primitive arrays reduce boxing and object overhead. Total space still includes the `syllableIds` map and its strings; `approximateBytes` counts the three primitive arrays only. A reported array estimate is not a complete heap measurement.

## 6. SparseMatrix changes representation after construction

Source: [SparseMatrix.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:49>).

Before `freeze`, each row owns a list of `(column,value)` entries. `set` appends; it does not replace a previous entry with the same coordinates. Duplicate coordinates are both added during multiplication. After `freeze`, three primitive arrays represent the matrix: `csrValues`, `csrColIdx`, and `csrRowPtr`. The final row-pointer sentinel makes row r occupy `[rowPtr[r],rowPtr[r+1])`.

For R rows and E stored entries, constructing empty row lists costs O(R). `set` is amortized O(1). `freeze` costs O(R+E) time and stores O(R+E) arrays, temporarily coexisting with the construction representation. `multiply` costs O(R+E) because it visits every row and allocates an R-length result, even for rows with no entries. These bounds retain the row term that some comments abbreviate away.

`PageRankService.computePageRank` stores incoming links: row target, column source, weight 1/outDegree(source). That orientation makes `incoming.multiply(pr)` directly sum contributions into each target. It sorts document IDs, builds URL lookup and the matrix, freezes it, then iterates until L1 change <1e-6 or 100 iterations. With L raw outlinks scanned, N documents, E retained in-corpus non-self edges, and I iterations, a useful expected bound is O(N log N+L+I(N+E)), with URL hash costs additional if counted by characters. Working space is O(N+E), beyond the input corpus.

## 7. Posting lists trade extra positional memory for phrase queries

Source: [InvertedIndex.java](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:47>).

The outer `LinkedHashMap` locates a term; each value is an `ArrayList<Posting>`. Document metadata, lengths, compressed bodies, and interned terms have separate maps. `getPostings` and `getDocumentFrequency` are expected O(1) map operations; `getTermFrequency` and `getPositions` binary-search a term's df postings in O(log(df+1)). Returning an internal positions array is O(1) after lookup and assumes callers treat it as read-only.

Let V be vocabulary-key storage, N document metadata/length entries, P postings, Z stored positions (including separate term-form keys), and B compressed body bytes. Index space includes O(V+N+P+Z+B), plus actual string/outlink payload sizes. A frequency-only O(P) estimate misses phrase positions and document storage.

On disk, `CompressedPostings.of` packs doc ID deltas, cumulative position offsets, and per-posting position deltas using `VByteCodec`. `toPostings` reconstructs ordinary posting lists on load. This version does not serve queries directly over compressed posting bytes. Body text remains compressed in memory and is decompressed when snippets are built.

**Exercise:** make a table with columns invariant, producer, consumer. Fill in increasing document IDs (`IndexBuilder` → binary search), increasing positions (tokenizer/indexing → phrase matching), frequency equals positions length (`addDocument` → compressed persistence), and matching tokenizer (`EngineBeansConfig` / persistence validation → query lookup). This connects data structures to system correctness rather than memorizing isolated costs.
