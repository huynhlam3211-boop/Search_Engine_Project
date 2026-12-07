# Crawling and backend: from the first URL to a searchable corpus

This lesson follows the code in the current working tree. Method names in monospace are real declarations; the examples are small constructed inputs for reasoning, not claims about an executed crawl. Complexity estimates are derived from loops and stored collections, not measured timings. Historical `.archify` diagrams and source comments about previous deployments are not implementation evidence.

## 1. Beginner: understand the two application halves

The backend is one Java 17 Spring Boot application. Its entry point is [SearchEngineApplication.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/SearchEngineApplication.java:18>). Spring discovers controllers and components under `com.vnsearch`. The Electron application is a separate desktop process that calls the REST API. Running the crawler is an ingestion task: it obtains documents that the search engine will later index. A query does not crawl the web to find its results.

The key separation is between a document corpus, a derived search index, and a query response. The corpus contains page text and outgoing links. The index makes that text efficiently searchable. A response is a temporary ranked selection from the index. Deleting a derived index and rebuilding it from the corpus is fundamentally different from losing the corpus itself.

```mermaid
flowchart LR
  CLI[MultiDomainCrawlRunner.main] --> CR[CrawlerService.crawl]
  API[SearchEngineFacade.startCrawl: Java service method] --> JOB[CrawlJobManager.start]
  JOB --> CR
  CR --> CORPUS[WebDocument corpus]
  CORPUS --> JSON[ContentStorage.saveToJson]
  CORPUS --> BUILD[IndexBuilder.build]
  JSON --> LOAD[SearchEngineFacade.loadCorpus]
  LOAD --> BUILD
  BUILD --> IDX[SearchIndex]
  IDX --> QUERY[SearchEngineFacade.search]
  QUERY --> UI[Electron renderer]
```

Read [EngineBeansConfig.tokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java:50>) before exploring individual algorithms. It creates the shared `Tokenizer`. The same instance is passed to indexing and query parsing, so the token representation agrees on both paths. `pageRankService()` and `imageStore()` create the other shared engine objects. These are ordinary in-process Java objects, even though comments in several files discuss older multi-service deployments.

## 2. Backend startup and responsibility boundaries

[SearchEngineFacade.init](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:119>) initializes the LRU search cache, calls `loadCorpus()`, and then calls `refreshDerivedState()`. The actual fallback sequence in `loadCorpus()` is:

1. Try the configured prebuilt index through `IndexPersistence.load(...)`. Accept it only when it contains documents.
2. If that fails or is empty, iterate the document stores from `buildStoreChain()`.
3. Try the crawled JSON corpus, then the bundled seed corpus. Skip empty stores.
4. Build an index from the first usable corpus and persist the derived index.
5. If no source is usable, retain an empty index. Startup I/O failures are logged, and `init()` still refreshes derived state.

`refreshDerivedState()` computes PageRank from indexed documents, creates the configured scorer, rebuilds suggestions, clears the result cache, and computes corpus statistics. These objects all depend on the current index; changing that index without refreshing its dependents would produce inconsistent behavior.

The facade coordinates these operations, while `IndexBuilder`, `SuggestionService`, `ScorerFactory`, and `CrawlJobManager` own different responsibilities. Spring's constructors provide dependencies. This is useful dependency injection to study: the crawler classes themselves mostly remain plain Java objects and can run from a command-line tool without a Spring application context.

The configuration file is [application.properties](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/resources/application.properties:1>). It sets port 8080 by default, chooses `tfidf` as the default base scorer, supplies index/corpus/seed paths, and sets a 200-entry query cache by default. These values are configuration defaults, not measured properties of a running server.

## 3. Starting a crawl: jobs and the command line

[CrawlJobManager.start](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:202>) returns a UUID identifying a background job. It creates `CrawlerService(sharedBus, imageStore)`, sets the job identity, registers a `ConsoleCrawlListener`, stores a `CrawlJob`, and submits work to a bounded executor. Its configuration uses four crawler worker threads, the requested depth/page limits, the domains extracted from the seeds, and the configured non-Vietnamese/English host exclusions.

