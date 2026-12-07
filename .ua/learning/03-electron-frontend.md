# Learning the Electron frontend from its source

The frontend has two distinct integration paths. Browser operations travel through Electron IPC to the main process. Search requests travel directly from the renderer to the Java backend over HTTP. Start by keeping those paths separate in your head; almost every later detail fits into one of them.

This chapter is based on the checked-out source, not older architectural comments. Examples below are execution traces inferred from the code unless explicitly identified as test cases; they are not claims that a live Electron session was exercised. The accompanying [symbol catalog](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/03-electron-symbol-catalog.md>) lists actual declarations, object actions, method names and line locations for every analyzed frontend source file. Names such as `useTabStore.navigate` describe actual named object properties inside the store initializer, not Java-style class methods.

## 1. Beginner: learn the three execution environments

| Environment | Responsibility | First source to read |
|---|---|---|
| Electron main process | Native windows, tab views, Chromium sessions, downloads, privileged operations | [createWindow](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/index.ts:23>) |
| Preload | A narrow typed bridge between trusted UI JavaScript and Electron IPC | [browserApi.navigate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/preload/index.ts:20>) |
| React renderer | Browser chrome, internal search pages, local personal data and UI stores | [App](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/App.tsx:21>) |

“Chrome” in `chromeView` means the browser's own interface, not Google Chrome. A `WebContentsView` renders that interface. Separate content `WebContentsView` instances render external pages. The React renderer never implements HTML downloading, inverted indexing or TF-IDF. Those operations belong to the backend described in the other chapters.

```mermaid
flowchart LR
  UI[React renderer: App and stores] -->|window.browser and window.downloads| PL[Preload: explicit API methods]
  PL -->|IPC invoke or send| MAIN[Main: IPC handlers]
  MAIN --> TM[TabManager]
  MAIN --> DM[DownloadManager]
  TM --> WEB[External-page WebContentsView]
  TM -->|browser:tabs| PL
  DM -->|downloads:changed| PL
  UI -->|fetch HTTP localhost:8080| JAVA[Spring backend]
```

Read [TabManager.constructor](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:115>) next. The trusted chrome view has `preload`, `contextIsolation: true`, `nodeIntegration: false` and explicit `sandbox: true`. External content views created in `TabManager.createView` receive an Electron session and isolation settings but no application preload. That is why an ordinary visited website does not receive `window.browser` from this implementation.

## 2. Follow application startup one statement at a time

The top-level `app.whenReady().then(...)` callback in `desktop-app/src/main/index.ts` calls `createWindow()`. It also installs platform lifecycle behavior: activate creates a window if none remain; closing all windows quits on platforms other than macOS. These are anonymous callbacks, not invented `startApplication` methods.

`createWindow(incognito = false)` performs these steps:

1. Creates a frameless `BrowserWindow`, initially hidden, with size constraints and a background color.
2. Creates `new TabManager(mainWindow)`. Its constructor creates the trusted chrome view, loads the Vite development URL when configured or the built renderer HTML otherwise, listens for resize, and creates an internal home tab.
3. Creates `new DownloadManager(tabManager.chromeContents)`.
4. Calls `tabManager.onSession(...)` so the download manager watches the default session immediately and later incognito sessions when created. This ordering matters because session downloads are event-driven.
5. Calls [registerIpcHandlers](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/ipcHandler.ts:38>) and [registerWindowControls](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/windowControls.ts:5>).
6. For a new incognito window, creates an incognito tab first, then closes the constructor's regular home tab. Closing the final tab would create another home tab, so reversing those operations would produce different behavior.
7. Adds the window to a `Set`, removes it when closed, re-registers browser/download IPC handlers on focus, and shows it once chrome finishes loading.

The renderer entry `desktop-app/src/renderer/src/main.tsx` mounts `App`. Its effects initialize tab snapshots, preferences, download snapshots and find-result subscriptions. Other effects send panel width and overlay visibility to the main process. `App` shows internal content only for the home URL; when a query exists it renders `SearchResultList`, with `key={query}` so a new query gets a fresh component instance and page state.

