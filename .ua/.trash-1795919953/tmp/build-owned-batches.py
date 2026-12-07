import json,re,pathlib,collections
ROOT=pathlib.Path(__file__).resolve().parents[2]
UA=ROOT/'.ua'
indices=[1,8,10,11,12,13,14,15,16,17,18]
batches=json.loads((UA/'intermediate/batches.json').read_text(encoding='utf-8-sig'))['batches']
descriptions={
'CrawlerService':'Coordinates bounded concurrent crawling, document deduplication, storage, and page event publication.',
'CrawlConfig':'Immutable crawl settings validated through the nested Builder.',
'CrawlListener':'Observer contract for crawl progress, errors, duplicate content, and completion.',
'ConsoleCrawlListener':'Logs progress periodically and reports crawl completion and errors.',
'DnsResolver':'Resolves hostnames with a bounded LRU cache and atomic hit/miss/failure counters.',
'HtmlDownloader':'Downloads and parses HTML with bounded retries and explicit validation at each redirect.',
'LinkExtractor':'Extracts absolute HTTP(S) links, canonicalizes URLs, and preserves discovery order while deduplicating.',
'SeedUrlValidator':'Validates HTTP crawl seeds and rejects blocked hostnames and nonpublic network addresses.',
'UrlCanonicalizer':'Canonicalizes HTTP URLs while preserving query semantics.',
'UrlFilter':'Applies depth, scheme, host, file-extension, and robots rules before URL downloading.',
'UrlSeenFilter':'Atomically checks and records discovered URLs using a Bloom filter and optional append-only URL storage.',
'CrawlEventBus':'Event publication contract decoupling crawler, discovery, image collection, and analytics.',
'InProcessCrawlEventBus':'Dispatches events synchronously to registered handlers and isolates individual handler failures.',
'PageEvent':'Validated page event carrying HTML, extracted text, host, depth, fingerprint, timestamp, and crawl job identity.',
'PageEventHandler':'Contract for consumers of crawled page events.',
'DiscoveredUrl':'Validated discovery event carrying a filtered URL, crawl depth, source URL, and job identity.',
'OutlinksExtracted':'Complete outgoing-link event used to update stored documents before PageRank graph construction.',
'CrawlTask':'URL frontier work item containing URL, host, and depth.',
'UrlFrontier':'Synchronized two-tier URL scheduler combining priority queues and host politeness queues.',
'BackQueues':'Routes tasks to host-bound FIFO queues and schedules ready hosts through a min-heap of availability times.',
'CrawlAnalyticsService':'Consumes page/image events and accumulates Micrometer counters and per-host statistics.',
'ImageDownloadService':'Parses image references and publishes metadata by default, with optional bounded guarded image downloads.',
'UrlExtractorService':'Consumes HTML page events, publishes complete outlinks, filters new discoveries, and sends URLs back to the frontier.',
'LRUCache':'Synchronized generic cache combining a hash map and doubly linked recency list.',
'CrawlJobManager':'Runs bounded background crawl jobs, tracks lifecycle/progress, routes return events, and releases completed crawler memory.',
'ImageStorePreloader':'Loads persisted image metadata into the shared in-memory image store during backend startup.',
'FeedController':'Builds newest-crawled document cards with representative images and stable pagination.',
'ImageSearchController':'Searches text-ranked pages, retrieves representative images, demotes missing-alt images, and paginates results.',
'CheckpointCrawlListener':'Periodically persists crawl snapshots and optional image metadata while isolating checkpoint failures.',
'MultiDomainCrawlRunner':'Command-line multi-domain crawler supporting corpus continuation, image persistence, checkpoints, and reports.',
'ImageFound':'Immutable image metadata event including source page, dimensions, alt text, and optional byte fingerprint.',
'ImageQuality':'Deterministically compares representative image candidates using content clues, dimensions, and stable tie breaks.',
'ImageStorage':'Reads and writes persisted image metadata snapshots through Jackson.',
'ImageStore':'Stores at most one best image per page with concurrent per-key updates and bounded page count.',
'SearchResult':'Immutable response record carrying document URL, title, snippet, and score.',
'CorpusStats':'Computes corpus summary statistics including daily crawl counts and host distributions.',
'BloomFilter':'Probabilistic string membership filter using packed long-array bits and double hashing.',
'MinHeap':'Generic binary min-heap supporting insertion, extraction, replacement, and linear-time heap construction.',
'SearchEngineApplication':'Spring Boot application entry point.',
'UsageSnapshot':'Immutable usage-statistics response record.',
'CorsConfig':'Configures permitted frontend origins and REST CORS behavior.',
'ContentSeenFilter':'Deduplicates normalized body text by storing SHA-256 fingerprints in a concurrent exact set.',
'ProgressBarCrawlListener':'Renders throttled crawl progress and completion statistics in the terminal.',
'RobotsTxtParser':'Caches host robots rules and applies longest matching path-prefix rules for the configured user agent.',
'UrlStorage':'Buffered append-only URL persistence with replay and a disabled no-op implementation.'}
method_notes={
'CrawlerService.crawl':'Initializes session filters, replays stored URL history, restores old documents, seeds the frontier, runs worker threads, closes URL storage, and returns the corpus.',
'CrawlerService.processPage':'Downloads and parses one page, rejects unsupported languages and duplicate bodies, stores the document, assigns its id, and synchronously publishes a PageEvent.',
'CrawlerService.workerLoop':'Polls frontier tasks until the page limit or repeated idle observations, checks robots rules, and invokes page processing with active-worker accounting.',
'CrawlerService.wireInProcessServices':'Registers URL extraction, image collection, analytics, discovered-URL feedback, outlink updates, and optional image-store consumers exactly once.',
'CrawlerService.restore':'Restores old documents with dense reassigned ids, primes URL/body deduplication, then enqueues old outlinks at depth one.',
'CrawlerService.seed':'Canonicalizes and filters seeds, marks them seen, and queues them at the seed priority even when already known.',
'CrawlerService.acceptDiscoveredUrl':'Adds a prefiltered discovery to the frontier without running the seen detector a second time.',
'UrlExtractorService.onPage':'Reparses event HTML, extracts and publishes full outlinks, then applies cheap URL rules and atomic seen checks before publishing each accepted child URL.',
'ImageDownloadService.onPage':'Reparses page HTML and scans img elements for unique canonical image candidates before publishing bounded metadata events.',
'ImageDownloadService.resolveSource':'Resolves lazy-image attributes in data-src, data-original, then src order against the document base URI.',
'ImageStore.add':'Atomically retains the better representative image per page using ConcurrentHashMap.compute and ImageQuality.',
'ImageStore.forPages':'Walks page URLs in ranking order, returns representative images up to a limit, and suppresses repeated image URLs.',
'FeedController.feed':'Sorts all indexed document ids by crawl timestamp, scans for up to 200 image-backed cards, and slices a stable page.',
'ImageSearchController.searchImages':'Retrieves up to 300 text-ranked pages, gathers their representative images, stably groups missing-alt images last, and slices the requested page.',
'CrawlJobManager.start':'Creates a job-specific crawler, submits bounded background work, invokes the success callback, transitions lifecycle state, and releases retained crawler memory.',
'CrawlJobManager.evictExpiredJobs':'Scans tracked jobs and removes terminal jobs whose retention time has expired.',
'UrlSeenFilter.markSeenIfNew':'Under a single lock, tests Bloom membership, sets membership bits for new URLs, counts them, and appends them to optional storage.',
'ContentSeenFilter.seenBefore':'Atomically inserts a normalized body fingerprint into a concurrent set and reports whether it was already present; blank text is allowed through.',
'BackQueues.poll':'Extracts the ready host with the earliest availability, pops a FIFO task, updates its cooldown outside the heap, then reinserts a nonempty queue.',
'BackQueues.refillFrom':'Drains front tasks into host-bound back queues until no free queue remains or the front tier empties.',
'UrlFrontier.addUrl':'Canonicalizes the URL, derives host and priority, then deduplicates and inserts it under a shared frontier lock.',
'UrlFrontier.nextUrl':'Refills host queues and polls the earliest ready host, sleeping outside the frontier lock when cooldowns prevent dispatch.',
'HtmlDownloader.download':'Retries download attempts within a fixed bound, while immediately rejecting blocked targets and unresolved hosts.',
'HtmlDownloader.fetchFollowingRedirects':'Follows a bounded redirect chain manually and validates the target before every network request.',
'DnsResolver.resolve':'Lowercases the hostname, returns an LRU hit when present, otherwise resolves through InetAddress and caches successful results.',
'BloomFilter.add':'Hashes the string twice and sets numHashes positions in a packed bit array.',
'BloomFilter.mightContain':'Hashes the string twice and checks every required bit; a missing bit proves absence.',
'RobotsTxtParser.isPathAllowed':'Scans rules and applies the longest matching path prefix, allowing the path when no rule matches.'}