The executor has two running job slots and a four-job waiting queue. This is separate from the four workers inside each crawl. The distinction prevents the common beginner mistake of treating every thread pool as the same pool.

```mermaid
stateDiagram-v2
  [*] --> STARTED: start creates CrawlJob
  STARTED --> RUNNING: executor begins work
  RUNNING --> DONE: crawl and success callback finish
  RUNNING --> FAILED: exception
  DONE --> Released: finally releaseCrawler
  FAILED --> Released: finally releaseCrawler
```

The nested `CrawlJob.transitionTo(...)` checks the `CrawlStatus` transition rules. `releaseCrawler()` snapshots counters and releases the reference to the full crawler/corpus, allowing garbage collection. `evictExpiredJobs()` scans the map and opportunistically removes expired terminal jobs after completion; it is not a periodic timer. `getStatus(...)` reads a fixed number of fields from a concurrent map entry.

For command-line ingestion, [MultiDomainCrawlRunner.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:99>) reads page limit, depth, output path, and optional `--fresh`. By default it loads an existing corpus and image file before crawling. It derives allowed domains from its seed lists, creates the shared `ImageStore`, registers progress/checkpoint listeners, and writes corpus and image metadata at the end. This is the wired external crawl entry point in the current checkout. The facade also exposes `startCrawl(...)`, `getCrawlStatus(...)`, and `reindex()` as callable Java service methods, but no current REST controller maps HTTP routes to them. Mentions of older admin endpoints in comments do not create such routes. If an in-process caller invokes `startCrawl(...)`, its success callback persists the corpus, rebuilds/persists the index, and refreshes derived state.

## 4. Follow one page through the crawler

Start at [CrawlerService.crawl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:372>). The overload with previous documents prepares URL storage, allocates session-specific URL filters, wires the local services, replays saved seen URLs, restores previous documents, seeds the frontier, runs workers, closes URL storage in `finally`, and returns `contentStorage.all()`.

The working sequence is:

```mermaid
flowchart TD
  S[seed / restored outlink] --> F[UrlFrontier.addUrl]
  F --> N[workerLoop: nextUrl]
  N --> R[UrlFilter.isAllowedByRobots]
  R --> D[HtmlDownloader.download]
  D --> P[ContentParser.parse]
  P --> L[LanguageFilter.accept]
  L --> C[ContentSeenFilter.seenBefore]
  C --> ST[ContentStorage.save]
  ST --> ID[assign dense document id]
  ID --> E[bus.publishPage]
  E --> X[UrlExtractorService.onPage]
  E --> I[ImageDownloadService.onPage]
  E --> A[CrawlAnalyticsService.onPage]
  X --> O[publish full outlinks]
  O --> U[ContentStorage.applyOutlinks]
  X --> FL[cheap URL rules then seen check]
  FL --> F
```

[CrawlerService.workerLoop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:563>) checks `pagesCrawled < maxPages`, polls a task, checks robots rules, increments the active-worker counter, and calls `processPage(...)`. The decrement is in `finally`. Otherwise an exception could leave `activeWorkers` permanently positive and prevent idle termination.

[CrawlerService.processPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:604>) performs the content pipeline in an intentional order. Download failures notify listeners and return. The HTML becomes a `WebDocument` through `ContentParser.parse(...)`. `LanguageFilter.accept(...)` identifies and labels language. `ContentSeenFilter.seenBefore(...)` rejects duplicate bodies. `ContentStorage.save(...)` rejects a second document under the same URL. Only after a successful save does the crawler increment its page count and assign the document id.

A rejected foreign-language or duplicate-content page produces no page event, so its links do not expand the frontier. This is observable crawl policy: a discarded page can cut off an entire reachable branch.

An advanced nuance: page-limit checking occurs outside the save/increment sequence. Several workers can pass the loop condition near the limit and save concurrently, so interpret `maxPages` as the loop's stopping threshold rather than a transactionally enforced exact corpus cap.

## 5. URL identity, body identity, and persistence

Three structures answer different questions:

