import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { BrowserWindow, Session, WebContents } from 'electron'
import {
  FakeWindow,
  FakeContents,
  FakeView,
  FakeDownload,
  fakeIpc,
  defaultSession,
  resetElectron
} from './electronTestDoubles'

vi.mock('electron', async () => (await import('./electronTestDoubles')).fakeElectron)
vi.mock('@electron-toolkit/utils', () => ({ is: { dev: false } }))

import { registerWindowControls } from './windowControls'
import { registerIpcHandlers } from './ipcHandler'
import { TabManager, HOME_URL } from './tabManager'
import { DownloadManager } from './downloadManager'
import { WindowIpcRouter } from './ipcRouter'

const nativeWindow = (window: FakeWindow): BrowserWindow => window as unknown as BrowserWindow
const nativeContents = (contents: FakeContents): WebContents => contents as unknown as WebContents
const nativeSession = defaultSession as unknown as Session
function browser(): { window: FakeWindow; tabs: TabManager; chrome: FakeContents } {
  const window = new FakeWindow()
  const tabs = new TabManager(nativeWindow(window))
  return { window, tabs, chrome: tabs.chromeContents as unknown as FakeContents }
}
const flush = async (): Promise<void> => {
  await Promise.resolve()
  await Promise.resolve()
}

beforeEach(() => resetElectron())
afterEach(() => {
  resetElectron()
  vi.useRealTimers()
})

describe('window IPC ownership (compiled line 681 regression)', () => {
  it('closes the sending window, then closes another window without calling the destroyed one', () => {
    const a = new FakeWindow()
    const b = new FakeWindow()
    const ac = new FakeContents()
    const bc = new FakeContents()
    registerWindowControls(nativeWindow(a), nativeContents(ac), vi.fn())
    registerWindowControls(nativeWindow(b), nativeContents(bc), vi.fn())
    fakeIpc.send('win:minimize', ac)
    expect(a.actions).toContain('minimize')
    expect(b.actions).not.toContain('minimize')
    fakeIpc.send('win:close', bc)
    expect(b.destroyed).toBe(true)
    expect(a.destroyed).toBe(false)
    expect(() => fakeIpc.send('win:close', bc)).not.toThrow()
    expect(() => fakeIpc.send('win:close', ac)).not.toThrow()
    expect(a.actions.filter((action) => action === 'close')).toHaveLength(1)
    expect(fakeIpc.listenerCount('win:close')).toBe(0)
  })
  it('removes only owned listeners and unregisters invoke handlers after the last window', () => {
    const otherListener = vi.fn()
    fakeIpc.on('win:close', otherListener)
    const window = new FakeWindow()
    const chrome = new FakeContents()
    const dispose = registerWindowControls(nativeWindow(window), nativeContents(chrome), vi.fn())
    dispose()
    dispose()
    expect(fakeIpc.listeners('win:close')).toEqual([otherListener])
    expect(fakeIpc.handlers.size).toBe(0)
    expect(window.listenerCount('maximize')).toBe(0)
    expect(chrome.listenerCount('destroyed')).toBe(0)
  })
  it('drops late callbacks and unknown/destroyed senders without touching native objects', () => {
    const window = new FakeWindow()
    const chrome = new FakeContents()
    const newWindow = vi.fn()
    registerWindowControls(nativeWindow(window), nativeContents(chrome), newWindow)
    const queuedClose = fakeIpc.listeners('win:close')[0]
    fakeIpc.send('win:close', new FakeContents())
    expect(window.destroyed).toBe(false)
    window.close()
    expect(() => queuedClose({ sender: chrome })).not.toThrow()
    fakeIpc.send('win:newWindow', chrome, true)
    expect(newWindow).not.toHaveBeenCalled()
  })
  it('cancels drag intervals on blur, chrome destruction and window close', () => {
    vi.useFakeTimers()
    const window = new FakeWindow()
    const chrome = new FakeContents()
    registerWindowControls(nativeWindow(window), nativeContents(chrome), vi.fn())
    fakeIpc.send('win:dragStart', chrome)
    expect(vi.getTimerCount()).toBe(1)
    window.emit('blur')
    expect(vi.getTimerCount()).toBe(0)
    fakeIpc.send('win:dragStart', chrome)
    chrome.close()
    expect(vi.getTimerCount()).toBe(0)
    window.close()
    expect(() => vi.runAllTimers()).not.toThrow()
  })
  it('can register a new window after all previous owners have been disposed', () => {
    for (let n = 0; n < 10; n++) {
      const window = new FakeWindow()
      const chrome = new FakeContents()
      registerWindowControls(nativeWindow(window), nativeContents(chrome), vi.fn())
      expect(fakeIpc.listenerCount('win:close')).toBe(1)
      window.close()
      expect(fakeIpc.handlers.size).toBe(0)
    }
  })
  it('returns a safe result for a stale invoke while another window remains open', () => {
    const a = new FakeWindow()
    const b = new FakeWindow()
    const ac = new FakeContents()
    const bc = new FakeContents()
    registerWindowControls(nativeWindow(a), nativeContents(ac), vi.fn())
    registerWindowControls(nativeWindow(b), nativeContents(bc), vi.fn())
    b.close()
    expect(fakeIpc.invoke('win:isMaximized', bc)).toBe(false)
    expect(fakeIpc.invoke('win:toggleMaximize', ac)).toBe(true)
  })
})

