import pathlib,json,collections,re
U=pathlib.Path(__file__).resolve().parents[1]
input=json.loads((U/'tmp/ua-arch-input.json').read_text(encoding='utf-8-sig'))
structure=json.loads((U/'intermediate/architecture-structural-report.json').read_text(encoding='utf-8'))
assert structure['scriptCompleted']
definitions=[
('backend-api','Backend API and Coordination','Spring Boot entry, REST controllers, facade, dependency wiring, indexing orchestration, suggestions, and background crawl-job lifecycle in one backend process.'),
('crawling','Crawling and Event Processing','URL downloading, filtering, deduplication, host-aware frontier scheduling, synchronous event dispatch, image collection, and crawl persistence.'),
('indexing','Indexing and Vietnamese Text','Search-index construction primitives, compressed postings and text, codecs, dictionary resources, segmentation, and tokenizer contracts.'),
('query-ranking','Query Evaluation and Ranking','Boolean and phrase AST parsing/evaluation, posting-list operations, candidate filtering, relevance scorers, PageRank, decorators, and result selection.'),
('foundations','Data Structures and Models','Hand-written reusable collections, corpus/document/result models, JSON document-store abstraction, and corpus analytics snapshots.'),
('electron','Electron Main and Bridge','Desktop process startup, native windows/tabs/downloads, IPC handlers, URL policy, preload API exposure, and bridge type declarations.'),
('renderer','React Browser Interface','Renderer components, Zustand state, navigation/search/feed clients, browser utilities, styles, and frontend-owned data structures.'),
('tests','Regression Tests and Fixtures','Backend and frontend regression suites and their test fixtures; tests describe checked behavior rather than runtime deployment boundaries.'),
('operations','Build and Runtime Configuration','Maven, TypeScript/Electron packaging, Docker/Compose deployment, launch and inspection scripts, runtime properties, and project tooling configuration.'),
('learning-reference','Documentation and Evaluation Tools','README and learning documents, historical generated architecture artifacts, report sources, offline evaluation programs, dictionary-generation tooling, and related reference material.')]
layers={k:dict(id='layer:'+k,name=n,description=d,nodeIds=[]) for k,n,d in definitions}
def assign(n):
 p=n['filePath']
 if '/src/test/' in p or re.search(r'\.test\.|\.spec\.',p):return 'tests'
 if p.startswith(('.archify/','docs/')) or p.endswith('README.md') or p=='.github/pull_request_template.md':return 'learning-reference'
 if '/eval/' in p or p.startswith('backend/tools/'):return 'learning-reference'
 if p.startswith('backend/src/main/java/com/vnsearch/'):
  s=p.removeprefix('backend/src/main/java/com/vnsearch/')
  if s.startswith('crawler/'):return 'crawling'
  if s.startswith('index/'):return 'indexing'
  if s.startswith(('query/','ranking/')):return 'query-ranking'
  if s.startswith(('datastructure/','model/','storage/','analytics/')):return 'foundations'
  return 'backend-api'
 if p.startswith('backend/src/main/resources/vietnamese-'):return 'indexing'
 if p.startswith(('desktop-app/src/main/','desktop-app/src/preload/')):return 'electron'
 if p.startswith('desktop-app/src/renderer/'):return 'renderer'
 return 'operations'
