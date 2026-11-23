# dsh-local.ps1 — lance le TUI DSH local-win sur Windows, branché sur Hauru.
# Usage :
#   .\dsh-local.ps1
#   .\dsh-local.ps1 -Workspace C:\Users\denst02\gits\Qtrinet
[CmdletBinding()]
param(
    [string]$Workspace = (Get-Location).Path,
    [string]$ServerUrl = 'http://192.168.1.101:8000',
    [string]$ApiKey = 'hauru-local'
)
$ErrorActionPreference = 'Stop'

try {
    $health = Invoke-RestMethod -Uri "$ServerUrl/health" -TimeoutSec 5
    if ($health.status -ne 'ok') { throw "status $($health.status)" }
} catch {
    Write-Error "Serveur Hauru injoignable ($ServerUrl) : $($_.Exception.Message)"
    Write-Error "Démarre-le sur Hauru : HOST=0.0.0.0 HAURU_LOCAL_KEY=$ApiKey tools/agent-local/serve.sh qwen3"
    exit 1
}

if (-not (Get-Command dsh -ErrorAction SilentlyContinue)) {
    Write-Error "dsh absent : lance d'abord install.ps1."
    exit 1
}

if (-not (Test-Path $Workspace)) {
    Write-Error "Workspace introuvable : $Workspace"
    exit 1
}

Set-Location $Workspace
Write-Host "dsh local-win — modèle sur $ServerUrl, workspace $Workspace" -ForegroundColor Cyan
& dsh local-win
exit $LASTEXITCODE