describe('tab and view lifetime', () => {
  it('closes an inactive tab without changing the active tab', async () => {
    const { tabs, chrome } = browser()
    const inactive = tabs.createTab('https://test.local/first')
    const view = FakeView.instances.at(-1)!
    const active = tabs.createTab('https://test.local/second')
    tabs.closeTab(inactive)
    expect(tabs.snapshot().activeTabId).toBe(active)
    expect(view.webContents.destroyed).toBe(true)
    expect(view.webContents.listenerCount('did-stop-loading')).toBe(0)
    const sent = chrome.sent.length
    await flush()
    expect(chrome.sent).toHaveLength(sent)
  })
  it('closes the active tab, selects its neighbour, and ignores a duplicate close', () => {
    const { tabs } = browser()
    const first = tabs.snapshot().activeTabId!
    const active = tabs.createTab('https://test.local/active')
    tabs.closeTab(active)
    tabs.closeTab(active)
    expect(tabs.snapshot().activeTabId).toBe(first)
    expect(tabs.snapshot().tabs).toHaveLength(1)
  })
  it('replaces the last tab with one home tab, preserving its incognito mode', () => {
    const { tabs } = browser()
    const old = tabs.snapshot().activeTabId!
    const privateId = tabs.createTab(HOME_URL, true)
    tabs.closeTab(old)
    tabs.closeTab(privateId)
    tabs.closeTab(privateId)
    expect(tabs.snapshot().tabs).toHaveLength(1)
    expect(tabs.snapshot().tabs[0]).toMatchObject({ url: HOME_URL, incognito: true })
  })
  it('invalidates old views and aborted navigation before creating a replacement', async () => {
    const { tabs, chrome } = browser()
    const id = tabs.createTab('https://test.local/old')
    const old = FakeView.instances.at(-1)!
    const staleTitle = old.webContents.listeners('page-title-updated')[0]
    tabs.navigate(id, HOME_URL)
    tabs.navigate(id, 'https://test.local/new')
    staleTitle({}, 'stale title')
    await flush()
    expect(tabs.snapshot().tabs.find((tab) => tab.id === id)).toMatchObject({
      url: 'https://test.local/new',
      loading: true
    })
    expect(chrome.sent.at(-1)?.channel).toBe('browser:tabs')
  })
  it('ignores an older navigation rejection on the same still-live view', async () => {
    const { tabs } = browser()
    const id = tabs.createTab('https://test.local/old')
    const wc = FakeView.instances.at(-1)!.webContents
    tabs.navigate(id, 'https://test.local/new')
    wc.loads[0].reject(new Error('old request failed'))
    await flush()
    expect(tabs.snapshot().tabs.find((tab) => tab.id === id)).toMatchObject({
      url: 'https://test.local/new',
      loading: true
    })
  })
  it('disposes chrome and every tab on window close without creating a last-tab replacement', async () => {
    const { window, tabs, chrome } = browser()
    tabs.createTab('https://test.local/one')
    tabs.createTab('https://test.local/two')
    const views = [...FakeView.instances]
    window.close()
    tabs.dispose()
    await flush()
    expect(views.every((view) => view.webContents.destroyed)).toBe(true)
    expect(tabs.snapshot()).toEqual({ tabs: [], activeTabId: null })
    expect(tabs.createTab()).toBe('')
    expect(window.listenerCount('resize')).toBe(0)
    expect(chrome.listenerCount('did-finish-load')).toBe(0)
    expect(FakeView.instances).toHaveLength(views.length)
  })
  it('cancels pending chrome-ready callbacks when the window closes', () => {
    const { window, tabs, chrome } = browser()
    const show = vi.fn()
    tabs.onChromeReady(show)
    const ready = chrome.listeners('did-finish-load')
    window.close()
    for (const callback of ready) callback()
    expect(show).not.toHaveBeenCalled()
  })
  it('recovers from a tab webContents destroyed independently of its window', () => {
    const { tabs } = browser()
    const id = tabs.createTab('https://test.local/old')
    const old = FakeView.instances.at(-1)!.webContents
    old.close()
    expect(() => {
      tabs.reload(id)
      tabs.print(id)
      tabs.setZoom(id, 2)
      tabs.stopFindInPage(id)
    }).not.toThrow()
    tabs.navigate(id, 'https://test.local/new')
    expect(FakeView.instances.at(-1)!.webContents).not.toBe(old)
    expect(() => tabs.closeTab(id)).not.toThrow()
  })
})

