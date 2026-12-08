import {
  BrowserWindow,
  WebContentsView,
  session,
  type Input,
  type Session,
  type WebContents
} from 'electron'
import { join } from 'path'
import { is } from '@electron-toolkit/utils'
import { HOME_URL, clampZoomFactor, resolveNavigable } from './urlPolicy'
import { subscribe } from './lifecycle'

const CHROME_HEIGHT = 122
const SIDE_RAIL_WIDTH = 48

export { HOME_URL }

export interface TabState {
  id: string
  url: string
  title: string
  loading: boolean
  /** Thẻ ẩn danh: dùng session riêng, không ghi lịch sử. */
  incognito: boolean
}

/**
 * Session dùng cho các thẻ ẩn danh.
 *
 * VÌ SAO `fromPartition` KHÔNG CÓ TIỀN TỐ `persist:`. Đó chính là điều làm nên
 * chế độ ẩn danh: một partition không có tiền tố `persist:` sống hoàn toàn
 * trong bộ nhớ — cookie, localStorage, IndexedDB, bộ đệm HTTP đều biến mất khi
 * tiến trình kết thúc, và KHÔNG BAO GIỜ chạm tới đĩa.
 *
 * Thêm `persist:` vào đây là hỏng toàn bộ lời hứa, và nó hỏng ÂM THẦM: mọi thứ
 * vẫn chạy đúng, chỉ có điều dữ liệu duyệt web nằm lại trên máy sau khi người
 * dùng đóng thẻ. Không bài test nào bắt được điều đó nếu không đi đọc đĩa.
 *
 * Một partition DUY NHẤT cho mọi thẻ ẩn danh, đúng như Chrome: các thẻ ẩn danh
 * chia sẻ phiên đăng nhập với nhau (mở hai thẻ ẩn danh để đăng nhập hai tài
 * khoản là không được), nhưng tách hoàn toàn khỏi phiên thường.
 */
const INCOGNITO_PARTITION = 'vnsearch-incognito'

function incognitoSession(): Session {
  return session.fromPartition(INCOGNITO_PARTITION)
}

export interface TabsSnapshot {
  tabs: TabState[]
  activeTabId: string | null
}

interface TabEntry {
  state: TabState
  view: WebContentsView | null
  contents: WebContents | null
  navigationVersion: number
  cleanupView: (() => void) | null
}

function shortcutName(input: Input): string | null {
  const key = input.key.toLowerCase()

  if (input.control && !input.alt && !input.shift) {
    if (key === 't') return 'newTab'
    if (key === 'w') return 'closeTab'
    if (key === 'l') return 'focusOmnibox'
    if (key === 'd') return 'bookmark'
    if (key === 'r') return 'reload'
    if (key === 'f') return 'findInPage'
    if (key === 'j') return 'downloads'
    if (key === 'h') return 'history'
    if (key === 'n') return 'newWindow'
  }
  if (input.control && input.shift && !input.alt) {
    if (key === 'n') return 'newIncognitoTab'
    if (key === 'delete') return 'clearBrowsingData'
  }
  if (key === 'escape' && !input.control && !input.alt) {
    // Escape đóng ô tìm trong trang. Chuyển tiếp cả khi tiêu điểm đang ở nội
    // dung web: người dùng vừa gõ vào ô tìm, rồi bấm vào trang để đọc kết quả,
    // và Escape lúc đó vẫn phải đóng ô đó.
    return 'escape'
  }
  if (input.alt && !input.control) {
    if (key === 'd') return 'focusOmnibox'
    if (key === 'arrowleft') return 'back'
    if (key === 'arrowright') return 'forward'
    if (key === 'home') return 'home'
  }
  if (key === 'f5' && !input.control && !input.alt) {
    return 'reload'
  }
  return null
}

export class TabManager {
  private readonly window: BrowserWindow
  private readonly chromeView: WebContentsView
  private readonly tabs = new Map<string, TabEntry>()
  private order: string[] = []
  private activeTabId: string | null = null
  private nextTabId = 1
  private panelWidth = 0
  private overlay = false
  private disposed = false
  private chromeReady = false
  private readonly cleanup: (() => void)[] = []
  private readonly chrome: WebContents

