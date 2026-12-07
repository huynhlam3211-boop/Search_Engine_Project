import json,pathlib
U=pathlib.Path(__file__).resolve().parents[1]
indices=[1,8,10,11,12,13,14,15,16,17,18]
graphs={i:json.loads((U/f'intermediate/batch-{i}.json').read_text(encoding='utf-8')) for i in indices}
lookup={}
for i,g in graphs.items():
 for n in g['nodes']:
  if n['type']=='function':lookup.setdefault(n['name'],[]).append((i,n['id']))
links=[
('CrawlerService.processPage','HtmlDownloader.download'),('CrawlerService.processPage','ContentSeenFilter.seenBefore'),
('CrawlerService.processPage','InProcessCrawlEventBus.publishPage'),('CrawlerService.wireInProcessServices','InProcessCrawlEventBus.subscribePages'),
('CrawlerService.acceptDiscoveredUrl','UrlFrontier.addUrl'),('CrawlerService.workerLoop','UrlFrontier.nextUrl'),
('CrawlerService.workerLoop','UrlFilter.isAllowedByRobots'),('CrawlerService.seed','UrlCanonicalizer.canonicalize'),
('CrawlerService.seed','UrlFilter.accept'),('CrawlerService.seed','UrlSeenFilter.markSeenIfNew'),
('UrlExtractorService.onPage','LinkExtractor.extract'),('UrlExtractorService.onPage','UrlFilter.accept'),
('UrlExtractorService.onPage','UrlSeenFilter.markSeenIfNew'),('UrlExtractorService.onPage','InProcessCrawlEventBus.publishOutlinks'),
('UrlExtractorService.onPage','InProcessCrawlEventBus.publishDiscoveredUrl'),
('UrlFrontier.nextUrl','BackQueues.refillFrom'),('UrlFrontier.nextUrl','BackQueues.poll'),
('ImageDownloadService.onPage','InProcessCrawlEventBus.publishImage'),
('ImageStore.add','ImageQuality.isBetter'),('ImageStorePreloader.preload','ImageStorage.loadQuietly'),
('ImageStorePreloader.preload','ImageStore.addAll'),('FeedController.feed','ImageStore.forPage'),
('ImageSearchController.searchImages','ImageStore.forPages'),('CrawlJobManager.start','CrawlerService.setJobId'),
('CrawlJobManager.feedDiscoveredUrl','CrawlerService.acceptDiscoveredUrl'),('CrawlJobManager.feedOutlinks','CrawlerService.acceptOutlinks'),
('UrlSeenFilter.markSeenIfNew','BloomFilter.mightContain'),('UrlSeenFilter.markSeenIfNew','BloomFilter.add'),
('UrlSeenFilter.markSeenIfNew','UrlStorage.append'),('HtmlDownloader.assertTargetAllowed','DnsResolver.resolve'),
('HtmlDownloader.assertTargetAllowed','SeedUrlValidator.isBlockedHostname'),('HtmlDownloader.assertTargetAllowed','SeedUrlValidator.isBlockedAddress'),
('UrlFilter.isAllowedByRobots','RobotsTxtParser.isAllowed'),('DnsResolver.resolve','LRUCache.get'),('DnsResolver.resolve','LRUCache.put')]
count=0
for src,dst in links:
 if len(lookup.get(src,[]))!=1 or len(lookup.get(dst,[]))!=1:continue
 i,s=lookup[src][0];_,t=lookup[dst][0]
 graphs[i]['edges'].append(dict(source=s,target=t,type='calls',direction='forward',weight=.8));count+=1
for i,g in graphs.items():
 dedup={(e['source'],e['target'],e['type']):e for e in g['edges']};g['edges']=list(dedup.values())
 (U/f'intermediate/batch-{i}.json').write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding='utf-8')
print('Added source-verified cross-module calls:',count)
