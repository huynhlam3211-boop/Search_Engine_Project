// Reconcile an exclusion-only working-tree snapshot, without changing source.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {KnowledgeGraphSchema} from 'file:///C:/Users/ThinkPad/.understand-anything/repo/understand-anything-plugin/packages/core/dist/schema.js';
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const write=(p,x)=>fs.writeFileSync(p,JSON.stringify(x,null,2)+'\n');
const before=read('.ua/knowledge-graph.json');
const oldScan=read('.ua/intermediate/scan-result.json');
const scan=read('.ua/current-scan.json');
const imports=read('.ua/current-import-map.json').importMap;
const fps=read('.ua/fingerprints.json');
const wanted=new Set(scan.files.map(f=>f.path));
const oldFiles=new Set(before.nodes.map(n=>n.filePath).filter(Boolean));
const rejected=[];
for(const f of scan.files){
 const hash=crypto.createHash('sha256').update(fs.readFileSync(f.path,'utf8')).digest('hex');
 if(!oldFiles.has(f.path)||fps.files[f.path]?.contentHash!==hash)rejected.push(f.path);
}
if(rejected.length)throw Error('Cannot reuse source analysis without new semantic analysis: '+rejected.join(', '));
const stamp=new Date().toISOString();
const backup='.ua/refresh-backup-'+stamp.replaceAll(/[:.]/g,'-');
fs.mkdirSync(backup);
for(const p of ['knowledge-graph.json','fingerprints.json','meta.json','code-lessons.json'])
 if(fs.existsSync('.ua/'+p))fs.copyFileSync('.ua/'+p,path.join(backup,p));
fs.copyFileSync('.ua/intermediate/scan-result.json',path.join(backup,'scan-result.json'));
const nodes=before.nodes.filter(n=>!n.filePath||wanted.has(n.filePath));
const ids=new Set(nodes.map(n=>n.id));
const filetypes=new Set(['file','config','document','service','pipeline','resource','table','schema','endpoint']);
const index=new Map(nodes.filter(n=>filetypes.has(n.type)).map(n=>[n.filePath,n.id]));
let edges=before.edges.filter(e=>ids.has(e.source)&&ids.has(e.target)&&e.type!=='imports');
for(const [src,dests]of Object.entries(imports))for(const dst of dests){
 if(!index.has(src)||!index.has(dst))throw Error('Import endpoint missing: '+src+' -> '+dst);
 edges.push({source:index.get(src),target:index.get(dst),type:'imports',direction:'forward',weight:0.7});
}
const layers=before.layers.map(l=>({...l,nodeIds:l.nodeIds.filter(i=>ids.has(i)),
 containerLabels:(l.containerLabels??[]).map(c=>({...c,nodeIds:c.nodeIds.filter(i=>ids.has(i))})).filter(c=>c.nodeIds.length>=2)})).filter(l=>l.nodeIds.length);
const tour=before.tour.map(t=>({...t,nodeIds:t.nodeIds.filter(i=>ids.has(i))})).filter(t=>t.nodeIds.length);
const graph={...before,project:{...before.project,analyzedAt:stamp,languages:Object.keys(scan.stats.byLanguage).sort()},nodes,edges,layers,tour};
KnowledgeGraphSchema.parse(graph);
const assignment=new Map();for(const l of layers)for(const i of l.nodeIds)assignment.set(i,(assignment.get(i)??0)+1);
for(const n of nodes.filter(n=>filetypes.has(n.type)))if(assignment.get(n.id)!==1)throw Error('Invalid layer assignment '+n.id);
const removed=[...oldFiles].filter(p=>!wanted.has(p));
if(removed.some(p=>!p.startsWith('.archify/')&&p!=='backend/data/index.json.bak'&&p!=='desktop-app/tsconfig.web.tsbuildinfo'))
 throw Error('Unexpected exclusion; inspect before publishing: '+removed.join(', '));
const sourceNodes=before.nodes.filter(n=>/^backend\/src\/|^desktop-app\/src\//.test(n.filePath??''));
if(sourceNodes.some(n=>!ids.has(n.id)))throw Error('Actual source or test symbols lost');
const updatedScan={...oldScan,...scan,description:'Vietnamese search engine with a concurrent crawler, positional inverted index, query AST, ranking algorithms, and an Electron browser. Generated analysis, build and crawl outputs are excluded.',languages:graph.project.languages,importMap:imports};
write('.ua/intermediate/scan-result.json',updatedScan);
write('.ua/knowledge-graph.json',graph);
write('.ua/refresh-fingerprint-input.json',{projectRoot:process.cwd(),filePaths:scan.files.map(f=>f.path),gitCommitHash:graph.project.gitCommitHash});
const detailed=Object.values(read('.ua/code-lessons.json').files).filter(e=>e.sections.length).length;
write('.ua/filtered-refresh-report.json',{refreshedAt:stamp,mode:'verified-unchanged-working-tree-inventory',reason:'Incremental HEAD-only updater rejects the preserved untracked documentation file; all retained file contents match saved fingerprints.',backup,removedGraphPaths:removed,before:{files:oldFiles.size,nodes:before.nodes.length,edges:before.edges.length},after:{files:wanted.size,nodes:nodes.length,edges:edges.length,imports:Object.values(imports).reduce((a,x)=>a+x.length,0),tourSteps:tour.length},sourceAndTestNodesPreserved:sourceNodes.length,retainedFileHashesVerified:wanted.size,detailedLessonsPreserved:detailed});
const catalog=['# Source symbol catalog','','Refreshed from the filtered graph. All application source and test declarations are preserved.',''];
const groups=new Map();for(const n of nodes)if(['class','function'].includes(n.type)){if(!groups.has(n.filePath))groups.set(n.filePath,[]);groups.get(n.filePath).push(n);}
for(const [fp,ns]of [...groups].sort(([a],[b])=>a.localeCompare(b))){
 catalog.push('## '+fp,'','| Kind | Declaration | Lines | Responsibility |','|---|---|---|---|');
 for(const n of ns.sort((a,b)=>(a.lineRange?.[0]??0)-(b.lineRange?.[0]??0))){
  const [a,b]=n.lineRange??[1,1];catalog.push(`| ${n.type} | [${n.name}](<${path.resolve(fp).replaceAll('\\','/')}:${a}>) | ${a}–${b} | ${n.summary.replaceAll('|','\\|').replaceAll('\n',' ')} |`);
 }catalog.push('');
}
fs.writeFileSync('.ua/learning/symbol-catalog.md',catalog.join('\n'));
console.log(JSON.stringify(read('.ua/filtered-refresh-report.json'),null,2));
