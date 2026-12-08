import type { BrowserWindow } from 'electron'
import { TabManager } from './tabManager'
import { DownloadManager } from './downloadManager'
import { WindowIpcRouter } from './ipcRouter'

interface BrowserContext {
  tabs: TabManager
  downloads: DownloadManager
}

const router = new WindowIpcRouter<BrowserContext>()
  .handle('browser:listTabs', ({ tabs }) => tabs.snapshot(), { tabs: [], activeTabId: null })
  .handle(
    'browser:newTab',
    ({ tabs }, url?: string, incognito?: boolean) => tabs.createTab(url, incognito === true),
    ''
  )
  .handle('browser:closeTab', ({ tabs }, id: string) => tabs.closeTab(id))
  .handle('browser:switchTab', ({ tabs }, id: string) => tabs.switchTab(id))
  .handle('browser:navigate', ({ tabs }, id: string, url: string) => tabs.navigate(id, url))
  .handle('browser:reload', ({ tabs }, id: string) => tabs.reload(id))
  .handle('browser:print', ({ tabs }, id: string) => tabs.print(id))
  .handle('browser:setZoom', ({ tabs }, id: string, factor: number) => tabs.setZoom(id, factor))
  .handle(
    'browser:findInPage',
    ({ tabs }, id: string, text: string, forward: boolean, findNext: boolean) =>
      tabs.findInPage(id, text, { forward, findNext })
  )
  .handle('browser:stopFindInPage', ({ tabs }, id: string) => tabs.stopFindInPage(id))
  .on('browser:setPanelWidth', ({ tabs }, px: number) => tabs.setPanelWidth(px))
  .on('browser:setOverlay', ({ tabs }, active: boolean) => tabs.setOverlay(active))
  .handle('downloads:list', ({ downloads }) => downloads.list(), [])
  .handle('downloads:pause', ({ downloads }, id: string) => downloads.pause(id))
  .handle('downloads:resume', ({ downloads }, id: string) => downloads.resume(id))
  .handle('downloads:cancel', ({ downloads }, id: string) => downloads.cancel(id))
  .handle('downloads:open', ({ downloads }, id: string) => downloads.openFile(id), '')
  .handle('downloads:showInFolder', ({ downloads }, id: string) => downloads.showInFolder(id))
  .handle('downloads:remove', ({ downloads }, id: string) => downloads.remove(id))
  .handle('downloads:clearFinished', ({ downloads }) => downloads.clearFinished())
  .handle('downloads:defaultDirectory', ({ downloads }) => downloads.defaultDirectory(), '')

export function registerIpcHandlers(
  window: BrowserWindow,
  tabs: TabManager,
  downloads: DownloadManager
): () => void {
  return router.add(window, tabs.chromeContents, { tabs, downloads })
}
