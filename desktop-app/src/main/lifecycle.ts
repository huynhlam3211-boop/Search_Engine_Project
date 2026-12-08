/** Remove only listeners owned by this object, including already-queued callbacks. */
export function subscribe<Args extends unknown[]>(
  emitter: NodeJS.EventEmitter,
  event: string,
  callback: (...args: Args) => void,
  once = false
): () => void {
  let disposed = false
  const listener = (...args: Args): void => {
    if (!disposed) callback(...args)
  }
  if (once) emitter.once(event, listener)
  else emitter.on(event, listener)
  return (): void => {
    if (disposed) return
    disposed = true
    emitter.removeListener(event, listener)
  }
}
