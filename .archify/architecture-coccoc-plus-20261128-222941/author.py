import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent
REL = OUT.relative_to(ROOT).as_posix()
REV = '38ad80ab5f6199dc5541f589ff06789998da81b2'
BASE = 'backend/src/main/java/com/vnsearch/'

def src(path, start, end):
    return dict(path=BASE+path, line=start, end_line=end)

def rawsrc(path, start, end):
    return dict(path=path, line=start, end_line=end)

def meta(title, slug, parent=True):
    m = dict(title='CocCoc-Plus | '+title, locale='en', output=f'{REL}/{slug}.html',
             quality_profile='showcase', feedback_links=False,
             repository=dict(url='https://github.com/KietAnhCS/CocCoc-Plus.git',revision=REV))
    if parent: m['parentHref']='system-architecture.html'
    return m

def card(title, *items, dot='cyan'):
    return dict(dot=dot,title=title,items=list(items))

def node(id,label,sub,sources,typ='backend',**kw):
    return dict(id=id,type=typ,label=label,sublabel=sub,sources=sources,**kw)

def edge(a,b,label=None,**kw):
    e=dict(id=a+'-to-'+b, **{'from':a,'to':b},**kw)
    if label: e['label']=label
    return e

def save(slug,data):
    (OUT/(slug+'.json')).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def flow(slug,title,steps,edges,cards,lanes=None):
    lanes=lanes or [('main','Processing')]
    ns=[]
    for s in steps:
        id,label,sub,sources,*opts=s
        kw=opts[0] if opts else {}
        ns.append(node(id,label,sub,sources,lane=kw.pop('lane','main'),col=kw.pop('col',0),**kw))
    layouts={
      'crawling': ([('acquire','Acquire a page'),('accept','Accept & publish'),('discover','Discover the next URLs'),('output','Persist & observe')],
        {'seed':('acquire',0),'frontier':('acquire',1),'fetch':('acquire',2),'parse':('accept',2),'store':('accept',1),'bus':('accept',0),'extract':('discover',0),'filter':('discover',1),'save':('output',2),'side':('output',0)}),
      'indexing': ([('prepare','Prepare corpus'),('build','Tokenize & build'),('ready','Refresh search state')],
        {'load':('prepare',0),'ids':('prepare',1),'text':('prepare',2),'tokenize':('build',2),'postings':('build',1),'persist':('build',0),'derive':('ready',0)}),
      'query-processing': ([('intake','Request & cache'),('retrieve','Parse & retrieve'),('fallback','Conditional relaxation'),('respond','Rank & respond')],
        {'request':('intake',0),'cache':('intake',1),'hit':('intake',2),'parse':('retrieve',1),'ast':('retrieve',2),'filters':('retrieve',3),'relax':('fallback',3),'rank':('respond',3),'response':('respond',2)}),
      'ranking': ([('base','Prepare relevance'),('boost','Apply enabled score boosts'),('select','Select & present')],
        {'input':('base',0),'prepare':('base',1),'base':('base',2),'pr':('boost',2),'title':('boost',1),'recent':('boost',0),'heap':('select',0),'snippet':('select',1),'page':('select',2)})}
    lanes,positions=layouts[slug]
    for n in ns:
        n['lane'],n['col']=positions[n['id']]
    m=meta(title,slug)
    m['legend']={'entries':{'backend':{'label':'Processing'},'database':{'label':'Data / cache'},'messagebus':{'label':'Local events'}}}
    save(slug,dict(schema_version=2,diagram_type='workflow',meta=m,
                   lanes=[dict(id=i,label=l) for i,l in lanes],nodes=ns,edges=edges,cards=cards))

api=[src('controller/SearchController.java',43,49),src('service/SearchEngineFacade.java',264,320)]
fac=[src('service/SearchEngineFacade.java',264,320)]
idx=[src('index/InvertedIndex.java',115,158),src('index/InvertedIndex.java',161,206)]
rank=[src('ranking/ResultRanker.java',88,129)]
parser=[src('query/QueryParser.java',79,177),src('query/QueryParser.java',194,224)]
resolve=[src('query/CandidateResolver.java',90,125),src('query/CandidateResolver.java',156,222)]
tok=[src('index/VietnameseTokenizer.java',157,169),src('index/VietnameseTokenizer.java',234,266)]
client=[rawsrc('desktop-app/src/renderer/src/lib/searchApi.ts',26,78),rawsrc('desktop-app/src/renderer/src/components/SearchResultList.tsx',100,140)]

