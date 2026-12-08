import { type BrowserWindow, screen, type WebContents } from 'electron'
import { WindowIpcRouter } from './ipcRouter'

const DRAG_TICK_MS = 16
interface Controls {
  window: BrowserWindow
  startDrag: () => void
  stopDrag: () => void
  openWindow: (incognito: boolean) => void
}

const router = new WindowIpcRouter<Controls>()
  .on('win:minimize', ({ window }) => window.minimize())
  .on('win:close', ({ window, stopDrag }) => {
    stopDrag()
    window.close()
  })
  .on('win:toggleFullScreen', ({ window }) => window.setFullScreen(!window.isFullScreen()))
  .on('win:dragStart', ({ startDrag }) => startDrag())
  .on('win:dragEnd', ({ stopDrag }) => stopDrag())
  .on('win:newWindow', ({ openWindow }, incognito: boolean) => openWindow(incognito === true))
  .handle('win:isMaximized', ({ window }) => window.isMaximized(), false)
  .handle(
    'win:toggleMaximize',
    ({ window }) => {
      if (window.isMaximized()) window.unmaximize()
      else window.maximize()
      return !window.isDestroyed() && window.isMaximized()
    },
    false
  )

export function registerWindowControls(
  window: BrowserWindow,
  chrome: WebContents,
  openWindow: (incognito: boolean) => void
): () => void {
  let dragTimer: NodeJS.Timeout | null = null
  let disposed = false
  const alive = (): boolean => !disposed && !window.isDestroyed() && !chrome.isDestroyed()

  function stopDrag(): void {
    if (dragTimer !== null) {
      clearInterval(dragTimer)
      dragTimer = null
    }
  }
  function startDrag(): void {
    stopDrag()
    if (!alive()) return
    const cursor = screen.getCursorScreenPoint()
    if (window.isMaximized()) {
      const maximized = window.getBounds()
      const fraction = maximized.width > 0 ? (cursor.x - maximized.x) / maximized.width : 0.5
      window.unmaximize()
      if (!alive()) return
      const restored = window.getBounds()
      window.setPosition(Math.round(cursor.x - restored.width * fraction), maximized.y)
    }
    if (!alive()) return
    const bounds = window.getBounds()
    const offsetX = cursor.x - bounds.x
    const offsetY = cursor.y - bounds.y
    dragTimer = setInterval(() => {
      if (!alive()) {
        stopDrag()
        return
      }
      const point = screen.getCursorScreenPoint()
      window.setPosition(point.x - offsetX, point.y - offsetY)
    }, DRAG_TICK_MS)
  }
  function notifyMaximizeChanged(): void {
    if (alive()) chrome.send('win:maximizeChanged', window.isMaximized())
  }
  const unregister = router.add(window, chrome, { window, startDrag, stopDrag, openWindow })
  function dispose(): void {
    if (disposed) return
    disposed = true
    stopDrag()
    unregister()
    window.removeListener('maximize', notifyMaximizeChanged)
    window.removeListener('unmaximize', notifyMaximizeChanged)
    window.removeListener('blur', stopDrag)
    window.removeListener('closed', dispose)
    chrome.removeListener('destroyed', dispose)
  }
  window.on('maximize', notifyMaximizeChanged)
  window.on('unmaximize', notifyMaximizeChanged)
  window.on('blur', stopDrag)
  window.once('closed', dispose)
  chrome.once('destroyed', dispose)
  return dispose
}
