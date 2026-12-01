# retirer-v4.ps1 — vérifie et retire les restes de DeepSeek V4 sur le poste Windows.
#
# Contexte : le retrait du V4 Pro appliqué sur Hauru le 23/11 n'a pas été propagé
# au VS Code Windows. Les clés `chat.utilityModel` / `chat.utilitySmallModel`
# appelent V4 Pro à chaque titre ou résumé Copilot — c'est l'appel résiduel que
# la page d'usage montre encore.
#
# Usage :
#   pwsh -File retirer-v4.ps1          # rapport seul, aucune écriture
#   pwsh -File retirer-v4.ps1 -Fix     # sauvegarde puis retire les clés d'utilité
[CmdletBinding()]
param([switch]$Fix)

$ErrorActionPreference = 'Stop'
$constats = [System.Collections.Generic.List[string]]::new()
$aCorriger = $false
$aUtiles = $false

function Test-V4([string]$texte) {
    return ($texte -match 'deepseek[-/]v4') -or ($texte -match 'deepseek-chat')
}

# 1. Réglages VS Code : les deux clés d'utilité qui appelaient le Pro.
$reglages = Join-Path $env:APPDATA 'Code\User\settings.json'
if (Test-Path -LiteralPath $reglages) {
    $lignes = @(Get-Content -LiteralPath $reglages)
    $utiles = @($lignes | Where-Object { $_ -match '"(chat\.utilityModel|chat\.utilitySmallModel)"' })
    if ($utiles.Count -gt 0) {
        $aCorriger = $true
        $aUtiles = $true
        $constats.Add("settings.json : $($utiles.Count) clé(s) d'utilité Copilot (V4 Pro à chaque titre/résumé)")
        foreach ($l in $utiles) { $constats.Add("    $($l.Trim())") }
        if ($Fix) {
            $bak = "$reglages.bak-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
            Copy-Item -LiteralPath $reglages -Destination $bak
            $gardees = @($lignes | Where-Object { $_ -notmatch '"(chat\.utilityModel|chat\.utilitySmallModel)"' })
            [System.IO.File]::WriteAllLines($reglages, $gardees, (New-Object System.Text.UTF8Encoding($false)))
            $constats.Add("    -> clés retirées ; sauvegarde : $bak")
        }
    } else {
        $constats.Add('settings.json : aucune clé chat.utility* (ok)')
    }
    $refs = @(Select-String -LiteralPath $reglages -Pattern 'deepseek[-/]v4|deepseek-chat' -ErrorAction SilentlyContinue |
        Where-Object { $_.Line -notmatch '"(chat\.utilityModel|chat\.utilitySmallModel)"' })
    if ($refs.Count -gt 0) {
        $aCorriger = $true
        foreach ($r in $refs) { $constats.Add("settings.json:$($r.LineNumber) $($r.Line.Trim())") }
    }
} else {
    $constats.Add("settings.json introuvable : $reglages")
}

# 2. BYOK natif : la liste des modèles personnalisés de Copilot.
$byok = Join-Path $env:APPDATA 'Code\User\chatLanguageModels.json'
if ((Test-Path -LiteralPath $byok) -and (Test-V4 (Get-Content -LiteralPath $byok -Raw))) {
    $aCorriger = $true
    $constats.Add("chatLanguageModels.json : référence V4 — corriger via « Chat: Manage Language Models »")
}

# 3. DSH local (profils, patch global, settings importé).
$dsh = Join-Path $env:USERPROFILE '.dsh'
if (Test-Path -LiteralPath $dsh) {
    $trouves = @(Get-ChildItem -LiteralPath $dsh -Recurse -File -Include *.yml,*.yaml,*.json -ErrorAction SilentlyContinue |
        Select-String -Pattern 'deepseek[-/]v4|deepseek-chat' -ErrorAction SilentlyContinue)
    if ($trouves.Count -gt 0) {
        $aCorriger = $true
        foreach ($t in $trouves) { $constats.Add("$($t.Path):$($t.LineNumber) $($t.Line.Trim())") }
    } else {
        $constats.Add('DSH local : aucune référence V4 (ok)')
    }
}

# 4. Continue : config active.
$continue = Join-Path $env:USERPROFILE '.continue\config.yaml'
if (Test-Path -LiteralPath $continue) {
    if (Test-V4 (Get-Content -LiteralPath $continue -Raw)) {
        $aCorriger = $true
        $constats.Add('Continue config.yaml : référence V4 à corriger')
    }
}

$constats | ForEach-Object { Write-Host $_ }
if (-not $aCorriger) {
    Write-Host "`nConforme : aucun reste V4."
    exit 0
}
if (-not $Fix -and $aUtiles) {
    Write-Host "`nRelancer avec -Fix pour retirer les clés d'utilité (les autres traces se corrigent à la main)."
} elseif (-not $Fix) {
    Write-Host "`nLes traces ci-dessus se corrigent à la main."
}
exit 1
