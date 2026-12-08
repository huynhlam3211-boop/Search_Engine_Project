import { EventEmitter } from 'node:events'

export interface PendingLoad {
  resolve: () => void
  reject: (error: Error) => void
}
let nextContentsId = 1

/** Fail like Electron if a native method is invoked after destruction. */
export class FakeContents extends EventEmitter {
  readonly id = nextContentsId++
  destroyed = false
  readonly sent: { channel: string; args: unknown[] }[] = []
  readonly loads: PendingLoad[] = []
  readonly actions: string[] = []
  openHandler: ((details: { url: string }) => { action: string }) | null = null
  private assertAlive(): void {
    if (this.destroyed) throw new TypeError('Object has been destroyed')
  }
  isDestroyed(): boolean {
    return this.destroyed
  }
  send(channel: string, ...args: unknown[]): void {
    this.assertAlive()
    this.sent.push({ channel, args })
  }
  loadFile(): Promise<void> {
    this.assertAlive()
    return Promise.resolve()
  }
  loadURL(): Promise<void> {
    this.assertAlive()
    return new Promise((resolve, reject) => this.loads.push({ resolve, reject }))
  }
  getURL(): string {
    this.assertAlive()
    return 'file:///browser/index.html'
  }
  setWindowOpenHandler(callback: FakeContents['openHandler']): void {
    this.assertAlive()
    this.openHandler = callback
  }
  close(): void {
    this.assertAlive()
    this.actions.push('close')
    this.destroyed = true
    for (const load of this.loads) load.reject(new Error('ERR_ABORTED'))
    this.emit('destroyed')
  }
  reload(): void {
    this.assertAlive()
    this.actions.push('reload')
  }
  findInPage(): void {
    this.assertAlive()
    this.actions.push('find')
  }
  stopFindInPage(): void {
    this.assertAlive()
    this.actions.push('stopFind')
  }
  print(): void {
    this.assertAlive()
    this.actions.push('print')
  }
  setZoomFactor(): void {
    this.assertAlive()
    this.actions.push('zoom')
  }
}

export class FakeView {
  static instances: FakeView[] = []
  readonly webContents = new FakeContents()
  visible = true
  constructor() {
    FakeView.instances.push(this)
  }
  setBounds(): void {
    if (this.webContents.destroyed) throw new TypeError('Object has been destroyed')
  }
  setVisible(visible: boolean): void {
    this.setBounds()
    this.visible = visible
  }
}

export class FakeWindow extends EventEmitter {
  static instances: FakeWindow[] = []
  readonly children = new Set<FakeView>()
  readonly actions: string[] = []
  destroyed = false
  maximized = false
  constructor() {
    super()
    FakeWindow.instances.push(this)
  }
  private assertAlive(): void {
    if (this.destroyed) throw new TypeError('Object has been destroyed')
  }
  get contentView(): {
    addChildView: (view: FakeView) => void
    removeChildView: (view: FakeView) => void
  } {
    this.assertAlive()
    return {
      addChildView: (view): void => {
        this.assertAlive()
        this.children.add(view)
      },
      removeChildView: (view): void => {
        this.assertAlive()
        this.children.delete(view)
      }
    }
  }
  isDestroyed(): boolean {
    return this.destroyed
  }
  getContentBounds(): { width: number; height: number } {
    this.assertAlive()
    return { width: 1280, height: 800 }
  }
  getBounds(): { x: number; y: number; width: number; height: number } {
    this.assertAlive()
    return { x: 0, y: 0, width: 1280, height: 800 }
  }
  isMaximized(): boolean {
    this.assertAlive()
    return this.maximized
  }
  maximize(): void {
    this.assertAlive()
    this.maximized = true
    this.emit('maximize')
  }
  unmaximize(): void {
    this.assertAlive()
    this.maximized = false
    this.emit('unmaximize')
  }
  setPosition(): void {
    this.assertAlive()
    this.actions.push('position')
  }
  minimize(): void {
    this.assertAlive()
    this.actions.push('minimize')
  }
  isFullScreen(): boolean {
    this.assertAlive()
    return false
  }
  setFullScreen(): void {
    this.assertAlive()
    this.actions.push('fullscreen')
  }
  close(): void {
    this.assertAlive()
    this.actions.push('close')
    this.destroyed = true
    this.emit('closed')
  }
}

class FakeIpc extends EventEmitter {
  readonly handlers = new Map<
    string,
    (event: { sender: FakeContents }, ...args: unknown[]) => unknown
  >()
  handle(
    channel: string,
    callback: (event: { sender: FakeContents }, ...args: unknown[]) => unknown
  ): void {
    if (this.handlers.has(channel)) throw Error(`Duplicate IPC handler: ${channel}`)
    this.handlers.set(channel, callback)
  }
  removeHandler(channel: string): void {
    this.handlers.delete(channel)
  }
  send(channel: string, sender: FakeContents, ...args: unknown[]): void {
    this.emit(channel, { sender }, ...args)
  }
  invoke(channel: string, sender: FakeContents, ...args: unknown[]): unknown {
    return this.handlers.get(channel)?.({ sender }, ...args)
  }
}

export class FakeDownload extends EventEmitter {
  destroyed = false
  private value<T>(result: T): T {
    if (this.destroyed) throw Error('DownloadItem has been destroyed')
    return result
  }
  getURL(): string {
    return this.value('https://test.local/file')
  }
  getFilename(): string {
    return this.value('file.txt')
  }
  getMimeType(): string {
    return this.value('text/plain')
  }
  getTotalBytes(): number {
    return this.value(100)
  }
  getReceivedBytes(): number {
    return this.value(50)
  }
  getSavePath(): string {
    return this.value('/downloads/file.txt')
  }
  isPaused(): boolean {
    return this.value(false)
  }
  pause(): void {
    this.value(undefined)
  }
  canResume(): boolean {
    return this.value(true)
  }
  resume(): void {
    this.value(undefined)
  }
  cancel(): void {
    this.value(undefined)
    this.finish('cancelled')
  }
  finish(state = 'completed'): void {
    this.emit('done', {}, state)
    this.destroyed = true
  }
}

export const fakeIpc = new FakeIpc()
export const defaultSession = new EventEmitter()
export const privateSession = new EventEmitter()
export const fakeElectron = {
  ipcMain: fakeIpc,
  BrowserWindow: FakeWindow,
  WebContentsView: FakeView,
  session: { defaultSession, fromPartition: (): EventEmitter => privateSession },
  screen: { getCursorScreenPoint: (): { x: number; y: number } => ({ x: 300, y: 100 }) },
  app: { getPath: (): string => '/downloads' },
  shell: { openPath: async (): Promise<string> => '', showItemInFolder: (): void => undefined }
}

export function resetElectron(): void {
  for (const window of FakeWindow.instances) {
    if (!window.destroyed) window.close()
    else window.emit('closed')
  }
  FakeWindow.instances = []
  FakeView.instances = []
  defaultSession.removeAllListeners()
  privateSession.removeAllListeners()
  fakeIpc.removeAllListeners()
  fakeIpc.handlers.clear()
}
