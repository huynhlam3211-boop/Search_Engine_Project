$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'start-backend.ps1')
$success = Invoke-DockerCapture -DockerCli $env:ComSpec -Arguments @('/c', 'exit', '0')
if ($success.ExitCode -ne 0) { throw 'Native success exit code was lost.' }
$failure = Invoke-DockerCapture -DockerCli $env:ComSpec -Arguments @('/c', 'exit', '7')
if ($failure.ExitCode -ne 7) { throw 'Native failure exit code was lost.' }
$timer = [Diagnostics.Stopwatch]::StartNew()
$timeout = Invoke-DockerCapture -DockerCli (Get-Command powershell.exe).Source -Arguments @('-NoProfile', '-Command', 'Start-Sleep', '-Seconds', '2') -TimeoutMilliseconds 150
if ($timeout.ExitCode -ne -1) { throw 'Hanging native probe did not time out.' }
if ($timer.Elapsed.TotalSeconds -gt 3) { throw 'Native timeout exceeded its bounded cleanup allowance.' }
Write-Host 'PASS: native capture preserves success/failure exit codes and terminates timed-out CLI probes.'