An advanced architecture detail is visible in `createWindow` and `registerIpcHandlers`: IPC handler ownership is global, and browser/download handlers are replaced when another window gains focus. Do not describe this as a fully sender-routed multi-window IPC design. `windowControls` also replaces global window-control listeners when registered; the focus callback shown in `createWindow` re-registers browser/download handlers, not `registerWindowControls`.

## 3. Trace a real text search from the address bar

Use the illustrative input `máy tính`.

[looksLikeUrl](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/AddressBar.tsx:21>) trims the input and recognizes explicit HTTP(S) or a hostname-looking string without spaces. `máy tính` takes the search branch in `submitValue`:

1. Clear suggestion UI and selected suggestion index.
2. Call the renderer store's `navigate(HOME_URL)` to return native content to the internal home view.
3. Call [useSearchViewStore.runSearch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/searchViewStore.ts:37>) with the text.
4. `runSearch` stores the trimmed query, selects web mode, and conditionally records query history locally. It skips recording in an incognito tab or when the history preference is disabled. The search itself still proceeds.
5. `App` renders `SearchResultList`. Its effect calls [search](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/searchApi.ts:57>) with `page = 1` and `PAGE_SIZE = 10`.
6. `search` delegates to `getJson('/api/search', {q, page, size})`.
7. `getJson` constructs a `URL` from the hard-coded `API_BASE = 'http://localhost:8080'`, appends parameters using `URLSearchParams`, and fetches with `Accept: application/json` and `AbortSignal.timeout(8000)`.
8. A non-success HTTP status throws. Otherwise JSON is decoded, normalized, and passed back to component state.
9. The Java `SearchController` and search engine handle retrieval and ranking; the renderer simply renders returned fields.

```mermaid
sequenceDiagram
  participant A as AddressBar.submitValue
  participant S as useSearchViewStore.runSearch
  participant R as SearchResultList effect
  participant H as searchApi.search/getJson
  participant J as SearchController
  A->>S: trimmed query
  S-->>R: query state changes
  R->>H: search(query, page, 10)
  H->>J: GET /api/search?q=...&page=1&size=10
  J-->>H: SearchResponse JSON
  H-->>R: normalized SearchResponseDto
  R-->>A: React renders result UI
```

The response contract includes `query`, `results`, `totalResults`, `page`, `pageSize`, `timeTakenMs` and `droppedTerms`. Each result carries `title`, `url`, `snippet`, `score`, `pageRankScore` and `crawledAt`. `normalizeResult` supplies defaults for absent fields. Crucially, `pageSize` prefers the backend's value: the server may sanitize the requested size.

These TypeScript interfaces and casts are compile-time declarations. They are not a general runtime JSON schema validator. Normalizing missing fields is useful, but does not prove every remote value has its declared type.

Inspect the effect in [SearchResultList](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/components/SearchResultList.tsx:83>). A local `cancelled` flag is set in its cleanup. It prevents an obsolete promise from updating state after the effect becomes stale; it does not abort the underlying fetch. Fetch termination comes from the independent eight-second deadline. The response is also keyed by `${page}|${query}` so loading/error state can be associated with the requested page. This distinction is a practical lesson in asynchronous UI correctness.

Clicking a result invokes the tab navigation path. Search results therefore stay in the trusted internal React UI until the user chooses an external page; the external page then gets its own native view.

## 4. Trace a URL through the IPC boundary

Use `https://example.com` as an illustrative input. `AddressBar.submitValue` clears the internal search and calls `useTabStore.navigate`. That action supplies the current tab ID to `window.browser.navigate(id, url)`.

The preload implementation invokes the exact channel `'browser:navigate'`. `registerIpcHandlers` binds that channel to `tabManager.navigate(id, url)`. There is no HTTP request to Spring in this path.

[TabManager.navigate](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/tabManager.ts:254>) obtains the tab entry. Internal home destroys the external view and restores home state. Other input passes through [resolveNavigable](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/urlPolicy.ts:71>), which normalizes an allowed HTTP(S) URL or returns `null`. A bare host gets an HTTPS prefix; unsupported schemes are refused. The renderer heuristic is convenience, while this main-process validation is the implementation's privileged navigation check.

