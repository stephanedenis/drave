# DeepSeek — tout est passé à V4.1 (`deepseek-flash`), le V4 Pro sorti des configs

> **Le chiffre.** La liste `/models` du compte API expose **`deepseek-flash`
> (V4.1-Flash-1017)** et **`deepseek-v4-pro` (V4-Pro-0813)** ; le Pro reste facturé à son tarif
> (**4,4×** le Flash en entrée, **3,3×** en sortie), même si le service rendu est de la même
> famille. Toutes les **configs actives** qui menaient au Pro ou aux noms legacy ont été
> retirées : `chat.utilityModel` (Pro), `chat.utilitySmallModel` (legacy Flash), l'extension
> `denizhandaklr.copilot-vscode-deepseek` (**désinstallée**), le `deepseek-chat` du professeur et
> de Continue, les descriptions des profils DSH. Les **20 tests** du professeur passent ; les
> archives historiques ne sont pas des configs.

> **Ligne de roadmap** : **B13** (le moteur de pensée) — la configuration des modèles et le coût.

## 1. Le dispositif

- **API** : `https://api.deepseek.com` ; `deepseek-flash` (V4.1, multimodal, 1M, 384k) ;
  `deepseek-v4-pro` (Pro-0813, texte seul, tarif Pro) ; les noms legacy `deepseek-v4-flash`
  et `deepseek-v4-flash-vision-exp` sont acceptés et servis par le V4.1 **au prix Flash**.
- **Clients** : DSH (profils `web`, `headless`, `dsh-tui`, `local`, `local-win`), le professeur
  (`tools/llm/`), Continue, Copilot (VS Code).
- **Décision** : un seul modèle DeepSeek, **`deepseek-flash`** (V4.1) ; le Pro n'est plus
  configuré nulle part ; le local (`qwen3-30b-a3b`) reste gratuit pour l'agent.

## 2. Ce qui a été retiré

| config | avant | après |
|---|---|---|
| VS Code `chat.utilityModel` | `deepseek/deepseek-v4-pro-thinking` | **supprimé** (`byokUtilityModelDefault: mainAgent`) |
| VS Code `chat.utilitySmallModel` | `deepseek/deepseek-v4-flash-thinking` | **supprimé** |
| extension `denizhandaklr…deepseek` 0.5.1 | expose `deepseek-v4-flash` et `deepseek-v4-pro` | **désinstallée** |
| Continue `~/.continue/config.yaml` | `model: deepseek-chat` | **`deepseek-flash`** |
| Continue `~/.continue/config.json` (legacy 1.x) | Ollama `deepseek-r1:14b` | **déplacé en `.bak-legacy-20261123`** |
| professeur `tools/llm/deepseek.py` | `MODELE_DEFAUT = "deepseek-chat"` | **`deepseek-flash`** |
| tests `tools/llm/tests/*` | `deepseek-chat` | **`deepseek-flash`** (20 tests verts) |
| profils DSH `web`/`headless`/`dsh-tui`/`local` | description « remplace V4 Pro/Flash » | **« V4.1-Flash-1017 ; le V4 Pro n'est pas utilisé »** |
| `tools/windows/profile` | idem | **idem** |
| docs/produit (exemples tagger) | `modèle=deepseek-chat` | **`modèle=deepseek-flash`** |

Les **archives** (`docs/archive/`, `journal/`, `reports/`) gardent les noms historiques : ce sont
des récits, pas des configs. La recherche `V4-Flash` dans `docs/theorie` porte sur les **poids
ouverts** (la base de V4.1), pas sur un modèle d'API.

## 3. Le contrôle négatif

1. **Avant/après** : le `grep` des configs actives (`tools/llm`, `tools/windows`,
   `~/.dsh/profiles/*/cordis.patch.yml`, `~/.continue`, `~/.config/Code`) ne trouve plus
   `deepseek-chat`, `v4-pro` ni `v4-flash` (hors archives).
2. **La liste API** : `/models` liste **les deux** modèles ; le Pro n'a pas disparu de l'API,
   c'est **nous** qui ne l'appelons plus.
3. **Les tests** : `python3 -m pytest -q tools/llm/tests` → **20 passed**.
4. **L'extension** : `denizhandaklr…` désinstallée ; le modèle Pro ne peut plus être choisi.
5. **Le tarif** : le Pro est 4,4×/3,3× le Flash ; l'ancienne config d'utilité l'appelait à chaque
   titre/résumé Copilot.

## 4. Ce qui pourrait le rendre faux

- **Le VS Code Windows** : les réglages de `%APPDATA%\Code\User\settings.json` ne sont pas
  accessibles depuis Hauru ; il faut y appliquer le même retrait (le snippet `tools/windows`).
- **La config native BYOK** : le Pro est retiré, mais le **DeepSeek 4.1** n'est pas encore ajouté
  en BYOK natif ; l'utilisateur doit le faire (`Chat: Manage Language Models` → custom endpoint
  `https://api.deepseek.com`, modèle `deepseek-flash`, clé) s'il veut du DeepSeek dans Copilot.
- **Le `~/.continue/config.ts`** et le `.bak` : non actifs, non modifiés ; le `config.yaml` est
  la config active.
- **Les archives** : elles gardent les noms anciens (normal) ; ne pas les confondre avec des
  configs.
- **Le Pro reste dans l'API** : si un script hors dépôt l'appelle encore, il sera facturé ;
  le `grep` ne couvre que ce dépôt et les configs connues.

## 5. La suite

1. **Copilot** : ajouter le **BYOK natif** `deepseek-flash` (ou garder le local `qwen3-30b-a3b`
   pour l'utilité) et vérifier le picker.
2. **Windows** : appliquer le snippet et les mêmes retraits dans `%APPDATA%`.
3. **`cout_api.py`** : la quatrième source (Copilot) n'est pas mesurée ; la noter dans
   `plans-tarif` et, si possible, lire l'usage du platform.
4. **La nuit** : le local gratuit reste le mode de la nuit ; le Flash pour les tâches dures.

## 6. Rejouer

```bash
grep -RIn --exclude-dir=archive --exclude-dir=node_modules \
  -E "deepseek-chat|v4-pro" tools/llm tools/windows ~/.dsh/profiles/*/cordis.patch.yml ~/.continue
python3 -m pytest -q tools/llm/tests
curl -s https://api.deepseek.com/models -H "Authorization: Bearer $(cat ~/.config/drave/deepseek.key)" | head -c 300
```
