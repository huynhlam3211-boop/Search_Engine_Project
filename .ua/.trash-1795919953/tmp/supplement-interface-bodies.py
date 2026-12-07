import json
from pathlib import Path
base='backend/src/main/java/com/vnsearch/'
for b,rel,owner,name,a,z,summary in [(4,'index/PostingCursor.java','PostingCursor','of',69,71,'Constructs an ArrayPostingCursor over an existing sorted posting list.'),(6,'ranking/RelevanceScorer.java','RelevanceScorer','prepare',85,87,'Default adapter captures a query/index and delegates each document to the direct score method.'),(6,'query/filter/CandidateFilter.java','CandidateFilter','isApplicable',47,49,'Default applicability allows the candidate filter to run.'),(7,'storage/DocumentStore.java','DocumentStore','close',40,42,'Default no-op close hook for a document source without held resources.')]:
 p=next(Path('.ua/intermediate').glob(f'batch-{b}-part-*.json'));d=json.loads(p.read_text());path=base+rel;mid=f'function:{path}:{owner}.{name}'
 d['nodes'].append({'id':mid,'type':'function','name':owner+'.'+name,'filePath':path,'lineRange':[a,z],'summary':summary,'tags':['method','interface','java'],'complexity':'simple'})
 for src in ['file:'+path,f'class:{path}:{owner}']:d['edges'].append({'source':src,'target':mid,'type':'contains','direction':'forward','weight':1})
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
