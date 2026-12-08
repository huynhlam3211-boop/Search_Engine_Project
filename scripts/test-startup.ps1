param([string]$Helper = (Join-Path $PSScriptRoot 'start-backend.ps1'))
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$script:passed = 0

function Assert-True($Value, [string]$Message) {
    if (-not $Value) { throw "Assertion failed: $Message" }
}
function Assert-Throws([scriptblock]$Action, [string]$Pattern) {
    $caught = $null
    try { & $Action } catch { $caught = $_ }
    Assert-True ($null -ne $caught) "Expected error matching $Pattern"
    Assert-True ($caught.Exception.Message -match $Pattern) "Unexpected error: $($caught.Exception.Message)"
}
function Test-Case([string]$Name, [scriptblock]$Body) {
    & $Body
    $script:passed++
    Write-Host "PASS: $Name"
}

# Every scenario gets a fresh function scope; no real Docker/desktop process is started.
$stubs = {
    $script:state = [pscustomobject]@{
        Installed = $true; Cli = $true; InitialEngine = $true; EngineType = 'linux'
        EngineReady = $true; HealthReady = $true; UpExit = 0
        Launches = 0; InfoCalls = 0; Waits = @(); Commands = @()
    }
    function Get-Command { param($Name, $ErrorAction)
        if ($script:state.Cli) { return [pscustomobject]@{ Source = 'Invoke-ComposeStub' } }
        return $null
    }
    function Find-DockerDesktop { param($DockerCli)
        if ($script:state.Installed) { return 'C:\Docker\Docker Desktop.exe' }
        return $null
    }
    function Invoke-DockerCapture { param($DockerCli, $Arguments, $TimeoutMilliseconds = 10000)
        if ($Arguments[0] -eq 'info') {
            $script:state.InfoCalls++
            if ($script:state.InfoCalls -eq 1 -and -not $script:state.InitialEngine) {
                return [pscustomobject]@{ExitCode=1;Output='';Error='pipe unavailable'}
            }
            return [pscustomobject]@{ExitCode=0;Output=$script:state.EngineType;Error=''}
        }
        return [pscustomobject]@{ExitCode=0;Output='compose v2';Error=''}
    }
    function Start-Process { param($FilePath, $WindowStyle)
        Assert-True ($WindowStyle -eq 'Hidden') 'Docker Desktop must launch as a background helper'
        $script:state.Launches++
    }
    function Wait-ForCondition { param($Condition, $TimeoutSeconds)
        $script:state.Waits += $TimeoutSeconds
        if ($script:state.Launches -gt 0 -and $script:state.Waits.Count -eq 1) {
            if (-not $script:state.EngineReady) { return $false }
            return & $Condition 5000
        }
        if (-not $script:state.HealthReady) { return $false }
        return & $Condition 5000
    }
    function Assert-BackendPortAvailable { param($DockerCli) }
    function Test-BackendReady { param($RemainingMilliseconds) return $true }
    function Invoke-ComposeStub {
        $script:state.Commands += ,@($args)
        $global:LASTEXITCODE = if ($args[1] -eq 'up') { $script:state.UpExit } else { 0 }
    }
}

