# Ressources et philosophie de travail

> Chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **quand on planifie une campagne** ou qu'on se demande si
> on peut travailler en parallèle.

## La machine (Hauru)

- **2 × RTX 5000 en NVLink**, 16 Go chacune, dédiées au projet (l'AMD sert à l'affichage) ; Turing : **fp16
  natif, bf16 non natif** (lent, pas faux) — préférer `float16` pour les gros modèles.
- **RAID NVMe 4 × 256 Go** (`/home/stephane/IA`) pour modèles et caches ; textes et dépôt sur `/home`.
- **Beaucoup de RAM, 2 CPU à nombreux cœurs** : attention à l'hyperthread et à l'affinité des processus ; on peut
  travailler **24/7** en parallèle.
- Python : `/home/stephane/gpu-env/bin/python` (torch + transformers) ; venv local `/home/stephane/IA/venv-drave`
  pour les mesures récentes.

## La règle des ressources

Les GPU ne se partagent pas bien : **une mesure qui charge 28 Go de VRAM bloque toute porte ou tout autre modèle**.
Les portes d'abord, les mesures ensuite ; deux petits modèles peuvent cohabiter sur les deux cartes, un gros prend
les deux. Le **registre** [`tools/ressources.py`](../../tools/ressources.py) rend les réservations explicites
(`--claim`, `--release`, `--status`, `--actual` : un GPU utilisé sans claim est signalé) ; le protocole complet —
ressources, NUMA, allocation type, stockage — est le § 10 de [`plan-travail.md`](../pilotage/plan-travail.md).

## La composition mesurée (26/10)

- **CPU** : 2 sockets × 10 cœurs × 2 SMT = **40 threads logiques** ; frères SMT `0/20 … 9/29` et `10/30 … 19/39`.
  Pour un travail CPU soutenu, viser **20 threads physiques** (`0-9`, `10-19`), sans saturer les deux frères.
- **GPU** : deux petits `route` (10–32 M) en parallèle, un par carte, `OMP_NUM_THREADS=4` : **18–25 %** GPU,
  **560–680 Mo**/carte, ~60 s / 500 pas (31,63 M : 102 s / 1 000) ; goulot : **CPU/boucle**, pas la VRAM.
- **NVLink** : `nvidia-smi topo -m` → **NV1**, `nvidia-smi nvlink --status` → **25,781 GB/s**, NCCL **2.28.9**.
  Protocole sémantique : deux rangs explicites (torchrun/elastic n'a pas démarré), `all_gather` des `z`,
  `all_reduce` des gradients par NVLink ; mesures : [`rapport-semantique.md`](../../reports/rapport-semantique.md).
- **Portes** : une porte `drave` consomme ~**8,8 cœurs** ; la passe complète (**94 portes**) dure ≈5 h ; les portes
  de temps se lancent seules. Pendant une porte CPU, les deux GPU sont **libres** : deux entraînements, pas plus.
- **Règle** : portes d'abord, puis deux entraînements GPU en parallèle ; quatre gros travaux CPU ne vont pas plus
  vite (SMT, verrous de `/tmp`).

## La répartition du 26/10 — le langage hors GPU

Décision : **le langage sort des GPU**. Les 2 × RTX 5000 et les CPU servent au **modèle natif** (`route`,
`drave-core`) et aux mesures **boîte blanche** (perplexité, activations, flux, sondes) ; le langage (traduction,
jugements, génération, évaluation) passe par l'API **DeepSeek**
([`llm-externe.md`](../implantation/llm-externe.md)).

- **DeepSeek** : professeur et juge ; ses sorties peuvent servir à **distiller** `route` (licence autorisée).
  Aucun Qwen 3B/7B/14B/32B n'est chargé pour le langage. **DSH (l'agent)** est aussi un client DeepSeek, facturé —
  à ne pas confondre avec le **professeur** (`tools/llm/`) : voir [`plans-tarif.md`](../pilotage/plans-tarif.md).