  /**
   * Được gọi mỗi khi một session mới xuất hiện, để nơi khác gắn thêm phần
   * lắng nghe (hiện tại: DownloadManager).
   *
   * Kiểu callback thay vì tham chiếu thẳng tới DownloadManager: TabManager
   * không cần biết ai quan tâm tới session, và nhờ vậy nó vẫn kiểm thử được
   * mà không phải dựng một trình quản lý tải xuống.
   */
  private onSessionCreated: ((session: Session, incognito: boolean) => void) | null = null

  constructor(window: BrowserWindow) {
    this.window = window
    this.chromeView = new WebContentsView({
      webPreferences: {
        preload: join(__dirname, '../preload/index.js'),
        contextIsolation: true,
        nodeIntegration: false,
        // BẬT sandbox. Trước đây là `false`, và đó là mặc định nguy hiểm nhất
        // trong tệp này: khung nhìn NÀY là khung duy nhất có preload, tức là
        // khung duy nhất chạm được tới IPC. Tắt sandbox nghĩa là nếu có một lỗ
        // hổng XSS trong giao diện, mã của kẻ tấn công chạy trong một tiến
        // trình có toàn quyền Node — đọc được tệp, mở được tiến trình con.
        //
        // Không có gì phải đánh đổi: preload ở đây chỉ dùng `ipcRenderer` và
        // `contextBridge`, cả hai đều có sẵn trong preload đã sandbox. Đã kiểm
        // tra cả `@electron-toolkit/preload` — nó chỉ đụng tới `electron` và
        // `process.platform`/`versions`/`env`, đều được phép.
        sandbox: true
      }
    })

    this.chrome = this.chromeView.webContents
    this.cleanup.push(subscribe(this.window, 'closed', () => this.dispose(), true))
    this.cleanup.push(subscribe(this.chrome, 'destroyed', () => this.dispose(), true))
    this.cleanup.push(
      subscribe(
        this.chrome,
        'did-finish-load',
        () => {
          this.chromeReady = true
        },
        true
      )
    )

    // Vỏ giao diện KHÔNG được rời khỏi trang của chính nó.
    //
    // Đây là khung có preload. Nếu một liên kết trong giao diện (hoặc một lỗi
    // lập trình) khiến nó điều hướng sang một trang ngoài, thì trang ngoài đó
    // thừa hưởng luôn cầu nối IPC. Nội dung web phải sống trong các tab, và
    // các tab thì không có preload.
    this.cleanup.push(
      subscribe(
        this.chrome,
        'will-navigate',
        (event: { preventDefault: () => void }, url: string) => {
          if (!this.alive) return
          const current = this.chrome.getURL()
          if (url !== current) {
            event.preventDefault()
            this.createTab(url)
          }
        }
      )
    )
    // `target="_blank"` trong vỏ giao diện cũng vậy: mở thành tab, không mở
    // thành một cửa sổ mới nằm ngoài mọi ràng buộc ở trên.
    this.chrome.setWindowOpenHandler(({ url }) => {
      if (this.alive) this.createTab(url)
      return { action: 'deny' }
    })
    this.window.contentView.addChildView(this.chromeView)
    this.layoutChrome()

    const loading =
      is.dev && process.env['ELECTRON_RENDERER_URL']
        ? this.chrome.loadURL(process.env['ELECTRON_RENDERER_URL'])
        : this.chrome.loadFile(join(__dirname, '../renderer/index.html'))
    void loading.catch((error: unknown) => {
      if (this.alive) console.error('[browser] Failed to load the browser interface:', error)
    })
    this.cleanup.push(subscribe(this.window, 'resize', () => this.layoutAll()))

    this.createTab(HOME_URL)
  }

  get chromeContents(): WebContents {
    return this.chrome
  }

  private get alive(): boolean {
    return !this.disposed && !this.window.isDestroyed() && !this.chrome.isDestroyed()
  }

  ownsWebContents(contents: WebContents): boolean {
    return (
      this.alive &&
      !contents.isDestroyed() &&
      (contents === this.chrome ||
        [...this.tabs.values()].some((entry) => entry.contents === contents))
    )
  }