def mask_java(s):
    # Supplemental scope ownership only; bundled output remains the structural baseline.
    return re.sub(r'//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',lambda m:re.sub(r'[^\n]',' ',m.group()),s)
def close_brace(mask,start):
    depth=0
    for k in range(start,len(mask)):
        if mask[k]=='{':depth+=1
        elif mask[k]=='}':
            depth-=1
            if not depth:return k
    return len(mask)-1
def java_scopes(source):
    mask=mask_java(source); scopes=[]
    for m in re.finditer(r'\b(?:class|interface|record|enum)\s+(\w+)\b',mask):
        brace=mask.find('{',m.end()); end=close_brace(mask,brace)
        if brace<0:continue
        parents=[c for c in scopes if c['begin']<m.start()<c['end']]
        owner=max(parents,key=lambda c:c['begin'])['owner']+'.' if parents else ''
        scopes.append(dict(name=m[1],owner=owner+m[1],begin=m.start(),body=brace,end=end,startLine=source.count('\n',0,m.start())+1,endLine=source.count('\n',0,end)+1))
    return mask,scopes
def summary_method(owner,name,body):
    key=owner+'.'+name
    if key in method_notes:return method_notes[key]
    if name==owner.split('.')[-1]:return f'Constructs {owner} and initializes its collaborators or state.'
    if name.startswith('get') or name in ['size','isEmpty','pageCount','imageCount','queueSize','status','pagesCrawled','bloomFilterBits']:
        return f'Returns {re.sub(r"(?<!^)(?=[A-Z])"," ",name.removeprefix("get")).lower()} from {owner} state.'
    if name.startswith('set'):return f'Updates {re.sub(r"(?<!^)(?=[A-Z])"," ",name[3:]).lower()} on {owner}.'
    if name.startswith('test') or name.lower().endswith('test'):return f'Exercises the source behavior named {name} in a regression test.'
    calls=re.findall(r'\b(\w+)\s*\(',mask_java(body))
    calls=[x for x in calls if x not in ['if','for','while','switch','catch','synchronized',name]]
    calltext=', '.join(dict.fromkeys(calls))[:160]
    words=re.sub(r'(?<!^)(?=[A-Z])',' ',name).lower()
    return f'Implements {words} for {owner}'+(f'; source operations include {calltext}.' if calltext else '.')
