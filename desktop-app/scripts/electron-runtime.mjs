/* eslint @typescript-eslint/explicit-function-return-type: "off" -- This Node launcher is plain JavaScript. */
import { createHash } from 'node:crypto'
import { cpSync, existsSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { basename, dirname, join, relative } from 'node:path'
import { spawnSync } from 'node:child_process'

export function electronEnvironment(parent) {
  const env = { ...parent }
  // These select the host editor's Node mode/console/crash reporter, not this app's.
  for (const name of Object.keys(env)) {
    if (
      /^(ELECTRON_RUN_AS_NODE|ELECTRON_NO_ATTACH_CONSOLE|CHROME_CRASHPAD_PIPE_NAME)$/i.test(name)
    ) {
      delete env[name]
    }
  }
  return env
}

export function probeRuntime(executable, env) {
  const result = spawnSync(executable, ['--version'], {
    env,
    encoding: 'utf8',
    timeout: 10000,
    windowsHide: true
  })
  return {
    ok: result.status === 0 && /v\d+\.\d+\.\d+/.test(result.stdout || ''),
    detail:
      result.error?.message ||
      result.stderr?.trim() ||
      `exit ${result.status === null ? result.signal : `0x${(result.status >>> 0).toString(16)}`}`
  }
}

function runtimeFiles(directory, root = directory) {
  return readdirSync(directory, { withFileTypes: true })
    .sort((a, b) => a.name.localeCompare(b.name))
    .flatMap((entry) => {
      const file = join(directory, entry.name)
      if (entry.name.endsWith('.log')) return [] // Native crash logs are not runtime inputs.
      if (entry.isDirectory()) return runtimeFiles(file, root)
      if (!entry.isFile()) throw new Error(`Unexpected runtime entry: ${file}`)
      const stat = statSync(file)
      return [{ path: relative(root, file), size: stat.size, mtime: stat.mtimeMs }]
    })
}

function sha256(file) {
  return createHash('sha256').update(readFileSync(file)).digest('hex')
}

export function prepareElectronRuntime({
  executable,
  env,
  platform = process.platform,
  cacheRoot = join(tmpdir(), 'coccoc-plus-electron'),
  probe = probeRuntime,
  logger = console
}) {
  if (platform !== 'win32') return executable
  const installed = probe(executable, env)
  if (installed.ok) return executable
  logger.warn(`[startup] Installed Electron runtime failed its probe (${installed.detail}).`)
  const source = dirname(executable)
  const files = runtimeFiles(source)
  const fingerprint = createHash('sha256')
    .update(source)
    .update(JSON.stringify(files))
    .digest('hex')
  const cache = join(cacheRoot, fingerprint.slice(0, 20))
  const cachedExecutable = join(cache, basename(executable))
  const marker = join(cache, '.verified-runtime.json')
  let complete = false
  try {
    const saved = JSON.parse(readFileSync(marker, 'utf8'))
    complete =
      saved.fingerprint === fingerprint &&
      files.every(
        (file) =>
          existsSync(join(cache, file.path)) && statSync(join(cache, file.path)).size === file.size
      )
  } catch {
    /* Missing/incomplete cache is repaired from the installed package. */
  }
  if (!complete || !probe(cachedExecutable, env).ok) {
    logger.info(
      '[startup] Preparing a complete Electron runtime copy in the user temporary cache...'
    )
    cpSync(source, cache, { recursive: true, force: true })
    // Copy every DLL, ICU data, snapshot, locale and resource; an exe-only copy cannot boot.
    for (const file of files) {
      if (sha256(join(source, file.path)) !== sha256(join(cache, file.path))) {
        throw new Error(`Electron runtime copy verification failed: ${file.path}`)
      }
    }
    const copied = probe(cachedExecutable, env)
    if (!copied.ok)
      throw new Error(`Electron cannot start from installed or cached runtime: ${copied.detail}`)
    writeFileSync(marker, JSON.stringify({ fingerprint }))
  }
  logger.info(`[startup] Using verified Electron runtime: ${cachedExecutable}`)
  return cachedExecutable
}
