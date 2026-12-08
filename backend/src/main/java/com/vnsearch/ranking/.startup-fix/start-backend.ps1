[CmdletBinding()]
param(
    [string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot),
    [ValidateRange(1, 3600)][int]$DockerTimeoutSeconds = 120,
    [ValidateRange(1, 3600)][int]$BackendTimeoutSeconds = 240
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Find-DockerDesktop {
    param([string]$DockerCli)
    $candidates = @(
        (Join-Path $env:ProgramFiles 'Docker\Docker\Docker Desktop.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\DockerDesktop\Docker Desktop.exe'),
        (Join-Path $env:LOCALAPPDATA 'Docker\Docker Desktop.exe'),
        ([IO.Path]::GetFullPath((Join-Path (Split-Path -Parent $DockerCli) '..\..\Docker Desktop.exe')))
    )
    foreach ($key in @(
        'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Docker Desktop',
        'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Docker Desktop'
    )) {
        $entry = Get-ItemProperty -LiteralPath $key -ErrorAction SilentlyContinue
        if ($null -ne $entry -and $entry.PSObject.Properties['InstallLocation'] -and $entry.InstallLocation) {
            $candidates += Join-Path $entry.InstallLocation 'Docker Desktop.exe'
        }
    }
    foreach ($candidate in $candidates) {
        if (Test-Path -LiteralPath $candidate -PathType Leaf) { return $candidate }
    }
    return $null
}

function Invoke-DockerCapture {
    param([string]$DockerCli, [string[]]$Arguments, [int]$TimeoutMilliseconds = 10000)
    # All arguments used here are fixed Docker tokens or hex container IDs, never shell text.
    foreach ($argument in $Arguments) {
        if ($argument -match '[\s"]') { throw 'Unexpected whitespace/quote in an internal Docker argument.' }
    }
    $info = New-Object Diagnostics.ProcessStartInfo
    $info.FileName = $DockerCli
    $info.Arguments = $Arguments -join ' '
    $info.WorkingDirectory = (Get-Location).Path
    $info.UseShellExecute = $false
    $info.CreateNoWindow = $true
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $process = New-Object Diagnostics.Process
    $process.StartInfo = $info
    try {
        [void]$process.Start()
        $stdout = $process.StandardOutput.ReadToEndAsync()
        $stderr = $process.StandardError.ReadToEndAsync()
        if (-not $process.WaitForExit([Math]::Max(1, $TimeoutMilliseconds))) {
            $process.Kill() # Only this timed-out CLI probe, never Docker Desktop or the daemon.
            [void]$process.WaitForExit(1000)
            return [pscustomobject]@{ ExitCode = -1; Output = ''; Error = 'Docker CLI probe timed out.' }
        }
        return [pscustomobject]@{
            ExitCode = $process.ExitCode
            Output = $stdout.GetAwaiter().GetResult().Trim()
            Error = $stderr.GetAwaiter().GetResult().Trim()
        }
    } finally { $process.Dispose() }
}

function Wait-ForCondition {
    param(
        [scriptblock]$Condition, [int]$TimeoutSeconds,
        [scriptblock]$Clock = { [Diagnostics.Stopwatch]::GetTimestamp() / [double][Diagnostics.Stopwatch]::Frequency },
        [scriptblock]$Sleep = { param($Milliseconds) [Threading.Thread]::Sleep($Milliseconds) }
    )
    $deadline = (& $Clock) + $TimeoutSeconds
    while ($true) {
        $remaining = [int][Math]::Floor(($deadline - (& $Clock)) * 1000)
        if ($remaining -le 0) { return $false }
        if (& $Condition $remaining) { return $true }
        $remaining = [int][Math]::Floor(($deadline - (& $Clock)) * 1000)
        if ($remaining -gt 0) { & $Sleep ([Math]::Min(2000, $remaining)) }
    }
}

function Test-PortListening {
    param([int]$Port)
    return @([Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners() |
        Where-Object { $_.Port -eq $Port }).Count -gt 0
}

function Test-ComposeOwnsPort {
    param([string]$DockerCli, [int]$Port)
    $ids = Invoke-DockerCapture $DockerCli @('compose', 'ps', '--status', 'running', '-q', 'backend')
    if ($ids.ExitCode -ne 0) { throw "Cannot identify the existing Compose backend: $($ids.Error)" }
    foreach ($id in ($ids.Output -split '\s+' | Where-Object { $_ })) {
        if ($id -notmatch '^[a-f0-9]+$') { throw 'Docker returned an invalid container ID.' }
        $ports = Invoke-DockerCapture $DockerCli @('port', $id, '8080/tcp')
        if ($ports.ExitCode -eq 0 -and $ports.Output -match "(?m):$Port\s*$") { return $true }
    }
    return $false
}

function Assert-BackendPortAvailable {
    param([string]$DockerCli)
    if (-not (Test-PortListening 8080)) { return }
    if (Test-ComposeOwnsPort $DockerCli 8080) {
        Write-Host '[PORT] 8080 belongs to this Compose backend; it can be reused.'
        return
    }
    $owners = @(Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue |
        Select-Object -ExpandProperty OwningProcess -Unique)
    $detail = if ($owners.Count) { " PID(s): $($owners -join ',')." } else { '' }
    throw "Port 8080 is already used by another application.$detail Stop that application before running start.bat. No process was stopped."
}

function Test-BackendReady {
    param([int]$RemainingMilliseconds)
    try {
        $timeout = [Math]::Max(1, [Math]::Min(3, [Math]::Floor($RemainingMilliseconds / 1000)))
        $health = Invoke-RestMethod -Uri 'http://localhost:8080/api/health' -TimeoutSec $timeout
        return $health.status -eq 'UP' -and $health.indexedDocuments -gt 0
    } catch { return $false }
}

function Start-CocCocBackend {
    param([string]$Root, [int]$EngineTimeout = 120, [int]$HealthTimeout = 240)
    Push-Location -LiteralPath $Root
    try {
        $docker = Get-Command docker.exe -ErrorAction SilentlyContinue
        if ($null -eq $docker) { throw 'Docker CLI was not found. Install Docker Desktop, then reopen your terminal.' }
        $desktop = Find-DockerDesktop $docker.Source
        if (-not $desktop) { throw 'Docker Desktop is not installed or its executable could not be found. Install Docker Desktop for Windows.' }
        $compose = Invoke-DockerCapture $docker.Source @('compose', 'version')
        if ($compose.ExitCode -ne 0) { throw "Docker Compose is unavailable: $($compose.Error)" }

        Write-Host '[1/5] Checking Docker Engine...'
        $engine = Invoke-DockerCapture $docker.Source @('info', '--format', '{{.OSType}}') 5000
        if ($engine.ExitCode -ne 0) {
            Write-Host "[DOCKER] Engine unavailable. Starting Docker Desktop and waiting up to $EngineTimeout seconds..."
            Start-Process -FilePath $desktop -WindowStyle Hidden | Out-Null
            $ready = Wait-ForCondition -TimeoutSeconds $EngineTimeout -Condition {
                param($remaining)
                $probe = Invoke-DockerCapture $docker.Source @('info', '--format', '{{.OSType}}') ([Math]::Min(5000, $remaining))
                return $probe.ExitCode -eq 0
            }
            if (-not $ready) {
                throw "Docker Engine was not ready within $EngineTimeout seconds. Open Docker Desktop and check WSL/engine startup. The selected DOCKER_HOST/DOCKER_CONTEXT was preserved."
            }
            $engine = Invoke-DockerCapture $docker.Source @('info', '--format', '{{.OSType}}') 5000
        }
        if ($engine.ExitCode -ne 0) { throw "Docker Engine stopped responding: $($engine.Error)" }
        if ($engine.Output -ne 'linux') { throw 'This Compose project needs Linux containers. Switch Docker Desktop to Linux containers and retry.' }
        Write-Host '[DOCKER] Engine is ready.'

        Write-Host '[2/5] Checking port 8080...'
        Assert-BackendPortAvailable $docker.Source
        Write-Host '[3/5] Building/starting the backend service...'
        # Preserve Compose files, project name, .env, bind mounts and environment overrides.
        # Explicitly start backend only; never enable the crawl profile.
        & $docker.Source compose up -d --build --wait --wait-timeout $HealthTimeout backend
        if ($LASTEXITCODE -ne 0) {
            & $docker.Source compose logs --tail 80 backend
            throw 'Backend startup failed. Review the Compose/build logs above; data and volumes were retained.'
        }
        Write-Host '[BACKEND] Verifying http://localhost:8080/api/health...'
        if (-not (Wait-ForCondition -TimeoutSeconds $HealthTimeout -Condition { param($remaining) Test-BackendReady $remaining })) {
            & $docker.Source compose logs --tail 80 backend
            throw "Backend did not become ready within $HealthTimeout seconds. Check /api/health and docker compose logs backend."
        }
        Write-Host '[BACKEND] Ready: API is UP and the search index is available.'
    } finally { Pop-Location }
}

# Dot-source for deterministic tests without launching Docker or starting containers.
if ($MyInvocation.InvocationName -ne '.') {
    try {
        Start-CocCocBackend $ProjectRoot $DockerTimeoutSeconds $BackendTimeoutSeconds
        exit 0
    } catch {
        Write-Host "[ERROR] $($_.Exception.Message)" -ForegroundColor Red
        exit 1
    }
}
