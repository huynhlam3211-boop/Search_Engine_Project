import json,re
from pathlib import Path
root=Path.cwd(); lookup={}
for p in (root/'.ua/intermediate').glob('batch-*.json'):
 d=json.loads(p.read_text(encoding='utf-8-sig'))
 for n in d.get('nodes',[]):
  if n['type'] in ['class','function'] and n.get('lineRange'):
   key=n['name']; lookup.setdefault(key,[]).append(n)
for p in root.rglob('*.java'):
 if '.ua' in p.parts:continue
 rel=p.relative_to(root).as_posix();stem=p.stem
 if '/src/test/' in rel:lookup.setdefault('test:'+stem,[]).append({'filePath':rel,'lineRange':[1,1]})
 # source-based class declaration lookup only, if a class isn't in this agent's batches
 if stem not in lookup:
  for i,line in enumerate(p.read_text(encoding='utf8').splitlines(),1):
   if re.search(r'\b(?:class|interface|record|enum)\s+'+re.escape(stem)+r'\b',line) and not line.strip().startswith(('*','//')):
    lookup[stem]=[{'filePath':rel,'lineRange':[i,i]}];break
p=root/'.ua/learning/02-indexing-query-and-ranking.md';s=p.read_text(encoding='utf-8-sig');unresolved=[]
def sub(m):
 key=m.group(1);ns=lookup.get(key,[])
 if not ns:
  # other agents may label function nodes just by method, so locate explicit owner ID
  for bp in (root/'.ua/intermediate').glob('batch-*.json'):
   for n in json.loads(bp.read_text(encoding='utf-8-sig')).get('nodes',[]):
    if n['type']=='function' and n.get('lineRange') and n['id'].split(':')[-1].split('@')[0]==key:ns.append(n)
 if not ns:unresolved.append(key);return m.group(0)
 n=max(ns,key=lambda n:n['lineRange'][1]-n['lineRange'][0]);target=(root/n['filePath']).as_posix()+':'+str(n['lineRange'][0]);label=key.removeprefix('test:');return f'[{label}](<{target}>)'
s=re.sub(r'\[\[([^]]+)\]\]',sub,s);p.write_text(s,encoding='utf8')
print('unresolved',unresolved,'words',len(s.split()))

