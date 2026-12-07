const { spawnSync } = require('node:child_process')
const path = require('node:path')
const electron = require(require.resolve('electron', { paths: [process.cwd()] }))
const clean = { ...process.env }
for (const name of Object.keys(clean)) {
  if (/^(ELECTRON_RUN_AS_NODE|ELECTRON_NO_ATTACH_CONSOLE|CHROME_CRASHPAD_PIPE_NAME|NODE_OPTIONS)$/i.test(name)) delete clean[name]
}
const os = require('node:os')
const fs = require('node:fs')
const asciiElectron = path.join(os.tmpdir(), 'VnSearch-Electron-baa630bd', 'electron.exe')
if (fs.existsSync(asciiElectron)) {
 const result = spawnSync(asciiElectron, ['--version'], { env: clean, encoding:'utf8', timeout:10000, windowsHide:true })
 console.log(JSON.stringify({label:'existing ASCII runtime copy',status:result.status,stdout:result.stdout,stderr:result.stderr}))
}
const completeCopy = path.join(os.tmpdir(), 'coccoc-plus-electron-startup-probe')
fs.cpSync(path.dirname(electron), completeCopy, { recursive:true })
const completeResult = spawnSync(path.join(completeCopy,'electron.exe'), ['--version'], { env:clean, encoding:'utf8', timeout:10000, windowsHide:true })
console.log(JSON.stringify({label:'complete ASCII runtime copy', status:completeResult.status,stdout:completeResult.stdout,stderr:completeResult.stderr}))
const unicodeCopy = path.join(os.tmpdir(), 'coccoc-plus-electron-kì-probe')
if (path.dirname(completeCopy) !== os.tmpdir() || path.dirname(unicodeCopy) !== os.tmpdir()) throw Error('Unexpected probe directory')
fs.renameSync(completeCopy, unicodeCopy)
try {
 const unicodeResult = spawnSync(path.join(unicodeCopy,'electron.exe'), ['--version'], { env:clean, encoding:'utf8', timeout:10000, windowsHide:true })
 console.log(JSON.stringify({label:'same files renamed to Unicode directory', status:unicodeResult.status,stdout:unicodeResult.stdout,stderr:unicodeResult.stderr}))
} finally { fs.renameSync(unicodeCopy, completeCopy) }
clean.ELECTRON_ENABLE_LOGGING = 'true'
clean.ELECTRON_ENABLE_STACK_DUMPING = 'true'
clean.ELECTRON_LOG_FILE = path.join(__dirname, '.electron-native.log')
for (const [label, env, args] of [
  ['inherited', process.env, ['--version']],
  ['clean environment', clean, ['--version']],
  ['skip stdio init', clean, ['--no-stdio-init', '--version']],
  ['node mode', { ...clean, ELECTRON_RUN_AS_NODE: '1' }, ['-e', 'console.log(process.versions)']]
]) {
  const result = spawnSync(electron, args, { env, encoding: 'utf8', timeout: 10000, windowsHide: true })
  console.log(JSON.stringify({ label, binary: path.basename(electron), status: result.status,
    signal: result.signal, error: result.error?.message, stdout: result.stdout, stderr: result.stderr }))
}
