import { test } from 'node:test'
import assert from 'node:assert/strict'
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { tmpdir } from 'node:os'
import { electronEnvironment, prepareElectronRuntime } from './electron-runtime.mjs'

const logger = { info: () => undefined, warn: () => undefined }
test('removes host Electron mode variables without changing caller or application settings', () => {
  const original = {
    ELECTRON_RUN_AS_NODE: '1',
    electron_no_attach_console: '1',
    CHROME_CRASHPAD_PIPE_NAME: 'host',
    NODE_OPTIONS: '--max-old-space-size=2048',
    API_URL: 'http://localhost:8080'
  }
  const clean = electronEnvironment(original)
  assert.deepEqual(clean, { NODE_OPTIONS: original.NODE_OPTIONS, API_URL: original.API_URL })
  assert.equal(original.ELECTRON_RUN_AS_NODE, '1')
})
test('leaves a working installed runtime and non-Windows launch alone', () => {
  assert.equal(
    prepareElectronRuntime({
      executable: '/working/electron',
      env: {},
      platform: 'win32',
      probe: () => ({ ok: true })
    }),
    '/working/electron'
  )
  assert.equal(
    prepareElectronRuntime({
      executable: '/working/electron',
      env: {},
      platform: 'linux',
      probe: () => {
        throw Error('unexpected probe')
      }
    }),
    '/working/electron'
  )
})
test('copies the entire runtime, reuses its cache, repairs missing resources and invalidates upgrades', () => {
  const scratch = mkdtempSync(join(tmpdir(), 'coccoc-startup-test-'))
  assert.equal(dirname(scratch), tmpdir())
  try {
    const source = join(scratch, 'installed')
    mkdirSync(join(source, 'resources'), { recursive: true })
    for (const name of ['electron.exe', 'icudtl.dat', 'ffmpeg.dll'])
      writeFileSync(join(source, name), name)
    writeFileSync(join(source, 'resources', 'default_app.asar'), 'resource')
    const executable = join(source, 'electron.exe')
    let copyAllowed = true
    const options = {
      executable,
      env: {},
      platform: 'win32',
      cacheRoot: join(scratch, 'cache'),
      logger,
      probe: (file) => ({ ok: file !== executable && copyAllowed, detail: 'test native failure' })
    }
    const cached = prepareElectronRuntime(options)
    assert.equal(
      readFileSync(join(cached, '..', 'resources', 'default_app.asar'), 'utf8'),
      'resource'
    )
    assert.equal(prepareElectronRuntime(options), cached)
    rmSync(join(cached, '..', 'icudtl.dat'))
    assert.equal(prepareElectronRuntime(options), cached)
    assert.equal(readFileSync(join(cached, '..', 'icudtl.dat'), 'utf8'), 'icudtl.dat')
    writeFileSync(executable, 'new runtime version')
    assert.notEqual(prepareElectronRuntime(options), cached)
    copyAllowed = false
    assert.throws(() => prepareElectronRuntime(options), /cannot start/)
  } finally {
    rmSync(scratch, { recursive: true, force: true })
  }
})
