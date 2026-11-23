# Le client Windows — le TUI DSH sur la LAN, le modèle sur Hauru

> **Le chiffre.** Le serveur local écoute désormais sur **0.0.0.0:8000** avec la clé
> `hauru-local` : `/v1/chat/completions` rend **401** sans clé et **200** avec, depuis
> `http://192.168.1.101:8000` ; `/v1/models` et `/health` restent publics. Le TUI
> `@deepseek-harness-tui/dsh-tui` **0.14.0** (MIT, `ccch1mneyyy/dsh-TUI`) tourne sur **Windows
> natif** — le DSH de base y active `pwsh` et désactive `bash` — et le profil `local-win` +
> `install.ps1`/`dsh-local.ps1` sont prêts. **Le client Windows n'est pas encore lancé sur la
> machine** : c'est le seul maillon non testé.

> **Ligne de roadmap** : **B13** (le moteur de pensée) — le TUI Windows est une **porte
> d'entrée** ; le modèle et le GPU restent sur Hauru.

## 1. Le dispositif

- **Hauru** : `llama-server` (build-cuda, SM 7.5), `qwen3-30b-a3b` Q4_K_M, 32 k, 4 slots,
  `--host 0.0.0.0 --api-key hauru-local` via [`serve.sh`](../tools/agent-local/serve.sh)
  (`HOST`/`HAURU_LOCAL_KEY`). Le garde-fou `hauru-gpu-guard` laisse ce serveur (port 8000 +
  modèle) et tue les autres.
- **Réseau** : Hauru `192.168.1.101`, Windows `192.168.1.129` (bail ARP) ; le firewall doit
  ouvrir 8000 au seul LAN (`ufw allow from 192.168.1.0/24 to any port 8000 proto tcp`).
- **Windows** : Node 22.19+, `@deepseek-ai/dsh` 0.2.0-rc.2, le TUI MIT, le profil `local-win`
  (agent `hauru-local/qwen3-30b-a3b`, sous-agent `deepseek-flash` optionnel), l'installateur
  [`install.ps1`](../tools/windows/install.ps1), le launcher
  [`dsh-local.ps1`](../tools/windows/dsh-local.ps1), et le snippet Copilot
  [`settings.snippet.json`](../tools/windows/settings.snippet.json).
- **Outils** : le bundle DSH active `tool-pwsh` sur Windows (`tool-bash` désactivé par
  `process.platform`) ; le preset du TUI (`liangshen`) garde `pwsh` et un `bash-persistent`
  optionnel. WSL2 reste le filet pour `bash`/`rg`.

## 2. Les mesures

| test | résultat |
|---|---|
| écoute | `0.0.0.0:8000` (`ss`), 4 slots, 32 k |
| `/health` | **200** (public) |
| `/v1/models` | **200** (public) |
| `/v1/chat/completions` sans clé | **401** `Invalid API Key` |
| `/v1/chat/completions` avec `Bearer hauru-local` | **200** |
| `/props`, `/slots` sans clé | **401** |
| chat depuis `192.168.1.101` avec clé | **200** (`Salut ! …`) |
| DSH headless local (même clé) | **exit 0**, réponse du 30B |
| garde-fou après redémarrage | serveur **laissé**, timer **actif** |

Le serveur a redémarré et chargé le 30B en quelques secondes (cache disque chaud), puis a servi
le chat local et le test LAN.

## 3. Le client Windows

- **Natif** : `install.ps1` vérifie Node ≥ 22.19, installe le CLI DSH, copie le profil
  `local-win`, installe ses dépendances (`dsh plugin --profile local-win install`), teste
  `/v1/models` + un chat avec la clé, et écrit les clés Copilot (`-ConfigureVsCode`).
  `dsh-local.ps1` vérifie `/health` puis lance `dsh local-win` sur le workspace.