describe('browser IPC and shared download session ownership', () => {
  it('routes tab actions by sender and closing one window leaves the other owner intact', () => {
    const a = browser()
    const b = browser()
    const ad = new DownloadManager(nativeContents(a.chrome))
    const bd = new DownloadManager(nativeContents(b.chrome))
    registerIpcHandlers(nativeWindow(a.window), a.tabs, ad)
    registerIpcHandlers(nativeWindow(b.window), b.tabs, bd)
    fakeIpc.invoke('browser:newTab', a.chrome)
    expect(a.tabs.snapshot().tabs).toHaveLength(2)
    expect(b.tabs.snapshot().tabs).toHaveLength(1)
    b.window.close()
    expect(() => fakeIpc.invoke('browser:closeTab', b.chrome, 'tab-1')).not.toThrow()
    fakeIpc.invoke('browser:closeTab', a.chrome, 'tab-2')
    expect(a.tabs.snapshot().tabs).toHaveLength(1)
  })
  it('filters shared will-download events and unregisters only the closing manager', () => {
    const a = browser()
    const b = browser()
    const ad = new DownloadManager(nativeContents(a.chrome), (wc) => a.tabs.ownsWebContents(wc))
    const bd = new DownloadManager(nativeContents(b.chrome), (wc) => b.tabs.ownsWebContents(wc))
    ad.watch(nativeSession, false)
    ad.watch(nativeSession, false)
    bd.watch(nativeSession, false)
    expect(defaultSession.listenerCount('will-download')).toBe(2)
    const id = a.tabs.createTab('https://test.local/file')
    const origin = FakeView.instances.at(-1)!.webContents
    const item = new FakeDownload()
    defaultSession.emit('will-download', {}, item, origin)
    expect(ad.list()).toHaveLength(1)
    expect(bd.list()).toHaveLength(0)
    a.tabs.closeTab(id)
    ad.dispose()
    ad.dispose()
    expect(item.listenerCount('updated')).toBe(0)
    expect(item.listenerCount('done')).toBe(0)
    expect(defaultSession.listenerCount('will-download')).toBe(1)
    bd.dispose()
    expect(defaultSession.listenerCount('will-download')).toBe(0)
  })
  it('releases completed DownloadItems before later controls can access destroyed native state', () => {
    const chrome = new FakeContents()
    const downloads = new DownloadManager(nativeContents(chrome))
    downloads.watch(nativeSession, false)
    const item = new FakeDownload()
    defaultSession.emit('will-download', {}, item, chrome)
    const id = downloads.list()[0].id
    item.finish()
    expect(downloads.list()[0].state).toBe('COMPLETED')
    expect(item.listenerCount('updated')).toBe(0)
    expect(() => {
      downloads.pause(id)
      downloads.resume(id)
      downloads.cancel(id)
      downloads.remove(id)
    }).not.toThrow()
    downloads.dispose()
  })
  it('invalidates callbacks before cancelling/removing an in-progress item', () => {
    const chrome = new FakeContents()
    const downloads = new DownloadManager(nativeContents(chrome))
    downloads.watch(nativeSession, false)
    const item = new FakeDownload()
    defaultSession.emit('will-download', {}, item, chrome)
    const id = downloads.list()[0].id
    const queued = item.listeners('updated')[0]
    downloads.remove(id)
    expect(() => queued({}, 'progressing')).not.toThrow()
    expect(downloads.list()).toEqual([])
    downloads.dispose()
  })
  it('an explicit router disposer also invalidates callbacks already queued for delivery', () => {
    const router = new WindowIpcRouter<{ run: () => void }>().on('test:queued', (ctx) => ctx.run())
    const window = new FakeWindow()
    const wc = new FakeContents()
    const run = vi.fn()
    const dispose = router.add(nativeWindow(window), nativeContents(wc), { run })
    const queued = fakeIpc.listeners('test:queued')[0]
    dispose()
    queued({ sender: wc })
    expect(run).not.toHaveBeenCalled()
  })
})