warnings=[]; all_stats=[]
for idx in indices:
    b=next(b for b in batches if b['batchIndex']==idx)
    raw=json.loads((UA/f'tmp/ua-file-extract-results-{idx}.json').read_text(encoding='utf-8-sig'))
    if raw.get('filesUnreadable'): raise RuntimeError(raw['filesUnreadable'])
    results={r['path']:r for r in raw['results']}; nodes=[];edges=[]
    def edge(a,z,t,w=1.,**extra):edges.append(dict(source=a,target=z,type=t,direction='forward',weight=w,**extra))
    for f in b['files']:
        p=f['path'];r=results.get(p,{});full=ROOT/p
        try:source=full.read_text(encoding='utf-8-sig')
        except UnicodeError:
            warnings.append(f'Binary file has inventory node only: {p}');source=''
        cat=f['fileCategory']; historical=p.startswith('.archify/')
        typ={'config':'config','docs':'document'}.get(cat,'file')
        if cat=='infra':typ='pipeline' if '.github/' in p else 'service'
        fid=f'{typ}:{p}';stem=full.stem
        if historical: summary='Historical generated architecture artifact; preserved as documentation inventory, not used as evidence of implemented runtime behavior.'
        elif stem in descriptions:summary=descriptions[stem]
        elif 'src/test/' in p:summary=f'Regression tests for {stem.removesuffix("Test")}, including '+', '.join(x['name'] for x in r.get('functions',[]) if x['name']!=stem)[:190]+'.'
        elif cat=='config':summary=f'Configuration or persisted data for {p}; controls '+('Java backend dependencies and build.' if stem=='pom' else 'the corresponding build, packaging, runtime, or data settings.')
        elif cat=='docs':summary=f'Project documentation or language-resource data in {p}.'
        elif cat=='infra':summary=f'Container build and runtime instructions for {p.split("/")[0]}.'
        else:summary=f'Provides {stem} '+('application support and launch behavior.' if not historical else 'historical documentation.')
        tags=['historical','generated','documentation'] if historical else (['test','regression'] if 'src/test/' in p else [cat,f['language']])
        nodes.append(dict(id=fid,type=typ,name=full.name,filePath=p,summary=summary,tags=tags,complexity='complex' if f['sizeLines']>200 else 'moderate' if f['sizeLines']>50 else 'simple'))
        for target in b.get('batchImportData',{}).get(p,[]):edge(fid,'file:'+target,'imports',.7)
        if historical:continue
        funcs=list(r.get('functions',[]));scopes=[];mask=''
        if f['language']=='powershell':
            declarations=list(re.finditer(r'(?mi)^function\s+([\w-]+)\s*\{',source))
            for j,m in enumerate(declarations):
                end=declarations[j+1].start() if j+1<len(declarations) else len(source)
                # Bounds are the actual closing brace of the declaration, not the next declaration.
                end=close_brace(source,source.find('{',m.start()))
                funcs.append(dict(name=m[1],startLine=source.count('\n',0,m.start())+1,endLine=source.count('\n',0,end)+1,supplemented=True))
        if f['language']=='batch':
            labels=list(re.finditer(r'(?m)^:([^:\s][^\s]*)',source))
            for j,m in enumerate(labels):
                end=labels[j+1].start() if j+1<len(labels) else len(source)
                funcs.append(dict(name=m[1],startLine=source.count('\n',0,m.start())+1,endLine=max(source.count('\n',0,m.start())+1,source.count('\n',0,end)),supplemented=True))
        if f['language']=='java':
            mask,scopes=java_scopes(source)
            # Supplemental nested declarations and abstract interface methods omitted by parser.
            present={(x['name'],x['startLine']) for x in funcs}
            pat=r'(?m)^\s*(?:(?:public|protected|private|static|final|synchronized|abstract|default|native)\s+)*(?:<[\w\s,? extends]+>\s+)?(?:[\w<>\[\].?,]+\s+)?(\w+)\s*\(([^;{}]*?)\)\s*(?:throws\s+[\w.,\s]+)?\s*([;{])'
            for m in re.finditer(pat,mask):
                name=m[1]
                if name in ['if','while','for','switch','catch','return','throw','new','try']:continue
                begin=m.start(1);parents=[c for c in scopes if c['body']<begin<c['end']]
                if not parents:continue
                cl=max(parents,key=lambda c:c['begin'])
                # Direct class member only, not a call within a method/lambda.
                pre=mask[cl['body']+1:begin]
                if pre.count('{')!=pre.count('}'):continue
                line=source.count('\n',0,begin)+1
                if (name,line) in present:continue
                end=m.end()-1 if m[3]==';' else close_brace(mask,m.end()-1)
                funcs.append(dict(name=name,startLine=line,endLine=source.count('\n',0,end)+1,params=[x.strip() for x in m[2].split(',') if x.strip()],supplemented=True))
                present.add((name,line))
        classes=[]
        if scopes: classes=[dict(name=c['owner'],startLine=c['startLine'],endLine=c['endLine']) for c in scopes]
        else:classes=r.get('classes',[])
        for c in classes:
            cid=f'class:{p}:{c["name"]}'
            nodes.append(dict(id=cid,type='class',name=c['name'],filePath=p,lineRange=[c['startLine'],c['endLine']],summary=descriptions.get(c['name'].split('.')[0],f'Declares {c["name"]} and its source-defined state and operations.'),tags=['class',f['language']],complexity='moderate'))
            edge(fid,cid,'contains')
            if '.' in c['name']:edge(f'class:{p}:{c["name"].rsplit(".",1)[0]}',cid,'contains')
        fnmeta=[]
        for x in funcs:
            owner=''
            candidates=[c for c in classes if c['startLine']<=x['startLine']<=c['endLine']]
            if candidates:owner=min(candidates,key=lambda c:c['endLine']-c['startLine'])['name']
            fnmeta.append((x,owner))
        counts=collections.Counter((owner,x['name']) for x,owner in fnmeta)
        methods={}
        lines=source.splitlines()
        for x,owner in fnmeta:
            name=x['name'];qualified=(owner+'.' if owner else '')+name
            key=qualified+(f'@{x["startLine"]}' if counts[owner,name]>1 else '')
            nid=f'function:{p}:{key}';body='\n'.join(lines[x['startLine']-1:x['endLine']])
            summary=summary_method(owner or stem,name,body)
            nodes.append(dict(id=nid,type='function',name=qualified,filePath=p,lineRange=[x['startLine'],x['endLine']],summary=summary,tags=['method' if owner else 'function',f['language']]+(['supplemented-declaration'] if x.get('supplemented') else []),complexity='complex' if x['endLine']-x['startLine']>60 else 'moderate' if x['endLine']-x['startLine']>12 else 'simple'))
            edge(fid,nid,'contains')
            if owner:edge(f'class:{p}:{owner}',nid,'contains')
            methods.setdefault(name,[]).append((nid,x,owner))
        # Conservative intrafile call links. Cross-module known wiring is added below.
        for cg in r.get('callGraph',[]):
            name=cg['callee'].split('.')[-1];line=cg['lineNumber'];caller=next(((nid,x,o) for vs in methods.values() for nid,x,o in vs if x['startLine']<=line<=x['endLine']),None)
            if not caller:continue
            receiver=cg['callee'].rsplit('.',1)[0] if '.' in cg['callee'] else ''
            targets=[v for v in methods.get(name,[]) if v[2]==caller[2]] if receiver in ['', 'this'] else []
            if len(targets)==1:edge(caller[0],targets[0][0],'calls',.8,lineNumber=line)
        if 'Dockerfile' in p:
            entry='backend/src/main/java/com/vnsearch/SearchEngineApplication.java' if p.startswith('backend/') else 'desktop-app/src/main/index.ts'
            edge(fid,'file:'+entry,'deploys',.7)
    dedup={ (e['source'],e['target'],e['type']):e for e in edges }
    out=dict(nodes=nodes,edges=list(dedup.values()))
    (UA/f'intermediate/batch-{idx}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
    all_stats.append(dict(batch=idx,files=len(b['files']),nodes=len(nodes),edges=len(dedup),skipped=raw.get('filesSkipped',[])))
(UA/'intermediate/owned-batch-stats.json').write_text(json.dumps(dict(batches=all_stats,warnings=warnings),indent=2),encoding='utf-8')
print(json.dumps(dict(batches=all_stats,warnings=warnings),indent=2))