- **Le TUI** : `@deepseek-harness-tui/dsh-tui` 0.14.0, Node/Ink, sans restriction d'OS ; le
  DSH de base fournit `pwsh` ; le preset `liangshen` ajoute le `bash-persistent` (à désactiver
  dans un fork Windows si l'on veut du 100 % `pwsh`).
- **Copilot/Continue** : `%APPDATA%\Code\User\settings.json` (gateway `serverUrl`
  `http://192.168.1.101:8000`, `apiKey` `hauru-local`, contexte 32768) ; le DeepSeek 4.1 en
  **BYOK natif** (`deepseek-flash`), l'extension `denizhandaklr` retirée ; Continue avec
  `apiBase` LAN + `apiKey`.
- **WSL2** : Ubuntu + Node + DSH + le même profil ; le TUI dans Windows Terminal ; `bash`/`rg`
  natifs ; workspace `/mnt/c/...` ou clone WSL.

## 4. Le contrôle négatif

1. **Sans clé** : `/v1/chat/completions` et `/props` rendent **401** — la clé est bien exigée.
2. **Les routes publiques** : `/v1/models` et `/health` restent 200 **sans** clé ; c'est
   documenté (le « Test Server Connection » de Copilot passe sans clé, mais l'inférence non).
3. **Avant** : le serveur n'écoutait que `127.0.0.1` ; Windows ne pouvait pas le joindre.
4. **Le garde-fou** : après le redémarrage en `0.0.0.0`, le timer laisse le serveur désigné et
   tue toujours un serveur non désigné (test précédent : 0.6B sur 8001).

## 5. Ce qui pourrait le rendre faux

- **Le client Windows n'a pas tourné** : l'installation, le `pwsh`, le preset du TUI et le
  workspace restent à valider sur la machine (`192.168.1.129`).
- **Le firewall** : la règle `ufw` n'est pas encore appliquée (sudo) ; sans elle, le LAN peut
  être bloqué ou trop ouvert selon l'état du firewall.
- **Le preset `liangshen`** : son `bash-persistent` peut échouer sans Git Bash ; le modèle doit
  choisir `pwsh` — à vérifier en session réelle.
- **32 k** : une session Copilot/DSH longue sera tronquée ; le gateway budgete, mais la
  qualité chute au-delà.
- **TUI tiers** : MIT, maintenu par `ccch1mneyyy` ; le fork est la sortie de secours.
- **Sécurité** : `/v1/models` public sur la LAN ; la clé `hauru-local` est un dummy, le
  firewall est la vraie barrière ; ne pas exposer au WAN.
- **4 slots** : DSH + Copilot + Continue se partagent le serveur ; le run lourd de Drave doit
  préempter (`serve.sh stop`).

## 6. Les limites

Pas de test Windows réel, pas de test de charge multi-clients, pas de vision (le 30B est
texte), pas de fork (le profil/launcher suffisent pour l'usage). Le TUI garde ses limites
d'affichage (`sixel` non supporté sous Windows Terminal).

## 7. La suite

1. **Sur Windows** : lancer `install.ps1`, `dsh-local.ps1`, puis Copilot avec le snippet ;
   noter le premier échec éventuel (`pwsh`, pnpm, firewall).
2. **Firewall** : appliquer la règle `ufw` LAN et la tester depuis Windows.
3. **Session longue** : un vrai cycle DSH local (plusieurs outils, `en-cours`, commit) pour la
   compaction à 32 k.
4. **Fork** : si le preset ou le branding gênent, forker `dsh-TUI` (MIT) et y mettre un preset
   Windows `pwsh` d'abord.
5. **Routeur** : forcer `deepseek-flash` pour les tâches dures ; le local pour le reste.

## 8. Rejouer

```bash
# Hauru
HOST=0.0.0.0 HAURU_LOCAL_KEY=hauru-local tools/agent-local/serve.sh qwen3
curl -s -H 'Authorization: Bearer hauru-local' http://192.168.1.101:8000/v1/models

# Windows
.\install.ps1 -ServerUrl http://192.168.1.101:8000 -ApiKey hauru-local
.\dsh-local.ps1 -Workspace C:\Users\denst02\gits\Qtrinet
```
