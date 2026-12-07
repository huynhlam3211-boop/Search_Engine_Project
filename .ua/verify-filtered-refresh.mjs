import fs from 'node:fs';
import crypto from 'node:crypto';
import {getGraphFreshness} from 'file:///C:/Users/ThinkPad/.understand-anything/repo/understand-anything-plugin/packages/core/dist/staleness.js';
import {KnowledgeGraphSchema} from 'file:///C:/Users/ThinkPad/.understand-anything/repo/understand-anything-plugin/packages/core/dist/schema.js';
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const write=(p,x)=>fs.writeFileSync(p,JSON.stringify(x,null,2)+'\n');
const audit=read('.ua/working-tree-audit-before.json');
const refresh=read('.ua/filtered-refresh-report.json');
const g=read('.ua/knowledge-graph.json');
const old=read(refresh.backup+'/knowledge-graph.json');
const fp=read('.ua/fingerprints.json');
const lessons=read('.ua/code-lessons.json');
const issues=[];
const schema=KnowledgeGraphSchema.safeParse(g);if(!schema.success)issues.push(schema.error.issues);
const ids=new Set(g.nodes.map(n=>n.id));
for(const e of g.edges)if(!ids.has(e.source)||!ids.has(e.target))issues.push('Dangling edge');
for(const n of g.nodes)if(/^(\.archify|floorplan|\.ua|\.understand-anything)\//.test(n.filePath??''))issues.push('Generated graph node: '+n.filePath);
const unchanged=[],modified=[],missing=[];
for(const [p,hash]of Object.entries(audit.protectedFileHashes)){
 if(!fs.existsSync(p)){missing.push(p);continue;}
 if(crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex')!==hash)modified.push(p);else unchanged.push(p);
}
if(missing.length||modified.length)issues.push({missing,modified});
const protectedNodes=old.nodes.filter(n=>/^(backend|desktop-app)\/src\//.test(n.filePath??''));
const afterById=new Map(g.nodes.map(n=>[n.id,n]));
for(const n of protectedNodes)if(JSON.stringify(afterById.get(n.id))!==JSON.stringify(n))issues.push('Source/test symbol changed: '+n.id);
const oldTests=new Set(old.nodes.filter(n=>/\/src\/test\/|\.(test|spec)\.[^.]+$/.test(n.filePath??'')).map(n=>n.filePath));
const afterPaths=new Set(g.nodes.map(n=>n.filePath));
for(const p of oldTests)if(!afterPaths.has(p))issues.push('Test file excluded: '+p);
if(!afterPaths.has('backend/data/seed-documents.json'))issues.push('Seed corpus excluded');
const detailed=Object.values(lessons.files).filter(x=>x.sections.length).length;
if(detailed!==36||g.tour.length!==12)issues.push('Focused learning tour/lessons changed');
for(const n of g.nodes)if(n.filePath&&!fp.files[n.filePath])issues.push('Missing fingerprint '+n.filePath);
if(issues.length)throw Error(JSON.stringify(issues));
// Metadata is published only after the bundled fingerprint generation succeeds.
write('.ua/meta.json',{...read('.ua/meta.json'),lastAnalyzedAt:g.project.analyzedAt,analyzedFiles:afterPaths.size,analysisMode:'verified-working-tree-snapshot',workingTreeContentDigest:read('.ua/current-scan.json').contentDigest});
const freshness=await getGraphFreshness(process.cwd(),{graphCommitHash:g.project.gitCommitHash,lastAnalyzedAt:g.project.analyzedAt});
const report={checkedAt:new Date().toISOString(),issues,sourceAndTestNodesUnchanged:protectedNodes.length,testFilesPreserved:oldTests.size,preexistingFilesUnchanged:unchanged.length,filesDeleted:missing,filesModifiedOutsideAnalysis:modified,graphFiles:afterPaths.size,graphNodes:g.nodes.length,graphEdges:g.edges.length,imports:g.edges.filter(e=>e.type==='imports').length,detailedLessons:detailed,tourSteps:g.tour.length,generatedPathsInGraph:0,fingerprints:Object.keys(fp.files).length,freshness,warningResolved:freshness.status==='fresh'};
write('.ua/filtered-refresh-validation.json',report);
const lock='desktop-app/package-lock.json',doc='docs/HUONG_DAN_PIPELINE_TIM_KIEM.md';
const lines=['# Working-tree review and Understand Anything refresh','',
 'The dashboard warning reports 162 paths: 160 Archify artifacts, one dependency lockfile, and one documentation file. No application source or test changes were found.','',
 '| Category | Warning paths | Classification |','|---|---:|---|',
 '| `.archify/` | 160 | Generated diagrams, screenshots, specifications, verification reports and export helper scripts |',
 `| \`${lock}\` | 1 | Dependency lock metadata; the diff removes 22 libc arrays (66 lines), with no package/version changes |`,
 `| \`${doc}\` | 1 | New source-reading documentation; preserved in the graph |`,
 '| Application logic and tests | 0 | No working-tree code/test changes |',
 '| `.ua/` | 0 in dashboard | Analysis artifacts; 173 paths in the initial raw Git audit, already excluded by the dashboard |','',
 'Floorplan contains 64 generated files and already ignores itself in Git. The targeted runtime/build inventory also found 262 generated build files and 6 crawl/index files; these are already Git-ignored. The seed corpus is intentional input, not disposable output. Documentation authoring files and scripts remain eligible for analysis.','',
 '## Exclusion update','',
 'Updated `.ua/.understandignore` to exclude `.archify/`, `floorplan/`, analysis outputs, Maven/Node/compiler output, crawl corpora/index backups, JVM crash logs, and LaTeX compiler intermediates. Explicit exceptions preserve the seed corpus, backend tests/fixtures, and frontend tests. `.gitignore`, the Git index, and application files were not changed.','',
 '## Graph refresh','',
 `The bundled scanner reduced the graph inventory from 328 to ${afterPaths.size} files. All retained files matched their existing content fingerprints, so the reviewed declarations were retained and excluded-artifact nodes removed. Internal imports were re-extracted with the bundled resolver; fingerprints were regenerated with the bundled helper. ${protectedNodes.length} source/test nodes and ${oldTests.size} test files are unchanged. All 36 detailed lessons and 12 focused tour steps remain. Backups are under \`${refresh.backup}\`.`,
 '',
 'The normal HEAD-only incremental updater refused the uncommitted Markdown guide. No commit/stash/revert was performed. This refresh reconciled the verified unchanged working-tree inventory instead, and records that mode in metadata.','',
 '## Warning verification','',
 `Warning resolved: **${report.warningResolved?'yes':'no'}**. The actual freshness API returns \`${freshness.status}\` with ${freshness.changedFileCount} paths after refresh. This version uses Git status directly and does not consult .understandignore. Excluding artifacts from the knowledge graph cannot make untracked files disappear from Git. Suppressing the remaining warning would require a separate Git-ignore/commit/stash decision; none was made.`,
 '',
 'No files were deleted. Hash verification confirms every pre-existing non-.ua file in the Git inventory is unchanged. Full per-file classifications and ignored runtime/build inventory are in `working-tree-audit-before.json`; graph validation is in `filtered-refresh-validation.json`.',''];
fs.writeFileSync('.ua/working-tree-review.md',lines.join('\n'));
console.log(JSON.stringify({...report,freshness:{...freshness,changedFiles:undefined}},null,2));
