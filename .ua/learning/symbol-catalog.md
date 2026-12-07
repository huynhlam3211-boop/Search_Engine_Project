# Source symbol catalog

Refreshed from the filtered graph. All application source and test declarations are preserved.

## backend/src/main/java/com/vnsearch/analytics/CorpusStats.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CorpusStats](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:64>) | 64–279 | Computes corpus summary statistics including daily crawl counts and host distributions. |
| class | [CorpusStats.DayCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:98>) | 98–99 | Computes corpus summary statistics including daily crawl counts and host distributions. |
| function | [CorpusStats.empty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:102>) | 102–105 | Implements empty for CorpusStats; source operations include CorpusStats, of. |
| function | [CorpusStats.from](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:123>) | 123–189 | Implements from for CorpusStats; source operations include isEmpty, empty, newTargetFilter, size, merge, hostOf, getUrl, getLanguage, isBlank, getOutlinks, countDistinctTargets, max, applyAsInt, getCrawledAt, isBefore, . |
| function | [CorpusStats.countDistinctTargets](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:217>) | 217–229 | Implements count distinct targets for CorpusStats; source operations include mightContain, add. |
| function | [CorpusStats.newTargetFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:231>) | 231–235 | Implements new target filter for CorpusStats; source operations include min, max, BloomFilter. |
| function | [CorpusStats.lastDays](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:243>) | 243–251 | Implements last days for CorpusStats; source operations include now, minusDays, add, DayCount, toString, getOrDefault. |
| function | [CorpusStats.toCounted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:253>) | 253–257 | Implements to counted for CorpusStats; source operations include size, forEach, add, Counted. |
| function | [CorpusStats.sortedDesc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:259>) | 259–263 | Implements sorted desc for CorpusStats; source operations include toCounted, sort, comparingLong, reversed. |
| function | [CorpusStats.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/CorpusStats.java:265>) | 265–278 | Implements host of for CorpusStats; source operations include create, getHost, isBlank, startsWith, substring. |

## backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UsageSnapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java:53>) | 53–111 | Immutable usage-statistics response record. |
| class | [UsageSnapshot.Counted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java:74>) | 74–75 | Immutable usage-statistics response record. |
| class | [UsageSnapshot.LinkCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java:86>) | 86–87 | Immutable usage-statistics response record. |
| class | [UsageSnapshot.HourPoint](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java:95>) | 95–96 | Immutable usage-statistics response record. |
| class | [UsageSnapshot.LatencyBucket](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/analytics/UsageSnapshot.java:109>) | 109–110 | Immutable usage-statistics response record. |

## backend/src/main/java/com/vnsearch/config/CorsConfig.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CorsConfig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/CorsConfig.java:10>) | 10–21 | Configures permitted frontend origins and REST CORS behavior. |
| function | [CorsConfig.addCorsMappings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/CorsConfig.java:15>) | 15–20 | Implements add cors mappings for CorsConfig; source operations include addMapping, allowedOrigins, allowedMethods. |

## backend/src/main/java/com/vnsearch/config/ImageStorePreloader.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageStorePreloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/ImageStorePreloader.java:57>) | 57–98 | Loads persisted image metadata into the shared in-memory image store during backend startup. |
| function | [ImageStorePreloader.ImageStorePreloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/ImageStorePreloader.java:75>) | 75–77 | Constructs ImageStorePreloader and initializes its collaborators or state. |
| function | [ImageStorePreloader.preload](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/config/ImageStorePreloader.java:79>) | 79–97 | Implements preload for ImageStorePreloader; source operations include pathFor, currentTimeMillis, loadQuietly, isEmpty, info, addAll, pageCount. |

## backend/src/main/java/com/vnsearch/controller/FeedController.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FeedController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:53>) | 53–176 | Builds newest-crawled document cards with representative images and stable pagination. |
| function | [FeedController.FeedController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:74>) | 74–77 | Constructs FeedController and initializes its collaborators or state. |
| function | [FeedController.feed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:79>) | 79–139 | Sorts all indexed document ids by crawl timestamp, scans for up to 200 image-backed cards, and slices a stable page. |
| function | [FeedController.toCard](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:141>) | 141–152 | Implements to card for FeedController; source operations include put, getUrl, getTitle, isBlank, snippetOf, imageUrl, altText, host, getCrawledAt. |
| function | [FeedController.snippetOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/FeedController.java:163>) | 163–175 | Implements snippet of for FeedController; source operations include getMetaDescription, isBlank, getBodyText, strip, replaceAll, length, substring, trim. |

## backend/src/main/java/com/vnsearch/controller/HealthController.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [HealthController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/HealthController.java:32>) | 32–55 | Reports readiness from the number of indexed documents through the search facade. |
| function | [HealthController.HealthController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/HealthController.java:38>) | 38–40 | Initializes HealthController from its declared constructor arguments and validates inputs where required. |
| function | [HealthController.health](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/HealthController.java:42>) | 42–54 | Implements HealthController.health; returns ready                 ? ResponseEntity.ok(body)                 : ResponseEntity.status(503).body(body). |

## backend/src/main/java/com/vnsearch/controller/ImageSearchController.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageSearchController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/ImageSearchController.java:54>) | 54–201 | Searches text-ranked pages, retrieves representative images, demotes missing-alt images, and paginates results. |
| function | [ImageSearchController.ImageSearchController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/ImageSearchController.java:95>) | 95–98 | Constructs ImageSearchController and initializes its collaborators or state. |
| function | [ImageSearchController.searchImages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/ImageSearchController.java:100>) | 100–200 | Retrieves up to 300 text-ranked pages, gathers their representative images, stably groups missing-alt images last, and slices the requested page. |

## backend/src/main/java/com/vnsearch/controller/SearchController.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SearchController.java:11>) | 11–51 | Validates search pagination and delegates the REST search endpoint to SearchEngineFacade. |
| function | [SearchController.SearchController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SearchController.java:39>) | 39–41 | Initializes SearchController from its declared constructor arguments and validates inputs where required. |
| function | [SearchController.search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SearchController.java:43>) | 43–50 | Implements SearchController.search; returns facade.search(q, safePage, safeSize). |

## backend/src/main/java/com/vnsearch/controller/SuggestController.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SuggestController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SuggestController.java:25>) | 25–47 | Normalizes suggestion inputs and delegates prefix completion to the search facade. |
| function | [SuggestController.SuggestController](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SuggestController.java:31>) | 31–33 | Initializes SuggestController from its declared constructor arguments and validates inputs where required. |
| function | [SuggestController.suggest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/controller/SuggestController.java:35>) | 35–46 | Implements SuggestController.suggest; returns Map.of("suggestions", List.of()). |

## backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlEventBus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:59>) | 59–113 | Event publication contract decoupling crawler, discovery, image collection, and analytics. |
| function | [CrawlEventBus.publishPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:67>) | 67–67 | Implements publish page for CrawlEventBus. |
| function | [CrawlEventBus.publishDiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:74>) | 74–74 | Implements publish discovered url for CrawlEventBus. |
| function | [CrawlEventBus.publishOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:81>) | 81–81 | Implements publish outlinks for CrawlEventBus. |
| function | [CrawlEventBus.publishImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:84>) | 84–84 | Implements publish image for CrawlEventBus. |
| function | [CrawlEventBus.getPublishFailureCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:93>) | 93–93 | Returns publish failure count from CrawlEventBus state. |
| function | [CrawlEventBus.noop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/CrawlEventBus.java:104>) | 104–112 | Implements noop for CrawlEventBus; source operations include CrawlEventBus, publishPage, publishDiscoveredUrl, publishOutlinks, publishImage, getPublishFailureCount. |

## backend/src/main/java/com/vnsearch/crawler/bus/DiscoveredUrl.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/DiscoveredUrl.java:73>) | 73–86 | Validated discovery event carrying a filtered URL, crawl depth, source URL, and job identity. |
| function | [DiscoveredUrl.DiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/DiscoveredUrl.java:75>) | 75–85 | Validates discovered URL, host, and nonnegative depth. |

## backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageFound](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java:47>) | 47–108 | Immutable image metadata event including source page, dimensions, alt text, and optional byte fingerprint. |
| function | [ImageFound.ImageFound](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java:57>) | 57–65 | Validates page/image URLs and replaces a null alt-text value with an empty string. |
| function | [ImageFound.metadataOnly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java:68>) | 68–71 | Implements metadata only for ImageFound; source operations include ImageFound. |
| function | [ImageFound.isDownloaded](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java:91>) | 91–94 | Implements is downloaded for ImageFound. |
| function | [ImageFound.missingAlt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/ImageFound.java:104>) | 104–107 | Implements missing alt for ImageFound; source operations include isBlank. |

## backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [InProcessCrawlEventBus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:51>) | 51–177 | Dispatches events synchronously to registered handlers and isolates individual handler failures. |
| function | [InProcessCrawlEventBus.subscribePages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:66>) | 66–71 | Implements subscribe pages for InProcessCrawlEventBus; source operations include add. |
| function | [InProcessCrawlEventBus.subscribeDiscoveredUrls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:74>) | 74–79 | Implements subscribe discovered urls for InProcessCrawlEventBus; source operations include add. |
| function | [InProcessCrawlEventBus.subscribeOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:82>) | 82–87 | Implements subscribe outlinks for InProcessCrawlEventBus; source operations include add. |
| function | [InProcessCrawlEventBus.subscribeImages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:90>) | 90–95 | Implements subscribe images for InProcessCrawlEventBus; source operations include add. |
| function | [InProcessCrawlEventBus.publishPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:97>) | 97–116 | Implements publish page for InProcessCrawlEventBus; source operations include incrementAndGet, onPage, warn, handlerName, url. |
| function | [InProcessCrawlEventBus.publishDiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:118>) | 118–125 | Implements publish discovered url for InProcessCrawlEventBus; source operations include incrementAndGet, dispatch, url. |
| function | [InProcessCrawlEventBus.publishOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:127>) | 127–133 | Implements publish outlinks for InProcessCrawlEventBus; source operations include dispatch, sourceUrl. |
| function | [InProcessCrawlEventBus.publishImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:135>) | 135–142 | Implements publish image for InProcessCrawlEventBus; source operations include incrementAndGet, dispatch, imageUrl. |
| function | [InProcessCrawlEventBus.dispatch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:145>) | 145–154 | Implements dispatch for InProcessCrawlEventBus; source operations include accept, incrementAndGet, warn. |
| function | [InProcessCrawlEventBus.getPublishFailureCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:156>) | 156–159 | Returns publish failure count from InProcessCrawlEventBus state. |
| function | [InProcessCrawlEventBus.getPagesPublishedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:161>) | 161–163 | Returns pages published count from InProcessCrawlEventBus state. |
| function | [InProcessCrawlEventBus.getUrlsPublishedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:165>) | 165–167 | Returns urls published count from InProcessCrawlEventBus state. |
| function | [InProcessCrawlEventBus.getImagesPublishedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:169>) | 169–171 | Returns images published count from InProcessCrawlEventBus state. |
| function | [InProcessCrawlEventBus.pageHandlerCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/InProcessCrawlEventBus.java:174>) | 174–176 | Implements page handler count for InProcessCrawlEventBus; source operations include size. |

## backend/src/main/java/com/vnsearch/crawler/bus/OutlinksExtracted.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [OutlinksExtracted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/OutlinksExtracted.java:47>) | 47–70 | Complete outgoing-link event used to update stored documents before PageRank graph construction. |
| function | [OutlinksExtracted.OutlinksExtracted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/OutlinksExtracted.java:58>) | 58–63 | Validates source URL and normalizes/copies the outgoing-link list. |
| function | [OutlinksExtracted.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/OutlinksExtracted.java:66>) | 66–69 | Returns size from OutlinksExtracted state. |

## backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PageEvent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java:96>) | 96–161 | Validated page event carrying HTML, extracted text, host, depth, fingerprint, timestamp, and crawl job identity. |
| function | [PageEvent.PageEvent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java:117>) | 117–127 | Validates page URL, host, and nonnegative depth for the page event. |
| function | [PageEvent.htmlSizeBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java:138>) | 138–141 | Implements html size bytes for PageEvent; source operations include getBytes. |
| function | [PageEvent.withoutHtml](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java:151>) | 151–154 | Implements without html for PageEvent; source operations include PageEvent. |
| function | [PageEvent.toString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEvent.java:156>) | 156–160 | Implements to string for PageEvent; source operations include htmlSizeBytes. |

## backend/src/main/java/com/vnsearch/crawler/bus/PageEventHandler.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PageEventHandler](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEventHandler.java:36>) | 36–54 | Contract for consumers of crawled page events. |
| function | [PageEventHandler.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEventHandler.java:42>) | 42–42 | Implements on page for PageEventHandler. |
| function | [PageEventHandler.handlerName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/bus/PageEventHandler.java:51>) | 51–53 | Implements handler name for PageEventHandler; source operations include getClass, getSimpleName. |

## backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CheckpointCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:66>) | 66–239 | Periodically persists crawl snapshots and optional image metadata while isolating checkpoint failures. |
| function | [CheckpointCrawlListener.CheckpointCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:109>) | 109–111 | Constructs CheckpointCrawlListener and initializes its collaborators or state. |
| function | [CheckpointCrawlListener.CheckpointCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:131>) | 131–138 | Constructs CheckpointCrawlListener and initializes its collaborators or state. |
| function | [CheckpointCrawlListener.onPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:140>) | 140–161 | Implements on page crawled for CheckpointCrawlListener; source operations include pageNumber, isDueForCheckpoint, compareAndSet, debug, submit, write, set. |
| function | [CheckpointCrawlListener.onFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:168>) | 168–178 | Implements on finished for CheckpointCrawlListener; source operations include shutdown, awaitTermination, warn, currentThread, interrupt. |
| function | [CheckpointCrawlListener.isDueForCheckpoint](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:199>) | 199–202 | Implements is due for checkpoint for CheckpointCrawlListener; source operations include max. |
| function | [CheckpointCrawlListener.write](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:204>) | 204–233 | Implements write for CheckpointCrawlListener; source operations include currentTimeMillis, get, saveToJson, pathFor, size, info, warn, toString. |
| function | [CheckpointCrawlListener.getLastCheckpointPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CheckpointCrawlListener.java:236>) | 236–238 | Returns last checkpoint pages from CheckpointCrawlListener state. |

## backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ConsoleCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:16>) | 16–58 | Logs progress periodically and reports crawl completion and errors. |
| function | [ConsoleCrawlListener.ConsoleCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:22>) | 22–24 | Constructs ConsoleCrawlListener and initializes its collaborators or state. |
| function | [ConsoleCrawlListener.onPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:26>) | 26–34 | Implements on page crawled for ConsoleCrawlListener; source operations include pageNumber, maxPages, info, url, depth, outlinks, frontierSize, domainCount. |
| function | [ConsoleCrawlListener.onError](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:36>) | 36–39 | Implements on error for ConsoleCrawlListener; source operations include warn, getMessage. |
| function | [ConsoleCrawlListener.onDuplicateContent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:46>) | 46–49 | Implements on duplicate content for ConsoleCrawlListener; source operations include debug. |
| function | [ConsoleCrawlListener.onFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ConsoleCrawlListener.java:51>) | 51–57 | Implements on finished for ConsoleCrawlListener; source operations include info, format. |

## backend/src/main/java/com/vnsearch/crawler/ContentParser.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ContentParser](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentParser.java:29>) | 29–85 | Extracts document title, description, body text, and declared language from downloaded jsoup HTML. |
| function | [ContentParser.parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentParser.java:38>) | 38–47 | Dựng một WebDocument từ cây DOM đã tải. Tài liệu trả về chưa có docId (do CrawlerService gán sau) và chưa có outlink (do LinkExtractor điền sau, nếu trang vượt qua được bước kiểm tra trùng nội dung). |
| function | [ContentParser.extractDeclaredLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentParser.java:59>) | 59–70 | Ngôn ngữ mà trang tự khai , theo thứ tự ưu tiên → → og:locale. Đây mới chỉ là một gợi ý , không phải kết luận: rất nhiều mã nguồn website để mặc định lang="en" trên toàn bộ site kể cả trang tiếng Việt. LanguageFilter sẽ ghi đè trường này bằng kết quả nhận diện theo nội dung, và chỉ dùng tới giá trị khai báo khi trang quá ngắn để có bằng chứng nội dung. |
| function | [ContentParser.extractMetaDescription](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentParser.java:72>) | 72–78 | Implements ContentParser.extractMetaDescription; returns meta != null ? meta.attr("content").trim() : "". |
| function | [ContentParser.extractBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentParser.java:80>) | 80–84 | Implements ContentParser.extractBodyText; returns clone.body() != null ? clone.body().text().trim() : "". |

## backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ContentSeenFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:61>) | 61–148 | Deduplicates normalized body text by storing SHA-256 fingerprints in a concurrent exact set. |
| function | [ContentSeenFilter.seenBefore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:83>) | 83–94 | Atomically inserts a normalized body fingerprint into a concurrent set and reports whether it was already present; blank text is allowed through. |
| function | [ContentSeenFilter.fingerprint](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:97>) | 97–112 | Implements fingerprint for ContentSeenFilter; source operations include normalize, getInstance, digest, getBytes, StringBuilder, append, forDigit, toString, IllegalStateException. |
| function | [ContentSeenFilter.normalize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:115>) | 115–117 | Implements normalize for ContentSeenFilter; source operations include toLowerCase, replaceAll, trim. |
| function | [ContentSeenFilter.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:120>) | 120–122 | Returns size from ContentSeenFilter state. |
| function | [ContentSeenFilter.getDuplicateCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:125>) | 125–127 | Returns duplicate count from ContentSeenFilter state. |
| function | [ContentSeenFilter.getBlankSkippedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:130>) | 130–132 | Returns blank skipped count from ContentSeenFilter state. |
| function | [ContentSeenFilter.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentSeenFilter.java:135>) | 135–147 | Implements main for ContentSeenFilter; source operations include ContentSeenFilter, println, seenBefore, size, getDuplicateCount. |

## backend/src/main/java/com/vnsearch/crawler/ContentStorage.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ContentStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:39>) | 39–138 | Stores crawled documents by URL, attaches extracted outlinks, and saves or reloads the JSON corpus. |
| function | [ContentStorage.save](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:47>) | 47–49 | Lưu một tài liệu; trả về false nếu URL này đã có bản ghi (khi đó bản cũ được giữ nguyên). |
| function | [ContentStorage.applyOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:71>) | 71–83 | Gắn danh sách liên kết ra vào một tài liệu đã lưu. Vì sao outlinks tới SAU nội dung. Từ khi khối URL Extractor tách thành một Modular Service riêng, việc bóc liên kết không còn nằm trên đường chạy của crawler nữa: crawler lưu trang rồi đẩy lên bus, service bóc liên kết xong mới gửi ngược lại qua com.vnsearch.crawler.bus.OutlinksExtracted. Ở chế độ in-process việc gửi ngược đó xảy ra đồng bộ ngay trong cùng lời gọi; ở chế độ Kafka nó tới sau vài c… |
| function | [ContentStorage.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:85>) | 85–87 | Implements ContentStorage.size; returns byUrl.size(). |
| function | [ContentStorage.all](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:90>) | 90–92 | Bản sao danh sách tài liệu đã lưu. |
| function | [ContentStorage.saveToJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:109>) | 109–131 | Ghi danh sách tài liệu ra file JSON (Jackson), tạo thư mục cha nếu chưa có. Ghi qua tệp tạm rồi đổi tên, chứ không ghi thẳng. Corpus thật nặng vài chục MB nên việc ghi kéo dài cả giây. Ghi đè trực tiếp thì trong suốt khoảng đó tệp đích ở trạng thái dở dang, và một lần Ctrl+C hay mất điện đúng lúc sẽ để lại một tệp JSON cụt — mất luôn corpus CŨ vốn đang hoàn chỉnh, đổi lấy corpus mới cũng hỏng. Đổi tên là thao tác nguyên tử ở mức hệ tệp: tệp đích … |
| function | [ContentStorage.loadFromJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ContentStorage.java:133>) | 133–137 | Implements ContentStorage.loadFromJson; returns new ArrayList<>(List.of(docs)). |

## backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlConfig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:27>) | 27–179 | Immutable crawl settings validated through the nested Builder. |
| function | [CrawlConfig.CrawlConfig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:37>) | 37–45 | Constructs CrawlConfig and initializes its collaborators or state. |
| function | [CrawlConfig.builder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:47>) | 47–49 | Implements builder for CrawlConfig; source operations include Builder. |
| function | [CrawlConfig.maxDepth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:51>) | 51–53 | Implements max depth for CrawlConfig. |
| function | [CrawlConfig.maxPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:55>) | 55–57 | Implements max pages for CrawlConfig. |
| function | [CrawlConfig.threadCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:59>) | 59–61 | Implements thread count for CrawlConfig. |
| function | [CrawlConfig.excludedHostPrefixes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:68>) | 68–70 | Implements excluded host prefixes for CrawlConfig. |
| function | [CrawlConfig.allowedDomains](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:72>) | 72–74 | Implements allowed domains for CrawlConfig. |
| function | [CrawlConfig.maxDurationMinutes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:76>) | 76–78 | Implements max duration minutes for CrawlConfig. |
| function | [CrawlConfig.urlStoragePath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:84>) | 84–86 | Implements url storage path for CrawlConfig. |
| function | [CrawlConfig.toString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:88>) | 88–93 | Implements to string for CrawlConfig; source operations include size. |
| class | [CrawlConfig.Builder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:96>) | 96–178 | Immutable crawl settings validated through the nested Builder. |
| function | [CrawlConfig.Builder.Builder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:106>) | 106–107 | Constructs CrawlConfig.Builder and initializes its collaborators or state. |
| function | [CrawlConfig.Builder.maxDepth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:109>) | 109–112 | Implements max depth for CrawlConfig.Builder. |
| function | [CrawlConfig.Builder.maxPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:114>) | 114–117 | Implements max pages for CrawlConfig.Builder. |
| function | [CrawlConfig.Builder.threadCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:119>) | 119–122 | Implements thread count for CrawlConfig.Builder. |
| function | [CrawlConfig.Builder.allowedDomains](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:124>) | 124–127 | Implements allowed domains for CrawlConfig.Builder; source operations include of. |
| function | [CrawlConfig.Builder.excludedHostPrefixes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:137>) | 137–140 | Implements excluded host prefixes for CrawlConfig.Builder; source operations include of. |
| function | [CrawlConfig.Builder.maxDurationMinutes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:142>) | 142–145 | Implements max duration minutes for CrawlConfig.Builder. |
| function | [CrawlConfig.Builder.urlStoragePath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:152>) | 152–155 | Implements url storage path for CrawlConfig.Builder; source operations include isBlank. |
| function | [CrawlConfig.Builder.build](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlConfig.java:162>) | 162–177 | Implements build for CrawlConfig.Builder; source operations include IllegalArgumentException, CrawlConfig. |

## backend/src/main/java/com/vnsearch/crawler/CrawlerService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlerService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:100>) | 100–863 | Coordinates bounded concurrent crawling, document deduplication, storage, and page event publication. |
| function | [CrawlerService.CrawlerService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:246>) | 246–250 | Constructs CrawlerService and initializes its collaborators or state. |
| function | [CrawlerService.CrawlerService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:262>) | 262–264 | Constructs CrawlerService and initializes its collaborators or state. |
| function | [CrawlerService.CrawlerService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:270>) | 270–279 | Constructs CrawlerService and initializes its collaborators or state. |
| function | [CrawlerService.wireInProcessServices](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:296>) | 296–328 | Registers URL extraction, image collection, analytics, discovered-URL feedback, outlink updates, and optional image-store consumers exactly once. |
| function | [CrawlerService.acceptDiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:343>) | 343–348 | Adds a prefiltered discovery to the frontier without running the seen detector a second time. |
| function | [CrawlerService.acceptOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:351>) | 351–361 | Implements accept outlinks for CrawlerService; source operations include applyOutlinks, sourceUrl, outlinks, incrementAndGet. |
| function | [CrawlerService.addListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:364>) | 364–369 | Implements add listener for CrawlerService; source operations include add. |
| function | [CrawlerService.crawl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:372>) | 372–374 | Initializes session filters, replays stored URL history, restores old documents, seeds the frontier, runs worker threads, closes URL storage, and returns the corpus. |
| function | [CrawlerService.crawl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:395>) | 395–432 | Initializes session filters, replays stored URL history, restores old documents, seeds the frontier, runs worker threads, closes URL storage, and returns the corpus. |
| function | [CrawlerService.restore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:457>) | 457–495 | Restores old documents with dense reassigned ids, primes URL/body deduplication, then enqueues old outlinks at depth one. |
| function | [CrawlerService.seed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:505>) | 505–515 | Canonicalizes and filters seeds, marks them seen, and queues them at the seed priority even when already known. |
| function | [CrawlerService.runWorkers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:517>) | 517–541 | Implements run workers for CrawlerService; source operations include newFixedThreadPool, threadCount, CountDownLatch, submit, workerLoop, error, countDown, await, maxDurationMinutes, warn, get, currentThread, interrupt, shutdownN. |
| function | [CrawlerService.workerLoop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:563>) | 563–601 | Polls frontier tasks until the page limit or repeated idle observations, checks robots rules, and invokes page processing with active-worker accounting. |
| function | [CrawlerService.processPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:604>) | 604–676 | Downloads and parses one page, rejects unsupported languages and duplicate bodies, stores the document, assigns its id, and synchronously publishes a PageEvent. |
| function | [CrawlerService.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:679>) | 679–686 | Implements host of for CrawlerService; source operations include create, getHost, isBlank. |
| function | [CrawlerService.enqueue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:703>) | 703–712 | Implements enqueue for CrawlerService; source operations include accept, markSeenIfNew, addUrl. |
| function | [CrawlerService.notifyPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:714>) | 714–723 | Implements notify page crawled for CrawlerService; source operations include onPageCrawled, warn, getClass, getSimpleName. |
| function | [CrawlerService.notifyError](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:725>) | 725–733 | Implements notify error for CrawlerService; source operations include onError, warn, getClass, getSimpleName. |
| function | [CrawlerService.notifyDuplicateContent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:735>) | 735–743 | Implements notify duplicate content for CrawlerService; source operations include onDuplicateContent, warn, getClass, getSimpleName. |
| function | [CrawlerService.notifyForeignLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:745>) | 745–753 | Implements notify foreign language for CrawlerService; source operations include onForeignLanguage, warn, getClass, getSimpleName. |
| function | [CrawlerService.notifyFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:755>) | 755–763 | Implements notify finished for CrawlerService; source operations include onFinished, warn, getClass, getSimpleName. |
| function | [CrawlerService.getPagesCrawledCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:765>) | 765–767 | Returns pages crawled count from CrawlerService state. |
| function | [CrawlerService.getQueueSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:769>) | 769–771 | Returns queue size from CrawlerService state. |
| function | [CrawlerService.getBloomFilterBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:773>) | 773–775 | Returns bloom filter bits from CrawlerService state. |
| function | [CrawlerService.getDnsResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:780>) | 780–782 | Returns dns resolver from CrawlerService state. |
| function | [CrawlerService.getHtmlDownloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:784>) | 784–786 | Returns html downloader from CrawlerService state. |
| function | [CrawlerService.getUrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:788>) | 788–790 | Returns url filter from CrawlerService state. |
| function | [CrawlerService.getUrlSeenFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:792>) | 792–794 | Returns url seen filter from CrawlerService state. |
| function | [CrawlerService.snapshotDocuments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:802>) | 802–804 | Implements snapshot documents for CrawlerService; source operations include all. |
| function | [CrawlerService.getContentSeenFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:806>) | 806–808 | Returns content seen filter from CrawlerService state. |
| function | [CrawlerService.getLanguageFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:810>) | 810–812 | Returns language filter from CrawlerService state. |
| function | [CrawlerService.getEventBus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:817>) | 817–819 | Returns event bus from CrawlerService state. |
| function | [CrawlerService.getJobId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:821>) | 821–823 | Returns job id from CrawlerService state. |
| function | [CrawlerService.setJobId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:829>) | 829–833 | Updates job id on CrawlerService. |
| function | [CrawlerService.isInProcessMode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:836>) | 836–838 | Implements is in process mode for CrawlerService. |
| function | [CrawlerService.getUrlExtractorService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:841>) | 841–843 | Returns url extractor service from CrawlerService state. |
| function | [CrawlerService.getImageDownloadService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:845>) | 845–847 | Returns image download service from CrawlerService state. |
| function | [CrawlerService.getAnalyticsService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:849>) | 849–851 | Returns analytics service from CrawlerService state. |
| function | [CrawlerService.getOrphanOutlinksCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlerService.java:860>) | 860–862 | Returns orphan outlinks count from CrawlerService state. |

## backend/src/main/java/com/vnsearch/crawler/CrawlListener.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:23>) | 23–78 | Observer contract for crawl progress, errors, duplicate content, and completion. |
| function | [CrawlListener.onPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:26>) | 26–27 | Implements on page crawled for CrawlListener. |
| function | [CrawlListener.onError](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:30>) | 30–31 | Implements on error for CrawlListener. |
| function | [CrawlListener.onDuplicateContent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:41>) | 41–42 | Implements on duplicate content for CrawlListener. |
| function | [CrawlListener.onForeignLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:56>) | 56–57 | Implements on foreign language for CrawlListener. |
| function | [CrawlListener.onFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:60>) | 60–61 | Implements on finished for CrawlListener. |
| class | [CrawlListener.CrawlEvent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/CrawlListener.java:75>) | 75–77 | Observer contract for crawl progress, errors, duplicate content, and completion. |

## backend/src/main/java/com/vnsearch/crawler/DnsResolver.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DnsResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:50>) | 50–151 | Resolves hostnames with a bounded LRU cache and atomic hit/miss/failure counters. |
| function | [DnsResolver.DnsResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:61>) | 61–63 | Constructs DnsResolver and initializes its collaborators or state. |
| function | [DnsResolver.DnsResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:65>) | 65–67 | Constructs DnsResolver and initializes its collaborators or state. |
| function | [DnsResolver.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:74>) | 74–99 | Lowercases the hostname, returns an LRU hit when present, otherwise resolves through InetAddress and caches successful results. |
| function | [DnsResolver.resolveHostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:102>) | 102–104 | Implements resolve host of for DnsResolver; source operations include resolve, hostOf. |
| function | [DnsResolver.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:107>) | 107–113 | Implements host of for DnsResolver; source operations include create, getHost. |
| function | [DnsResolver.getCacheHits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:115>) | 115–117 | Returns cache hits from DnsResolver state. |
| function | [DnsResolver.getCacheMisses](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:119>) | 119–121 | Returns cache misses from DnsResolver state. |
| function | [DnsResolver.getResolveFailures](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:128>) | 128–130 | Returns resolve failures from DnsResolver state. |
| function | [DnsResolver.getCachedHostCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:132>) | 132–134 | Returns cached host count from DnsResolver state. |
| function | [DnsResolver.hitRate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:137>) | 137–140 | Implements hit rate for DnsResolver; source operations include get. |
| function | [DnsResolver.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/DnsResolver.java:143>) | 143–150 | Implements main for DnsResolver; source operations include DnsResolver, println, resolve, getCacheHits, getCacheMisses, printf, hitRate. |

## backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BackQueues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:73>) | 73–277 | Routes tasks to host-bound FIFO queues and schedules ready hosts through a min-heap of availability times. |
| function | [BackQueues.BackQueues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:104>) | 104–135 | Constructs BackQueues and initializes its collaborators or state. |
| function | [BackQueues.refillFrom](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:145>) | 145–155 | Drains front tasks into host-bound back queues until no free queue remains or the front tier empties. |
| function | [BackQueues.poll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:163>) | 163–186 | Extracts the ready host with the earliest availability, pops a FIFO task, updates its cooldown outside the heap, then reinserts a nonempty queue. |
| function | [BackQueues.earliestAvailableAt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:193>) | 193–195 | Implements earliest available at for BackQueues; source operations include isEmpty, peek. |
| function | [BackQueues.pendingCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:198>) | 198–200 | Implements pending count for BackQueues. |
| function | [BackQueues.boundHostCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:203>) | 203–205 | Implements bound host count for BackQueues; source operations include size. |
| function | [BackQueues.queueCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:207>) | 207–209 | Implements queue count for BackQueues; source operations include size. |
| function | [BackQueues.hostOfQueue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:212>) | 212–214 | Implements host of queue for BackQueues. |
| function | [BackQueues.nextFreeSlot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:219>) | 219–228 | Implements next free slot for BackQueues; source operations include isEmpty, peekFirst, pollFirst. |
| function | [BackQueues.fillSlot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:235>) | 235–250 | Implements fill slot for BackQueues; source operations include poll, get, host, push, bind. |
| function | [BackQueues.bind](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:252>) | 252–259 | Implements bind for BackQueues; source operations include equals, remove, put. |
| function | [BackQueues.push](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:261>) | 261–269 | Implements push for BackQueues; source operations include get, addLast, insert. |
| function | [BackQueues.markEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java:271>) | 271–276 | Implements mark empty for BackQueues; source operations include addLast. |

## backend/src/main/java/com/vnsearch/crawler/frontier/CrawlTask.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlTask](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/CrawlTask.java:21>) | 21–39 | URL frontier work item containing URL, host, and depth. |
| function | [CrawlTask.CrawlTask](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/CrawlTask.java:23>) | 23–33 | Validates nonblank URL/host and nonnegative crawl depth. |
| function | [CrawlTask.toString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/CrawlTask.java:35>) | 35–38 | Implements to string for CrawlTask. |

## backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DefaultPrioritizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:31>) | 31–79 | Maps crawl tasks to configured priority levels using URL/depth evidence. |
| function | [DefaultPrioritizer.DefaultPrioritizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:41>) | 41–43 | Initializes DefaultPrioritizer from its declared constructor arguments and validates inputs where required. |
| function | [DefaultPrioritizer.DefaultPrioritizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:45>) | 45–50 | Initializes DefaultPrioritizer from its declared constructor arguments and validates inputs where required. |
| function | [DefaultPrioritizer.levels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:52>) | 52–55 | Implements DefaultPrioritizer.levels; returns levels. |
| function | [DefaultPrioritizer.levelOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:57>) | 57–67 | Implements DefaultPrioritizer.levelOf; returns Math.max(0, Math.min(level, levels - 1)). |
| function | [DefaultPrioritizer.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java:70>) | 70–78 | Runs the DefaultPrioritizer standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FrontQueues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:35>) | 35–113 | Stores per-priority FIFO crawl tasks and delegates nonempty-level selection to a selector strategy. |
| function | [FrontQueues.FrontQueues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:48>) | 48–61 | Initializes FrontQueues from its declared constructor arguments and validates inputs where required. |
| function | [FrontQueues.add](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:64>) | 64–72 | O(1) — xếp một URL vào hàng đợi của mức tương ứng. |
| function | [FrontQueues.poll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:79>) | 79–95 | Lấy URL kế tiếp theo chính sách của FrontQueueSelector. @return null nếu mọi hàng đợi đều rỗng |
| function | [FrontQueues.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:97>) | 97–99 | Implements FrontQueues.isEmpty; returns total == 0. |
| function | [FrontQueues.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:101>) | 101–103 | Implements FrontQueues.size; returns total. |
| function | [FrontQueues.levels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:105>) | 105–107 | Implements FrontQueues.levels; returns queues.size(). |
| function | [FrontQueues.sizeOfLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java:110>) | 110–112 | Số URL đang chờ ở một mức — dùng cho thống kê và kiểm thử. |

## backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueueSelector.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FrontQueueSelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueueSelector.java:19>) | 19–30 | Defines selection of a nonempty priority queue for the crawl frontier. |
| function | [FrontQueueSelector.select](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueueSelector.java:29>) | 29–29 | Chọn một hàng đợi trước đang có phần tử. @param queueSizes số phần tử của từng hàng đợi, chỉ số 0 là mức ưu tiên cao nhất. Không được sửa mảng này. @return chỉ số hàng đợi được chọn, hoặc -1 nếu mọi hàng đợi đều rỗng |

## backend/src/main/java/com/vnsearch/crawler/frontier/Prioritizer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Prioritizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/Prioritizer.java:20>) | 20–35 | Defines the number of priority levels and the priority assigned to a crawl task. |
| function | [Prioritizer.levels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/Prioritizer.java:23>) | 23–23 | Số mức ưu tiên, cũng chính là số hàng đợi trước (front queue). |
| function | [Prioritizer.levelOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/Prioritizer.java:34>) | 34–34 | Xếp một URL vào một mức ưu tiên. @param url URL đã chuẩn hoá @param host host của URL, không null @param depth độ sâu BFS tính từ seed @param knownBacklinks số liên kết đã biết trỏ tới URL này @return mức trong khoảng [0, levels()), 0 là cao nhất |

## backend/src/main/java/com/vnsearch/crawler/frontier/StrictPrioritySelector.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [StrictPrioritySelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/StrictPrioritySelector.java:17>) | 17–28 | Chooses the highest-priority nonempty front queue by scanning priority levels. |
| function | [StrictPrioritySelector.select](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/StrictPrioritySelector.java:19>) | 19–27 | Implements StrictPrioritySelector.select; returns i. |

## backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:92>) | 92–321 | Synchronized two-tier URL scheduler combining priority queues and host politeness queues. |
| function | [UrlFrontier.UrlFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:135>) | 135–137 | Constructs UrlFrontier and initializes its collaborators or state. |
| function | [UrlFrontier.UrlFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:139>) | 139–142 | Constructs UrlFrontier and initializes its collaborators or state. |
| function | [UrlFrontier.UrlFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:150>) | 150–162 | Constructs UrlFrontier and initializes its collaborators or state. |
| function | [UrlFrontier.addUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:174>) | 174–199 | Canonicalizes the URL, derives host and priority, then deduplicates and inserts it under a shared frontier lock. |
| function | [UrlFrontier.nextUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:208>) | 208–235 | Refills host queues and polls the earliest ready host, sleeping outside the frontier lock when cooldowns prevent dispatch. |
| function | [UrlFrontier.sleepUntilNextSlot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:238>) | 238–244 | Implements sleep until next slot for UrlFrontier; source operations include earliestAvailableAt, min, max. |
| function | [UrlFrontier.releaseHost](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:246>) | 246–248 | Implements release host for UrlFrontier; source operations include computeIfPresent. |
| function | [UrlFrontier.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:250>) | 250–256 | Implements host of for UrlFrontier; source operations include create, getHost. |
| function | [UrlFrontier.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:258>) | 258–262 | Returns size from UrlFrontier state. |
| function | [UrlFrontier.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:264>) | 264–268 | Returns is empty from UrlFrontier state. |
| function | [UrlFrontier.domainCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:271>) | 271–275 | Implements domain count for UrlFrontier; source operations include size. |
| function | [UrlFrontier.getDroppedDueToCapacity](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:278>) | 278–282 | Returns dropped due to capacity from UrlFrontier state. |
| function | [UrlFrontier.frontQueueSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:285>) | 285–289 | Implements front queue size for UrlFrontier; source operations include size. |
| function | [UrlFrontier.backQueueSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:292>) | 292–296 | Implements back queue size for UrlFrontier; source operations include pendingCount. |
| function | [UrlFrontier.activeHostCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:299>) | 299–303 | Implements active host count for UrlFrontier; source operations include boundHostCount. |
| function | [UrlFrontier.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java:306>) | 306–320 | Implements main for UrlFrontier; source operations include UrlFrontier, DefaultPrioritizer, StrictPrioritySelector, addUrl, println, domainCount, nextUrl, size. |

## backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [WeightedRandomSelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:42>) | 42–122 | Chooses nonempty priority queues probabilistically from configured level weights to reduce starvation. |
| function | [WeightedRandomSelector.WeightedRandomSelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:55>) | 55–57 | Initializes WeightedRandomSelector from its declared constructor arguments and validates inputs where required. |
| function | [WeightedRandomSelector.WeightedRandomSelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:59>) | 59–61 | Initializes WeightedRandomSelector from its declared constructor arguments and validates inputs where required. |
| function | [WeightedRandomSelector.WeightedRandomSelector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:63>) | 63–68 | Initializes WeightedRandomSelector from its declared constructor arguments and validates inputs where required. |
| function | [WeightedRandomSelector.select](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:70>) | 70–102 | Implements WeightedRandomSelector.select; returns -1. |
| function | [WeightedRandomSelector.weightOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:104>) | 104–106 | Implements WeightedRandomSelector.weightOf; returns 1L << (levels - 1 - level). |
| function | [WeightedRandomSelector.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java:109>) | 109–121 | Runs the WeightedRandomSelector standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [HtmlDownloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:37>) | 37–257 | Downloads and parses HTML with bounded retries and explicit validation at each redirect. |
| function | [HtmlDownloader.HtmlDownloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:63>) | 63–65 | Constructs HtmlDownloader and initializes its collaborators or state. |
| function | [HtmlDownloader.HtmlDownloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:67>) | 67–69 | Constructs HtmlDownloader and initializes its collaborators or state. |
| function | [HtmlDownloader.HtmlDownloader](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:71>) | 71–81 | Constructs HtmlDownloader and initializes its collaborators or state. |
| function | [HtmlDownloader.download](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:93>) | 93–123 | Retries download attempts within a fixed bound, while immediately rejecting blocked targets and unresolved hosts. |
| function | [HtmlDownloader.fetchFollowingRedirects](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:158>) | 158–185 | Follows a bounded redirect chain manually and validates the target before every network request. |
| function | [HtmlDownloader.assertTargetAllowed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:194>) | 194–224 | Implements assert target allowed for HtmlDownloader; source operations include create, IOException, getScheme, equalsIgnoreCase, BlockedTargetException, getHost, isBlockedHostname, warn, resolve, isBlockedAddress, getHostAddress. |
| class | [HtmlDownloader.BlockedTargetException](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:233>) | 233–237 | Downloads and parses HTML with bounded retries and explicit validation at each redirect. |
| function | [HtmlDownloader.BlockedTargetException.BlockedTargetException](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:234>) | 234–236 | Constructs HtmlDownloader.BlockedTargetException and initializes its collaborators or state. |
| function | [HtmlDownloader.getDownloadedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:239>) | 239–241 | Returns downloaded count from HtmlDownloader state. |
| function | [HtmlDownloader.getFailedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:250>) | 250–252 | Returns failed count from HtmlDownloader state. |
| function | [HtmlDownloader.getRetryCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/HtmlDownloader.java:254>) | 254–256 | Returns retry count from HtmlDownloader state. |

## backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LanguageFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:76>) | 76–370 | Accepts supported Vietnamese/English content using declared-language and text evidence while recording language counts. |
| function | [LanguageFilter.accept](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:186>) | 186–209 | Nhánh quyết định của khối: trang này có được vào corpus không? Luôn ghi mã ngôn ngữ đã nhận diện vào tài liệu , kể cả khi loại — tài liệu được giữ thì mang theo nhãn dùng được về sau (lọc kết quả theo ngôn ngữ, chọn bộ tách từ đúng cho tiếng Anh và tiếng Việt). @return true nếu trang là tiếng Việt, tiếng Anh, hoặc quá ngắn để kết luận |
| function | [LanguageFilter.detect](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:220>) | 220–299 | Nhận diện ngôn ngữ của một đoạn văn bản. @param declaredLang giá trị đã chuẩn hoá (có thể null) — chỉ dùng khi bằng chứng nội dung không đủ @return #VIETNAMESE, #ENGLISH, #UNDETERMINED, #OTHER_LATIN, hoặc mã ngôn ngữ của hệ chữ ngoại lai |
| function | [LanguageFilter.normalizeLanguageTag](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:302>) | 302–316 | Rút thẻ ngôn ngữ chính từ : "en-US" -> "en". |
| function | [LanguageFilter.isViOrEn](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:318>) | 318–320 | Implements LanguageFilter.isViOrEn; returns VIETNAMESE.equals(code) \|\| ENGLISH.equals(code). |
| function | [LanguageFilter.getAcceptedVietnameseCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:322>) | 322–324 | Returns acceptedVietnamese.get() from LanguageFilter. |
| function | [LanguageFilter.getAcceptedEnglishCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:326>) | 326–328 | Returns acceptedEnglish.get() from LanguageFilter. |
| function | [LanguageFilter.getAcceptedUndeterminedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:331>) | 331–333 | Số trang được giữ vì quá ngắn để kết luận ngôn ngữ. |
| function | [LanguageFilter.getRejectedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:335>) | 335–337 | Returns rejected.get() from LanguageFilter. |
| function | [LanguageFilter.getRejectedByLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:340>) | 340–346 | Bảng "ngôn ngữ bị loại -> số trang", sắp giảm dần khi in ra báo cáo. |
| function | [LanguageFilter.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LanguageFilter.java:349>) | 349–369 | Runs the LanguageFilter standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/crawler/LinkExtractor.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LinkExtractor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LinkExtractor.java:42>) | 42–65 | Extracts absolute HTTP(S) links, canonicalizes URLs, and preserves discovery order while deduplicating. |
| function | [LinkExtractor.extract](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/LinkExtractor.java:45>) | 45–64 | Implements extract for LinkExtractor; source operations include canonicalize, select, absUrl, isBlank, startsWith, equals, add. |

## backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlAnalyticsService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:75>) | 75–286 | Consumes page/image events and accumulates Micrometer counters and per-host statistics. |
| function | [CrawlAnalyticsService.CrawlAnalyticsService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:108>) | 108–156 | Constructs CrawlAnalyticsService and initializes its collaborators or state. |
| function | [CrawlAnalyticsService.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:158>) | 158–189 | Implements on page for CrawlAnalyticsService; source operations include incrementAndGet, language, isBlank, computeIfAbsent, builder, tag, description, register, increment, record, htmlSizeBytes, bodyText, length, trackHost, host, u. |
| function | [CrawlAnalyticsService.onImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:199>) | 199–205 | Implements on image for CrawlAnalyticsService; source operations include increment, missingAlt, computeIfAbsent, pageUrl, LongAdder. |
| function | [CrawlAnalyticsService.trackHost](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:208>) | 208–227 | Implements track host for CrawlAnalyticsService; source operations include isBlank, get, increment, size, incrementAndGet, computeIfAbsent, LongAdder. |
| function | [CrawlAnalyticsService.handlerName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:229>) | 229–232 | Implements handler name for CrawlAnalyticsService. |
| function | [CrawlAnalyticsService.getPagesTotal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:236>) | 236–238 | Returns pages total from CrawlAnalyticsService state. |
| function | [CrawlAnalyticsService.getDistinctHostCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:240>) | 240–242 | Returns distinct host count from CrawlAnalyticsService state. |
| function | [CrawlAnalyticsService.getHostsDroppedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:245>) | 245–247 | Returns hosts dropped count from CrawlAnalyticsService state. |
| function | [CrawlAnalyticsService.getMaxDepthSeen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:249>) | 249–251 | Returns max depth seen from CrawlAnalyticsService state. |
| function | [CrawlAnalyticsService.topHosts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:261>) | 261–269 | Implements top hosts for CrawlAnalyticsService; source operations include entrySet, stream, sorted, comparingLong, getValue, sum, reversed, limit, max, collect, put, getKey. |
| function | [CrawlAnalyticsService.snapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:272>) | 272–280 | Implements snapshot for CrawlAnalyticsService; source operations include put, get, size, topHosts. |
| function | [CrawlAnalyticsService.languagesSeen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/CrawlAnalyticsService.java:283>) | 283–285 | Implements languages seen for CrawlAnalyticsService; source operations include keySet, stream, sorted, toList. |

## backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageDownloadService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:88>) | 88–453 | Parses image references and publishes metadata by default, with optional bounded guarded image downloads. |
| function | [ImageDownloadService.ImageDownloadService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:124>) | 124–127 | Constructs ImageDownloadService and initializes its collaborators or state. |
| function | [ImageDownloadService.ImageDownloadService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:129>) | 129–149 | Constructs ImageDownloadService and initializes its collaborators or state. |
| function | [ImageDownloadService.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:151>) | 151–197 | Reparses page HTML and scans img elements for unique canonical image candidates before publishing bounded metadata events. |
| function | [ImageDownloadService.resolveSource](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:229>) | 229–242 | Resolves lazy-image attributes in data-src, data-original, then src order against the document base URI. |
| function | [ImageDownloadService.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:250>) | 250–272 | Implements describe for ImageDownloadService; source operations include metadataOnly, url, host, fetchImage, incrementAndGet, addAndGet, ImageFound, sha256Hex, warn, getMessage, debug, toString. |
| function | [ImageDownloadService.fetchImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:281>) | 281–303 | Implements fetch image for ImageDownloadService; source operations include assertTargetAllowed, connect, userAgent, timeout, ignoreContentType, maxBodySize, min, followRedirects, execute, statusCode, IOException, bodyAsBytes. |
| function | [ImageDownloadService.assertTargetAllowed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:306>) | 306–331 | Implements assert target allowed for ImageDownloadService; source operations include create, BlockedImageException, getScheme, equalsIgnoreCase, getHost, isBlockedHostname, resolve, isBlockedAddress. |
| class | [ImageDownloadService.BlockedImageException](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:334>) | 334–338 | Parses image references and publishes metadata by default, with optional bounded guarded image downloads. |
| function | [ImageDownloadService.BlockedImageException.BlockedImageException](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:335>) | 335–337 | Constructs ImageDownloadService.BlockedImageException and initializes its collaborators or state. |
| function | [ImageDownloadService.hasImageExtension](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:348>) | 348–364 | Implements has image extension for ImageDownloadService; source operations include toLowerCase, indexOf, substring, endsWith. |
| function | [ImageDownloadService.parseDimension](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:367>) | 367–378 | Implements parse dimension for ImageDownloadService; source operations include isBlank, trim, replaceAll, isEmpty, parseInt. |
| function | [ImageDownloadService.sha256Hex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:380>) | 380–393 | Implements sha256 hex for ImageDownloadService; source operations include getInstance, digest, StringBuilder, append, forDigit, toString, IllegalStateException. |
| function | [ImageDownloadService.handlerName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:395>) | 395–398 | Implements handler name for ImageDownloadService. |
| function | [ImageDownloadService.isDownloadEnabled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:402>) | 402–404 | Implements is download enabled for ImageDownloadService. |
| function | [ImageDownloadService.getPagesProcessedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:406>) | 406–408 | Returns pages processed count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesFoundCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:410>) | 410–412 | Returns images found count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesMissingAltCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:414>) | 414–416 | Returns images missing alt count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesSkippedByExtensionCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:418>) | 418–420 | Returns images skipped by extension count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesOverPageLimitCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:422>) | 422–424 | Returns images over page limit count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesDownloadedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:426>) | 426–428 | Returns images downloaded count from ImageDownloadService state. |
| function | [ImageDownloadService.getImagesBlockedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:430>) | 430–432 | Returns images blocked count from ImageDownloadService state. |
| function | [ImageDownloadService.getDownloadFailureCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:434>) | 434–436 | Returns download failure count from ImageDownloadService state. |
| function | [ImageDownloadService.getBytesDownloadedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:438>) | 438–440 | Returns bytes downloaded count from ImageDownloadService state. |
| function | [ImageDownloadService.getMissingAltRate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:443>) | 443–446 | Returns missing alt rate from ImageDownloadService state. |
| function | [ImageDownloadService.getAverageImagesPerPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageDownloadService.java:449>) | 449–452 | Returns average images per page from ImageDownloadService state. |

## backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageQuality](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:65>) | 65–221 | Deterministically compares representative image candidates using content clues, dimensions, and stable tie breaks. |
| function | [ImageQuality.ImageQuality](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:105>) | 105–106 | Constructs ImageQuality and initializes its collaborators or state. |
| function | [ImageQuality.compare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:138>) | 138–159 | Implements compare for ImageQuality; source operations include tier, estimatedWidth, missingAlt. |
| function | [ImageQuality.isBetter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:162>) | 162–164 | Implements is better for ImageQuality; source operations include compare. |
| function | [ImageQuality.tier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:166>) | 166–182 | Implements tier for ImageQuality; source operations include imageUrl, toLowerCase, matcher, find, estimatedWidth. |
| function | [ImageQuality.estimatedWidth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:191>) | 191–209 | Implements estimated width for ImageQuality; source operations include declaredWidth, imageUrl, matcher, find, parseOrZero, group. |
| function | [ImageQuality.parseOrZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageQuality.java:211>) | 211–220 | Implements parse or zero for ImageQuality; source operations include parseInt. |

## backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:67>) | 67–168 | Reads and writes persisted image metadata snapshots through Jackson. |
| function | [ImageStorage.ImageStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:72>) | 72–73 | Constructs ImageStorage and initializes its collaborators or state. |
| function | [ImageStorage.pathFor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:91>) | 91–99 | Implements path for for ImageStorage; source operations include isBlank, IllegalArgumentException, endsWith, substring, length. |
| function | [ImageStorage.saveToJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:109>) | 109–133 | Implements save to json for ImageStorage; source operations include of, getParent, createDirectories, ObjectMapper, enable, resolveSibling, getFileName, writeValue, toFile, move. |
| function | [ImageStorage.loadFromJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:144>) | 144–148 | Implements load from json for ImageStorage; source operations include ObjectMapper, readValue, File, of. |
| function | [ImageStorage.loadQuietly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStorage.java:158>) | 158–167 | Implements load quietly for ImageStorage; source operations include exists, of, loadFromJson. |

## backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:70>) | 70–274 | Stores at most one best image per page with concurrent per-key updates and bounded page count. |
| function | [ImageStore.add](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:99>) | 99–138 | Atomically retains the better representative image per page using ConcurrentHashMap.compute and ImageQuality. |
| function | [ImageStore.forPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:153>) | 153–156 | Implements for page for ImageStore; source operations include get, of. |
| function | [ImageStore.forPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:172>) | 172–190 | Walks page URLs in ranking order, returns representative images up to a limit, and suppresses repeated image URLs. |
| function | [ImageStore.all](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:204>) | 204–206 | Implements all for ImageStore; source operations include values. |
| function | [ImageStore.addAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:219>) | 219–230 | Implements add all for ImageStore; source operations include add. |
| function | [ImageStore.pageCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:232>) | 232–234 | Returns page count from ImageStore state. |
| function | [ImageStore.imageCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:237>) | 237–239 | Returns image count from ImageStore state. |
| function | [ImageStore.getReplacedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:242>) | 242–244 | Returns replaced count from ImageStore state. |
| function | [ImageStore.getRejectedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:247>) | 247–249 | Returns rejected count from ImageStore state. |
| function | [ImageStore.getDroppedByPageLimitCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:251>) | 251–253 | Returns dropped by page limit count from ImageStore state. |
| function | [ImageStore.clear](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:256>) | 256–258 | Implements clear for ImageStore. |
| function | [ImageStore.snapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/ImageStore.java:261>) | 261–273 | Implements snapshot for ImageStore; source operations include put, size, get. |

## backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlExtractorService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:76>) | 76–226 | Consumes HTML page events, publishes complete outlinks, filters new discoveries, and sends URLs back to the frontier. |
| function | [UrlExtractorService.UrlExtractorService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:105>) | 105–117 | Constructs UrlExtractorService and initializes its collaborators or state. |
| function | [UrlExtractorService.onPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:119>) | 119–165 | Reparses event HTML, extracts and publishes full outlinks, then applies cheap URL rules and atomic seen checks before publishing each accepted child URL. |
| function | [UrlExtractorService.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:175>) | 175–182 | Implements host of for UrlExtractorService; source operations include create, getHost, isBlank. |
| function | [UrlExtractorService.handlerName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:184>) | 184–187 | Implements handler name for UrlExtractorService. |
| function | [UrlExtractorService.getPagesProcessedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:191>) | 191–193 | Returns pages processed count from UrlExtractorService state. |
| function | [UrlExtractorService.getLinksExtractedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:195>) | 195–197 | Returns links extracted count from UrlExtractorService state. |
| function | [UrlExtractorService.getLinksAcceptedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:199>) | 199–201 | Returns links accepted count from UrlExtractorService state. |
| function | [UrlExtractorService.getRejectedByFilterCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:203>) | 203–205 | Returns rejected by filter count from UrlExtractorService state. |
| function | [UrlExtractorService.getRejectedAsSeenCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:207>) | 207–209 | Returns rejected as seen count from UrlExtractorService state. |
| function | [UrlExtractorService.getPagesWithoutHtmlCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:211>) | 211–213 | Returns pages without html count from UrlExtractorService state. |
| function | [UrlExtractorService.getAverageOutlinksPerPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/modular/UrlExtractorService.java:222>) | 222–225 | Returns average outlinks per page from UrlExtractorService state. |

## backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MultiDomainCrawlRunner](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:60>) | 60–389 | Command-line multi-domain crawler supporting corpus continuation, image persistence, checkpoints, and reports. |
| function | [MultiDomainCrawlRunner.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:99>) | 99–214 | Implements main for MultiDomainCrawlRunner; source operations include parseInt, equalsIgnoreCase, of, exists, loadFromJson, printf, size, ImageStore, pathFor, loadQuietly, isEmpty, addAll, create, getHost, add, stripLanguageLabel,. |
| function | [MultiDomainCrawlRunner.concat](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:216>) | 216–220 | Implements concat for MultiDomainCrawlRunner; source operations include addAll, copyOf. |
| function | [MultiDomainCrawlRunner.distinctSeedHosts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:223>) | 223–232 | Implements distinct seed hosts for MultiDomainCrawlRunner; source operations include create, getHost, add, size. |
| function | [MultiDomainCrawlRunner.stripLanguageLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:243>) | 243–254 | Implements strip language label for MultiDomainCrawlRunner; source operations include indexOf, substring, toLowerCase, contains. |
| function | [MultiDomainCrawlRunner.printBlockStatistics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:260>) | 260–307 | Implements print block statistics for MultiDomainCrawlRunner; source operations include println, getDnsResolver, printf, getCachedHostCount, hitRate, getResolveFailures, getHtmlDownloader, getDownloadedCount, getRetryCount, getFailedCount, getLangu. |
| function | [MultiDomainCrawlRunner.printStatistics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:309>) | 309–382 | Implements print statistics for MultiDomainCrawlRunner; source operations include println, printf, size, stream, mapToInt, getOutlinks, sum, isEmpty, merge, hostOf, getUrl, entrySet, sorted, compare, getValue, forEach, getKey, getLanguage, is. |
| function | [MultiDomainCrawlRunner.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/MultiDomainCrawlRunner.java:385>) | 385–388 | Implements host of for MultiDomainCrawlRunner. |

## backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ProgressBarCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:44>) | 44–245 | Renders throttled crawl progress and completion statistics in the terminal. |
| function | [ProgressBarCrawlListener.ProgressBarCrawlListener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:77>) | 77–88 | Constructs ProgressBarCrawlListener and initializes its collaborators or state. |
| function | [ProgressBarCrawlListener.detectInteractive](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:95>) | 95–101 | Implements detect interactive for ProgressBarCrawlListener; source operations include getProperty, equalsIgnoreCase, console. |
| function | [ProgressBarCrawlListener.stdoutCharset](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:108>) | 108–121 | Implements stdout charset for ProgressBarCrawlListener; source operations include getProperty, forName. |
| function | [ProgressBarCrawlListener.onPageCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:123>) | 123–141 | Implements on page crawled for ProgressBarCrawlListener; source operations include pageNumber, maxPages, println, plainLine, currentTimeMillis, paint. |
| function | [ProgressBarCrawlListener.onError](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:149>) | 149–152 | Implements on error for ProgressBarCrawlListener; source operations include incrementAndGet. |
| function | [ProgressBarCrawlListener.onDuplicateContent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:154>) | 154–157 | Implements on duplicate content for ProgressBarCrawlListener; source operations include incrementAndGet. |
| function | [ProgressBarCrawlListener.onFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:159>) | 159–172 | Implements on finished for ProgressBarCrawlListener; source operations include clearLine, printf, formatDuration, get. |
| function | [ProgressBarCrawlListener.paint](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:175>) | 175–186 | Implements paint for ProgressBarCrawlListener; source operations include plainLine, colorLine, max, length, print, repeat, flush. |
| function | [ProgressBarCrawlListener.clearLine](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:188>) | 188–192 | Implements clear line for ProgressBarCrawlListener; source operations include print, repeat, flush. |
| function | [ProgressBarCrawlListener.plainLine](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:194>) | 194–196 | Implements plain line for ProgressBarCrawlListener; source operations include bar, stats. |
| function | [ProgressBarCrawlListener.colorLine](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:198>) | 198–200 | Implements color line for ProgressBarCrawlListener; source operations include bar, stats. |
| function | [ProgressBarCrawlListener.bar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:202>) | 202–209 | Implements bar for ProgressBarCrawlListener; source operations include maxPages, min, pageNumber, round, repeat, format. |
| function | [ProgressBarCrawlListener.stats](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:211>) | 211–226 | Implements stats for ProgressBarCrawlListener; source operations include pageNumber, max, maxPages, formatDuration, format, compact, frontierSize, domainCount, get. |
| function | [ProgressBarCrawlListener.compact](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:229>) | 229–234 | Implements compact for ProgressBarCrawlListener; source operations include toString, format. |
| function | [ProgressBarCrawlListener.formatDuration](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/ProgressBarCrawlListener.java:236>) | 236–244 | Implements format duration for ProgressBarCrawlListener; source operations include max, format. |

## backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RobotsTxtParser](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:32>) | 32–170 | Caches host robots rules and applies longest matching path-prefix rules for the configured user agent. |
| class | [RobotsTxtParser.Rule](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:34>) | 34–35 | Caches host robots rules and applies longest matching path-prefix rules for the configured user agent. |
| function | [RobotsTxtParser.isAllowed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:43>) | 43–57 | Implements is allowed for RobotsTxtParser; source operations include create, getScheme, getHost, getPort, computeIfAbsent, fetchAndParse, getRawPath, isEmpty, isPathAllowed. |
| function | [RobotsTxtParser.isPathAllowed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:60>) | 60–70 | Scans rules and applies the longest matching path prefix, allowing the path when no rule matches. |
| function | [RobotsTxtParser.parseForTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:73>) | 73–77 | Exercises the source behavior named parseForTest in a regression test. |
| function | [RobotsTxtParser.fetchAndParse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:79>) | 79–98 | Implements fetch and parse for RobotsTxtParser; source operations include newBuilder, uri, create, timeout, ofSeconds, GET, build, send, ofString, statusCode, parseInto, body, currentThread, interrupt. |
| function | [RobotsTxtParser.parseInto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:105>) | 105–155 | Implements parse into for RobotsTxtParser; source operations include split, trim, isEmpty, indexOf, substring, toLowerCase, equals, equalsIgnoreCase, add, Rule, addAll. |
| function | [RobotsTxtParser.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/RobotsTxtParser.java:158>) | 158–169 | Implements main for RobotsTxtParser; source operations include RobotsTxtParser, println, isAllowed. |

## backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SeedUrlValidator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:52>) | 52–191 | Validates HTTP crawl seeds and rejects blocked hostnames and nonpublic network addresses. |
| function | [SeedUrlValidator.SeedUrlValidator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:79>) | 79–80 | Constructs SeedUrlValidator and initializes its collaborators or state. |
| function | [SeedUrlValidator.validate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:88>) | 88–139 | Implements validate for SeedUrlValidator; source operations include isBlank, IllegalArgumentException, create, trim, getScheme, equalsIgnoreCase, getHost, isBlockedHostname, warn, getAllByName, isBlockedAddress, getHostAddress. |
| function | [SeedUrlValidator.isBlockedHostname](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:147>) | 147–153 | Implements is blocked hostname for SeedUrlValidator; source operations include isBlank, toLowerCase, contains, endsWith. |
| function | [SeedUrlValidator.isBlockedAddress](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:163>) | 163–171 | Implements is blocked address for SeedUrlValidator; source operations include isLoopbackAddress, isLinkLocalAddress, isSiteLocalAddress, isAnyLocalAddress, isMulticastAddress, isUniqueLocalIpv6, isCarrierGradeNat. |
| function | [SeedUrlValidator.isUniqueLocalIpv6](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:174>) | 174–177 | Implements is unique local ipv6 for SeedUrlValidator; source operations include getAddress. |
| function | [SeedUrlValidator.isCarrierGradeNat](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/SeedUrlValidator.java:184>) | 184–190 | Implements is carrier grade nat for SeedUrlValidator; source operations include getAddress. |

## backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlCanonicalizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java:36>) | 36–95 | Canonicalizes HTTP URLs while preserving query semantics. |
| function | [UrlCanonicalizer.UrlCanonicalizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java:38>) | 38–39 | Constructs UrlCanonicalizer and initializes its collaborators or state. |
| function | [UrlCanonicalizer.canonicalize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java:46>) | 46–89 | Implements canonicalize for UrlCanonicalizer; source operations include isBlank, stripFragment, trim, create, getScheme, getHost, toLowerCase, StringBuilder, append, getPort, equals, getRawPath, isEmpty, length, endsWith, substring,. |
| function | [UrlCanonicalizer.stripFragment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlCanonicalizer.java:91>) | 91–94 | Implements strip fragment for UrlCanonicalizer; source operations include indexOf, substring. |

## backend/src/main/java/com/vnsearch/crawler/UrlFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:36>) | 36–326 | Applies depth, scheme, host, file-extension, and robots rules before URL downloading. |
| function | [UrlFilter.UrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:134>) | 134–136 | Constructs UrlFilter and initializes its collaborators or state. |
| function | [UrlFilter.UrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:138>) | 138–141 | Constructs UrlFilter and initializes its collaborators or state. |
| function | [UrlFilter.UrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:143>) | 143–146 | Constructs UrlFilter and initializes its collaborators or state. |
| function | [UrlFilter.UrlFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:148>) | 148–159 | Constructs UrlFilter and initializes its collaborators or state. |
| function | [UrlFilter.accept](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:166>) | 166–210 | Implements accept for UrlFilter; source operations include incrementAndGet, isBlank, create, getScheme, equalsIgnoreCase, getHost, isAllowedDomain, hasExcludedHostPrefix, hasBlockedExtension, getRawPath. |
| function | [UrlFilter.isAllowedByRobots](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:217>) | 217–223 | Implements is allowed by robots for UrlFilter; source operations include isAllowed, incrementAndGet. |
| function | [UrlFilter.isAllowedDomain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:226>) | 226–237 | Implements is allowed domain for UrlFilter; source operations include isEmpty, toLowerCase, endsWith. |
| function | [UrlFilter.hasExcludedHostPrefix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:246>) | 246–257 | Implements has excluded host prefix for UrlFilter; source operations include isEmpty, toLowerCase, startsWith. |
| function | [UrlFilter.hasBlockedExtension](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:260>) | 260–272 | Implements has blocked extension for UrlFilter; source operations include isEmpty, lastIndexOf, substring, length, toLowerCase, contains. |
| function | [UrlFilter.getAcceptedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:274>) | 274–276 | Returns accepted count from UrlFilter state. |
| function | [UrlFilter.getRejectedByDepthCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:278>) | 278–280 | Returns rejected by depth count from UrlFilter state. |
| function | [UrlFilter.getRejectedBySchemeCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:282>) | 282–284 | Returns rejected by scheme count from UrlFilter state. |
| function | [UrlFilter.getRejectedByDomainCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:286>) | 286–288 | Returns rejected by domain count from UrlFilter state. |
| function | [UrlFilter.getRejectedByExtensionCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:290>) | 290–292 | Returns rejected by extension count from UrlFilter state. |
| function | [UrlFilter.getRejectedByHostPrefixCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:295>) | 295–297 | Returns rejected by host prefix count from UrlFilter state. |
| function | [UrlFilter.getRejectedByRobotsCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:299>) | 299–301 | Returns rejected by robots count from UrlFilter state. |
| function | [UrlFilter.getTotalRejectedCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:304>) | 304–307 | Returns total rejected count from UrlFilter state. |
| function | [UrlFilter.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlFilter.java:310>) | 310–325 | Implements main for UrlFilter; source operations include UrlFilter, of, println, accept, getAcceptedCount, getRejectedByDomainCount, getRejectedByExtensionCount, getRejectedByDepthCount, getRejectedBySchemeCount. |

## backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlSeenFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:38>) | 38–158 | Atomically checks and records discovered URLs using a Bloom filter and optional append-only URL storage. |
| function | [UrlSeenFilter.forMaxPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:74>) | 74–76 | Implements for max pages for UrlSeenFilter; source operations include disabled. |
| function | [UrlSeenFilter.forMaxPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:79>) | 79–84 | Implements for max pages for UrlSeenFilter; source operations include max, UrlSeenFilter, min. |
| function | [UrlSeenFilter.UrlSeenFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:86>) | 86–89 | Constructs UrlSeenFilter and initializes its collaborators or state. |
| function | [UrlSeenFilter.markSeenIfNew](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:97>) | 97–110 | Under a single lock, tests Bloom membership, sets membership bits for new URLs, counts them, and appends them to optional storage. |
| function | [UrlSeenFilter.seenBefore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:113>) | 113–120 | Implements seen before for UrlSeenFilter; source operations include isBlank, mightContain. |
| function | [UrlSeenFilter.replayFromStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:128>) | 128–137 | Implements replay from storage for UrlSeenFilter; source operations include replay, mightContain, add. |
| function | [UrlSeenFilter.getSeenCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:140>) | 140–144 | Returns seen count from UrlSeenFilter state. |
| function | [UrlSeenFilter.getNumBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:147>) | 147–149 | Returns num bits from UrlSeenFilter state. |
| function | [UrlSeenFilter.getNumHashes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:151>) | 151–153 | Returns num hashes from UrlSeenFilter state. |
| function | [UrlSeenFilter.getUrlStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlSeenFilter.java:155>) | 155–157 | Returns url storage from UrlSeenFilter state. |

## backend/src/main/java/com/vnsearch/crawler/UrlStorage.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:47>) | 47–156 | Buffered append-only URL persistence with replay and a disabled no-op implementation. |
| function | [UrlStorage.UrlStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:58>) | 58–60 | Constructs UrlStorage and initializes its collaborators or state. |
| function | [UrlStorage.disabled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:63>) | 63–65 | Implements disabled for UrlStorage; source operations include UrlStorage. |
| function | [UrlStorage.file](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:68>) | 68–73 | Implements file for UrlStorage; source operations include IllegalArgumentException, UrlStorage. |
| function | [UrlStorage.isEnabled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:75>) | 75–77 | Implements is enabled for UrlStorage. |
| function | [UrlStorage.getPath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:79>) | 79–81 | Returns path from UrlStorage state. |
| function | [UrlStorage.getWrittenCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:83>) | 83–87 | Returns written count from UrlStorage state. |
| function | [UrlStorage.append](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:94>) | 94–115 | Implements append for UrlStorage; source operations include isBlank, getParent, createDirectories, newBufferedWriter, write, newLine, warn, getMessage. |
| function | [UrlStorage.replay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:123>) | 123–139 | Implements replay for UrlStorage; source operations include exists, readAllLines, isBlank, accept, trim, warn, getMessage. |
| function | [UrlStorage.close](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/crawler/UrlStorage.java:141>) | 141–155 | Implements close for UrlStorage; source operations include flush, warn, getMessage. |

## backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BloomFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:44>) | 44–163 | Probabilistic string membership filter using packed long-array bits and double hashing. |
| function | [BloomFilter.BloomFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:50>) | 50–64 | Constructs BloomFilter and initializes its collaborators or state. |
| function | [BloomFilter.BloomFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:67>) | 67–71 | Constructs BloomFilter and initializes its collaborators or state. |
| function | [BloomFilter.getNumBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:73>) | 73–75 | Returns num bits from BloomFilter state. |
| function | [BloomFilter.getNumHashes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:77>) | 77–79 | Returns num hashes from BloomFilter state. |
| function | [BloomFilter.add](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:82>) | 82–89 | Hashes the string twice and sets numHashes positions in a packed bit array. |
| function | [BloomFilter.mightContain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:96>) | 96–106 | Hashes the string twice and checks every required bit; a missing bit proves absence. |
| function | [BloomFilter.indexFor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:108>) | 108–111 | Implements index for for BloomFilter; source operations include return, floorMod. |
| function | [BloomFilter.setBit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:113>) | 113–115 | Updates bit on BloomFilter. |
| function | [BloomFilter.getBit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:117>) | 117–119 | Returns bit from BloomFilter state. |
| function | [BloomFilter.hash1](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:125>) | 125–133 | Implements hash1 for BloomFilter; source operations include getBytes. |
| function | [BloomFilter.hash2](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:139>) | 139–149 | Implements hash2 for BloomFilter; source operations include length, charAt. |
| function | [BloomFilter.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/BloomFilter.java:152>) | 152–162 | Implements main for BloomFilter; source operations include BloomFilter, println, getNumBits, getNumHashes, add, mightContain. |

## backend/src/main/java/com/vnsearch/datastructure/LRUCache.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LRUCache](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:42>) | 42–158 | Synchronized generic cache combining a hash map and doubly linked recency list. |
| class | [LRUCache.Node](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:44>) | 44–54 | Synchronized generic cache combining a hash map and doubly linked recency list. |
| function | [LRUCache.Node.Node](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:50>) | 50–53 | Constructs LRUCache.Node and initializes its collaborators or state. |
| function | [LRUCache.LRUCache](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:62>) | 62–72 | Constructs LRUCache and initializes its collaborators or state. |
| function | [LRUCache.get](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:75>) | 75–87 | Returns  from LRUCache state. |
| function | [LRUCache.put](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:90>) | 90–110 | Implements put for LRUCache; source operations include writeLock, lock, get, moveToFront, addToFront, size, removeNode, remove, unlock. |
| function | [LRUCache.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:112>) | 112–119 | Returns size from LRUCache state. |
| function | [LRUCache.containsKey](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:121>) | 121–128 | Implements contains key for LRUCache; source operations include readLock, lock, unlock. |
| function | [LRUCache.addToFront](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:130>) | 130–135 | Implements add to front for LRUCache. |
| function | [LRUCache.removeNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:137>) | 137–140 | Implements remove node for LRUCache. |
| function | [LRUCache.moveToFront](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:142>) | 142–145 | Implements move to front for LRUCache; source operations include removeNode, addToFront. |
| function | [LRUCache.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/LRUCache.java:148>) | 148–157 | Implements main for LRUCache; source operations include put, println, get. |

## backend/src/main/java/com/vnsearch/datastructure/MinHeap.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MinHeap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:52>) | 52–241 | Generic binary min-heap supporting insertion, extraction, replacement, and linear-time heap construction. |
| function | [MinHeap.MinHeap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:57>) | 57–60 | Constructs MinHeap and initializes its collaborators or state. |
| function | [MinHeap.MinHeap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:66>) | 66–70 | Constructs MinHeap and initializes its collaborators or state. |
| function | [MinHeap.heapify](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:73>) | 73–78 | Implements heapify for MinHeap; source operations include size, siftDown. |
| function | [MinHeap.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:80>) | 80–82 | Returns size from MinHeap state. |
| function | [MinHeap.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:84>) | 84–86 | Returns is empty from MinHeap state. |
| function | [MinHeap.peek](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:89>) | 89–94 | Implements peek for MinHeap; source operations include isEmpty, NoSuchElementException, get. |
| function | [MinHeap.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:97>) | 97–100 | Implements insert for MinHeap; source operations include add, siftUp, size. |
| function | [MinHeap.extractMin](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:103>) | 103–114 | Implements extract min for MinHeap; source operations include isEmpty, NoSuchElementException, get, remove, size, set, siftDown. |
| function | [MinHeap.siftUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:121>) | 121–133 | Implements sift up for MinHeap; source operations include get, compare, set. |
| function | [MinHeap.siftDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:140>) | 140–162 | Implements sift down for MinHeap; source operations include size, get, compare, set. |
| function | [MinHeap.topK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:187>) | 187–219 | Implements top k for MinHeap; source operations include isEmpty, min, size, add, compare, peek, extractMin, insert, reverse. |
| function | [MinHeap.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/MinHeap.java:222>) | 222–240 | Implements main for MinHeap; source operations include naturalOrder, asList, insert, print, isEmpty, extractMin, println, peek, topK. |

## backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SparseMatrix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:49>) | 49–246 | Builds sparse rows in adjacency-list form, freezes them to CSR primitive arrays, and multiplies vectors for PageRank. |
| class | [Entry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:51>) | 51–59 | Nested source-declared Entry data or strategy type used by SparseMatrix. |
| function | [Entry.Entry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:55>) | 55–58 | Stores the column and value of one mutable sparse-row entry. |
| function | [SparseMatrix.SparseMatrix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:72>) | 72–79 | Initializes SparseMatrix from its declared constructor arguments and validates inputs where required. |
| function | [SparseMatrix.getRows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:81>) | 81–83 | Returns rows from SparseMatrix. |
| function | [SparseMatrix.getCols](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:85>) | 85–87 | Returns cols from SparseMatrix. |
| function | [SparseMatrix.isFrozen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:90>) | 90–92 | Đã đông cứng sang CSR chưa. |
| function | [SparseMatrix.set](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:104>) | 104–112 | O(1) khấu hao — thêm một phần tử khác 0 vào vị trí (row, col). Lưu ý về ngữ nghĩa: đây là phép THÊM, không phải phép GÁN ĐÈ. Gọi hai lần cùng một (row, col) sẽ tạo HAI mục, và #multiply cộng cả hai. Người gọi (PageRankService) đảm bảo không trùng nhờ LinkExtractor đã khử trùng outlink bằng LinkedHashSet. @throws IllegalStateException nếu ma trận đã bị đông cứng |
| function | [SparseMatrix.freeze](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:122>) | 122–148 | Converts mutable row adjacency lists into CSR row-pointer, column-index and value arrays and releases row objects. |
| function | [SparseMatrix.multiply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:157>) | 157–168 | Checks vector dimension and delegates multiplication to CSR or adjacency-list traversal. |
| function | [SparseMatrix.multiplyCsr](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:174>) | 174–183 | Nhân trên CSR: hai mảng nguyên thuỷ liên tục, không dereference object nào trong vòng lặp nóng. |
| function | [SparseMatrix.multiplyAdjacencyList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:185>) | 185–193 | Implements SparseMatrix.multiplyAdjacencyList; executes the source-defined multiplyAdjacencyList operation. |
| function | [SparseMatrix.nnz](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:196>) | 196–205 | Tổng số phần tử khác 0 (nnz) — dùng để báo cáo độ thưa trong DSA-REPORT. |
| function | [SparseMatrix.density](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:208>) | 208–211 | Độ thưa nnz/(rows*cols) — càng nhỏ thì biểu diễn thưa càng có lợi. |
| function | [SparseMatrix.estimatedBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:214>) | 214–223 | Ước lượng bộ nhớ theo chế độ hiện tại, dùng để báo cáo. |
| function | [SparseMatrix.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SparseMatrix.java:226>) | 226–245 | Runs the SparseMatrix standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SyllableTrie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:63>) | 63–302 | Interns syllables and stores trie transitions in primitive arrays and an open-addressed long-key hash table for segmentation. |
| function | [SyllableTrie.SyllableTrie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:98>) | 98–100 | Initializes SyllableTrie from its declared constructor arguments and validates inputs where required. |
| function | [SyllableTrie.SyllableTrie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:106>) | 106–113 | Initializes SyllableTrie from its declared constructor arguments and validates inputs where required. |
| function | [SyllableTrie.tableSizeFor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:116>) | 116–122 | Luy thua cua 2 nho nhat khong nho hon n (toi thieu 16). |
| function | [SyllableTrie.hash](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:134>) | 134–142 | Tron bit cua khoa truoc khi lay du. Khoa cua ta la (nutCha 32 bit cao — chinh la nut cha — bi vut di hoan toan : moi canh xuat phat tu cung mot am tiet se do vao cung mot o, bat ke cha la ai. Am tiet pho bien nhu "cua" xuat hien duoi hang nghin nut cha khac nhau, va tat ca se xep thanh mot chuoi tham do dai — bien O(1) thanh O(n). Ham tron cua splitmix64 rai anh huong cua ca 64 bit len cac bit thap. |
| function | [SyllableTrie.edgeKey](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:144>) | 144–146 | Implements SyllableTrie.edgeKey; returns ((long) parent << 32) \| (syllableId & 0xFFFFFFFFL). |
| function | [SyllableTrie.intern](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:154>) | 154–162 | Tra id cua mot am tiet, cap id moi neu chua tung gap. Chi dung khi NAP tu dien. Luc tra cuu hay dung #idOf de tranh lam phinh bang bang nhung am tiet chi xuat hien trong van ban dau vao. |
| function | [SyllableTrie.idOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:165>) | 165–168 | Id cua am tiet, hoac #NONE neu tu dien chua bao gio thay am tiet nay. |
| function | [SyllableTrie.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:176>) | 176–188 | Them mot tu vao trie. @param syllables cac am tiet cua tu, theo thu tu @param wordWeight trong so cua tu; phai &gt; 0 vi 0 la dau hieu "khong phai tu" |
| function | [SyllableTrie.childOrCreate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:191>) | 191–208 | Tim canh; neu chua co thi tao nut moi. |
| function | [SyllableTrie.allocateNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:210>) | 210–218 | Implements SyllableTrie.allocateNode; returns nodeCount++. |
| function | [SyllableTrie.growEdgeTable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:220>) | 220–239 | Implements SyllableTrie.growEdgeTable; executes the source-defined growEdgeTable operation. |
| function | [SyllableTrie.root](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:242>) | 242–244 | Nut goc. |
| function | [SyllableTrie.child](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:253>) | 253–269 | Con cua node theo canh syllableId, hoac #NONE. Tra ve #NONE co nghia manh hon "khong phai tu": khong co tu nao trong tu dien bat dau bang tien to nay , nen ben goi cat nhanh duoc ngay. Do la thong tin ma HashSet khong bao gio cung cap. |
| function | [SyllableTrie.weightAt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:272>) | 272–274 | Trong so cua tu ket thuc tai node; 0 neu nut nay khong ket thuc tu nao. |
| function | [SyllableTrie.isWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:277>) | 277–279 | true neu co mot tu ket thuc dung tai node. |
| function | [SyllableTrie.syllableCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:282>) | 282–284 | So am tiet phan biet da noi suy. |
| function | [SyllableTrie.nodeCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:287>) | 287–289 | So nut cua trie (ke ca nut goc). |
| function | [SyllableTrie.edgeCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:292>) | 292–294 | So canh cua trie. |
| function | [SyllableTrie.approximateBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/SyllableTrie.java:297>) | 297–301 | Uoc luong bo nho cua hai bang mang phang, tinh bang byte — dung cho bao cao. |

## backend/src/main/java/com/vnsearch/datastructure/Trie.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Trie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:53>) | 53–253 | Stores character prefixes and word frequencies, protects access with a read/write lock, and ranks matching completions with MinHeap. |
| class | [TrieNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:55>) | 55–64 | Nested source-declared TrieNode data or strategy type used by Trie. |
| class | [WordFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:66>) | 66–74 | Nested source-declared WordFrequency data or strategy type used by Trie. |
| function | [WordFrequency.WordFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:70>) | 70–73 | Stores a completion display word and its frequency. |
| function | [Trie.clear](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:85>) | 85–92 | O(1) - xoá sạch trie, dùng khi dựng lại gợi ý sau mỗi lần reindex. Chỉ cần bỏ tham chiếu tới gốc cũ là toàn bộ cây con trở thành rác và được bộ gom rác thu hồi — không cần duyệt để giải phóng từng node. |
| function | [Trie.normalize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:94>) | 94–96 | Implements Trie.normalize; returns Normalizer.normalize(s, Normalizer.Form.NFC). |
| function | [Trie.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:99>) | 99–101 | O(L) - them mot tu vao trie, tang frequency neu da ton tai. |
| function | [Trie.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:119>) | 119–138 | O(L) - them mot muc voi KHOA TRA CUU tach roi khoi CHUOI HIEN THI. Vi sao can tach: nguoi Viet thuong go khong dau tren ban phim quoc te, nen prefix "cong" phai tim ra duoc goi y "cong nghe" co dau. Ma Trie khop tien to theo TUNG KY TU chinh xac, nen "cong" khong bao gio di toi duoc nhanh cua "cong nghe". Giai phap: chen cung mot muc hai lan - mot lan duoi khoa co dau, mot lan duoi khoa khong dau - nhung ca hai node deu ghi nho cung mot chuoi hie… |
| function | [Trie.search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:141>) | 141–153 | O(L) - kiem tra tu co ton tai chinh xac trong trie khong. |
| function | [Trie.startsWith](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:156>) | 156–166 | O(L) - kiem tra co tu nao bat dau bang prefix nay khong. |
| function | [Trie.findNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:168>) | 168–177 | Implements Trie.findNode; returns null. |
| function | [Trie.getSuggestions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:184>) | 184–227 | Walks a prefix subtree, copies all candidate words, deduplicates display labels and selects the highest-frequency completions. |
| function | [Trie.collectWords](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:229>) | 229–239 | Implements Trie.collectWords; executes the source-defined collectWords operation. |
| function | [Trie.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/datastructure/Trie.java:242>) | 242–252 | Runs the Trie standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EvaluationHarness](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:31>) | 31–111 | Runs the same query parser, candidate resolver, and result ranker used by the service for evaluation experiments. |
| class | [RankingConfig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:39>) | 39–64 | Nested source-declared RankingConfig data or strategy type used by EvaluationHarness. |
| function | [RankingConfig.of](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:51>) | 51–63 | Composes an evaluation scorer from base relevance plus enabled PageRank/title decorators. |
| function | [EvaluationHarness.EvaluationHarness](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:71>) | 71–73 | Initializes EvaluationHarness from its declared constructor arguments and validates inputs where required. |
| function | [EvaluationHarness.EvaluationHarness](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:75>) | 75–80 | Initializes EvaluationHarness from its declared constructor arguments and validates inputs where required. |
| function | [EvaluationHarness.search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:88>) | 88–104 | Chay truy van va tra ve danh sach URL da xep hang (dai toi da topN). Tra ve URL thay vi docId de khop voi cach qrels duoc luu — docId doi sau moi lan crawl lai, URL thi khong. |
| function | [EvaluationHarness.candidateCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationHarness.java:107>) | 107–110 | So ung vien khop truy van truoc khi cat top-N — dung de bao cao do bao phu. |

## backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EvaluationMetrics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:28>) | 28–225 | Computes precision, recall, AP/MAP, graded nDCG, reciprocal rank, success and F1 from ranked results and relevance labels. |
| function | [EvaluationMetrics.EvaluationMetrics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:30>) | 30–31 | Initializes EvaluationMetrics from its declared constructor arguments and validates inputs where required. |
| function | [EvaluationMetrics.gradeOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:36>) | 36–39 | Implements EvaluationMetrics.gradeOf; returns grade == null ? 0 : grade. |
| function | [EvaluationMetrics.isRelevant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:41>) | 41–43 | Implements EvaluationMetrics.isRelevant; returns gradeOf(qrels, url) >= RELEVANT_THRESHOLD. |
| function | [EvaluationMetrics.precisionAtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:54>) | 54–66 | Precision@k — trong k kết quả đầu, bao nhiêu phần là liên quan. Mẫu số luôn là k chứ không phải min(k, số kết quả trả về), theo đúng quy ước TREC. Lý do: một hệ thống trả về 3 kết quả đúng cả 3 KHÔNG nên được chấm P@10 = 1,0 ngang với hệ thống trả đủ 10 kết quả đúng cả 10 — việc trả về quá ít kết quả tự nó đã là một khiếm khuyết và phải bị phạt. |
| function | [EvaluationMetrics.recallAtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:73>) | 73–86 | Recall@k — trong toàn bộ tài liệu liên quan đã biết, hệ thống lấy được bao nhiêu phần trong k kết quả đầu. Trả về 0 nếu không có tài liệu liên quan nào được gán nhãn (không xác định được). |
| function | [EvaluationMetrics.countRelevant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:89>) | 89–91 | Số tài liệu được gán nhãn là liên quan cho một truy vấn. |
| function | [EvaluationMetrics.averagePrecision](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:102>) | 102–116 | Average Precision — trung bình của Precision@i tại MỌI vị trí i có tài liệu liên quan, chia cho tổng số tài liệu liên quan. Đây là độ đo nhạy với THỨ TỰ: đưa tài liệu đúng lên vị trí 1 được điểm cao hơn hẳn đưa nó xuống vị trí 10, trong khi P@10 thì không phân biệt. Chia cho tổng số tài liệu liên quan (chứ không phải số tài liệu liên quan tìm được) để hệ thống bỏ sót vẫn bị phạt. |
| function | [EvaluationMetrics.meanAveragePrecision](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:119>) | 119–121 | Mean Average Precision — trung bình cộng của AP trên toàn bộ bộ truy vấn. |
| function | [EvaluationMetrics.ndcgAtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:139>) | 139–158 | nDCG@k — Normalized Discounted Cumulative Gain, độ đo duy nhất ở đây tận dụng được mức độ liên quan nhiều bậc (0/1/2) thay vì chỉ nhị phân. DCG@k = Σ (2^rel_i − 1) / log2(i + 1), chuẩn hoá bằng cách chia cho IDCG@k là DCG của thứ tự lý tưởng (sắp mọi nhãn giảm dần). Kết quả luôn nằm trong [0, 1] nên so sánh được giữa các truy vấn có số tài liệu liên quan khác nhau. Dùng độ lợi HÀM MŨ 2^rel − 1 thay vì tuyến tính rel: với thang 0/1/2 thì tài liệu … |
| function | [EvaluationMetrics.gain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:160>) | 160–162 | Implements EvaluationMetrics.gain; returns Math.pow(2, grade) - 1. |
| function | [EvaluationMetrics.discount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:165>) | 165–167 | Hệ số chiết khấu theo vị trí (i tính từ 0): log2(i + 2) = log2(hạng + 1). |
| function | [EvaluationMetrics.reciprocalRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:177>) | 177–184 | Reciprocal Rank — nghịch đảo thứ hạng của tài liệu liên quan ĐẦU TIÊN, trả về 0 nếu không có tài liệu liên quan nào trong danh sách. Đây là độ đo phù hợp nhất cho bài toán known-item search (tìm đúng một tài liệu đã biết trước): người dùng chỉ cần một kết quả đúng, và điều duy nhất quan trọng là nó nằm ở hạng bao nhiêu. |
| function | [EvaluationMetrics.reciprocalRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:187>) | 187–190 | Reciprocal Rank cho trường hợp chỉ có duy nhất một tài liệu đích. |
| function | [EvaluationMetrics.meanReciprocalRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:193>) | 193–195 | Mean Reciprocal Rank — trung bình cộng RR trên toàn bộ bộ truy vấn. |
| function | [EvaluationMetrics.successAtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:202>) | 202–205 | Success@k — tài liệu đích có nằm trong k kết quả đầu không (1 hoặc 0). Trung bình trên bộ truy vấn cho biết tỷ lệ truy vấn mà người dùng tìm thấy thứ mình cần ngay trang đầu. |
| function | [EvaluationMetrics.f1AtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:208>) | 208–212 | F1@k — trung bình điều hoà của Precision@k và Recall@k. |
| function | [EvaluationMetrics.mean](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationMetrics.java:215>) | 215–224 | Trung bình cộng, trả về 0 cho tập rỗng. |

## backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EvaluationRunner](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:41>) | 41–675 | Compares relevance configurations on known-item queries, reports metrics and paired significance tests, and renders evaluation reports. |
| function | [EvaluationRunner.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:48>) | 48–102 | Runs the EvaluationRunner standalone demonstration or evaluation entry point declared in this source file. |
| function | [EvaluationRunner.analyseScoreScales](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:112>) | 112–197 | Đo ĐỘ LỚN THỰC TẾ của từng thành phần điểm trước khi nhân trọng số. Công thức alpha*tfidf + beta*pageRank + gamma*titleBonus ngầm giả định ba đại lượng có cùng thang đo — nếu không thì trọng số không còn phản ánh mức đóng góp thật. Đây là phép kiểm tra bắt buộc trước khi diễn giải bất kỳ kết luận nào về bộ trọng số. |
| function | [EvaluationRunner.buildIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:208>) | 208–216 | Implements EvaluationRunner.buildIndex; returns index. |
| function | [EvaluationRunner.buildConfigs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:223>) | 223–247 | Các cấu hình đem so sánh. Cố ý thiết kế theo kiểu ablation : mỗi cấu hình chỉ khác cấu hình nền đúng một yếu tố, để chênh lệch quan sát được quy được về đúng yếu tố đó. |
| class | [ConfigResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:256>) | 256–258 | Nested source-declared ConfigResult data or strategy type used by EvaluationRunner. |
| function | [EvaluationRunner.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:261>) | 261–292 | Implements EvaluationRunner.evaluate; executes the source-defined evaluate operation. |
| function | [EvaluationRunner.renderSignificanceSection](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:303>) | 303–351 | Bảng kiểm định ý nghĩa thống kê cho các cặp cấu hình đáng so sánh nhất. Chỉ kiểm định những cặp đã có giả thuyết từ trước , không kiểm định tất cả các cặp. Lý do là vấn đề so sánh bội : chạy 13 cấu hình cho 78 cặp, và ở mức α = 0,05 thì trung bình có ~4 cặp đạt "có ý nghĩa" thuần tuý do ngẫu nhiên. Chọn trước một số ít cặp cần trả lời là cách phòng vệ rẻ nhất và trung thực nhất. |
| function | [EvaluationRunner.findByLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:353>) | 353–355 | Implements EvaluationRunner.findByLabel; returns results.stream().filter(r -> r.label().equals(label)).findFirst().orElse(null). |
| function | [EvaluationRunner.formatPValue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:358>) | 358–363 | p-value rất nhỏ thì báo dạng ngưỡng — báo "0,0000" là nói quá điều đo được. |
| function | [EvaluationRunner.renderTable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:406>) | 406–420 | Implements EvaluationRunner.renderTable; returns sb.toString(). |
| function | [EvaluationRunner.buildMarkdownReport](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/EvaluationRunner.java:422>) | 422–526 | Implements EvaluationRunner.buildMarkdownReport; returns sb.toString(). |

## backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [KnownItemQueryGenerator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:49>) | 49–166 | Generates title-derived known-item queries and selects distinctive terms using document-frequency information. |
| function | [KnownItemQueryGenerator.KnownItemQueryGenerator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:62>) | 62–64 | Initializes KnownItemQueryGenerator from its declared constructor arguments and validates inputs where required. |
| function | [KnownItemQueryGenerator.KnownItemQueryGenerator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:66>) | 66–68 | Initializes KnownItemQueryGenerator from its declared constructor arguments and validates inputs where required. |
| class | [KnownItemQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:74>) | 74–75 | Nested source-declared KnownItemQuery data or strategy type used by KnownItemQueryGenerator. |
| function | [KnownItemQueryGenerator.generate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:85>) | 85–117 | Sinh tối đa numQueries truy vấn known-item từ corpus. @param index chỉ mục đã dựng xong @param numQueries số truy vấn mong muốn @param termsPerQuery số từ khoá mỗi truy vấn (2-4 là hợp lý, giống thói quen gõ thật) @param seed seed ngẫu nhiên, cố định để tái lập được kết quả |
| function | [KnownItemQueryGenerator.pickDistinctiveTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:123>) | 123–165 | Chọn limit term phân biệt nhất của một tài liệu theo TF-IDF, chỉ xét các term có df nằm trong khoảng [MIN_DF, maxDf]. |
| class | [ScoredTerm](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/KnownItemQueryGenerator.java:142>) | 142–143 | Nested source-declared ScoredTerm data or strategy type used by KnownItemQueryGenerator. |

## backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MemoryBreakdown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:35>) | 35–174 | Measures retained JVM memory across index construction and compressed representations in a standalone diagnostic runner. |
| function | [MemoryBreakdown.MemoryBreakdown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:37>) | 37–38 | Initializes MemoryBreakdown from its declared constructor arguments and validates inputs where required. |
| function | [MemoryBreakdown.usedBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:41>) | 41–44 | Bo nho dang thuc su bi giu, tinh bang byte. |
| function | [MemoryBreakdown.settle](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:53>) | 53–63 | Goi thu gom rac va cho no on dinh. Goi System.gc() MOT lan la khong du: bo thu gom co the chi don mot phan, va cac doi tuong co finalize/Cleaner can hai chu ky moi thuc su duoc giai phong. Lap vai lan cho tri so on dinh. |
| function | [MemoryBreakdown.mb](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:65>) | 65–67 | Implements MemoryBreakdown.mb; returns String.format("%,10.1f MB", bytes / 1048576.0). |
| function | [MemoryBreakdown.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/MemoryBreakdown.java:69>) | 69–173 | Runs the MemoryBreakdown standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/eval/PoolBuilder.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PoolBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:50>) | 50–174 | Builds document pools from ranked results and loads externally judged relevance labels for evaluation. |
| class | [PoolEntry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:56>) | 56–64 | Nested source-declared PoolEntry data or strategy type used by PoolBuilder. |
| class | [QueryPool](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:67>) | 67–70 | Nested source-declared QueryPool data or strategy type used by PoolBuilder. |
| function | [PoolBuilder.PoolBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:75>) | 75–78 | Initializes PoolBuilder from its declared constructor arguments and validates inputs where required. |
| function | [PoolBuilder.buildPools](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:84>) | 84–118 | Dựng pool cho một danh sách truy vấn, gộp top-#POOL_DEPTH của mọi cấu hình truyền vào. |
| function | [PoolBuilder.shorten](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:120>) | 120–126 | Implements PoolBuilder.shorten; returns "". |
| function | [PoolBuilder.writePools](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:128>) | 128–135 | Implements PoolBuilder.writePools; executes the source-defined writePools operation. |
| function | [PoolBuilder.loadQrels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:142>) | 142–154 | Đọc file nhãn đã gán tay thành cấu trúc truy vấn -> (URL -> mức độ) dùng được ngay cho EvaluationMetrics. Mục chưa gán nhãn (relevance = null) được coi là không liên quan, đúng quy ước TREC. |
| function | [PoolBuilder.summarise](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/PoolBuilder.java:157>) | 157–173 | Thống kê nhanh về pool, để biết khối lượng gán nhãn thực tế. |

## backend/src/main/java/com/vnsearch/eval/QrelsEvaluationRunner.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QrelsEvaluationRunner](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/QrelsEvaluationRunner.java:40>) | 40–170 | Runs pooled relevance evaluation configurations against a built index and graded qrels. |
| function | [QrelsEvaluationRunner.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/QrelsEvaluationRunner.java:62>) | 62–148 | Runs the QrelsEvaluationRunner standalone demonstration or evaluation entry point declared in this source file. |
| function | [QrelsEvaluationRunner.poolConfigs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/QrelsEvaluationRunner.java:150>) | 150–159 | Implements QrelsEvaluationRunner.poolConfigs; executes the source-defined poolConfigs operation. |
| function | [QrelsEvaluationRunner.buildIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/QrelsEvaluationRunner.java:161>) | 161–169 | Implements QrelsEvaluationRunner.buildIndex; returns index. |

## backend/src/main/java/com/vnsearch/eval/SignificanceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SignificanceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:46>) | 46–367 | Computes paired ranking-quality significance with randomization and Student-t calculations plus confidence intervals. |
| function | [SignificanceTest.SignificanceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:63>) | 63–64 | Initializes SignificanceTest from its declared constructor arguments and validates inputs where required. |
| class | [Result](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:76>) | 76–99 | Nested source-declared Result data or strategy type used by SignificanceTest. |
| function | [Result.isSignificant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:85>) | 85–87 | Requires both paired tests to have p-values below ALPHA. |
| function | [Result.testsDisagree](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:96>) | 96–98 | Reports disagreement between paired-test significance conclusions. |
| function | [SignificanceTest.pairedTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:110>) | 110–153 | Kiểm định theo cặp giữa hai dãy điểm đo trên cùng tập truy vấn. @param a điểm của cấu hình A, phần tử i ứng với truy vấn i @param b điểm của cấu hình B, cùng thứ tự truy vấn @throws IllegalArgumentException nếu hai dãy khác độ dài — đó là dấu hiệu hai cấu hình đã chạy trên hai tập truy vấn khác nhau, và khi đó kiểm định theo cặp là vô nghĩa chứ không chỉ kém chính xác |
| function | [SignificanceTest.mean](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:155>) | 155–161 | Implements SignificanceTest.mean; returns values.length == 0 ? 0.0 : sum / values.length. |
| function | [SignificanceTest.standardError](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:164>) | 164–172 | Sai số chuẩn của trung bình: s / sqrt(n) với s là độ lệch chuẩn MẪU (chia n−1). |
| function | [SignificanceTest.randomizationTwoTailed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:189>) | 189–215 | Randomization test theo cặp, hai phía. Giả thuyết không là "hai cấu hình không khác nhau". Nếu đúng vậy thì với mỗi truy vấn, việc hiệu d_i mang dấu dương hay âm là hoàn toàn ngẫu nhiên — nhãn "A" và "B" có thể tráo cho nhau mà không đổi gì. Nên ta lật dấu ngẫu nhiên từng hiệu {@value #PERMUTATIONS} lần và đếm xem bao nhiêu lần trung bình mô phỏng có độ lớn không thua trung bình thật. Công thức (đếm + 1) / (B + 1) chứ không phải đếm / B: cộng 1 v… |
| function | [SignificanceTest.studentTTwoTailed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:228>) | 228–237 | p-value hai phía của phân phối Student với df bậc tự do. Dùng đồng nhất thức nối phân phối t với hàm beta không hoàn chỉnh: P(\|T\| &gt;= \|t\|) = I_x(df/2, 1/2), x = df / (df + t²) Kiểm chứng được bằng dạng đóng ở hai bậc tự do nhỏ: df = 1 cho phân phối Cauchy 1 − (2/π)·arctan\|t\|, df = 2 cho 1 − \|t\|/sqrt(2 + t²). |
| function | [SignificanceTest.studentTQuantile975](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:247>) | 247–262 | Phân vị 97,5 % của phân phối Student — nửa độ rộng khoảng tin cậy 95 %. Không tra bảng mà nghịch đảo số học chính hàm phân phối ở trên bằng chia đôi: #studentTTwoTailed đơn điệu giảm theo t, nên chia đôi hội tụ chắc chắn. Nhờ vậy đúng với MỌI bậc tự do, kể cả những giá trị không có trong bảng in sẵn. |
| function | [SignificanceTest.regularizedIncompleteBeta](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:272>) | 272–285 | Hàm beta không hoàn chỉnh chính quy hoá I_x(a, b). Cài theo Numerical Recipes: dùng phân số liên tục, và đổi vế khi x nằm ở phía hội tụ chậm nhờ đồng nhất thức I_x(a,b) = 1 − I_{1−x(b,a)}. Không đổi vế thì phân số liên tục cần số vòng lặp tăng vọt ở đuôi phân phối — đúng chỗ ta quan tâm nhất. |
| function | [SignificanceTest.betaContinuedFraction](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:288>) | 288–339 | Phân số liên tục của hàm beta không hoàn chỉnh, khai triển theo thuật toán Lentz cải biên. |
| function | [SignificanceTest.logGamma](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/SignificanceTest.java:349>) | 349–366 | ln Γ(z) theo xấp xỉ Lanczos (g = 7, 9 hệ số). Trả về logarit chứ không phải chính Γ(z): hàm gamma tràn double ngay từ z ≈ 171, trong khi ở đây nó chỉ xuất hiện dưới dạng hiệu của các logarit nên tính thẳng trong miền log vừa an toàn vừa chính xác hơn. |

## backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TokenizerBenchmark](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:42>) | 42–294 | Compares dynamic-programming segmentation against a local greedy baseline, including boundary differences and timing. |
| function | [TokenizerBenchmark.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:44>) | 44–100 | Runs the TokenizerBenchmark standalone demonstration or evaluation entry point declared in this source file. |
| function | [TokenizerBenchmark.report](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:102>) | 102–106 | Implements TokenizerBenchmark.report; executes the source-defined report operation. |
| function | [TokenizerBenchmark.timeDp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:108>) | 108–119 | Implements TokenizerBenchmark.timeDp; returns elapsed. |
| function | [TokenizerBenchmark.timeGreedy](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:121>) | 121–132 | Implements TokenizerBenchmark.timeGreedy; returns elapsed. |
| function | [TokenizerBenchmark.compareSegmentations](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:135>) | 135–172 | Dem so cau ma hai thuat toan cho ket qua khac nhau, va in vai vi du. |
| function | [TokenizerBenchmark.countDifferingBoundaries](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:174>) | 174–186 | Implements TokenizerBenchmark.countDifferingBoundaries; returns differing. |
| function | [TokenizerBenchmark.firstDifference](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:189>) | 189–201 | Doan ngan quanh cho tach khac nhau dau tien, de doc bang mat. |
| function | [TokenizerBenchmark.render](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:203>) | 203–221 | Implements TokenizerBenchmark.render; returns out.toString(). |
| function | [TokenizerBenchmark.segmentGreedy](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:228>) | 228–250 | Longest Matching tham lam — ban cai lai nguyen van thuat toan cu cua VietnameseTokenizer, ke ca phan tao mang tam va chuoi moi tai moi vi tri. Giu nguyen ca cho kem hieu qua vi day chinh la thu can do. |
| function | [TokenizerBenchmark.flattenToStringSet](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:258>) | 258–279 | Trai trie thanh HashSet de ban tham lam co dung tu dien de tra. Duyet toan bo trie theo chieu sau. Chi dung cho benchmark — he thong that khong bao gio can cau truc nay. |
| function | [TokenizerBenchmark.text](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:281>) | 281–285 | Implements TokenizerBenchmark.text; returns title + " " + body. |
| function | [TokenizerBenchmark.splitIntoSyllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/eval/TokenizerBenchmark.java:288>) | 288–293 | Cung buoc chuan hoa nhu VietnameseTokenizer, tach ra de do rieng. |

## backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ArrayPostingCursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:15>) | 15–108 | Traverses sorted in-memory postings and skips ahead with exponential search followed by binary search. |
| function | [ArrayPostingCursor.ArrayPostingCursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:20>) | 20–23 | Initializes ArrayPostingCursor from its declared constructor arguments and validates inputs where required. |
| function | [ArrayPostingCursor.docId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:25>) | 25–28 | Implements ArrayPostingCursor.docId; returns index < postings.size() ? postings.get(index).docId() : NO_MORE. |
| function | [ArrayPostingCursor.termFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:30>) | 30–33 | Implements ArrayPostingCursor.termFrequency; returns index < postings.size() ? postings.get(index).termFrequency() : 0. |
| function | [ArrayPostingCursor.positions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:37>) | 37–40 | Implements ArrayPostingCursor.positions; returns index < postings.size() ? postings.get(index).positions() : EMPTY_POSITIONS. |
| function | [ArrayPostingCursor.next](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:42>) | 42–48 | Implements ArrayPostingCursor.next; returns index < postings.size(). |
| function | [ArrayPostingCursor.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:50>) | 50–53 | Implements ArrayPostingCursor.size; returns postings.size(). |
| function | [ArrayPostingCursor.skipTo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/ArrayPostingCursor.java:69>) | 69–107 | Brackets a target by exponentially increasing steps and binary-searches the first posting at or after the target. |

## backend/src/main/java/com/vnsearch/index/CompressedPostings.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CompressedPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:76>) | 76–152 | Encodes posting doc IDs and cumulative position offsets with delta/VByte encoding and position segments separately. |
| function | [CompressedPostings.of](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:87>) | 87–124 | Validates frequency equals position count, builds cumulative offsets, and delta/VByte-encodes doc IDs, offsets and per-document positions. |
| function | [CompressedPostings.toPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:127>) | 127–146 | Decodes doc IDs and offsets, derives frequencies by adjacent offset differences, and reconstructs each position segment. |
| function | [CompressedPostings.totalBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedPostings.java:149>) | 149–151 | Tổng số byte của ba mảng — dùng cho thống kê kích thước chỉ mục. |

## backend/src/main/java/com/vnsearch/index/CompressedText.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CompressedText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedText.java:43>) | 43–88 | Compresses UTF-8 body text and decompresses it on demand for selected result snippets. |
| function | [CompressedText.CompressedText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedText.java:50>) | 50–51 | Initializes CompressedText from its declared constructor arguments and validates inputs where required. |
| function | [CompressedText.compress](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedText.java:54>) | 54–74 | Nen mot chuoi thanh mang byte. null hoac rong cho ra mang rong. |
| function | [CompressedText.decompress](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/CompressedText.java:77>) | 77–87 | Giai nen mang byte do #compress tao ra. |

## backend/src/main/java/com/vnsearch/index/IndexPersistence.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [IndexPersistence](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:43>) | 43–223 | Serializes versioned index data with Jackson and validates format and tokenizer identity when loading. |
| function | [IndexPersistence.createMapper](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:45>) | 45–49 | Implements IndexPersistence.createMapper; returns new ObjectMapper()                 .registerModule(new JavaTimeModule())                 .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS). |
| function | [IndexPersistence.save](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:51>) | 51–58 | Implements IndexPersistence.save; executes the source-defined save operation. |
| function | [IndexPersistence.load](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:74>) | 74–86 | Deserializes IndexData, validates version and tokenizer fingerprint, and imports the complete index. |
| function | [IndexPersistence.checkTokenizerMatches](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:104>) | 104–126 | Rejects a stored tokenizer-name mismatch so the facade can rebuild; a missing legacy fingerprint emits a warning. |
| function | [IndexPersistence.formatMismatchMessage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:128>) | 128–135 | Implements IndexPersistence.formatMismatchMessage; executes the source-defined formatMismatchMessage operation. |
| function | [IndexPersistence.load](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:137>) | 137–139 | Deserializes IndexData, validates version and tokenizer fingerprint, and imports the complete index. |
| function | [IndexPersistence.saveRaw](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:152>) | 152–164 | Implements IndexPersistence.saveRaw; executes the source-defined saveRaw operation. |
| function | [IndexPersistence.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/IndexPersistence.java:175>) | 175–222 | Runs the IndexPersistence standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/index/InvertedIndex.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [InvertedIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:45>) | 45–458 | Maintains term-to-posting maps, positional arrays, document metadata/lengths, compressed bodies, and versioned persistence data. |
| function | [InvertedIndex.InvertedIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:69>) | 69–71 | Initializes InvertedIndex from its declared constructor arguments and validates inputs where required. |
| function | [InvertedIndex.InvertedIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:73>) | 73–75 | Initializes InvertedIndex from its declared constructor arguments and validates inputs where required. |
| function | [InvertedIndex.addDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:86>) | 86–88 | Enforces increasing IDs, compresses body text, records metadata/length, groups occurrence positions per accented/accentless term, and appends one posting per pair. |
| function | [InvertedIndex.indexableText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:98>) | 98–103 | Concatenates title, meta-description, and body with spaces to define the exact indexed text. |
| function | [InvertedIndex.addDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:115>) | 115–159 | Enforces increasing IDs, compresses body text, records metadata/length, groups occurrence positions per accented/accentless term, and appends one posting per pair. |
| function | [InvertedIndex.getPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:162>) | 162–165 | O(1) - tra ve posting list cua mot term (rong neu term khong ton tai). |
| function | [InvertedIndex.getDocumentFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:168>) | 168–171 | O(1) - so tai lieu co chua term nay (document frequency, dung cho IDF). |
| function | [InvertedIndex.getTermFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:182>) | 182–191 | Binary-searches a sorted term posting list and returns its stored frequency or zero. |
| function | [InvertedIndex.getPositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:202>) | 202–207 | Binary-searches a posting list and returns its internal read-only occurrence array or the shared empty array. |
| function | [InvertedIndex.cursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:212>) | 212–215 | Implements InvertedIndex.cursor; returns PostingCursor.of(getPostings(term)). |
| function | [InvertedIndex.binarySearchPosting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:228>) | 228–243 | Binary search tren posting list da sap xep theo docId. Chu y (low + high) >>> 1 thay vi / 2: voi danh sach rat lon, low + high co the TRAN int thanh so am, va /2 giu nguyen dau am -> chi so am. Dich bit khong dau xu ly dung ca khi tran. Day la loi kinh dien tung ton tai 9 nam trong java.util.Arrays.binarySearch cua chinh JDK. @return chi so cua posting, hoac -1 neu khong tim thay |
| function | [InvertedIndex.getDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:245>) | 245–248 | Returns documents.get(docId) from InvertedIndex. |
| function | [InvertedIndex.getBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:261>) | 261–264 | Van ban than bai cua mot tai lieu, giai nen tai cho. Goi ham nay CHI cho nhung tai lieu that su duoc tra ve. Moi lan goi la mot lan giai nen; goi cho toan bo ung vien se dung het phan tiet kiem ma viec nen mang lai, lai them chi phi CPU. ResultRanker da duoc chia hai giai doan dung vi ly do nay: cham diem truoc cho moi ung vien, sinh doan trich sau chi cho top-K. @return van ban, hoac chuoi rong neu tai lieu khong ton tai |
| function | [InvertedIndex.getTermCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:267>) | 267–270 | So luong term (khoa) khac nhau dang co trong index. |
| function | [InvertedIndex.getDocLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:272>) | 272–275 | Returns docLength.getOrDefault(docId, 0) from InvertedIndex. |
| function | [InvertedIndex.getAverageDocLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:284>) | 284–288 | O(1) - do dai tai lieu trung binh (tinh bang so token) tren toan corpus. Duy tri bang mot bien tong cong don thay vi cong lai toan bo map moi lan goi: BM25 goi ham nay cho MOI tai lieu ung vien cua MOI truy van, nen mot phep cong O(N) o day se bien viec xep hang thanh O(N*c). |
| function | [InvertedIndex.getTotalDocs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:290>) | 290–293 | Returns documents.size() from InvertedIndex. |
| function | [InvertedIndex.getAllDocuments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:303>) | 303–306 | Toan bo tai lieu, khong sua doi duoc . Truoc day ham nay tra ve THANG map noi bo, nen nguoi goi co the index.getAllDocuments().clear() va pha huy trang thai chi muc. Boc unmodifiableMap lam moi thao tac ghi nem UnsupportedOperationException ngay tai cho sai. |
| function | [InvertedIndex.getInternedTermCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:309>) | 309–311 | So term phan biet trong kho Flyweight — dung cho thong ke bo nho. |
| function | [InvertedIndex.getAllTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:320>) | 320–322 | Moi khoa term dang co, khong sua doi duoc . Dung cho cac cong cu duyet toan bo chi muc (do bo nho, thong ke). Tra ve khung nhin unmodifiable chu khong phai ban sao: duyet 56.000 term khong nen phai cap phat them mot tap moi. |
| class | [IndexData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:370>) | 370–375 | Nested source-declared IndexData data or strategy type used by InvertedIndex. |
| function | [InvertedIndex.exportData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:377>) | 377–386 | Builds compressed per-term posting representations and combines them with metadata, body bytes and document lengths for persistence. |
| function | [InvertedIndex.importData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:388>) | 388–407 | Decodes every persisted posting list, restores metadata/body maps and recomputes derived token totals and last document ID. |
| function | [InvertedIndex.recomputeDerivedState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:416>) | 416–424 | Recomputes totalTokens and maximum existing document ID after persistence import. |
| function | [InvertedIndex.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/InvertedIndex.java:427>) | 427–457 | Runs the InvertedIndex standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MaxWeightSegmenter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:69>) | 69–157 | Finds maximum-score segmentation with dynamic programming over syllable positions and dictionary-trie transitions. |
| function | [MaxWeightSegmenter.MaxWeightSegmenter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:74>) | 74–76 | Initializes MaxWeightSegmenter from its declared constructor arguments and validates inputs where required. |
| function | [MaxWeightSegmenter.MaxWeightSegmenter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:78>) | 78–81 | Initializes MaxWeightSegmenter from its declared constructor arguments and validates inputs where required. |
| function | [MaxWeightSegmenter.segment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:92>) | 92–133 | Relaxes fallback single-syllable and dictionary-trie edges in position order, then reconstructs the globally maximum-score segmentation. |
| function | [MaxWeightSegmenter.relax](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:136>) | 136–141 | Updates the destination score and predecessor only when the new segmentation score is strictly greater. |
| function | [MaxWeightSegmenter.traceBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/MaxWeightSegmenter.java:144>) | 144–156 | Walks predecessor indices twice to allocate and fill ascending segmentation boundaries. |

## backend/src/main/java/com/vnsearch/index/Posting.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Posting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:43>) | 43–80 | Represents one term/document pair with frequency and primitive occurrence-position array; equality compares array contents. |
| function | [Posting.Posting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:48>) | 48–52 | Replaces a null occurrence-position array with the shared empty array. |
| function | [Posting.positionCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:55>) | 55–57 | So vi tri — thay cho positions().size() cua ban dung List. |
| function | [Posting.equals](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:59>) | 59–68 | Implements Posting.equals; returns true. |
| function | [Posting.hashCode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:70>) | 70–73 | Implements Posting.hashCode; returns 31 * (31 * docId + termFrequency) + Arrays.hashCode(positions). |
| function | [Posting.toString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Posting.java:75>) | 75–79 | Implements Posting.toString; returns "Posting[docId=" + docId + ", tf=" + termFrequency                 + ", positions=" + Arrays.toString(positions) + "]". |

## backend/src/main/java/com/vnsearch/index/PostingCursor.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PostingCursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:40>) | 40–72 | Defines traversal, current posting access, and forward skip operations for sorted posting lists. |
| function | [PostingCursor.docId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:46>) | 46–46 | O(1) - docId hien tai, hoac #NO_MORE neu da het. |
| function | [PostingCursor.termFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:49>) | 49–49 | O(1) - tan suat term trong tai lieu hien tai. |
| function | [PostingCursor.positions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:52>) | 52–52 | O(1) - danh sach vi tri xuat hien trong tai lieu hien tai (CHI DOC). |
| function | [PostingCursor.next](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:55>) | 55–55 | O(1) - tien mot buoc. Tra ve false neu da het. |
| function | [PostingCursor.skipTo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:63>) | 63–63 | O(log d) - nhay toi posting dau tien co docId >= targetDocId bang galloping search. @return false neu khong con posting nao thoa man |
| function | [PostingCursor.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:66>) | 66–66 | Tong so posting — dung de sap xep shortest-first. |
| function | [PostingCursor.of](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/PostingCursor.java:69>) | 69–71 | Constructs an ArrayPostingCursor over an existing sorted posting list. |

## backend/src/main/java/com/vnsearch/index/SearchIndex.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:42>) | 42–87 | Defines retrieval and corpus-statistics contracts shared by query processing and scoring. |
| function | [SearchIndex.getPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:45>) | 45–45 | O(1) - posting list cua mot term, SAP XEP TANG DAN theo docId (rong neu khong co). |
| function | [SearchIndex.getDocumentFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:48>) | 48–48 | O(1) - so tai lieu chua term nay (document frequency, dung cho IDF). |
| function | [SearchIndex.getTermFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:51>) | 51–51 | O(log n) - tan suat cua term trong dung docId (0 neu khong co). |
| function | [SearchIndex.getPositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:54>) | 54–54 | O(log n) - danh sach vi tri xuat hien cua term trong docId. |
| function | [SearchIndex.getBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:64>) | 64–64 | Van ban than bai cua mot tai lieu — chi dung de sinh doan trich. Tach khoi #getDocument(int) vi hai thu co chi phi rat khac nhau: lay WebDocument la mot phep tra bang bam, con lay van ban co the phai giai nen. Gop chung se giau mat chi phi do sau mot loi goi trong vo vo hai. |
| function | [SearchIndex.cursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:70>) | 70–70 | O(1) - con tro duyet posting list co ho tro nhay coc. Xem PostingCursor ve galloping search. |
| function | [SearchIndex.getDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:72>) | 72–72 | Implements SearchIndex.getDocument; executes the source-defined getDocument operation. |
| function | [SearchIndex.getTermCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:75>) | 75–75 | So term (khoa) phan biet dang co trong chi muc. |
| function | [SearchIndex.getDocLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:78>) | 78–78 | Do dai tai lieu tinh bang so token (0 neu khong co tai lieu do). |
| function | [SearchIndex.getAverageDocLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:81>) | 81–81 | O(1) - do dai tai lieu trung binh toan corpus, BM25 can de chuan hoa. |
| function | [SearchIndex.getTotalDocs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:83>) | 83–83 | Implements SearchIndex.getTotalDocs; executes the source-defined getTotalDocs operation. |
| function | [SearchIndex.getAllDocuments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/SearchIndex.java:86>) | 86–86 | Toan bo tai lieu, khong sua doi duoc (bao ve dong goi). |

## backend/src/main/java/com/vnsearch/index/TermDictionary.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TermDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:41>) | 41–100 | Interns equal term strings in an index-local map to reuse stored vocabulary keys. |
| function | [TermDictionary.TermDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:45>) | 45–47 | Initializes TermDictionary from its declared constructor arguments and validates inputs where required. |
| function | [TermDictionary.TermDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:49>) | 49–51 | Initializes TermDictionary from its declared constructor arguments and validates inputs where required. |
| function | [TermDictionary.intern](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:61>) | 61–67 | O(L) - tra ve instance CHUAN TAC cua chuoi. Moi lan goi voi noi dung giong nhau deu tra ve CUNG MOT object. putIfAbsent lam ca hai viec trong MOT lan bam: tra cuu va chen neu chua co. Viet bang containsKey roi put se bam hai lan. |
| function | [TermDictionary.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:70>) | 70–72 | So term phan biet dang giu — dung cho thong ke va bao cao. |
| function | [TermDictionary.estimatedBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:75>) | 75–81 | Uoc luong bo nho tiet kiem duoc so voi viec giu rieng moi lan xuat hien. |
| function | [TermDictionary.clear](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:83>) | 83–85 | Implements TermDictionary.clear; executes the source-defined clear operation. |
| function | [TermDictionary.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/TermDictionary.java:88>) | 88–99 | Runs the TermDictionary standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/index/Tokenizer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Tokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Tokenizer.java:26>) | 26–38 | Defines the shared text-to-token contract used by document indexing and query parsing. |
| function | [Tokenizer.tokenize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Tokenizer.java:34>) | 34–34 | Tach mot doan van ban thanh danh sach token da chuan hoa, da ghep tu ghep va da loc tu dung. @param text van ban dau vao (null hoac rong tra ve danh sach rong) |
| function | [Tokenizer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/Tokenizer.java:37>) | 37–37 | Ten ngan gon cua cai dat, dung lam nhan trong bang ket qua danh gia. |

## backend/src/main/java/com/vnsearch/index/VByteCodec.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VByteCodec](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:53>) | 53–241 | Encodes nonnegative integer deltas with variable bytes and decodes sorted arrays or reset position segments. |
| function | [VByteCodec.VByteCodec](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:55>) | 55–56 | Initializes VByteCodec from its declared constructor arguments and validates inputs where required. |
| function | [VByteCodec.encodeSorted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:66>) | 66–85 | O(n) - nen mot danh sach so nguyen KHONG AM, SAP XEP TANG DAN bang delta + VByte. @param sorted danh sach da sap xep tang dan (khong bi sua doi) @return mang byte da nen @throws IllegalArgumentException neu danh sach khong tang dan hoac co so am |
| function | [VByteCodec.decodeSorted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:93>) | 93–108 | O(n) - giai nen danh sach da nen boi #encodeSorted. @param data mang byte da nen @param count so phan tu (phai luu rieng, vi VByte khong tu mo ta do dai) |
| function | [VByteCodec.encodeSegments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:126>) | 126–144 | O(tong n) - nen NHIEU danh sach tang dan vao MOT mang byte lien tuc. Vi sao can ham nay. Danh sach vi tri (positions) cua mot term duoc luu RIENG cho tung posting. Neu noi tat ca lai roi delta hoa mot lan, delta se AM tai moi ranh gioi posting (vi tri cua doc sau bat dau lai tu 0), ma VByte chi ma hoa duoc so khong am. Vi vay moi doan phai duoc delta hoa DOC LAP — previous reset ve 0 dau moi doan. Do dai tung doan KHONG duoc luu o day; nguoi goi … |
| function | [VByteCodec.decodeSegments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:156>) | 156–171 | O(tong n) - giai nen mang byte do #encodeSegments tao ra. Doc TUAN TU: sau khi doc xong doan i, con tro byte dung o dau doan i+1. Nho vay khong can luu vi tri byte bat dau cua tung doan — chi can biet SO PHAN TU cua tung doan. @param data mang byte da nen @param counts so phan tu cua tung doan, theo dung thu tu luc ma hoa |
| function | [VByteCodec.writeVInt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:174>) | 174–180 | Ghi mot so khong am theo VByte: 7 bit du lieu moi byte, bit cao la co "con nua". |
| function | [VByteCodec.readVInt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:189>) | 189–207 | Doc mot so VByte tu data bat dau tai position. Tra ve gia tri dong goi trong mot long: 32 bit thap la gia tri doc duoc, 32 bit cao la vi tri doc tiep theo. Dong goi thay vi tra ve hai gia tri de tranh cap phat object trong vong lap nong. |
| function | [VByteCodec.encodedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:210>) | 210–217 | So byte ma value chiem khi ma hoa VByte — dung de bao cao ty le nen. |
| function | [VByteCodec.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VByteCodec.java:220>) | 220–240 | Runs the VByteCodec standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VietnameseTokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:73>) | 73–314 | Normalizes Vietnamese text, performs maximum-weight dictionary segmentation, removes single-syllable stopwords, and emits accented/accentless token forms. |
| class | [Token](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:90>) | 90–91 | Nested source-declared Token data or strategy type used by VietnameseTokenizer. |
| class | [DictionaryHolder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:107>) | 107–109 | Nested source-declared DictionaryHolder data or strategy type used by VietnameseTokenizer. |
| function | [VietnameseTokenizer.sharedDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:112>) | 112–114 | Tu dien dung chung; bat bien sau khi nap nen an toan cho nhieu luong. |
| function | [VietnameseTokenizer.VietnameseTokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:120>) | 120–122 | Initializes VietnameseTokenizer from its declared constructor arguments and validates inputs where required. |
| function | [VietnameseTokenizer.VietnameseTokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:129>) | 129–133 | Initializes VietnameseTokenizer from its declared constructor arguments and validates inputs where required. |
| function | [VietnameseTokenizer.loadResourceLines](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:135>) | 135–155 | Implements VietnameseTokenizer.loadResourceLines; returns lines. |
| function | [VietnameseTokenizer.normalizeForLookup](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:157>) | 157–159 | Implements VietnameseTokenizer.normalizeForLookup; returns Normalizer.normalize(s, Normalizer.Form.NFC).toLowerCase(Locale.forLanguageTag("vi")). |
| function | [VietnameseTokenizer.splitIntoSyllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:162>) | 162–170 | Buoc 1-3: chuan hoa NFC, lowercase, bo dau cau, tach theo khoang trang. |
| function | [VietnameseTokenizer.stripDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:177>) | 177–201 | Sinh ban khong dau cua mot chuoi: xu ly rieng "đ"/"Đ" (khong phai to hop combining-mark nen NFD khong tach duoc), roi NFD + bo \p{M} (combining diacritical marks) cho cac nguyen am co dau con lai. |
| function | [VietnameseTokenizer.indexOfMark](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:204>) | 204–211 | Vi tri dau tien cua mot dau to hop, hoac -1 neu chuoi khong co dau nao. |
| function | [VietnameseTokenizer.isCombiningMark](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:214>) | 214–219 | Dung mot lop ky tu voi \p{M} cua regex: ba loai dau to hop Unicode. |
| function | [VietnameseTokenizer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:225>) | 225–232 | Tach mot doan van ban thanh danh sach Token, da loai stopword va ghep tu ghep theo Longest Matching. |
| function | [VietnameseTokenizer.tokenize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:234>) | 234–267 | Segments normalized syllables, removes only single-syllable stopwords, and numbers retained tokens while generating accentless aliases. |
| function | [VietnameseTokenizer.joinWithUnderscore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:270>) | 270–281 | Noi syllables[from..to) bang dau "_" — mot lan cap phat duy nhat. |
| function | [VietnameseTokenizer.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java:284>) | 284–313 | Runs the VietnameseTokenizer standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VietnameseWordDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:64>) | 64–266 | Loads weighted dictionary entries and curated compounds into a shared syllable trie using configurable frequency/length weights. |
| function | [VietnameseWordDictionary.VietnameseWordDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:116>) | 116–118 | Initializes VietnameseWordDictionary from its declared constructor arguments and validates inputs where required. |
| function | [VietnameseWordDictionary.VietnameseWordDictionary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:124>) | 124–134 | Initializes VietnameseWordDictionary from its declared constructor arguments and validates inputs where required. |
| function | [VietnameseWordDictionary.weightOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:142>) | 142–148 | Combines powered log2(frequency+3) with a syllable-length factor selected from the configured parameter table. |
| function | [VietnameseWordDictionary.log2](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:150>) | 150–152 | Implements VietnameseWordDictionary.log2; returns Math.log(x) / Math.log(2). |
| function | [VietnameseWordDictionary.load](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:159>) | 159–193 | @param hasFrequency true cho file " \t "; false cho file chi co tu, dung #CURATED_FREQUENCY |
| function | [VietnameseWordDictionary.parsePositiveInt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:203>) | 203–219 | Doc so nguyen duong tu from den het dong. Khong dung Integer#parseInt tren substring: ham nay chay 185.000 lan luc khoi dong, va moi lan substring cap phat mot chuoi chi de doc ra mot so roi vut di. Quet truc tiep tren chuoi goc thi khong cap phat gi. Tra ve -1 neu dong khong hop le. |
| function | [VietnameseWordDictionary.addWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:221>) | 221–237 | Implements VietnameseWordDictionary.addWord; executes the source-defined addWord operation. |
| function | [VietnameseWordDictionary.normalize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:247>) | 247–250 | Chuan hoa mot chuoi tu dien ve dung dang ma tokenizer sinh ra luc tra cuu. Neu tu dien luu dang NFD ma tokenizer tra bang NFC (hoac nguoc lai) thi hai chuoi trong nhu nhau tren man hinh nhung khac nhau tung byte, va tu dien khong bao gio khop — mot loi im lang, khong ngoai le, chi la ket qua kem di mot cach kho hieu. Ca hai phia deu phai di qua dung mot ham nay. |
| function | [VietnameseWordDictionary.trie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:253>) | 253–255 | Trie da nap, dung cho MaxWeightSegmenter. |
| function | [VietnameseWordDictionary.wordCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:258>) | 258–260 | Tong so tu da nap (ke ca am tiet don). |
| function | [VietnameseWordDictionary.compoundCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/index/VietnameseWordDictionary.java:263>) | 263–265 | So tu ghep (tu 2 am tiet tro len). |

## backend/src/main/java/com/vnsearch/model/SearchResponse.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchResponse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/SearchResponse.java:33>) | 33–36 | Carries query, pagination, timing, result records, and dropped-term metadata to REST clients. |

## backend/src/main/java/com/vnsearch/model/SearchResult.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/SearchResult.java:24>) | 24–26 | Immutable response record carrying document URL, title, snippet, and score. |

## backend/src/main/java/com/vnsearch/model/WebDocument.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [WebDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:11>) | 11–139 | Represents crawled page metadata, body text, outlinks and crawl timestamp, and can copy metadata without body text. |
| function | [WebDocument.WebDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:34>) | 34–35 | Initializes WebDocument from its declared constructor arguments and validates inputs where required. |
| function | [WebDocument.WebDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:37>) | 37–46 | Initializes WebDocument from its declared constructor arguments and validates inputs where required. |
| function | [WebDocument.getDocId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:48>) | 48–50 | Returns docId from WebDocument. |
| function | [WebDocument.setDocId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:52>) | 52–54 | Updates the docId property on WebDocument. |
| function | [WebDocument.getUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:56>) | 56–58 | Returns url from WebDocument. |
| function | [WebDocument.setUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:60>) | 60–62 | Updates the url property on WebDocument. |
| function | [WebDocument.getTitle](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:64>) | 64–66 | Returns title from WebDocument. |
| function | [WebDocument.setTitle](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:68>) | 68–70 | Updates the title property on WebDocument. |
| function | [WebDocument.getMetaDescription](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:72>) | 72–74 | Returns metaDescription from WebDocument. |
| function | [WebDocument.setMetaDescription](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:76>) | 76–78 | Updates the metaDescription property on WebDocument. |
| function | [WebDocument.getBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:80>) | 80–82 | Returns bodyText from WebDocument. |
| function | [WebDocument.setBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:84>) | 84–86 | Updates the bodyText property on WebDocument. |
| function | [WebDocument.getOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:88>) | 88–90 | Returns outlinks from WebDocument. |
| function | [WebDocument.setOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:92>) | 92–94 | Updates the outlinks property on WebDocument. |
| function | [WebDocument.getLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:96>) | 96–98 | Returns language from WebDocument. |
| function | [WebDocument.setLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:100>) | 100–102 | Updates the language property on WebDocument. |
| function | [WebDocument.getCrawledAt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:104>) | 104–106 | Returns crawledAt from WebDocument. |
| function | [WebDocument.setCrawledAt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:108>) | 108–110 | Updates the crawledAt property on WebDocument. |
| function | [WebDocument.withoutBodyText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:127>) | 127–132 | Ban sao KHONG kem bodyText. Dung khi dua tai lieu vao chi muc: chi muc can moi truong khac (url, title, outlinks cho PageRank) nhung khong can giu van ban day du — phan do duoc luu rieng o dang da nen (xem com.vnsearch.index.CompressedText). Vi sao la BAN SAO chu khong phai gan bodyText = null tai cho. Danh sach tai lieu di vao chi muc thuoc ve NGUOI GOI, va nguoi goi con dung no sau do — MultiDomainCrawlRunner ghi corpus ra tep, EvaluationRunner… |
| function | [WebDocument.toString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/model/WebDocument.java:134>) | 134–138 | Implements WebDocument.toString; returns "WebDocument{docId=" + docId + ", url='" + url + "', title='" + title                 + "', outlinks=" + outlinks.size() + "}". |

## backend/src/main/java/com/vnsearch/query/ast/AndNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [AndNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/AndNode.java:27>) | 27–89 | Evaluates positive AST children shortest-first using sorted-list intersections, then subtracts NOT clauses. |
| function | [AndNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/AndNode.java:29>) | 29–67 | Separates NOT children, sorts positives by estimated size, intersects their materialized IDs, and applies exclusions last. |
| function | [AndNode.estimatedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/AndNode.java:69>) | 69–79 | Implements AndNode.estimatedSize; returns min == Integer.MAX_VALUE ? 0 : min. |
| function | [AndNode.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/AndNode.java:81>) | 81–88 | Implements AndNode.describe; returns "(" + String.join(" AND ", parts) + ")". |

## backend/src/main/java/com/vnsearch/query/ast/NotNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [NotNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:22>) | 22–69 | Subtracts its inner query from an existing sorted candidate list; independent evaluation is rejected. |
| function | [NotNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:24>) | 24–29 | Implements NotNode.evaluate; executes the source-defined evaluate operation. |
| function | [NotNode.evaluateAgainst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:40>) | 40–58 | Subtracts sorted excluded IDs from sorted positive candidates with a monotonically advancing pointer. |
| function | [NotNode.estimatedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:60>) | 60–63 | Implements NotNode.estimatedSize; returns index.getTotalDocs(). |
| function | [NotNode.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/NotNode.java:65>) | 65–68 | Implements NotNode.describe; returns "NOT " + inner.describe(). |

## backend/src/main/java/com/vnsearch/query/ast/OrNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [OrNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/OrNode.java:20>) | 20–50 | Evaluates child queries and merges their sorted document-ID results into a deduplicated union. |
| function | [OrNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/OrNode.java:22>) | 22–29 | Unions each child result sequentially while keeping sorted document IDs and removing duplicates. |
| function | [OrNode.estimatedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/OrNode.java:31>) | 31–40 | Implements OrNode.estimatedSize; returns (int) Math.min(sum, Integer.MAX_VALUE). |
| function | [OrNode.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/OrNode.java:42>) | 42–49 | Implements OrNode.describe; returns "(" + String.join(" OR ", parts) + ")". |

## backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PhraseNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:20>) | 20–55 | Retrieves documents containing all phrase terms through an AND node, then validates consecutive token positions. |
| function | [PhraseNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:22>) | 22–40 | Uses an AND node for rough term co-occurrence and keeps only IDs passing positional phrase validation. |
| function | [PhraseNode.estimatedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:42>) | 42–49 | Implements PhraseNode.estimatedSize; returns min == Integer.MAX_VALUE ? 0 : min. |
| function | [PhraseNode.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/PhraseNode.java:51>) | 51–54 | Implements PhraseNode.describe; returns "\"" + String.join(" ", terms) + "\"". |

## backend/src/main/java/com/vnsearch/query/ast/QueryNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QueryNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/QueryNode.java:40>) | 40–59 | Defines AST evaluation, cardinality estimation, and diagnostic descriptions for query composites. |

## backend/src/main/java/com/vnsearch/query/ast/TermNode.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TermNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/TermNode.java:15>) | 15–31 | Materializes document IDs from a single term posting list and estimates count from document frequency. |
| function | [TermNode.evaluate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/TermNode.java:17>) | 17–20 | Implements TermNode.evaluate; returns PostingListMerger.docIdsOf(index.getPostings(term)). |
| function | [TermNode.estimatedSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/TermNode.java:22>) | 22–25 | Implements TermNode.estimatedSize; returns index.getDocumentFrequency(term). |
| function | [TermNode.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/ast/TermNode.java:27>) | 27–30 | Implements TermNode.describe; returns term. |

## backend/src/main/java/com/vnsearch/query/CandidateResolver.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CandidateResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:47>) | 47–282 | Evaluates a parsed query AST, applies domain and candidate-count filters, and retries empty implicit-AND queries by dropping terms. |
| function | [CandidateResolver.CandidateResolver](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:63>) | 63–64 | Initializes CandidateResolver from its declared constructor arguments and validates inputs where required. |
| class | [ResolvedQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:76>) | 76–88 | Nested source-declared ResolvedQuery data or strategy type used by CandidateResolver. |
| function | [ResolvedQuery.ResolvedQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:81>) | 81–83 | Constructs an unrelaxed resolution with no dropped terms. |
| function | [ResolvedQuery.wasRelaxed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:85>) | 85–87 | Reports whether resolution dropped any implicit terms. |
| function | [CandidateResolver.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:90>) | 90–106 | Builds query frequencies, evaluates/filter the AST, and attempts implicit-AND relaxation only if the full result is empty. |
| function | [CandidateResolver.applyFilters](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:113>) | 113–126 | Ap duong ong rang buoc sau truy hoi (Chain of Responsibility). Rong la PHAN TU HAP THU cua moi phep loc, nen mot khi rong thi dung ngay. |
| function | [CandidateResolver.relaxAndRetry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:156>) | 156–199 | Drops all absent implicit terms, then common terms one at a time while keeping phrases, OR groups, exclusions and original scoring terms. |
| function | [CandidateResolver.attempt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:206>) | 206–223 | Constructs a relaxed ParsedQuery, rebuilds/evaluates its AST and returns nonempty filtered candidates with dropped-term metadata. |
| function | [CandidateResolver.isUnmatchable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:232>) | 232–253 | Truy van chua mot menh de khong the khop du co bo bao nhieu term don. Mot cum tu chi khop khi MOI tieng cua no ton tai; mot nhom OR chi khop khi CO IT NHAT MOT ve ton tai. Vi pham hai dieu do la ket qua rong vinh vien, khong phai thu noi long chua tay. |
| function | [CandidateResolver.buildQueryTermFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/CandidateResolver.java:265>) | 265–281 | Counts positive terms from must-terms, phrases and OR groups; exclusion terms do not contribute to scoring. |

## backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CandidateFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java:30>) | 30–54 | Defines applicability and post-retrieval filtering using index and parsed-query context. |
| function | [CandidateFilter.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java:36>) | 36–36 | Loc danh sach ung vien. Danh sach dau vao va dau ra deu SAP XEP TANG DAN theo docId — bat bien nay phai duoc moi cai dat giu. |
| function | [CandidateFilter.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java:39>) | 39–39 | Ten ngan gon, dung lam nhan khi do chi phi tung tang. |
| function | [CandidateFilter.isApplicable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java:47>) | 47–49 | Default applicability allows the candidate filter to run. |
| class | [FilterContext](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/CandidateFilter.java:52>) | 52–53 | Nested source-declared FilterContext data or strategy type used by CandidateFilter. |

## backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DomainFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:27>) | 27–71 | Filters retrieved document IDs by exact host or subdomain against the parsed site constraint. |
| function | [DomainFilter.isApplicable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:29>) | 29–32 | Implements DomainFilter.isApplicable; returns context.parsed().siteFilter() != null. |
| function | [DomainFilter.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:34>) | 34–49 | Implements DomainFilter.apply; returns filtered. |
| function | [DomainFilter.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:51>) | 51–65 | Implements DomainFilter.hostOf; returns null. |
| function | [DomainFilter.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/DomainFilter.java:67>) | 67–70 | Implements DomainFilter.name; returns "site". |

## backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MaxCandidatesFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:26>) | 26–61 | Caps candidate lists by retaining the first document IDs, trading ranking completeness for bounded scoring work. |
| function | [MaxCandidatesFilter.MaxCandidatesFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:33>) | 33–35 | Initializes MaxCandidatesFilter from its declared constructor arguments and validates inputs where required. |
| function | [MaxCandidatesFilter.MaxCandidatesFilter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:37>) | 37–42 | Initializes MaxCandidatesFilter from its declared constructor arguments and validates inputs where required. |
| function | [MaxCandidatesFilter.isApplicable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:44>) | 44–47 | Implements MaxCandidatesFilter.isApplicable; returns true. |
| function | [MaxCandidatesFilter.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:49>) | 49–55 | Returns the existing list below the cap or copies the first maxCandidates IDs; this is doc-ID truncation, not score-aware pruning. |
| function | [MaxCandidatesFilter.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/filter/MaxCandidatesFilter.java:57>) | 57–60 | Implements MaxCandidatesFilter.name; returns "max-candidates". |

## backend/src/main/java/com/vnsearch/query/PostingListMerger.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PostingListMerger](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:48>) | 48–259 | Implements sorted-list intersection/union, galloping cursor alternatives, and positional phrase validation. |
| function | [PostingListMerger.PostingListMerger](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:50>) | 50–51 | Initializes PostingListMerger from its declared constructor arguments and validates inputs where required. |
| function | [PostingListMerger.docIdsOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:54>) | 54–60 | Trích danh sách docId (đã sắp xếp) từ một posting list. |
| function | [PostingListMerger.intersect](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:63>) | 63–83 | Computes intersection of two sorted ID lists with two forward pointers. |
| function | [PostingListMerger.union](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:86>) | 86–112 | Merges two sorted ID lists into a sorted deduplicated union. |
| function | [PostingListMerger.intersectCursors](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:123>) | 123–139 | Intersects two posting cursors by advancing matches and skipping the smaller current ID toward the larger. |
| function | [PostingListMerger.intersectAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:148>) | 148–169 | Sorts posting lists shortest-first and uses galloping cursors for intersection; available helper outside the live AST path. |
| function | [PostingListMerger.intersectCursorWithList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:172>) | 172–189 | Giao một cursor với một danh sách docId đã sắp xếp, dùng skipTo để nhảy cóc. |
| function | [PostingListMerger.matchesPhrase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:207>) | 207–239 | Loads occurrence arrays once and binary-searches start+i positions for every possible first-term occurrence. |
| function | [PostingListMerger.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/PostingListMerger.java:242>) | 242–258 | Runs the PostingListMerger standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/query/QueryParser.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QueryParser](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:40>) | 40–248 | Extracts quoted phrases, uppercase OR groups, exclusions and site constraints, tokenizes components, and builds a composite AST. |
| function | [QueryParser.QueryParser](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:48>) | 48–50 | Initializes QueryParser from its declared constructor arguments and validates inputs where required. |
| function | [QueryParser.QueryParser](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:52>) | 52–54 | Initializes QueryParser from its declared constructor arguments and validates inputs where required. |
| class | [ParsedQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:65>) | 65–77 | Nested source-declared ParsedQuery data or strategy type used by QueryParser. |
| function | [ParsedQuery.ParsedQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:70>) | 70–72 | Constructs a parsed query without OR groups or a site filter. |
| function | [ParsedQuery.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:74>) | 74–76 | Checks whether there is any positive must-term, phrase or OR group. |
| function | [QueryParser.parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:79>) | 79–178 | Extracts phrases and whitespace-level operators, tokenizes each syntactic component, and returns ParsedQuery fields. |
| function | [QueryParser.buildAst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:194>) | 194–217 | Creates positive term, phrase and OR nodes, appends excluded terms as NOT nodes, and returns an AND root or null. |
| function | [QueryParser.tokenizeToTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:219>) | 219–225 | Implements QueryParser.tokenizeToTerms; returns terms. |
| function | [QueryParser.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/query/QueryParser.java:228>) | 228–247 | Runs the QueryParser standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BM25Scorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:45>) | 45–145 | Prepares per-query IDF values and applies BM25 frequency saturation and document-length normalization. |
| function | [BM25Scorer.BM25Scorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:56>) | 56–58 | Initializes BM25Scorer from its declared constructor arguments and validates inputs where required. |
| function | [BM25Scorer.BM25Scorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:60>) | 60–69 | Initializes BM25Scorer from its declared constructor arguments and validates inputs where required. |
| function | [BM25Scorer.idf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:72>) | 72–77 | IDF theo mo hinh xac suat Robertson–Sparck Jones, luon khong am. |
| function | [BM25Scorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:79>) | 79–83 | Implements BM25Scorer.score; returns prepare(queryTermFrequency, index).score(docId). |
| function | [BM25Scorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:95>) | 95–139 | Caches existing query-term IDFs and corpus average length, returning a BM25 document scorer over unique query keys. |
| function | [BM25Scorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java:141>) | 141–144 | Implements BM25Scorer.name; returns String.format("BM25(k1=%.1f,b=%.2f)", k1, b). |

## backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PageRankBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:57>) | 57–116 | Multiplies an inner relevance score by a bounded log-normalized PageRank boost. |
| function | [PageRankBoostScorer.PageRankBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:70>) | 70–88 | Initializes PageRankBoostScorer from its declared constructor arguments and validates inputs where required. |
| function | [PageRankBoostScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:90>) | 90–93 | Implements PageRankBoostScorer.score; returns prepare(queryTermFrequency, index).score(docId). |
| function | [PageRankBoostScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:95>) | 95–110 | Wraps a prepared base scorer with log-normalized PageRank multiplication, preserving zero relevance. |
| function | [PageRankBoostScorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/PageRankBoostScorer.java:112>) | 112–115 | Implements PageRankBoostScorer.name; returns String.format("%s + PR x%.2f", inner.name(), weight). |

## backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RecencyBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:26>) | 26–94 | Multiplies an inner score by normalized crawl-time recency derived from corpus timestamps. |
| function | [RecencyBoostScorer.RecencyBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:39>) | 39–58 | Initializes RecencyBoostScorer from its declared constructor arguments and validates inputs where required. |
| function | [RecencyBoostScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:60>) | 60–63 | Implements RecencyBoostScorer.score; returns prepare(queryTermFrequency, index).score(docId). |
| function | [RecencyBoostScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:65>) | 65–88 | Wraps a prepared scorer with clamped timestamp-range multiplication, leaving missing timestamps unchanged. |
| function | [RecencyBoostScorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/RecencyBoostScorer.java:90>) | 90–93 | Implements RecencyBoostScorer.name; returns String.format("%s + recency x%.2f", inner.name(), weight). |

## backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TitleBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java:32>) | 32–96 | Prepares query syllables once and multiplies inner scores by a clamped title-match ratio boost. |
| function | [TitleBoostScorer.TitleBoostScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java:41>) | 41–50 | Initializes TitleBoostScorer from its declared constructor arguments and validates inputs where required. |
| function | [TitleBoostScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java:52>) | 52–55 | Implements TitleBoostScorer.score; returns prepare(queryTermFrequency, index).score(docId). |
| function | [TitleBoostScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java:67>) | 67–90 | Builds query syllable sets once and wraps scoring with title-match multiplication. |
| function | [TitleBoostScorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/decorator/TitleBoostScorer.java:92>) | 92–95 | Implements TitleBoostScorer.name; returns String.format("%s + title x%.2f", inner.name(), weight). |

## backend/src/main/java/com/vnsearch/ranking/PageRankService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PageRankService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/PageRankService.java:40>) | 40–188 | Builds a sparse incoming-link matrix and computes damped PageRank with dangling-node redistribution and convergence checks. |
| class | [PageRankResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/PageRankService.java:48>) | 48–49 | Nested source-declared PageRankResult data or strategy type used by PageRankService. |
| function | [PageRankService.computePageRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/PageRankService.java:51>) | 51–147 | Maps corpus URLs, counts internal nonself outlinks, freezes an incoming matrix, and iterates damped probability vectors to convergence or 100 iterations. |
| function | [PageRankService.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/PageRankService.java:154>) | 154–187 | Runs the PageRankService standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QuerySyllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:47>) | 47–121 | Builds exact and accent-insensitive query syllable sets for title matching and snippet highlighting. |
| function | [QuerySyllables.from](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:59>) | 59–76 | Splits query terms at underscores into exact syllables and enables accentless matching only for unaccented query syllables. |
| function | [QuerySyllables.matches](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:79>) | 79–89 | Tu nay co khop truy van khong (theo quy tac chinh xac / long o tren). |
| function | [QuerySyllables.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:91>) | 91–93 | Implements QuerySyllables.isEmpty; returns exact.isEmpty(). |
| function | [QuerySyllables.titleMatchRatio](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:103>) | 103–115 | Counts title-word matches and divides by distinct query syllables, clamping the bonus to one. |
| function | [QuerySyllables.stripPunctuation](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/QuerySyllables.java:118>) | 118–120 | Bo dau cau, giu chu va so (dung lop Unicode nen khong xoa dau tieng Viet). |

## backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RelevanceScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:30>) | 30–88 | Defines direct and prepared document-scoring strategies, with a nested functional interface for query-bound scoring. |
| function | [RelevanceScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:39>) | 39–39 | Tinh diem lien quan cua docId doi voi truy van. @param queryTermFrequency so lan moi term xuat hien trong truy van @param docId tai lieu can cham diem @param index chi muc chua posting list va thong ke corpus |
| function | [RelevanceScorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:48>) | 48–48 | Ten ngan gon cua mo hinh, dung lam nhan trong bang ket qua danh gia. Cac lop Decorator tu GHEP ten cua lop ben trong, nen mot cau hinh long nhau cho ra nhan mo ta day du, vi du: "BM25(k1=1.2,b=0.75) + PR x0.30 + title x0.10". |
| class | [DocumentScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:57>) | 57–59 | Nested source-declared DocumentScorer data or strategy type used by RelevanceScorer. |
| function | [DocumentScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:58>) | 58–58 | Scores a document for the query and index captured by a prepared scorer. |
| function | [RelevanceScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/RelevanceScorer.java:85>) | 85–87 | Default adapter captures a query/index and delegates each document to the direct score method. |

## backend/src/main/java/com/vnsearch/ranking/ResultRanker.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ResultRanker](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:42>) | 42–169 | Prepares the scorer once, scores all candidates, selects top-N with MinHeap, and decompresses only selected bodies for snippets. |
| function | [ResultRanker.ResultRanker](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:46>) | 46–48 | Initializes ResultRanker from its declared constructor arguments and validates inputs where required. |
| function | [ResultRanker.ResultRanker](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:50>) | 50–52 | Initializes ResultRanker from its declared constructor arguments and validates inputs where required. |
| class | [RankedResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:68>) | 68–70 | Nested source-declared RankedResult data or strategy type used by ResultRanker. |
| class | [ScoredCandidate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:73>) | 73–74 | Nested source-declared ScoredCandidate data or strategy type used by ResultRanker. |
| function | [ResultRanker.rank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:88>) | 88–130 | Prepares relevance once, retains a scored record per candidate, selects topN, then decompresses selected bodies and creates snippets. |
| function | [ResultRanker.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ResultRanker.java:133>) | 133–168 | Runs the ResultRanker standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ScorerFactory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:38>) | 38–113 | Selects TF-IDF or BM25 from configuration and wraps the base strategy with PageRank, title and crawl-recency decorators. |
| function | [ScorerFactory.ScorerFactory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:59>) | 59–60 | Initializes ScorerFactory from its declared constructor arguments and validates inputs where required. |
| function | [ScorerFactory.ScorerFactory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:63>) | 63–66 | Initializes ScorerFactory from its declared constructor arguments and validates inputs where required. |
| function | [ScorerFactory.ScorerFactory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:68>) | 68–76 | Initializes ScorerFactory from its declared constructor arguments and validates inputs where required. |
| function | [ScorerFactory.createBase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:79>) | 79–87 | Selects BM25 or TF-IDF from scorerType and rejects unsupported configuration strings. |
| function | [ScorerFactory.create](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:95>) | 95–97 | Wraps a base scorer in enabled PageRank, title and recency decorators according to weights and available data. |
| function | [ScorerFactory.create](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java:99>) | 99–112 | Wraps a base scorer in enabled PageRank, title and recency decorators according to weights and available data. |

## backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SnippetBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:21>) | 21–134 | Splits body text into words, finds a keyword-dense sliding window, and emits escaped HTML with mark tags. |
| function | [SnippetBuilder.SnippetBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:32>) | 32–34 | Initializes SnippetBuilder from its declared constructor arguments and validates inputs where required. |
| function | [SnippetBuilder.SnippetBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:36>) | 36–41 | Initializes SnippetBuilder from its declared constructor arguments and validates inputs where required. |
| function | [SnippetBuilder.build](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:49>) | 49–68 | Splits body text, computes word matches, locates the best fixed-width window and renders escaped highlighted HTML. |
| function | [SnippetBuilder.findBestWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:71>) | 71–94 | Maintains the count of matched words while shifting a window one word at a time. |
| function | [SnippetBuilder.render](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:96>) | 96–116 | Implements SnippetBuilder.render; returns snippet.toString(). |
| function | [SnippetBuilder.escapeHtml](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/SnippetBuilder.java:128>) | 128–133 | Thoat ky tu HTML truoc khi ghep vao chuoi co the. Truoc day noi dung tai lieu duoc chen THANG vao chuoi HTML. ContentParser da loai the khoi DOM nen ma script khong lot vao bodyText, nhung mot bai viet co VAN BAN alert(1) (vi du bai ve XSS) thi van lot — va client render bang innerHTML se thuc thi no. Day la mot lo hong XSS phan chieu that su, khong phai gia dinh. |

## backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TfIdfScorer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:33>) | 33–156 | Computes log-TF/IDF relevance with query vector normalization and an approximate square-root document-length norm. |
| function | [TfIdfScorer.name](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:35>) | 35–38 | Implements TfIdfScorer.name; returns "TF-IDF cosine". |
| function | [TfIdfScorer.tf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:41>) | 41–43 | Log-normalized term frequency. Tra 0 cho f=0 de tranh log10(0) = -inf. |
| function | [TfIdfScorer.idf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:46>) | 46–51 | Inverse document frequency — luong thong tin cua term. |
| function | [TfIdfScorer.score](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:64>) | 64–70 | Tinh diem TF-IDF cosine cua docId doi voi truy van. Chi duyet qua term cua TRUY VAN chu khong phai 136.768 chieu cua khong gian vector: voi term khong thuoc truy van, w(t,q) = 0 nen so hang w(t,q)*w(t,d) = 0. Bo qua chung la CHINH XAC, khong phai xap xi — day la toan bo ly do vector thua lam viec duoc. @param queryTermFrequency so lan moi term xuat hien trong truy van (thuong la 1, nhung cho phep lap tu de nhan manh) |
| function | [TfIdfScorer.prepare](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:89>) | 89–133 | Caches positive IDF/query weights and query norm once, returning a document function that binary-searches term frequencies. |
| function | [TfIdfScorer.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/ranking/TfIdfScorer.java:136>) | 136–155 | Runs the TfIdfScorer standalone demonstration or evaluation entry point declared in this source file. |

## backend/src/main/java/com/vnsearch/SearchEngineApplication.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchEngineApplication](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/SearchEngineApplication.java:16>) | 16–21 | Spring Boot application entry point. |
| function | [SearchEngineApplication.main](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/SearchEngineApplication.java:18>) | 18–20 | Implements main for SearchEngineApplication; source operations include run. |

## backend/src/main/java/com/vnsearch/service/CrawlJobManager.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlJobManager](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:49>) | 49–371 | Runs bounded background crawl jobs, tracks lifecycle/progress, routes return events, and releases completed crawler memory. |
| function | [CrawlJobManager.CrawlJobManager](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:110>) | 110–117 | Constructs CrawlJobManager and initializes its collaborators or state. |
| class | [CrawlJobManager.CrawlJob](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:133>) | 133–192 | Runs bounded background crawl jobs, tracks lifecycle/progress, routes return events, and releases completed crawler memory. |
| function | [CrawlJobManager.CrawlJob.CrawlJob](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:145>) | 145–147 | Constructs CrawlJobManager.CrawlJob and initializes its collaborators or state. |
| function | [CrawlJobManager.CrawlJob.pagesCrawled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:149>) | 149–152 | Returns pages crawled from CrawlJobManager.CrawlJob state. |
| function | [CrawlJobManager.CrawlJob.queueSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:154>) | 154–157 | Returns queue size from CrawlJobManager.CrawlJob state. |
| function | [CrawlJobManager.CrawlJob.bloomFilterBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:159>) | 159–162 | Returns bloom filter bits from CrawlJobManager.CrawlJob state. |
| function | [CrawlJobManager.CrawlJob.releaseCrawler](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:165>) | 165–175 | Implements release crawler for CrawlJobManager.CrawlJob; source operations include getPagesCrawledCount, getQueueSize, getBloomFilterBits, currentTimeMillis. |
| function | [CrawlJobManager.CrawlJob.transitionTo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:182>) | 182–187 | Implements transition to for CrawlJobManager.CrawlJob; source operations include canTransitionTo, IllegalStateException. |
| function | [CrawlJobManager.CrawlJob.status](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:189>) | 189–191 | Returns status from CrawlJobManager.CrawlJob state. |
| function | [CrawlJobManager.start](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:202>) | 202–247 | Creates a job-specific crawler, submits bounded background work, invokes the success callback, transitions lifecycle state, and releases retained crawler memory. |
| function | [CrawlJobManager.evictExpiredJobs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:261>) | 261–269 | Scans tracked jobs and removes terminal jobs whose retention time has expired. |
| function | [CrawlJobManager.feedDiscoveredUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:281>) | 281–284 | Implements feed discovered url for CrawlJobManager; source operations include resolve, jobId, acceptDiscoveredUrl. |
| function | [CrawlJobManager.feedOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:287>) | 287–292 | Implements feed outlinks for CrawlJobManager; source operations include resolve, jobId, acceptOutlinks. |
| function | [CrawlJobManager.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:308>) | 308–323 | Implements resolve for CrawlJobManager; source operations include isBlank, incrementAndGet, get. |
| function | [CrawlJobManager.getUnroutableEventCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:326>) | 326–328 | Returns unroutable event count from CrawlJobManager state. |
| function | [CrawlJobManager.getStatus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:331>) | 331–345 | Returns status from CrawlJobManager state. |
| function | [CrawlJobManager.lastBloomFilterBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:348>) | 348–355 | Implements last bloom filter bits for CrawlJobManager; source operations include get, bloomFilterBits. |
| function | [CrawlJobManager.extractDomains](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlJobManager.java:357>) | 357–370 | Implements extract domains for CrawlJobManager; source operations include create, getHost, add. |

## backend/src/main/java/com/vnsearch/service/CrawlStatus.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlStatus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlStatus.java:36>) | 36–81 | Defines crawl-job lifecycle states and the allowed next-state/terminal checks. |
| function | [CrawlStatus.canTransitionTo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlStatus.java:71>) | 71–71 | Tu trang thai nay co duoc phep chuyen sang next khong. |
| function | [CrawlStatus.isTerminal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/CrawlStatus.java:78>) | 78–80 | Trang thai cuoi (khong con chuyen tiep nao). Tang UI dung de biet khi nao ngung hoi lai — truoc day phai so chuoi voi "DONE" va "FAILED" rai rac o nhieu noi. |

## backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EngineBeansConfig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java:40>) | 40–77 | Creates shared tokenizer, PageRank and image-store beans for the current Spring application. |
| function | [EngineBeansConfig.tokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java:49>) | 49–52 | Tokenizer dung chung cho CA tang chi muc lan tang truy van. Nap tu dien tu ghep va danh sach tu dung tu classpath mot lan duy nhat (truoc day moi new VietnameseTokenizer() deu doc lai hai file). |
| function | [EngineBeansConfig.pageRankService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java:54>) | 54–57 | Implements EngineBeansConfig.pageRankService; returns new PageRankService(). |
| function | [EngineBeansConfig.imageStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/EngineBeansConfig.java:73>) | 73–76 | Kho anh dung chung — nguon du lieu cho GET /api/images. Khai o day, KHONG danh @Component tren chinh lop do: cac lop trong package crawler deu la POJO thuan, khong biet gi ve Spring. Nho vay chung chay duoc tu cong cu dong lenh (MultiDomainCrawlRunner) va test duoc bang JUnit thuan. Viec noi day thuoc ve tang cau hinh — cung nguyen tac ma CrawlEventBus da theo. MOT ban duy nhat cho ca ung dung, va do la dieu bat buoc: o che do in-process thi Craw… |

## backend/src/main/java/com/vnsearch/service/IndexBuilder.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [IndexBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:47>) | 47–135 | Sorts documents, reassigns contiguous IDs, tokenizes large corpora in parallel bounded batches, and inserts documents sequentially. |
| function | [IndexBuilder.IndexBuilder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:72>) | 72–74 | Initializes IndexBuilder from its declared constructor arguments and validates inputs where required. |
| function | [IndexBuilder.build](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:93>) | 93–116 | Copies and sorts the input, reassigns IDs 0..N-1, and constructs a fresh index using sequential or batched tokenization. |
| function | [IndexBuilder.buildInBatches](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/IndexBuilder.java:119>) | 119–134 | Tokenizes each 512-document batch with parallelStream, preserves encounter order, and inserts its documents sequentially. |

## backend/src/main/java/com/vnsearch/service/LanguageDetector.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LanguageDetector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/LanguageDetector.java:26>) | 26–54 | Detects whether text contains Vietnamese-specific letter or diacritic evidence. |
| function | [LanguageDetector.LanguageDetector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/LanguageDetector.java:36>) | 36–37 | Initializes LanguageDetector from its declared constructor arguments and validates inputs where required. |
| function | [LanguageDetector.looksVietnamese](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/LanguageDetector.java:40>) | 40–53 | true neu van ban co ve la tieng Viet (hoac qua ngan de ket luan). |

## backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchEngineFacade](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:64>) | 64–493 | Coordinates startup corpus fallback, index rebuilding, query caching, candidate resolution, ranking and derived-state refresh. |
| function | [SearchEngineFacade.SearchEngineFacade](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:100>) | 100–116 | Initializes SearchEngineFacade from its declared constructor arguments and validates inputs where required. |
| function | [SearchEngineFacade.init](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:118>) | 118–128 | Implements SearchEngineFacade.init; executes the source-defined init operation. |
| function | [SearchEngineFacade.loadCorpus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:137>) | 137–184 | Tries a nonempty valid persisted index, then nonempty crawled corpus and seed corpus; rebuilds and persists when needed. |
| function | [SearchEngineFacade.persistIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:206>) | 206–219 | Ghi chi muc vua dung ra dia de lan khoi dong sau khong phai dung lai . Vi sao doan nay tung thieu, va thieu no ton bao nhieu. Dau #loadCorpus co mot duong nhanh: neu tep chi muc ton tai thi nap thang, khoi phai lap chi muc. Nhung khong co cho nao ghi tep do ra ca — chi #reindex va #startCrawl moi ghi. Nen voi mot he thong chi crawl bang dong lenh (dung cach dang dung), tep chi muc khong bao gio ton tai , va duong nhanh kia khong bao gio chay. Do … |
| function | [SearchEngineFacade.buildStoreChain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:221>) | 221–227 | Implements SearchEngineFacade.buildStoreChain; returns chain. |
| function | [SearchEngineFacade.refreshDerivedState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:230>) | 230–251 | Recomputes PageRank/scorer/suggestions/corpus summaries and replaces the search-response cache after index changes. |
| function | [SearchEngineFacade.crawledAtEpochMillis](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:253>) | 253–262 | Implements SearchEngineFacade.crawledAtEpochMillis; returns result. |
| function | [SearchEngineFacade.search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:264>) | 264–321 | Checks the query/page/size cache, parses and resolves candidates, ranks up to page*size, slices the page, caches the response and learns successful queries. |
| function | [SearchEngineFacade.suggest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:323>) | 323–325 | Implements SearchEngineFacade.suggest; returns suggestionService.suggest(prefix, limit). |
| function | [SearchEngineFacade.startCrawl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:327>) | 327–347 | Implements SearchEngineFacade.startCrawl; executes the source-defined startCrawl operation. |
| function | [SearchEngineFacade.getCrawlStatus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:349>) | 349–351 | Returns crawlJobManager.getStatus(jobId) from SearchEngineFacade. |
| function | [SearchEngineFacade.reindex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:370>) | 370–391 | Dung lai chi muc tu corpus tren dia. Doc lai tu dia thay vi giu mot ban trong bo nho. Truoc day lop nay co truong lastCrawledDocuments giu NGUYEN ca corpus — ke ca bodyText day du cua moi trang — chi de phuc vu ham nay. Do la mot cai gia rat dat cho mot thao tac quan tri hiem khi duoc goi: tren corpus 2.518 trang, rieng phan van ban do la 34 MB, va no ton tai suot vong doi ung dung. Te hon, no lam vo hieu chinh phep toi uu ma chi muc vua ap dung:… |
| function | [SearchEngineFacade.getIndexedDocumentCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:401>) | 401–404 | So tai lieu dang co trong chi muc — nguon du lieu cho /api/health va cho thang do Micrometer. Tach rieng khoi #getStats vi hai thu phuc vu hai doi tuong khac nhau: ham nay tra loi cau hoi cong khai "he thong co phuc vu duoc khong", con getStats phoi bay chi tiet van hanh va can xac thuc. |
| function | [SearchEngineFacade.getDocumentAt](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:418>) | 418–424 | Mot tai lieu theo docId, hoac null neu id nam ngoai chi muc. Mo ra cho FeedController dung — no can DUYET chi muc chu khong phai truy van no. Doc khong co truy van thi khong co diem lien quan, nen moi duong di qua #search deu khong dung duoc. Doc mot lan vao bien cuc bo: #index la volatile va co the bi thay the giua chung boi mot lan lap chi muc lai. Khong lam vay thi hai lenh doc lien tiep co the roi vao HAI chi muc khac nhau, va docId cua chi m… |
| function | [SearchEngineFacade.getCacheHitRate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:427>) | 427–431 | Ty le trung cache tim kiem — thang do cho Micrometer. |
| function | [SearchEngineFacade.getTermCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:433>) | 433–436 | Returns current == null ? 0 : current.getTermCount() from SearchEngineFacade. |
| function | [SearchEngineFacade.getCorpusStats](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:444>) | 444–446 | So lieu mo ta corpus da crawl, tinh san luc dung chi muc. Nguon cho bang dieu khien quan tri. Doc mot bien volatile — O(1), khong duyet corpus. |
| function | [SearchEngineFacade.getIndexSizeBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:449>) | 449–457 | Kich thuoc tep chi muc tren dia, 0 khi chua ghi ra duoc. |
| function | [SearchEngineFacade.getScorerName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:460>) | 460–463 | Ten scorer dang dung, cho bang dieu khien va cho #getStats(). |
| function | [SearchEngineFacade.getBloomFilterBits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:466>) | 466–468 | So bit cua Bloom Filter o lan crawl gan nhat. |
| function | [SearchEngineFacade.getStats](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java:470>) | 470–492 | Returns stats from SearchEngineFacade. |

## backend/src/main/java/com/vnsearch/service/SuggestionService.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SuggestionService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:43>) | 43–136 | Builds a frequency-weighted suggestion trie from document titles and learns successful user queries. |
| function | [SuggestionService.SuggestionService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:52>) | 52–54 | Initializes SuggestionService from its declared constructor arguments and validates inputs where required. |
| function | [SuggestionService.rebuild](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:63>) | 63–97 | Dung lai toan bo Trie tu chi muc hien tai. Phai Trie#clear() truoc: neu chi insert them, tieu de cua corpus CU van con nam trong trie sau moi lan crawl lai, va nguoi dung bam vao goi y do se nhan ve 0 ket qua. |
| function | [SuggestionService.learnFromQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:106>) | 106–111 | Ghi lai mot truy van THAT cua nguoi dung lam nguon goi y. Chi goi khi truy van CO ket qua — tranh hoc tu truy van go sai chinh ta. Day la vong phan hoi tu cai thien: cang nhieu nguoi dung, goi y cang khop thoi quen go that. |
| function | [SuggestionService.insertBothForms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:120>) | 120–127 | Chen mot cum duoi CA HAI khoa (co dau va khong dau) nhung cung tro toi MOT chuoi hien thi co dau. Can thiet vi Trie khop tien to theo TUNG KY TU chinh xac: duong di c-o-n-g khong bao gio toi duoc nhanh c-ô-n-g. |
| function | [SuggestionService.suggest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/service/SuggestionService.java:130>) | 130–135 | O(L + m log k) - lay toi da limit goi y bat dau bang prefix. |

## backend/src/main/java/com/vnsearch/storage/DocumentStore.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DocumentStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/DocumentStore.java:28>) | 28–42 | Defines corpus availability, bulk loading and descriptive labels used by the facade fallback chain. |
| function | [DocumentStore.isAvailable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/DocumentStore.java:31>) | 31–31 | Nguon nay co san du lieu khong (co file? ket noi duoc CSDL? co ban ghi?). |
| function | [DocumentStore.loadAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/DocumentStore.java:34>) | 34–34 | Nap toan bo corpus. Chi goi khi #isAvailable() tra ve true. |
| function | [DocumentStore.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/DocumentStore.java:37>) | 37–37 | Mo ta nguon, dung cho log — thay cho cac dong System.out.println rai rac. |
| function | [DocumentStore.close](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/DocumentStore.java:40>) | 40–42 | Default no-op close hook for a document source without held resources. |

## backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [JsonDocumentStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:24>) | 24–52 | Implements the document-source strategy by reading a configured corpus JSON file. |
| function | [JsonDocumentStore.JsonDocumentStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:29>) | 29–31 | Initializes JsonDocumentStore from its declared constructor arguments and validates inputs where required. |
| function | [JsonDocumentStore.JsonDocumentStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:33>) | 33–36 | Initializes JsonDocumentStore from its declared constructor arguments and validates inputs where required. |
| function | [JsonDocumentStore.isAvailable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:38>) | 38–41 | Implements JsonDocumentStore.isAvailable; returns path != null && !path.isBlank() && Files.exists(Path.of(path)). |
| function | [JsonDocumentStore.loadAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:43>) | 43–46 | Implements JsonDocumentStore.loadAll; returns ContentStorage.loadFromJson(path). |
| function | [JsonDocumentStore.describe](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/main/java/com/vnsearch/storage/JsonDocumentStore.java:48>) | 48–51 | Implements JsonDocumentStore.describe; returns label + " @ " + path. |

## backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CorpusStatsTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:15>) | 15–142 | Test fixtures and regression assertions for CorpusStats. |
| function | [CorpusStatsTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:30>) | 30–36 | Tests doc using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.emptyCorpusReturnsZeroNotNaN](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:38>) | 38–48 | Tests empty corpus returns zero not na n using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.treatsNullListAsEmptyCorpus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:50>) | 50–53 | Tests treats null list as empty corpus using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.countsPagesHostsAndLinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:55>) | 55–76 | Tests counts pages hosts and links using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.languageDistributionIsSortedDescending](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:78>) | 78–92 | Tests language distribution is sorted descending using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.reportsAverageAndMedianBodyLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:98>) | 98–107 | Tests reports average and median body length using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.tracksOldestAndNewestTimestamps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:109>) | 109–120 | Tests tracks oldest and newest timestamps using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.dailySeriesIsContiguousAndFullLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:122>) | 122–132 | Tests daily series is contiguous and full length using the assertions and fixtures in this method. |
| function | [CorpusStatsTest.pageWithoutTimestampBreaksNothing](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/analytics/CorpusStatsTest.java:134>) | 134–141 | Tests page without timestamp breaks nothing using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/bus/CrawlEventTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlEventTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/CrawlEventTest.java:31>) | 31–335 | Test fixtures and regression assertions for CrawlEvent. |
| function | [CrawlEventTest.page](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/CrawlEventTest.java:33>) | 33–36 | Tests page using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [InProcessCrawlEventBusTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:21>) | 21–193 | Test fixtures and regression assertions for InProcessCrawlEventBus. |
| function | [InProcessCrawlEventBusTest.page](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:23>) | 23–26 | Tests page using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.everyHandlerReceivesEveryPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:33>) | 33–52 | Tests every handler receives every page using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.oneFailingHandlerDoesNotStopTheOthers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:61>) | 61–78 | Tests one failing handler does not stop the others using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.publishNeverThrowsToTheCaller](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:81>) | 81–89 | Tests publish never throws to the caller using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.allFourChannelsAreDelivered](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:91>) | 91–118 | Tests all four channels are delivered using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.nullPayloadsAreIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:121>) | 121–137 | Tests null payloads are ignored using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.nullSubscribersAreIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:140>) | 140–146 | Tests null subscribers are ignored using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.isThreadSafeUnderConcurrentPublishing](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:152>) | 152–180 | Tests is thread safe under concurrent publishing using the assertions and fixtures in this method. |
| function | [InProcessCrawlEventBusTest.noopBusSwallowsEverything](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/bus/InProcessCrawlEventBusTest.java:183>) | 183–192 | Tests noop bus swallows everything using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CheckpointCrawlListenerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java:17>) | 17–73 | Test fixtures and regression assertions for CheckpointCrawlListener. |
| function | [CheckpointCrawlListenerTest.firstCheckpointIsAlwaysAllowed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java:21>) | 21–27 | Tests first checkpoint is always allowed using the assertions and fixtures in this method. |
| function | [CheckpointCrawlListenerTest.writesEveryNWhileCorpusIsSmall](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java:29>) | 29–36 | Tests writes every n while corpus is small using the assertions and fixtures in this method. |
| function | [CheckpointCrawlListenerTest.thresholdGrowsWithCorpusSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java:38>) | 38–47 | Tests threshold grows with corpus size using the assertions and fixtures in this method. |
| function | [CheckpointCrawlListenerTest.wholeSessionWritesFarFewerTimes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CheckpointCrawlListenerTest.java:49>) | 49–72 | Tests whole session writes far fewer times using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ContentParserTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java:13>) | 13–74 | Test fixtures and regression assertions for ContentParser. |
| function | [ContentParserTest.extractsTitleDescriptionAndBody](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java:17>) | 17–44 | Tests extracts title description and body using the assertions and fixtures in this method. |
| function | [ContentParserTest.missingMetaDescriptionFallsBackToEmptyString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java:46>) | 46–51 | Tests missing meta description falls back to empty string using the assertions and fixtures in this method. |
| function | [ContentParserTest.ogDescriptionUsedWhenNoStandardMetaDescription](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java:53>) | 53–60 | Tests og description used when no standard meta description using the assertions and fixtures in this method. |
| function | [ContentParserTest.parserDoesNotExtractLinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentParserTest.java:67>) | 67–73 | Tests parser does not extract links using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ContentSeenFilterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:17>) | 17–132 | Test fixtures and regression assertions for ContentSeenFilter. |
| function | [ContentSeenFilterTest.firstTimeContentIsNotSeen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:19>) | 19–25 | Tests first time content is not seen using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.identicalContentIsDetectedAsDuplicate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:27>) | 27–35 | Tests identical content is detected as duplicate using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.whitespaceAndCaseDifferencesStillCountAsDuplicate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:41>) | 41–48 | Tests whitespace and case differences still count as duplicate using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.differentContentIsNotDuplicate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:50>) | 50–58 | Tests different content is not duplicate using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.blankContentIsAlwaysLetThrough](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:65>) | 65–76 | Tests blank content is always let through using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.fingerprintIsStableAndDiffersForDifferentText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:78>) | 78–83 | Tests fingerprint is stable and differs for different text using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.concurrentIdenticalContentLetsExactlyOneThrough](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:89>) | 89–118 | Tests concurrent identical content lets exactly one through using the assertions and fixtures in this method. |
| function | [ContentSeenFilterTest.manyDistinctDocumentsProduceDistinctFingerprints](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/ContentSeenFilterTest.java:121>) | 121–131 | Tests many distinct documents produce distinct fingerprints using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlConfigTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:15>) | 15–102 | Test fixtures and regression assertions for CrawlConfig. |
| function | [CrawlConfigTest.defaultsAreSane](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:17>) | 17–24 | Tests defaults are sane using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.fluentSettersApplyValues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:26>) | 26–43 | Tests fluent setters apply values using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.urlStorageIsOffByDefaultAndBlankPathMeansOff](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:46>) | 46–51 | Tests url storage is off by default and blank path means off using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.allowedDomainsIsDefensiveCopy](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:53>) | 53–62 | Tests allowed domains is defensive copy using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.allowedDomainsIsUnmodifiable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:64>) | 64–68 | Tests allowed domains is unmodifiable using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.nullDomainsBecomesEmptySet](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:70>) | 70–73 | Tests null domains becomes empty set using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.validationRejectsNonPositiveMaxPages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:75>) | 75–81 | Tests validation rejects non positive max pages using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.validationRejectsNegativeDepth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:83>) | 83–87 | Tests validation rejects negative depth using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.validationRejectsNonPositiveThreadCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:89>) | 89–95 | Tests validation rejects non positive thread count using the assertions and fixtures in this method. |
| function | [CrawlConfigTest.validationRejectsNonPositiveDuration](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlConfigTest.java:97>) | 97–101 | Tests validation rejects non positive duration using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlerServiceBusWiringTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:31>) | 31–229 | Declares CrawlerServiceBusWiringTest and its source-defined state and operations. |
| function | [CrawlerServiceBusWiringTest.defaultConstructorBuildsAnInProcessBus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:40>) | 40–47 | Implements default constructor builds an in process bus for CrawlerServiceBusWiringTest; source operations include CrawlerService, assertTrue, isInProcessMode, getEventBus, assertNotNull, getJobId. |
| function | [CrawlerServiceBusWiringTest.modularServicesAreNotWiredBeforeTheFirstCrawl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:53>) | 53–59 | Implements modular services are not wired before the first crawl for CrawlerServiceBusWiringTest; source operations include CrawlerService, assertNull, getUrlExtractorService, getImageDownloadService, getAnalyticsService. |
| function | [CrawlerServiceBusWiringTest.injectedBusMeansNoLocalServices](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:66>) | 66–73 | Implements injected bus means no local services for CrawlerServiceBusWiringTest; source operations include noop, CrawlerService, assertFalse, isInProcessMode, assertSame, getEventBus. |
| function | [CrawlerServiceBusWiringTest.nullBusFallsBackToInProcess](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:76>) | 76–81 | Implements null bus falls back to in process for CrawlerServiceBusWiringTest; source operations include CrawlerService, assertTrue, isInProcessMode, getEventBus. |
| function | [CrawlerServiceBusWiringTest.jobIdCanBeSetButBlankValuesAreIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:83>) | 83–95 | Implements job id can be set but blank values are ignored for CrawlerServiceBusWiringTest; source operations include CrawlerService, getJobId, setJobId, assertEquals, assertFalse, equals. |
| function | [CrawlerServiceBusWiringTest.acceptDiscoveredUrlPutsTheUrlStraightIntoTheFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:105>) | 105–115 | Implements accept discovered url puts the url straight into the frontier for CrawlerServiceBusWiringTest; source operations include CrawlerService, assertEquals, getQueueSize, acceptDiscoveredUrl, DiscoveredUrl, assertTrue. |
| function | [CrawlerServiceBusWiringTest.acceptDiscoveredUrlIgnoresNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:117>) | 117–122 | Implements accept discovered url ignores null for CrawlerServiceBusWiringTest; source operations include CrawlerService, assertFalse, acceptDiscoveredUrl, assertEquals, getQueueSize. |
| function | [CrawlerServiceBusWiringTest.frontierRejectsDuplicateUrls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:125>) | 125–134 | Implements frontier rejects duplicate urls for CrawlerServiceBusWiringTest; source operations include CrawlerService, DiscoveredUrl, assertTrue, acceptDiscoveredUrl, assertFalse, assertEquals, getQueueSize. |
| function | [CrawlerServiceBusWiringTest.outlinksForAnUnknownUrlAreCountedAsOrphans](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:141>) | 141–149 | Implements outlinks for an unknown url are counted as orphans for CrawlerServiceBusWiringTest; source operations include CrawlerService, acceptOutlinks, OutlinksExtracted, of, assertEquals, getOrphanOutlinksCount. |
| function | [CrawlerServiceBusWiringTest.acceptOutlinksIgnoresNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:151>) | 151–156 | Implements accept outlinks ignores null for CrawlerServiceBusWiringTest; source operations include CrawlerService, acceptOutlinks, assertEquals, getOrphanOutlinksCount. |
| function | [CrawlerServiceBusWiringTest.contentStorageAcceptsOutlinksAfterTheDocumentIsSaved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:163>) | 163–173 | Implements content storage accepts outlinks after the document is saved for CrawlerServiceBusWiringTest; source operations include ContentStorage, WebDocument, assertTrue, save, applyOutlinks, of, assertEquals, getOutlinks, size. |
| function | [CrawlerServiceBusWiringTest.applyOutlinksReturnsFalseForUnknownOrNullInput](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:175>) | 175–181 | Implements apply outlinks returns false for unknown or null input for CrawlerServiceBusWiringTest; source operations include ContentStorage, assertFalse, applyOutlinks, of. |
| function | [CrawlerServiceBusWiringTest.applyOutlinksCopiesTheList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:184>) | 184–196 | Implements apply outlinks copies the list for CrawlerServiceBusWiringTest; source operations include ContentStorage, WebDocument, save, of, applyOutlinks, add, assertEquals, getOutlinks, size. |
| function | [CrawlerServiceBusWiringTest.fullLoopFromPageEventBackToTheFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/CrawlerServiceBusWiringTest.java:205>) | 205–228 | Implements full loop from page event back to the frontier for CrawlerServiceBusWiringTest; source operations include CrawlerService, getEventBus, UrlFilter, of, forMaxPages, UrlExtractorService, LinkExtractor, subscribePages, subscribeDiscoveredUrls, subscribeOutlinks, publish. |

## backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BackQueuesTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:16>) | 16–150 | Test fixtures and regression assertions for BackQueues. |
| function | [BackQueuesTest.frontWith](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:20>) | 20–26 | Tests front with using the assertions and fixtures in this method. |
| function | [BackQueuesTest.hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:28>) | 28–30 | Tests host of using the assertions and fixtures in this method. |
| function | [BackQueuesTest.rejectsInvalidArguments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:32>) | 32–36 | Tests rejects invalid arguments using the assertions and fixtures in this method. |
| function | [BackQueuesTest.emptyBackQueuesHaveNothingToPoll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:38>) | 38–44 | Tests empty back queues have nothing to poll using the assertions and fixtures in this method. |
| function | [BackQueuesTest.eachQueueHoldsExactlyOneHost](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:47>) | 47–63 | Tests each queue holds exactly one host using the assertions and fixtures in this method. |
| function | [BackQueuesTest.politenessDelayAppliesWithinOneHost](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:65>) | 65–75 | Tests politeness delay applies within one host using the assertions and fixtures in this method. |
| function | [BackQueuesTest.differentHostsAreServedWithoutWaiting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:77>) | 77–90 | Tests different hosts are served without waiting using the assertions and fixtures in this method. |
| function | [BackQueuesTest.extraHostsWaitInTheFrontTier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:97>) | 97–106 | Tests extra hosts wait in the front tier using the assertions and fixtures in this method. |
| function | [BackQueuesTest.drainedQueueIsReboundToANewHost](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:109>) | 109–130 | Tests drained queue is rebound to a new host using the assertions and fixtures in this method. |
| function | [BackQueuesTest.reboundQueueInheritsThePolitenessClock](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/BackQueuesTest.java:137>) | 137–149 | Tests rebound queue inherits the politeness clock using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DefaultPrioritizerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:10>) | 10–78 | Test fixtures and regression assertions for DefaultPrioritizer. |
| function | [DefaultPrioritizerTest.rejectsNonPositiveLevels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:14>) | 14–18 | Tests rejects non positive levels using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.depthIsTheStartingPoint](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:20>) | 20–25 | Tests depth is the starting point using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.vnDomainMovesUpOneLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:27>) | 27–31 | Tests vn domain moves up one level using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.manyBacklinksMoveUpOneLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:33>) | 33–38 | Tests many backlinks move up one level using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.bothSignalsStackButAreClampedAtZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:40>) | 40–45 | Tests both signals stack but are clamped at zero using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.deepUrlsAreClampedToTheLowestLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:47>) | 47–51 | Tests deep urls are clamped to the lowest level using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.sideSignalsCannotOverturnDepthByMoreThanTwoLevels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:59>) | 59–64 | Tests side signals cannot overturn depth by more than two levels using the assertions and fixtures in this method. |
| function | [DefaultPrioritizerTest.everyLevelIsWithinRange](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/DefaultPrioritizerTest.java:66>) | 66–77 | Tests every level is within range using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FrontQueuesTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:13>) | 13–144 | Test fixtures and regression assertions for FrontQueues. |
| function | [FrontQueuesTest.task](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:15>) | 15–17 | Tests task using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.strictSelectorAlwaysTakesHighestLevelFirst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:19>) | 19–30 | Tests strict selector always takes highest level first using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.sameLevelIsFifo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:32>) | 32–42 | Tests same level is fifo using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.tracksSizePerLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:44>) | 44–55 | Tests tracks size per level using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.rejectsInvalidArguments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:57>) | 57–66 | Tests rejects invalid arguments using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.weightedSelectorNeverStarvesTheLowestLevel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:72>) | 72–94 | Tests weighted selector never starves the lowest level using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.weightedSelectorStillFavoursHighLevels](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:97>) | 97–116 | Tests weighted selector still favours high levels using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.weightedSelectorIsReproducibleWithTheSameSeed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:119>) | 119–122 | Tests weighted selector is reproducible with the same seed using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.drainWithSeed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:124>) | 124–137 | Tests drain with seed using the assertions and fixtures in this method. |
| function | [FrontQueuesTest.levelOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/FrontQueuesTest.java:140>) | 140–143 | Tests level of using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlFrontierTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:33>) | 33–247 | Test fixtures and regression assertions for UrlFrontier. |
| function | [UrlFrontierTest.strictFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:35>) | 35–37 | Tests strict frontier using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.strictFrontier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:39>) | 39–42 | Tests strict frontier using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.emptyFrontierReturnsNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:44>) | 44–50 | Tests empty frontier returns null using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.rejectsDuplicateUrls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:52>) | 52–58 | Tests rejects duplicate urls using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.vnDomainGetsHigherPriority](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:60>) | 60–70 | Tests vn domain gets higher priority using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.shallowerDepthGetsHigherPriority](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:72>) | 72–81 | Tests shallower depth gets higher priority using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.moreBacklinksGetsHigherPriority](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:83>) | 83–92 | Tests more backlinks gets higher priority using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.sameLevelKeepsDiscoveryOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:95>) | 95–105 | Tests same level keeps discovery order using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.politenessDelayForcesRoundRobinAcrossDomains](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:107>) | 107–125 | Tests politeness delay forces round robin across domains using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.doesNotBlockForeverWhenOnlyDelayedDomainRemains](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:127>) | 127–141 | Tests does not block forever when only delayed domain remains using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.respectsMaxSizeCap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:143>) | 143–153 | Tests respects max size cap using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.rejectsInvalidConstructorArguments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:155>) | 155–162 | Tests rejects invalid constructor arguments using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.tracksDistinctDomainCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:164>) | 164–171 | Tests tracks distinct domain count using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.domainCountShrinksWhenUrlsAreHandedOut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:178>) | 178–189 | Tests domain count shrinks when urls are handed out using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.urlsMoveFromFrontTierToBackTier](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:192>) | 192–205 | Tests urls move from front tier to back tier using the assertions and fixtures in this method. |
| function | [UrlFrontierTest.neverHandsOutSameUrlTwiceUnderConcurrency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/frontier/UrlFrontierTest.java:207>) | 207–246 | Tests never hands out same url twice under concurrency using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LanguageFilterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:18>) | 18–188 | Test fixtures and regression assertions for LanguageFilter. |
| function | [LanguageFilterTest.keepsVietnamese](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:43>) | 43–47 | Tests keeps vietnamese using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.keepsEnglish](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:49>) | 49–53 | Tests keeps english using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.rejectsChineseByScript](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:56>) | 56–60 | Tests rejects chinese by script using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.rejectsFrenchEvenThoughItIsLatinWithDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:69>) | 69–73 | Tests rejects french even though it is latin with diacritics using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.toleratesAFewForeignCharactersInsideAVietnamesePage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:79>) | 79–84 | Tests tolerates a few foreign characters inside a vietnamese page using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.shortPagesFallBackToDeclaredLanguageAndAreKeptWhenUnknown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:93>) | 93–100 | Tests short pages fall back to declared language and are kept when unknown using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.vietnameseDiacriticsDecideEvenInVeryShortText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:110>) | 110–115 | Tests vietnamese diacritics decide even in very short text using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.contentBeatsAWrongHtmlLangAttribute](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:124>) | 124–130 | Tests content beats a wrong html lang attribute using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.acceptTagsTheDocumentAndCountsPerLanguage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:132>) | 132–146 | Tests accept tags the document and counts per language using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.acceptWritesDetectedLanguageBackIntoTheDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:149>) | 149–157 | Tests accept writes detected language back into the document using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.titleCountsAsEvidenceWhenTheBodyIsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:160>) | 160–170 | Tests title counts as evidence when the body is empty using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.normalizeLanguageTagKeepsOnlyThePrimarySubtag](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:172>) | 172–179 | Tests normalize language tag keeps only the primary subtag using the assertions and fixtures in this method. |
| function | [LanguageFilterTest.docWith](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LanguageFilterTest.java:181>) | 181–187 | Tests doc with using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LinkExtractorTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:12>) | 12–73 | Test fixtures and regression assertions for LinkExtractor. |
| function | [LinkExtractorTest.convertsRelativeLinksToAbsoluteAndSkipsSelfAnchor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:16>) | 16–31 | Tests converts relative links to absolute and skips self anchor using the assertions and fixtures in this method. |
| function | [LinkExtractorTest.duplicateLinksAreDeduplicated](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:33>) | 33–40 | Tests duplicate links are deduplicated using the assertions and fixtures in this method. |
| function | [LinkExtractorTest.nonHttpSchemesAreSkipped](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:42>) | 42–54 | Tests non http schemes are skipped using the assertions and fixtures in this method. |
| function | [LinkExtractorTest.trailingSlashVariantOfSelfIsNotAnOutlink](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:57>) | 57–62 | Tests trailing slash variant of self is not an outlink using the assertions and fixtures in this method. |
| function | [LinkExtractorTest.orderOfFirstAppearanceIsPreserved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/LinkExtractorTest.java:64>) | 64–72 | Tests order of first appearance is preserved using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlAnalyticsServiceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:22>) | 22–206 | Declares CrawlAnalyticsServiceTest and its source-defined state and operations. |
| function | [CrawlAnalyticsServiceTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:27>) | 27–31 | Updates up on CrawlAnalyticsServiceTest. |
| function | [CrawlAnalyticsServiceTest.page](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:33>) | 33–36 | Implements page for CrawlAnalyticsServiceTest; source operations include PageEvent. |
| function | [CrawlAnalyticsServiceTest.countsPagesAndExposesThemAsGauge](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:38>) | 38–46 | Implements counts pages and exposes them as gauge for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, getPagesTotal, get, gauge, value. |
| function | [CrawlAnalyticsServiceTest.languageBecomesAPrometheusLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:52>) | 52–63 | Implements language becomes a prometheus label for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, get, tag, counter, count, of, languagesSeen. |
| function | [CrawlAnalyticsServiceTest.blankLanguageBecomesUnd](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:66>) | 66–74 | Implements blank language becomes und for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, of, languagesSeen, get, tag, counter, count. |
| function | [CrawlAnalyticsServiceTest.hostIsNeverUsedAsAPrometheusLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:81>) | 81–93 | Implements host is never used as a prometheus label for CrawlAnalyticsServiceTest; source operations include onPage, page, getMeters, stream, flatMap, getId, getTags, anyMatch, equals, getKey, assertTrue, assertEquals, getDistinctHostCount. |
| function | [CrawlAnalyticsServiceTest.tracksDistinctHostsAndTopHosts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:95>) | 95–107 | Implements tracks distinct hosts and top hosts for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, getDistinctHostCount, topHosts, of, copyOf, keySet, get. |
| function | [CrawlAnalyticsServiceTest.topHostsRespectsTheLimit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:109>) | 109–117 | Implements top hosts respects the limit for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, topHosts, size. |
| function | [CrawlAnalyticsServiceTest.tracksMaximumDepthSeen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:119>) | 119–127 | Implements tracks maximum depth seen for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, getMaxDepthSeen, get, gauge, value. |
| function | [CrawlAnalyticsServiceTest.recordsPageSizeDistribution](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:129>) | 129–135 | Implements records page size distribution for CrawlAnalyticsServiceTest; source operations include onPage, page, get, summary, assertEquals, count, assertTrue, totalAmount. |
| function | [CrawlAnalyticsServiceTest.recordsBodyTextLength](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:137>) | 137–141 | Implements records body text length for CrawlAnalyticsServiceTest; source operations include onPage, page, assertEquals, get, summary, count. |
| function | [CrawlAnalyticsServiceTest.aggregatesImagesFromTheImageService](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:147>) | 147–157 | Implements aggregates images from the image service for CrawlAnalyticsServiceTest; source operations include onImage, metadataOnly, assertEquals, get, counter, count. |
| function | [CrawlAnalyticsServiceTest.recordsImagesPerPageWhenThePageArrives](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:164>) | 164–176 | Implements records images per page when the page arrives for CrawlAnalyticsServiceTest; source operations include onImage, metadataOnly, onPage, page, get, summary, assertEquals, count, totalAmount. |
| function | [CrawlAnalyticsServiceTest.snapshotContainsTheHeadlineNumbers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:178>) | 178–188 | Implements snapshot contains the headline numbers for CrawlAnalyticsServiceTest; source operations include onPage, page, snapshot, assertEquals, get, assertNotNull. |
| function | [CrawlAnalyticsServiceTest.blankHostIsNotTracked](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:190>) | 190–195 | Implements blank host is not tracked for CrawlAnalyticsServiceTest; source operations include onPage, PageEvent, assertEquals, getDistinctHostCount. |
| function | [CrawlAnalyticsServiceTest.handlerNameIsReadableInLogs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:197>) | 197–200 | Implements handler name is readable in logs for CrawlAnalyticsServiceTest; source operations include assertEquals, handlerName. |
| function | [CrawlAnalyticsServiceTest.constructorRequiresARegistry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/CrawlAnalyticsServiceTest.java:202>) | 202–205 | Implements constructor requires a registry for CrawlAnalyticsServiceTest; source operations include assertThrows, CrawlAnalyticsService. |

## backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageDownloadServiceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:26>) | 26–250 | Declares ImageDownloadServiceTest and its source-defined state and operations. |
| function | [ImageDownloadServiceTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:31>) | 31–36 | Updates up on ImageDownloadServiceTest. |
| function | [ImageDownloadServiceTest.pageWith](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:38>) | 38–41 | Implements page with for ImageDownloadServiceTest; source operations include PageEvent. |
| function | [ImageDownloadServiceTest.extractsImageMetadataWithoutDownloading](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:43>) | 43–58 | Implements extracts image metadata without downloading for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, altText, declaredWidth, declaredHeight, assertFalse, isDownloaded, isDownloadEnabled. |
| function | [ImageDownloadServiceTest.prefersDataSrcOverPlaceholderSrc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:65>) | 65–75 | Implements prefers data src over placeholder src for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith. |
| function | [ImageDownloadServiceTest.fallsBackToDataOriginal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:78>) | 78–83 | Implements falls back to data original for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, get, imageUrl. |
| function | [ImageDownloadServiceTest.usesPlainSrcWhenThereIsNoLazyAttribute](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:86>) | 86–91 | Implements uses plain src when there is no lazy attribute for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, get, imageUrl. |
| function | [ImageDownloadServiceTest.resolvesRelativeImageUrls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:93>) | 93–97 | Implements resolves relative image urls for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, get, imageUrl. |
| function | [ImageDownloadServiceTest.acceptsImagesWithQueryStringAfterTheExtension](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:103>) | 103–109 | Implements accepts images with query string after the extension for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, size. |
| function | [ImageDownloadServiceTest.extensionCheckHandlesQueryAndFragment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:111>) | 111–119 | Implements extension check handles query and fragment for ImageDownloadServiceTest; source operations include assertTrue, hasImageExtension, assertFalse. |
| function | [ImageDownloadServiceTest.skipsNonImageExtensions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:121>) | 121–131 | Implements skips non image extensions for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, size, getImagesSkippedByExtensionCount. |
| function | [ImageDownloadServiceTest.deduplicatesRepeatedImagesOnTheSamePage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:134>) | 134–141 | Implements deduplicates repeated images on the same page for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, size. |
| function | [ImageDownloadServiceTest.respectsTheMaxImagesPerPageLimit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:144>) | 144–157 | Implements respects the max images per page limit for ImageDownloadServiceTest; source operations include ImageDownloadService, DnsResolver, StringBuilder, append, onPage, pageWith, toString, assertEquals, size, getImagesOverPageLimitCount. |
| function | [ImageDownloadServiceTest.countsImagesMissingAltText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:159>) | 159–171 | Implements counts images missing alt text for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, getImagesFoundCount, getImagesMissingAltCount, getMissingAltRate. |
| function | [ImageDownloadServiceTest.parsesDimensionsWithUnitSuffix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:173>) | 173–179 | Implements parses dimensions with unit suffix for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, get, declaredWidth, declaredHeight. |
| function | [ImageDownloadServiceTest.missingDimensionsBecomeMinusOne](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:181>) | 181–186 | Implements missing dimensions become minus one for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, get, declaredWidth, declaredHeight. |
| function | [ImageDownloadServiceTest.countsAverageImagesPerPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:188>) | 188–199 | Implements counts average images per page for ImageDownloadServiceTest; source operations include ImageDownloadService, assertEquals, getAverageImagesPerPage, onPage, pageWith, getPagesProcessedCount, getImagesFoundCount. |
| function | [ImageDownloadServiceTest.pageWithoutHtmlIsIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:201>) | 201–207 | Implements page without html is ignored for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, getPagesProcessedCount, size. |
| function | [ImageDownloadServiceTest.pageWithNoImagesProducesNothing](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:209>) | 209–215 | Implements page with no images produces nothing for ImageDownloadServiceTest; source operations include ImageDownloadService, onPage, pageWith, assertEquals, getPagesProcessedCount, size. |
| function | [ImageDownloadServiceTest.handlerNameIsReadableInLogs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:217>) | 217–220 | Implements handler name is readable in logs for ImageDownloadServiceTest; source operations include assertEquals, ImageDownloadService, handlerName. |
| function | [ImageDownloadServiceTest.constructorValidatesItsLimits](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:222>) | 222–229 | Implements constructor validates its limits for ImageDownloadServiceTest; source operations include assertThrows, ImageDownloadService, DnsResolver. |
| function | [ImageDownloadServiceTest.blockedAddressFallsBackToMetadataWhenDownloadEnabled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageDownloadServiceTest.java:238>) | 238–249 | Implements blocked address falls back to metadata when download enabled for ImageDownloadServiceTest; source operations include ImageDownloadService, DnsResolver, onPage, pageWith, assertEquals, size, assertFalse, get, isDownloaded, getImagesBlockedCount, getImagesDownloadedCount. |

## backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageStorageTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:18>) | 18–184 | Declares ImageStorageTest and its source-defined state and operations. |
| function | [ImageStorageTest.image](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:20>) | 20–22 | Implements image for ImageStorageTest; source operations include metadataOnly. |
| function | [ImageStorageTest.derivesImagePathFromCorpusPath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:24>) | 24–31 | Implements derives image path from corpus path for ImageStorageTest; source operations include assertEquals, pathFor. |
| function | [ImageStorageTest.writesAndReadsBackEveryField](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:45>) | 45–58 | Implements writes and reads back every field for ImageStorageTest; source operations include ImageFound, resolve, toString, saveToJson, of, loadFromJson, assertEquals, size, get, assertTrue, isDownloaded, assertFalse, missingAlt. |
| function | [ImageStorageTest.keepsMetadataOnlyRecordsIntact](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:60>) | 60–73 | Implements keeps metadata only records intact for ImageStorageTest; source operations include image, resolve, toString, saveToJson, of, loadFromJson, get, assertEquals, assertFalse, isDownloaded, assertTrue, missingAlt. |
| function | [ImageStorageTest.writesFileEvenWhenThereAreNoImages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:82>) | 82–90 | Implements writes file even when there are no images for ImageStorageTest; source operations include resolve, toString, saveToJson, of, assertTrue, exists, assertEquals, loadFromJson. |
| function | [ImageStorageTest.createsMissingParentDirectories](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:92>) | 92–99 | Implements creates missing parent directories for ImageStorageTest; source operations include resolve, toString, saveToJson, of, image, assertEquals, loadFromJson, size. |
| function | [ImageStorageTest.leavesNoTempFileBehind](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:108>) | 108–115 | Implements leaves no temp file behind for ImageStorageTest; source operations include resolve, toString, saveToJson, of, image, assertFalse, exists. |
| function | [ImageStorageTest.overwritesInsteadOfAppending](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:124>) | 124–136 | Implements overwrites instead of appending for ImageStorageTest; source operations include resolve, toString, saveToJson, of, image, loadFromJson, assertEquals, size, get, imageUrl. |
| function | [ImageStorageTest.writesOneFieldPerLineForTheStatsScript](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:147>) | 147–166 | Implements writes one field per line for the stats script for ImageStorageTest; source operations include resolve, toString, saveToJson, of, image, readAllLines, stream, map, filter, startsWith, toList, assertLinesMatch. |
| function | [ImageStorageTest.loadQuietlyNeverThrows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStorageTest.java:175>) | 175–183 | Implements load quietly never throws for ImageStorageTest; source operations include assertEquals, of, loadQuietly, resolve, toString, writeString. |

## backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ImageStoreTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:23>) | 23–323 | Declares ImageStoreTest and its source-defined state and operations. |
| function | [ImageStoreTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:27>) | 27–30 | Updates up on ImageStoreTest. |
| function | [ImageStoreTest.image](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:33>) | 33–35 | Implements image for ImageStoreTest; source operations include metadataOnly. |
| function | [ImageStoreTest.sized](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:37>) | 37–39 | Implements sized for ImageStoreTest; source operations include metadataOnly. |
| function | [ImageStoreTest.storesOneImagePerPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:41>) | 41–48 | Implements stores one image per page for ImageStoreTest; source operations include assertTrue, add, image, assertEquals, forPage, size, pageCount, imageCount. |
| function | [ImageStoreTest.unknownPageGivesEmptyListNotNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:50>) | 50–53 | Implements unknown page gives empty list not null for ImageStoreTest; source operations include assertEquals, of, forPage. |
| function | [ImageStoreTest.aSecondImageNeverGrowsThePage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:59>) | 59–67 | Implements a second image never grows the page for ImageStoreTest; source operations include add, sized, assertEquals, forPage, size, imageCount. |
| function | [ImageStoreTest.keepsTheWiderImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:70>) | 70–76 | Implements keeps the wider image for ImageStoreTest; source operations include add, sized, assertEquals, forPage, get, imageUrl. |
| function | [ImageStoreTest.resultDoesNotDependOnArrivalOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:85>) | 85–97 | Implements result does not depend on arrival order for ImageStoreTest; source operations include ImageStore, add, sized, assertEquals, forPage, get, imageUrl. |
| function | [ImageStoreTest.aLogoLosesToAnArticlePhoto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:105>) | 105–113 | Implements a logo loses to an article photo for ImageStoreTest; source operations include add, metadataOnly, assertEquals, forPage, get, imageUrl. |
| function | [ImageStoreTest.svgLosesToAPhotoEvenWithoutDeclaredSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:116>) | 116–124 | Implements svg loses to a photo even without declared size for ImageStoreTest; source operations include add, metadataOnly, assertEquals, forPage, get, imageUrl. |
| function | [ImageStoreTest.keepsADecorativeImageWhenItIsTheOnlyOne](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:132>) | 132–138 | Implements keeps a decorative image when it is the only one for ImageStoreTest; source operations include add, metadataOnly, assertEquals, forPage, size. |
| function | [ImageStoreTest.forPagesKeepsThePageOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:145>) | 145–156 | Implements for pages keeps the page order for ImageStoreTest; source operations include add, image, forPages, of, assertEquals, size, get, imageUrl. |
| function | [ImageStoreTest.forPagesShowsARepeatedImageOnlyOnce](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:159>) | 159–165 | Implements for pages shows a repeated image only once for ImageStoreTest; source operations include add, image, assertEquals, forPages, of, size. |
| function | [ImageStoreTest.repeatedReadsGiveTheSameOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:173>) | 173–187 | Implements repeated reads give the same order for ImageStoreTest; source operations include add, image, forPages, assertEquals. |
| function | [ImageStoreTest.consecutiveSlicesCoverEverythingExactlyOnce](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:193>) | 193–209 | Implements consecutive slices cover everything exactly once for ImageStoreTest; source operations include add, image, forPages, assertEquals, size, min, subList, forEach, imageUrl. |
| function | [ImageStoreTest.forPagesRespectsTheLimit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:211>) | 211–221 | Implements for pages respects the limit for ImageStoreTest; source operations include add, image, assertEquals, forPages, size. |
| function | [ImageStoreTest.addAllCollapsesAnOldMultiImageFile](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:227>) | 227–240 | Implements add all collapses an old multi image file for ImageStoreTest; source operations include of, sized, addAll, assertEquals, pageCount, all, size, forPage, get, imageUrl. |
| function | [ImageStoreTest.nullImageIsIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:242>) | 242–247 | Implements null image is ignored for ImageStoreTest; source operations include assertFalse, add, assertEquals, imageCount, addAll. |
| function | [ImageStoreTest.clearEmptiesTheStore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:249>) | 249–255 | Implements clear empties the store for ImageStoreTest; source operations include add, image, clear, assertEquals, pageCount, of, forPage. |
| function | [ImageStoreTest.snapshotReportsTheHeadlineNumbers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:257>) | 257–268 | Implements snapshot reports the headline numbers for ImageStoreTest; source operations include add, sized, snapshot, assertEquals, get. |
| function | [ImageStoreTest.isThreadSafeUnderConcurrentWrites](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:278>) | 278–315 | Implements is thread safe under concurrent writes for ImageStoreTest; source operations include newFixedThreadPool, CountDownLatch, synchronizedList, submit, add, sized, image, countDown, assertTrue, await, shutdownNow, assertEquals, of, pageCount, all, si. |
| function | [ImageStoreTest.respectsThePageLimit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/ImageStoreTest.java:317>) | 317–322 | Implements respects the page limit for ImageStoreTest; source operations include assertEquals, getDroppedByPageLimitCount. |

## backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlExtractorServiceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:30>) | 30–229 | Declares UrlExtractorServiceTest and its source-defined state and operations. |
| function | [UrlExtractorServiceTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:38>) | 38–46 | Updates up on UrlExtractorServiceTest. |
| function | [UrlExtractorServiceTest.service](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:48>) | 48–50 | Implements service for UrlExtractorServiceTest; source operations include UrlExtractorService, LinkExtractor. |
| function | [UrlExtractorServiceTest.pageWith](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:52>) | 52–55 | Implements page with for UrlExtractorServiceTest; source operations include PageEvent. |
| function | [UrlExtractorServiceTest.extractsLinksAndPublishesThemBothWays](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:57>) | 57–77 | Implements extracts links and publishes them both ways for UrlExtractorServiceTest; source operations include assertEquals, size, assertTrue, stream, anyMatch, url, equals. |
| function | [UrlExtractorServiceTest.childDepthIsParentPlusOne](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:83>) | 83–87 | Implements child depth is parent plus one for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, get, depth. |
| function | [UrlExtractorServiceTest.jobIdIsPropagatedToEveryDownstreamEvent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:90>) | 90–96 | Implements job id is propagated to every downstream event for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, get, jobId. |
| function | [UrlExtractorServiceTest.sourceUrlPointsBackToThePage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:98>) | 98–102 | Implements source url points back to the page for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, get, sourceUrl. |
| function | [UrlExtractorServiceTest.resolvesRelativeLinksAgainstThePageUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:109>) | 109–113 | Implements resolves relative links against the page url for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, get, url. |
| function | [UrlExtractorServiceTest.urlFilterRejectionIsCountedAndNotPublished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:115>) | 115–124 | Implements url filter rejection is counted and not published for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, size, getRejectedByFilterCount. |
| function | [UrlExtractorServiceTest.alreadySeenUrlIsNotQueuedButStaysInOutlinks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:127>) | 127–142 | Implements already seen url is not queued but stays in outlinks for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, size, getRejectedAsSeenCount, get. |
| function | [UrlExtractorServiceTest.outlinksKeepEverythingEvenWhatTheFilterRejects](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:150>) | 150–159 | Implements outlinks keep everything even what the filter rejects for UrlExtractorServiceTest; source operations include service, onPage, pageWith. |
| function | [UrlExtractorServiceTest.pageWithoutHtmlIsSkippedAndCounted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:161>) | 161–170 | Implements page without html is skipped and counted for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, getPagesWithoutHtmlCount, getPagesProcessedCount, size. |
| function | [UrlExtractorServiceTest.countsAverageOutlinksPerPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:172>) | 172–184 | Implements counts average outlinks per page for UrlExtractorServiceTest; source operations include service, assertEquals, getAverageOutlinksPerPage, onPage, pageWith, PageEvent, getPagesProcessedCount, getLinksExtractedCount. |
| function | [UrlExtractorServiceTest.seesTheCurrentFilterNotTheOneAtConstructionTime](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:191>) | 191–204 | Implements sees the current filter not the one at construction time for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertEquals, size, UrlFilter, of, forMaxPages. |
| function | [UrlExtractorServiceTest.handlerNameIsReadableInLogs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:206>) | 206–209 | Implements handler name is readable in logs for UrlExtractorServiceTest; source operations include assertEquals, service, handlerName. |
| function | [UrlExtractorServiceTest.constructorRejectsMissingCollaborators](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:211>) | 211–221 | Implements constructor rejects missing collaborators for UrlExtractorServiceTest; source operations include assertThrows, UrlExtractorService, LinkExtractor. |
| function | [UrlExtractorServiceTest.selfLinkIsNotQueued](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/modular/UrlExtractorServiceTest.java:224>) | 224–228 | Implements self link is not queued for UrlExtractorServiceTest; source operations include service, onPage, pageWith, assertFalse, stream, anyMatch, url, equals. |

## backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RobotsTxtParserTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:10>) | 10–87 | Test fixtures and regression assertions for RobotsTxtParser. |
| function | [RobotsTxtParserTest.emptyRobotsTxtAllowsEverything](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:14>) | 14–18 | Tests empty robots txt allows everything using the assertions and fixtures in this method. |
| function | [RobotsTxtParserTest.wildcardDisallowBlocksMatchingPath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:20>) | 20–29 | Tests wildcard disallow blocks matching path using the assertions and fixtures in this method. |
| function | [RobotsTxtParserTest.specificUserAgentSectionOverridesWildcard](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:31>) | 31–45 | Tests specific user agent section overrides wildcard using the assertions and fixtures in this method. |
| function | [RobotsTxtParserTest.unmatchedUserAgentFallsBackToWildcard](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:47>) | 47–60 | Tests unmatched user agent falls back to wildcard using the assertions and fixtures in this method. |
| function | [RobotsTxtParserTest.longestMatchingPathWins](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:62>) | 62–72 | Tests longest matching path wins using the assertions and fixtures in this method. |
| function | [RobotsTxtParserTest.commentsAndBlankLinesAreIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/RobotsTxtParserTest.java:74>) | 74–86 | Tests comments and blank lines are ignored using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/SsrfProtectionTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SsrfProtectionTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/SsrfProtectionTest.java:36>) | 36–177 | Test fixtures and regression assertions for SsrfProtection. |

## backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlCanonicalizerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:14>) | 14–85 | Test fixtures and regression assertions for UrlCanonicalizer. |
| function | [UrlCanonicalizerTest.trailingSlashIsRemoved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:16>) | 16–21 | Tests trailing slash is removed using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.trailingSlashOnPathIsRemoved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:23>) | 23–27 | Tests trailing slash on path is removed using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.fragmentIsRemoved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:29>) | 29–33 | Tests fragment is removed using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.schemeAndHostAreLowercasedButPathIsNot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:35>) | 35–40 | Tests scheme and host are lowercased but path is not using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.defaultPortsAreRemoved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:42>) | 42–46 | Tests default ports are removed using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.nonDefaultPortIsKept](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:48>) | 48–51 | Tests non default port is kept using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.queryStringIsPreserved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:53>) | 53–61 | Tests query string is preserved using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.malformedUrlIsReturnedAsIsWithoutFragment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:63>) | 63–67 | Tests malformed url is returned as is without fragment using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.nullAndBlankAreHandled](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:69>) | 69–73 | Tests null and blank are handled using the assertions and fixtures in this method. |
| function | [UrlCanonicalizerTest.frontierTreatsVariantsOfSameUrlAsDuplicate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlCanonicalizerTest.java:75>) | 75–84 | Tests frontier treats variants of same url as duplicate using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlFilterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:12>) | 12–162 | Test fixtures and regression assertions for UrlFilter. |
| function | [UrlFilterTest.rejectsNegativeMaxDepth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:14>) | 14–17 | Tests rejects negative max depth using the assertions and fixtures in this method. |
| function | [UrlFilterTest.acceptsHtmlPageInsideAllowedDomain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:19>) | 19–24 | Tests accepts html page inside allowed domain using the assertions and fixtures in this method. |
| function | [UrlFilterTest.rejectsUrlDeeperThanMaxDepth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:26>) | 26–32 | Tests rejects url deeper than max depth using the assertions and fixtures in this method. |
| function | [UrlFilterTest.rejectsDomainOutsideAllowedSet](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:34>) | 34–39 | Tests rejects domain outside allowed set using the assertions and fixtures in this method. |
| function | [UrlFilterTest.emptyAllowedDomainsMeansNoDomainRestriction](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:42>) | 42–47 | Tests empty allowed domains means no domain restriction using the assertions and fixtures in this method. |
| function | [UrlFilterTest.subdomainOfAllowedDomainIsAccepted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:50>) | 50–56 | Tests subdomain of allowed domain is accepted using the assertions and fixtures in this method. |
| function | [UrlFilterTest.rejectsNonHtmlFileExtensions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:58>) | 58–67 | Tests rejects non html file extensions using the assertions and fixtures in this method. |
| function | [UrlFilterTest.acceptsHtmlAndExtensionlessPaths](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:69>) | 69–76 | Tests accepts html and extensionless paths using the assertions and fixtures in this method. |
| function | [UrlFilterTest.dotInHostIsNotTreatedAsFileExtension](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:79>) | 79–84 | Tests dot in host is not treated as file extension using the assertions and fixtures in this method. |
| function | [UrlFilterTest.rejectsNonHttpSchemes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:86>) | 86–95 | Tests rejects non http schemes using the assertions and fixtures in this method. |
| function | [UrlFilterTest.totalRejectedSumsEveryReason](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:97>) | 97–107 | Tests total rejected sums every reason using the assertions and fixtures in this method. |
| function | [UrlFilterTest.foreignLanguageSubdomainsAreRejectedButEnglishIsKept](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:118>) | 118–138 | Tests foreign language subdomains are rejected but english is kept using the assertions and fixtures in this method. |
| function | [UrlFilterTest.hostPrefixMatchRequiresADotAndDoesNotCatchSimilarNames](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:144>) | 144–153 | Tests host prefix match requires a dot and does not catch similar names using the assertions and fixtures in this method. |
| function | [UrlFilterTest.emptyPrefixSetRejectsNothingExtra](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlFilterTest.java:156>) | 156–161 | Tests empty prefix set rejects nothing extra using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [UrlSeenFilterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:20>) | 20–159 | Test fixtures and regression assertions for UrlSeenFilter. |
| function | [UrlSeenFilterTest.firstSightOfUrlIsNew](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:22>) | 22–29 | Tests first sight of url is new using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.seenBeforeDoesNotRecord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:31>) | 31–39 | Tests seen before does not record using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.blankUrlIsNeverAccepted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:41>) | 41–47 | Tests blank url is never accepted using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.filterIsSizedForUrlsSeenNotPagesStored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:54>) | 54–62 | Tests filter is sized for urls seen not pages stored using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.smallCrawlStillGetsMinimumFilterSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:64>) | 64–68 | Tests small crawl still gets minimum filter size using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.concurrentMarkOfSameUrlLetsExactlyOneThrough](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:75>) | 75–103 | Tests concurrent mark of same url lets exactly one through using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.withoutStorageNothingIsWritten](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:105>) | 105–113 | Tests without storage nothing is written using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.storageRecordsEverySeenUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:115>) | 115–129 | Tests storage records every seen url using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.replayRebuildsFilterFromStorage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:132>) | 132–151 | Tests replay rebuilds filter from storage using the assertions and fixtures in this method. |
| function | [UrlSeenFilterTest.replayOnMissingFileReturnsZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/crawler/UrlSeenFilterTest.java:153>) | 153–158 | Tests replay on missing file returns zero using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BloomFilterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:9>) | 9–81 | Test fixtures and regression assertions for BloomFilter. |
| function | [BloomFilterTest.constructorRejectsInvalidArguments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:11>) | 11–16 | Tests constructor rejects invalid arguments using the assertions and fixtures in this method. |
| function | [BloomFilterTest.mightContainOnEmptyFilterIsFalse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:18>) | 18–22 | Tests might contain on empty filter is false using the assertions and fixtures in this method. |
| function | [BloomFilterTest.singleItemAddedIsAlwaysFound](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:24>) | 24–29 | Tests single item added is always found using the assertions and fixtures in this method. |
| function | [BloomFilterTest.addingSameItemTwiceIsIdempotent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:31>) | 31–37 | Tests adding same item twice is idempotent using the assertions and fixtures in this method. |
| function | [BloomFilterTest.neverProducesFalseNegative](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:39>) | 39–50 | Tests never produces false negative using the assertions and fixtures in this method. |
| function | [BloomFilterTest.falsePositiveRateIsApproximatelyAsConfigured](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:52>) | 52–71 | Tests false positive rate is approximately as configured using the assertions and fixtures in this method. |
| function | [BloomFilterTest.vietnameseUrlsWithDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/BloomFilterTest.java:73>) | 73–80 | Tests vietnamese urls with diacritics using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [HeapifyAndFreezeTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:17>) | 17–153 | Test fixtures and regression assertions for HeapifyAndFreeze. |
| function | [HeapifyAndFreezeTest.heapifyProducesValidHeapOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:21>) | 21–31 | Tests heapify produces valid heap order using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.heapifyOnEmptyCollectionWorks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:33>) | 33–38 | Tests heapify on empty collection works using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.heapifyMatchesRepeatedInsertOnRandomData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:40>) | 40–58 | Tests heapify matches repeated insert on random data using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.heapMaintainsMinimumAfterMixedOperations](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:60>) | 60–69 | Tests heap maintains minimum after mixed operations using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.topKStillCorrectAfterHoleOptimisation](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:71>) | 71–77 | Tests top k still correct after hole optimisation using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.frozenMatrixProducesSameResultAsAdjacencyList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:81>) | 81–98 | Tests frozen matrix produces same result as adjacency list using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.freezePreservesNnz](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:100>) | 100–110 | Tests freeze preserves nnz using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.freezeReducesEstimatedMemory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:112>) | 112–122 | Tests freeze reduces estimated memory using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.setAfterFreezeIsRejected](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:124>) | 124–130 | Tests set after freeze is rejected using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.freezeIsIdempotent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:132>) | 132–138 | Tests freeze is idempotent using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.densityMatchesNnzOverCells](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:140>) | 140–146 | Tests density matches nnz over cells using the assertions and fixtures in this method. |
| function | [HeapifyAndFreezeTest.emptyFrozenMatrixMultipliesToZeros](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/HeapifyAndFreezeTest.java:148>) | 148–152 | Tests empty frozen matrix multiplies to zeros using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [LRUCacheTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:14>) | 14–99 | Test fixtures and regression assertions for LRUCache. |
| function | [LRUCacheTest.constructorRejectsNonPositiveCapacity](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:16>) | 16–19 | Tests constructor rejects non positive capacity using the assertions and fixtures in this method. |
| function | [LRUCacheTest.getOnEmptyCacheReturnsNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:21>) | 21–25 | Tests get on empty cache returns null using the assertions and fixtures in this method. |
| function | [LRUCacheTest.singleEntryPutAndGet](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:27>) | 27–32 | Tests single entry put and get using the assertions and fixtures in this method. |
| function | [LRUCacheTest.evictsLeastRecentlyUsedWhenOverCapacity](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:34>) | 34–45 | Tests evicts least recently used when over capacity using the assertions and fixtures in this method. |
| function | [LRUCacheTest.puttingExistingKeyUpdatesValueAndRecency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:47>) | 47–58 | Tests putting existing key updates value and recency using the assertions and fixtures in this method. |
| function | [LRUCacheTest.duplicatePutsDoNotGrowSize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:60>) | 60–68 | Tests duplicate puts do not grow size using the assertions and fixtures in this method. |
| function | [LRUCacheTest.concurrentAccessDoesNotCorruptState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/LRUCacheTest.java:70>) | 70–98 | Tests concurrent access does not corrupt state using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MinHeapTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:13>) | 13–85 | Test fixtures and regression assertions for MinHeap. |
| function | [MinHeapTest.peekAndExtractOnEmptyHeapThrows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:15>) | 15–21 | Tests peek and extract on empty heap throws using the assertions and fixtures in this method. |
| function | [MinHeapTest.singleElement](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:23>) | 23–30 | Tests single element using the assertions and fixtures in this method. |
| function | [MinHeapTest.extractsInAscendingOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:32>) | 32–45 | Tests extracts in ascending order using the assertions and fixtures in this method. |
| function | [MinHeapTest.duplicateValuesHandledCorrectly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:47>) | 47–58 | Tests duplicate values handled correctly using the assertions and fixtures in this method. |
| function | [MinHeapTest.topKReturnsDescendingLargest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:60>) | 60–65 | Tests top k returns descending largest using the assertions and fixtures in this method. |
| function | [MinHeapTest.topKWithEmptyCollectionReturnsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:67>) | 67–71 | Tests top k with empty collection returns empty using the assertions and fixtures in this method. |
| function | [MinHeapTest.topKWithKGreaterThanSizeReturnsAllSorted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:73>) | 73–78 | Tests top k with k greater than size returns all sorted using the assertions and fixtures in this method. |
| function | [MinHeapTest.topKWithKZeroReturnsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/MinHeapTest.java:80>) | 80–84 | Tests top k with k zero returns empty using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SparseMatrixTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:9>) | 9–58 | Test fixtures and regression assertions for SparseMatrix. |
| function | [SparseMatrixTest.multiplyOnEmptyMatrixReturnsZeroVector](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:11>) | 11–17 | Tests multiply on empty matrix returns zero vector using the assertions and fixtures in this method. |
| function | [SparseMatrixTest.singleEntryMultiply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:19>) | 19–25 | Tests single entry multiply using the assertions and fixtures in this method. |
| function | [SparseMatrixTest.multipleEntriesSameRowAreSummed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:27>) | 27–35 | Tests multiple entries same row are summed using the assertions and fixtures in this method. |
| function | [SparseMatrixTest.outOfBoundsSetThrows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:37>) | 37–42 | Tests out of bounds set throws using the assertions and fixtures in this method. |
| function | [SparseMatrixTest.multiplyWithWrongVectorLengthThrows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:44>) | 44–48 | Tests multiply with wrong vector length throws using the assertions and fixtures in this method. |
| function | [SparseMatrixTest.nnzCountsOnlyExplicitlySetEntries](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SparseMatrixTest.java:50>) | 50–57 | Tests nnz counts only explicitly set entries using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SyllableTrieTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:11>) | 11–145 | Test fixtures and regression assertions for SyllableTrie. |
| function | [SyllableTrieTest.syllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:13>) | 13–15 | Tests syllables using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.storesAndRetrievesWordWeight](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:17>) | 17–25 | Tests stores and retrieves word weight using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.prefixOfAWordIsNotItselfAWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:27>) | 27–35 | Tests prefix of a word is not itself a word using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.childReturnsNoneForUnknownSyllable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:37>) | 37–45 | Tests child returns none for unknown syllable using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.deadEndIsDetectableAfterOneStep](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:51>) | 51–60 | Tests dead end is detectable after one step using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.sameWordFromTwoSourcesKeepsLargerWeight](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:62>) | 62–71 | Tests same word from two sources keeps larger weight using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.wordsSharingPrefixShareNodes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:73>) | 73–85 | Tests words sharing prefix share nodes using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.survivesRehashingWithManyWords](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:91>) | 91–105 | Tests survives rehashing with many words using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.sameSyllableUnderManyParentsStaysCorrect](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:112>) | 112–124 | Tests same syllable under many parents stays correct using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.emptyInsertIsIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:126>) | 126–132 | Tests empty insert is ignored using the assertions and fixtures in this method. |
| function | [SyllableTrieTest.walk](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/SyllableTrieTest.java:135>) | 135–144 | Tests walk using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/datastructure/TrieTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TrieTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:12>) | 12–144 | Test fixtures and regression assertions for Trie. |
| function | [TrieTest.searchOnEmptyTrieReturnsFalse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:14>) | 14–19 | Tests search on empty trie returns false using the assertions and fixtures in this method. |
| function | [TrieTest.insertAndSearchSingleWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:21>) | 21–28 | Tests insert and search single word using the assertions and fixtures in this method. |
| function | [TrieTest.prefixOfAnInsertedWordIsNotItselfAWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:30>) | 30–36 | Tests prefix of an inserted word is not itself a word using the assertions and fixtures in this method. |
| function | [TrieTest.duplicateInsertsIncreaseFrequencyAndRankHigher](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:38>) | 38–48 | Tests duplicate inserts increase frequency and rank higher using the assertions and fixtures in this method. |
| function | [TrieTest.vietnameseUnicodeDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:50>) | 50–59 | Tests vietnamese unicode diacritics using the assertions and fixtures in this method. |
| function | [TrieTest.nfcAndNfdInputsOfSameWordAreTreatedAsEqual](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:61>) | 61–69 | Tests nfc and nfd inputs of same word are treated as equal using the assertions and fixtures in this method. |
| function | [TrieTest.getSuggestionsRespectsLimit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:71>) | 71–81 | Tests get suggestions respects limit using the assertions and fixtures in this method. |
| function | [TrieTest.nonExistentPrefixReturnsEmptyList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:83>) | 83–88 | Tests non existent prefix returns empty list using the assertions and fixtures in this method. |
| function | [TrieTest.clearRemovesAllWords](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:90>) | 90–107 | Tests clear removes all words using the assertions and fixtures in this method. |
| function | [TrieTest.lookupKeyCanDifferFromDisplayString](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:109>) | 109–120 | Tests lookup key can differ from display string using the assertions and fixtures in this method. |
| function | [TrieTest.duplicateDisplayStringsAreMergedInSuggestions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:122>) | 122–133 | Tests duplicate display strings are merged in suggestions using the assertions and fixtures in this method. |
| function | [TrieTest.frequencyArgumentDrivesRanking](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/datastructure/TrieTest.java:135>) | 135–143 | Tests frequency argument drives ranking using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EvaluationMetricsTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:19>) | 19–199 | Test fixtures and regression assertions for EvaluationMetrics. |
| function | [EvaluationMetricsTest.precisionAtKCountsRelevantInTopK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:23>) | 23–31 | Tests precision at k counts relevant in top k using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.precisionAtKDividesByKNotByResultCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:33>) | 33–40 | Tests precision at k divides by k not by result count using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.unlabelledDocumentsCountAsIrrelevant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:42>) | 42–46 | Tests unlabelled documents count as irrelevant using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.recallAtKDividesByTotalRelevant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:50>) | 50–56 | Tests recall at k divides by total relevant using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.recallIsZeroWhenNothingIsLabelledRelevant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:58>) | 58–61 | Tests recall is zero when nothing is labelled relevant using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.averagePrecisionRewardsEarlyRelevantResults](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:65>) | 65–75 | Tests average precision rewards early relevant results using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.averagePrecisionIsOneForPerfectRanking](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:77>) | 77–84 | Tests average precision is one for perfect ranking using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.averagePrecisionPenalisesMissedRelevantDocuments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:86>) | 86–94 | Tests average precision penalises missed relevant documents using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.averagePrecisionIsSensitiveToOrderUnlikePrecisionAtK](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:96>) | 96–107 | Tests average precision is sensitive to order unlike precision at k using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.ndcgMatchesHandComputedValue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:111>) | 111–123 | Tests ndcg matches hand computed value using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.ndcgIsOneForIdealOrdering](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:125>) | 125–130 | Tests ndcg is one for ideal ordering using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.ndcgPrefersHighlyRelevantDocumentFirst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:132>) | 132–141 | Tests ndcg prefers highly relevant document first using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.ndcgIsZeroWhenNoJudgmentsExist](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:143>) | 143–146 | Tests ndcg is zero when no judgments exist using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.ndcgStaysWithinUnitInterval](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:148>) | 148–154 | Tests ndcg stays within unit interval using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.reciprocalRankUsesFirstRelevantPosition](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:158>) | 158–162 | Tests reciprocal rank uses first relevant position using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.reciprocalRankIsOneWhenTargetIsFirst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:164>) | 164–167 | Tests reciprocal rank is one when target is first using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.reciprocalRankIsZeroWhenTargetIsAbsent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:169>) | 169–172 | Tests reciprocal rank is zero when target is absent using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.successAtKRespectsCutoff](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:174>) | 174–179 | Tests success at k respects cutoff using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.meanAveragesAcrossQueries](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:183>) | 183–188 | Tests mean averages across queries using the assertions and fixtures in this method. |
| function | [EvaluationMetricsTest.f1CombinesPrecisionAndRecall](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/EvaluationMetricsTest.java:190>) | 190–198 | Tests f1 combines precision and recall using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/eval/RankingQualityTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RankingQualityTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/RankingQualityTest.java:66>) | 66–165 | Test fixtures and regression assertions for RankingQuality. |
| function | [RankingQualityTest.rankingQualityStaysAboveThreshold](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/RankingQualityTest.java:101>) | 101–153 | Tests ranking quality stays above threshold using the assertions and fixtures in this method. |
| function | [RankingQualityTest.buildIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/RankingQualityTest.java:156>) | 156–164 | Tests build index using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SignificanceTestTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:24>) | 24–298 | Test fixtures and regression assertions for SignificanceTest. |
| function | [SignificanceTestTest.df1MatchesCauchy](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:32>) | 32–40 | Tests df1 matches cauchy using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.df2MatchesClosedForm](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:42>) | 42–50 | Tests df2 matches closed form using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.zeroTGivesPOne](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:52>) | 52–58 | Tests zero t gives p one using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.symmetricInT](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:60>) | 60–67 | Tests symmetric in t using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.monotoneDecreasingInT](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:69>) | 69–78 | Tests monotone decreasing in t using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.heavierTailsAtLowDf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:80>) | 80–87 | Tests heavier tails at low df using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.quantileMatchesPublishedTable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:93>) | 93–102 | Tests quantile matches published table using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.quantileInvertsDistribution](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:104>) | 104–112 | Tests quantile inverts distribution using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.quantileApproachesNormal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:114>) | 114–119 | Tests quantile approaches normal using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.incompleteBetaUniformCase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:125>) | 125–131 | Tests incomplete beta uniform case using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.incompleteBetaSymmetry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:133>) | 133–138 | Tests incomplete beta symmetry using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.logGammaMatchesFactorial](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:140>) | 140–148 | Tests log gamma matches factorial using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.identicalSeriesShowNoEffect](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:154>) | 154–165 | Tests identical series show no effect using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.consistentImprovementIsSignificant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:167>) | 167–184 | Tests consistent improvement is significant using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.noisyTinyDifferenceIsNotSignificant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:186>) | 186–197 | Tests noisy tiny difference is not significant using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.meanDifferenceEqualsDifferenceOfMeans](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:199>) | 199–210 | Tests mean difference equals difference of means using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.confidenceIntervalIsCentred](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:212>) | 212–222 | Tests confidence interval is centred using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.randomizationPValueHasFloor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:224>) | 224–244 | Tests randomization p value has floor using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.resultsAreReproducible](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:246>) | 246–253 | Tests results are reproducible using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.swappingArgumentsFlipsSignOnly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:255>) | 255–267 | Tests swapping arguments flips sign only using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.mismatchedLengthsRejected](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:269>) | 269–274 | Tests mismatched lengths rejected using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.singleObservationDegradesGracefully](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:276>) | 276–285 | Tests single observation degrades gracefully using the assertions and fixtures in this method. |
| function | [SignificanceTestTest.constantNonZeroDifferenceDoesNotProduceNaN](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/eval/SignificanceTestTest.java:287>) | 287–297 | Tests constant non zero difference does not produce na n using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CompressedPostingsTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:20>) | 20–130 | Test fixtures and regression assertions for CompressedPostings. |
| function | [CompressedPostingsTest.posting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:22>) | 22–25 | Tests posting using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.handWorkedExample](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:27>) | 27–45 | Tests hand worked example using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.roundTripRestoresTermFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:47>) | 47–56 | Tests round trip restores term frequency using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.emptyList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:58>) | 58–65 | Tests empty list using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.postingWithoutPositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:67>) | 67–72 | Tests posting without positions using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.positionsResetAtPostingBoundary](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:74>) | 74–80 | Tests positions reset at posting boundary using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.enforcesTermFrequencyInvariant](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:82>) | 82–90 | Tests enforces term frequency invariant using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.randomisedRoundTrip](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:92>) | 92–116 | Tests randomised round trip using the assertions and fixtures in this method. |
| function | [CompressedPostingsTest.largeGapsUseMultipleBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedPostingsTest.java:118>) | 118–129 | Tests large gaps use multiple bytes using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/CompressedTextTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CompressedTextTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedTextTest.java:11>) | 11–69 | Test fixtures and regression assertions for CompressedText. |
| function | [CompressedTextTest.roundTripPreservesVietnameseText](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedTextTest.java:13>) | 13–19 | Tests round trip preserves vietnamese text using the assertions and fixtures in this method. |
| function | [CompressedTextTest.handlesEmptyAndNull](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedTextTest.java:21>) | 21–27 | Tests handles empty and null using the assertions and fixtures in this method. |
| function | [CompressedTextTest.actuallyCompresses](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedTextTest.java:29>) | 29–42 | Tests actually compresses using the assertions and fixtures in this method. |
| function | [CompressedTextTest.indexKeepsBodyTextOutOfTheDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/CompressedTextTest.java:44>) | 44–68 | Tests index keeps body text out of the document using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/IndexPersistenceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [IndexPersistenceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/IndexPersistenceTest.java:16>) | 16–90 | Test fixtures and regression assertions for IndexPersistence. |
| function | [IndexPersistenceTest.saveAndLoadRoundTripPreservesIndexState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/IndexPersistenceTest.java:18>) | 18–39 | Tests save and load round trip preserves index state using the assertions and fixtures in this method. |
| function | [IndexPersistenceTest.loadRejectsIndexBuiltByADifferentTokenizer](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/IndexPersistenceTest.java:49>) | 49–71 | Tests load rejects index built by a different tokenizer using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [InvertedIndexTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:11>) | 11–82 | Test fixtures and regression assertions for InvertedIndex. |
| function | [InvertedIndexTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:13>) | 13–19 | Tests doc using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.emptyIndexReturnsEmptyPostings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:21>) | 21–27 | Tests empty index returns empty postings using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.singleDocumentIndexing](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:29>) | 29–38 | Tests single document indexing using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.postingListsStayOrderedByDocId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:40>) | 40–52 | Tests posting lists stay ordered by doc id using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.diacriticAndNoDiacriticFormsShareThePosting](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:54>) | 54–65 | Tests diacritic and no diacritic forms share the posting using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.documentFrequencyCountsDistinctDocuments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:67>) | 67–74 | Tests document frequency counts distinct documents using the assertions and fixtures in this method. |
| function | [InvertedIndexTest.docLengthTracksTokenCountAfterStopwordRemoval](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/InvertedIndexTest.java:76>) | 76–81 | Tests doc length tracks token count after stopword removal using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MaxWeightSegmenterTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:20>) | 20–136 | Test fixtures and regression assertions for MaxWeightSegmenter. |
| function | [MaxWeightSegmenterTest.segment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:25>) | 25–34 | Tests segment using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.segmenterOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:36>) | 36–42 | Tests segmenter of using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.emptyInputGivesNoTokens](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:44>) | 44–49 | Tests empty input gives no tokens using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.unknownSyllablesEachBecomeTheirOwnToken](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:51>) | 51–56 | Tests unknown syllables each become their own token using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.resolvesAmbiguityThatGreedyLongestMatchingGetsWrong](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:63>) | 63–74 | Tests resolves ambiguity that greedy longest matching gets wrong using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.stillPrefersLongWordWhenItScoresHigher](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:77>) | 77–85 | Tests still prefers long word when it scores higher using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.mergesUpToFourSyllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:87>) | 87–91 | Tests merges up to four syllables using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.neverMergesBeyondMaxSyllables](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:97>) | 97–103 | Tests never merges beyond max syllables using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.unknownSyllableInTheMiddleDoesNotBreakThePath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:109>) | 109–113 | Tests unknown syllable in the middle does not break the path using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.boundariesCoverEveryInputSyllableExactlyOnce](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:115>) | 115–126 | Tests boundaries cover every input syllable exactly once using the assertions and fixtures in this method. |
| function | [MaxWeightSegmenterTest.realDictionaryResolvesNhaHangXom](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/MaxWeightSegmenterTest.java:129>) | 129–135 | Tests real dictionary resolves nha hang xom using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/PostingCursorTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PostingCursorTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:13>) | 13–117 | Test fixtures and regression assertions for PostingCursor. |
| function | [PostingCursorTest.postings](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:15>) | 15–21 | Tests postings using the assertions and fixtures in this method. |
| function | [PostingCursorTest.emptyCursorIsImmediatelyExhausted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:23>) | 23–29 | Tests empty cursor is immediately exhausted using the assertions and fixtures in this method. |
| function | [PostingCursorTest.iteratesInAscendingOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:31>) | 31–43 | Tests iterates in ascending order using the assertions and fixtures in this method. |
| function | [PostingCursorTest.skipToLandsOnExactMatch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:45>) | 45–50 | Tests skip to lands on exact match using the assertions and fixtures in this method. |
| function | [PostingCursorTest.skipToLandsOnFirstGreaterWhenNoExactMatch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:52>) | 52–57 | Tests skip to lands on first greater when no exact match using the assertions and fixtures in this method. |
| function | [PostingCursorTest.skipToBeyondEndExhaustsCursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:59>) | 59–64 | Tests skip to beyond end exhausts cursor using the assertions and fixtures in this method. |
| function | [PostingCursorTest.skipToBackwardsIsNoOp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:66>) | 66–72 | Tests skip to backwards is no op using the assertions and fixtures in this method. |
| function | [PostingCursorTest.gallopingFindsEveryTargetInLargeList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:74>) | 74–86 | Tests galloping finds every target in large list using the assertions and fixtures in this method. |
| function | [PostingCursorTest.gallopingMatchesLinearScanOnEveryPosition](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:88>) | 88–106 | Tests galloping matches linear scan on every position using the assertions and fixtures in this method. |
| function | [PostingCursorTest.exposesTermFrequencyAndPositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/PostingCursorTest.java:108>) | 108–116 | Tests exposes term frequency and positions using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/VByteCodecTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VByteCodecTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:14>) | 14–153 | Test fixtures and regression assertions for VByteCodec. |
| function | [VByteCodecTest.emptyListEncodesToEmptyArray](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:16>) | 16–21 | Tests empty list encodes to empty array using the assertions and fixtures in this method. |
| function | [VByteCodecTest.roundTripPreservesValues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:23>) | 23–28 | Tests round trip preserves values using the assertions and fixtures in this method. |
| function | [VByteCodecTest.smallDeltasUseOneByteEach](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:30>) | 30–35 | Tests small deltas use one byte each using the assertions and fixtures in this method. |
| function | [VByteCodecTest.compressionBeatsRawIntOnRealisticPostingList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:37>) | 37–51 | Tests compression beats raw int on realistic posting list using the assertions and fixtures in this method. |
| function | [VByteCodecTest.handlesLargeDeltasSpanningMultipleBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:53>) | 53–58 | Tests handles large deltas spanning multiple bytes using the assertions and fixtures in this method. |
| function | [VByteCodecTest.randomSortedListsRoundTrip](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:60>) | 60–73 | Tests random sorted lists round trip using the assertions and fixtures in this method. |
| function | [VByteCodecTest.rejectsUnsortedInput](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:75>) | 75–79 | Tests rejects unsorted input using the assertions and fixtures in this method. |
| function | [VByteCodecTest.rejectsNegativeValues](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:81>) | 81–85 | Tests rejects negative values using the assertions and fixtures in this method. |
| function | [VByteCodecTest.encodedSizeMatchesActualEncoding](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:87>) | 87–94 | Tests encoded size matches actual encoding using the assertions and fixtures in this method. |
| function | [VByteCodecTest.segmentsRoundTripPreservesEachSegment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:98>) | 98–112 | Tests segments round trip preserves each segment using the assertions and fixtures in this method. |
| function | [VByteCodecTest.segmentBoundaryResetsDeltaBase](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:114>) | 114–124 | Tests segment boundary resets delta base using the assertions and fixtures in this method. |
| function | [VByteCodecTest.segmentsRejectUnsortedWithinSegment](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:126>) | 126–130 | Tests segments reject unsorted within segment using the assertions and fixtures in this method. |
| function | [VByteCodecTest.manySegmentsRoundTripOnRandomData](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VByteCodecTest.java:132>) | 132–152 | Tests many segments round trip on random data using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VietnameseTokenizerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:12>) | 12–105 | Test fixtures and regression assertions for VietnameseTokenizer. |
| function | [VietnameseTokenizerTest.emptyAndBlankTextReturnsEmptyList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:16>) | 16–21 | Tests empty and blank text returns empty list using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.stopwordsAreRemoved](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:23>) | 23–27 | Tests stopwords are removed using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.compoundWordsAreMerged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:29>) | 29–33 | Tests compound words are merged using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.singleSyllableWordsNotInDictionaryStayUnmerged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:35>) | 35–40 | Tests single syllable words not in dictionary stay unmerged using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.ambiguousPhraseIsSegmentedByGlobalScoreNotGreedily](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:47>) | 47–50 | Tests ambiguous phrase is segmented by global score not greedily using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.sameCompoundIsStillMergedInAnUnambiguousSentence](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:53>) | 53–56 | Tests same compound is still merged in an unambiguous sentence using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.compoundIsNotDroppedWhenOneSyllableIsAStopword](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:65>) | 65–69 | Tests compound is not dropped when one syllable is a stopword using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.dictionaryIsSharedAcrossInstances](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:72>) | 72–77 | Tests dictionary is shared across instances using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.diacriticFormIsProvidedForEachToken](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:79>) | 79–85 | Tests diacritic form is provided for each token using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.stripDiacriticsHandlesDStroke](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:87>) | 87–90 | Tests strip diacritics handles d stroke using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.punctuationIsStripped](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:92>) | 92–98 | Tests punctuation is stripped using the assertions and fixtures in this method. |
| function | [VietnameseTokenizerTest.terms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/index/VietnameseTokenizerTest.java:100>) | 100–104 | Tests terms using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QueryAstTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:16>) | 16–145 | Test fixtures and regression assertions for QueryAst. |
| function | [QueryAstTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:20>) | 20–27 | Tests doc using the assertions and fixtures in this method. |
| function | [QueryAstTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:29>) | 29–36 | Tests set up using the assertions and fixtures in this method. |
| function | [QueryAstTest.termNodeReturnsPostingList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:38>) | 38–41 | Tests term node returns posting list using the assertions and fixtures in this method. |
| function | [QueryAstTest.termNodeEstimatedSizeIsDocumentFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:43>) | 43–47 | Tests term node estimated size is document frequency using the assertions and fixtures in this method. |
| function | [QueryAstTest.andNodeIntersects](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:49>) | 49–53 | Tests and node intersects using the assertions and fixtures in this method. |
| function | [QueryAstTest.andNodeShortCircuitsOnEmptyChild](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:55>) | 55–59 | Tests and node short circuits on empty child using the assertions and fixtures in this method. |
| function | [QueryAstTest.orNodeUnitesAndKeepsSortedOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:61>) | 61–66 | Tests or node unites and keeps sorted order using the assertions and fixtures in this method. |
| function | [QueryAstTest.orInsideAndWorks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:68>) | 68–75 | Tests or inside and works using the assertions and fixtures in this method. |
| function | [QueryAstTest.notInsideAndSubtracts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:77>) | 77–84 | Tests not inside and subtracts using the assertions and fixtures in this method. |
| function | [QueryAstTest.standaloneNotIsRejectedWithClearMessage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:86>) | 86–91 | Tests standalone not is rejected with clear message using the assertions and fixtures in this method. |
| function | [QueryAstTest.andOfOnlyNegationsIsRejected](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:93>) | 93–97 | Tests and of only negations is rejected using the assertions and fixtures in this method. |
| function | [QueryAstTest.phraseNodeRequiresConsecutivePositions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:99>) | 99–111 | Tests phrase node requires consecutive positions using the assertions and fixtures in this method. |
| function | [QueryAstTest.phraseNodeRejectsNonAdjacentTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:113>) | 113–119 | Tests phrase node rejects non adjacent terms using the assertions and fixtures in this method. |
| function | [QueryAstTest.describeProducesReadableTree](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:121>) | 121–127 | Tests describe produces readable tree using the assertions and fixtures in this method. |
| function | [QueryAstTest.parserBuildsOrTreeFromKeyword](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:129>) | 129–137 | Tests parser builds or tree from keyword using the assertions and fixtures in this method. |
| function | [QueryAstTest.parserExtractsSiteOperator](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/ast/QueryAstTest.java:139>) | 139–144 | Tests parser extracts site operator using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CandidateResolverTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:26>) | 26–169 | Test fixtures and regression assertions for CandidateResolver. |
| function | [CandidateResolverTest.document](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:31>) | 31–38 | Tests document using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:40>) | 40–47 | Tests set up using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.resolve](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:49>) | 49–51 | Tests resolve using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.corpusAssumptions](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:53>) | 53–60 | Tests corpus assumptions using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.fullMatchIsNotRelaxed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:62>) | 62–70 | Tests full match is not relaxed using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.unknownTermIsDropped](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:72>) | 72–80 | Tests unknown term is dropped using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.allUnknownTermsDroppedAtOnce](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:82>) | 82–89 | Tests all unknown terms dropped at once using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.dropsMostCommonTermFirst](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:91>) | 91–100 | Tests drops most common term first using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.scoringKeepsOriginalQueryTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:102>) | 102–111 | Tests scoring keeps original query terms using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.singleUnmatchedTermStaysEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:113>) | 113–120 | Tests single unmatched term stays empty using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.quotedPhraseIsNeverDropped](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:122>) | 122–131 | Tests quoted phrase is never dropped using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.exclusionSurvivesRelaxation](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:133>) | 133–141 | Tests exclusion survives relaxation using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.unmatchableOrGroupBailsOut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:143>) | 143–150 | Tests unmatchable or group bails out using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.relaxedCandidatesStaySorted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:152>) | 152–161 | Tests relaxed candidates stay sorted using the assertions and fixtures in this method. |
| function | [CandidateResolverTest.emptyQuery](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/CandidateResolverTest.java:163>) | 163–168 | Tests empty query using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PostingListMergerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:11>) | 11–79 | Test fixtures and regression assertions for PostingListMerger. |
| function | [PostingListMergerTest.p](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:13>) | 13–15 | Tests p using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectWithEmptyListsIsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:17>) | 17–21 | Tests intersect with empty lists is empty using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectFindsCommonDocIds](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:23>) | 23–28 | Tests intersect finds common doc ids using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectWithNoOverlapIsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:30>) | 30–35 | Tests intersect with no overlap is empty using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.unionCombinesAndDeduplicates](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:37>) | 37–42 | Tests union combines and deduplicates using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.unionWithEmptyListReturnsTheOther](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:44>) | 44–49 | Tests union with empty list returns the other using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.docIdsOfExtractsInOrder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:51>) | 51–55 | Tests doc ids of extracts in order using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectAllOfThreeTermsFindsCommonDocs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:57>) | 57–66 | Tests intersect all of three terms finds common docs using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectAllWithEmptyInputReturnsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:68>) | 68–71 | Tests intersect all with empty input returns empty using the assertions and fixtures in this method. |
| function | [PostingListMergerTest.intersectAllShortCircuitsWhenOneListIsEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/PostingListMergerTest.java:73>) | 73–78 | Tests intersect all short circuits when one list is empty using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/query/QueryParserTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [QueryParserTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:8>) | 8–72 | Test fixtures and regression assertions for QueryParser. |
| function | [QueryParserTest.emptyQueryReturnsAllEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:12>) | 12–18 | Tests empty query returns all empty using the assertions and fixtures in this method. |
| function | [QueryParserTest.simpleQueryProducesMustTermsOnly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:20>) | 20–27 | Tests simple query produces must terms only using the assertions and fixtures in this method. |
| function | [QueryParserTest.quotedPhraseIsExtractedSeparately](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:29>) | 29–35 | Tests quoted phrase is extracted separately using the assertions and fixtures in this method. |
| function | [QueryParserTest.dashExcludesSingleWord](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:37>) | 37–42 | Tests dash excludes single word using the assertions and fixtures in this method. |
| function | [QueryParserTest.combinedQueryWithPhraseMustAndExclusion](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:44>) | 44–51 | Tests combined query with phrase must and exclusion using the assertions and fixtures in this method. |
| function | [QueryParserTest.dashOnlyExcludesTheSingleFollowingSyllable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:53>) | 53–59 | Tests dash only excludes the single following syllable using the assertions and fixtures in this method. |
| function | [QueryParserTest.multipleQuotedPhrasesAreAllExtracted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:61>) | 61–65 | Tests multiple quoted phrases are all extracted using the assertions and fixtures in this method. |
| function | [QueryParserTest.blankPhraseIsIgnored](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/query/QueryParserTest.java:67>) | 67–71 | Tests blank phrase is ignored using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BM25ScorerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:12>) | 12–147 | Test fixtures and regression assertions for BM25Scorer. |
| function | [BM25ScorerTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:14>) | 14–21 | Tests doc using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.idfMatchesHandComputedValue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:25>) | 25–29 | Tests idf matches hand computed value using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.idfStaysPositiveEvenForTermInEveryDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:31>) | 31–39 | Tests idf stays positive even for term in every document using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.rarerTermsGetHigherIdf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:41>) | 41–45 | Tests rarer terms get higher idf using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.idfIsZeroForUnknownTerm](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:47>) | 47–50 | Tests idf is zero for unknown term using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.termFrequencySaturates](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:54>) | 54–75 | Tests term frequency saturates using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.scoreIsZeroWhenTermAbsentFromDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:77>) | 77–84 | Tests score is zero when term absent from document using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.emptyIndexScoresZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:86>) | 86–89 | Tests empty index scores zero using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.shorterDocumentWinsWhenTermFrequencyIsEqual](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:93>) | 93–106 | Tests shorter document wins when term frequency is equal using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.bParameterZeroDisablesLengthNormalisation](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:108>) | 108–119 | Tests b parameter zero disables length normalisation using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.isUsableAsRelevanceScorerAlongsideTfIdf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:123>) | 123–134 | Tests is usable as relevance scorer alongside tf idf using the assertions and fixtures in this method. |
| function | [BM25ScorerTest.averageDocLengthIsTrackedCorrectly](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/BM25ScorerTest.java:136>) | 136–146 | Tests average doc length is tracked correctly using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PageRankServiceTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:13>) | 13–107 | Test fixtures and regression assertions for PageRankService. |
| function | [PageRankServiceTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:15>) | 15–21 | Tests doc using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.emptyCorpusReturnsEmptyResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:23>) | 23–28 | Tests empty corpus returns empty result using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.symmetricCycleConvergesToUniformDistribution](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:30>) | 30–45 | Tests symmetric cycle converges to uniform distribution using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.scoresSumToApproximatelyOne](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:47>) | 47–61 | Tests scores sum to approximately one using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.danglingNodesGetEqualLowScore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:63>) | 63–76 | Tests dangling nodes get equal low score using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.moreIncomingLinksGivesHigherPageRank](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:78>) | 78–94 | Tests more incoming links gives higher page rank using the assertions and fixtures in this method. |
| function | [PageRankServiceTest.convergesWithinMaxIterations](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/PageRankServiceTest.java:96>) | 96–106 | Tests converges within max iterations using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ResultRankerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:14>) | 14–141 | Test fixtures and regression assertions for ResultRanker. |
| function | [ResultRankerTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:16>) | 16–22 | Tests doc using the assertions and fixtures in this method. |
| function | [ResultRankerTest.higherPageRankWinsWhenTfIdfIsEqual](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:24>) | 24–38 | Tests higher page rank wins when tf idf is equal using the assertions and fixtures in this method. |
| function | [ResultRankerTest.topNLimitsResultCount](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:40>) | 40–54 | Tests top n limits result count using the assertions and fixtures in this method. |
| function | [ResultRankerTest.resultsAreSortedDescendingByFinalScore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:56>) | 56–73 | Tests results are sorted descending by final score using the assertions and fixtures in this method. |
| function | [ResultRankerTest.snippetHighlightsMatchingKeywords](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:75>) | 75–86 | Tests snippet highlights matching keywords using the assertions and fixtures in this method. |
| function | [ResultRankerTest.emptyBodyProducesEmptySnippet](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:88>) | 88–98 | Tests empty body produces empty snippet using the assertions and fixtures in this method. |
| function | [ResultRankerTest.snippetDoesNotHighlightWordsDifferingOnlyByDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:100>) | 100–120 | Tests snippet does not highlight words differing only by diacritics using the assertions and fixtures in this method. |
| function | [ResultRankerTest.snippetStillHighlightsWhenUserTypesWithoutDiacritics](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ResultRankerTest.java:122>) | 122–140 | Tests snippet still highlights when user types without diacritics using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ScorerDecoratorTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:17>) | 17–141 | Test fixtures and regression assertions for ScorerDecorator. |
| function | [ScorerDecoratorTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:22>) | 22–29 | Tests doc using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.setUp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:31>) | 31–42 | Tests set up using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.pageRankBoostRaisesScoreOfMoreAuthoritativeDoc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:44>) | 44–56 | Tests page rank boost raises score of more authoritative doc using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.pageRankBoostIsInvariantToBaseScorerScale](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:58>) | 58–72 | Tests page rank boost is invariant to base scorer scale using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.zeroBaseScoreStaysZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:74>) | 74–80 | Tests zero base score stays zero using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.titleBoostRaisesScoreOfMatchingTitle](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:82>) | 82–95 | Tests title boost raises score of matching title using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.zeroWeightIsIdentity](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:97>) | 97–104 | Tests zero weight is identity using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.decoratorsComposeAndNamesChain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:106>) | 106–115 | Tests decorators compose and names chain using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.rejectsInvalidArguments](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:117>) | 117–125 | Tests rejects invalid arguments using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.factoryBuildsConfiguredChain](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:127>) | 127–134 | Tests factory builds configured chain using the assertions and fixtures in this method. |
| function | [ScorerDecoratorTest.factoryRejectsUnknownScorerType](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/ScorerDecoratorTest.java:136>) | 136–140 | Tests factory rejects unknown scorer type using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TfIdfScorerTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:12>) | 12–90 | Test fixtures and regression assertions for TfIdfScorer. |
| function | [TfIdfScorerTest.tfIsZeroForZeroFrequency](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:14>) | 14–17 | Tests tf is zero for zero frequency using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.tfIsLogNormalized](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:19>) | 19–23 | Tests tf is log normalized using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.idfIsZeroWhenTermInEveryDocument](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:25>) | 25–28 | Tests idf is zero when term in every document using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.idfIsHigherForRarerTerms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:30>) | 30–35 | Tests idf is higher for rarer terms using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.idfWithZeroDocumentFrequencyIsZero](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:37>) | 37–40 | Tests idf with zero document frequency is zero using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.doc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:42>) | 42–48 | Tests doc using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.docContainingTermScoresHigherThanDocWithout](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:50>) | 50–64 | Tests doc containing term scores higher than doc without using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.nonExistentTermProducesZeroScore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:66>) | 66–74 | Tests non existent term produces zero score using the assertions and fixtures in this method. |
| function | [TfIdfScorerTest.higherTermFrequencyInDocGivesHigherScore](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/ranking/TfIdfScorerTest.java:76>) | 76–89 | Tests higher term frequency in doc gives higher score using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [CrawlStatusTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:9>) | 9–56 | Test fixtures and regression assertions for CrawlStatus. |
| function | [CrawlStatusTest.startedCanGoToRunningOrFailed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:11>) | 11–15 | Tests started can go to running or failed using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.startedCannotJumpStraightToDone](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:17>) | 17–21 | Tests started cannot jump straight to done using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.runningCanGoToDoneOrFailed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:23>) | 23–27 | Tests running can go to done or failed using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.runningCannotGoBackToStarted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:29>) | 29–32 | Tests running cannot go back to started using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.terminalStatesAcceptNoTransition](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:34>) | 34–40 | Tests terminal states accept no transition using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.isTerminalIdentifiesEndStates](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:42>) | 42–48 | Tests is terminal identifies end states using the assertions and fixtures in this method. |
| function | [CrawlStatusTest.noStateCanTransitionToItself](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/CrawlStatusTest.java:50>) | 50–55 | Tests no state can transition to itself using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/service/EmptyCorpusFallbackTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [EmptyCorpusFallbackTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/EmptyCorpusFallbackTest.java:28>) | 28–49 | Test fixtures and regression assertions for EmptyCorpusFallback. |
| function | [EmptyCorpusFallbackTest.emptySourceDoesNotShadowTheSeedCorpus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/EmptyCorpusFallbackTest.java:43>) | 43–48 | Tests empty source does not shadow the seed corpus using the assertions and fixtures in this method. |

## backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchEngineFacadeApiTest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:36>) | 36–103 | Test fixtures and regression assertions for SearchEngineFacadeApi. |
| function | [SearchEngineFacadeApiTest.ensureNoStaleIndexFile](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:49>) | 49–53 | Tests ensure no stale index file using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.url](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:55>) | 55–57 | Tests url using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.searchReturnsMatchingDocumentWithSnippetAndScores](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:59>) | 59–72 | Tests search returns matching document with snippet and scores using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.searchWithNoMatchesReturnsEmptyResults](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:74>) | 74–80 | Tests search with no matches returns empty results using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.missingQueryParamReturns400](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:82>) | 82–86 | Tests missing query param returns400 using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.suggestReturnsSuggestionsForKnownPrefix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:88>) | 88–94 | Tests suggest returns suggestions for known prefix using the assertions and fixtures in this method. |
| function | [SearchEngineFacadeApiTest.publicEndpointsAreOpen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/src/test/java/com/vnsearch/service/SearchEngineFacadeApiTest.java:96>) | 96–102 | Tests public endpoints are open using the assertions and fixtures in this method. |

## backend/tools/build_dict.py

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [build_dict.has_vietnamese_char](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/tools/build_dict.py:42>) | 42–43 | Implements build_dict.has_vietnamese_char; executes the source-defined has_vietnamese_char operation. |
| function | [build_dict.is_clean](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/tools/build_dict.py:46>) | 46–48 | Implements build_dict.is_clean; executes the source-defined is_clean operation. |
| function | [build_dict.parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/tools/build_dict.py:51>) | 51–63 | Implements build_dict.parse; executes the source-defined parse operation. |
| function | [build_dict.feed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/backend/tools/build_dict.py:71>) | 71–95 | Implements build_dict.feed; executes the source-defined feed operation. |

## crawl-stats.bat

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [parse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.bat:18>) | 18–26 | Implements parse for crawl-stats; source operations include else. |
| function | [parsed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.bat:27>) | 27–34 | Implements parsed for crawl-stats. |
| function | [done](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.bat:35>) | 35–39 | Implements done for crawl-stats. |
| function | [fail](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.bat:40>) | 40–49 | Implements fail for crawl-stats; source operations include NOPAUSE. |
| function | [restore_cp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.bat:50>) | 50–52 | Implements restore_cp for crawl-stats. |

## crawl-stats.ps1

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [Format-Size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:15>) | 15–21 | Implements format- size for crawl-stats; source operations include param, return, f. |
| function | [Format-Age](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:23>) | 23–30 | Implements format- age for crawl-stats; source operations include param, return. |
| function | [Format-Span](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:32>) | 32–38 | Implements format- span for crawl-stats; source operations include param, return. |
| function | [Write-Field](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:40>) | 40–44 | Implements write- field for crawl-stats; source operations include param, Host. |
| function | [Write-Sub](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:46>) | 46–49 | Implements write- sub for crawl-stats; source operations include param, Host. |
| function | [Format-Url](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:51>) | 51–55 | Implements format- url for crawl-stats; source operations include param, Substring. |
| function | [Measure-Corpus](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:57>) | 57–185 | Implements measure- corpus for crawl-stats; source operations include param, StreamReader, ne, ReadLine, Trim, IndexOf, Substring, Add, StartsWith, Match, ContainsKey, LastIndexOf, Dispose, ExceptWith, foreach, elseif, ToArray, So. |
| function | [Add-Links](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:187>) | 187–206 | Implements add- links for crawl-stats; source operations include param, Trim, TrimEnd, IndexOf, Substring, foreach, Add, Matches. |
| function | [Get-ImagePath](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:208>) | 208–214 | Implements get- image path for crawl-stats; source operations include param, EndsWith, Substring. |
| function | [Measure-Images](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:216>) | 216–341 | Implements measure- images for crawl-stats; source operations include param, StreamReader, ne, ReadLine, Trim, StartsWith, Match, Add, ContainsKey, Split, LastIndexOf, and, Substring, ToLower, IsNullOrWhiteSpace, Dispose, foreach,. |
| function | [Show-ImageReport](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:343>) | 343–428 | Implements show- image report for crawl-stats; source operations include param, Field, Sub, Host, GetEnumerator, foreach, in, f. |
| function | [Get-CorpusKind](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:430>) | 430–437 | Implements get- corpus kind for crawl-stats; source operations include param, ToLower, EndsWith. |
| function | [Show-IndexReport](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:439>) | 439–499 | Implements show- index report for crawl-stats; source operations include param, Host, Max, Field, f, StreamReader, Read, Dispose, Match, foreach. |
| function | [Get-Host2](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:501>) | 501–509 | Implements get- host2 for crawl-stats; source operations include param, IndexOf, Substring, IndexOfAny. |
| function | [Show-Report](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/crawl-stats.ps1:511>) | 511–588 | Implements show- report for crawl-stats; source operations include param, Host, Max, Field, f, Size, GetEnumerator, foreach, in, Sub. |

## desktop-app/src/main/downloadManager.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [DownloadInfo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:17>) | 17–32 | Declares the shape of DownloadInfo used in downloadManager.ts. |
| class | [DownloadManager](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:51>) | 51–247 | Defines DownloadManager used in downloadManager.ts. |
| function | [DownloadManager.constructor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:58>) | 58–58 | Retains the trusted chrome web contents used to publish download updates. |
| function | [DownloadManager.watch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:70>) | 70–76 | Registers one will-download listener for each session using a WeakSet guard. |
| function | [DownloadManager.startTracking](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:78>) | 78–137 | Allocates download state and subscribes to progress and completion events. |
| function | [DownloadManager.measureSpeed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:150>) | 150–164 | Estimates byte throughput from timestamped adjacent progress samples. |
| function | [DownloadManager.list](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:166>) | 166–169 | Copies tracked download information and sorts it newest first. |
| function | [DownloadManager.pause](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:171>) | 171–173 | Implements DownloadManager.pause within downloadManager.ts. |
| function | [DownloadManager.resume](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:175>) | 175–183 | Implements DownloadManager.resume within downloadManager.ts. |
| function | [DownloadManager.cancel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:185>) | 185–187 | Implements DownloadManager.cancel within downloadManager.ts. |
| function | [DownloadManager.openFile](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:190>) | 190–199 | Implements DownloadManager.openFile within downloadManager.ts. |
| function | [DownloadManager.showInFolder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:202>) | 202–207 | Implements DownloadManager.showInFolder within downloadManager.ts. |
| function | [DownloadManager.remove](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:217>) | 217–223 | Implements DownloadManager.remove within downloadManager.ts. |
| function | [DownloadManager.clearFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:227>) | 227–235 | Implements DownloadManager.clearFinished within downloadManager.ts. |
| function | [DownloadManager.defaultDirectory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:238>) | 238–240 | Implements DownloadManager.defaultDirectory within downloadManager.ts. |
| function | [DownloadManager.emit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:242>) | 242–246 | Sends the current state snapshot to the trusted renderer when its web contents still exist. |
| function | [fileNameOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:250>) | 250–252 | Implements fileNameOf within downloadManager.ts. |

## desktop-app/src/main/index.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [createWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/index.ts:23>) | 23–70 | Implements createWindow within index.ts. |
| function | [openWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/index.ts:95>) | 95–97 | Implements openWindow within index.ts. |

## desktop-app/src/main/ipcHandler.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [registerIpcHandlers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/ipcHandler.ts:38>) | 38–89 | Implements registerIpcHandlers within ipcHandler.ts. |

## desktop-app/src/main/tabManager.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TabState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:18>) | 18–25 | Declares the shape of TabState used in tabManager.ts. |
| function | [incognitoSession](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:45>) | 45–47 | Implements incognitoSession within tabManager.ts. |
| class | [TabsSnapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:49>) | 49–52 | Declares the shape of TabsSnapshot used in tabManager.ts. |
| class | [TabEntry](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:54>) | 54–57 | Declares the shape of TabEntry used in tabManager.ts. |
| function | [shortcutName](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:59>) | 59–93 | Implements shortcutName within tabManager.ts. |
| class | [TabManager](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:95>) | 95–470 | Defines TabManager used in tabManager.ts. |
| function | [TabManager.constructor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:115>) | 115–167 | Creates the trusted browser-chrome view, loads its renderer, registers lifecycle listeners, and creates the initial home tab. |
| function | [TabManager.chromeContents](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:169>) | 169–171 | Implements TabManager.chromeContents within tabManager.ts. |
| function | [TabManager.onSession](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:182>) | 182–185 | Implements TabManager.onSession within tabManager.ts. |
| function | [TabManager.hasIncognitoTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:188>) | 188–190 | Implements TabManager.hasIncognitoTab within tabManager.ts. |
| function | [TabManager.onChromeReady](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:192>) | 192–194 | Implements TabManager.onChromeReady within tabManager.ts. |
| function | [TabManager.snapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:196>) | 196–201 | Materializes the ordered tab-state array and active tab ID. |
| function | [TabManager.createTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:203>) | 203–219 | Allocates a tab entry, selects it and navigates or emits the home snapshot. |
| function | [TabManager.closeTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:221>) | 221–243 | Destroys a native view, removes its tab and chooses a surviving tab or creates home. |
| function | [TabManager.switchTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:245>) | 245–252 | Implements TabManager.switchTab within tabManager.ts. |
| function | [TabManager.navigate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:254>) | 254–292 | Handles internal home or validates a URL before loading it into a native content view. |
| function | [TabManager.reload](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:294>) | 294–296 | Implements TabManager.reload within tabManager.ts. |
| function | [TabManager.findInPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:309>) | 309–319 | Implements TabManager.findInPage within tabManager.ts. |
| function | [TabManager.stopFindInPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:328>) | 328–330 | Implements TabManager.stopFindInPage within tabManager.ts. |
| function | [TabManager.print](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:332>) | 332–334 | Implements TabManager.print within tabManager.ts. |
| function | [TabManager.setZoom](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:336>) | 336–341 | Implements TabManager.setZoom within tabManager.ts. |
| function | [TabManager.setPanelWidth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:343>) | 343–346 | Implements TabManager.setPanelWidth within tabManager.ts. |
| function | [TabManager.setOverlay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:348>) | 348–351 | Implements TabManager.setOverlay within tabManager.ts. |
| function | [TabManager.layoutChrome](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:353>) | 353–356 | Implements TabManager.layoutChrome within tabManager.ts. |
| function | [TabManager.layoutTabView](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:358>) | 358–366 | Implements TabManager.layoutTabView within tabManager.ts. |
| function | [TabManager.layoutAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:368>) | 368–380 | Updates chrome bounds and loops through tab views to show the active unobscured view. |
| function | [TabManager.createView](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:382>) | 382–404 | Creates a content WebContentsView with the tab session and attaches lifecycle callbacks. |
| function | [TabManager.destroyView](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:406>) | 406–413 | Detaches and closes the tab web contents and clears its view reference. |
| function | [TabManager.bindViewEvents](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:415>) | 415–448 | Maps native loading, title, navigation and find events into renderer notifications. |
| function | [TabManager.bindViewEvents.sync](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:417>) | 417–420 | Implements TabManager.bindViewEvents.sync within tabManager.ts. |
| function | [TabManager.forwardShortcuts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:450>) | 450–462 | Implements TabManager.forwardShortcuts within tabManager.ts. |
| function | [TabManager.emit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:464>) | 464–469 | Sends the current state snapshot to the trusted renderer when its web contents still exist. |

## desktop-app/src/main/urlPolicy.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [resolveNavigable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/urlPolicy.ts:71>) | 71–111 | Rejects unsupported schemes and returns a normalized HTTP(S) URL or internal home. |
| function | [clampZoomFactor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/urlPolicy.ts:124>) | 124–130 | Returns a finite zoom factor constrained to the supported range. |

## desktop-app/src/main/windowControls.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [registerWindowControls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:5>) | 5–94 | Implements registerWindowControls within windowControls.ts. |
| function | [registerWindowControls.stopDrag](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:8>) | 8–13 | Implements registerWindowControls.stopDrag within windowControls.ts. |
| function | [registerWindowControls.restoreUnderCursor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:15>) | 15–21 | Implements registerWindowControls.restoreUnderCursor within windowControls.ts. |
| function | [registerWindowControls.startDrag](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:23>) | 23–42 | Implements registerWindowControls.startDrag within windowControls.ts. |
| function | [registerWindowControls.notifyMaximizeChanged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:44>) | 44–48 | Implements registerWindowControls.notifyMaximizeChanged within windowControls.ts. |

## desktop-app/src/preload/index.d.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Window](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.d.ts:5>) | 5–10 | Declares the shape of Window used in index.d.ts. |

## desktop-app/src/preload/index.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FindResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:7>) | 7–11 | Declares the shape of FindResult used in index.ts. |
| function | [browserApi.listTabs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:14>) | 14–14 | Implements browserApi.listTabs within index.ts. |
| function | [browserApi.newTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:16>) | 16–17 | Implements browserApi.newTab within index.ts. |
| function | [browserApi.closeTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:18>) | 18–18 | Destroys a native view, removes its tab and chooses a surviving tab or creates home. |
| function | [browserApi.switchTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:19>) | 19–19 | Implements browserApi.switchTab within index.ts. |
| function | [browserApi.navigate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:20>) | 20–21 | Handles internal home or validates a URL before loading it into a native content view. |
| function | [browserApi.reload](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:22>) | 22–22 | Implements browserApi.reload within index.ts. |
| function | [browserApi.print](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:23>) | 23–23 | Implements browserApi.print within index.ts. |
| function | [browserApi.setZoom](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:24>) | 24–25 | Implements browserApi.setZoom within index.ts. |
| function | [browserApi.findInPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:32>) | 32–33 | Implements browserApi.findInPage within index.ts. |
| function | [browserApi.stopFindInPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:34>) | 34–34 | Implements browserApi.stopFindInPage within index.ts. |
| function | [browserApi.setPanelWidth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:36>) | 36–36 | Implements browserApi.setPanelWidth within index.ts. |
| function | [browserApi.setOverlay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:37>) | 37–37 | Implements browserApi.setOverlay within index.ts. |
| function | [browserApi.onTabsChanged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:39>) | 39–43 | Implements browserApi.onTabsChanged within index.ts. |
| function | [browserApi.onTabsChanged.listener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:40>) | 40–40 | Implements browserApi.onTabsChanged.listener within index.ts. |
| function | [browserApi.onShortcut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:44>) | 44–48 | Implements browserApi.onShortcut within index.ts. |
| function | [browserApi.onShortcut.listener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:45>) | 45–45 | Implements browserApi.onShortcut.listener within index.ts. |
| function | [browserApi.onFoundInPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:49>) | 49–53 | Implements browserApi.onFoundInPage within index.ts. |
| function | [browserApi.onFoundInPage.listener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:50>) | 50–50 | Implements browserApi.onFoundInPage.listener within index.ts. |
| function | [downloadsApi.list](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:66>) | 66–66 | Copies tracked download information and sorts it newest first. |
| function | [downloadsApi.pause](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:67>) | 67–67 | Implements downloadsApi.pause within index.ts. |
| function | [downloadsApi.resume](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:68>) | 68–68 | Implements downloadsApi.resume within index.ts. |
| function | [downloadsApi.cancel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:69>) | 69–69 | Implements downloadsApi.cancel within index.ts. |
| function | [downloadsApi.open](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:71>) | 71–71 | Implements downloadsApi.open within index.ts. |
| function | [downloadsApi.showInFolder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:72>) | 72–72 | Implements downloadsApi.showInFolder within index.ts. |
| function | [downloadsApi.remove](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:74>) | 74–74 | Implements downloadsApi.remove within index.ts. |
| function | [downloadsApi.clearFinished](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:75>) | 75–75 | Implements downloadsApi.clearFinished within index.ts. |
| function | [downloadsApi.defaultDirectory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:76>) | 76–76 | Implements downloadsApi.defaultDirectory within index.ts. |
| function | [downloadsApi.onChanged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:78>) | 78–82 | Implements downloadsApi.onChanged within index.ts. |
| function | [downloadsApi.onChanged.listener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:79>) | 79–79 | Implements downloadsApi.onChanged.listener within index.ts. |
| function | [windowApi.minimize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:86>) | 86–86 | Implements windowApi.minimize within index.ts. |
| function | [windowApi.close](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:87>) | 87–87 | Implements windowApi.close within index.ts. |
| function | [windowApi.toggleFullScreen](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:88>) | 88–88 | Implements windowApi.toggleFullScreen within index.ts. |
| function | [windowApi.dragStart](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:89>) | 89–89 | Implements windowApi.dragStart within index.ts. |
| function | [windowApi.dragEnd](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:90>) | 90–90 | Implements windowApi.dragEnd within index.ts. |
| function | [windowApi.newWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:91>) | 91–91 | Implements windowApi.newWindow within index.ts. |
| function | [windowApi.isMaximized](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:92>) | 92–92 | Implements windowApi.isMaximized within index.ts. |
| function | [windowApi.toggleMaximize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:93>) | 93–93 | Implements windowApi.toggleMaximize within index.ts. |
| function | [windowApi.onMaximizeChanged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:94>) | 94–98 | Implements windowApi.onMaximizeChanged within index.ts. |
| function | [windowApi.onMaximizeChanged.listener](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:95>) | 95–95 | Implements windowApi.onMaximizeChanged.listener within index.ts. |

## desktop-app/src/renderer/src/App.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [App](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/App.tsx:21>) | 21–90 | Implements App within App.tsx. |

## desktop-app/src/renderer/src/components/AddressBar.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [looksLikeUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:21>) | 21–27 | Implements looksLikeUrl within AddressBar.tsx. |
| function | [AddressBar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:29>) | 29–228 | Implements AddressBar within AddressBar.tsx. |
| function | [AddressBar.submitValue](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:95>) | 95–112 | Routes URL-like input to native navigation or text input to the internal search view. |
| function | [AddressBar.handleKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:114>) | 114–126 | Implements AddressBar.handleKeyDown within AddressBar.tsx. |
| function | [AddressBar.handleSubmit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:128>) | 128–131 | Implements AddressBar.handleSubmit within AddressBar.tsx. |

## desktop-app/src/renderer/src/components/AppTile.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [AppTileProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AppTile.tsx:4>) | 4–7 | Declares the shape of AppTileProps used in AppTile.tsx. |
| function | [AppTile](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AppTile.tsx:9>) | 9–33 | Implements AppTile within AppTile.tsx. |

## desktop-app/src/renderer/src/components/AutocompleteDropdown.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [AutocompleteDropdownProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AutocompleteDropdown.tsx:4>) | 4–10 | Declares the shape of AutocompleteDropdownProps used in AutocompleteDropdown.tsx. |
| function | [AutocompleteDropdown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AutocompleteDropdown.tsx:12>) | 12–83 | Implements AutocompleteDropdown within AutocompleteDropdown.tsx. |

## desktop-app/src/renderer/src/components/BookmarksBar.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [BookmarksBar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BookmarksBar.tsx:11>) | 11–147 | Implements BookmarksBar within BookmarksBar.tsx. |
| function | [BookmarksBar.recompute](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BookmarksBar.tsx:30>) | 30–56 | Implements BookmarksBar.recompute within BookmarksBar.tsx. |
| function | [BookmarkChip](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BookmarksBar.tsx:149>) | 149–208 | Implements BookmarkChip within BookmarksBar.tsx. |
| function | [BookmarkRow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BookmarksBar.tsx:210>) | 210–243 | Implements BookmarkRow within BookmarksBar.tsx. |

## desktop-app/src/renderer/src/components/BrowserMenu.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BrowserMenuProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:33>) | 33–36 | Declares the shape of BrowserMenuProps used in BrowserMenu.tsx. |
| function | [BrowserMenu](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:38>) | 38–172 | Implements BrowserMenu within BrowserMenu.tsx. |
| function | [BrowserMenu.run](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:51>) | 51–54 | Implements BrowserMenu.run within BrowserMenu.tsx. |
| class | [MenuItemProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:174>) | 174–181 | Declares the shape of MenuItemProps used in BrowserMenu.tsx. |
| function | [MenuItem](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:183>) | 183–191 | Implements MenuItem within BrowserMenu.tsx. |
| function | [ZoomRow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:193>) | 193–241 | Implements ZoomRow within BrowserMenu.tsx. |
| function | [HistoryItem](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:243>) | 243–338 | Implements HistoryItem within BrowserMenu.tsx. |
| function | [HistoryItem.show](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:254>) | 254–257 | Implements HistoryItem.show within BrowserMenu.tsx. |
| function | [HistoryItem.hideSoon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/BrowserMenu.tsx:259>) | 259–262 | Implements HistoryItem.hideSoon within BrowserMenu.tsx. |

## desktop-app/src/renderer/src/components/DownloadIndicator.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [countCompleted](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadIndicator.tsx:6>) | 6–8 | Implements countCompleted within DownloadIndicator.tsx. |
| class | [DownloadButtonProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadIndicator.tsx:10>) | 10–18 | Declares the shape of DownloadButtonProps used in DownloadIndicator.tsx. |
| function | [DownloadButton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadIndicator.tsx:27>) | 27–95 | Implements DownloadButton within DownloadIndicator.tsx. |

## desktop-app/src/renderer/src/components/DownloadsPanel.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [DownloadsPanel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadsPanel.tsx:18>) | 18–73 | Implements DownloadsPanel within DownloadsPanel.tsx. |
| function | [DownloadRow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadsPanel.tsx:75>) | 75–189 | Implements DownloadRow within DownloadsPanel.tsx. |
| function | [SmallButton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/DownloadsPanel.tsx:191>) | 191–207 | Implements SmallButton within DownloadsPanel.tsx. |

## desktop-app/src/renderer/src/components/FindBar.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [FindBar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/FindBar.tsx:20>) | 20–125 | Implements FindBar within FindBar.tsx. |
| function | [FindBar.handleKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/FindBar.tsx:47>) | 47–61 | Implements FindBar.handleKeyDown within FindBar.tsx. |
| function | [NavButton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/FindBar.tsx:127>) | 127–152 | Implements NavButton within FindBar.tsx. |

## desktop-app/src/renderer/src/components/HistoryPage.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [HistoryPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/HistoryPage.tsx:23>) | 23–189 | Implements HistoryPage within HistoryPage.tsx. |
| function | [ClearDataButton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/HistoryPage.tsx:201>) | 201–296 | Implements ClearDataButton within HistoryPage.tsx. |
| function | [ClearDataButton.confirmDelete](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/HistoryPage.tsx:208>) | 208–216 | Implements ClearDataButton.confirmDelete within HistoryPage.tsx. |
| function | [EmptyState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/HistoryPage.tsx:298>) | 298–308 | Implements EmptyState within HistoryPage.tsx. |

## desktop-app/src/renderer/src/components/icons.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [Icon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:5>) | 5–21 | Implements Icon within icons.tsx. |
| function | [ArrowLeftIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:23>) | 23–29 | Implements ArrowLeftIcon within icons.tsx. |
| function | [ArrowRightIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:31>) | 31–37 | Implements ArrowRightIcon within icons.tsx. |
| function | [ReloadIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:39>) | 39–46 | Implements ReloadIcon within icons.tsx. |
| function | [HomeIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:48>) | 48–54 | Implements HomeIcon within icons.tsx. |
| function | [SearchIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:56>) | 56–63 | Implements SearchIcon within icons.tsx. |
| function | [LockIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:65>) | 65–72 | Implements LockIcon within icons.tsx. |
| function | [GlobeIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:74>) | 74–81 | Implements GlobeIcon within icons.tsx. |
| function | [StarIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:83>) | 83–89 | Implements StarIcon within icons.tsx. |
| function | [PlusIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:91>) | 91–97 | Implements PlusIcon within icons.tsx. |
| function | [CloseIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:99>) | 99–105 | Implements CloseIcon within icons.tsx. |
| function | [SunIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:107>) | 107–114 | Implements SunIcon within icons.tsx. |
| function | [MoonIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:116>) | 116–122 | Implements MoonIcon within icons.tsx. |
| function | [ClockIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:124>) | 124–131 | Implements ClockIcon within icons.tsx. |
| function | [ChevronLeftIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:133>) | 133–139 | Implements ChevronLeftIcon within icons.tsx. |
| function | [ChevronRightIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:141>) | 141–147 | Implements ChevronRightIcon within icons.tsx. |
| function | [SlidersIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:149>) | 149–157 | Implements SlidersIcon within icons.tsx. |
| function | [BoltIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:159>) | 159–165 | Implements BoltIcon within icons.tsx. |
| function | [AlertIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:167>) | 167–174 | Implements AlertIcon within icons.tsx. |
| function | [SpinnerIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:176>) | 176–190 | Implements SpinnerIcon within icons.tsx. |
| function | [BallIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:199>) | 199–207 | Implements BallIcon within icons.tsx. |
| function | [TrophyIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:216>) | 216–224 | Implements TrophyIcon within icons.tsx. |
| function | [UserCircleIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:227>) | 227–235 | Implements UserCircleIcon within icons.tsx. |
| function | [ExternalLinkIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:238>) | 238–246 | Implements ExternalLinkIcon within icons.tsx. |
| function | [PuzzleIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:248>) | 248–254 | Implements PuzzleIcon within icons.tsx. |
| function | [SparkleIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:256>) | 256–263 | Implements SparkleIcon within icons.tsx. |
| function | [SplitScreenIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:265>) | 265–272 | Implements SplitScreenIcon within icons.tsx. |
| function | [DownloadIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:274>) | 274–281 | Implements DownloadIcon within icons.tsx. |
| function | [MenuIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:283>) | 283–289 | Implements MenuIcon within icons.tsx. |
| function | [GridAppsIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:291>) | 291–305 | Implements GridAppsIcon within icons.tsx. |
| function | [ChevronsRightIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:307>) | 307–313 | Implements ChevronsRightIcon within icons.tsx. |
| function | [ChevronDownIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:315>) | 315–321 | Implements ChevronDownIcon within icons.tsx. |
| function | [FolderIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:323>) | 323–329 | Implements FolderIcon within icons.tsx. |
| function | [MicIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:331>) | 331–338 | Implements MicIcon within icons.tsx. |
| function | [SunCloudIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:340>) | 340–348 | Implements SunCloudIcon within icons.tsx. |
| function | [MoonCloudIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:350>) | 350–357 | Implements MoonCloudIcon within icons.tsx. |
| function | [PinIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:359>) | 359–365 | Implements PinIcon within icons.tsx. |
| function | [TranslateIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:367>) | 367–374 | Implements TranslateIcon within icons.tsx. |
| function | [SettingsIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:376>) | 376–383 | Implements SettingsIcon within icons.tsx. |
| function | [WindowIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:385>) | 385–392 | Implements WindowIcon within icons.tsx. |
| function | [IncognitoIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:394>) | 394–403 | Implements IncognitoIcon within icons.tsx. |
| function | [PrintIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:405>) | 405–413 | Implements PrintIcon within icons.tsx. |
| function | [MinusIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:415>) | 415–421 | Implements MinusIcon within icons.tsx. |
| function | [FullscreenIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:423>) | 423–429 | Implements FullscreenIcon within icons.tsx. |
| function | [HelpIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:431>) | 431–438 | Implements HelpIcon within icons.tsx. |
| function | [ExitIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:440>) | 440–447 | Implements ExitIcon within icons.tsx. |
| function | [DeviceIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:449>) | 449–456 | Implements DeviceIcon within icons.tsx. |
| function | [TrashIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:458>) | 458–465 | Implements TrashIcon within icons.tsx. |
| function | [WinMinimizeIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:467>) | 467–473 | Implements WinMinimizeIcon within icons.tsx. |
| function | [WinMaximizeIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:475>) | 475–481 | Implements WinMaximizeIcon within icons.tsx. |
| function | [WinRestoreIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:483>) | 483–494 | Implements WinRestoreIcon within icons.tsx. |
| function | [WinCloseIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:496>) | 496–502 | Implements WinCloseIcon within icons.tsx. |
| function | [VnSearchMark](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:523>) | 523–576 | Implements VnSearchMark within icons.tsx. |
| function | [ShieldIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:579>) | 579–585 | Implements ShieldIcon within icons.tsx. |
| function | [ShieldCheckIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:588>) | 588–595 | Implements ShieldCheckIcon within icons.tsx. |
| function | [KeyIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:597>) | 597–604 | Implements KeyIcon within icons.tsx. |
| function | [UsersIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:606>) | 606–614 | Implements UsersIcon within icons.tsx. |
| function | [LinkIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:616>) | 616–623 | Implements LinkIcon within icons.tsx. |
| function | [DatabaseIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:625>) | 625–633 | Implements DatabaseIcon within icons.tsx. |
| function | [ChartIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:635>) | 635–642 | Implements ChartIcon within icons.tsx. |
| function | [UserIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:645>) | 645–652 | Implements UserIcon within icons.tsx. |
| function | [EyeIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:654>) | 654–661 | Implements EyeIcon within icons.tsx. |
| function | [EyeOffIcon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/icons.tsx:663>) | 663–670 | Implements EyeOffIcon within icons.tsx. |

## desktop-app/src/renderer/src/components/ImageResultGrid.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Props](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:87>) | 87–89 | Declares the shape of Props used in ImageResultGrid.tsx. |
| class | [ImageMeta](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:91>) | 91–107 | Declares the shape of ImageMeta used in ImageResultGrid.tsx. |
| class | [PlacedImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:110>) | 110–115 | Declares the shape of PlacedImage used in ImageResultGrid.tsx. |
| class | [Row](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:117>) | 117–120 | Declares the shape of Row used in ImageResultGrid.tsx. |
| function | [buildRows](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:165>) | 165–255 | Partitions image aspect ratios into width-filling rows and computes rendered image widths. |
| function | [buildRows.flush](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:186>) | 186–198 | Implements buildRows.flush within ImageResultGrid.tsx. |
| function | [useContainerWidth](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:268>) | 268–291 | Implements useContainerWidth within ImageResultGrid.tsx. |
| function | [ImageResultGrid](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:338>) | 338–626 | Implements ImageResultGrid within ImageResultGrid.tsx. |
| function | [ImageResultGrid.onKey](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:499>) | 499–509 | Implements ImageResultGrid.onKey within ImageResultGrid.tsx. |
| class | [CellProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:628>) | 628–636 | Declares the shape of CellProps used in ImageResultGrid.tsx. |
| function | [ImageCell](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:652>) | 652–729 | Implements ImageCell within ImageResultGrid.tsx. |
| class | [PreviewProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:731>) | 731–743 | Declares the shape of PreviewProps used in ImageResultGrid.tsx. |
| function | [ImagePreview](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:758>) | 758–910 | Implements ImagePreview within ImageResultGrid.tsx. |
| function | [EmptyState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:912>) | 912–923 | Implements EmptyState within ImageResultGrid.tsx. |
| function | [GridSkeleton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/ImageResultGrid.tsx:932>) | 932–958 | Implements GridSkeleton within ImageResultGrid.tsx. |

## desktop-app/src/renderer/src/components/NavigationButtons.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [NavigationButtons](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NavigationButtons.tsx:6>) | 6–56 | Implements NavigationButtons within NavigationButtons.tsx. |

## desktop-app/src/renderer/src/components/NewTabPage.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [NewTabPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:69>) | 69–118 | Implements NewTabPage within NewTabPage.tsx. |
| function | [HeroBackdrop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:142>) | 142–237 | Implements HeroBackdrop within NewTabPage.tsx. |
| function | [WeatherOverlay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:239>) | 239–282 | Implements WeatherOverlay within NewTabPage.tsx. |
| function | [ShortcutRow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:284>) | 284–369 | Implements ShortcutRow within NewTabPage.tsx. |
| function | [AddShortcutDialog](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:371>) | 371–463 | Implements AddShortcutDialog within NewTabPage.tsx. |
| function | [AddShortcutDialog.onKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:378>) | 378–382 | Implements AddShortcutDialog.onKeyDown within NewTabPage.tsx. |
| function | [AddShortcutDialog.submit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:387>) | 387–394 | Implements AddShortcutDialog.submit within NewTabPage.tsx. |
| function | [useTypedPlaceholder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:475>) | 475–507 | Implements useTypedPlaceholder within NewTabPage.tsx. |
| function | [HeroSearchBox](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:509>) | 509–683 | Implements HeroSearchBox within NewTabPage.tsx. |
| function | [HeroSearchBox.runSearch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:530>) | 530–538 | Stores a trimmed query, resets web mode and conditionally persists search history. |
| function | [HeroSearchBox.handleKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:540>) | 540–554 | Implements HeroSearchBox.handleKeyDown within NewTabPage.tsx. |
| function | [HotNews](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/NewTabPage.tsx:697>) | 697–921 | Implements HotNews within NewTabPage.tsx. |

## desktop-app/src/renderer/src/components/Popover.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PopoverProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/Popover.tsx:4>) | 4–11 | Declares the shape of PopoverProps used in Popover.tsx. |
| function | [Popover](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/Popover.tsx:13>) | 13–66 | Implements Popover within Popover.tsx. |
| function | [Popover.onKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/Popover.tsx:30>) | 30–35 | Implements Popover.onKeyDown within Popover.tsx. |

## desktop-app/src/renderer/src/components/SearchResultList.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchOutcome](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:20>) | 20–24 | Declares the shape of SearchOutcome used in SearchResultList.tsx. |
| function | [ModeTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:40>) | 40–81 | Implements ModeTab within SearchResultList.tsx. |
| function | [SearchResultList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:83>) | 83–371 | Implements SearchResultList within SearchResultList.tsx. |
| function | [SearchResultList.metaLine](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:153>) | 153–164 | Implements SearchResultList.metaLine within SearchResultList.tsx. |
| function | [ScoreChip](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:373>) | 373–382 | Implements ScoreChip within SearchResultList.tsx. |
| function | [ResultSkeletons](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:384>) | 384–400 | Implements ResultSkeletons within SearchResultList.tsx. |
| function | [Pagination](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:402>) | 402–455 | Implements Pagination within SearchResultList.tsx. |

## desktop-app/src/renderer/src/components/SettingsPage.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [SettingsPage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SettingsPage.tsx:14>) | 14–136 | Implements SettingsPage within SettingsPage.tsx. |
| function | [Section](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SettingsPage.tsx:138>) | 138–147 | Implements Section within SettingsPage.tsx. |
| function | [ToggleRow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SettingsPage.tsx:149>) | 149–177 | Implements ToggleRow within SettingsPage.tsx. |
| function | [RadioGroup](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SettingsPage.tsx:179>) | 179–213 | Implements RadioGroup within SettingsPage.tsx. |
| function | [TextField](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SettingsPage.tsx:215>) | 215–268 | Implements TextField within SettingsPage.tsx. |

## desktop-app/src/renderer/src/components/SidePanel.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [SidePanel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:24>) | 24–67 | Implements SidePanel within SidePanel.tsx. |
| function | [AddSiteBody](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:69>) | 69–141 | Implements AddSiteBody within SidePanel.tsx. |
| function | [AddSiteBody.submit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:77>) | 77–84 | Implements AddSiteBody.submit within SidePanel.tsx. |
| function | [AppBody](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:143>) | 143–192 | Implements AppBody within SidePanel.tsx. |
| function | [AppBody.open](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:159>) | 159–164 | Implements AppBody.open within SidePanel.tsx. |
| function | [BookmarksBody](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:194>) | 194–278 | Implements BookmarksBody within SidePanel.tsx. |
| function | [BookmarksBody.open](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:206>) | 206–211 | Implements BookmarksBody.open within SidePanel.tsx. |
| function | [AskAiBody](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:280>) | 280–288 | Implements AskAiBody within SidePanel.tsx. |
| function | [EmptyState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SidePanel.tsx:290>) | 290–310 | Implements EmptyState within SidePanel.tsx. |

## desktop-app/src/renderer/src/components/SideRail.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [SideRail](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SideRail.tsx:18>) | 18–90 | Implements SideRail within SideRail.tsx. |
| class | [RailAppButtonProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SideRail.tsx:92>) | 92–97 | Declares the shape of RailAppButtonProps used in SideRail.tsx. |
| function | [RailAppButton](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SideRail.tsx:99>) | 99–150 | Implements RailAppButton within SideRail.tsx. |

## desktop-app/src/renderer/src/components/TabBar.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [TabBar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:18>) | 18–57 | Implements TabBar within TabBar.tsx. |
| class | [TabProps](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:59>) | 59–65 | Declares the shape of TabProps used in TabBar.tsx. |
| function | [Tab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:67>) | 67–152 | Implements Tab within TabBar.tsx. |
| function | [WindowControls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:154>) | 154–198 | Implements WindowControls within TabBar.tsx. |
| class | [WindowDragHandlers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:200>) | 200–203 | Declares the shape of WindowDragHandlers used in TabBar.tsx. |
| function | [useWindowDrag](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:205>) | 205–250 | Implements useWindowDrag within TabBar.tsx. |
| function | [useWindowDrag.stop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:209>) | 209–214 | Implements useWindowDrag.stop within TabBar.tsx. |
| function | [useWindowDrag.onMouseDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:223>) | 223–247 | Implements useWindowDrag.onMouseDown within TabBar.tsx. |
| function | [useWindowDrag.onMouseDown.cleanup](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:230>) | 230–233 | Implements useWindowDrag.onMouseDown.cleanup within TabBar.tsx. |
| function | [useWindowDrag.onMouseDown.onMove](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:235>) | 235–243 | Implements useWindowDrag.onMouseDown.onMove within TabBar.tsx. |
| function | [useWindowDrag.onDoubleClick](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/TabBar.tsx:249>) | 249–249 | Implements useWindowDrag.onDoubleClick within TabBar.tsx. |

## desktop-app/src/renderer/src/components/Toolbar.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [Toolbar](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/Toolbar.tsx:18>) | 18–145 | Implements Toolbar within Toolbar.tsx. |
| function | [PopoverNote](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/Toolbar.tsx:147>) | 147–154 | Implements PopoverNote within Toolbar.tsx. |

## desktop-app/src/renderer/src/lib/apps.tsx

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SideApp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/apps.tsx:3>) | 3–10 | Declares the shape of SideApp used in apps.tsx. |
| function | [letter](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/apps.tsx:12>) | 12–27 | Implements letter within apps.tsx. |
| function | [findApp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/apps.tsx:242>) | 242–245 | Implements findApp within apps.tsx. |

## desktop-app/src/renderer/src/lib/BookmarkTrie.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TrieNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:1>) | 1–5 | Defines TrieNode used in BookmarkTrie.ts. |
| class | [BookmarkTrie](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:7>) | 7–55 | Defines BookmarkTrie used in BookmarkTrie.ts. |
| function | [BookmarkTrie.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:10>) | 10–30 | Walks/creates trie character nodes and stores the bookmark ID once at the terminal node. |
| function | [BookmarkTrie.searchByPrefix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:32>) | 32–45 | Collects IDs reachable below the normalized trie prefix or rebuilds the bookmark trie in the store wrapper. |
| function | [BookmarkTrie.collect](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:47>) | 47–54 | Recursively traverses trie descendants and appends terminal bookmark IDs. |

## desktop-app/src/renderer/src/lib/format.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [count](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:14>) | 14–19 | Implements count within format.ts. |
| function | [compact](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:27>) | 27–39 | Implements compact within format.ts. |
| function | [percent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:42>) | 42–50 | Implements percent within format.ts. |
| function | [bytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:53>) | 53–66 | Implements bytes within format.ts. |
| function | [millis](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:69>) | 69–77 | Implements millis within format.ts. |
| function | [dateTime](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:86>) | 86–101 | Implements dateTime within format.ts. |
| function | [relativeTime](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:111>) | 111–144 | Implements relativeTime within format.ts. |
| function | [dayLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:147>) | 147–150 | Implements dayLabel within format.ts. |
| function | [shortUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/format.ts:159>) | 159–167 | Implements shortUrl within format.ts. |

## desktop-app/src/renderer/src/lib/localData.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [VisitDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:9>) | 9–16 | Declares the shape of VisitDto used in localData.ts. |
| class | [SearchQueryDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:18>) | 18–23 | Declares the shape of SearchQueryDto used in localData.ts. |
| class | [PageDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:25>) | 25–30 | Declares the shape of PageDto used in localData.ts. |
| function | [load](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:37>) | 37–44 | Implements load within localData.ts. |
| function | [save](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:46>) | 46–52 | Implements save within localData.ts. |
| function | [hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:54>) | 54–60 | Implements hostOf within localData.ts. |
| function | [newId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:62>) | 62–64 | Implements newId within localData.ts. |
| function | [page](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:66>) | 66–73 | Implements page within localData.ts. |
| function | [historyApi.recordVisit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:76>) | 76–92 | Moves or inserts a visit at the head of a bounded persisted local history list. |
| function | [historyApi.recordSearch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:94>) | 94–98 | Deduplicates a query then prepends it to the bounded persisted local search history. |
| function | [historyApi.visitHistory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:100>) | 100–110 | Implements historyApi.visitHistory within localData.ts. |
| function | [historyApi.suggest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:112>) | 112–117 | Requests suggestions for a nonempty prefix, returning an empty list on failures. |
| function | [historyApi.deleteVisit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:119>) | 119–124 | Implements historyApi.deleteVisit within localData.ts. |
| function | [historyApi.deleteVisitRange](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:127>) | 127–132 | Implements historyApi.deleteVisitRange within localData.ts. |

## desktop-app/src/renderer/src/lib/newsApi.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FeedCard](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/newsApi.ts:23>) | 23–32 | Declares the shape of FeedCard used in newsApi.ts. |
| class | [FeedResponse](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/newsApi.ts:34>) | 34–54 | Declares the shape of FeedResponse used in newsApi.ts. |
| function | [fetchFeed](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/newsApi.ts:61>) | 61–82 | Implements fetchFeed within newsApi.ts. |

## desktop-app/src/renderer/src/lib/searchApi.test.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [mockFetchJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.test.ts:14>) | 14–26 | Implements mockFetchJson within searchApi.test.ts. |
| function | [mockFetchJson.json](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.test.ts:22>) | 22–22 | Implements mockFetchJson.json within searchApi.test.ts. |

## desktop-app/src/renderer/src/lib/searchApi.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchResultDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:7>) | 7–14 | Declares the shape of SearchResultDto used in searchApi.ts. |
| class | [SearchResponseDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:16>) | 16–24 | Declares the shape of SearchResponseDto used in searchApi.ts. |
| function | [getJson](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:26>) | 26–44 | Builds a local API URL, appends query parameters and fetches JSON with a deadline. |
| function | [normalizeResult](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:46>) | 46–55 | Implements normalizeResult within searchApi.ts. |
| function | [search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:57>) | 57–79 | Requests /api/search and normalizes result fields and server-applied pagination. |
| class | [ImageResultDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:81>) | 81–91 | Declares the shape of ImageResultDto used in searchApi.ts. |
| class | [ImageResponseDto](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:93>) | 93–125 | Declares the shape of ImageResponseDto used in searchApi.ts. |
| function | [normalizeImage](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:127>) | 127–138 | Implements normalizeImage within searchApi.ts. |
| function | [searchImages](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:140>) | 140–161 | Requests /api/images and filters normalized entries with missing image URLs. |
| function | [suggest](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:163>) | 163–178 | Requests suggestions for a nonempty prefix, returning an empty list on failures. |

## desktop-app/src/renderer/src/lib/seedSites.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SeedSite](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/seedSites.ts:1>) | 1–4 | Declares the shape of SeedSite used in seedSites.ts. |

## desktop-app/src/renderer/src/lib/site.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [hostOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/site.ts:1>) | 1–7 | Implements hostOf within site.ts. |
| function | [prettyUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/site.ts:9>) | 9–17 | Implements prettyUrl within site.ts. |
| function | [hash32](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/site.ts:19>) | 19–26 | Implements hash32 within site.ts. |
| function | [siteGradient](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/site.ts:44>) | 44–47 | Implements siteGradient within site.ts. |
| function | [siteInitial](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/site.ts:49>) | 49–54 | Implements siteInitial within site.ts. |

## desktop-app/src/renderer/src/lib/Stack.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Stack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:1>) | 1–31 | Defines Stack used in Stack.ts. |
| function | [Stack.push](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:4>) | 4–6 | Implements Stack.push within Stack.ts. |
| function | [Stack.pop](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:8>) | 8–10 | Implements Stack.pop within Stack.ts. |
| function | [Stack.peek](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:12>) | 12–14 | Implements Stack.peek within Stack.ts. |
| function | [Stack.isEmpty](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:16>) | 16–18 | Implements Stack.isEmpty within Stack.ts. |
| function | [Stack.size](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:20>) | 20–22 | Implements Stack.size within Stack.ts. |
| function | [Stack.clear](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:24>) | 24–26 | Implements Stack.clear within Stack.ts. |
| function | [Stack.toArray](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/Stack.ts:28>) | 28–30 | Implements Stack.toArray within Stack.ts. |

## desktop-app/src/renderer/src/lib/useBrowserShortcuts.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [shortcutFromEvent](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/useBrowserShortcuts.ts:26>) | 26–67 | Implements shortcutFromEvent within useBrowserShortcuts.ts. |
| function | [runShortcut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/useBrowserShortcuts.ts:69>) | 69–149 | Implements runShortcut within useBrowserShortcuts.ts. |
| function | [useBrowserShortcuts](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/useBrowserShortcuts.ts:151>) | 151–169 | Implements useBrowserShortcuts within useBrowserShortcuts.ts. |
| function | [useBrowserShortcuts.onKeyDown](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/useBrowserShortcuts.ts:153>) | 153–159 | Implements useBrowserShortcuts.onKeyDown within useBrowserShortcuts.ts. |

## desktop-app/src/renderer/src/store/bookmarkStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BookmarkNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:6>) | 6–11 | Declares the shape of BookmarkNode used in bookmarkStore.ts. |
| class | [BookmarkState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:13>) | 13–20 | Declares the shape of BookmarkState used in bookmarkStore.ts. |
| function | [createId](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:22>) | 22–24 | Implements createId within bookmarkStore.ts. |
| function | [findNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:26>) | 26–37 | Implements findNode within bookmarkStore.ts. |
| function | [removeNodeById](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:39>) | 39–49 | Implements removeNodeById within bookmarkStore.ts. |
| function | [collectBookmarks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:51>) | 51–63 | Depth-first traverses the bookmark tree and returns nodes with URLs. |
| function | [collectBookmarks.walk](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:53>) | 53–60 | Implements collectBookmarks.walk within bookmarkStore.ts. |
| function | [useBookmarkStore.addFolder](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:78>) | 78–86 | Implements useBookmarkStore.addFolder within bookmarkStore.ts. |
| function | [useBookmarkStore.removeNode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:88>) | 88–94 | Implements useBookmarkStore.removeNode within bookmarkStore.ts. |
| function | [useBookmarkStore.toggleBookmark](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:96>) | 96–108 | Implements useBookmarkStore.toggleBookmark within bookmarkStore.ts. |
| function | [useBookmarkStore.isBookmarked](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:110>) | 110–110 | Implements useBookmarkStore.isBookmarked within bookmarkStore.ts. |
| function | [useBookmarkStore.searchByPrefix](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:112>) | 112–122 | Collects IDs reachable below the normalized trie prefix or rebuilds the bookmark trie in the store wrapper. |

## desktop-app/src/renderer/src/store/browsingStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [BrowsingState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:22>) | 22–35 | Declares the shape of BrowsingState used in browsingStore.ts. |
| function | [shouldSkip](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:46>) | 46–48 | Implements shouldSkip within browsingStore.ts. |
| function | [rangeStart](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:51>) | 51–66 | Implements rangeStart within browsingStore.ts. |
| function | [useBrowsingStore.nap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:88>) | 88–101 | Implements useBrowsingStore.nap within browsingStore.ts. |
| function | [useBrowsingStore.ghi](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:103>) | 103–117 | Implements useBrowsingStore.ghi within browsingStore.ts. |
| function | [useBrowsingStore.deleteVisit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:119>) | 119–133 | Implements useBrowsingStore.deleteVisit within browsingStore.ts. |
| function | [useBrowsingStore.deleteVisitRange](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:135>) | 135–139 | Implements useBrowsingStore.deleteVisitRange within browsingStore.ts. |
| function | [groupByDay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:150>) | 150–162 | Implements groupByDay within browsingStore.ts. |
| function | [dayLabel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:164>) | 164–181 | Implements dayLabel within browsingStore.ts. |
| function | [timeOfDay](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/browsingStore.ts:184>) | 184–186 | Implements timeOfDay within browsingStore.ts. |

## desktop-app/src/renderer/src/store/downloadStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [MucTaiXuong](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:5>) | 5–17 | Declares the shape of MucTaiXuong used in downloadStore.ts. |
| class | [DownloadStoreState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:19>) | 19–33 | Declares the shape of DownloadStoreState used in downloadStore.ts. |
| function | [fromLocal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:35>) | 35–37 | Implements fromLocal within downloadStore.ts. |
| function | [useDownloadStore.init](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:45>) | 45–62 | Implements useDownloadStore.init within downloadStore.ts. |
| function | [useDownloadStore.init.apply](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:51>) | 51–58 | Implements useDownloadStore.init.apply within downloadStore.ts. |
| function | [useDownloadStore.tamDung](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:64>) | 64–64 | Implements useDownloadStore.tamDung within downloadStore.ts. |
| function | [useDownloadStore.tiepTuc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:65>) | 65–65 | Implements useDownloadStore.tiepTuc within downloadStore.ts. |
| function | [useDownloadStore.huy](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:66>) | 66–66 | Implements useDownloadStore.huy within downloadStore.ts. |
| function | [useDownloadStore.moTep](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:68>) | 68–75 | Implements useDownloadStore.moTep within downloadStore.ts. |
| function | [useDownloadStore.moThuMuc](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:77>) | 77–77 | Implements useDownloadStore.moThuMuc within downloadStore.ts. |
| function | [useDownloadStore.deleteVisit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:79>) | 79–82 | Implements useDownloadStore.deleteVisit within downloadStore.ts. |
| function | [useDownloadStore.xoaDaXong](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:84>) | 84–89 | Implements useDownloadStore.xoaDaXong within downloadStore.ts. |
| function | [formatBytes](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:93>) | 93–107 | Implements formatBytes within downloadStore.ts. |
| function | [timeRemaining](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/downloadStore.ts:110>) | 110–122 | Implements timeRemaining within downloadStore.ts. |

## desktop-app/src/renderer/src/store/findStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [FindState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:12>) | 12–30 | Declares the shape of FindState used in findStore.ts. |
| function | [useFindStore.moO](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:38>) | 38–38 | Implements useFindStore.moO within findStore.ts. |
| function | [useFindStore.dongO](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:40>) | 40–45 | Implements useFindStore.dongO within findStore.ts. |
| function | [useFindStore.datTuKhoa](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:55>) | 55–66 | Implements useFindStore.datTuKhoa within findStore.ts. |
| function | [useFindStore.ketQuaTiepTheo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:68>) | 68–73 | Implements useFindStore.ketQuaTiepTheo within findStore.ts. |
| function | [useFindStore.ketQuaTruocDo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:75>) | 75–80 | Implements useFindStore.ketQuaTruocDo within findStore.ts. |
| function | [useFindStore.nhanKetQua](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:82>) | 82–82 | Implements useFindStore.nhanKetQua within findStore.ts. |
| function | [useFindStore.datLai](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/findStore.ts:84>) | 84–84 | Implements useFindStore.datLai within findStore.ts. |

## desktop-app/src/renderer/src/store/historyStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TabHistory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:4>) | 4–9 | Declares the shape of TabHistory used in historyStore.ts. |
| class | [HistoryState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:11>) | 11–23 | Declares the shape of HistoryState used in historyStore.ts. |
| function | [newTabHistory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:25>) | 25–32 | Implements newTabHistory within historyStore.ts. |
| function | [useHistoryStore.ensureTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:37>) | 37–44 | Implements useHistoryStore.ensureTab within historyStore.ts. |
| function | [useHistoryStore.recordNavigation](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:46>) | 46–67 | Records changed tab URLs, respecting replay suppression and clearing the forward branch. |
| function | [useHistoryStore.goBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:69>) | 69–80 | Pops the back stack, pushes the current URL forward and suppresses the replay record. |
| function | [useHistoryStore.goForward](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:82>) | 82–93 | Pops the forward stack, pushes the current URL back and suppresses the replay record. |
| function | [useHistoryStore.canGoBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:95>) | 95–98 | Implements useHistoryStore.canGoBack within historyStore.ts. |
| function | [useHistoryStore.canGoForward](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:100>) | 100–103 | Implements useHistoryStore.canGoForward within historyStore.ts. |
| function | [useHistoryStore.removeTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:105>) | 105–111 | Implements useHistoryStore.removeTab within historyStore.ts. |
| function | [useHistoryStore.trackedTabIds](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:113>) | 113–113 | Implements useHistoryStore.trackedTabIds within historyStore.ts. |
| function | [useHistoryStore.recentUrls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:115>) | 115–128 | Implements useHistoryStore.recentUrls within historyStore.ts. |
| function | [useHistoryStore.clearAll](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:130>) | 130–138 | Implements useHistoryStore.clearAll within historyStore.ts. |

## desktop-app/src/renderer/src/store/overlayStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [OverlayState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/overlayStore.ts:3>) | 3–7 | Declares the shape of OverlayState used in overlayStore.ts. |
| function | [useOverlayStore.acquire](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/overlayStore.ts:11>) | 11–11 | Implements useOverlayStore.acquire within overlayStore.ts. |
| function | [useOverlayStore.release](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/overlayStore.ts:12>) | 12–12 | Implements useOverlayStore.release within overlayStore.ts. |

## desktop-app/src/renderer/src/store/pagesStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [PagesState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/pagesStore.ts:22>) | 22–26 | Declares the shape of PagesState used in pagesStore.ts. |
| function | [usePagesStore.mo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/pagesStore.ts:30>) | 30–30 | Implements usePagesStore.mo within pagesStore.ts. |
| function | [usePagesStore.dong](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/pagesStore.ts:31>) | 31–31 | Implements usePagesStore.dong within pagesStore.ts. |

## desktop-app/src/renderer/src/store/searchViewStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [SearchViewState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/searchViewStore.ts:14>) | 14–20 | Declares the shape of SearchViewState used in searchViewStore.ts. |
| function | [useSearchViewStore.runSearch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/searchViewStore.ts:37>) | 37–57 | Stores a trimmed query, resets web mode and conditionally persists search history. |
| function | [useSearchViewStore.setMode](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/searchViewStore.ts:59>) | 59–59 | Implements useSearchViewStore.setMode within searchViewStore.ts. |
| function | [useSearchViewStore.clear](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/searchViewStore.ts:61>) | 61–61 | Implements useSearchViewStore.clear within searchViewStore.ts. |

## desktop-app/src/renderer/src/store/settingsStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TuyChon](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:4>) | 4–17 | Declares the shape of TuyChon used in settingsStore.ts. |
| class | [SettingsState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:30>) | 30–36 | Declares the shape of SettingsState used in settingsStore.ts. |
| function | [readLocal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:38>) | 38–51 | Implements readLocal within settingsStore.ts. |
| function | [writeLocal](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:53>) | 53–59 | Implements writeLocal within settingsStore.ts. |
| function | [useSettingsStore.nap](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:64>) | 64–66 | Implements useSettingsStore.nap within settingsStore.ts. |
| function | [useSettingsStore.dat](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:68>) | 68–72 | Implements useSettingsStore.dat within settingsStore.ts. |
| function | [useSettingsStore.resetToDefaults](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/settingsStore.ts:74>) | 74–77 | Implements useSettingsStore.resetToDefaults within settingsStore.ts. |

## desktop-app/src/renderer/src/store/shortcutStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [Shortcut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/shortcutStore.ts:6>) | 6–10 | Declares the shape of Shortcut used in shortcutStore.ts. |
| class | [ShortcutState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/shortcutStore.ts:12>) | 12–16 | Declares the shape of ShortcutState used in shortcutStore.ts. |
| function | [useShortcutStore.add](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/shortcutStore.ts:27>) | 27–40 | Implements useShortcutStore.add within shortcutStore.ts. |
| function | [useShortcutStore.remove](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/shortcutStore.ts:42>) | 42–43 | Implements useShortcutStore.remove within shortcutStore.ts. |

## desktop-app/src/renderer/src/store/sidePanelStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [RailItem](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:11>) | 11–15 | Declares the shape of RailItem used in sidePanelStore.ts. |
| class | [SidePanelState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:17>) | 17–32 | Declares the shape of SidePanelState used in sidePanelStore.ts. |
| function | [normalizeUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:34>) | 34–46 | Implements normalizeUrl within sidePanelStore.ts. |
| function | [useSidePanelStore.openPanel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:56>) | 56–56 | Implements useSidePanelStore.openPanel within sidePanelStore.ts. |
| function | [useSidePanelStore.openApp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:58>) | 58–58 | Implements useSidePanelStore.openApp within sidePanelStore.ts. |
| function | [useSidePanelStore.closePanel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:60>) | 60–60 | Implements useSidePanelStore.closePanel within sidePanelStore.ts. |
| function | [useSidePanelStore.togglePanel](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:62>) | 62–67 | Implements useSidePanelStore.togglePanel within sidePanelStore.ts. |
| function | [useSidePanelStore.setPinned](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:69>) | 69–69 | Implements useSidePanelStore.setPinned within sidePanelStore.ts. |
| function | [useSidePanelStore.addApp](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:71>) | 71–76 | Implements useSidePanelStore.addApp within sidePanelStore.ts. |
| function | [useSidePanelStore.addSite](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:78>) | 78–87 | Implements useSidePanelStore.addSite within sidePanelStore.ts. |
| function | [useSidePanelStore.removeItem](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:89>) | 89–94 | Implements useSidePanelStore.removeItem within sidePanelStore.ts. |
| function | [useSidePanelStore.partialize](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/sidePanelStore.ts:98>) | 98–98 | Implements useSidePanelStore.partialize within sidePanelStore.ts. |

## desktop-app/src/renderer/src/store/tabStore.test.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [getState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:17>) | 17–17 | Implements getState within tabStore.test.ts. |
| function | [getState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:20>) | 20–20 | Implements getState within tabStore.test.ts. |
| function | [getState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:24>) | 24–29 | Implements getState within tabStore.test.ts. |
| function | [getState.trackedTabIds](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:27>) | 27–27 | Implements getState.trackedTabIds within tabStore.test.ts. |
| class | [TabLike](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:33>) | 33–39 | Declares the shape of TabLike used in tabStore.test.ts. |
| function | [the](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:44>) | 44–46 | Implements the within tabStore.test.ts. |
| function | [onTabsChanged](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:56>) | 56–58 | Implements onTabsChanged within tabStore.test.ts. |
| function | [listTabs](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.test.ts:59>) | 59–59 | Implements listTabs within tabStore.test.ts. |

## desktop-app/src/renderer/src/store/tabStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [TabInfo](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:10>) | 10–17 | Declares the shape of TabInfo used in tabStore.ts. |
| class | [TabsSnapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:19>) | 19–22 | Declares the shape of TabsSnapshot used in tabStore.ts. |
| class | [TabStoreState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:24>) | 24–38 | Declares the shape of TabStoreState used in tabStore.ts. |
| function | [useTabStore.init](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:45>) | 45–112 | Implements useTabStore.init within tabStore.ts. |
| function | [useTabStore.init.applySnapshot](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:74>) | 74–108 | Implements useTabStore.init.applySnapshot within tabStore.ts. |
| function | [useTabStore.newTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:114>) | 114–117 | Implements useTabStore.newTab within tabStore.ts. |
| function | [useTabStore.closeTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:119>) | 119–121 | Destroys a native view, removes its tab and chooses a surviving tab or creates home. |
| function | [useTabStore.switchTab](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:123>) | 123–128 | Implements useTabStore.switchTab within tabStore.ts. |
| function | [useTabStore.navigate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:130>) | 130–135 | Handles internal home or validates a URL before loading it into a native content view. |
| function | [useTabStore.goBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:137>) | 137–146 | Pops the back stack, pushes the current URL forward and suppresses the replay record. |
| function | [useTabStore.goForward](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:148>) | 148–157 | Pops the forward stack, pushes the current URL back and suppresses the replay record. |
| function | [useTabStore.reload](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:159>) | 159–164 | Implements useTabStore.reload within tabStore.ts. |
| function | [useTabStore.canGoBack](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:166>) | 166–169 | Implements useTabStore.canGoBack within tabStore.ts. |
| function | [useTabStore.canGoForward](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/tabStore.ts:171>) | 171–174 | Implements useTabStore.canGoForward within tabStore.ts. |

## desktop-app/src/renderer/src/store/themeStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [initialTheme](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/themeStore.ts:7>) | 7–9 | Implements initialTheme within themeStore.ts. |
| function | [applyTheme](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/themeStore.ts:11>) | 11–14 | Implements applyTheme within themeStore.ts. |
| class | [ThemeState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/themeStore.ts:16>) | 16–20 | Declares the shape of ThemeState used in themeStore.ts. |
| function | [useThemeStore.setTheme](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/themeStore.ts:28>) | 28–32 | Implements useThemeStore.setTheme within themeStore.ts. |
| function | [useThemeStore.toggleTheme](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/themeStore.ts:33>) | 33–33 | Implements useThemeStore.toggleTheme within themeStore.ts. |

## desktop-app/src/renderer/src/store/zoomStore.ts

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| class | [ZoomState](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:7>) | 7–12 | Declares the shape of ZoomState used in zoomStore.ts. |
| function | [stepIndex](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:14>) | 14–17 | Implements stepIndex within zoomStore.ts. |
| function | [zoomFactorOf](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:19>) | 19–21 | Implements zoomFactorOf within zoomStore.ts. |
| function | [useZoomStore.applyStep](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:24>) | 24–33 | Implements useZoomStore.applyStep within zoomStore.ts. |
| function | [useZoomStore.zoomIn](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:37>) | 37–37 | Implements useZoomStore.zoomIn within zoomStore.ts. |
| function | [useZoomStore.zoomOut](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:38>) | 38–38 | Implements useZoomStore.zoomOut within zoomStore.ts. |
| function | [useZoomStore.reset](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/zoomStore.ts:39>) | 39–39 | Implements useZoomStore.reset within zoomStore.ts. |

## docs/report/scripts/patch_tex.py

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [fig](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/docs/report/scripts/patch_tex.py:6>) | 6–8 | Builds a LaTeX figure environment string for the existing report. |
| function | [before](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/docs/report/scripts/patch_tex.py:11>) | 11–14 | Inserts report text before one asserted unique anchor. |
| function | [sub](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/docs/report/scripts/patch_tex.py:17>) | 17–20 | Replaces one asserted unique report anchor. |

## start.bat

| Kind | Declaration | Lines | Responsibility |
|---|---|---|---|
| function | [fail](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/start.bat:34>) | 34–38 | Implements fail for start. |