| Question | Source implementation | Stored information |
|---|---|---|
| Are these URL strings equivalent? | [UrlCanonicalizer.canonicalize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java:46>) | Canonical URL representation |
| Has this URL probably been seen? | [UrlSeenFilter.markSeenIfNew](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:97>) | Bloom-filter bits; optional append-only URL log |
| Has this normalized body already been stored? | [ContentSeenFilter.seenBefore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:83>) | Exact concurrent set of SHA-256 fingerprints |

`UrlSeenFilter.markSeenIfNew(...)` holds one lock across membership testing, bit updates, and optional log append. Checking and adding separately would allow two workers to discover and queue the same URL. The underlying `BloomFilter` is not thread safe on its own; packed-bit writes perform a read-modify-write on a `long` array entry.

Bloom membership can return a false positive, causing a genuinely new URL to be skipped. It stores no full URL set in memory. `forMaxPages(...)` sizes expected URL count using `200 * maxPages`, with a floor of 200,000 and cap of 50 million expected URLs. URL count exceeds saved-page count because every page can expose many links.

The body filter behaves differently. It lowercases/collapses whitespace, hashes the result, and uses `ConcurrentHashMap.newKeySet().add(...)` as an atomic test-and-set. Blank bodies are permitted through. This detects exact normalized duplicates; changing the substantive text changes the hash. It is not a near-duplicate algorithm.

[UrlStorage.append](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:94>) appends to an optional buffered file. `replay(...)` streams previously logged URLs back to a consumer. [ContentStorage.saveToJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:109>) serializes a complete snapshot to a sibling temporary file, then attempts atomic replacement and falls back to ordinary replacement when unsupported. The snapshot is a list copy, not a deep copy of every mutable document.

Continuation is implemented by [CrawlerService.restore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:457>). It stores old documents, reassigns dense ids, primes seen filters, and only then loops over old outlinks to queue new work. Old outlinks re-enter at depth one. Thus depth resets relative to the restored corpus; successive continuation runs can expand farther than a single initial `maxDepth` traversal. Seeds are deliberately queued even when already seen. This alone does not refresh their links: later body-deduplication or existing-URL storage checks can return before publishing a page event. Restored documents' retained outlinks provide the concrete continuation path.

## 6. Intermediate: the two-tier URL frontier

[UrlFrontier.addUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:174>) canonicalizes the URL, extracts its host, computes a priority level, and under one lock checks `enqueued`, capacity, and insertion. `enqueued` tracks currently queued URLs. The session Bloom filter provides longer-lived discovery history.

The front tier holds a FIFO deque for each priority level. `Prioritizer` assigns the level; `FrontQueueSelector` selects a nonempty level. The back tier holds FIFO queues bound to individual hosts. [BackQueues.refillFrom](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:145>) pulls work from the front until it fills free host slots or exhausts the front tier. If a pulled task's host already owns another back queue, it goes to that queue and routing continues.

`BackQueues.ready` is a custom `MinHeap<Integer>` ordered by `availableAt[slot]`, then by slot index. [BackQueues.poll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:163>) checks the earliest host, extracts its slot, pops a task, advances the host cooldown, and reinserts the slot if still nonempty. The key invariant is that `availableAt` changes only while the slot is outside the heap.

Suppose front work is A1, A2, B1 for hosts A and B. Routing binds separate back queues to A and B. Dispatching A1 advances A's availability. B1 can be dispatched without waiting for A's cooldown, while A2 must wait. `UrlFrontier.nextUrl()` sleeps outside its lock when hosts are cooling down, allowing other workers to enqueue URLs.

This is a priority/politeness frontier, not a strict FIFO breadth-first traversal. Depth participates in priority, but weighted selection and host delays can change global visit order. Politeness is a delay between scheduled tasks for a host; it is not proof that only one in-flight request per host exists.

## 7. Event bus: modular behavior inside one process

[CrawlerService.wireInProcessServices](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:296>) creates three page consumers: URL extraction, image extraction, and analytics. It subscribes feedback handlers for discovered URLs and full outlink lists. Image events go to analytics and, when supplied, `ImageStore.add(...)`.

