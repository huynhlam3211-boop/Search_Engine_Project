import { app, BrowserWindow } from 'electron'
import { electronApp, optimizer } from '@electron-toolkit/utils'
import { TabManager } from './tabManager'
import { DownloadManager } from './downloadManager'
import { registerIpcHandlers } from './ipcHandler'
import { registerWindowControls } from './windowControls'

// Keep native window owners alive; IPC routes by the sending chrome WebContents.
const windows = new Set<BrowserWindow>()
let quitting = false
app.on('before-quit', () => {
  quitting = true
})

function createWindow(incognito = false): BrowserWindow {
  const mainWindow = new BrowserWindow({
    width: 1280,
    height: 800,
    minWidth: 900,
    minHeight: 560,
    show: false,
    frame: false,
    autoHideMenuBar: true,
    // Nền tối hơn cho cửa sổ ẩn danh, thấy ngay từ khung trống lúc khởi động.
    // Đây là tín hiệu thị giác đầu tiên và rẻ nhất; giao diện bên trong còn
    // đổi màu thanh công cụ và hiện huy hiệu.
    backgroundColor: incognito ? '#1b1526' : '#111318'
  })

  const tabManager = new TabManager(mainWindow)
  const downloadManager = new DownloadManager(tabManager.chromeContents, (contents) =>
    tabManager.ownsWebContents(contents)
  )

  // PHẢI gọi trước khi thẻ đầu tiên tải xong: `onSession` gọi callback ngay
  // cho session mặc định, rồi gọi lại cho mỗi session mới (ẩn danh). Đăng ký
  // muộn thì những lượt tải đầu tiên không được ghi nhận.
  tabManager.onSession((session, isIncognito) => downloadManager.watch(session, isIncognito))

  const unregisterIpc = registerIpcHandlers(mainWindow, tabManager, downloadManager)
  const unregisterControls = registerWindowControls(
    mainWindow,
    tabManager.chromeContents,
    openWindow
  )

  if (incognito) {
    // Cửa sổ ẩn danh mở thẳng một thẻ ẩn danh thay vì thẻ thường. TabManager
    // đã tạo một thẻ thường trong hàm dựng, nên đóng nó lại — đóng thẻ cuối
    // cùng sẽ tự tạo thẻ mới, nên phải tạo thẻ ẩn danh TRƯỚC rồi mới đóng.
    const snapshot = tabManager.snapshot()
    tabManager.createTab(undefined, true)
    for (const tab of snapshot.tabs) {
      tabManager.closeTab(tab.id)
    }
  }

  windows.add(mainWindow)
  mainWindow.once('closed', () => {
    unregisterControls()
    unregisterIpc()
    downloadManager.dispose()
    tabManager.dispose()
    windows.delete(mainWindow)
  })

  tabManager.onChromeReady(() => {
    if (!mainWindow.isDestroyed()) mainWindow.show()
  })
  return mainWindow
}

app
  .whenReady()
  .then(() => {
    electronApp.setAppUserModelId('com.vnsearch.browser')

    app.on('browser-window-created', (_, window) => {
      optimizer.watchWindowShortcuts(window)
    })

    createWindow()

    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) {
        createWindow()
      }
    })
  })
  .catch((error: unknown) => {
    console.error('[startup] Failed to initialize the browser window:', error)
    app.exit(1)
  })

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    app.quit()
  }
})

/** Mở thêm một cửa sổ. Gọi từ IPC — xem `windowControls`. */
export function openWindow(incognito: boolean): void {
  if (!quitting) createWindow(incognito)
}
