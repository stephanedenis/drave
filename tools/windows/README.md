# Le client Windows — le TUI DSH sur Windows, les modèles sur Hauru

Le TUI est `@deepseek-harness-tui/dsh-tui` (**MIT**, dépôt `ccch1mneyyy/dsh-TUI`), du
**Node/Ink** sans restriction d'OS. Le DSH de base fournit déjà l'outil **`pwsh`** (activé sur
Windows, `bash` désactivé) : **le natif Windows fonctionne**, WSL2 est le filet.

```
Windows : dsh-tui (Node) ──HTTP──> Hauru : llama-server 192.168.1.101:8000/v1
          outils pwsh/fs/git                 qwen3-30b-a3b (GPU)
```

## 1. Côté Hauru — exposer le serveur (une fois)

```bash
cd ~/Data13TB/stephane/GitHub/Qtrinet
HOST=0.0.0.0 HAURU_LOCAL_KEY=hauru-local tools/agent-local/serve.sh qwen3
# ou, si le serveur tourne déjà :
tools/agent-local/serve.sh stop
```

Le serveur écoute alors sur `0.0.0.0:8000`, avec la clé `hauru-local` :

| route | sans clé | avec `Authorization: Bearer hauru-local` |
|---|---|---|
| `/health` | 200 | 200 |
| `/v1/models` | **200** (public) | 200 |
| `/v1/chat/completions` | **401** | **200** |
| `/props`, `/slots` | 401 | 200 |

**Firewall** (à faire une fois, avec ton mot de passe) :

```bash
sudo ufw allow from 192.168.1.0/24 to any port 8000 proto tcp
```

**Test** depuis Hauru :

```bash
curl -s -H 'Authorization: Bearer hauru-local' http://192.168.1.101:8000/v1/models | head -c 120
curl -s -H 'Authorization: Bearer hauru-local' -H 'Content-Type: application/json' \
  -d '{"model":"qwen3-30b-a3b","messages":[{"role":"user","content":"Dis OK"}],"max_tokens":8}' \
  http://192.168.1.101:8000/v1/chat/completions
```

Le garde-fou reste actif : le serveur désigné (port 8000 + un des trois modèles) est laissé,
les autres sont tués. `tools/agent-local/serve.sh stop` pour la préemption avant un run lourd.

## 2. Côté Windows — natif (recommandé)

Prérequis : **Node 22.19+**, **PowerShell 7** (`winget install --id Microsoft.PowerShell`),
**Git for Windows** (pour `git` ; `bash` optionnel).

```powershell
cd tools\windows
.\install.ps1 -ServerUrl http://192.168.1.101:8000 -ApiKey hauru-local
.\install.ps1 -ConfigureVsCode    # optionnel : écrit les clés Copilot
```

L'installateur :

1. vérifie Node ≥ 22.19 ;
2. installe `@deepseek-ai/dsh` 0.2.0-rc.2 (global) ;
3. copie le profil `profile/` dans `%USERPROFILE%\.dsh\profiles\local-win` et y remplace
   l'URL/la clé par les tiennes ;
4. installe les dépendances du profil (`dsh plugin --profile local-win install`, pnpm) ;
5. teste `/v1/models` et un `/v1/chat/completions` avec la clé ;
6. crée le launcher `dsh-local.ps1`.

Lance le TUI :

```powershell
.\dsh-local.ps1 -Workspace C:\Users\denst02\gits\Qtrinet
```

Le profil `local-win` (dans `profile/`) :

- agent principal `hauru-local / qwen3-30b-a3b` (32 k) ;
- sous-agent `deepseek-flash` autorisé (clé `DEEPSEEK_API_KEY` ou `~/.config/drave/deepseek.key` ;
  retire-le si tu veux du 100 % local) ;
- `pwsh` fourni par le bundle DSH ; `bash` désactivé par la plateforme (Git Bash/WSL si besoin) ;
- les outils `fs`, `fs-search`, `jobs`, `subagent` : natifs.

**Le `pwsh`** : le tool est dans le bundle de base ; il lui faut `pwsh` (PowerShell 7) dans le
PATH. `bash` n'est pas requis pour le natif — mais le preset du TUI (`liangshen`) ajoute un
`bash-persistent` : si tu n'as pas de bash, le modèle utilisera `pwsh`.

## 3. Côté Windows — WSL2 (le filet)

```powershell
wsl --install -d Ubuntu
# dans Ubuntu :
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt install -y nodejs
sudo npm i -g @deepseek-ai/dsh@0.2.0-rc.2
mkdir -p ~/.dsh/profiles/local-win
# copie tools/windows/profile/* dans ~/.dsh/profiles/local-win/, adapte l'IP, puis :
cd ~/.dsh/profiles/local-win && dsh plugin --profile local-win install
dsh local-win
```

Le TUI tourne dans **Windows Terminal** (profil Ubuntu), les outils sont Linux (`bash`, `rg`),
le workspace est dans WSL (`/mnt/c/...` est lent ; un clone WSL est préférable) ou sur le
Windows via `/mnt/c/Users/denst02/...`. Le modèle reste sur Hauru.