[InProcessCrawlEventBus.publishPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:98>) calls handlers synchronously. `CopyOnWriteArrayList` permits frequent reads with rare subscription changes. Each handler has its own `try/catch`, so failure in image processing does not stop analytics or escape into the crawler as a download error. Synchronous means the crawler worker pays all subscriber CPU/network work before `publishPage(...)` returns.

`UrlExtractorService.onPage(...)` reparses serialized HTML with the page URL as base URI. Without that base, a relative `href="/news/a"` cannot resolve to its full destination. It publishes **all** extracted outlinks before filtering new crawl discoveries. PageRank needs the outgoing graph of saved pages, including targets the crawler will not visit due to depth or policy.

Do not call `markSeenIfNew(...)` again in `acceptDiscoveredUrl(...)`: extraction already marked the URL. A second check would reject the URL just accepted and stop feedback into the frontier. The receiver only schedules the validated discovery.

The `CrawlEventBus` interface and `jobId` routing support an externally supplied bus. This checkout contains the in-process implementation; comments naming Kafka listeners/configuration are descriptions of extension points or earlier architecture. They do not establish that a Kafka broker or Kafka consumer implementation is present here.

## 8. Images, feed, and analytics

[ImageDownloadService.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:152>) scans `img` elements. `resolveSource(...)` prefers `data-src`, then `data-original`, then `src`, which supports common lazy-loading HTML without executing JavaScript. Its default constructor sets `downloadEnabled=false`: the normal crawl stores image metadata and URLs, not downloaded image bytes. Optional downloads perform target checks, enforce a byte cap, and refuse redirects; failures fall back to metadata.

[ImageStore.add](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:99>) uses `ConcurrentHashMap.compute(...)` to keep one representative image per page. [ImageQuality.compare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:138>) compares content/decorative tier, estimated width, then presence of alt text. Equal-quality candidates retain the existing image; arrival order remains relevant in exact ties. `forPages(...)` preserves text-result page order and removes repeated image URLs across pages.

[ImageSearchController.searchImages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/ImageSearchController.java:101>) calls the existing text search for up to 300 pages, gathers images, stably sorts missing-alt images last, and slices a requested page. Image ranking therefore starts with text ranking and adds a small grouping adjustment; it does not analyze pixels or implement an independent image relevance model.

[FeedController.feed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:80>) has no query. It builds and sorts all document ids by descending crawl timestamp, scans until it has 200 image-backed cards or exhausts the index, then slices pagination. Its cap bounds returned cards, not sorting work. A sparse image store may force scanning every document. `snippetOf(...)` prefers metadata and handles bodyless indexed documents safely.

[ImageStorePreloader.preload](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/ImageStorePreloader.java:80>) restores image metadata at startup using `ImageStorage.loadQuietly(...)` and `ImageStore.addAll(...)`. Thus a stale feed comment suggesting images must always disappear after restart does not describe the current loading path.

[CrawlAnalyticsService.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:159>) updates Micrometer counters, language metrics, host counters, total pages, and maximum depth. `onImage(...)` records image observations. `topHosts(...)` sorts tracked host counts. [CorpusStats.from](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:123>) is a separate snapshot computation over the indexed corpus: it collects hosts/languages/date counts, sorts document lengths for a median, estimates distinct outgoing targets with a Bloom filter, and uses `MinHeap.topK(...)` for top hosts. Its approximate distinct-target number can undercount due to Bloom false positives; configured false-positive probability is not a universal bound on observed count error.

## 9. Advanced: reason about real costs

Let `N` be saved documents, `E` extracted links, `Q` pending URLs, `H` back-queue slots, `P` priority levels, `B` HTML/text bytes, `L` URL length, and `k` Bloom hashes. Hash-map costs below are expected/amortized, not strict worst-case guarantees.

