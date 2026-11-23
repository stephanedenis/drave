# install.ps1 — installe DSH + le TUI et le profil `local-win` sur Windows.
# Usage :
#   .\install.ps1
#   .\install.ps1 -ServerUrl http://192.168.1.101:8000 -ApiKey hauru-local
#   .\install.ps1 -ConfigureVsCode
[CmdletBinding()]
param(
    [string]$ServerUrl = 'http://192.168.1.101:8000',
    [string]$ApiKey = 'hauru-local',
    [switch]$ConfigureVsCode
)
$ErrorActionPreference = 'Stop'
$modelId = 'qwen3-30b-a3b'

Write-Host '== Node.js ==' -ForegroundColor Cyan
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    throw "Node.js 22.19+ requis : winget install OpenJS.NodeJS.LTS"
}
$nodeVersion = (& node -v).TrimStart('v')
if ([version]$nodeVersion -lt [version]'22.19') {
    throw "Node $nodeVersion trop ancien (>= 22.19 requis)."
}
Write-Host "Node $nodeVersion OK"

Write-Host '== DSH CLI ==' -ForegroundColor Cyan
& npm install -g '@deepseek-ai/dsh@0.2.0-rc.2'
if ($LASTEXITCODE -ne 0) { throw 'npm install -g @deepseek-ai/dsh a échoué.' }
& corepack enable 2>$null
& dsh --version
if ($LASTEXITCODE -ne 0) { throw "dsh introuvable après l'installation (PATH ?)." }

Write-Host '== Profil local-win ==' -ForegroundColor Cyan
$dst = Join-Path $env:USERPROFILE '.dsh\profiles\local-win'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item -Recurse -Force (Join-Path $PSScriptRoot 'profile\*') $dst
$patchPath = Join-Path $dst 'cordis.patch.yml'
$patch = Get-Content -Raw $patchPath
$patch = $patch.Replace('http://192.168.1.101:8000', $ServerUrl).Replace('Bearer hauru-local', "Bearer $ApiKey")
[System.IO.File]::WriteAllText($patchPath, $patch, (New-Object System.Text.UTF8Encoding($false)))
Write-Host "profil écrit dans $dst"

Write-Host '== Dépendances du profil (pnpm) ==' -ForegroundColor Cyan
& dsh plugin --profile local-win install
if ($LASTEXITCODE -ne 0) { throw 'dsh plugin --profile local-win install a échoué (pnpm absent ?).' }

Write-Host '== Outils Windows ==' -ForegroundColor Cyan
if (-not (Get-Command pwsh -ErrorAction SilentlyContinue)) {
    Write-Warning "PowerShell 7 absent : le tool pwsh en a besoin. winget install --id Microsoft.PowerShell"
}
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Warning 'Git absent : installez Git for Windows (git, bash optionnel).'
}

Write-Host '== Test du serveur Hauru ==' -ForegroundColor Cyan
try {
    $headers = @{ Authorization = "Bearer $ApiKey" }
    $models = Invoke-RestMethod -Uri "$ServerUrl/v1/models" -Headers $headers -TimeoutSec 5
    $serverModel = $models.data[0].id
    $body = @{ model = $serverModel; messages = @(@{ role = 'user'; content = 'Dis OK' }); max_tokens = 8 } | ConvertTo-Json -Depth 5
    $chat = Invoke-RestMethod -Uri "$ServerUrl/v1/chat/completions" -Method Post -Headers $headers -ContentType 'application/json' -Body $body -TimeoutSec 120
    Write-Host "OK : $serverModel -> $($chat.choices[0].message.content)" -ForegroundColor Green
} catch {
    Write-Warning "Serveur Hauru injoignable ou clé refusée : $($_.Exception.Message)"
    Write-Warning "Vérifie HOST=0.0.0.0, HAURU_LOCAL_KEY, le firewall, et que le serveur tourne."
}

if ($ConfigureVsCode) {
    Write-Host '== VS Code Copilot ==' -ForegroundColor Cyan
    $settingsPath = Join-Path $env:APPDATA 'Code\User\settings.json'
    if (Test-Path $settingsPath) {
        try {
            $settings = Get-Content -Raw $settingsPath | ConvertFrom-Json
            $values = [ordered]@{
                'github.copilot.llm-gateway.serverUrl'               = $ServerUrl
                'github.copilot.llm-gateway.apiKey'                  = $ApiKey
                'github.copilot.llm-gateway.modelContextWindows'     = @{ $modelId = 32768 }
                'github.copilot.llm-gateway.defaultMaxTokens'        = 32768
                'github.copilot.llm-gateway.defaultMaxOutputTokens'  = 4096
                'github.copilot.llm-gateway.enableToolCalling'       = $true
                'github.copilot.llm-gateway.parallelToolCalling'     = $false
                'github.copilot.llm-gateway.agentTemperature'        = 0.2
                'github.copilot.llm-gateway.requestTimeout'          = 600000
                'github.copilot.llm-gateway.enableImageInput'        = $false
            }
            foreach ($k in $values.Keys) {
                $settings | Add-Member -NotePropertyName $k -NotePropertyValue $values[$k] -Force
            }
            [System.IO.File]::WriteAllText($settingsPath, ($settings | ConvertTo-Json -Depth 20), (New-Object System.Text.UTF8Encoding($false)))
            Write-Host "settings.json mis à jour (sauvegarde conseillée)."
        } catch {
            Write-Warning "settings.json non modifié (JSONC ?) : colle manuellement settings.snippet.json."
        }
    } else {
        Write-Warning "settings.json introuvable : $settingsPath"
    }
}

Write-Host ''
Write-Host 'Prochaine étape :' -ForegroundColor Cyan
Write-Host "  .\dsh-local.ps1 -Workspace <ton-repo>"
Write-Host "  puis, dans VS Code : 'GitHub Copilot LLM Gateway: Test Server Connection' + 'Refresh Models'."
