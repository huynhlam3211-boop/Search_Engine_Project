const fs = require('fs'), path = require('path');
const ts = require('C:/Users/ThinkPad/.understand-anything/repo/node_modules/typescript');
const root = path.resolve(process.argv[2] || '.');
const all = JSON.parse(fs.readFileSync(path.join(root,'.ua/intermediate/batches.json'),'utf8'));
const wanted = [2,3,9,21];
const files = all.batches.filter(b=>wanted.includes(b.batchIndex)).flatMap(b=>b.files);
const summaries = {
'index.ts':'Starts the Electron application, constructs native windows and browser managers, and registers lifecycle callbacks.',
'tabManager.ts':'Owns native tab WebContentsViews, tab snapshots, navigation, layout and browser event forwarding.',
'ipcHandler.ts':'Registers explicit browser and download IPC handlers and replaces handlers when window ownership changes.',
'downloadManager.ts':'Tracks Electron session downloads, speed samples, lifecycle states and commands, emitting sorted snapshots.',
'windowControls.ts':'Registers native window controls, cursor-relative dragging, maximize notifications and new-window dispatch.',
'urlPolicy.ts':'Validates navigation protocols and clamps zoom input at the privileged main-process boundary.',
'App.tsx':'Mounts the browser UI, initializes stores, synchronizes overlays and panels with native views and selects internal content.',
'AddressBar.tsx':'Separates address navigation from internal search and merges debounced index and local-history suggestions.',
'SearchResultList.tsx':'Fetches paginated web results with stale-response protection and renders web/image modes and score diagnostics.',
'ImageResultGrid.tsx':'Fetches image batches, computes justified rows and manages image previews and scrolling.',
'NewTabPage.tsx':'Renders internal new-tab content, search input and paginated feed cards.',
'AutocompleteDropdown.tsx':'Renders keyboard-highlighted suggestions and reports selection to the address bar.',
'TabBar.tsx':'Renders tab controls and forwards tab/window commands through stores and preload APIs.',
'Toolbar.tsx':'Composes navigation, address bar and browser controls.',
'BookmarksBar.tsx':'Renders persisted bookmark-tree content and bookmark navigation controls.',
'BrowserMenu.tsx':'Presents browser commands, settings and window actions.',
'DownloadsPanel.tsx':'Renders download progress, state-specific commands, filtering and file actions.',
'DownloadIndicator.tsx':'Displays active download status and opens the downloads panel.',
'FindBar.tsx':'Provides in-page query input and match navigation through the find store.',
'HistoryPage.tsx':'Renders locally stored browsing history with grouping, search and deletion controls.',
'SettingsPage.tsx':'Renders persisted user preferences and browsing-data controls.',
'SidePanel.tsx':'Renders selected rail content and bookmark/download/app panels.',
'SideRail.tsx':'Renders pinned application and website shortcuts and controls panel selection.',
'NavigationButtons.tsx':'Dispatches back, forward, reload and home actions.',
'Popover.tsx':'Renders transient positioned UI while coordinating overlay visibility.',
'AppTile.tsx':'Renders a site/application tile and dispatches its activation.',
'icons.tsx':'Exports JSX icon primitives used by browser components.',
'apps.tsx':'Defines rail application metadata and associated icons.',
'searchApi.ts':'Calls the local Spring search/suggest/image HTTP endpoints with an eight-second timeout and normalized response fields.',
'newsApi.ts':'Fetches and normalizes paginated feed cards from the local backend.',
'localData.ts':'Persists visit and search histories in localStorage with bounded lists and API-shaped asynchronous wrappers.',
'useBrowserShortcuts.ts':'Maps DOM/native shortcut names to renderer store and window commands.',
'BookmarkTrie.ts':'Indexes bookmark IDs at terminal character-trie nodes and collects IDs under a case-insensitive prefix.',
'Stack.ts':'Implements a generic array-backed stack for per-tab navigation history.',
'bookmarkStore.ts':'Persists a bookmark tree and implements tree edits and per-request prefix-trie construction.',
'historyStore.ts':'Maintains in-memory per-tab back/forward stacks, current URLs and replay suppression.',
'browsingStore.ts':'Loads and modifies persistent visit history, filters private/internal navigation and groups visits by local day.',
'tabStore.ts':'Synchronizes native tab snapshots, records navigation and forwards tab commands through the preload bridge.',
'searchViewStore.ts':'Stores the shared internal search query and mode and conditionally records local query history.',
'downloadStore.ts':'Subscribes to native download snapshots and exposes download commands and display formatting.',
'findStore.ts':'Stores in-page search visibility, text, and match counts while dispatching native search commands.',
'overlayStore.ts':'Counts open overlays to control native content visibility.',
'pagesStore.ts':'Controls internal history and settings page visibility.',
'settingsStore.ts':'Merges persisted preferences with defaults and saves settings to localStorage.',
'shortcutStore.ts':'Persists configurable start-page shortcut tiles.',
'sidePanelStore.ts':'Persists rail entries and pinned state while managing open panel selection.',
'themeStore.ts':'Persists theme selection and applies the corresponding document theme.',
'zoomStore.ts':'Stores tab zoom steps and dispatches clamped zoom changes to Electron.',
'site.ts':'Parses display hosts and derives deterministic website colors and initials.',
'format.ts':'Formats display dates and relative time.',
'seedSites.ts':'Defines initial website shortcut and bookmark data.'
};
const methodDescriptions = {
snapshot:'Materializes the ordered tab-state array and active tab ID.',createTab:'Allocates a tab entry, selects it and navigates or emits the home snapshot.',closeTab:'Destroys a native view, removes its tab and chooses a surviving tab or creates home.',navigate:'Handles internal home or validates a URL before loading it into a native content view.',layoutAll:'Updates chrome bounds and loops through tab views to show the active unobscured view.',emit:'Sends the current state snapshot to the trusted renderer when its web contents still exist.',createView:'Creates a content WebContentsView with the tab session and attaches lifecycle callbacks.',destroyView:'Detaches and closes the tab web contents and clears its view reference.',bindViewEvents:'Maps native loading, title, navigation and find events into renderer notifications.',watch:'Registers one will-download listener for each session using a WeakSet guard.',startTracking:'Allocates download state and subscribes to progress and completion events.',measureSpeed:'Estimates byte throughput from timestamped adjacent progress samples.',list:'Copies tracked download information and sorts it newest first.',getJson:'Builds a local API URL, appends query parameters and fetches JSON with a deadline.',search:'Requests /api/search and normalizes result fields and server-applied pagination.',searchImages:'Requests /api/images and filters normalized entries with missing image URLs.',suggest:'Requests suggestions for a nonempty prefix, returning an empty list on failures.',recordVisit:'Moves or inserts a visit at the head of a bounded persisted local history list.',recordSearch:'Deduplicates a query then prepends it to the bounded persisted local search history.',searchByPrefix:'Collects IDs reachable below the normalized trie prefix or rebuilds the bookmark trie in the store wrapper.',insert:'Walks/creates trie character nodes and stores the bookmark ID once at the terminal node.',collect:'Recursively traverses trie descendants and appends terminal bookmark IDs.',goBack:'Pops the back stack, pushes the current URL forward and suppresses the replay record.',goForward:'Pops the forward stack, pushes the current URL back and suppresses the replay record.',recordNavigation:'Records changed tab URLs, respecting replay suppression and clearing the forward branch.',runSearch:'Stores a trimmed query, resets web mode and conditionally persists search history.',submitValue:'Routes URL-like input to native navigation or text input to the internal search view.',resolveNavigable:'Rejects unsupported schemes and returns a normalized HTTP(S) URL or internal home.',clampZoomFactor:'Returns a finite zoom factor constrained to the supported range.',collectBookmarks:'Depth-first traverses the bookmark tree and returns nodes with URLs.',buildRows:'Partitions image aspect ratios into width-filling rows and computes rendered image widths.'
};
const byFile=new Map(), records=[];
function nameOf(n,sf){return n && (ts.isIdentifier(n)||ts.isStringLiteral(n)||ts.isNumericLiteral(n))?n.text:n?.getText(sf);}
for(const f of files){
 const text=fs.readFileSync(path.join(root,f.path),'utf8');
 const sf=ts.createSourceFile(f.path,text,ts.ScriptTarget.Latest,true,f.path.endsWith('tsx')?ts.ScriptKind.TSX:ts.ScriptKind.TS);
 const rec={f,text,sf,symbols:[],imports:new Map()}; byFile.set(f.path,rec);records.push(rec);
 if(!/\.tsx?$/.test(f.path)) {
  const extracted = all.batches.filter(b=>wanted.includes(b.batchIndex)).flatMap(b=>JSON.parse(fs.readFileSync(path.join(root,`.ua/tmp/ua-file-extract-results-${b.batchIndex}.json`),'utf8')).results).find(r=>r.path===f.path);
  for(const s of extracted?.functions||[]){rec.symbols.push({id:`function:${f.path}:${s.name}`,name:s.name,rawName:s.name,owner:'',kind:'function',start:s.startLine,end:s.endLine,signature:false,summary:s.name==='fig'?'Builds a LaTeX figure environment string for the existing report.':s.name==='before'?'Inserts report text before one asserted unique anchor.':s.name==='sub'?'Replaces one asserted unique report anchor.':`Implements ${s.name} in the repository support script.`});}
  continue;
 }
 function ownerFor(n){let a=n.parent;while(a){if((ts.isClassDeclaration(a)||ts.isInterfaceDeclaration(a))&&a.name)return a.name.text;if(ts.isVariableDeclaration(a)&&ts.isIdentifier(a.name))return a.name.text;if(ts.isFunctionDeclaration(a)&&a.name)return a.name.text;a=a.parent;}return '';}
 function visit(n){
  if(ts.isImportDeclaration(n)&&n.importClause){const c=n.importClause,mod=n.moduleSpecifier.text; if(c.name)rec.imports.set(c.name.text,{imported:'default',mod});if(c.namedBindings&&ts.isNamedImports(c.namedBindings))for(const e of c.namedBindings.elements)rec.imports.set(e.name.text,{imported:e.propertyName?.text||e.name.text,mod});}
  let name,kind,owner='';
  if((ts.isClassDeclaration(n)||ts.isInterfaceDeclaration(n))&&n.name){name=n.name.text;kind='class';}
  else if(ts.isFunctionDeclaration(n)&&n.name){name=n.name.text;kind='function';owner=ownerFor(n);}
  else if(ts.isMethodDeclaration(n)||ts.isMethodSignature(n)||ts.isGetAccessor(n)||ts.isSetAccessor(n)||ts.isConstructorDeclaration(n)){name=ts.isConstructorDeclaration(n)?'constructor':nameOf(n.name,sf);kind='function';owner=ownerFor(n);}
  else if(ts.isPropertyAssignment(n)&&(ts.isArrowFunction(n.initializer)||ts.isFunctionExpression(n.initializer))){name=nameOf(n.name,sf);kind='function';owner=ownerFor(n);}
  else if(ts.isVariableDeclaration(n)&&ts.isIdentifier(n.name)&&n.initializer&&(ts.isArrowFunction(n.initializer)||ts.isFunctionExpression(n.initializer))){name=n.name.text;kind='function';owner=ownerFor(n);}
  if(name&&kind){const start=sf.getLineAndCharacterOfPosition(n.getStart(sf)).line+1,end=sf.getLineAndCharacterOfPosition(n.end).line+1;const q=owner?owner+'.'+name:name;let id=`${kind}:${f.path}:${q}`;if(rec.symbols.some(s=>s.id===id))id+='@'+start;const signature=ts.isMethodSignature(n)||ts.isInterfaceDeclaration(n);const desc=methodDescriptions[name]||((signature?'Declares the typed contract for ':'Implements ')+q+' within '+path.basename(f.path)+'.'); const s={id,name:q,rawName:name,owner,kind,start,end,node:n,signature,summary:kind==='class'?(signature?'Declares the shape of ':'Defines ')+name+' used in '+path.basename(f.path)+'.':desc};rec.symbols.push(s);}
  ts.forEachChild(n,visit);
 }visit(sf);
}
function resolveLocal(rec,name,owner=''){return rec.symbols.find(s=>s.kind==='function'&&s.rawName===name&&s.owner===owner)||rec.symbols.find(s=>s.kind==='function'&&s.rawName===name&&!s.owner);}
const stats=[];
for(const b of all.batches.filter(b=>wanted.includes(b.batchIndex))){
 const nodes=[],edges=[];const edge=(source,target,type,weight=type==='contains'?1:type==='imports'?0.7:0.8)=>{if(source!==target)edges.push({source,target,type,direction:'forward',weight});};
 for(const f of b.files){const rec=byFile.get(f.path);const base=path.basename(f.path);let type=f.fileCategory==='config'?'config':f.fileCategory==='docs'?'document':'file';let summary=summaries[base]||('Contains '+base+' '+(f.fileCategory==='config'?'build/tool configuration.':f.fileCategory==='docs'?'project documentation.':f.fileCategory==='markup'?'renderer layout/style definitions.':'repository support content.'));if(f.path.includes('/preload/'))summary='Defines typed, narrow browser/download/window IPC bridges exposed to the trusted renderer.';if(/\.test\./.test(base))summary='Exercises '+base.replace('.test','')+' behavior with concrete Vitest cases.';if(f.path.startsWith('docs/'))summary='Pre-existing report/teaching artifact; historical documentation rather than implementation evidence.';if(base==='main.tsx')summary='Mounts React App into the renderer DOM and loads application styles.';
  const fid=type+':'+f.path;nodes.push({id:fid,type,name:base,filePath:f.path,summary,tags:[f.path.includes('/test')||base.includes('.test.')?'test':f.fileCategory==='config'?'configuration':f.path.includes('/store/')?'state-management':'frontend',f.language,'source'],complexity:f.sizeLines>200?'complex':f.sizeLines>50?'moderate':'simple'});
  for(const target of b.batchImportData[f.path]||[])edge(fid,'file:'+target,'imports');
  for(const s of rec.symbols){nodes.push({id:s.id,type:s.kind,name:s.name,filePath:f.path,lineRange:[s.start,s.end],summary:s.summary,tags:[s.signature?'type-definition':s.kind==='class'?'data-structure':'function',f.language,'frontend'],complexity:s.end-s.start>100?'complex':s.end-s.start>20?'moderate':'simple'});edge(fid,s.id,'contains');const cls=rec.symbols.find(c=>c.kind==='class'&&c.rawName===s.owner);if(cls)edge(cls.id,s.id,'contains');}
  for(const s of rec.symbols.filter(s=>s.kind==='function'&&!s.signature&&s.node)){
   function calls(n){if(n!==s.node&&rec.symbols.some(z=>z!==s&&z.node===n))return;
    if(ts.isCallExpression(n)){let target=null;const exp=n.expression;if(ts.isIdentifier(exp)){target=resolveLocal(rec,exp.text,s.owner);if(!target){const im=rec.imports.get(exp.text);if(im){const neighbor=(b.batchImportData[f.path]||[]).find(p=>path.basename(p).replace(/\.tsx?$/,'')===im.mod.split('/').pop());const nr=byFile.get(neighbor);target=nr?.symbols.find(z=>z.kind==='function'&&z.rawName===im.imported&&!z.owner);}}} else if(ts.isPropertyAccessExpression(exp)&&exp.expression.kind===ts.SyntaxKind.ThisKeyword)target=resolveLocal(rec,exp.name.text,s.owner);
    if(target)edge(s.id,target.id,'calls');}
    ts.forEachChild(n,calls);
   }calls(s.node);
  }
 }
 const unique=[...new Map(edges.map(e=>[e.source+'|'+e.target+'|'+e.type,e])).values()];
 const parts=Math.max(Math.ceil(nodes.length/60),Math.ceil(unique.length/120),1);
 for(let i=0;i<parts;i++)fs.writeFileSync(path.join(root,`.ua/intermediate/batch-${b.batchIndex}${parts>1?'-part-'+(i+1):''}.json`),JSON.stringify({nodes:nodes.slice(i*60,(i+1)*60),edges:unique.slice(i*120,(i+1)*120)},null,2));
 stats.push({batch:b.batchIndex,files:b.files.length,nodes:nodes.length,edges:unique.length,imports:unique.filter(e=>e.type==='imports').length,parts});
}
fs.mkdirSync(path.join(root,'.ua/learning'),{recursive:true});
let cat='# Electron source symbol catalog\n\nThis inventory combines the bundled Understand Anything extraction with TypeScript compiler AST declarations for named object actions and method ranges. Interface signatures describe contracts; they do not assert generated implementations. Anonymous callbacks are represented by their enclosing named function rather than invented method names.\n\n';
for(const r of records.filter(r=>r.symbols.length)){cat+='## '+r.f.path+'\n\n';for(const s of r.symbols)cat+=`- [${s.name}](<${root.replaceAll('\\','/')}/${r.f.path}:${s.start}>) (${s.kind}${s.signature?', declaration':''}, lines ${s.start}–${s.end}): ${s.summary}\n`;cat+='\n';}
fs.writeFileSync(path.join(root,'.ua/learning/03-electron-symbol-catalog.md'),cat);console.log(JSON.stringify(stats,null,2));