For an accepted URL, `navigate` creates the content view lazily if needed, sets loading state, updates visibility/layout, emits a tab snapshot, and calls native `loadURL`. Failure changes the title/loading state and emits another snapshot.

Actual IPC channel pairings to inspect:

| Renderer/preload method | Channel | Main destination |
|---|---|---|
| `browserApi.listTabs` | `browser:listTabs` | `TabManager.snapshot` |
| `browserApi.newTab` | `browser:newTab` | `TabManager.createTab` |
| `browserApi.closeTab` | `browser:closeTab` | `TabManager.closeTab` |
| `browserApi.switchTab` | `browser:switchTab` | `TabManager.switchTab` |
| `browserApi.navigate` | `browser:navigate` | `TabManager.navigate` |
| `browserApi.setZoom` | `browser:setZoom` | `TabManager.setZoom` |
| `browserApi.findInPage` | `browser:findInPage` | `TabManager.findInPage` |
| `browserApi.setPanelWidth` | `browser:setPanelWidth` | `TabManager.setPanelWidth` |
| `downloadsApi.pause` | `downloads:pause` | `DownloadManager.pause` |
| `downloadsApi.open` | `downloads:open` | `DownloadManager.openFile` |

The first group uses invoke/handle for promises; panel/overlay notifications use send/on. State returns on event channels such as `browser:tabs`, `browser:foundInPage` and `downloads:changed`. Preload subscription helpers return cleanup functions that remove their specific listener.

## 5. Understand tab data and lifecycle

`TabManager` keeps `tabs: Map<string, TabEntry>`, an `order: string[]`, `activeTabId`, a monotonically increasing tab-ID counter, panel width and overlay state. Each entry combines `TabState` with a nullable native view.

The map answers “which entry owns this ID?” while the array answers “in which order should tabs appear?”. `snapshot()` maps the order array into tab states. `layoutAll()` scans views and makes only the active tab visible, unless an overlay is open. A tab that has only visited internal home need not own an external content view at all.

`bindViewEvents` listens for loading start/stop, title updates, full navigation and in-page navigation. Its local `sync` callback patches state and emits the snapshot. Popup requests are denied as independent windows and instead create a managed tab with the original tab's incognito flag. `destroyView` detaches the view and closes web contents.

The incognito session is `session.fromPartition('vnsearch-incognito')`, with no `persist:` prefix. All incognito tabs use that same partition, distinct from the default session. Source evidence supports memory-only partition selection, not a claim that closing the final incognito tab explicitly wipes all partition data: no such wipe is implemented here. The global partition is reused while the process continues. Browser download files can still be saved by explicit user action; “incognito” is not a promise that no file is ever written by any operation.

## 6. Intermediate: distinguish navigation history from saved history

[newTabHistory](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/historyStore.ts:25>) constructs two `Stack<string>` values plus the current URL and a `suppressNextRecord` flag. `recordNavigation` pushes the old URL onto back history and clears forward history for a fresh navigation. `goBack` pops a back URL, pushes the current URL forward and sets suppression so the resulting native navigation event does not create a duplicate history branch. `goForward` does the symmetric operation.

Illustrative trace: visit A, then B, then C. Back stack is `[A, B]`, current is C, forward is empty. Back returns B and moves C onto forward. Navigating from B to D clears forward; C is no longer the forward destination. This is stack behavior embodied in the actual store actions, not Chromium's own history API.

`browsingStore` is different: it manages the user's saved visit list for the history page. Despite some stale comments mentioning requests and controllers, [historyApi.recordVisit](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/localData.ts:76>) reads/writes `localStorage`; it does not call a history backend. `MAX_ITEMS = 2000` bounds each personal history list. `recordVisit` moves an existing URL to the front and increments its visit count, or inserts a new entry. `recordSearch` deduplicates by exact query then prepends it.

In `useTabStore.init`, the local `daGhi` map tracks the last recorded URL per tab. Completed snapshots trigger recording when that URL is new; incognito and history preferences suppress it. `browsingStore.ghi` also skips internal protocols and repeated identical URLs within one second. `groupByDay` groups saved entries using the user's local date boundaries.

