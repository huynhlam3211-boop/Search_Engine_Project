import { beforeEach, describe, expect, it, vi } from 'vitest'
import { useSearchViewStore } from './searchViewStore'

const history = vi.hoisted(() => ({ recordSearch: vi.fn() }))
vi.mock('../lib/localData', () => ({ historyApi: history }))
vi.mock('./tabStore', () => ({
  useTabStore: { getState: () => ({ tabs: [{ id: 't1', incognito: false }], activeTabId: 't1' }) }
}))
vi.mock('./settingsStore', () => ({
  useSettingsStore: { getState: () => ({ tuyChon: { luuLichSu: true } }) }
}))

beforeEach(() => {
  useSearchViewStore.setState({ query: null, mode: 'web', requestId: 0 })
  history.recordSearch.mockClear()
})

describe('search request identity', () => {
  it('starts a new request when the same query is submitted again', () => {
    const { runSearch } = useSearchViewStore.getState()
    runSearch('bóng đá')
    const first = useSearchViewStore.getState()
    runSearch('  bóng đá  ')
    const second = useSearchViewStore.getState()
    expect(second.query).toBe(first.query)
    expect(second.requestId).toBeGreaterThan(first.requestId)
    expect(second.mode).toBe('web')
  })

  it('refreshes current results without adding another search-history entry', () => {
    useSearchViewStore.getState().runSearch('công nghệ')
    useSearchViewStore.getState().setMode('images')
    const first = useSearchViewStore.getState()
    history.recordSearch.mockClear()
    first.refresh()
    const second = useSearchViewStore.getState()
    expect(second.query).toBe('công nghệ')
    expect(second.mode).toBe('images')
    expect(second.requestId).toBeGreaterThan(first.requestId)
    expect(history.recordSearch).not.toHaveBeenCalled()
  })

  it('does not invent a search request when the internal page is empty', () => {
    useSearchViewStore.getState().refresh()
    expect(useSearchViewStore.getState().requestId).toBe(0)
    expect(useSearchViewStore.getState().query).toBeNull()
  })
})
