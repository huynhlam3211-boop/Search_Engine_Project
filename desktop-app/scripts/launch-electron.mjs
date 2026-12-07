import { spawn } from 'node:child_process'
import { createRequire } from 'node:module'
import { dirname, join } from 'node:path'
import { electronEnvironment, prepareElectronRuntime } from './electron-runtime.mjs'

const require = createRequire(import.meta.url)

try {
  const env = electronEnvironment(process.env)
  const executable = env.ELECTRON_EXEC_PATH || require('electron')
  env.ELECTRON_EXEC_PATH = prepareElectronRuntime({ executable, env })
  // Keep electron-vite's build/watch/HMR behavior and forward its normal CLI arguments.
  const cli = join(dirname(require.resolve('electron-vite/package.json')), 'bin/electron-vite.js')
  const child = spawn(process.execPath, [cli, ...process.argv.slice(2)], {
    env,
    stdio: 'inherit',
    windowsHide: true
  })
  child.once('error', (error) => {
    console.error('[startup] Cannot start electron-vite:', error)
    process.exitCode = 1
  })
  child.once('exit', (code, signal) => {
    if (code !== 0)
      console.error(`[startup] Electron launch ended: code=${code}, signal=${signal || 'none'}`)
    process.exitCode = code ?? 1
  })
  for (const signal of ['SIGINT', 'SIGTERM']) process.once(signal, () => child.kill(signal))
} catch (error) {
  console.error('[startup] Electron runtime initialization failed:', error)
  process.exitCode = 1
}
