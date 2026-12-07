# browser-app

An Electron application with React and TypeScript

## Recommended IDE Setup

- [VSCode](https://code.visualstudio.com/) + [ESLint](https://marketplace.visualstudio.com/items?itemName=dbaeumer.vscode-eslint) + [Prettier](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode)

## Project Setup

### Install

```bash
$ npm install
```

### Development

```bash
$ npm run dev
```

### Build

```bash
# For windows
$ npm run build:win

# For macOS
$ npm run build:mac

# For Linux
$ npm run build:linux
```

## Starting and troubleshooting

Run `npm start` for a fresh production preview (main, preload and renderer are built first).
Run `npm run dev` for the development server with hot reload. The backend should already
be listening on port 8080; starting the desktop does not start a crawl.

Both commands use `scripts/launch-electron.mjs`. It removes inherited
`ELECTRON_RUN_AS_NODE`, `ELECTRON_NO_ATTACH_CONSOLE` and host Crashpad pipe variables.
On Windows, it probes the installed Electron binary with `--version` before launching.
If native startup fails, it copies the **complete installed runtime** (DLLs, ICU data,
snapshots, locales and resources) to a fingerprinted directory under
`%TEMP%/coccoc-plus-electron`, verifies the copied files, probes again, and sets
electron-vite's `ELECTRON_EXEC_PATH` for that launch. Subsequent launches reuse that
cache; changes to the installed runtime or missing cache files trigger a fresh copy.

This handles the observed native `0x80000003` failure from the original runtime directory
without altering folder ACLs, changing the Electron version, or disabling Chromium's sandbox.
An identical complete copy ran successfully even from a Unicode directory, so the accented
project name is not the cause. A copy of only electron.exe will fail to find ICU/resources.

Failures print a `[startup]` diagnostic and return a nonzero exit code.
Application initialization failures are also logged from the main process.
There is no single-instance lock in this application.

Validation:

```powershell
npm run test:startup
npm test
npm run typecheck
npm run lint
```