| Operation | Time derived from code | Space |
|---|---|---|
| `BloomFilter.add/mightContain` | `O(L + k)`: both base hashes scan the string | `O(m)` bits; UTF-8 hashing also allocates string bytes |
| Body fingerprint test | `O(B)` normalization/hash plus expected constant set lookup | `O(B)` temporary normalization and `O(N)` fingerprints |
| Frontier insertion | URL parsing/canonicalization plus priority selection; expected constant queue/map work for fixed policies | `O(Q)` URLs/tasks plus host maps |
| Back-queue poll | `O(log H)` heap work; earliest peek `O(1)` | `O(H)` scheduling metadata plus queued tasks |
| Back-queue refill | Can move many front tasks per call; total work proportional to tasks moved and selector/heap costs | Tasks move between tiers rather than being duplicated |
| Page processing | HTML parsing, text extraction, hashing, HTML serialization, then URL/image DOM reparsing and link/image loops | Current DOMs, text/event strings, corpus, frontier |
| Content snapshot | `O(N)` reference-list copy; JSON writing proportional to all serialized content | Snapshot list plus writer buffers; corpus remains resident |
| Image `add` | Expected constant map update plus URL/dimension comparison costs | One metadata record per retained page |
| Feed request | `O(N log N)` sort plus up to `O(N)` scan | `O(N)` id list plus capped cards |
| Corpus statistics | `O(N log N + total target-string/hash work)` plus host/language ranking | Length array, maps, and bounded/sized Bloom storage |
| Job status / cleanup | Expected `O(1)` status read; `O(J)` expiration scan over tracked jobs | `O(J)` small records after crawler release |

Network latency and enforced waiting are additional wall-clock costs, not constant-time operations. A fixed retry count does not make a network request meaningfully `O(1)` in elapsed time. More workers cannot remove per-host cooldowns or CPU bottlenecks in synchronous subscribers.

Termination uses repeated observations of empty frontier and zero active workers. The source explicitly calls this a heuristic because the two reads are not one atomic termination protocol. The local mode uses three confirmations separated by 200 ms; external-bus mode uses a longer window. These are parameters, not a correctness proof for distributed termination.

[CheckpointCrawlListener.onPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:141>) schedules snapshots in a single background writer and uses `AtomicBoolean.compareAndSet(...)` to prevent overlapping writes. `isDueForCheckpoint(...)` requires minimum interval and proportional corpus growth, avoiding full-corpus writes at every fixed-size increment forever. `onFinished(...)` shuts down and awaits queued writes; the command-line runner performs the final corpus/image save. Corpus and image files are written sequentially, so they are not one atomic two-file transaction.

## 10. Practice in increasing difficulty

1. **Beginner:** Open `CrawlerService.processPage(...)`. For every `return`, explain which later stages will not execute. Draw the accepted-page path without reading comments.
2. **Beginner:** Follow one relative link through `Jsoup.parse(..., event.url())`, `LinkExtractor.extract(...)`, `UrlCanonicalizer.canonicalize(...)`, and `UrlFilter.accept(...)`. Explain which representation becomes the seen-filter key.
3. **Intermediate:** Trace two pages with different URLs but identical normalized bodies. Identify the structure that rejects the second and why URL canonicalization alone cannot.
4. **Intermediate:** Simulate A1/A2/B1 in `BackQueues`. Track queue binding, heap keys, and `availableAt` after each poll.
5. **Intermediate:** Read `CrawlerServiceBusWiringTest`, `UrlExtractorServiceTest`, `ImageDownloadServiceTest`, and `ImageStoreTest`. Compare their assertions with the runtime flow rather than assuming test names prove behavior.
6. **Advanced:** Trace corpus restoration and explain dense document ids, why all old URLs are marked before requeuing outlinks, and why restored depth is one.
7. **Advanced:** Inspect the exact page-limit and idle checks for race windows. Separate desired invariants from properties actually protected by a lock or atomic operation.
8. **Advanced:** Explain why feed cost grows with corpus size despite a 200-card cap, then sketch an alternative cached-order design as a hypothetical improvement, clearly separate from the current implementation.

You are ready for the indexing lesson when you can explain why the crawler must retain outgoing links, why URL and content deduplication are separate, and why a shared tokenizer is a correctness requirement at the ingestion/query boundary.