The suppression check is applied by callers such as `runSearch` and `ghi`; `historyApi` itself is a persistence utility without an incognito parameter. Following the dependency chain explains where privacy decisions actually occur.

## 7. Intermediate: bookmarks, preferences and UI state

[collectBookmarks](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/store/bookmarkStore.ts:51>) walks a tree of `BookmarkNode {id, title, url?, children?}`. Folder operations clone the tree with `structuredClone`, locate nodes recursively and edit the clone. The `persist` middleware stores it under `vnsearch-bookmarks`.

`useBookmarkStore.searchByPrefix` collects all bookmarks, builds a fresh `BookmarkTrie`, inserts every title word, looks up the prefix, and filters bookmarks by matched IDs. [BookmarkTrie.insert](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/renderer/src/lib/BookmarkTrie.ts:10>) uses a `Map` from character to child. Terminal nodes store bookmark IDs. Prefix search walks the prefix then recursively collects descendants and deduplicates IDs with `Set`.

The important implementation detail is that the store rebuilds the trie on every search. A prefix lookup inside an existing trie is cheap, but the complete store action must pay collection and construction costs first. Also `AddressBar` currently obtains its dropdown suggestions from backend and local search-history sources; it does not call `useBookmarkStore.searchByPrefix` there.

`settingsStore.readLocal` merges saved fields with `MAC_DINH`, preserving defaults when an older saved object lacks a new setting. `dat` persists the changed object. `themeStore`, `shortcutStore` and `sidePanelStore` have their own UI responsibilities. `overlayStore` counts overlays, and `App` sends the resulting boolean to the main process; this makes native page views yield to internal menus. These stores are ordinary named object actions created by Zustand, not injected Spring services.

## 8. Advanced: downloads, find-in-page and images

[DownloadManager.watch](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/desktop-app/src/main/downloadManager.ts:70>) guards session subscriptions with `WeakSet<Session>`. `startTracking` owns three maps: native `DownloadItem` objects, display `DownloadInfo`, and `[timestamp, receivedBytes]` speed samples. Progress events patch fields and emit snapshots. Completion removes native-item and speed references while retaining display information. `measureSpeed` waits for a sample interval of at least 500 ms, then computes bytes per second from the byte difference.

`list()` sorts newest first; `emit()` sends that list on every change. The renderer download store maps and sorts again, counts active/paused entries, and exposes commands. `openFile` only accepts a completed item with a path and returns the OS error string from `shell.openPath`; an empty string means success. `remove` cancels an active item and removes tracking information; it does not delete the downloaded file. `clearFinished` keeps active and paused downloads.

Find-in-page travels through `findStore` → preload → `TabManager.findInPage`. The first search uses `findNext: false`; subsequent match navigation uses `true`. Results arrive via native `found-in-page`, are relayed as `browser:foundInPage`, and enter the renderer through the subscription in `App`. This is asynchronous event delivery, not a search-result array returned by `findInPage`.

`searchImages` uses `/api/images`, normalizes metadata and removes entries without an image URL. `ImageResultGrid` requests batches of 24, uses a 400 px prefetch margin, and computes justified rows through `buildRows`. Row geometry uses image aspect ratios, a target height of 180 and gap 8; missing ratios use a 4:3 fallback and extreme ratios are clamped. Natural browser image dimensions can refine the layout after loading. This is layout processing of image metadata, separate from backend web-document ranking.

`newsApi.fetchFeed` uses `/api/feed` and filters cards missing a URL or image URL. It is a paginated feed request, not a hidden set of keyword searches. Treat backend-provided `hasMore` and `totalResults` as the response contract rather than assuming a full last batch means another batch exists.

## 9. Complexity you can derive from these implementations

Let T be tab count, H total navigation entries, B bookmark-node count, W total title-word characters inserted, D retained download entries, R response results, and S serialized personal-data size. Hash-table operations below are expected/amortized costs, not absolute worst-case guarantees. Electron native rendering, network latency and browser parsing have separate costs not captured by these application loops.

