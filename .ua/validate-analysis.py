"""Validate generated analysis artifacts without changing application files."""
from pathlib import Path
import json
import hashlib
import re
import collections
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
UA = ROOT / '.ua'
GRAPH = UA / 'knowledge-graph.json'
if not GRAPH.exists():
    GRAPH = UA / 'intermediate/assembled-graph.json'
g = json.loads(GRAPH.read_text(encoding='utf-8-sig'))
scan = json.loads((UA/'intermediate/scan-result.json').read_text(encoding='utf-8-sig'))
issues, warnings = [], []
nodes = {n['id']: n for n in g['nodes']}
filetypes = {'file','config','document','service','pipeline','resource','table','schema','endpoint'}
files = {n['filePath']: n for n in g['nodes'] if n['type'] in filetypes and 'filePath' in n}
if len(nodes) != len(g['nodes']):
    issues.append('Duplicate node IDs')
for n in g['nodes']:
    for field in ['id','type','name','summary','tags']:
        if not n.get(field): issues.append(f"Missing {field}: {n.get('id')}")
    path = n.get('filePath')
    if path and not (ROOT/path).is_file(): issues.append(f'Missing source: {path}')
    if path and n.get('lineRange'):
        lines = (ROOT/path).read_text(encoding='utf-8-sig',errors='replace').splitlines()
        a,b = n['lineRange']
        if not 1 <= a <= b <= len(lines): issues.append(f"Invalid source range: {n['id']}: {a}-{b}/{len(lines)}")
for e in g['edges']:
    if e['source'] not in nodes or e['target'] not in nodes: issues.append(f'Dangling edge: {e}')
inventory = {f['path'] for f in scan['files']}
for path in sorted(inventory-set(files)): warnings.append(f'Inventory file without file-level node: {path}')
imports = {(e['source'],e['target']) for e in g['edges'] if e['type']=='imports'}
for src, targets in scan.get('importMap',{}).items():
    for dst in targets:
        if src in files and dst in files and (files[src]['id'],files[dst]['id']) not in imports:
            issues.append(f'Missing import edge: {src} -> {dst}')
assigned = collections.Counter(i for layer in g.get('layers',[]) for i in layer['nodeIds'])
for node in files.values():
    if assigned[node['id']] != 1: issues.append(f"File not assigned exactly once: {node['id']}")
for layer in g.get('layers',[]):
    for i in layer['nodeIds']:
        if i not in nodes: issues.append(f'Missing layer reference {i}')
for step in g.get('tour',[]):
    for i in step['nodeIds']:
        if i not in nodes: issues.append(f'Missing tour reference {i}')
lessons_path = UA/'code-lessons.json'
if lessons_path.exists():
    lessons = json.loads(lessons_path.read_text(encoding='utf-8-sig'))
    for path, entry in lessons['files'].items():
        if path not in files: issues.append(f'Orphan lesson: {path}'); continue
        lines = (ROOT/path).read_text(encoding='utf-8-sig',errors='replace').splitlines()
        last=0
        for section in entry['sections']:
            a,b=section['lineRange']
            if not last < a <= b <= len(lines): issues.append(f'Invalid/overlapping lesson range: {path} {a}-{b}')
            last=b
baseline_path=UA/'intermediate/source-baseline-hashes.json'
if not baseline_path.exists(): baseline_path=UA/'audit/source-baseline-hashes.json'
baseline=json.loads(baseline_path.read_text(encoding='utf-8-sig'))
changed=[]
for path, old in baseline.items():
    p=ROOT/path
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest().upper()!=old.upper(): changed.append(path)
if changed: issues.append(f'Application/source baseline changed: {changed}')
source_links=0
for guide in (UA/'learning').glob('*.md'):
    content=guide.read_text(encoding='utf-8')
    for url in re.findall(r'\]\(<?([^\n\)]+?)>?\)',content):
        if url.startswith(('http:', 'https:', '#', 'codex:')): continue
        url=url.strip('<>')
        match=re.match(r'^(.*):(\d+)$',url)
        line=int(match[2]) if match else None
        p=Path(match[1] if match else url)
        if not p.is_absolute(): p=guide.parent/p
        if not p.is_file(): issues.append(f'Broken guide link in {guide.name}: {url}')
        elif line:
            source_links+=1
            if line>len(p.read_text(encoding='utf-8-sig',errors='replace').splitlines()): issues.append(f'Guide line exceeds source: {url}')
backend_tests={'tests':0,'failures':0,'errors':0,'skipped':0,'suites':[]}
selected={'InvertedIndexTest','PostingCursorTest','CompressedPostingsTest','PostingListMergerTest','QueryParserTest','CandidateResolverTest','QueryAstTest','TfIdfScorerTest','BM25ScorerTest','PageRankServiceTest','ResultRankerTest','ScorerDecoratorTest','UrlFrontierTest','InProcessCrawlEventBusTest','HeapifyAndFreezeTest'}
for path in (ROOT/'backend/target/surefire-reports').glob('TEST-*.xml'):
    x=ET.parse(path).getroot()
    if x.attrib.get('name','').split('.')[-1] not in selected: continue
    backend_tests['suites'].append(x.attrib.get('name'))
    for k in ('tests','failures','errors','skipped'): backend_tests[k]+=int(x.attrib.get(k,0))
front_path=UA/'intermediate/frontend-test-results.json'
if not front_path.exists(): front_path=UA/'audit/frontend-test-results.json'
front=json.loads(front_path.read_text(encoding='utf-8-sig'))
report={'issues':issues,'warnings':warnings,'stats':{'inventoryFiles':len(inventory),'representedFiles':len(files),'nodes':len(nodes),'edges':len(g['edges']),'nodeTypes':dict(collections.Counter(n['type'] for n in g['nodes'])),'edgeTypes':dict(collections.Counter(e['type'] for e in g['edges'])),'layers':len(g.get('layers',[])),'tourSteps':len(g.get('tour',[])),'sourceLinksChecked':source_links,'baselineFilesUnchanged':len(baseline)-len(changed)},'backendTests':backend_tests,'frontendTests':{k:front[k] for k in ['numTotalTests','numPassedTests','numFailedTests','numPendingTests','success']}}
(UA/'validation-report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
raise SystemExit(bool(issues))