arch=dict(schema_version=1,diagram_type='architecture',meta=meta('System Architecture','system-architecture',False),layout=dict(mode='auto'))
arch['components']=[
 node('desktop','Desktop client','Electron / React',client,'frontend',drilldowns=[dict(href='search-request-sequence.html',label='Search request sequence',diagram_type='sequence')]),
 node('api','Search API & cache','Spring Boot :8080',api,drilldowns=[dict(href='query-processing.html',label='Query processing',diagram_type='workflow')]),
 node('retrieval','Query retrieval','Parser + CandidateResolver',parser[:1]+resolve[:1],href='query-processing.html'),
 node('ranking','Result ranking','Scorers + MinHeap + snippets',rank+[src('ranking/ScorerFactory.java',79,111)],href='ranking.html'),
 node('index','Search index','In-memory positional postings',idx,'database'),
 node('builder','Index builder','Shared Vietnamese tokenizer',[src('service/IndexBuilder.java',93,132),src('service/SearchEngineFacade.java',137,181)],href='indexing.html'),
 node('corpus','Corpus files','Crawled JSON / seed fallback',[src('service/SearchEngineFacade.java',164,181),src('service/SearchEngineFacade.java',221,226),src('crawler/MultiDomainCrawlRunner.java',191,208)],'database'),
 node('snapshot','Index snapshot','data/index.json',[src('index/IndexPersistence.java',51,85),src('service/SearchEngineFacade.java',206,217)],'database'),
 node('crawler','Crawl subsystem','Workers + local event bus',[src('crawler/CrawlerService.java',296,327),src('crawler/CrawlerService.java',563,666),src('crawler/MultiDomainCrawlRunner.java',191,208)],href='crawling.html'),
 node('web','Public websites','HTML / DNS / robots.txt',[src('crawler/HtmlDownloader.java',93,122),src('crawler/CrawlerService.java',584,615)],'external')]
arch['connections']=[edge('desktop','api','HTTP /api/search',variant='emphasis'),edge('api','retrieval','cache miss'),edge('retrieval','ranking','candidates + terms'),edge('retrieval','index','read postings'),edge('ranking','index','read TF + bodies'),edge('corpus','builder','load nonempty corpus'),edge('builder','index','build'),edge('builder','snapshot','persist via facade'),edge('snapshot','index','load valid snapshot'),edge('crawler','corpus','save JSON'),edge('crawler','web','fetch HTML')]
arch['cards']=[card('Runtime boundaries','The backend is one Spring Boot process; retrieval and ranking are modules, not network services.','Docker Compose starts the desktop client and backend; the crawl container runs only with the crawl profile.'),card('Data lifecycle','Startup prefers a valid, nonempty index snapshot. Otherwise it builds from crawled JSON, then seed JSON.','The CLI crawl writes corpus files; a running backend must reload/reindex to consume changed files.','Within crawling, synchronous PageEvent handlers extract URLs, inspect images and collect analytics.',dot='emerald'),card('Scope & evidence','Text search is the main journey. Suggestion, image and feed endpoints are supporting capabilities.','Every component links to inspected source at commit '+REV[:12]+'.','Use the linked pipeline diagrams for implementation details.',dot='violet')]
save('system-architecture',arch)

