$ErrorActionPreference = 'Stop'
$projectPath = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot 'knowledge-graph.json'))) {
    throw 'Knowledge graph not found in .ua.'
}
Set-Location -LiteralPath $projectPath
& npx.cmd --yes 'https://github.com/Egonex-AI/Understand-Anything/releases/download/v2.9.8/understand-anything-viewer.tgz' $projectPath
exit $LASTEXITCODE