- **GPU** : `entrainer_moteur.py` (CUDA), `drave-core`, portes blanches (16 Go/carte, NVLink) ; **CPU** :
  `tools/jeux` (RSN, 71 langues, règles, recherche, maîtres), portes, mesures hors modèle.
- **Qwen2.5-0.5B** reste la **référence blanche** des portes historiques jusqu'à ce que `route` les reprenne.
- **Secrets** : clé par variable ou fichier `0600` ; jamais dans le dépôt, le cache ou un message d'erreur. Détail :
  [`llm-externe.md`](../implantation/llm-externe.md) ; fiche : [`rapport-deepseek.md`](../../reports/rapport-deepseek.md).

**Ce que la mesure dit** : `deepseek-flash` sert **310/310** prompts, chrF **82,82** contre **15,64** ; la distillation
native a une **transition entre 9,23 M et 9,96 M** (négative à 4,04 M ; transitoire 9,23 M ; positive 3/3 à 9,96 M,
10,70 M, 16,02 M, 22,54 M, +1,65 à 1,92 %) ; le **masque calibré** à 4,04 M est **quasi égal** (0,02 %). Prochaine
action : resserrer la transition et porter le masque dans le trainer, pas changer la répartition.

## La philosophie carpe diem

**La règle du jamais-en-attente** : si une ligne de la roadmap est bloquée (corpus, compte, matériel), on prend la
**suivante** dans l'ordre — la file « jamais en attente » de [`roadmap.md`](../pilotage/roadmap.md). Un agent qui
attend est un agent qui n'a pas lu la roadmap.

L'humain n'est pas toujours disponible et son temps est précieux : **ne jamais suspendre tous les travaux en
attendant une réponse**. Consolide les questions dans [`en-cours.md`](../pilotage/en-cours.md) (elles ne bloquent
rien) ; hors vision/philosophie, **réponds toi-même**
si attendre retarde un chantier ; en cas de doute, travaille sur **plusieurs hypothèses** — la mesure tranchera.
Ne t'arrête pas sur une échéance : *le temps imparti est un plancher, pas un plafond* ([`mission.md`](mission.md)).

## Les GPU, l'agent local et les professeurs

Les deux GPU sont **réservés à Drave en priorité** ; un **agent local** peut utiliser un GPU **dédié en priorité
basse** : un run lourd le **préempte** (`serve.sh stop`) et DSH retombe sur l'API. Serveur désigné : `llama-server`
sur `127.0.0.1:8000` (alias `qwen3-30b-a3b`, `bonsai-27b`, `gpt-oss-120b`), lancé par
[`serve.sh`](../../tools/agent-local/serve.sh). Le garde-fou `hauru-gpu-guard` lit `~/.config/drave/gpu-guard.allow`
(copie [`gpu-guard.allow`](../../tools/agent-local/gpu-guard.allow)) : il **laisse** ce serveur et **arrête** les
autres.

**Porte de qualité** : le banc de 5 outils ([`banc.py`](../../tools/agent-local/banc.py)) compare local et
`deepseek-flash` ([fiche](../../reports/rapport-agent-local-qwen3.md)) ; profil `local` écrit ; **session longue**
et **routeur frontière** restent à valider.

Les **professeurs** (annotation, distillation, corpus) passent par l'**API DeepSeek en ligne** —
`tools/llm/enseignant.py`, `tools/llm/deepseek.py` ; clé via `DEEPSEEK_API_KEY` ou `DEEPSEEK_KEY_FILE`. Sur Hauru :
**`~/.config/drave/deepseek.key`** (0600, jamais commité) ; les commandes passent
`DEEPSEEK_KEY_FILE=/home/stephane/.config/drave/deepseek.key` (`deepseek-flash`). Aucun **autre** serveur local ne
doit tourner : `hauru-gpu-guard` les arrête et `porte-ressources` échoue s'il occupe un GPU.

## Ce qui reste à l'humain

La **vision** de l'**étage**, la **philosophie** et les arbitrages qui engagent la mission ; ils vont dans
`en-cours.md` (« Questions en attente ») et n'empêchent pas de continuer.
