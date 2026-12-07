import json,math
from pathlib import Path
root=Path.cwd();base='backend/src/main/java/com/vnsearch/'
supp={4:[('query/QueryParser.java','ParsedQuery',65,77,[('ParsedQuery',70,72,'Constructs a parsed query without OR groups or a site filter.'),('isEmpty',74,76,'Checks whether there is any positive must-term, phrase or OR group.')]),('query/CandidateResolver.java','ResolvedQuery',76,88,[('ResolvedQuery',81,83,'Constructs an unrelaxed resolution with no dropped terms.'),('wasRelaxed',85,87,'Reports whether resolution dropped any implicit terms.')]),('eval/EvaluationHarness.java','RankingConfig',39,64,[('of',51,63,'Composes an evaluation scorer from base relevance plus enabled PageRank/title decorators.')]),('datastructure/Trie.java','TrieNode',55,64,[]),('datastructure/Trie.java','WordFrequency',66,74,[('WordFrequency',70,73,'Stores a completion display word and its frequency.')]),('index/VietnameseTokenizer.java','Token',90,91,[]),('index/VietnameseTokenizer.java','DictionaryHolder',107,109,[])],5:[('datastructure/SparseMatrix.java','Entry',51,59,[('Entry',55,58,'Stores the column and value of one mutable sparse-row entry.')]),('index/InvertedIndex.java','IndexData',370,375,[]),('ranking/PageRankService.java','PageRankResult',48,49,[]),('eval/PoolBuilder.java','PoolEntry',56,64,[]),('eval/PoolBuilder.java','QueryPool',67,70,[]),('eval/KnownItemQueryGenerator.java','KnownItemQuery',74,75,[]),('eval/KnownItemQueryGenerator.java','ScoredTerm',142,143,[]),('eval/EvaluationRunner.java','ConfigResult',256,258,[])],6:[('ranking/RelevanceScorer.java','DocumentScorer',57,59,[('score',58,58,'Scores a document for the query and index captured by a prepared scorer.')]),('ranking/ResultRanker.java','RankedResult',68,70,[]),('ranking/ResultRanker.java','ScoredCandidate',73,74,[]),('query/filter/CandidateFilter.java','FilterContext',52,53,[])],19:[('eval/SignificanceTest.java','Result',76,99,[('isSignificant',85,87,'Requires both paired tests to have p-values below ALPHA.'),('testsDisagree',96,98,'Reports disagreement between paired-test significance conclusions.')])]}
for i,items in supp.items():
 p=root/f'.ua/intermediate/batch-{i}.json';d=json.loads(p.read_text());nodes=d['nodes'];edges=d['edges']
 for rel,owner,a,b,methods in items:
  path=base+rel;cid=f'class:{path}:{owner}';fid='file:'+path
  nodes.append({'id':cid,'type':'class','name':owner,'filePath':path,'lineRange':[a,b],'summary':'Nested source-declared '+owner+' data or strategy type used by '+Path(path).stem+'.','tags':['nested-type','java','data-model'],'complexity':'simple'})
  edges.append({'source':fid,'target':cid,'type':'contains','weight':1,'direction':'forward'})
  for name,start,end,summary in methods:
   mid=f'function:{path}:{owner}.{name}'
   # Remove outer-owned supplemental signature when this is actually nested.
   bad=[n['id'] for n in nodes if n.get('filePath')==path and n.get('lineRange')==[start,end] and n['type']=='function']
   nodes[:]=[n for n in nodes if n['id'] not in bad];edges[:]=[e for e in edges if e['source'] not in bad and e['target'] not in bad]
   nodes.append({'id':mid,'type':'function','name':owner+'.'+name,'filePath':path,'lineRange':[start,end],'summary':summary,'tags':['method','nested-type','java'],'complexity':'simple'})
   for s in [fid,cid]:edges.append({'source':s,'target':mid,'type':'contains','weight':1,'direction':'forward'})
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
# Strict part-file protocol for large outputs.
for i in [4,5,6,7,19,20]:
 p=root/f'.ua/intermediate/batch-{i}.json';d=json.loads(p.read_text());k=math.ceil(max(len(d['nodes'])/60,len(d['edges'])/120))
 if k>1:
  for j in range(k):
   out={'nodes':d['nodes'][j*60:(j+1)*60],'edges':d['edges'][j*120:(j+1)*120]}
   (root/f'.ua/intermediate/batch-{i}-part-{j+1}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
  p.unlink()
 print(i,len(d['nodes']),len(d['edges']),k)