flow('crawling','Crawling Pipeline',[
 ('seed','Seed intake','Canonicalize + URL rules',[src('crawler/CrawlerService.java',505,514)]),
 ('frontier','URL frontier','Priority queues + host delay',[src('crawler/frontier/UrlFrontier.java',92,141),src('crawler/CrawlerService.java',563,588)]),
 ('fetch','Robots & download','Allowed URLs; DNS + retries',[src('crawler/CrawlerService.java',584,615),src('crawler/HtmlDownloader.java',93,122)]),
 ('parse','Parse & validate','Keep VI/EN; reject duplicates',[src('crawler/CrawlerService.java',615,638),src('crawler/ContentSeenFilter.java',79,93)]),
 ('store','Store accepted page','URL-keyed ContentStorage',[src('crawler/ContentStorage.java',41,48),src('crawler/CrawlerService.java',631,638)],{'typ':'database'}),
 ('bus','Publish PageEvent','Synchronous local handlers',[src('crawler/CrawlerService.java',296,327),src('crawler/CrawlerService.java',660,666)],{'typ':'messagebus'}),
 ('extract','Extract outlinks','Write full link graph back',[src('crawler/modular/UrlExtractorService.java',120,142),src('crawler/CrawlerService.java',343,359)]),
 ('filter','Filter child URLs','Depth/domain + Bloom seen test',[src('crawler/modular/UrlExtractorService.java',144,158),src('crawler/UrlSeenFilter.java',97,108)]),
 ('save','Save crawl corpus','Checkpoint + final JSON',[src('crawler/MultiDomainCrawlRunner.java',191,208),src('crawler/ContentStorage.java',109,129)],{'typ':'database','lane':'output','col':1}),
 ('side','Images & analytics','Other PageEvent subscribers',[src('crawler/CrawlerService.java',302,322)],{'lane':'output','col':1}),
 ],[edge('seed','frontier'),edge('frontier','fetch'),edge('fetch','parse','download succeeds'),edge('parse','store','language + dedup pass'),edge('store','bus','save succeeds'),edge('bus','extract'),edge('extract','filter'),edge('filter','frontier','accepted URL',role='return'),edge('bus','side'),edge('store','save','checkpoint / finish')],
 [card('Acceptance gates','Robots-denied URLs are skipped. Download failures report an error and skip the page.','Foreign-language pages, duplicate bodies and already-stored URLs return before PageEvent publication.','Seeds pass URL rules but are enqueued even when previously marked seen, allowing resume.'),card('Discovery loop','Full outlinks are stored before filtering child URLs, preserving PageRank graph evidence.','Only child URLs passing URL rules and the Bloom seen test are sent back to the frontier. Bloom false positives can skip unseen URLs.','Workers stop at the page budget or after repeated checks find no queued or active work.',dot='emerald'),card('Persistence','ContentStorage is initially in memory. The runner/checkpoint listener serializes the corpus to JSON.','Image handlers produce image records; this diagram does not imply every image is downloaded as a binary file.',dot='violet')], [('main','Page acquisition & discovery'),('output','Outputs & observers')])

flow('indexing','Indexing Pipeline',[
 ('load','Load corpus','Crawled JSON; then seed JSON',[src('service/SearchEngineFacade.java',137,181),src('service/SearchEngineFacade.java',221,226)]),
 ('ids','Normalize docIds','Sort; reassign 0..N-1',[src('service/IndexBuilder.java',93,103)]),
 ('text','Compose index text','Title + description + body',[src('index/InvertedIndex.java',89,102)]),
 ('tokenize','Vietnamese tokenizer','NFC + DP + stopword removal',tok),
 ('postings','Append postings','Term -> docId, TF, positions',[src('index/InvertedIndex.java',115,158)],{'typ':'database'}),
 ('persist','Persist index snapshot','Delta + VByte postings in JSON',[src('index/InvertedIndex.java',377,385),src('index/IndexPersistence.java',51,57)]),
 ('derive','Refresh derived state','PageRank + scorer + Trie + cache',[src('service/SearchEngineFacade.java',229,249)]),
 ],[edge('load','ids'),edge('ids','text'),edge('text','tokenize'),edge('tokenize','postings'),edge('postings','persist'),edge('persist','derive')],
 [card('Fast startup','A valid, nonempty persisted index bypasses rebuilding. Unreadable, incompatible or empty snapshots fall back to corpus loading.','Empty corpus sources are skipped; no usable source leaves an empty index.'),card('Index invariants','Both document and query parsing use the same tokenizer. The implementation uses maximum-weight dynamic programming segmentation.','Below 2,000 documents, tokenization and insertion run sequentially. At 2,000 or more, batches of 512 tokenize in parallel, then insert sequentially.','Insertion always follows increasing docId order. Accented and accent-free terms share the same positions.',dot='emerald'),card('Storage & refresh','Body text is compressed separately in memory; document metadata remains available without decompression.','Persistence failures are logged and serving continues with the in-memory index. PageRank, scorer, suggestions and cache are then refreshed.',dot='violet')])