for n in input['fileNodes']:layers[assign(n)]['nodeIds'].append(n['id'])
out=list(layers.values());seen=[i for l in out for i in l['nodeIds']]
assert len(seen)==len(set(seen))==structure['fileStats']['totalFileNodes']
assert set(seen)==set(n['id'] for n in input['fileNodes'])
assert all(l['nodeIds'] for l in out)
(U/'intermediate/layers.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
node={n['id']:n for n in input['fileNodes']}
def container(layer,identifier):
 p=node[identifier]['filePath']
 if layer=='backend-api':
  if '/controller/' in p:return 'REST endpoints'
  if '/config/' in p or p.endswith(('Application.java','EngineBeansConfig.java')):return 'Backend startup'
  if p.endswith(('CrawlJobManager.java','CrawlStatus.java')):return 'Crawl job lifecycle'
  return 'Search coordination'
 if layer=='crawling':
  if '/frontier/' in p:return 'Host scheduling'
  if '/bus/' in p:return 'Crawl event contracts'
  if '/modular/' in p:return 'Page event consumers'
  if any(k in p for k in ['Listener','Runner','CrawlConfig']):return 'Session lifecycle'
  if any(k in p for k in ['Storage','SeenFilter']):return 'Deduplication and persistence'
  return 'Page download pipeline'
 if layer=='indexing':
  if '/resources/' in p:return 'Vietnamese language resources'
  if any(k in p for k in ['Tokenizer','Segmenter']):return 'Tokenization and segmentation'
  if any(k in p for k in ['Post','VByte','Compressed']):return 'Compressed index storage'
  return 'Index contracts'
 if layer=='query-ranking':
  if '/ast/' in p:return 'Boolean query tree'
  if '/filter/' in p or '/query/' in p:return 'Candidate processing'
  if '/decorator/' in p:return 'Ranking signals'
  return 'Scoring and selection'
 if layer=='foundations':
  if '/datastructure/' in p:return 'Reusable collections'
  if '/analytics/' in p:return 'Corpus measurements'
  return 'Documents and persistence'
 if layer=='electron':
  if '/preload/' in p:return 'Renderer API bridge'
  if any(k in p for k in ['urlPolicy','ipcHandler','windowControls']):return 'IPC and window controls'
  return 'Native browser lifecycle'
 if layer=='renderer':
  if '/store/' in p:return 'Browser state'
  if '/lib/' in p:return 'Clients and algorithms'
  if '/components/' in p:
   if any(k in p for k in ['Search','ImageResult','NewTab','Autocomplete']):return 'Search experience'
   return 'Browser controls'
  return 'Renderer startup'
 if layer=='tests':
  if p.startswith('desktop-app/'):return 'Frontend regression tests'
  if '/crawler/' in p:return 'Crawler regression tests'
  if '/index/' in p or '/datastructure/' in p:return 'Index and collection tests'
  if '/query/' in p or '/ranking/' in p or '/eval/' in p:return 'Retrieval quality tests'
  return 'API and corpus tests'
 if layer=='operations':
  if p.startswith('desktop-app/'):return 'Desktop build settings'
  if p.startswith('backend/'):return 'Java build settings'
  if p.endswith(('.bat','.ps1')):return 'Local operations'
  return 'Project deployment'
 if layer=='learning-reference':
  if p.startswith('.archify/'):return 'Historical architecture artifacts'
  if p.startswith('docs/report/'):return 'Written report sources'
  if '/eval/' in p:return 'Offline evaluation tools'
  return 'Guides and resources'
labels=[]
for key,l in layers.items():
 groups=collections.defaultdict(list)
 if len(l['nodeIds'])>=8:
  for i in l['nodeIds']:groups[container(key,i)].append(i)
 good=[dict(name=name,nodeIds=ids) for name,ids in groups.items() if len(ids)>=2]
 assert len(good)<=8
 labels.append(dict(layerId=l['id'],labels=good))
(U/'intermediate/container-labels.json').write_text(json.dumps(labels,ensure_ascii=False,indent=2),encoding='utf-8')
summary={'layers':[{'name':l['name'],'files':len(l['nodeIds'])} for l in out],'containers':sum(len(x['labels']) for x in labels),'notes':['Layers are responsibility groupings inside a Spring Boot monolith plus a separate Electron process, not independently deployed services.','There are no static source imports crossing backend and desktop-app; HTTP and IPC integration requires behavioral edges and the source-backed execution guide.','Historical .archify and report sources are isolated from current implementation layers.','All 328 inventory-level nodes assigned exactly once.']}
(U/'intermediate/architecture-summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
