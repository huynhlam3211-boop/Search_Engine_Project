"""Normalize current-run lessons, validate their anchors, then publish artifacts."""
from pathlib import Path
import json,datetime,collections
ROOT=Path(__file__).resolve().parent.parent
UA=ROOT/'.ua'; I=UA/'intermediate'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
g=read(I/'assembled-graph.json')
types={'file','config','document','service','pipeline','resource','table','schema','endpoint'}
files={n['filePath']:n for n in g['nodes'] if n['type'] in types}
tour=read(I/'tour.normalized.json');orders={s['order'] for s in tour}
expected={x['filePath'] for batch in read(I/'lesson-batches.json')['batches'] for x in batch['files']}
lessons={};warnings=[]
for path in sorted(I.glob('code-lessons.detailed.*.json')):
    doc=read(path);raw=doc.get('files',doc)
    for fp,entry in raw.items():
        if fp not in files:warnings.append('Unknown lesson file dropped: '+fp);continue
        if fp in lessons:warnings.append('Duplicate lesson retained first: '+fp);continue
        sections=[];last=0
        count=len((ROOT/fp).read_text(encoding='utf-8-sig').splitlines())
        for s in entry.get('sections',[])[:10]:
            a,b=s['lineRange']
            assert isinstance(a,int) and isinstance(b,int) and 1<=a<=b<=count,(fp,s)
            assert a>last,('Overlapping lessons',fp,s)
            last=b
            if s.get('tourOrder') not in orders:s.pop('tourOrder',None)
            sections.append(s)
        lessons[fp]={'overview':entry.get('overview') or files[fp]['summary'],'sections':sections}
assert expected<=lessons.keys(),sorted(expected-lessons.keys())
for fp,n in files.items():lessons.setdefault(fp,{'overview':n['summary'],'sections':[]})
doc={'version':1,'generatedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':lessons}
write(I/'code-lessons.normalized.json',doc)
# Publish the graph before the lesson document it describes.
write(UA/'knowledge-graph.json',g)
(I/'code-lessons.normalized.json').replace(UA/'code-lessons.json')
assert (UA/'fingerprints.json').is_file(),'Fingerprints must succeed before metadata'
write(UA/'meta.json',{'lastAnalyzedAt':g['project']['analyzedAt'],'gitCommitHash':g['project']['gitCommitHash'],'version':'1.0.0','analyzedFiles':len(files)})
write(UA/'lesson-publication-report.json',{'detailedFiles':len(expected),'overviewOnlyFiles':len(files)-len(expected),'warnings':warnings})
print(json.dumps({'publishedFiles':len(files),'detailedLessons':len(expected),'overviewOnly':len(files)-len(expected),'warnings':warnings}))
