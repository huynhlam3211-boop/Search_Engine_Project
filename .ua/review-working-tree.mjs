import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {getGraphFreshness} from 'file:///C:/Users/ThinkPad/.understand-anything/repo/understand-anything-plugin/packages/core/dist/staleness.js';
const root=process.cwd();
const git=(args)=>execFileSync('git',args,{cwd:root,encoding:'utf8',windowsHide:true,maxBuffer:32*1024*1024});
const classify=(p)=>{
 if(p.startsWith('.archify/'))return ['archify-generated','Diagram exports, review images, specifications, packaging scripts and verification output'];
 if(p.startsWith('.ua/'))return ['understand-generated','Knowledge graph, lessons, audit records and analysis scratch files'];
 if(p.startsWith('floorplan/'))return ['floorplan-generated','Generated architecture map, descriptions, graph and viewer helpers'];
 if(/(^|\/)package-lock\.json$/.test(p))return ['dependency-lockfile','Dependency metadata; current diff removes 22 libc arrays, without version changes'];
 if(/(^|\/)src\/test\/|\.(test|spec)\.[^.]+$/.test(p))return ['test-source','Actual test source or fixture: preserve'];
 if(p.startsWith('backend/data/')&&p!=='backend/data/seed-documents.json')return ['crawl-runtime','Crawled corpus, extracted images or derived index/cache/backup'];
 if(/(^|\/)(target|node_modules|out|dist)\//.test(p)||/\.tsbuildinfo$/.test(p))return ['build-generated','Compiler, dependency or packaged output'];
 if(/\.(md|tex|pptx)$/.test(p))return ['documentation','Documentation/authoring content: preserve, do not classify as application logic'];
 if(p.startsWith('backend/src/')||p.startsWith('desktop-app/src/')||/\.(py|ps1|mjs|ts|tsx|java)$/.test(p))return ['source-code','Actual source/tooling: preserve'];
 return ['configuration-or-other','Preserve unless individually verified as generated'];
};
const tokens=git(['status','--porcelain=v1','-z','--untracked-files=all']).split('\0').filter(Boolean);
const changes=[];
for(let i=0;i<tokens.length;i++){
 const status=tokens[i].slice(0,2);const p=tokens[i].slice(3);
 const [category,reason]=classify(p);changes.push({status,path:p,category,reason});
 if(/[RC]/.test(status))i++;
}
const graph=JSON.parse(fs.readFileSync('.ua/knowledge-graph.json','utf8'));
const freshness=await getGraphFreshness(root,{graphCommitHash:graph.project.gitCommitHash,lastAnalyzedAt:graph.project.analyzedAt});
const ignoredRoots=['floorplan','backend/data','backend/target','desktop-app/out','desktop-app/dist'];
const generated=[];
for(const dir of ignoredRoots){
 if(!fs.existsSync(dir))continue;
 const todo=[dir];while(todo.length){const p=todo.pop();for(const e of fs.readdirSync(p,{withFileTypes:true})){
  const fp=path.posix.join(p.replaceAll('\\','/'),e.name);
  if(e.isDirectory()){if(!e.isSymbolicLink())todo.push(fp);}else{
   const [category,reason]=classify(fp);generated.push({path:fp,category,reason,bytes:fs.statSync(fp).size});
  }
 }}
}
const existing=git(['ls-files','--cached','--others','--exclude-standard','-z']).split('\0').filter(p=>p&&!p.startsWith('.ua/'));
const hashes={};for(const p of existing){if(fs.existsSync(p)&&fs.statSync(p).isFile())hashes[p]=crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');}
const counts={};for(const c of changes)counts[c.category]=(counts[c.category]??0)+1;
const report={generatedAt:new Date().toISOString(),changes,counts,ignoredGeneratedInventory:generated,freshness,protectedFileHashes:hashes};
fs.writeFileSync('.ua/working-tree-audit-before.json',JSON.stringify(report,null,2));
console.log(JSON.stringify({counts,gitChangedFiles:changes.length,dashboardWarning:freshness.status,dashboardWarningFiles:freshness.changedFileCount,nonGenerated:changes.filter(c=>!['understand-generated','archify-generated'].includes(c.category)),ignoredGeneratedCounts:generated.reduce((a,x)=>(a[x.category]=(a[x.category]??0)+1,a),{})},null,2));
