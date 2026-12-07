"""Apply source-reviewed graph corrections and stage published learning assets."""
from pathlib import Path
import collections
import datetime
import json
import re

ROOT=Path(__file__).resolve().parent.parent
UA=ROOT/'.ua'
INTER=UA/'intermediate'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def write(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
g=read(INTER/'assembled-graph.json')
for n in g['nodes']:
    if n['name']=='DownloadManager.constructor':
        n['summary']='Retains the trusted chrome web contents used to publish download updates.'
    elif n['name']=='TabManager.constructor':
        n['summary']='Creates the trusted browser-chrome view, loads its renderer, registers lifecycle listeners, and creates the initial home tab.'
rewrites={}
remove=set()
for name in ['crawler-review-patches.json','search-review-patches.json','review-patches.json']:
    p=INTER/name
    if not p.exists(): continue
    patch=read(p)
    for x in patch.get('removeNodes',[]): remove.add(x['id'] if isinstance(x,dict) else x)
    remove.update(patch.get('removeNodeIds',[]))
    raw=patch.get('rewriteReferences',{})
    if isinstance(raw,dict): rewrites.update(raw)
    else:
        for x in raw: rewrites[x.get('oldId',x.get('from'))]=x.get('newId',x.get('to'))
    for x in patch.get('renameNodes',[]):
        rewrites[x['oldId']]=x['newId']
        for n in g['nodes']:
            if n['id']==x['oldId']:
                oldname=n['name']; n['id']=x['newId'];n['name']=x['newName']
                n['summary']=n['summary'].replace(oldname,x['newName'])
def resolve(i):
    visited=set()
    while i in rewrites and i not in visited:
        visited.add(i);i=rewrites[i]
    return i
g['nodes']=[n for n in g['nodes'] if n['id'] not in remove]
# Explicit compact record constructors have bodies in source; they are not
# compiler-generated accessors or the record's type header.
compact=[
 ('crawler/bus/ImageFound.java','ImageFound',57,65,'Validates page/image URLs and replaces a null alt-text value with an empty string.'),
 ('crawler/frontier/CrawlTask.java','CrawlTask',23,33,'Validates nonblank URL/host and nonnegative crawl depth.'),
 ('crawler/bus/DiscoveredUrl.java','DiscoveredUrl',75,85,'Validates discovered URL, host, and nonnegative depth.'),
 ('crawler/bus/OutlinksExtracted.java','OutlinksExtracted',58,63,'Validates source URL and normalizes/copies the outgoing-link list.'),
 ('crawler/bus/PageEvent.java','PageEvent',117,127,'Validates page URL, host, and nonnegative depth for the page event.'),
 ('index/Posting.java','Posting',48,52,'Replaces a null occurrence-position array with the shared empty array.')]
known={n['id'] for n in g['nodes']}
for suffix,name,a,b,summary in compact:
    path='backend/src/main/java/com/vnsearch/'+suffix
    nid=f'function:{path}:{name}.{name}'
    if nid not in known:
        lines=(ROOT/path).read_text(encoding='utf-8').splitlines()
        assert lines[a-1].strip()==f'public {name} {{'
        g['nodes'].append({'id':nid,'type':'function','name':name+'.'+name,'filePath':path,'lineRange':[a,b],'summary':summary,'tags':['constructor','java','source-verified'],'complexity':'simple'})
        known.add(nid)
        for parent in [f'file:{path}',f'class:{path}:{name}']:
            if parent in known:
                g['edges'].append({'source':parent,'target':nid,'type':'contains','direction':'forward','weight':1.0})
ids={n['id'] for n in g['nodes']}
dedup={}
for e in g['edges']:
    e['source']=resolve(e['source']);e['target']=resolve(e['target'])
    if e['source'] not in ids or e['target'] not in ids: continue
    if e['type']=='contains' and e['source']==e['target']: continue
    dedup[(e['source'],e['target'],e['type'])]=e
g['edges']=list(dedup.values())
scan=read(INTER/'scan-result.json')
g.update(version='1.0.0',kind='codebase',project={
    'name':'CocCoc-Plus','languages':scan['languages'],'frameworks':scan['frameworks'],
    'description':'Vietnamese search engine: concurrent crawler, positional inverted index, query AST, TF-IDF/BM25 ranking, and Electron/React browser.',
    'analyzedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'gitCommitHash':'38ad80ab5f6199dc5541f589ff06789998da81b2'})
layerspath=INTER/'layers.json'
if layerspath.exists():
    layers=read(layerspath)
    if isinstance(layers,dict): layers=layers['layers']
    labels=read(INTER/'container-labels.json') if (INTER/'container-labels.json').exists() else []
    if isinstance(labels,dict): labels=labels.get('layers',labels.get('containerLabels',[]))
    for l in layers:
        l['nodeIds']=[i for i in l['nodeIds'] if i in ids]
        for entry in labels:
            if entry.get('layerId')==l['id']:
                l['containerLabels']=[{'name':x['name'],'nodeIds':[i for i in x['nodeIds'] if i in ids]} for x in entry['labels'] if x.get('name') and len([i for i in x['nodeIds'] if i in ids])>=2]
    g['layers']=layers
if (INTER/'tour.normalized.json').exists():
    tour=read(INTER/'tour.normalized.json')
    g['tour']=tour.get('tour',[]) if isinstance(tour,dict) else tour
write(INTER/'assembled-graph.json',g)

# Reference catalog: all real graph declarations grouped by source file.
byfile=collections.defaultdict(list)
for n in g['nodes']:
    if n['type'] in ('class','function'): byfile[n['filePath']].append(n)
text=['# Source symbol catalog','','All named declarations represented in the reviewed graph, with actual source ranges. Interface contracts are declarations; callbacks retain lexical scope. Generated record accessors are not invented as methods. Calls are available in the graph and are selective static relationships.','']
for path, ns in sorted(byfile.items()):
    text += ['## '+path,'','| Kind | Declaration | Lines | Responsibility |','|---|---|---|---|']
    for n in sorted(ns,key=lambda x:(x.get('lineRange',[0])[0],x['name'])):
        a,b=n.get('lineRange',[1,1]);link=(ROOT/path).as_posix()+':'+str(a)
        summary=n['summary'].replace('|','\\|').replace('\n',' ')
        text.append(f"| {n['type']} | [{n['name']}](<{link}>) | {a}–{b} | {summary} |")
    text.append('')
(UA/'learning/symbol-catalog.md').write_text('\n'.join(text),encoding='utf-8')

# Normalize local document links to absolute links supported by the desktop app.
for p in (UA/'learning').glob('*.md'):
    s=p.read_text(encoding='utf-8')
    def link(m):
        label,url=m.group(1),m.group(2).strip('<>')
        if re.match(r'^(?:[A-Za-z]:/|https?:|codex:|#)',url): return m.group(0)
        if (p.parent/url).is_file(): return f'[{label}](<{(p.parent/url).resolve().as_posix()}>)'
        return m.group(0)
    p.write_text(re.sub(r'\[([^\]\n]+)\]\((<?[^\)\n]+>?)\)',link,s),encoding='utf-8')
print(json.dumps({'nodes':len(g['nodes']),'edges':len(g['edges']),'reviewedRemovals':len(remove),'referenceRewrites':len(rewrites),'catalogFiles':len(byfile)}))