  dispose(): void {
    if (this.disposed) return
    this.disposed = true
    this.onSessionCreated = null
    for (const cleanup of this.cleanup.splice(0)) cleanup()
    for (const entry of this.tabs.values()) this.destroyView(entry)
    this.tabs.clear()
    this.order = []
    this.activeTabId = null
    if (!this.chrome.isDestroyed()) this.chrome.close({ waitForBeforeUnload: false })
  }

  private contentsFor(id: string): WebContents | null {
    if (!this.alive) return null
    const contents = this.tabs.get(id)?.contents
    return contents && !contents.isDestroyed() ? contents : null
  }

  /**
   * Đăng ký người quan tâm tới session, và gọi ngay cho những session ĐÃ tồn
   * tại.
   *
   * Lần gọi ngay lập tức là bắt buộc: TabManager tạo thẻ đầu tiên trong hàm
   * dựng, tức là trước khi ai kịp đăng ký. Thiếu nó thì mọi lượt tải từ thẻ
   * đầu tiên biến mất khỏi giao diện — và chỉ thẻ đầu tiên, nên lỗi trông
   * hoàn toàn ngẫu nhiên.
   */
  onSession(callback: (session: Session, incognito: boolean) => void): void {
    if (!this.alive) return
    this.onSessionCreated = callback
    callback(session.defaultSession, false)
  }

  /** Đang có thẻ ẩn danh nào mở không — giao diện dùng để đổi màu thanh công cụ. */
  hasIncognitoTab(): boolean {
    return [...this.tabs.values()].some((entry) => entry.state.incognito)
  }

  onChromeReady(callback: () => void): void {
    if (!this.alive) return
    if (this.chromeReady) callback()
    else
      this.cleanup.push(
        subscribe(
          this.chrome,
          'did-finish-load',
          () => {
            if (this.alive) callback()
          },
          true
        )
      )
  }

  snapshot(): TabsSnapshot {
    return {
      tabs: this.order.map((id) => this.tabs.get(id)!.state),
      activeTabId: this.activeTabId
    }
  }

  createTab(url: string = HOME_URL, incognito = false): string {
    if (!this.alive) return ''
    const id = `tab-${this.nextTabId++}`
    this.tabs.set(id, {
      state: { id, url: HOME_URL, title: 'Tab mới', loading: false, incognito },
      view: null,
      contents: null,
      navigationVersion: 0,
      cleanupView: null
    })
    this.order.push(id)
    this.activeTabId = id

    if (url !== HOME_URL) {
      this.navigate(id, url)
    } else {
      this.layoutAll()
      this.emit()
    }
    return id
  }

  closeTab(id: string): void {
    const entry = this.tabs.get(id)
    if (!this.alive || !entry) {
      return
    }

    this.tabs.delete(id)
    this.destroyView(entry)
    const index = this.order.indexOf(id)
    this.order = this.order.filter((tabId) => tabId !== id)

    if (this.order.length === 0) {
      this.activeTabId = null
      this.createTab(HOME_URL, entry.state.incognito)
      return
    }

    if (this.activeTabId === id) {
      this.activeTabId = this.order[Math.min(index, this.order.length - 1)]
    }
    this.layoutAll()
    this.emit()
  }

  switchTab(id: string): void {
    if (!this.alive || !this.tabs.has(id)) {
      return
    }
    this.activeTabId = id
    this.layoutAll()
    this.emit()
  }

