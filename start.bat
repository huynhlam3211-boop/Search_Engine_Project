@echo off
REM Start Docker backend, wait for API readiness, then run the local Electron UI.
setlocal
cd /d "%~dp0"

where powershell.exe >nul 2>nul
if errorlevel 1 (echo [ERROR] Windows PowerShell is required. & goto :fail)
where node >nul 2>nul
if errorlevel 1 (echo [ERROR] Node.js is missing. Install it from https://nodejs.org & goto :fail)
where npm.cmd >nul 2>nul
if errorlevel 1 (echo [ERROR] npm is missing. Reinstall Node.js and reopen the terminal. & goto :fail)

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start-backend.ps1" -ProjectRoot "%~dp0."
if errorlevel 1 goto :fail

cd /d "%~dp0desktop-app"
if errorlevel 1 (echo [ERROR] Cannot open the desktop-app directory. & goto :fail)
echo [4/5] Checking desktop dependencies and Electron...
if not exist "node_modules\zustand" (
    echo [DESKTOP] Installing npm dependencies...
    call npm.cmd install --no-audit --no-fund
    if errorlevel 1 (echo [ERROR] npm install failed. Check the network and npm output above. & goto :fail)
)
if not exist "node_modules\electron\dist\electron.exe" (
    echo [DESKTOP] Downloading the Electron runtime...
    node node_modules\electron\install.js
    if errorlevel 1 (echo [ERROR] Electron installation failed. Check the network and output above. & goto :fail)
)
if not exist "node_modules\electron\dist\electron.exe" (echo [ERROR] Electron runtime is still missing. & goto :fail)

echo [5/5] Opening the Electron application...
echo API: http://localhost:8080/api/search?q=may+tinh   ^|   Stop services: stop.bat
call npm.cmd run dev
if errorlevel 1 (echo [ERROR] Electron startup failed. Review the [startup] messages above. & goto :fail)
endlocal
exit /b 0

:fail
echo.
echo [ERROR] Startup did not complete. Existing data and Docker volumes were kept.
if not defined CI pause
endlocal
exit /b 1
