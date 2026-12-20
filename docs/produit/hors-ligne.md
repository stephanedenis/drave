# Drave hors-ligne — harnais local, preuve sans Internet et modèle local

> **Résumé.** Ce document dit comment Drave fonctionne **sans Internet** aujourd'hui : le CLI produit
> reste hors ligne par défaut ; une **porte hors-ligne** prouve dans un namespace réseau coupé que
> le réseau externe est bloqué, que le harnais et le modèle local tournent sur la boucle locale ; un
> **harnais local minimal** exécute des outils allowlistés dans une sandbox avec trace SHA et un
> **banc de 12 tâches** (dont 2 réelles ; oracle 12/12, sans-outil 0/12, Qwen3-0.6B 4/12, Qwen3-30B-A3B 11/12).
> Le modèle natif Drave reste un programme de recherche (W4) ; ce harnais utilise un modèle local
> Apache-2.0 comme béquille et les outils locaux de Drave. Ne pas charger pour une tâche précise :
> lire la section utile.

## 1. Ce qui est garanti aujourd'hui

| garantie | preuve |
|---|---|
| **CLI produit par défaut hors ligne** : analyse heuristique CPU, aucune socket | test avec `socket.socket` interdit + namespace réseau |
| **Réseau externe bloqué** dans `unshare -rn`, boucle locale autorisée | porte `porte-hors-ligne` : `1.1.1.1:80` → `Network is unreachable` |
| **Moteur local** : `drave --drvm-inspect` lit un DRVM sans réseau | 19 blocs / 126 tenseurs |
| **Harnais local** : 9 outils allowlistés, sandbox, refus nommés, trace SHA | 8 tests + banc 12 tâches (dont 2 réelles) |
| **Modèle local** : Qwen3-0.6B et Qwen3-30B-A3B (Apache-2.0) via `llama.cpp` sur `127.0.0.1` | porte 0,6 B verte ; 30 B 11/12 au banc et **vérifié sous `unshare -rn`** (réponse OK, externe bloqué) |
| **Bout en bout hors-ligne** : harnais + Qwen3-0.6B et Qwen3-30B-A3B auto-démarrés, lit `note.md` via `lire`, réponse correcte | tests `unshare -rn` : 2 étapes, même trace SHA, externe `Network is unreachable` |

La **seule** sortie réseau du produit reste l'option explicite `--tagger` (API DeepSeek, clé et réseau) ;
elle n'est jamais utilisée par défaut ni par le harnais hors-ligne.

## 2. Commandes

```bash
# 1) porte hors-ligne (sockets produit, namespace réseau, CLI, drave inspect, harnais, modèle 0,6 B)
bash tools/porte-hors-ligne.sh --json work/hors-ligne-8h/logs/porte-w0.json

# 2) banc hors-ligne 12 tâches (oracle = plomberie, vide = sans outil, llama = modèle local)
python3 tools/banc_harnais_local.py --backend oracle
python3 tools/banc_harnais_local.py --backend vide
python3 tools/banc_harnais_local.py --backend llama \
  --llama-modele /home/stephane/FastNVMe/models/qwen3-0.6b/Qwen3-0.6B-Q8_0.gguf \
  --modele qwen3-0.6b --json work/hors-ligne-8h/logs/banc-0.6b.json

# 3) harnais seul (backend local ou scripté, sandbox explicite)
python3 tools/harnais_local.py --tache "Lis note.md et réponds." \
  --racine work/hors-ligne-8h/sandbox/demo --backend llama \
  --base-url http://127.0.0.1:8000 --modele local --journal journal.json

# 3bis) harnais qui démarre/arrête lui-même llama-server local (loopback)
python3 tools/harnais_local.py --tache "Lis note.md et réponds." \
  --racine work/hors-ligne-8h/sandbox/demo --backend llama \
  --llama-modele /home/stephane/FastNVMe/models/qwen3-0.6b/Qwen3-0.6B-Q8_0.gguf \
  --modele qwen3-0.6b --journal journal.json

# 4) vérification des prérequis locaux (manifeste, tailles, licences, backend)
python3 tools/verifier_modele_local.py

# 5) démo complète (porte + banc oracle/vide + modèle 0,6 B si présent)
bash tools/hors-ligne-demo.sh
```

