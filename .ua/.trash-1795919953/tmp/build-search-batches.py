import json,re,collections
from pathlib import Path
root=Path.cwd(); batches=json.loads((root/'.ua/intermediate/batches.json').read_text(encoding='utf-8-sig'))['batches']
indices=[4,5,6,7,19,20]
file_summary={
'HealthController':'Reports readiness from the number of indexed documents through the search facade.',
'SearchController':'Validates search pagination and delegates the REST search endpoint to SearchEngineFacade.',
'SuggestController':'Normalizes suggestion inputs and delegates prefix completion to the search facade.',
'Trie':'Stores character prefixes and word frequencies, protects access with a read/write lock, and ranks matching completions with MinHeap.',
'EvaluationHarness':'Runs the same query parser, candidate resolver, and result ranker used by the service for evaluation experiments.',
'MemoryBreakdown':'Measures retained JVM memory across index construction and compressed representations in a standalone diagnostic runner.',
'IndexPersistence':'Serializes versioned index data with Jackson and validates format and tokenizer identity when loading.',
'PostingCursor':'Defines traversal, current posting access, and forward skip operations for sorted posting lists.',
'SearchIndex':'Defines retrieval and corpus-statistics contracts shared by query processing and scoring.',
'Tokenizer':'Defines the shared text-to-token contract used by document indexing and query parsing.',
'VietnameseTokenizer':'Normalizes Vietnamese text, performs maximum-weight dictionary segmentation, removes single-syllable stopwords, and emits accented/accentless token forms.',
'SearchResponse':'Carries query, pagination, timing, result records, and dropped-term metadata to REST clients.',
'CandidateResolver':'Evaluates a parsed query AST, applies domain and candidate-count filters, and retries empty implicit-AND queries by dropping terms.',
'PostingListMerger':'Implements sorted-list intersection/union, galloping cursor alternatives, and positional phrase validation.',
'QueryParser':'Extracts quoted phrases, uppercase OR groups, exclusions and site constraints, tokenizes components, and builds a composite AST.',
'AndNode':'Evaluates positive AST children shortest-first using sorted-list intersections, then subtracts NOT clauses.',
'NotNode':'Subtracts its inner query from an existing sorted candidate list; independent evaluation is rejected.',
'OrNode':'Evaluates child queries and merges their sorted document-ID results into a deduplicated union.',
'ContentParser':'Extracts document title, description, body text, and declared language from downloaded jsoup HTML.',
'ContentStorage':'Stores crawled documents by URL, attaches extracted outlinks, and saves or reloads the JSON corpus.',
'LanguageFilter':'Accepts supported Vietnamese/English content using declared-language and text evidence while recording language counts.',
'SparseMatrix':'Builds sparse rows in adjacency-list form, freezes them to CSR primitive arrays, and multiplies vectors for PageRank.',
'SyllableTrie':'Interns syllables and stores trie transitions in primitive arrays and an open-addressed long-key hash table for segmentation.',
'EvaluationRunner':'Compares relevance configurations on known-item queries, reports metrics and paired significance tests, and renders evaluation reports.',
'KnownItemQueryGenerator':'Generates title-derived known-item queries and selects distinctive terms using document-frequency information.',
'PoolBuilder':'Builds document pools from ranked results and loads externally judged relevance labels for evaluation.',
'QrelsEvaluationRunner':'Runs pooled relevance evaluation configurations against a built index and graded qrels.',
'TokenizerBenchmark':'Compares dynamic-programming segmentation against a local greedy baseline, including boundary differences and timing.',
'InvertedIndex':'Maintains term-to-posting maps, positional arrays, document metadata/lengths, compressed bodies, and versioned persistence data.',
'MaxWeightSegmenter':'Finds maximum-score segmentation with dynamic programming over syllable positions and dictionary-trie transitions.',
'Posting':'Represents one term/document pair with frequency and primitive occurrence-position array; equality compares array contents.',
'VietnameseWordDictionary':'Loads weighted dictionary entries and curated compounds into a shared syllable trie using configurable frequency/length weights.',
'WebDocument':'Represents crawled page metadata, body text, outlinks and crawl timestamp, and can copy metadata without body text.',
'DomainFilter':'Filters retrieved document IDs by exact host or subdomain against the parsed site constraint.',
'BM25Scorer':'Prepares per-query IDF values and applies BM25 frequency saturation and document-length normalization.',
'PageRankService':'Builds a sparse incoming-link matrix and computes damped PageRank with dangling-node redistribution and convergence checks.',
'PhraseNode':'Retrieves documents containing all phrase terms through an AND node, then validates consecutive token positions.',
'QueryNode':'Defines AST evaluation, cardinality estimation, and diagnostic descriptions for query composites.',
'TermNode':'Materializes document IDs from a single term posting list and estimates count from document frequency.',
'CandidateFilter':'Defines applicability and post-retrieval filtering using index and parsed-query context.',
'MaxCandidatesFilter':'Caps candidate lists by retaining the first document IDs, trading ranking completeness for bounded scoring work.',
'QuerySyllables':'Builds exact and accent-insensitive query syllable sets for title matching and snippet highlighting.',
'RelevanceScorer':'Defines direct and prepared document-scoring strategies, with a nested functional interface for query-bound scoring.',
'ResultRanker':'Prepares the scorer once, scores all candidates, selects top-N with MinHeap, and decompresses only selected bodies for snippets.',
'ScorerFactory':'Selects TF-IDF or BM25 from configuration and wraps the base strategy with PageRank, title and crawl-recency decorators.',
'PageRankBoostScorer':'Multiplies an inner relevance score by a bounded log-normalized PageRank boost.',
'RecencyBoostScorer':'Multiplies an inner score by normalized crawl-time recency derived from corpus timestamps.',
'TitleBoostScorer':'Prepares query syllables once and multiplies inner scores by a clamped title-match ratio boost.',
'IndexBuilder':'Sorts documents, reassigns contiguous IDs, tokenizes large corpora in parallel bounded batches, and inserts documents sequentially.',
'LanguageDetector':'Detects whether text contains Vietnamese-specific letter or diacritic evidence.',
'SearchEngineFacade':'Coordinates startup corpus fallback, index rebuilding, query caching, candidate resolution, ranking and derived-state refresh.',
'SuggestionService':'Builds a frequency-weighted suggestion trie from document titles and learns successful user queries.',
'JsonDocumentStore':'Implements the document-source strategy by reading a configured corpus JSON file.',
'TfIdfScorer':'Computes log-TF/IDF relevance with query vector normalization and an approximate square-root document-length norm.',
'EngineBeansConfig':'Creates shared tokenizer, PageRank and image-store beans for the current Spring application.',
'DocumentStore':'Defines corpus availability, bulk loading and descriptive labels used by the facade fallback chain.',
'DefaultPrioritizer':'Maps crawl tasks to configured priority levels using URL/depth evidence.',
'FrontQueueSelector':'Defines selection of a nonempty priority queue for the crawl frontier.',
'FrontQueues':'Stores per-priority FIFO crawl tasks and delegates nonempty-level selection to a selector strategy.',
'Prioritizer':'Defines the number of priority levels and the priority assigned to a crawl task.',
'StrictPrioritySelector':'Chooses the highest-priority nonempty front queue by scanning priority levels.',
'WeightedRandomSelector':'Chooses nonempty priority queues probabilistically from configured level weights to reduce starvation.',
'EvaluationMetrics':'Computes precision, recall, AP/MAP, graded nDCG, reciprocal rank, success and F1 from ranked results and relevance labels.',
'SignificanceTest':'Computes paired ranking-quality significance with randomization and Student-t calculations plus confidence intervals.',
'ArrayPostingCursor':'Traverses sorted in-memory postings and skips ahead with exponential search followed by binary search.',
'CompressedPostings':'Encodes posting doc IDs and cumulative position offsets with delta/VByte encoding and position segments separately.',
'CompressedText':'Compresses UTF-8 body text and decompresses it on demand for selected result snippets.',
'TermDictionary':'Interns equal term strings in an index-local map to reuse stored vocabulary keys.',
'VByteCodec':'Encodes nonnegative integer deltas with variable bytes and decodes sorted arrays or reset position segments.',
'SnippetBuilder':'Splits body text into words, finds a keyword-dense sliding window, and emits escaped HTML with mark tags.',
'CrawlStatus':'Defines crawl-job lifecycle states and the allowed next-state/terminal checks.'}
method_summary={
'IndexBuilder.build':'Copies and sorts the input, reassigns IDs 0..N-1, and constructs a fresh index using sequential or batched tokenization.',
'IndexBuilder.buildInBatches':'Tokenizes each 512-document batch with parallelStream, preserves encounter order, and inserts its documents sequentially.',
'InvertedIndex.addDocument':'Enforces increasing IDs, compresses body text, records metadata/length, groups occurrence positions per accented/accentless term, and appends one posting per pair.',
'InvertedIndex.indexableText':'Concatenates title, meta-description, and body with spaces to define the exact indexed text.',
'InvertedIndex.getTermFrequency':'Binary-searches a sorted term posting list and returns its stored frequency or zero.',
'InvertedIndex.getPositions':'Binary-searches a posting list and returns its internal read-only occurrence array or the shared empty array.',
'InvertedIndex.exportData':'Builds compressed per-term posting representations and combines them with metadata, body bytes and document lengths for persistence.',
'InvertedIndex.importData':'Decodes every persisted posting list, restores metadata/body maps and recomputes derived token totals and last document ID.',
'InvertedIndex.recomputeDerivedState':'Recomputes totalTokens and maximum existing document ID after persistence import.',
'VietnameseTokenizer.tokenize':'Segments normalized syllables, removes only single-syllable stopwords, and numbers retained tokens while generating accentless aliases.',
'MaxWeightSegmenter.segment':'Relaxes fallback single-syllable and dictionary-trie edges in position order, then reconstructs the globally maximum-score segmentation.',
'MaxWeightSegmenter.relax':'Updates the destination score and predecessor only when the new segmentation score is strictly greater.',
'MaxWeightSegmenter.traceBack':'Walks predecessor indices twice to allocate and fill ascending segmentation boundaries.',
'VietnameseWordDictionary.weightOf':'Combines powered log2(frequency+3) with a syllable-length factor selected from the configured parameter table.',
'QueryParser.parse':'Extracts phrases and whitespace-level operators, tokenizes each syntactic component, and returns ParsedQuery fields.',
'QueryParser.buildAst':'Creates positive term, phrase and OR nodes, appends excluded terms as NOT nodes, and returns an AND root or null.',
'CandidateResolver.resolve':'Builds query frequencies, evaluates/filter the AST, and attempts implicit-AND relaxation only if the full result is empty.',
'CandidateResolver.relaxAndRetry':'Drops all absent implicit terms, then common terms one at a time while keeping phrases, OR groups, exclusions and original scoring terms.',
'CandidateResolver.attempt':'Constructs a relaxed ParsedQuery, rebuilds/evaluates its AST and returns nonempty filtered candidates with dropped-term metadata.',
'CandidateResolver.buildQueryTermFrequency':'Counts positive terms from must-terms, phrases and OR groups; exclusion terms do not contribute to scoring.',
'AndNode.evaluate':'Separates NOT children, sorts positives by estimated size, intersects their materialized IDs, and applies exclusions last.',
'NotNode.evaluateAgainst':'Subtracts sorted excluded IDs from sorted positive candidates with a monotonically advancing pointer.',
'OrNode.evaluate':'Unions each child result sequentially while keeping sorted document IDs and removing duplicates.',
'PhraseNode.evaluate':'Uses an AND node for rough term co-occurrence and keeps only IDs passing positional phrase validation.',
'PostingListMerger.intersect':'Computes intersection of two sorted ID lists with two forward pointers.',
'PostingListMerger.union':'Merges two sorted ID lists into a sorted deduplicated union.',
'PostingListMerger.intersectAll':'Sorts posting lists shortest-first and uses galloping cursors for intersection; available helper outside the live AST path.',
'PostingListMerger.intersectCursors':'Intersects two posting cursors by advancing matches and skipping the smaller current ID toward the larger.',
'PostingListMerger.matchesPhrase':'Loads occurrence arrays once and binary-searches start+i positions for every possible first-term occurrence.',
'ArrayPostingCursor.skipTo':'Brackets a target by exponentially increasing steps and binary-searches the first posting at or after the target.',
'TfIdfScorer.prepare':'Caches positive IDF/query weights and query norm once, returning a document function that binary-searches term frequencies.',
'BM25Scorer.prepare':'Caches existing query-term IDFs and corpus average length, returning a BM25 document scorer over unique query keys.',
'PageRankService.computePageRank':'Maps corpus URLs, counts internal nonself outlinks, freezes an incoming matrix, and iterates damped probability vectors to convergence or 100 iterations.',
'ResultRanker.rank':'Prepares relevance once, retains a scored record per candidate, selects topN, then decompresses selected bodies and creates snippets.',
'ScorerFactory.createBase':'Selects BM25 or TF-IDF from scorerType and rejects unsupported configuration strings.',
'ScorerFactory.create':'Wraps a base scorer in enabled PageRank, title and recency decorators according to weights and available data.',
'PageRankBoostScorer.prepare':'Wraps a prepared base scorer with log-normalized PageRank multiplication, preserving zero relevance.',
'TitleBoostScorer.prepare':'Builds query syllable sets once and wraps scoring with title-match multiplication.',
'RecencyBoostScorer.prepare':'Wraps a prepared scorer with clamped timestamp-range multiplication, leaving missing timestamps unchanged.',
'SnippetBuilder.build':'Splits body text, computes word matches, locates the best fixed-width window and renders escaped highlighted HTML.',
'SnippetBuilder.findBestWindow':'Maintains the count of matched words while shifting a window one word at a time.',
'CompressedPostings.of':'Validates frequency equals position count, builds cumulative offsets, and delta/VByte-encodes doc IDs, offsets and per-document positions.',
'CompressedPostings.toPostings':'Decodes doc IDs and offsets, derives frequencies by adjacent offset differences, and reconstructs each position segment.',
'IndexPersistence.load':'Deserializes IndexData, validates version and tokenizer fingerprint, and imports the complete index.',
'IndexPersistence.checkTokenizerMatches':'Rejects a stored tokenizer-name mismatch so the facade can rebuild; a missing legacy fingerprint emits a warning.',
'SearchEngineFacade.search':'Checks the query/page/size cache, parses and resolves candidates, ranks up to page*size, slices the page, caches the response and learns successful queries.',
'SearchEngineFacade.refreshDerivedState':'Recomputes PageRank/scorer/suggestions/corpus summaries and replaces the search-response cache after index changes.',
'SearchEngineFacade.loadCorpus':'Tries a nonempty valid persisted index, then nonempty crawled corpus and seed corpus; rebuilds and persists when needed.',
'Trie.getSuggestions':'Walks a prefix subtree, copies all candidate words, deduplicates display labels and selects the highest-frequency completions.',
'SparseMatrix.freeze':'Converts mutable row adjacency lists into CSR row-pointer, column-index and value arrays and releases row objects.',
'SparseMatrix.multiply':'Checks vector dimension and delegates multiplication to CSR or adjacency-list traversal.',
'QuerySyllables.from':'Splits query terms at underscores into exact syllables and enables accentless matching only for unaccented query syllables.',
'QuerySyllables.titleMatchRatio':'Counts title-word matches and divides by distinct query syllables, clamping the bonus to one.',
'MaxCandidatesFilter.apply':'Returns the existing list below the cap or copies the first maxCandidates IDs; this is doc-ID truncation, not score-aware pruning.'}