| Actual operation | Time | Extra space / qualification |
|---|---|---|
| `TabManager.snapshot` | O(T) | O(T) array; IPC serialization also scales with payload size |
| `TabManager.layoutAll` | O(T) application loop | O(1) loop state; native operations additional |
| `closeTab` | O(T) for `indexOf`, filter, layout and snapshot | O(T) new order/snapshot arrays |
| tab map lookup | Expected O(1) | A full navigate/switch also emits/layouts O(T) |
| `Stack.push/pop/peek` | Amortized O(1) / O(1) / O(1) | O(H) retained stack storage; `toArray` is O(stack size) |
| history store back/forward | O(T) object-spread copy plus O(1) stack work | O(T) history-map copy; native navigation separate |
| `recentUrls(limit)` | O(T + H), even for a small limit | O(H) set/output in worst case; slicing happens after traversal |
| bookmark collect/find/edit | O(B), plus cloning for edits | O(B) clone/output and O(tree depth) recursion |
| trie `insert(word,id)` | O(word length + IDs at terminal) | `includes` scans terminal IDs; new nodes O(word length) |
| trie `searchByPrefix` | O(prefix length + visited subtree + collected IDs) expected | Collected arrays/set plus recursive depth |
| bookmark store prefix action | Construction O(W + terminal-ID duplicate checks), plus tree scans and lookup | O(W + B) transient trie/collections; rebuilt every call |
| local personal-history update | O(S + list length), serialization included | O(S) parsing/serialization and copied/filtered arrays; lists capped at 2000 |
| `getJson` parameter construction | O(parameter text length) | Network/JSON body decoding scales separately |
| `search` normalization | O(R) plus field payload size | O(R) result objects |
| download `list` / snapshot emission | O(D log D), assuming comparison sort | O(D) copied list and IPC payload |
| download progress-map patch | Expected O(1), then snapshot sort | Overall event includes the O(D log D) emission cost |
| `groupByDay` | O(visit count) with date formatting costs | O(visit count) grouped arrays |

Notice how “a map lookup is O(1)” is insufficient to describe a complete user action. `TabManager.switchTab` uses a constant-time map membership check but then scans tab views and constructs a snapshot. The same reasoning explains why native download updates become more expensive as retained history grows.

## 10. A frontend learning sequence with concrete exercises

1. **Beginner:** Read `main.tsx`, `App`, `createWindow` and preload. Draw the three execution environments without looking at the diagram. Explain why search HTTP does not need `ipcMain`.
2. **Beginner to intermediate:** Trace `máy tính` and `https://example.com` through `AddressBar.submitValue`. For each step state whether execution is renderer, preload, main or Java backend. Inspect existing `searchApi.test.ts` cases to see concrete normalization, query-parameter and failure expectations.
3. **Intermediate:** Work through `Stack.test.ts`, `BookmarkTrie.test.ts` and `tabStore.test.ts`. Simulate A → B → C → back → D, and identify which actual store flag prevents replay duplication. Distinguish saved local visit history from per-tab stacks.
4. **Intermediate to advanced:** Inspect `urlPolicy.test.ts` alongside `resolveNavigable` and `clampZoomFactor`. Predict scheme and host:port behavior, then compare to test assertions. Learn why a renderer input heuristic cannot replace main-process validation.
5. **Advanced:** Trace a new content view, a popup, an incognito tab and a download completion. Identify map/set lifetime and which entries are deliberately retained. Explain the global IPC handler ownership limitation from actual registration calls.
6. **Advanced:** Review `SearchResultList` effect cleanup and `AddressBar` suggestion debounce. The former suppresses obsolete updates; the latter clears a pending timer but has no matching response-version guard once requests have started. Use that contrast to reason about stale responses without claiming an unimplemented cancellation mechanism.
7. **Advanced performance:** Derive the complete cost of a tab snapshot, bookmark prefix request and download progress event. Include cloning, sorting and serialization, rather than quoting only primitive data-structure costs.

No application source was modified for this analysis. Tests referenced here are existing learning evidence; execution results, if any, are reported separately by the main analysis rather than inferred from their presence.