Le manifeste [`tools/modeles_locaux.json`](../../tools/modeles_locaux.json) fixe les chemins, tailles,
SHA-256, licences **Apache-2.0** et rôle des modèles locaux ; `tools/verifier_modele_local.py`
contrôle leur présence sans réseau (option `--sha` pour recalculer les empreintes).

Le harnais travaille toujours dans une **racine sandbox** ; il refuse tout chemin hors racine
(`CHEMIN_REFUSE`), tout outil inconnu (`OUTIL_INCONNU`), toute commande hors manifeste
(`COMMANDE_NON_AUTORISEE`) et tout hôte non loopback (`HOTE_NON_LOCAL`). Les commandes du manifeste
sont déclarées dans un JSON `{"nom": ["exécutable", "arg", …]}` ; aucune commande arbitraire.

## 3. Décisions et prérequis (20/12/2026, autonomie accordée)

- **Modèles locaux** : Qwen3-0.6B-Q8_0 (639 446 688 o, SHA `9465e63a…bb031`) et Qwen3-30B-A3B-Q4_K_M
  (18 556 686 752 o), déjà présents localement, licences **Apache-2.0** (métadonnées HF archivées dans
  `work/hors-ligne-8h/licences/`) ; aucun téléchargement au runtime.
- **Backend** : `llama-server` CUDA local (chemin `llama.cpp/build-cuda/bin/llama-server`), écoute
  `127.0.0.1` uniquement ; `enable_thinking=false` pour Qwen3.
- **Réseau** : Internet autorisé pour le **développement** ; le runtime/harnais est testé sous
  `unshare -rn` avec réseau externe coupé et boucle locale seulement.
- **Autonomie** : édition/création d'outils, tests, docs, rapports ; `git add` explicite ; commits et
  push sur `s/v7` aux jalons ; aucune réécriture d'historique ; A5.4 reste reporté.
- **Fenêtre 8 h** : 2026-12-20 10:10 → ≥ 18:10 EST ; état persistant dans `work/hors-ligne-8h/`
  (`plan.md`, `etat.json`, `prerequis.md`, logs).
- **Hors périmètre** : A5.4 matériel ; garantie qu'un modèle natif 11–34 M devienne un agent
  généraliste ; ce harnais n'est pas un agent généraliste autonome.

## 4. Ce que le harnais n'est pas

- Ce n'est pas le **modèle natif Drave** qui conduit le harnais : le cerveau est un Qwen3 local
  (béquille hors-ligne) ; `drave` fournit le moteur, l'inspection DRVM et les portes.
- Les 12 tâches du banc sont **courtes** (8 synthétiques, 2 Drave, 2 réelles copiées du dépôt) ; une
  seule graine déterministe (température 0), pas de vraie planification longue ni de mémoire
  persistante ; l'oracle 12/12 est un contrôle de plomberie, pas un résultat de modèle ; `vide` 0/12
  est une baseline sans agent.
- La porte hors-ligne ajoute `porte-hors-ligne` (**114 portes** au total) ; elle n'a pas encore été
  incluse dans une passe complète (dernière passe complète : 113 portes, 19/12 11 h 17).

## 5. Où aller ensuite

- **W1/W3** : tâches réelles (docs, liens, portes), variabilité et second run, mesure du 30 B sous la
  porte ; brancher `drave`/routeur/extracteur comme outils natifs.
- **W4 — natif** : traiter le contenu/lecture (R31), N2 24k/32k ou curriculum, N1 16k/lr, N4 zéro-shot ;
  puis évaluer le natif sur le banc comme spécialiste avant de le laisser conduire.
- Preuves : [`rapport-hors-ligne-porte.md`](../../reports/rapport-hors-ligne-porte.md) ·
  [`rapport-harnais-local.md`](../../reports/rapport-harnais-local.md) ·
  [`hors-ligne-porte.json`](../../reports/hors-ligne-porte.json) ·
  [`harnais-local.json`](../../reports/harnais-local.json) ·
  [`rapport-hors-ligne-8h.md`](../../reports/rapport-hors-ligne-8h.md) ·
  [`hors-ligne-8h.json`](../../reports/hors-ligne-8h.json).