def clean_comment(s):
 s=re.sub(r'\{@(?:link|code|literal)\s+([^}]+)\}',r'\1',s);s=re.sub(r'<[^>]+>',' ',s);s=re.sub(r'^\s*\* ?','',s,flags=re.M);s=re.sub(r'\s+',' ',s).strip();return s

def summary_for(owner,f,lines,is_test):
 name=f['name']; key=owner+'.'+name
 if key in method_summary:return method_summary[key]
 if name==owner:return 'Initializes '+owner+' from its declared constructor arguments and validates inputs where required.'
 if name=='main':return 'Runs the '+owner+' standalone demonstration or evaluation entry point declared in this source file.'
 if is_test:return 'Tests '+re.sub(r'(?<!^)([A-Z])',r' \1',name).lower()+' using the assertions and fixtures in this method.'
 start=f['startLine']-1;prefix='\n'.join(lines[max(0,start-55):start]);m=list(re.finditer(r'/\*\*(.*?)\*/',prefix,re.S))
 if m and not re.search(r'[{};]',prefix[m[-1].end():]):
  c=clean_comment(m[-1].group(1));return (c[:450]+'…') if len(c)>450 else c
 body=' '.join(lines[f['startLine']-1:f['endLine']]);ret=re.search(r'\breturn\s+([^;]{1,160});',body)
 if name.startswith('get') and ret:return 'Returns '+ret.group(1).strip()+' from '+owner+'.'
 if name.startswith('set'):return 'Updates the '+name[3:4].lower()+name[4:]+' property on '+owner+'.'
 return 'Implements '+owner+'.'+name+'; '+(('returns '+ret.group(1).strip()+'.') if ret else 'executes the source-defined '+name+' operation.')

