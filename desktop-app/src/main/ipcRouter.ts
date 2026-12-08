import {
  ipcMain,
  type BrowserWindow,
  type IpcMainEvent,
  type IpcMainInvokeEvent,
  type WebContents
} from 'electron'

type InvokeListener = (event: IpcMainInvokeEvent, ...args: unknown[]) => unknown
type SendListener = (event: IpcMainEvent, ...args: unknown[]) => void
interface Binding<T> {
  window: BrowserWindow
  contents: WebContents
  context: T
}

/** App-wide channels, window-scoped owners. Focus never changes a message's destination. */
export class WindowIpcRouter<T> {
  private readonly bindings = new Map<number, Binding<T>>()
  private readonly invokes = new Map<string, InvokeListener>()
  private readonly sends = new Map<string, SendListener>()
  private installed = false

  handle<Args extends unknown[]>(
    channel: string,
    callback: (context: T, ...args: Args) => unknown,
    closedResult?: unknown
  ): this {
    this.invokes.set(channel, (event, ...args) => {
      const binding = this.forSender(event.sender)
      return binding ? callback(binding.context, ...(args as Args)) : closedResult
    })
    return this
  }

  on<Args extends unknown[]>(channel: string, callback: (context: T, ...args: Args) => void): this {
    this.sends.set(channel, (event, ...args) => {
      const binding = this.forSender(event.sender)
      if (binding) callback(binding.context, ...(args as Args))
    })
    return this
  }

  add(window: BrowserWindow, contents: WebContents, context: T): () => void {
    if (window.isDestroyed() || contents.isDestroyed()) return () => undefined
    const id = contents.id
    if (this.bindings.has(id)) throw new Error('IPC owner already registered')
    const binding = { window, contents, context }
    this.bindings.set(id, binding)
    if (!this.installed) {
      for (const [channel, listener] of this.invokes) ipcMain.handle(channel, listener)
      for (const [channel, listener] of this.sends) ipcMain.on(channel, listener)
      this.installed = true
    }
    let disposed = false
    const dispose = (): void => {
      if (disposed) return
      disposed = true
      this.bindings.delete(id)
      window.removeListener('closed', dispose)
      contents.removeListener('destroyed', dispose)
      if (this.bindings.size === 0) {
        for (const channel of this.invokes.keys()) ipcMain.removeHandler(channel)
        for (const [channel, listener] of this.sends) ipcMain.removeListener(channel, listener)
        this.installed = false
      }
    }
    window.once('closed', dispose)
    contents.once('destroyed', dispose)
    return dispose
  }

  private forSender(sender: WebContents): Binding<T> | undefined {
    if (sender.isDestroyed()) return undefined
    const binding = this.bindings.get(sender.id)
    return binding &&
      binding.contents === sender &&
      !binding.window.isDestroyed() &&
      !binding.contents.isDestroyed()
      ? binding
      : undefined
  }
}
