# 3. Query processing pipeline

Goal: trace a raw query into ParsedQuery, an actual QueryNode tree, filtered candidates, and the original positive query-frequency map.

These lessons follow actual source declarations and call paths. Examples are source/test-derived walkthroughs, not live-crawl or benchmark claims. Follow each linked method in source; supporting data structures are explained within its pipeline.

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


## Practice: beginner to advanced

1. Start at SearchController.search and SearchEngineFacade.search; take the cache-miss branch.
2. Read QueryParser.parse and buildAst. List supported syntax without assuming a general Boolean grammar.
3. Hand-merge two sorted posting lists, then follow AndNode and PhraseNode to their actual merger calls.
4. Trace positional phrase checks and explain normalized positions after stopword removal.
5. Trace an empty implicit AND through CandidateResolver.relaxAndRetry, retaining phrase/OR/exclusion/site constraints.
6. Explain why first-10000 document truncation can change the best possible ranking. Use QueryParserTest, QueryAstTest and CandidateResolverTest to check these behaviors.