flow('query-processing','Query Processing Pipeline',[
 ('request','Validate request','Clamp page; validate size',[src('controller/SearchController.java',43,49)]),
 ('cache','Trim & lookup cache','lowercase(query) + page + size',[src('service/SearchEngineFacade.java',264,285)],{'typ':'database'}),
 ('parse','Parse query syntax','Phrases / OR / -term / site:',parser),
 ('ast','Build & evaluate AST','AND, OR, NOT, positional phrase',resolve[:1]+[src('query/QueryParser.java',194,216)]),
 ('filters','Filter candidates','Domain + cap at 10,000',[src('query/CandidateResolver.java',113,125),src('query/filter/DomainFilter.java',29,48),src('query/filter/MaxCandidatesFilter.java',29,54)]),
 ('relax','Relax empty retrieval','Drop absent, then common terms',resolve[1:],{'lane':'fallback','col':1}),
 ('rank','Rank resolved candidates','Original query frequencies',rank+[src('query/CandidateResolver.java',206,222)],{'href':'ranking.html'}),
 ('response','Page & cache response','Learn query if candidates exist',[src('service/SearchEngineFacade.java',293,320)]),
 ('hit','Return cached response','Skip parse / retrieval / rank',[src('service/SearchEngineFacade.java',279,284)],{'lane':'fallback','col':1}),
 ],[edge('request','cache'),edge('cache','parse','miss'),edge('cache','hit','hit'),edge('parse','ast'),edge('ast','filters','positive AST'),edge('ast','rank','no positive AST'),edge('filters','rank','nonempty'),edge('filters','relax','empty'),edge('relax','rank','resolved or empty'),edge('rank','response')],
 [card('Boolean semantics','A query with no positive AST yields no candidates. Phrases require consecutive indexed token positions.','The optional site filter matches a host or its subdomains; a 10,000-candidate cap applies before scoring.'),card('Relaxation constraints','Relaxation needs at least one required term. Missing phrase terms or an entirely absent OR group prevent retries.','Phrases, exclusions, OR groups and site filters remain fixed. Retry removes absent required terms together, then the most frequent remaining term first.','Retries stop at the first nonempty filtered result, or return empty; ranking retains original query term frequencies.',dot='emerald'),card('Interpretation','The candidate cap keeps the first docIds, not the highest-scoring documents, so exact global top-K is not guaranteed when the cap applies.','Response totalResults counts resolved candidates after filtering/capping. droppedTerms reports successful query relaxation.',dot='violet')], [('main','Request, retrieval & response'),('fallback','Conditional paths')])

