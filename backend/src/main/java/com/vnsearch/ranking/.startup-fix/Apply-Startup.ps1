$ErrorActionPreference = 'Stop'
$taskProject = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../../../../../../..'))
$taskChanges = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
foreach ($taskChange in $taskChanges) {
  $taskTarget = [IO.Path]::GetFullPath($taskChange.target)
  $taskSource = [IO.Path]::GetFullPath($taskChange.source)
  if (-not $taskTarget.StartsWith($taskProject + [IO.Path]::DirectorySeparatorChar)) { throw 'Target outside project' }
  if (-not $taskSource.StartsWith($PSScriptRoot + [IO.Path]::DirectorySeparatorChar)) { throw 'Source outside staging' }
  [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($taskTarget)) | Out-Null
  [IO.File]::Copy($taskSource,$taskTarget,$true)
  Write-Output $taskTarget
}
