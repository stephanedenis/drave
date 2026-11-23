# L'agent local — Qwen3-30B-A3B pilote DSH : 5/5 outils, 3,2× plus vite que la frontière

> **Le chiffre.** **Qwen3-30B-A3B-Instruct-2507 Q4_K_M**, servi par `llama.cpp` build CUDA
> (SM 7.5) sur les **deux GPU** (18,56 Go de poids, **10,7 Go par carte**), fait **5/5** au banc
> d'outils — comme `deepseek-flash` (**5/5**) — à **0,42 s** de moyenne contre **1,34 s**
> (**3,2×**), **52-60 t/s**. **DSH headless tourne dessus** : il répond, lit, et appelle l'outil
> `subagent` ; le prompt DSH fait **3 672 tokens**, **0 troncature** à 32 k.

> **Ligne de roadmap** : **B13** (le moteur de pensée) — le harnais peut tourner sur un modèle
> **local** ; la frontière reste le **sous-agent** pour les tâches dures. Le modèle local est un
> hôte, pas le natif Drave.

## 1. Le dispositif

- **Modèle** : `Qwen3-30B-A3B-Instruct-2507` Q4_K_M (Unsloth), `qwen3moe`, 48 blocs,
  128 experts / 8 actifs, contexte nominal 262 144, **18 556 686 752 octets**.
- **Serveur** : `llama.cpp/build-cuda` (fork BeeLlama, CUDA 13, GCC 15, **SM 7.5**),
  `llama-server -m … -ngl 99 -sm tensor -t 20 -fa on -c 32768 --jinja --alias qwen3-30b-a3b`,
  port **8000**. Chargement **13 s**, 4 slots, `n_ctx = 32768`.
- **Harnais** : `@deepseek-ai/dsh` **0.2.0-rc.2**, profil `headless` + l'overlay
  [`cordis.local.yml`](../tools/agent-local/cordis.local.yml) (agent principal `hauru-local`,
  frontière `deepseek-official` autorisée en sous-agent) ; le profil **`local`** persistant
  (`~/.dsh/profiles/local`) reprend le même overlay.
- **Garde-fou** : `hauru-gpu-guard` lit `~/.config/drave/gpu-guard.allow` (copie
  [`gpu-guard.allow`](../tools/agent-local/gpu-guard.allow)) ; le serveur désigné (port 8000 +
  modèle) est **laissé**, les autres sont **arrêtés** (SIGINT puis SIGKILL).
- **Banc** : 5 tâches d'outils (météo, lecture, grep, diff, calcul sans outil), température 0,
  même schéma d'outils OpenAI que le harnais ; `t/s` lus dans les timings du serveur.

## 2. Les deux mesures

**Le banc** ([`banc-agent-local.json`](banc-agent-local.json)) :

| tâche | local | frontière |
|---|---|---|
| météo | ✅ 0,57 s | ✅ 1,36 s |
| lire | ✅ 0,46 s | ✅ 1,38 s |
| grep | ✅ 0,54 s | ✅ 1,20 s |
| diff | ✅ 0,34 s | ✅ 1,32 s |
| calcul | ✅ 0,17 s | ✅ 1,44 s |
| **total** | **5/5 · 0,42 s** | **5/5 · 1,34 s** |

Les outils sont **natifs et corrects** des deux côtés (`get_weather({"city":"Montréal"})`,
`read_file`, `grep_search`, `git_diff`) ; le calcul ne déclenche **aucun** outil, comme attendu.

**DSH** : une tâche « Lis `README.md` et donne la première ligne » rend **« # Drave »** ; une
tâche « appelle `subagent`… » déclenche bien l'outil (`subagent({"description":"calcul",
"prompt":"Combien font 17 × 23 ?"})`, résultat **391**). Le premier tour DSH a consommé
**3 672 tokens** de prompt, **0 troncature**, **~2,2 s** de préfill.

Le **compteur** sépare désormais les deux : `cout_api.py` compte **5 messages locaux,
53 208 tokens, 0 $** — le local ne paie pas de tokens, il consomme le GPU.

## 3. Le contrôle négatif

1. **La même chose par la frontière** : `deepseek-flash` fait **5/5** aussi — le banc ne
   favorise pas le local, il compare.
2. **La symétrie du vérificateur** : le premier passage a échoué sur « Montréal » **pour les
   deux** modèles (accent) ; c'était un **bug du banc**, corrigé, pas un échec de modèle. Le
   contrôle est donc le même des deux côtés.
3. **Le calcul sans outil** : les deux modèles répondent 391 **sans** appel d'outil — le
   « pas d'outil » est un contrôle, pas un oubli.
4. **L'alias** : `/v1/models` rend `qwen3-30b-a3b` ; c'est bien le modèle servi, pas un cache.
5. **Le garde-fou** : le principal (Qwen3, port 8000) est **laissé**, un second (`qwen3-0.6b`,
   port 8001) est **tué** — le contrôle de l'allowlist, en dry-run puis en réel.

## 4. Ce qui pourrait le rendre faux

- **5 tâches, température 0** : c'est un **filtre**, pas une preuve de qualité générale. Un
  modèle peut réussir 5 appels et échouer sur une boucle de 20 tours.
- **Le profil `headless`** : une tâche courte ; le prompt DSH y est plus léger que dans une
  session longue. La compaction et le contexte à 32 k ne sont **pas** testés au-delà.
- **Le sous-agent** : le modèle local **appelle** `subagent`, mais n'a **pas** passé
  `provider: deepseek-official` ; l'enfant a pris le modèle par défaut. La frontière en
  sous-agent est **configurable**, pas encore **forcée**.
- **La préemption** : `serve.sh stop` est le geste ; un run lourd qui démarre sans l'arrêter
  partagerait le GPU (non testé).
- **L'énergie** : 10,7 Go par carte, deux GPU ; le coût local est du kWh (chauffage en
  novembre), pas des tokens — il n'est pas dans le compteur API.

## 5. Les limites

Pas de vision, pas de session multi-tours longue, pas de mesure de la qualité rédactionnelle
au-delà des outils ; le modèle n'est pas le natif Drave ; le `subagent` frontalier reste à
forcer par le prompt ou un routeur.

## 6. La suite

1. **Session longue** : un vrai cycle DSH (plusieurs outils, `en-cours`, commit) pour mesurer
   la compaction et la tenue à 32 k.
2. **Routeur frontière** : forcer `deepseek-flash` pour les tâches dures (plugin
   `local-router`), local pour le reste ; le profil `local` est écrit.
3. **Préemption automatique** : arrêter le serveur sur un claim GPU (aujourd'hui `serve.sh stop`).
4. **Énergie** : mesurer les kWh de la nuit locale, à côté du compteur API.

## 7. Rejouer

```bash
tools/agent-local/serve.sh qwen3
tools/agent-local/banc.py --api
dsh headless --patch tools/agent-local/cordis.local.yml "Lis README.md et donne la première ligne."
```