flow('ranking','Ranking Pipeline',[
 ('input','Ranking inputs','Candidates + original query TF',fac),
 ('prepare','Prepare scorer once','Precompute query-dependent data',rank),
 ('base','Base relevance','TF-IDF default / BM25 option',[src('ranking/ScorerFactory.java',79,85),src('ranking/TfIdfScorer.java',90,132)]),
 ('pr','PageRank boost','Multiply by 1 + beta * PRnorm',[src('ranking/decorator/PageRankBoostScorer.java',95,109),src('ranking/ScorerFactory.java',99,104)]),
 ('title','Title match boost','Multiply by 1 + gamma * match',[src('ranking/decorator/TitleBoostScorer.java',68,89),src('ranking/ScorerFactory.java',105,107)]),
 ('recent','Crawl recency boost','Multiply by 1 + delta * timeNorm',[src('ranking/decorator/RecencyBoostScorer.java',65,87),src('ranking/ScorerFactory.java',108,111)]),
 ('heap','Select top K','MinHeap; K = page * size',[src('ranking/ResultRanker.java',99,112),src('service/SearchEngineFacade.java',293,296)]),
 ('snippet','Build top-K snippets','Decompress bodies after selection',[src('ranking/ResultRanker.java',114,129)]),
 ('page','Slice requested page','Return score + PageRank metadata',[src('service/SearchEngineFacade.java',298,313)]),
 ],[edge('input','prepare'),edge('prepare','base'),edge('base','pr','if enabled; else identity'),edge('pr','title','if enabled; else identity'),edge('title','recent','if enabled; else identity'),edge('recent','heap','all scored candidates'),edge('heap','snippet'),edge('snippet','page')],
 [card('Score contract','Final = base * (1 + beta * PRnorm) * (1 + gamma * titleMatch) * (1 + delta * crawlRecency).','Disabled or unavailable boosts contribute identity factors. Zero base relevance remains zero.','Defaults: beta=0.30, gamma=0.10, delta=0.20. BM25 is selected through APP_RANKING_SCORER.'),card('Precomputed evidence','PageRank is computed when the index refreshes, using the corpus outlink graph and a sparse matrix; it is not recomputed per search.','PRnorm uses a log ratio over corpus PageRank values. Crawl recency scales crawledAt within the corpus timestamp range, not article publication time.',dot='emerald'),card('Selection cost','The ranker scores all resolved candidates, then uses MinHeap.topK. Selection costs O(C log K).','Snippets are built for the retained top K before the facade slices the requested page.','The PageRank field returned by the API is reporting metadata; the decorator already includes its ranking effect.',dot='violet')])

parts=[node('client','Desktop UI','React search client',client,'frontend'),node('controller','REST API','SearchController',api[:1]),node('facade','Facade','Cache + orchestration',fac),node('retrieval','Retrieval','Parser + resolver',parser[:1]+resolve),node('ranker','Ranker','Scoring + top K',rank),node('index','Index','In-memory postings',idx,'database')]
msgs=[]
def msg(a,b,label,variant='default',note=None):
    m=dict(id='m'+str(len(msgs)+1),**{'from':a,'to':b},y=160+len(msgs)*40,label=label,variant=variant)
    if note:m['note']=note
    msgs.append(m)
msg('client','controller','GET /api/search?q&page&size','emphasis')
msg('controller','facade','search(q, safePage, safeSize)')
msg('facade','controller','[cache hit] cached response','return')
msg('controller','client','[cache hit] 200 JSON; end','return')
msg('facade','retrieval','[cache miss] parse + resolve','emphasis')
msg('retrieval','index','AST evaluation + candidate filters')
msg('index','retrieval','Candidate docIds; retry if eligible','return')
msg('retrieval','facade','Candidates + original TF + droppedTerms','return')
msg('facade','ranker','rank(..., K = page * size)','emphasis')
msg('ranker','index','Read TF, lengths, metadata; score all')
msg('index','ranker','Index statistics + document metadata','return')
msg('ranker','index','After heap selection: read top-K bodies')
msg('index','ranker','Decompressed body text','return')
msg('ranker','facade','Ranked top K + snippets','return')
msg('facade','controller','Slice page; cache; learn if candidates','return')
msg('controller','client','200 JSON: results + droppedTerms','return')
seq=dict(schema_version=1,diagram_type='sequence',meta=meta('Search Request Sequence','search-request-sequence'),participants=parts,messages=msgs,
 cards=[card('Conditional execution','The cache-hit return ends the request. Only a cache miss executes the retrieval and ranking messages below it.','Cache lookup and cache write belong to the facade; the LRU cache is an in-process object.'),card('Call ownership','The facade calls the parser and CandidateResolver in sequence; the Retrieval lifeline groups these operations.','Index reads are in-process calls, not database or network requests. Repeated candidate/term reads are summarized.','No elapsed durations are implied by the vertical spacing.',dot='emerald'),card('Response behavior','The controller clamps page to 1..1000 and replaces size outside 1..100 with 20.','The facade slices the ranked list, caches the response, and learns the query only if resolved candidates exist.','The desktop client normalizes returned fields and displays the result list.',dot='violet')])
save('search-request-sequence',seq)
print(OUT)