## 4. VS Code / Copilot sur Windows

Les réglages sont dans `%APPDATA%\Code\User\settings.json` (pas dans le `~/.config` de Hauru).
Copie [`settings.snippet.json`](settings.snippet.json) :

```jsonc
{
  "github.copilot.llm-gateway.serverUrl": "http://192.168.1.101:8000",
  "github.copilot.llm-gateway.apiKey": "hauru-local",
  "github.copilot.llm-gateway.modelContextWindows": { "qwen3-30b-a3b": 32768 },
  "github.copilot.llm-gateway.defaultMaxTokens": 32768,
  "github.copilot.llm-gateway.defaultMaxOutputTokens": 4096,
  "github.copilot.llm-gateway.enableToolCalling": true,
  "github.copilot.llm-gateway.parallelToolCalling": false,
  "github.copilot.llm-gateway.agentTemperature": 0.2,
  "github.copilot.llm-gateway.requestTimeout": 600000,
  "github.copilot.llm-gateway.enableImageInput": false
}
```

Puis : **« Configure Server »** (la clé ; le réglage `apiKey` est déprécié mais sert de
repli), **« Test Server Connection »**, **« Refresh Models »**, et choisis `qwen3-30b-a3b`
dans le sélecteur Copilot Chat (mode Agent).

- **BYOK natif** (VS Code ≥ 1.122) : `Chat: Manage Language Models` → **Custom Endpoint** →
  URL `http://192.168.1.101:8000/v1`, clé `hauru-local`, modèle `qwen3-30b-a3b`, 32 k, outils.
- **`/v1/models` est public** : le « Test » passe sans clé ; c'est l'inférence
  (`/v1/chat/completions`) qui exige la clé — d'où le `apiKey` ci-dessus.

**Continue** : `%USERPROFILE%\.continue\config.yaml` :

```yaml
- name: Qwen3 30B local (Hauru)
  provider: llama.cpp
  model: qwen3-30b-a3b
  apiBase: http://192.168.1.101:8000/v1
  apiKey: hauru-local
  roles: [chat, edit, apply]
  defaultCompletionOptions:
    contextLength: 32768
```

## 5. Sécurité

- **Réseau local seulement** : ne forwarde pas le port 8000 sur Internet.
- **Clé** `hauru-local` : ce n'est pas un secret fort (elle est dans ce dépôt) ; c'est une
  barrière contre l'usage accidentel, doublée du **firewall** limité à `192.168.1.0/24`.
- `/v1/models` et `/health` sont publics (liste de modèles, état) ; l'inférence est protégée.
- **4 slots** partagés entre DSH, Copilot et Continue ; un run lourd de Drave préempte
  (`serve.sh stop`), le garde-fou ne laisse que le serveur désigné.
- Le modèle 30B reste sur le GPU de Hauru : le poste Windows ne fait que le transport.

## 6. La version « maison » (fork)

Le TUI est **MIT** : `git clone https://github.com/ccch1mneyyy/dsh-TUI`, puis on peut y mettre
les défauts Hauru (provider, modèle, `pwsh`, preset Windows), le branding et un installateur.
Le preset `presets/liangshen/agent.cordis.yml` est l'endroit où le `pwsh` et le
`bash-persistent` sont réglés ; un preset `local-win` peut désactiver le second et garder le
premier. Le cœur DSH (`@deepseek-ai/dsh`) reste upstream ; c'est le TUI et le profil qu'on
personnalise. Compter 1 à 3 jours pour un fork propre, sans réécrire l'agent.

## 7. Limites

- **32 k de contexte** : les sessions très longues sont tronquées (le gateway budgete).
- **Windows natif** : testé côté serveur (LAN, 401/200) et préparé côté client ; le premier
  lancement reste à faire sur ta machine — le `pwsh` et le preset du TUI sont les points à
  surveiller.
- **TUI tiers** : MIT, mais maintenu par `ccch1mneyyy` ; le fork te rend autonome.
- **`/v1/models` public** : le nom du modèle est visible sur la LAN ; l'inférence ne l'est pas.
- **Latence LAN** : quelques ms ; le préfill d'un prompt Copilot de 30 k peut prendre ~1 min.

## 8. Dépannage

| symptôme | piste |
|---|---|
| `401 Invalid API Key` | la clé du client ≠ `HAURU_LOCAL_KEY` ; `Configure Server` / `apiKey` / profil |
| `connection refused` | le serveur n'écoute pas `0.0.0.0` ; le firewall ; l'IP (`ipconfig` Windows) |
| `dsh` introuvable | `npm i -g @deepseek-ai/dsh` ; le PATH (`%APPDATA%\npm`) |
| `dsh plugin` échoue | `corepack enable` ; pnpm ; relance `install.ps1` |
| `pwsh` absent | `winget install --id Microsoft.PowerShell` |
| modèle 404 | le serveur tourne un autre alias (`serve.sh bonsai`) ; adapte le profil |
| 503 au démarrage | le modèle charge (~13 s) ; attends `/health` = `ok` |
| le TUI s'affiche mal | Windows Terminal (pas `cmd.exe`), police à jour, `sixel` non supporté |