Test-Case 'engine wait stops exactly at 120 seconds, including probe time' {
    . $Helper
    $clockState = [pscustomobject]@{Seconds=0.0;Calls=0;MaximumBudget=0}
    $ready = Wait-ForCondition -TimeoutSeconds 120 -Clock { $clockState.Seconds } -Sleep {
        param($ms) $clockState.Seconds += $ms / 1000.0
    } -Condition {
        param($remaining) $clockState.Calls++; $clockState.MaximumBudget = [Math]::Max($clockState.MaximumBudget,$remaining)
        $clockState.Seconds += [Math]::Min(5000,$remaining) / 1000.0
        return $false
    }
    Assert-True (-not $ready) 'timeout must fail'
    Assert-True ($clockState.Seconds -eq 120) "deadline exceeded: $($clockState.Seconds)"
    Assert-True ($clockState.Calls -gt 1 -and $clockState.MaximumBudget -eq 120000) 'polling budget is bounded'
}
Test-Case 'engine wait returns as soon as readiness succeeds' {
    . $Helper
    $clockState = [pscustomobject]@{Seconds=0.0;Calls=0}
    $ready = Wait-ForCondition -TimeoutSeconds 120 -Clock { $clockState.Seconds } -Sleep {
        param($ms) $clockState.Seconds += $ms / 1000.0
    } -Condition { param($remaining) $clockState.Calls++; return $clockState.Calls -eq 3 }
    Assert-True ($ready -and $clockState.Seconds -eq 4) 'ready engine should not wait for the deadline'
}
Test-Case 'stopped engine launches Docker Desktop and starts backend only' {
    . $Helper; . $stubs
    $script:state.InitialEngine = $false
    $originalContext = $env:DOCKER_CONTEXT
    Start-CocCocBackend (Get-Location).Path
    Assert-True ($script:state.Launches -eq 1) 'Desktop should start once'
    Assert-True ($script:state.Waits[0] -eq 120) 'engine deadline must default to 120 seconds'
    Assert-True (($script:state.Commands[0] -join ' ') -eq 'compose up -d --build --wait --wait-timeout 240 backend') 'must preserve backend build and avoid crawl service'
    Assert-True ($env:DOCKER_CONTEXT -eq $originalContext) 'Docker context environment changed'
}
Test-Case 'running engine is reused without relaunching Docker Desktop' {
    . $Helper; . $stubs
    Start-CocCocBackend (Get-Location).Path
    Assert-True ($script:state.Launches -eq 0) 'running engine must be reused'
}
Test-Case 'missing Docker CLI stops startup' {
    . $Helper; . $stubs; $script:state.Cli = $false
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'Docker CLI was not found'
    Assert-True ($script:state.Commands.Count -eq 0) 'must not start containers'
}
Test-Case 'missing Docker Desktop stops startup' {
    . $Helper; . $stubs; $script:state.Installed = $false
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'Docker Desktop is not installed'
    Assert-True ($script:state.Commands.Count -eq 0) 'must not start containers'
}
Test-Case 'Docker timeout reports failure without starting backend' {
    . $Helper; . $stubs; $script:state.InitialEngine = $false; $script:state.EngineReady = $false
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'within 120 seconds'
    Assert-True ($script:state.Commands.Count -eq 0) 'backend must not start before engine readiness'
}
Test-Case 'Windows-container engine reports required Linux mode' {
    . $Helper; . $stubs; $script:state.EngineType = 'windows'
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'Linux containers'
}
Test-Case 'external port 8080 conflict aborts without killing a process' {
    . $Helper
    function Test-PortListening { param($Port) return $true }
    function Test-ComposeOwnsPort { param($DockerCli, $Port) return $false }
    function Get-NetTCPConnection { param($LocalPort,$State,$ErrorAction) [pscustomobject]@{OwningProcess=12345} }
    Assert-Throws { Assert-BackendPortAvailable 'docker.exe' } 'already used.*12345'
}
Test-Case 'port owned by the current Compose backend can be reused' {
    . $Helper
    function Test-PortListening { param($Port) return $true }
    function Test-ComposeOwnsPort { param($DockerCli, $Port) return $true }
    Assert-BackendPortAvailable 'docker.exe'
}
Test-Case 'container ownership is checked against this Compose backend and published port' {
    . $Helper
    function Invoke-DockerCapture { param($DockerCli, $Arguments, $TimeoutMilliseconds)
        if ($Arguments[0] -eq 'compose') { return [pscustomobject]@{ExitCode=0;Output='abc123';Error=''} }
        Assert-True (($Arguments -join ' ') -eq 'port abc123 8080/tcp') 'must inspect the backend port'
        return [pscustomobject]@{ExitCode=0;Output="0.0.0.0:8080`n[::]:8080";Error=''}
    }
    Assert-True (Test-ComposeOwnsPort 'docker.exe' 8080) 'existing backend mapping should be recognized'
}
Test-Case 'HTTP health requires UP status and a nonempty index' {
    . $Helper
    $script:documents = 0
    function Invoke-RestMethod { param($Uri,$TimeoutSec)
        Assert-True ($Uri -eq 'http://localhost:8080/api/health') 'must check the real API endpoint'
        return [pscustomobject]@{status='UP';indexedDocuments=$script:documents}
    }
    Assert-True (-not (Test-BackendReady 5000)) 'empty index is not ready'
    $script:documents = 40
    Assert-True (Test-BackendReady 5000) 'ready index should be accepted'
}
Test-Case 'backend build failure prints logs and does not continue to readiness' {
    . $Helper; . $stubs; $script:state.UpExit = 17
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'Backend startup failed'
    Assert-True (($script:state.Commands[1] -join ' ') -eq 'compose logs --tail 80 backend') 'must show backend logs'
    Assert-True ($script:state.Waits.Count -eq 0) 'must not continue after build failure'
}
Test-Case 'API readiness timeout prints logs and fails' {
    . $Helper; . $stubs; $script:state.HealthReady = $false
    Assert-Throws { Start-CocCocBackend (Get-Location).Path } 'Backend did not become ready'
    Assert-True (($script:state.Commands[1] -join ' ') -eq 'compose logs --tail 80 backend') 'must show backend logs'
}
Write-Host "$script:passed startup regression checks passed."