all_results=[]
for i in indices:
 d=json.loads((root/f'.ua/tmp/ua-file-extract-results-{i}.json').read_text(encoding='utf-8-sig'));all_results+=d['results']
# Class ownership comes from deterministic source ranges, not names alone.
records={}; all_methods={}; class_paths={}
for r in all_results:
 p=r['path'];lines=(root/p).read_text(encoding='utf-8-sig').splitlines();fs=list(r.get('functions',[]));cs=r.get('classes',[])
 for c in cs:class_paths.setdefault(c['name'],[]).append(p)
 # The bundled Java extractor omits abstract/interface signatures; supplement exact declarations only.
 if r.get('language')=='java' and any(re.match(r'\s*(?:public\s+)?interface\s+\w+', x) for x in lines):
  existing={f['startLine'] for f in fs}
  for li,line in enumerate(lines,1):
   mt=re.match(r'^\s*(?:(?:public|protected|private|static|abstract|default)\s+)*(?:[\w<>?,.\[\] ]+)\s+(\w+)\(([^()]*)\)\s*(?:throws [\w., ]+)?;\s*$',line.strip())
   if mt and li not in existing and not line.strip().startswith(('return ','throw ','import ','package ')) and any(c['startLine']<=li<=c['endLine'] for c in cs):
    fs.append({'name':mt.group(1),'startLine':li,'endLine':li,'params':[],'abstractSupplement':True})
 owned=[]
 for f in fs:
  owners=[c for c in cs if c['startLine']<=f['startLine']<=c['endLine']];own=min(owners,key=lambda c:c['endLine']-c['startLine'])['name'] if owners else Path(p).stem
  owned.append((own,f))
 counts=collections.Counter((o,f['name']) for o,f in owned)
 for o,f in owned:
  f['owner']=o;f['id']=f"function:{p}:{o}.{f['name']}"+(f"@{f['startLine']}" if counts[o,f['name']]>1 else '')
  all_methods.setdefault((p,f['name']),[]).append(f)
 records[p]=(r,lines,owned)

