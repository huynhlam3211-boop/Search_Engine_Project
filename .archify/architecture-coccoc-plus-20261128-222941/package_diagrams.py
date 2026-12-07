"""Package only the current, verified diagram artifacts and editable inputs."""
import hashlib
import json
import zipfile
from pathlib import Path

folder = Path(__file__).resolve().parent
slugs = ['system-architecture', 'crawling', 'indexing', 'query-processing', 'ranking', 'search-request-sequence']
manifest = {'repository': 'https://github.com/KietAnhCS/CocCoc-Plus.git',
            'revision': '38ad80ab5f6199dc5541f589ff06789998da81b2', 'diagrams': []}
receipts = []
for slug in slugs:
    spec = json.loads((folder / (slug + '.json')).read_text(encoding='utf-8'))
    receipt_dir = folder if slug in ('system-architecture', 'search-request-sequence') else folder/'review-3'/slug
    receipt_path = receipt_dir / (slug+'.finalize-summary.json')
    receipt = json.loads(receipt_path.read_text(encoding='utf-8'))
    assert receipt['ok'] and all(v == 'pass' for v in receipt['gates'].values()), slug
    digest = hashlib.sha256((folder/(slug+'.html')).read_bytes()).hexdigest()
    assert digest == receipt['artifact']['sha256'], slug
    assert hashlib.sha256((folder/(slug+'.json')).read_bytes()).hexdigest() == receipt['specification']['sha256'], slug
    elements = spec.get('components', spec.get('nodes', spec.get('participants')))
    manifest['diagrams'].append({'file':slug+'.html', 'title':spec['meta']['title'],
        'sha256':digest, 'verified_source_reference_count':receipt['repositoryReferences']['count'],
        'elements': [{'id':n['id'],'label':n['label'],'sources':n['sources']} for n in elements]})
    receipts.append(receipt_path)

notes = '''CocCoc-Plus - university report and presentation diagrams

Start with system-architecture.html. Open any HTML directly in Chrome or Edge.
Keep the six HTML files in the same folder for diagram-to-diagram navigation.
Each diagram is self-contained; no server or installation is needed to view it.
Internet access is needed only to open the pinned GitHub source links.

VIEWING AND EXPORT
- Click a node to inspect its explanation and source references.
- Overview nodes link to related pipeline diagrams; use Alt-click for their source passport.
- Use the theme toggle for light or dark backgrounds.
- Use the presentation/fullscreen control for a larger presentation view.
- Live/Still toggles animated flow. Motion does not imply measured execution time.
- Export offers full-diagram PNG and SVG for report figures and slides.
- Scroll for the explanatory cards, including branch conditions and limitations.

FILES AND FIGURE CAPTIONS
1. system-architecture.html
   Electron/React text-search client, Spring Boot search modules, in-memory index,
   corpus/index files, and the crawler's connection to public websites.
2. crawling.html
   Seed scheduling, robots/download checks, language and content acceptance,
   synchronous PageEvent handlers, URL discovery feedback, and corpus persistence.
3. indexing.html
   Corpus loading, dense document IDs, shared Vietnamese tokenization, positional
   inverted postings, compressed persistence, and derived-state refresh.
4. query-processing.html
   Request validation and caching, Boolean/phrase parsing, candidate filtering,
   conditional term relaxation, ranking, pagination, and cached response creation.
5. ranking.html
   Configurable TF-IDF/BM25 relevance, multiplicative PageRank/title/crawl-recency
   boosts, heap-based top-K selection, deferred snippet creation, and page slicing.
6. search-request-sequence.html
   Logical in-process call sequence for cache-hit and cache-miss text searches,
   including index reads, ranking, body decompression, and JSON response delivery.

SOURCE BASELINE AND SCOPE
Repository: https://github.com/KietAnhCS/CocCoc-Plus.git
Commit: 38ad80ab5f6199dc5541f589ff06789998da81b2
Evidence: inspected Java/TypeScript implementation and deployment configuration.
The current deployment is a monolith and a local crawler event bus. Historical
comments describing Kafka or multiple backend services do not establish deployed services.
The CLI crawl writes corpus files; a running backend needs a reload/reindex to consume changes.
The diagrams explain text search; image/feed/suggestion capabilities are summarized where relevant.
No execution time, latency or throughput has been measured for these diagrams.
The 10,000-candidate cap can exclude globally higher-scoring documents before ranking.
Recency means crawl timestamp, not article publication date.

Initial uncommitted files excluded from source evidence:
- desktop-app/package-lock.json
- docs/HUONG_DAN_PIPELINE_TIM_KIEM.md

The specifications/ folder contains editable Archify JSON candidates.
source-evidence.json maps every semantic element to inspected pinned source ranges.
verification/ contains the final automated validation receipts for these exact HTML bytes.
'''
(folder/'README.txt').write_text(notes,encoding='utf-8')
(folder/'source-evidence.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
archive=folder/'coccoc-plus-diagrams.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for slug in slugs:
        z.write(folder/(slug+'.html'),slug+'.html')
        z.write(folder/(slug+'.json'),'specifications/'+slug+'.json')
    for r in receipts:
        z.write(r,'verification/'+r.name)
    for name in ['README.txt','source-evidence.json']:
        z.write(folder/name,name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
print(json.dumps({'archive':str(archive),'diagrams':len(slugs),'verified_source_references':sum(d['verified_source_reference_count'] for d in manifest['diagrams']),'bytes':archive.stat().st_size}))
