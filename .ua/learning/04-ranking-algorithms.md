# 4. Ranking algorithms

Goal: compare the exact TF-IDF and BM25 implementations, trace decorators, compute PageRank, and understand top-N selection plus snippets.

These lessons follow actual source declarations and call paths. Examples are source/test-derived walkthroughs, not live-crawl or benchmark claims. Follow each linked method in source; supporting data structures are explained within its pipeline.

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


## Practice: beginner to advanced

1. Read ScorerFactory.createBase and the checked-in properties; TF-IDF is the default, BM25 is configurable.
2. Compute one score using the exact test fixture and identify query-frequency handling.
3. Trace prepare once per query and score once per candidate.
4. Derive the PageRank/title/recency multipliers in decorator order.
5. Draw the incoming CSR graph and one power-iteration step, including dangling mass.
6. Explain MinHeap.topK and the ranker's separate O(C) scored-candidate list.
7. Follow page 3,size10: select up to30, generate selected snippets, then slice10.
8. Read TfIdfScorerTest, BM25ScorerTest, PageRankServiceTest, ScorerDecoratorTest and ResultRankerTest; distinguish correctness assertions from measured retrieval quality.