for i in indices:
 batch=next(b for b in batches if b['batchIndex']==i);nodes=[];edges=[]
 def edge(s,t,typ,w):
  if s!=t:edges.append({'source':s,'target':t,'type':typ,'direction':'forward','weight':w})
 for item in batch['files']:
  p=item['path'];r,lines,owned=records[p];stem=Path(p).stem;test='/src/test/' in p;typ='config' if item['fileCategory']=='config' else 'document' if item['fileCategory']=='docs' else 'file';fid=typ+':'+p
  summary=('Test fixtures and regression assertions for '+stem.removesuffix('Test')+'.') if test else file_summary.get(stem,'Source-defined '+stem+' implementation and its declared operations.')
  tags=['test','regression','fixtures'] if test else [p.split('/com/vnsearch/')[-1].split('/')[0] if '/com/vnsearch/' in p else 'backend','source-code','java' if r['language']=='java' else r['language']]
  nodes.append({'id':fid,'type':typ,'name':Path(p).name,'filePath':p,'summary':summary,'tags':tags,'complexity':'complex' if r['nonEmptyLines']>200 else 'moderate' if r['nonEmptyLines']>=50 else 'simple'})
  for c in r.get('classes',[]):
   cid=f"class:{p}:{c['name']}";nodes.append({'id':cid,'type':'class','name':c['name'],'filePath':p,'lineRange':[c['startLine'],c['endLine']],'summary':file_summary.get(c['name'],summary),'tags':tags,'complexity':'complex' if c['endLine']-c['startLine']>200 else 'moderate' if c['endLine']-c['startLine']>=50 else 'simple'});edge(fid,cid,'contains',1)
  for o,f in owned:
   nodes.append({'id':f['id'],'type':'function','name':o+'.'+f['name'],'filePath':p,'lineRange':[f['startLine'],f['endLine']],'summary':summary_for(o,f,lines,test),'tags':['test','assertion','regression'] if test else ['method',tags[0],'contract' if f.get('abstractSupplement') else 'implementation'],'complexity':'complex' if f['endLine']-f['startLine']>80 else 'moderate' if f['endLine']-f['startLine']>20 else 'simple'})
   edge(fid,f['id'],'contains',1)
   if any(c['name']==o for c in r.get('classes',[])):edge(f'class:{p}:{o}',f['id'],'contains',1)
  for target in batch['batchImportData'].get(p,[]):edge(fid,'file:'+target,'imports',.7)
  if test:
   for target in batch['batchImportData'].get(p,[]):
    if '/src/main/' in target:edge('file:'+target,fid,'tested_by',.5)
  # Resolve only explicit same-class unqualified calls and known static/class receiver calls.
  for call in r.get('callGraph',[]):
   line=call.get('lineNumber',0);sources=[f for o,f in owned if f['name']==call['caller'] and f['startLine']<=line<=f['endLine']]
   if len(sources)!=1:continue
   callee=call['callee'];targets=[]
   if re.fullmatch(r'\w+',callee):targets=all_methods.get((p,callee),[])
   elif re.fullmatch(r'[A-Z]\w*\.\w+',callee):
    cl,m=callee.split('.')
    for cp in class_paths.get(cl,[]):
     if cp==p or cp in batch['batchImportData'].get(p,[]):targets += all_methods.get((cp,m),[])
   if len(targets)==1:edge(sources[0]['id'],targets[0]['id'],'calls',.8)
  # Receiver bindings with explicit source declaration types and interface contracts.
  types={m.group(2):m.group(1) for m in re.finditer(r'\b([A-Z]\w*)(?:<[^;=()\n]+>)?\s+(\w+)\s*(?=[,;)=])','\n'.join(lines))}
  for call in r.get('callGraph',[]):
   cm=re.fullmatch(r'(\w+)\.(\w+)',call['callee'])
   if not cm:continue
   receiver,method=cm.groups();cl=types.get(receiver);line=call.get('lineNumber',0)
   if not cl:continue
   sources=[f for o,f in owned if f['name']==call['caller'] and f['startLine']<=line<=f['endLine']];targets=[]
   for cp in class_paths.get(cl,[]):
    if cp==p or cp in batch['batchImportData'].get(p,[]):targets+=all_methods.get((cp,method),[])
   if len(sources)==len(targets)==1:edge(sources[0]['id'],targets[0]['id'],'calls',.8)
  # Verified declaration inheritance relationships (including interface implementation).
  source='\n'.join(lines)
  for c in r.get('classes',[]):
   decl='\n'.join(lines[c['startLine']-1:min(c['startLine']+3,len(lines))])
   for kw,typ2 in [('implements','implements'),('extends','inherits')]:
    mm=re.search(r'\b'+kw+r'\s+([A-Z]\w*)',decl)
    if mm:
     for cp in class_paths.get(mm.group(1),[]):edge(f"class:{p}:{c['name']}",f"class:{cp}:{mm.group(1)}",typ2,.9)
 edges=list({(e['source'],e['target'],e['type']):e for e in edges}.values())
 # A single serialized file is safe here; no LLM output truncation is involved.
 out=root/f'.ua/intermediate/batch-{i}.json';out.write_text(json.dumps({'nodes':nodes,'edges':edges},ensure_ascii=False,indent=2),encoding='utf-8')
 print(i,len(nodes),len(edges))
(root/'.ua/intermediate/search-analysis-notes.json').write_text(json.dumps({'batches':indices,'warnings':['Bundled Java extraction omitted abstract interface signatures; exact source declarations were supplemented. Implicit generated record accessors are not declared nodes.','Call edges are conservative static source relationships, not exhaustive runtime dispatch; ambiguous overloads and dynamic receivers are omitted.'],'methodIds':{p:[f['id'] for _,f in owned] for p,(_,_,owned) in records.items()}},indent=2),encoding='utf-8')