  navigate(id: string, url: string): void {
    const entry = this.tabs.get(id)
    if (!this.alive || !entry) {
      return
    }
    ++entry.navigationVersion

    if (url === HOME_URL) {
      this.destroyView(entry)
      entry.state = { ...entry.state, url: HOME_URL, title: 'Tab mới', loading: false }
      this.layoutAll()
      this.emit()
      return
    }

    // Danh sách CHO PHÉP http/https — xem `urlPolicy.ts` về lỗ hổng `file://`
    // mà phép kiểm tra này vá. URL đến đây từ BA nguồn và không nguồn nào đáng
    // tin: thanh địa chỉ, `window.open` của trang đang mở, và liên kết bị chặn
    // ở vỏ giao diện.
    const target = resolveNavigable(url)
    if (target === null) {
      entry.state = { ...entry.state, loading: false, title: 'Địa chỉ không được phép mở' }
      this.emit()
      return
    }
    if (target === HOME_URL) {
      this.navigate(id, HOME_URL)
      return
    }

    if (entry.contents?.isDestroyed()) this.destroyView(entry)
    const view = entry.view ?? this.createView(entry)
    const contents = entry.contents!
    const navigationVersion = entry.navigationVersion
    entry.state = { ...entry.state, url: target, loading: true }
    this.layoutAll()
    this.emit()

    void contents.loadURL(target).catch(() => {
      if (
        !this.isCurrentView(entry, view, contents) ||
        entry.navigationVersion !== navigationVersion
      )
        return
      entry.state = { ...entry.state, loading: false, title: 'Không mở được trang' }
      this.emit()
    })
  }

  reload(id: string): void {
    this.contentsFor(id)?.reload()
  }

  /**
   * Tìm trong trang.
   *
   * <p>`findNext: false` cho lần tìm ĐẦU TIÊN của một từ khoá, `true` cho
   * những lần bấm "tiếp theo". Gửi sai cờ này là lỗi tinh vi nhất của API
   * findInPage: luôn gửi `true` thì mỗi ký tự người dùng gõ sẽ được coi là
   * "tìm tiếp", và con trỏ nhảy loạn qua trang thay vì bám vào kết quả đầu.
   *
   * <p>Kết quả không trả về theo lối gọi-nhận mà bắn ra sự kiện
   * `found-in-page` — xem {@link #bindViewEvents}.
   */
  findInPage(id: string, text: string, options: { forward: boolean; findNext: boolean }): void {
    const contents = this.contentsFor(id)
    if (!contents) {
      return
    }
    if (!text) {
      contents.stopFindInPage('clearSelection')
      return
    }
    contents.findInPage(text, { forward: options.forward, findNext: options.findNext })
  }

  /**
   * Dừng tìm và BỎ ĐÁNH DẤU.
   *
   * <p>`clearSelection` chứ không `keepSelection`: giữ lại vùng chọn nghĩa là
   * trang vẫn còn một đoạn bôi vàng sau khi người dùng đã đóng ô tìm — trông
   * như một lỗi hiển thị.
   */
  stopFindInPage(id: string): void {
    this.contentsFor(id)?.stopFindInPage('clearSelection')
  }

  print(id: string): void {
    this.contentsFor(id)?.print({}, () => undefined)
  }

  setZoom(id: string, factor: number): void {
    // Ép về dải hợp lệ: giá trị này đến từ renderer qua IPC nên có thể là NaN,
    // 0 hay số âm — và `setZoomFactor(0)` làm nội dung biến mất hẳn, không có
    // cách nào phục hồi bằng giao diện.
    this.contentsFor(id)?.setZoomFactor(clampZoomFactor(factor))
  }

  setPanelWidth(px: number): void {
    this.panelWidth = Math.max(0, Math.round(px))
    this.layoutAll()
  }

  setOverlay(active: boolean): void {
    this.overlay = active
    this.layoutAll()
  }

  private layoutChrome(): void {
    if (!this.alive) return
    const { width, height } = this.window.getContentBounds()
    this.chromeView.setBounds({ x: 0, y: 0, width, height })
  }

  private layoutTabView(view: WebContentsView): void {
    if (!this.alive) return
    const { width, height } = this.window.getContentBounds()
    view.setBounds({
      x: 0,
      y: CHROME_HEIGHT,
      width: Math.max(0, width - SIDE_RAIL_WIDTH - this.panelWidth),
      height: Math.max(0, height - CHROME_HEIGHT)
    })
  }

  private layoutAll(): void {
    if (!this.alive) return
    this.layoutChrome()
    for (const [id, entry] of this.tabs) {
      if (!entry.view || !entry.contents || entry.contents.isDestroyed()) {
        continue
      }
      const visible = id === this.activeTabId && !this.overlay
      entry.view.setVisible(visible)
      if (visible) {
        this.layoutTabView(entry.view)
      }
    }
  }

  private createView(entry: TabEntry): WebContentsView {
    const incognito = entry.state.incognito
    const tabSession = incognito ? incognitoSession() : session.defaultSession
    this.onSessionCreated?.(tabSession, incognito)

    const view = new WebContentsView({
      webPreferences: {
        contextIsolation: true,
        nodeIntegration: false,
        // Gán session TẠI ĐÂY, lúc tạo view. Đây là thời điểm DUY NHẤT gán
        // được: `webContents.session` chỉ đọc, nên một thẻ đã tạo không đổi
        // được sang session khác. Hệ quả là "chuyển thẻ này sang ẩn danh"
        // không phải một thao tác — phải mở thẻ mới.
        session: tabSession
      }
    })
    entry.view = view
    entry.contents = view.webContents
    this.window.contentView.addChildView(view)
    this.layoutTabView(view)
    this.bindViewEvents(entry, view)
    return view
  }

  private destroyView(entry: TabEntry): void {
    const view = entry.view
    const contents = entry.contents
    // Invalidate ownership BEFORE close() can emit events or reject pending navigation.
    entry.view = null
    entry.contents = null
    entry.navigationVersion++
    entry.cleanupView?.()
    entry.cleanupView = null
    if (view && !this.window.isDestroyed()) this.window.contentView.removeChildView(view)
    if (contents && !contents.isDestroyed()) contents.close({ waitForBeforeUnload: false })
  }

  private isCurrentView(entry: TabEntry, view: WebContentsView, contents: WebContents): boolean {
    return (
      this.alive &&
      this.tabs.get(entry.state.id) === entry &&
      entry.view === view &&
      entry.contents === contents &&
      !contents.isDestroyed()
    )
  }

  private bindViewEvents(entry: TabEntry, view: WebContentsView): void {
    const wc = entry.contents!
    const current = (): boolean => this.isCurrentView(entry, view, wc)
    const sync = (patch: Partial<TabState>): void => {
      if (!current()) return
      entry.state = { ...entry.state, ...patch }
      this.emit()
    }
    const cleanup = [
      subscribe(wc, 'did-start-loading', () => sync({ loading: true })),
      subscribe(wc, 'did-stop-loading', () => sync({ loading: false })),
      subscribe(wc, 'page-title-updated', (_event: unknown, title: string) => sync({ title })),
      subscribe(wc, 'did-navigate', (_event: unknown, url: string) => sync({ url })),
      subscribe(wc, 'did-navigate-in-page', (_event: unknown, url: string) => sync({ url })),
      subscribe(
        wc,
        'found-in-page',
        (_event: unknown, result: { activeMatchOrdinal: number; matches: number }) => {
          if (current())
            this.chrome.send('browser:foundInPage', {
              tabId: entry.state.id,
              activeMatchOrdinal: result.activeMatchOrdinal,
              matches: result.matches
            })
        }
      ),
      subscribe(
        wc,
        'destroyed',
        () => {
          if (this.tabs.get(entry.state.id) !== entry || entry.contents !== wc) return
          this.destroyView(entry)
          entry.state = { ...entry.state, loading: false }
          this.emit()
        },
        true
      ),
      this.forwardShortcuts(wc, current)
    ]
    entry.cleanupView = (): void => {
      for (const dispose of cleanup) dispose()
    }
    wc.setWindowOpenHandler(({ url }) => {
      if (current()) this.createTab(url, entry.state.incognito)
      return { action: 'deny' }
    })
  }

  private forwardShortcuts(wc: WebContents, current: () => boolean): () => void {
    return subscribe(
      wc,
      'before-input-event',
      (event: { preventDefault: () => void }, input: Input) => {
        if (!current() || input.type !== 'keyDown') return
        const name = shortcutName(input)
        if (!name) return
        event.preventDefault()
        this.chrome.send('browser:shortcut', name)
      }
    )
  }

  private emit(): void {
    if (!this.alive) {
      return
    }
    this.chrome.send('browser:tabs', this.snapshot())
  }
}
