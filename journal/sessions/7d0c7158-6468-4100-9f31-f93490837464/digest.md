# Session DSH — relecture

- identifiant : `7d0c7158-6468-4100-9f31-f93490837464`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-26 17:47:02
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu es chargé du NETTOYAGE du code GPU et de rien d'autre. Réponds en français.

CONTEXTE. La session f0a900f6 a laissé 4 fichiers modifiés non commités — drave-core/gpu/drave_gpu.cu, drave-core/gpu/drave_gpu.ptx, drave-core/src/gpu.rs, drave-core/src/main.rs — contenant un essai `dp4a` (noyaux tete_q8_lot_dp4a / proj_q8_lot_dp4a, option --gpu-banc-lot-dp4a). Son PTX est refusé par le driver (CUDA_ERROR_INVALID_PTX 218) : comme tout le PTX forme un seul module, TOUT le chemin GPU est cassé (même --gpu-banc-lot échoue avec « GPU absent »). L'essai est un négatif qui sera documenté par un autre agent ; le code doit revenir à l'état du dernier commit (a4882b240), qui contenait les noyaux « lot » validés et mesurés.

CONSIGNES.
1. Sauvegarde la preuve : `git diff > /tmp/dp4a-avant.patch` puis `git diff --stat`.
2. Vérifie que TOUTES les modifications de ces 4 fichiers concernent dp4a (`git diff -U0 -- drave-core | grep -E '^[+-]' | grep -v dp4a | head -40`). S'il y a une modification non-dp4a, ARRÊTE et signale-la sans rien restaurer.
3. Restaure uniquement ces 4 chemins : `git checkout -- drave-core/gpu/drave_gpu.cu drave-core/gpu/drave_gpu.ptx drave-core/src/gpu.rs drave-core/src/main.rs`. Ne touche à aucun autre fichier (le reste du git status appartient à d'autres).
4. Vérifie : `grep -c dp4a drave-core/gpu/drave_gpu.cu drave-core/gpu/drave_gpu.ptx` doit donner 0 et 0 ; `git status --short drave-core` doit être vide.
5. Rebuild : `cd drave-core && bash gpu/compiler.sh 2>&1 | tail -3` si nécessaire, puis `cargo build --release 2>&1 | tail -3`.
6. Vérifie le retour du GPU (le vrai critère) : `DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot --limit 8192` puis la même sans --limit. Le PTX doit charger (aucun CUDA_ERROR_INVALID_PTX) ; reporte les chiffres EXACTEMENT (B, série, lot, ×, écart).
7. Ne commit pas. Ne touche ni docs/, ni reports/, ni journal/, ni en-cours/roadmap/AGENTS.

LIVRABLE (court) : diff sauvé, fichiers restaurés, sortie du build, sortie des 2 benches avec les chiffres, état git de drave-core, et tout écart avec les chiffres de reports/gpu-lot.json (limite 8192 : 2,38/2,84/3,12/2,91 ; complet : 2,77/2,88/2,33/2,03). Si un chiffre diffère, dis-le franchement.
Your parent agent id is "757b47b5-f578-4090-a0a9-84794bf7e342". Before you finish, send your result to that agent with send_message({ agent_id: "757b47b5-f578-4090-a0a9-84794bf7e342", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer** en couches et grappes exécutables par du matériel divers, voire **distribué
en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejouer** des événements.


## 2. Les règles non négociables

1. **Rangement** : `docs/` = état, vision, concepts ; `reports/` =
   résultats mesurés, fiches, JSON ; `journal/` = récit daté ; `data/` = corpus. *Un résultat dans
   `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
   rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
6. **Le miroir entrée/sortie** : toute mesure d'entrée se double d'une mesure de **sortie** (restitution, boucle) ;
   la **fluidité n'est pas la fidélité**. → [`docs/methode/miroir.md`](docs/methode/miroir.md)
7. **La roadmap** ([`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md)) : chaque chantier a une **prochaine action** ; l'ordre est la **valeur** et les **dépendances**, jamais une date. Un chantier est **fini** quand il est
   mesuré, écrit et committé ; il est **marqué**, et le suivant désigné.
8. **Ne jamais bloquer, ne jamais rester en attente** : une question humaine se **consolide** dans `en-cours` et on **continue** ; si une ligne est bloquée (corpus, compte, matériel), on prend la suivante
   — la **file « jamais en attente »** de la roadmap. → [`docs/methode/ressources.md`](docs/methode/ressources.md)
9. **Les illustrations sont des SVG.** Aucun **ASCII art**. Un schéma est un **`.svg`**
   (direct ou généré par **docwatch** depuis `.mmd`/`.puml`) avec `viewBox`, `<title>`, `<desc>`, liens relatifs ; il vit dans
   `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
   → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API ; **réseau local** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH** (DeepSeek Harness, l'agent) est un client API, plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** les autres. **Remisée 11:30 → 19:30** :
    les **tokens** — penser, écrire les scripts, **préparer la nuit** ; **pleine
    19:30 → 11:30** : le **GPU/CPU** (entraîner, tester, OCR, docs) par scripts préparés,
    **l'agent au minimum** (lancer, vérifier, noter). **Deux files** ; pas de tâche
    coûteuse en pleine. `tools/cout_api.py`. →
    [`plans-tarif.md`](docs/pilotage/plans-tarif.md)

## 3. Routage : lire le document de sa tâche, pas les autres

| si la tâche est… | lire |
|---|---|
| comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
| la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
| **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
| comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
| écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
| ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
| **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
| **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
| **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-humaines.md) |
| **dessiner un schéma** | [`docs/methode/illustrations.md`](docs/methode/illustrations.md) |
| lancer ou lire les portes | [`docs/methode/portes.md`](docs/methode/portes.md) |
| étudier Panini/Nipada, la généalogie | [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md) |
| concevoir un test d'entrée/sortie, corriger | [`docs/methode/miroir.md`](docs/methode/miroir.md) |
| planifier une campagne, le matériel | [`docs/methode/ressources.md`](docs/methode/ressources.md) |
| **les jeux symboliques** (surface → RSN-jeu → pensée, 71 langues, maîtres) | [`docs/theorie/jeux-symboliques.md`](docs/theorie/jeux-symboliques.md) |
| **le protocole sémantique** (rejouer, convergence, sens → texte, raisonnement gelé) | [`docs/theorie/protocole-semantique.md`](docs/theorie/protocole-semantique.md) |
| **l'état courant** (synthèse + chantiers + questions) | [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) |
| le **vocabulaire** (couche vs étage, termes du dépôt) | [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md) |
| **trouver un sujet** (un concept, un chantier, une phase) | [`docs/theorie/carte.md`](docs/theorie/carte.md) |
| la carte de la documentation | [`docs/README.md`](docs/README.md) |

> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le document de tâche suffit. Charger « pour être complet » coûte.

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

## 4. Le minimum avant de conclure

- l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
- la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
- la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
- la revue de documentation passe, et les liens résolvent.
- le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
- l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
- les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

</system-reminder>

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

### 👤 Utilisateur

<system-reminder>
A skill is a reusable set of task-specific instructions. The following skills are available in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

If the user names a skill, or the task clearly matches a skill's description, call the `skill` tool with the exact skill name before taking task actions. Load all applicable skills, then follow their full instructions. This catalog contains summaries only; do not infer or follow a skill's instructions until it has been loaded.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

### 🤖 Assistant

⏵ Sauvegarde du diff dp4a puis vérification avant restauration

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo \"---HEAD---\" && git log --oneline -1", "description": "Inspect git status and HEAD"}`

  ```
M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
---HEAD---
a4882b240 DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff > /tmp/dp4a-avant.patch; echo \"exit=$?\"; ls -l /tmp/dp4a-avant.patch", "description": "Save current diff to patch file"}`

  ```
exit=0
-rw-r--r--. 1 stephane stephane 123065 26 nov 17:47 /tmp/dp4a-avant.patch
  ```

### 🤖 Assistant

⏵ Contrôle que toutes les lignes modifiées relèvent de dp4a

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat && echo \"=== drave-core only ===\" && git diff --stat -- drave-core", "description": "Show diff stat overall and for drave-core"}`

  ```
drave-core/gpu/drave_gpu.cu                        |   75 ++
 drave-core/gpu/drave_gpu.ptx                       | 1307 ++++++++++++++------
 drave-core/src/gpu.rs                              |   98 +-
 drave-core/src/main.rs                             |   48 +-
 journal/README.md                                  |    5 +-
 .../3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md |  110 ++
 .../rapport.md                                     |   45 +-
 journal/sessions/MANIFEST.md                       |    7 +-
 .../rapport.md                                     |    4 +-
 9 files changed, 1318 insertions(+), 381 deletions(-)
=== drave-core only ===
 drave-core/gpu/drave_gpu.cu  |   75 +++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++-
 drave-core/src/main.rs       |   48 +-
 4 files changed, 1161 insertions(+), 367 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U0 -- drave-core | grep -E '^[+-]' | grep -v dp4a | head -40; echo \"=== lignes non-dp4a (hors en-têtes): $(git diff -U0 -- drave-core | grep -E '^[+-]' | grep -vE '^(\\+\\+\\+|---)' | grep -vc dp4a) ===\"", "description":  … [43 caractères tronqués]`

  ```
--- a/drave-core/gpu/drave_gpu.cu
+++ b/drave-core/gpu/drave_gpu.cu
+// Exact pour les activations binaires (0/1) : le produit entier est le meme.
+                                 const signed char* __restrict__ x,
+                                 float* __restrict__ out,
+                                 int n_out, int nb, int B, int R) {
+    extern __shared__ unsigned char ws[];
+    const int n_in = nb * 32;
+    const int r0 = blockIdx.x * R;
+    const int nw = R * nb * 34;
+    for (int i = threadIdx.x; i < nw; i += blockDim.x)
+        ws[i] = w[(size_t)r0 * nb * 34u + i];
+    __syncthreads();
+    for (int idx = threadIdx.x; idx < B * R; idx += blockDim.x) {
+        const int b = idx / R, r = idx % R;
+        const int o = r0 + r;
+        if (o >= n_out) continue;
+        const unsigned char* p = ws + r * nb * 34;
+        const signed char* xb = x + (size_t)b * n_in;
+        float acc = 0.0f;
+        for (int bl = 0; bl < nb; ++bl) {
+            const float d = f16_en_f32(*reinterpret_cast<const unsigned short*>(p + bl * 34));
+            const signed char* q = reinterpret_cast<const signed char*>(p + bl * 34 + 2);
+            const signed char* xr = xb + bl *
… [914 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Le filtre naïf attrape le corps des noyaux ; j'inspecte chaque diff fichier par fichier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U3 -- drave-core/src/gpu.rs", "description": "Show gpu.rs diff"}`

  ```
diff --git a/drave-core/src/gpu.rs b/drave-core/src/gpu.rs
index be0915fb8..6b1eaf9bb 100644
--- a/drave-core/src/gpu.rs
+++ b/drave-core/src/gpu.rs
@@ -158,6 +158,8 @@ pub struct Gpu {
     f_proj_warp: *mut c_void,
     f_tete_lot: *mut c_void,
     f_proj_lot: *mut c_void,
+    f_tete_lot_dp4a: *mut c_void,
+    f_proj_lot_dp4a: *mut c_void,
     f_mxfp4_warp: *mut c_void,
     f_q4k_warp: *mut c_void,
     f_q6k_warp: *mut c_void,
@@ -265,6 +267,14 @@ impl Gpu {
                 eprintln!("{}", erreur(rc, "fonction proj_q8_warp"));
                 return None;
             }
+            let nom_tld = std::ffi::CString::new("tete_q8_lot_dp4a").unwrap();
+            let mut f_tete_lot_dp4a: *mut c_void = std::ptr::null_mut();
+            let rc = cuModuleGetFunction(&mut f_tete_lot_dp4a, module, nom_tld.as_ptr());
+            if rc != 0 { eprintln!("{}", erreur(rc, "fonction tete_q8_lot_dp4a")); return None; }
+            let nom_pld = std::ffi::CString::new("proj_q8_lot_dp4a").unwrap();
+            let mut f_proj_lot_dp4a: *mut c_void = std::ptr::null_mut();
+            let rc = cuModuleGetFunction(&mut f_proj_lot_dp4a, module, nom_pld.as_ptr());
+            if rc != 0 
… [6084 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U3 -- drave-core/src/main.rs", "description": "Show main.rs diff"}`

  ```
diff --git a/drave-core/src/main.rs b/drave-core/src/main.rs
index 9873ca99c..58f5c25ee 100644
--- a/drave-core/src/main.rs
+++ b/drave-core/src/main.rs
@@ -675,6 +675,7 @@ sont ignorés", modes.len(), modes.join(", "), modes[0]);
     if opt.banc_topk > 0 { run_banc_topk(opt); return; }
     if opt.gpu_banc { run_gpu_banc(opt); return; }
     if opt.gpu_banc_lot { run_gpu_banc_lot(opt); return; }
+    if opt.gpu_banc_lot_dp4a { run_gpu_banc_lot_dp4a(opt); return; }
     if opt.k3_essai { run_k3_essai(opt.couches); return; }
     if opt.plan { run_plan(opt); return; }
     if opt.tokenize { run_tokenize(opt); return; }
@@ -1180,7 +1181,7 @@ fn fils(opt: &Options) -> usize {
 #[derive(Default)]
 struct Options {
     // --- sélection du mode
-    infer: bool, ppl: bool, plan: bool, tokenize: bool, gpu_banc: bool, gpu_banc_lot: bool, k3_essai: bool,
+    infer: bool, ppl: bool, plan: bool, tokenize: bool, gpu_banc: bool, gpu_banc_lot: bool, gpu_banc_lot_dp4a: bool, k3_essai: bool,
     /// C1 — descripteur de topologie de régions (docs/plan-cerveau-complet.md).
     topologie: Option<String>,
     /// C1b — identifiant de MA région, sur un nœud relais.
@@ -1531,6 +1532,7 @@ fn analyse
… [3020 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du diff .cu pour vérifier qu'aucun noyau existant n'a bougé

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U6 -- drave-core/gpu/drave_gpu.cu", "description": "Show drave_gpu.cu diff"}`

  ```
diff --git a/drave-core/gpu/drave_gpu.cu b/drave-core/gpu/drave_gpu.cu
index a1cd1bcb4..ed7b061b2 100644
--- a/drave-core/gpu/drave_gpu.cu
+++ b/drave-core/gpu/drave_gpu.cu
@@ -661,12 +661,87 @@ __global__ void proj_q8_lot(const unsigned char* __restrict__ w,
         }
         out[(size_t)b * n_out + o] = acc * sx;
     }
 }
 
 
+// Lot dp4a : activations int8, produit 4x8 bits par instruction (sm_75).
+// Exact pour les activations binaires (0/1) : le produit entier est le meme.
+__global__ void tete_q8_lot_dp4a(const unsigned char* __restrict__ w,
+                                 const signed char* __restrict__ x,
+                                 float* __restrict__ out,
+                                 int n_out, int nb, int B, int R) {
+    extern __shared__ unsigned char ws[];
+    const int n_in = nb * 32;
+    const int r0 = blockIdx.x * R;
+    const int nw = R * nb * 34;
+    for (int i = threadIdx.x; i < nw; i += blockDim.x)
+        ws[i] = w[(size_t)r0 * nb * 34u + i];
+    __syncthreads();
+    for (int idx = threadIdx.x; idx < B * R; idx += blockDim.x) {
+        const int b = idx / R, r = idx % R;
+        const int o = r0 + r;
+        if (o >= n_out) continue;
… [3286 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --numstat -- drave-core/gpu/drave_gpu.ptx && echo \"=== entrées .visible/section touchées ===\" && git diff -U0 -- drave-core/gpu/drave_gpu.ptx | grep -E '^[+-]' | grep -E '\\.visible|\\.entry|\\.section' | head -30", "descr … [38 caractères tronqués]`

  ```
942	365	drave-core/gpu/drave_gpu.ptx
=== entrées .visible/section touchées ===
+.visible .entry tete_q8_lot_dp4a(
+.visible .entry proj_q8_lot_dp4a(
  ```

### 🤖 Assistant

⏵ Le .cu est purement additif ; je traque l'origine des 365 lignes supprimées dans le PTX

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U0 -- drave-core/gpu/drave_gpu.ptx > /tmp/ptx.diff; head -30 /tmp/ptx.diff; echo \"=== suppressions (echantillon) ===\"; grep -E '^-' /tmp/ptx.diff | grep -v '^---' | head -40", "description": "Inspect PTX diff header and d … [10 caractères tronqués]`

  ```
diff --git a/drave-core/gpu/drave_gpu.ptx b/drave-core/gpu/drave_gpu.ptx
index 82cc36c1c..af3183d4e 100644
--- a/drave-core/gpu/drave_gpu.ptx
+++ b/drave-core/gpu/drave_gpu.ptx
@@ -6903,0 +6904,577 @@ $L__BB10_20:
+}
+	// .globl	tete_q8_lot_dp4a        // -- Begin function tete_q8_lot_dp4a
+.visible .entry tete_q8_lot_dp4a(
+	.param .u64 .ptr .align 1 tete_q8_lot_dp4a_param_0,
+	.param .u64 .ptr .align 1 tete_q8_lot_dp4a_param_1,
+	.param .u64 .ptr .align 1 tete_q8_lot_dp4a_param_2,
+	.param .u32 tete_q8_lot_dp4a_param_3,
+	.param .u32 tete_q8_lot_dp4a_param_4,
+	.param .u32 tete_q8_lot_dp4a_param_5,
+	.param .u32 tete_q8_lot_dp4a_param_6
+)                                       // @tete_q8_lot_dp4a
+{
+	.reg .pred 	%p<11>;
+	.reg .b16 	%rs<2>;
+	.reg .b32 	%r<167>;
+	.reg .b64 	%rd<27>;
+
+// %bb.0:
+	ld.param.b32 	%r16, [tete_q8_lot_dp4a_param_6];
+	ld.param.b32 	%r15, [tete_q8_lot_dp4a_param_5];
+	ld.param.b32 	%r14, [tete_q8_lot_dp4a_param_4];
+	ld.param.b64 	%rd10, [tete_q8_lot_dp4a_param_0];
+	cvta.to.global.u64 	%rd1, %rd10;
+	ld.param.b64 	%rd11, [tete_q8_lot_dp4a_param_1];
+	cvta.to.global.u64 	%rd2, %rd11;
=== suppressions (echantillon) ===
-	@%p1 bra 	$L__BB11_3;
-$L__BB
… [2120 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -U0 -- drave-core/gpu/drave_gpu.ptx | grep -E '^@@' | head -40 && echo \"... total hunks: $(git diff -U0 -- drave-core/gpu/drave_gpu.ptx | grep -cE '^@@')\"", "description": "List PTX diff hunks"}`

  ```
@@ -6903,0 +6904,577 @@ $L__BB10_20:
@@ -6953 +7530 @@ $L__BB10_20:
@@ -6958 +7535 @@ $L__BB10_20:
@@ -6968,2 +7545,2 @@ $L__BB11_2:                             // =>This Inner Loop Header: Depth=1
@@ -6972 +7549 @@ $L__BB11_3:
@@ -7028,2 +7605,2 @@ $L__BB11_3:
@@ -7034 +7611 @@ $L__BB11_21:                            //   in Loop: Header=BB11_5 Depth=1
@@ -7038,5 +7615,5 @@ $L__BB11_22:                            //   in Loop: Header=BB11_5 Depth=1
@@ -7047,2 +7624,2 @@ $L__BB11_5:                             // =>This Loop Header: Depth=1
@@ -7054,2 +7631,2 @@ $L__BB11_5:                             // =>This Loop Header: Depth=1
@@ -7095 +7672 @@ $L__BB11_11:                            //   in Loop: Header=BB11_7 Depth=2
@@ -7107,2 +7684,2 @@ $L__BB11_12:                            //   in Loop: Header=BB11_7 Depth=2
@@ -7114,2 +7691,2 @@ $L__BB11_7:                             //   Parent Loop BB11_5 Depth=1
@@ -7117,2 +7694,2 @@ $L__BB11_7:                             //   Parent Loop BB11_5 Depth=1
@@ -7145,2 +7722,2 @@ $L__BB11_7:                             //   Parent Loop BB11_5 Depth=1
@@ -7156,2 +7733,2 @@ $L__BB11_9:                             //   in Loop: Header=BB1
… [1879 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les hunks hors dp4a semblent n'être qu'une renumérotation des labels ; je le prouve par normalisation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show HEAD:drave-core/gpu/drave_gpu.ptx > /tmp/ptx.head && python3 - <<'PY'\nimport re, subprocess\ndiff = subprocess.run(['git','diff','-U0','--','drave-core/gpu/drave_gpu.ptx'],capture_output=True,text=True).stdout\nlines = diff … [1017 caractères tronqués]`

  ```
hunks: 234
hunk0 plus lines: 577 minus: 0
hunks non triviaux (hors renumerotation BB): 86
(5, 'contenu', '$L__BB11_21:                            //   in Loop: Header=BB11_5 Depth=1', '$L__BB13_21:                            //   in Loop: Header=BB13_5 Depth=1')
(6, 'contenu', '$L__BB11_22:                            //   in Loop: Header=BB11_5 Depth=1', '$L__BB13_22:                            //   in Loop: Header=BB13_5 Depth=1')
(7, 'contenu', '                                        //     Child Loop BB11_7 Depth 2', '                                        //     Child Loop BB13_7 Depth 2')
(8, 'contenu', '// %bb.6:                               //   in Loop: Header=BB11_5 Depth=1', '// %bb.6:                               //   in Loop: Header=BB13_5 Depth=1')
(9, 'contenu', '$L__BB11_11:                            //   in Loop: Header=BB11_7 Depth=2', '$L__BB13_11:                            //   in Loop: Header=BB13_7 Depth=2')
(10, 'contenu', '$L__BB11_12:                            //   in Loop: Header=BB11_7 Depth=2', '$L__BB13_12:                            //   in Loop: Header=BB13_7 Depth=2')
(11, 'contenu', '$L__BB11_7:                             //   Parent Loop BB1
… [610 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Normalisation des commentaires `BBxx` puis nouveau contrôle

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, subprocess\ndiff = subprocess.run(['git','diff','-U0','--','drave-core/gpu/drave_gpu.ptx'],capture_output=True,text=True).stdout\nlines = diff.splitlines(); hunks=[]; cur=None\nfor l in lines:\n    if l.s … [845 caractères tronqués]`

  ```
hunks: 234 | hunk0: +577/-0
hunks non triviaux restants: 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat -- drave-core/gpu/drave_gpu.ptx && echo \"=== dp4a dans le fichier actuel ===\" && grep -c dp4a drave-core/gpu/drave_gpu.cu drave-core/gpu/drave_gpu.ptx drave-core/src/gpu.rs drave-core/src/main.rs", "description": "C … [41 caractères tronqués]`

  ```
drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 1 file changed, 942 insertions(+), 365 deletions(-)
=== dp4a dans le fichier actuel ===
drave-core/gpu/drave_gpu.cu:5
drave-core/gpu/drave_gpu.ptx:52
drave-core/src/gpu.rs:21
drave-core/src/main.rs:11
  ```

### 🤖 Assistant

⏵ Toutes les modifications sont dp4a ; restauration des 4 chemins

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git checkout -- drave-core/gpu/drave_gpu.cu drave-core/gpu/drave_gpu.ptx drave-core/src/gpu.rs drave-core/src/main.rs && echo \"checkout exit=$?\" && echo \"=== grep dp4a ===\" && grep -c dp4a drave-core/gpu/drave_gpu.cu drave-core/g … [178 caractères tronqués]`

  ```
checkout exit=0
=== grep dp4a ===
drave-core/gpu/drave_gpu.cu:0
drave-core/gpu/drave_gpu.ptx:0
=== git status drave-core ===
(fin, vide si rien au-dessus)
  ```

### 🤖 Assistant

⏵ Fichiers restaurés (0 et 0) ; je rebuilds le binaire avec le PTX du commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -20 && echo \"=== référence au ptx ===\" && grep -rn \"drave_gpu.ptx\" drave-core/src drave-core/build.rs 2>/dev/null | head; ls -l drave-core/gpu/drave_gpu.ptx", "description": "Check worktree status and PT … [13 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
=== référence au ptx ===
drave-core/src/gpu.rs:40:const PTX: &str = include_str!("../gpu/drave_gpu.ptx");
-rw-r--r--. 1 stephane stephane 308129 26 nov 17:48 drave-core/gpu/drave_gpu.ptx
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && cargo build --release 2>&1 | tail -5", "description": "Build release binary", "timeoutMs": 600000}`

  ```
|
     = note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave") generated 70 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 51.10s
  ```

### 🤖 Assistant

⏵ Build OK ; lancement du banc GPU lot avec limite 8192

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && ls -l ../models/Qwen2.5-0.5B-Q8_0.gguf && DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot --limit 8192 2>&1; echo \"EXIT=$?\"", "description": "Run GPU lot bench limit 8192",  … [20 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 531068480 25 sep 16:52 ../models/Qwen2.5-0.5B-Q8_0.gguf
tête token_embd.weight : 8192 × 896 · lot Q8_0
  B=8   série      1.0 ms · lot      0.5 ms · ×2.24 · écart 2.2e-7
  B=16  série      1.9 ms · lot      0.9 ms · ×2.27 · écart 2.1e-7
  B=32  série      3.6 ms · lot      1.5 ms · ×2.34 · écart 1.9e-7
  B=64  série      7.2 ms · lot      3.2 ms · ×2.28 · écart 2.3e-7
EXIT=0
  ```

### 🤖 Assistant

⏵ PTX chargé, 2.24/2.27/2.34/2.28 ; lancement du banc complet (sans --limit)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot 2>&1; echo \"EXIT=$?\"", "description": "Run full GPU lot bench without limit", "timeoutMs": 330000}`

  ```
tête token_embd.weight : 151936 × 896 · lot Q8_0
  B=8   série     15.7 ms · lot      5.6 ms · ×2.82 · écart 2.1e-7
  B=16  série     28.1 ms · lot     10.4 ms · ×2.69 · écart 2.3e-7
  B=32  série     55.9 ms · lot     17.6 ms · ×3.18 · écart 2.3e-7
  B=64  série    104.4 ms · lot     30.9 ms · ×3.38 · écart 3.1e-7
EXIT=0
  ```

### 🤖 Assistant

⏵ Chiffres relevés ; je compare au rapport et vérifie l'état du GPU

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -l reports/gpu-lot.json && cat reports/gpu-lot.json", "description": "Read gpu-lot report JSON"}`

  ```
-rw-------. 1 stephane stephane 889 25 nov 12:06 reports/gpu-lot.json
{
 "modele": "Qwen2.5-0.5B-Q8_0",
 "tete": [151936, 896],
 "blocs": 28,
 "gpu": "Quadro RTX 5000 (sm_75)",
 "noyau_serie": "tete_q8_warp",
 "noyau_lot": "tete_q8_lot",
 "tuile_lignes": 32,
 "fils": 256,
 "limite_8192": [
  {"B": 8, "serie_ms": 1.1, "lot_ms": 0.5, "x": 2.38, "ecart": 2.2e-7},
  {"B": 16, "serie_ms": 2.0, "lot_ms": 0.7, "x": 2.84, "ecart": 2.1e-7},
  {"B": 32, "serie_ms": 4.1, "lot_ms": 1.3, "x": 3.12, "ecart": 1.9e-7},
  {"B": 64, "serie_ms": 8.3, "lot_ms": 2.8, "x": 2.91, "ecart": 2.3e-7}
 ],
 "complet": [
  {"B": 8, "serie_ms": 15.6, "lot_ms": 5.6, "x": 2.77, "ecart": 2.1e-7},
  {"B": 16, "serie_ms": 28.7, "lot_ms": 10.0, "x": 2.88, "ecart": 2.3e-7},
  {"B": 32, "serie_ms": 55.5, "lot_ms": 23.8, "x": 2.33, "ecart": 2.3e-7},
  {"B": 64, "serie_ms": 104.3, "lot_ms": 51.3, "x": 2.03, "ecart": 3.1e-7}
 ],
 "cpu_ms_64": 704.0,
 "lot_ms_64": 51.3,
 "x_cpu": 13.7
}
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total,clocks.sm,clocks.max.sm,temperature.gpu,power.draw --format=csv 2>&1; echo \"---\"; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv 2>&1 | head", "description": "Check GPU state and running co … [12 caractères tronqués]`

  ```
name, utilization.gpu [%], memory.used [MiB], memory.total [MiB], clocks.current.sm [MHz], clocks.max.sm [MHz], temperature.gpu, power.draw [W]
Quadro RTX 5000, 0 %, 1 MiB, 16384 MiB, 300 MHz, 2100 MHz, 30, 20.18 W
Quadro RTX 5000, 0 %, 1 MiB, 16384 MiB, 300 MHz, 2100 MHz, 28, 16.48 W
---
pid, process_name, used_gpu_memory [MiB]
  ```

### 🤖 Assistant

⏵ GPU au repos ; je répète les deux bancs pour mesurer la variabilité

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show -s --format='%h %ci %s' a4882b240 && echo \"---\" && git log -3 --format='%h %ci %s' -- reports/gpu-lot.json", "description": "Check commit dates and report history"}`

  ```
a4882b240 2026-11-25 22:59:57 -0500 DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE
---
5adfbeb29 2026-11-25 12:07:43 -0500 GPU — LE LOT Q8 : LA TÊTE 2–3× LE NOYAU WARP ET 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && for i in 1 2; do echo \"=== run $i : limite 8192 ===\"; DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot --limit 8192 2>&1; echo \"=== run $i : complet ===\"; DRAVE_GPU=1 timeo … [169 caractères tronqués]`

  ```
=== run 1 : limite 8192 ===
tête token_embd.weight : 8192 × 896 · lot Q8_0
  B=8   série      1.1 ms · lot      0.5 ms · ×2.19 · écart 2.2e-7
  B=16  série      2.0 ms · lot      0.9 ms · ×2.27 · écart 2.1e-7
  B=32  série      3.8 ms · lot      1.7 ms · ×2.26 · écart 1.9e-7
  B=64  série      7.5 ms · lot      3.1 ms · ×2.39 · écart 2.3e-7
=== run 1 : complet ===
tête token_embd.weight : 151936 × 896 · lot Q8_0
  B=8   série     15.3 ms · lot      5.4 ms · ×2.82 · écart 2.1e-7
  B=16  série     27.5 ms · lot      9.3 ms · ×2.95 · écart 2.3e-7
  B=32  série     54.3 ms · lot     18.4 ms · ×2.96 · écart 2.3e-7
  B=64  série     96.2 ms · lot     30.2 ms · ×3.19 · écart 3.1e-7
=== run 2 : limite 8192 ===
tête token_embd.weight : 8192 × 896 · lot Q8_0
  B=8   série      1.0 ms · lot      0.4 ms · ×2.26 · écart 2.2e-7
  B=16  série      1.7 ms · lot      0.8 ms · ×2.15 · écart 2.1e-7
  B=32  série      3.2 ms · lot      1.5 ms · ×2.18 · écart 1.9e-7
  B=64  série      6.3 ms · lot      2.8 ms · ×2.29 · écart 2.3e-7
=== run 2 : complet ===
tête token_embd.weight : 151936 × 896 · lot Q8_0
  B=8   série     13.2 ms · lot      6.4 ms · ×2.07 · écart 2.1e-7
  B=16  série     24.5 ms · lot  
… [174 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écarts identiques au rapport ; je vérifie si le PTX a changé entre le commit de mesure et HEAD

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== commits drave-core entre 5adfbeb29 (mesure) et HEAD ===\" && git log --oneline 5adfbeb29..HEAD -- drave-core | cat; echo \"=== diff des 4 fichiers entre ce commit et HEAD ===\" && git diff --stat 5adfbeb29..HEAD -- drave-c … [193 caractères tronqués]`

  ```
=== commits drave-core entre 5adfbeb29 (mesure) et HEAD ===
=== diff des 4 fichiers entre ce commit et HEAD ===
(vide = identiques)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum drave-core/gpu/drave_gpu.ptx drave-core/gpu/drave_gpu.cu && git status --short drave-core; echo \"status-drave-core-exit=$?\"; echo \"=== patch sauvé ===\"; ls -l /tmp/dp4a-avant.patch; wc -l < /tmp/dp4a-avant.patch", "desc … [56 caractères tronqués]`

  ```
f62bc9e11c8669ec1d2a31b3f33b7ac0fe55374c8002cdc89d8cc3cf34f6e189  drave-core/gpu/drave_gpu.ptx
0181101444ac6f15ef19853fd9cc31fa141fa87726892db78c36f721aeaf7983  drave-core/gpu/drave_gpu.cu
status-drave-core-exit=0
=== patch sauvé ===
-rw-r--r--. 1 stephane stephane 123065 26 nov 17:47 /tmp/dp4a-avant.patch
2943
  ```

### 🤖 Assistant

⏵ Chiffres stables côté écart ; je mesure l'horloge GPU pendant le banc pour expliquer les ×

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nvidia-smi -L && echo \"=== choix du device dans gpu.rs ===\" && grep -n \"cuDeviceGet\\|device 0\\|cuInit\" drave-core/src/gpu.rs | head", "description": "List GPUs and device selection code"}`

  ```
GPU 0: Quadro RTX 5000 (UUID: GPU-ff8cc368-1bb8-ccef-8a76-4d17375e212e)
GPU 1: Quadro RTX 5000 (UUID: GPU-bd161106-3e3e-c50f-161a-2550ab688ce2)
=== choix du device dans gpu.rs ===
18:    fn cuInit(flags: c_uint) -> c_int;
19:    fn cuDeviceGet(dev: *mut c_int, ordinal: c_int) -> c_int;
206:            let rc = cuInit(0);
207:            if rc != 0 { eprintln!("{}", erreur(rc, "cuInit")); return None; }
209:            let rc = cuDeviceGet(&mut dev, ordinal);
210:            if rc != 0 { eprintln!("{}", erreur(rc, "cuDeviceGet")); return None; }
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && ( for i in $(seq 1 120); do nvidia-smi --query-gpu=index,clocks.sm,utilization.gpu,power.draw --format=csv,noheader | tr '\\n' '|'; echo; sleep 0.05; done > /tmp/clocks.txt 2>&1 & ) ; for i in 1 2 3; do DRAVE_GPU=1 timeout … [473 caractères tronqués]`

  ```
=== horloges observées (échantillon non nul) ===
      1 0, 300 MHz, 0 %, 19.08 W 1, 1935 MHz, 3 %, 58.53 W
      1 0, 300 MHz, 0 %, 19.74 W 1, 1935 MHz, 50 %, 58.01 W
      1 0, 300 MHz, 0 %, 20.07 W 1, 300 MHz, 0 %, 16.56 W
      1 0, 300 MHz, 0 %, 20.12 W 1, 300 MHz, 0 %, 16.41 W
      1 0, 600 MHz, 0 %, 19.09 W 1, 1935 MHz, 0 %, 79.30 W
      1 0, 600 MHz, 0 %, 19.18 W 1, 1935 MHz, 0 %, 61.77 W
      1 0, 600 MHz, 0 %, 19.18 W 1, 1935 MHz, 3 %, 58.36 W
      1 0, 600 MHz, 0 %, 19.19 W 1, 1935 MHz, 53 %, 85.33 W
      1 0, 600 MHz, 0 %, 19.20 W 1, 1935 MHz, 53 %, 128.17 W
      1 0, 600 MHz, 0 %, 19.28 W 1, 1935 MHz, 53 %, 110.42 W
=== max par GPU ===
     15 720 MHz
     13 600 MHz
      4 300 MHz
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer** en couches et grappes exécutables par du matériel divers, voire **distribué
en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejouer** des événements.


## 2. Les règles non négociables

1. **Rangement** : `docs/` = état, vision, concepts ; `reports/` =
   résultats mesurés, fiches, JSON ; `journal/` = récit daté ; `data/` = corpus. *Un résultat dans
   `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
   rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
6. **Le miroir entrée/sortie** : toute mesure d'entrée se double d'une mesure de **sortie** (restitution, boucle) ;
   la **fluidité n'est pas la fidélité**. → [`docs/methode/miroir.md`](docs/methode/miroir.md)
7. **La roadmap** ([`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md)) : chaque chantier a une **prochaine action** ; l'ordre est la **valeur** et les **dépendances**, jamais une date. Un chantier est **fini** quand il est
   mesuré, écrit et committé ; il est **marqué**, et le suivant désigné.
8. **Ne jamais bloquer, ne jamais rester en attente** : une question humaine se **consolide** dans `en-cours` et on **continue** ; si une ligne est bloquée (corpus, compte, matériel), on prend la suivante
   — la **file « jamais en attente »** de la roadmap. → [`docs/methode/ressources.md`](docs/methode/ressources.md)
9. **Les illustrations sont des SVG.** Aucun **ASCII art**. Un schéma est un **`.svg`**
   (direct ou généré par **docwatch** depuis `.mmd`/`.puml`) avec `viewBox`, `<title>`, `<desc>`, liens relatifs ; il vit dans
   `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
   → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. **L'agent principal
    coordonne, les sous-agents exécutent** : ce qui prend plus de ~10 min ou qui est parallélisable
    (recherche, mesure, outil, fiche, nettoyage) part en **sous-agents** (2–4 par vague), avec un brief
    autoporteur ; ils ne touchent ni `en-cours`/`roadmap`/`AGENTS`/`journal`, ne commitent pas, et rendent
    un **diff** et ses **preuves** (commandes, chiffres). L'agent principal garde l'état, l'intégration,
    les portes et le commit. **Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de
    fond) : couper (Échap), relire la trace (`tools/garde_boucle.py`), relancer plus étroit — jamais
    attendre des heures. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API ; **réseau local** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH** (DeepSeek Harness, l'agent) est un client API, plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** les autres. **Remisée 11:30 → 19:30** :
    les **tokens** — penser, écrire les scripts, **préparer la nuit** ; **pleine
    19:30 → 11:30** : le **GPU/CPU** (entraîner, tester, OCR, docs) par scripts préparés,
    **l'agent au minimum** (lancer, vérifier, noter). **Deux files** ; pas de tâche
    coûteuse en pleine. `tools/cout_api.py`. →
    [`plans-tarif.md`](docs/pilotage/plans-tarif.md)

## 3. Routage : lire le document de sa tâche, pas les autres

| si la tâche est… | lire |
|---|---|
| comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
| la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
| **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
| comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
| écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
| ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
| **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
| **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
| **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-humaines.md) |
| **dessiner un schéma** | [`docs/methode/illustrations.md`](docs/methode/illustrations.md) |
| lancer ou lire les portes | [`docs/methode/portes.md`](docs/methode/portes.md) |
| étudier Panini/Nipada, la généalogie | [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md) |
| concevoir un test d'entrée/sortie, corriger | [`docs/methode/miroir.md`](docs/methode/miroir.md) |
| planifier une campagne, le matériel | [`docs/methode/ressources.md`](docs/methode/ressources.md) |
| **les jeux symboliques** (surface → RSN-jeu → pensée, 71 langues, maîtres) | [`docs/theorie/jeux-symboliques.md`](docs/theorie/jeux-symboliques.md) |
| **le protocole sémantique** (rejouer, convergence, sens → texte, raisonnement gelé) | [`docs/theorie/protocole-semantique.md`](docs/theorie/protocole-semantique.md) |
| **l'état courant** (synthèse + chantiers + questions) | [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) |
| le **vocabulaire** (couche vs étage, termes du dépôt) | [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md) |
| **trouver un sujet** (un concept, un chantier, une phase) | [`docs/theorie/carte.md`](docs/theorie/carte.md) |
| la carte de la documentation | [`docs/README.md`](docs/README.md) |

> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le document de tâche suffit. Charger « pour être complet » coûte.

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

## 4. Le minimum avant de conclure

- l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
- la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
- la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
- la revue de documentation passe, et les liens résolvent.
- le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
- l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
- les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

</system-reminder>

### 🤖 Assistant

⏵ Le banc tourne sur le GPU qui monte à 1935 MHz ; je vérifie l'ordinal choisi par le code

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '195,225p' drave-core/src/gpu.rs; echo \"=== env device ===\"; grep -rn \"DRAVE_GPU_DEV\\|ordinal\" drave-core/src/gpu.rs | head", "description": "Read GPU device selection code"}`

  ```
}

    pub fn ouvrir(ordinal: c_int) -> Option<Gpu> {
        unsafe {
            // Piège courant : `CUDA_VISIBLE_DEVICES=` (vide) masque TOUS les
            // GPU pour CUDA, alors que nvidia-smi les montre. On l'ignore en
            // le disant, plutôt que de se limiter au CPU sans raison.
            if std::env::var("CUDA_VISIBLE_DEVICES").map(|v| v.trim().is_empty()).unwrap_or(false) {
                std::env::remove_var("CUDA_VISIBLE_DEVICES");
                eprintln!("[gpu] CUDA_VISIBLE_DEVICES vide : ignoré (les GPU redeviennent visibles)");
            }
            let rc = cuInit(0);
            if rc != 0 { eprintln!("{}", erreur(rc, "cuInit")); return None; }
            let mut dev: c_int = 0;
            let rc = cuDeviceGet(&mut dev, ordinal);
            if rc != 0 { eprintln!("{}", erreur(rc, "cuDeviceGet")); return None; }
            // Contexte **créé** plutôt que contexte principal : celui-ci est
            // partagé avec l'affichage et le pilote refuse l'allocation dans
            // certaines configurations (CUDA_ERROR_INVALID_CONTEXT, 201).
            let mut ctx: *mut c_void = std::ptr::null_mut();
            let rc = cuCtxCreate_v2(&mut ctx, 
… [968 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des conditions de mesure dans la fiche du rapport

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -i 'gpu' | head; for f in reports/gpu-lot.md reports/gpu-lot*.md; do [ -f \"$f\" ] && echo \"=== $f ===\" && sed -n '1,80p' \"$f\"; done", "description": "Look for companion GPU lot report fiche"}`

  ```
execution-creuse-gpu.json
gpu-lot.json
gpu-scatter-grille.json
gpu-scatter.json
rapport-gpu-lot.md
rapport-gpu-scatter-grille.md
rapport-gpu-scatter.md
rapport-gpu-scores.md
rapport-gpu-tandem.md
rapport-gpu-tandem-nvlink.md
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Lecture de la fiche rapport-gpu-lot.md

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,100p' reports/rapport-gpu-lot.md", "description": "Read GPU lot report fiche"}`

  ```
# Le lot Q8 sur GPU — la tête 2–3× le noyau warp et 14× le CPU ; le noyau reste borné par le calcul

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-25 ·
> **Verdict** : ✅ le noyau **lot** (`tete_q8_lot`) fait **2,0–3,1×** le noyau warp série et
> **~14×** le CPU sur la tête 151 936 × 896 du Qwen 0,5B ; ✅ exact (écart 2–3·10⁻⁷, l'ordre de
> la somme flottante) ; ⚠️ le gain reste **loin** du 64× de la bande passante — le noyau est
> **borné par le calcul** (170 GMAC/s), la suite est le `__dp4a` / les tenseurs INT8, le lot du
> modèle complet et la tuile LIF.
>
> **Dispositif** : GPU 1 = Quadro RTX 5000 (16 Go, sm_75) ; moteur `drave-core` (Rust,
> `drave_gpu.ptx` clang) ; tête Qwen2.5-0.5B-Q8_0, 151 936 × 896, 28 blocs de 32 ; noyau série
> `tete_q8_warp` (une warp par ligne) ; noyau lot `tete_q8_lot` (tuile de 32 lignes en mémoire
> partagée, 256 fils, B jetons) ; CPU 20 fils ; contrôle = sorties série (le même produit
> entier, seul l'ordre de la somme flottante change).
> **Données** : [`gpu-lot.json`](gpu-lot.json).

## Ce qui est mesuré

Tête complète (151 936 lignes, 144,6 Mo) :

| B | série (ms) | lot (ms) | × | écart |
|---:|---:|---:|---:|-
… [3130 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Dernières vérifications : contenu du patch sauvé et état final

- **bash** `{"command": "grep -c '^diff --git' /tmp/dp4a-avant.patch; grep '^diff --git' /tmp/dp4a-avant.patch; echo \"=== statut final ===\"; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short drave-core; echo \"[drave-core: $(git status --short drave-core | wc -l) ligne(s)]\"; grep -c dp … [117 caractères tronqués]`

  ```
9
diff --git a/drave-core/gpu/drave_gpu.cu b/drave-core/gpu/drave_gpu.cu
diff --git a/drave-core/gpu/drave_gpu.ptx b/drave-core/gpu/drave_gpu.ptx
diff --git a/drave-core/src/gpu.rs b/drave-core/src/gpu.rs
diff --git a/drave-core/src/main.rs b/drave-core/src/main.rs
diff --git a/journal/README.md b/journal/README.md
diff --git a/journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md b/journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
diff --git a/journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md b/journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
diff --git a/journal/sessions/MANIFEST.md b/journal/sessions/MANIFEST.md
diff --git a/journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md b/journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
=== statut final ===
[drave-core: 0 ligne(s)]
drave-core/gpu/drave_gpu.cu:0
drave-core/gpu/drave_gpu.ptx:0
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Nettoyage et vérifications terminés ; transmission du résultat au parent

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "NETTOYAGE dp4a TERMINÉ — code restauré, GPU de nouveau opérationnel, aucun commit.\n\n1) PREUVE SAUVÉE : `git diff > /tmp/dp4a-avant.patch` (123 065 octets, 2 943 lignes, 9 fichiers : les 4 GPU + 5 fichiers journal d'autres agents, non … [3067 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

### 🤖 Assistant

⏵ Rédaction du livrable final

Nettoyage terminé, sans commit. Voici le livrable.

## 1. Preuve sauvée

```
/tmp/dp4a-avant.patch   123 065 octets, 2 943 lignes
```
`git diff --stat` : `drave_gpu.cu +75`, `drave_gpu.ptx +942/−365`, `src/gpu.rs +95/−3`, `src/main.rs +44/−4` ; les 5 fichiers `journal/` du patch appartiennent à d'autres agents et n'ont pas été touchés.

## 2. Contrôle « tout est dp4a »

Le filtre naïf demandé (`grep -v dp4a`) attrape 1 439 lignes, mais l'analyse fine montre que c'est le **corps des noyaux** et la **renumérotation PTX** :

- `.cu` : +75 lignes seulement, les deux noyaux `tete_q8_lot_dp4a` / `proj_q8_lot_dp4a` ; **aucun noyau existant modifié**.
- `.ptx` : 1er hunk = +577 lignes (les deux entrées dp4a) ; les 233 autres hunks forment 365 paires `−/+` **strictement identiques** après normalisation `BB\d+` → uniquement la renumérotation des labels provoquée par l'insertion.
- `src/gpu.rs` et `src/main.rs` : uniquement champs/chargement/méthodes dp4a, option `--gpu-banc-lot-dp4a` et sa fonction de banc.

Aucune modification étrangère : restauration autorisée.

## 3. Restauration vérifiée

`git checkout --` sur les 4 chemins depuis HEAD `a4882b240`.

```
grep -c dp4a drave-core/gpu/drave_gpu.cu → 0
grep -c dp4a drave-core/gpu/drave_gpu.ptx → 0
git status --short drave-core → (vide)
```
PTX restauré : sha256 `f62bc9e11c86…`. `gpu/compiler.sh` non relancé : inutile, `.cu` et `.ptx` restaurés ensemble du même commit et le PTX charge.

## 4. Build

```
warning: `drave-core` (bin "drave") generated 70 warnings ...
    Finished `release` profile [optimized] target(s) in 51.10s
```

## 5. GPU retrouvé (aucun CUDA_ERROR_INVALID_PTX, exit 0)

`--gpu-banc-lot --limit 8192` (8192 × 896) :

```
B=8   série  1.0 ms · lot 0.5 ms · ×2.24 · écart 2.2e-7
B=16  série  1.9 ms · lot 0.9 ms · ×2.27 · écart 2.1e-7
B=32  série  3.6 ms · lot 1.5 ms · ×2.34 · écart 1.9e-7
B=64  série  7.2 ms · lot 3.2 ms · ×2.28 · écart 2.3e-7
```

`--gpu-banc-lot` sans limite (151 936 × 896) :

```
B=8   série  15.7 ms · lot  5.6 ms · ×2.82 · écart 2.1e-7
B=16  série  28.1 ms · lot 10.4 ms · ×2.69 · écart 2.3e-7
B=32  série  55.9 ms · lot 17.6 ms · ×3.18 · écart 2.3e-7
B=64  série 104.4 ms · lot 30.9 ms · ×3.38 · écart 3.1e-7
```
Deux passes supplémentaires : limite 8192 ×2.19–2.39 ; complet ×2.07–3.21.

## 6. Écarts avec `reports/gpu-lot.json` — franchement

- **Les écarts numériques sont identiques** au JSON (2.2/2.1/1.9/2.3·10⁻⁷ et 2.1/2.3/2.3/3.1·10⁻⁷) : même noyau, même arithmétique.
- **Les × diffèrent.** Limite 8192 : 2.24/2.27/2.34/2.28 **vs 2.38/2.84/3.12/2.91** (tous en dessous). Complet : 2.82/2.69/3.18/3.38 **vs 2.77/2.88/2.33/2.03** — B=8/16 proches, mais B=32 lot 17.6–18.4 ms vs 23.8 et B=64 30.1–30.9 ms vs 51.3, donc × **supérieurs** au rapport. Le « 170 GMAC/s » du rapport correspond à 51.3 ms ; aujourd'hui ≈ 285 GMAC/s.
- **Le code est exclu comme cause** : les 4 fichiers du commit de mesure `5adfbeb29` sont byte-identiques à HEAD (`git diff --stat 5adfbeb29..HEAD -- <4 fichiers>` vide), le binaire embarque ce PTX, et les écarts sont bit-à-bit ceux du JSON. Reste l'état horloge/occupation de la machine (GPU 1 Quadro RTX 5000, observé à 1935 MHz pendant les runs ; le rapport ne consigne pas l'horloge) — je ne peux pas trancher au-delà.

## 7. État git

HEAD `a4882b240` ; `drave-core` propre ; `docs/`, `reports/`, `journal/` non modifiés par moi ; **aucun commit**. Le négatif dp4a peut être documenté : le code est revenu au lot Q8 validé et le chemin GPU refonctionne.


## Tour 2

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
RETOURNEMENT : la mesure refaite prouve que `dp4a` N'EST PAS mort. La syntaxe `.s8.s8` était fausse ; ptxas 13 exige `.s32.s32` (ou `.u32.u32`, `.s32.u32`, `.u32.s32`) — vérifié : rc=0, JIT du driver rc=0, SASS `IDP.4A.S8.S8`, résultats numériques exacts. L'ancien rc=0 venait d'un `| head` qui mangeait le code retour.

TA TÂCHE (même périmètre : drave-core seulement, aucun commit) : réintroduire le noyau `dp4a` AVEC LA BONNE SYNTAXE et le mesurer.
1. `git apply --include='drave-core/*' /tmp/dp4a-avant.patch` (réapplique les 4 fichiers GPU seulement ; ne touche pas aux 5 fichiers journal du patch).
2. Remplace les 2 occurrences `dp4a.s8.s8` par `dp4a.s32.s32` dans `drave-core/gpu/drave_gpu.cu` (les noyaux `tete_q8_lot_dp4a` et `proj_q8_lot_dp4a`). Justification : le noyau packe `q` et `xr` qui sont `signed char` → les octets sont signés, `.s32.s32` reproduit exactement `(int)q[j]*(int)xr[j]` du noyau int32.
3. `cd drave-core && bash gpu/compiler.sh && cargo build --release` (le PTX doit régénérer avec 19 noyaux).
4. Mesure les 4 runs et donne les lignes EXACTES :
   - `DRAVE_GPU=1 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a --limit 8192`
   - idem sans `--limit`
   - les 2 mêmes avec `--gpu-banc-lot` (référence int32, pour comparer × et vérifier que la référence n'a pas bougé)
   Aucune erreur `CUDA_ERROR_INVALID_PTX` ne doit apparaître.
5. Contrôle de correction : l'écart dp4a vs int32 doit être ~0 (produit entier exact ; seul l'ordre des sommes flottantes peut donner 1e-7). S'il est grand (>1e-4), c'est le signe : réessaie `.u32.s32` (a = poids, b4 = activations) puis `.u32.u32`, et dis laquelle reproduit l'int32.
6. Laisse les 4 fichiers MODIFIÉS dans l'arbre (ne fais AUCUN `git checkout`, aucun commit). Ne touche ni docs/, ni reports/, ni journal/.
Rapport : commandes, sortie des 4 runs, écarts, × dp4a vs int32 vs série, et le varian gagnant. Si le noyau ne compile pas, donne l'erreur exacte et arrête-toi.

### 🤖 Assistant

⏵ Réapplication du patch dp4a et correction de la syntaxe en `.s32.s32`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo \"=== patch ===\" && ls -l /tmp/dp4a-avant.patch && git apply --stat --include='drave-core/*' /tmp/dp4a-avant.patch", "description": "Check tree status and patch stat"}`

  ```
M AGENTS.md
 M docs/methode/continuite.md
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
?? tools/garde_boucle.py
=== patch ===
-rw-r--r--. 1 stephane stephane 123065 26 nov 17:47 /tmp/dp4a-avant.patch
 drave-core/gpu/drave_gpu.cu  |   75 ++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++
 drave-core/src/main.rs       |   48 ++
 4 files changed, 1161 insertions(+), 367 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' drave-core/gpu/compiler.sh", "description": "Read GPU compiler script"}`

  ```
#!/bin/bash
# Compile les noyaux en PTX — la chaîne qui marche sur cette machine.
#
# nvcc refuse gcc 15/16 (conflit d'en-têtes glibc) ; on passe donc par le
# backend NVPTX de clang, et le pilote compile le PTX à la volée. Comme aucun
# en-tête CUDA n'est disponible sans la boîte à outils, les qualificatifs
# (`__global__`, `__shared__`, …) viennent de `cuda_stub.h` — c'est la seule
# pièce à maintenir si les noyaux grossissent.
set -e
cd "$(dirname "$0")"
BUILTINS="$(clang -print-resource-dir)/include/__clang_cuda_builtin_vars.h"
clang++ -x cuda --cuda-device-only --cuda-gpu-arch=sm_75 -nocudalib -nocudainc \
    -O3 -S -include "$BUILTINS" -include cuda_stub.h -o drave_gpu.ptx drave_gpu.cu
echo "drave_gpu.ptx régénéré ($(grep -c '' drave_gpu.ptx) lignes)"
grep -c 'visible .entry' drave_gpu.ptx | xargs echo "noyaux exportés :"
  ```

### 🤖 Assistant

⏵ Application du patch limitée à drave-core, puis contrôle

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git apply --include='drave-core/*' /tmp/dp4a-avant.patch; echo \"APPLY_EXIT=$?\"; git status --short drave-core; echo \"=== occurrences ===\"; grep -n 'dp4a\\.' drave-core/gpu/drave_gpu.cu; echo \"=== journal intact ? ===\"; git stat … [91 caractères tronqués]`

  ```
APPLY_EXIT=0
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
=== occurrences ===
698:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;
734:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;
=== journal intact ? ===
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
  ```

### 🤖 Assistant

⏵ Lecture de la zone des deux noyaux avant remplacement

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu", "offset": 680, "limit": 64}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu</path>
<type>file</type>
<content>
680:     for (int idx = threadIdx.x; idx < B * R; idx += blockDim.x) {
681:         const int b = idx / R, r = idx % R;
682:         const int o = r0 + r;
683:         if (o >= n_out) continue;
684:         const unsigned char* p = ws + r * nb * 34;
685:         const signed char* xb = x + (size_t)b * n_in;
686:         float acc = 0.0f;
687:         for (int bl = 0; bl < nb; ++bl) {
688:             const float d = f16_en_f32(*reinterpret_cast<const unsigned short*>(p + bl * 34));
689:             const signed char* q = reinterpret_cast<const signed char*>(p + bl * 34 + 2);
690:             const signed char* xr = xb + bl * 32;
691:             int s = 0;
692:             #pragma unroll
693:             for (int j = 0; j < 32; j += 4) {
694:                 int a = (int)(unsigned char)q[j] | ((int)(unsigned char)q[j+1] << 8)
695:                       | ((int)(unsigned char)q[j+2] << 16) | ((int)(unsigned char)q[j+3] << 24);
696:                 int b4 = (int)(unsigned char)xr[j] | ((int)(unsigned char)xr[j+1] << 8)
697:                        | ((int)(unsigned char
… [2386 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Remplacement des deux occurrences par `dp4a.s32.s32` (octets signés)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu", "old_string": "int sd; asm(\"dp4a.s8.s8 %0, %1, %2, %3;\"", "new_string": "int sd; asm(\"dp4a.s32.s32 %0, %1, %2, %3;\"", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu has been updated. All occurrences were successfully replaced.
  ```

### 🤖 Assistant

⏵ Compilation PTX avec la syntaxe corrigée (sortie complète, code retour capturé)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && bash gpu/compiler.sh; echo \"COMPILER_EXIT=$?\"; echo \"=== syntaxe dans le PTX ===\"; grep -n 'dp4a\\.' gpu/drave_gpu.ptx | head; echo \"=== occurrences .s8.s8 restantes ===\"; grep -c 's8\\.s8' gpu/drave_gpu.ptx || true" … [79 caractères tronqués]`

  ```
drave_gpu.ptx régénéré (9634 lignes)
noyaux exportés : 19
COMPILER_EXIT=0
=== syntaxe dans le PTX ===
7022:	dp4a.s32.s32 %r38, %r39, %r40, %r41;
7039:	dp4a.s32.s32 %r42, %r43, %r44, %r38;
7056:	dp4a.s32.s32 %r45, %r46, %r47, %r42;
7073:	dp4a.s32.s32 %r48, %r49, %r50, %r45;
7090:	dp4a.s32.s32 %r51, %r52, %r53, %r48;
7107:	dp4a.s32.s32 %r54, %r55, %r56, %r51;
7124:	dp4a.s32.s32 %r57, %r58, %r59, %r54;
7141:	dp4a.s32.s32 %r60, %r61, %r62, %r57;
7312:	dp4a.s32.s32 %r39, %r40, %r41, %r42;
7329:	dp4a.s32.s32 %r43, %r44, %r45, %r39;
=== occurrences .s8.s8 restantes ===
0
  ```

### 🤖 Assistant

⏵ PTX régénéré (19 noyaux, `.s32.s32`) ; build Rust release

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && cargo build --release 2>&1 | tail -3; echo \"CARGO_EXIT=${PIPESTATUS[0]}\"", "description": "Build release with regenerated PTX", "timeoutMs": 600000}`

  ```
warning: `drave-core` (bin "drave") generated 70 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 56.84s
CARGO_EXIT=0
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer** en couches et grappes exécutables par du matériel divers, voire **distribué
en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejouer** des événements.


## 2. Les règles non négociables

1. **Rangement** : `docs/` = état, vision, concepts ; `reports/` =
   résultats mesurés, fiches, JSON ; `journal/` = récit daté ; `data/` = corpus. *Un résultat dans
   `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
   rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
6. **Le miroir entrée/sortie** : toute mesure d'entrée se double d'une mesure de **sortie** (restitution, boucle) ;
   la **fluidité n'est pas la fidélité**. → [`docs/methode/miroir.md`](docs/methode/miroir.md)
7. **La roadmap** ([`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md)) : chaque chantier a une **prochaine action** ; l'ordre est la **valeur** et les **dépendances**, jamais une date. Un chantier est **fini** quand il est
   mesuré, écrit et committé ; il est **marqué**, et le suivant désigné.
8. **Ne jamais bloquer, ne jamais rester en attente** : une question humaine se **consolide** dans `en-cours` et on **continue** ; si une ligne est bloquée (corpus, compte, matériel), on prend la suivante
   — la **file « jamais en attente »** de la roadmap. → [`docs/methode/ressources.md`](docs/methode/ressources.md)
9. **Les illustrations sont des SVG.** Aucun **ASCII art**. Un schéma est un **`.svg`**
   (direct ou généré par **docwatch** depuis `.mmd`/`.puml`) avec `viewBox`, `<title>`, `<desc>`, liens relatifs ; il vit dans
   `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
   → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. **L'agent principal
    coordonne, les sous-agents exécutent** : 2–4 par vague, brief autoporteur, diff et preuves, sans
    toucher `en-cours`/`roadmap`/`AGENTS`/`journal` ni committer. **Un pas de plus de 30 min sans
    résultat : Échap, `tools/garde_boucle.py`, relance étroite.** **État** : une session
    écrit `en-cours` à la fois ; aucun fait sans sa ligne (`verifie_etat_a_jour.py`). Git : `git add`
    explicite. Clôture : `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API ; **réseau local** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH** (DeepSeek Harness, l'agent) est un client API, plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** les autres. **Remisée 11:30 → 19:30** :
    les **tokens** — penser, écrire les scripts, **préparer la nuit** ; **pleine
    19:30 → 11:30** : le **GPU/CPU** (entraîner, tester, OCR, docs) par scripts préparés,
    **l'agent au minimum** (lancer, vérifier, noter). **Deux files** ; pas de tâche
    coûteuse en pleine. `tools/cout_api.py`. →
    [`plans-tarif.md`](docs/pilotage/plans-tarif.md)

## 3. Routage : lire le document de sa tâche, pas les autres

| si la tâche est… | lire |
|---|---|
| comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
| la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
| **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
| comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
| écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
| ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
| **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
| **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
| **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-humaines.md) |
| **dessiner un schéma** | [`docs/methode/illustrations.md`](docs/methode/illustrations.md) |
| lancer ou lire les portes | [`docs/methode/portes.md`](docs/methode/portes.md) |
| étudier Panini/Nipada, la généalogie | [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md) |
| concevoir un test d'entrée/sortie, corriger | [`docs/methode/miroir.md`](docs/methode/miroir.md) |
| planifier une campagne, le matériel | [`docs/methode/ressources.md`](docs/methode/ressources.md) |
| **les jeux symboliques** (surface → RSN-jeu → pensée, 71 langues, maîtres) | [`docs/theorie/jeux-symboliques.md`](docs/theorie/jeux-symboliques.md) |
| **le protocole sémantique** (rejouer, convergence, sens → texte, raisonnement gelé) | [`docs/theorie/protocole-semantique.md`](docs/theorie/protocole-semantique.md) |
| **l'état courant** (synthèse + chantiers + questions) | [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) |
| le **vocabulaire** (couche vs étage, termes du dépôt) | [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md) |
| **trouver un sujet** (un concept, un chantier, une phase) | [`docs/theorie/carte.md`](docs/theorie/carte.md) |
| la carte de la documentation | [`docs/README.md`](docs/README.md) |

> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le document de tâche suffit. Charger « pour être complet » coûte.

> **Le contexte est un budget** : `AGENTS.md` + `en-cours` + **un** document de tâche ; `tools/taille_documents.py`.

## 4. Le minimum avant de conclure

- l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
- la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
- la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
- la revue de documentation passe, et les liens résolvent.
- le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
- l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
- les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

</system-reminder>

### 🤖 Assistant

⏵ Test du noyau dp4a corrigé : premier run limité à 8192

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a --limit 8192; echo \"RUN_EXIT=$?\"", "description": "Run dp4a bench with limit 8192", "timeoutMs": 330000}`

  ```
tête token_embd.weight : 8192 × 896 · lot dp4a (int8)
  B=8   lot int32      0.4 ms · lot dp4a      0.3 ms · ×1.26 · écart 0.0e0
  B=16  lot int32      0.7 ms · lot dp4a      0.5 ms · ×1.31 · écart 0.0e0
  B=32  lot int32      1.2 ms · lot dp4a      0.9 ms · ×1.35 · écart 0.0e0
  B=64  lot int32      2.0 ms · lot dp4a      1.7 ms · ×1.18 · écart 0.0e0
RUN_EXIT=0
  ```

### 🤖 Assistant

⏵ dp4a exact (écart 0.0) et 1.2–1.35× l'int32 ; run complet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a; echo \"RUN_EXIT=$?\"", "description": "Run dp4a bench without limit", "timeoutMs": 330000}`

  ```
tête token_embd.weight : 151936 × 896 · lot dp4a (int8)
  B=8   lot int32      6.4 ms · lot dp4a      5.0 ms · ×1.27 · écart 0.0e0
  B=16  lot int32      9.3 ms · lot dp4a      7.9 ms · ×1.19 · écart 0.0e0
  B=32  lot int32     17.9 ms · lot dp4a     14.5 ms · ×1.23 · écart 0.0e0
  B=64  lot int32     34.5 ms · lot dp4a     27.3 ms · ×1.26 · écart 0.0e0
RUN_EXIT=0
  ```

### 🤖 Assistant

⏵ Référence int32 (série vs lot) limitée puis complète

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && echo \"=== --gpu-banc-lot --limit 8192 ===\"; DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot --limit 8192; echo \"RUN1_EXIT=$?\"; echo \"=== --gpu-banc-lot (complet) ===\"; D … [185 caractères tronqués]`

  ```
=== --gpu-banc-lot --limit 8192 ===
tête token_embd.weight : 8192 × 896 · lot Q8_0
  B=8   série      1.1 ms · lot      0.5 ms · ×2.29 · écart 2.2e-7
  B=16  série      1.9 ms · lot      0.8 ms · ×2.31 · écart 2.1e-7
  B=32  série      3.6 ms · lot      1.6 ms · ×2.32 · écart 1.9e-7
  B=64  série      7.2 ms · lot      2.8 ms · ×2.54 · écart 2.3e-7
RUN1_EXIT=0
=== --gpu-banc-lot (complet) ===
tête token_embd.weight : 151936 × 896 · lot Q8_0
  B=8   série     15.7 ms · lot      6.6 ms · ×2.39 · écart 2.1e-7
  B=16  série     28.9 ms · lot      9.9 ms · ×2.92 · écart 2.3e-7
  B=32  série     56.8 ms · lot     18.6 ms · ×3.05 · écart 2.3e-7
  B=64  série    110.0 ms · lot     33.9 ms · ×3.24 · écart 3.1e-7
RUN2_EXIT=0
  ```

### 🤖 Assistant

⏵ Seconde passe pour la stabilité et contrôle de l'état des 4 fichiers

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && echo \"=== passe 2 : dp4a 8192 ===\"; DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a --limit 8192; echo \"E=$?\"; echo \"=== passe 2 : dp4a complet ===\"; DRAVE_GPU=1 ti … [481 caractères tronqués]`

  ```
=== passe 2 : dp4a 8192 ===
tête token_embd.weight : 8192 × 896 · lot dp4a (int8)
  B=8   lot int32      0.5 ms · lot dp4a      0.4 ms · ×1.23 · écart 0.0e0
  B=16  lot int32      0.7 ms · lot dp4a      0.8 ms · ×0.92 · écart 0.0e0
  B=32  lot int32      1.1 ms · lot dp4a      1.4 ms · ×0.77 · écart 0.0e0
  B=64  lot int32      2.0 ms · lot dp4a      2.5 ms · ×0.81 · écart 0.0e0
E=0
=== passe 2 : dp4a complet ===
tête token_embd.weight : 151936 × 896 · lot dp4a (int8)
  B=8   lot int32      5.5 ms · lot dp4a      5.6 ms · ×0.98 · écart 0.0e0
  B=16  lot int32      9.3 ms · lot dp4a      7.8 ms · ×1.19 · écart 0.0e0
  B=32  lot int32     16.1 ms · lot dp4a     14.3 ms · ×1.12 · écart 0.0e0
  B=64  lot int32     34.3 ms · lot dp4a     27.5 ms · ×1.25 · écart 0.0e0
E=0
=== passe 2 : lot 8192 ===
tête token_embd.weight : 8192 × 896 · lot Q8_0
  B=8   série      1.1 ms · lot      0.5 ms · ×2.19 · écart 2.2e-7
  B=16  série      2.0 ms · lot      0.8 ms · ×2.31 · écart 2.1e-7
  B=32  série      3.6 ms · lot      1.7 ms · ×2.16 · écart 1.9e-7
  B=64  série      7.2 ms · lot      3.2 ms · ×2.25 · écart 2.3e-7
E=0
=== passe 2 : lot complet ===
tête token_embd.weight : 151936 × 896 · lot Q8_
… [273 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== noyaux PTX ===\"; grep -c 'visible .entry' drave-core/gpu/drave_gpu.ptx; echo \"=== statut ===\"; git status --short drave-core; echo \"=== diff stat vs HEAD ===\"; git diff --stat -- drave-core; echo \"=== dp4a.cu ===\";  … [97 caractères tronqués]`

  ```
=== noyaux PTX ===
19
=== statut ===
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
=== diff stat vs HEAD ===
 drave-core/gpu/drave_gpu.cu  |   75 +++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++-
 drave-core/src/main.rs       |   48 +-
 4 files changed, 1161 insertions(+), 367 deletions(-)
=== dp4a.cu ===
698:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;
734:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;
  ```

### 🤖 Assistant

⏵ Vérification du SASS (`IDP.4A.S8.S8`) et passe 3 pour stabiliser les ×

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && which ptxas cuobjdump nvdisasm 2>&1; ptxas -arch=sm_75 drave-core/gpu/drave_gpu.ptx -o /tmp/drave_gpu.cubin; echo \"PTXAS_EXIT=$?\"; cuobjdump -sass /tmp/drave_gpu.cubin 2>/dev/null | grep -E 'IDP\\.4A' | sort | uniq -c", "descriptio … [62 caractères tronqués]`

  ```
/usr/local/cuda-13/bin/ptxas
/usr/local/cuda-13/bin/cuobjdump
/usr/local/cuda-13/bin/nvdisasm
PTXAS_EXIT=0
      2         /*0b80*/                   IDP.4A.S8.S8 R32, R32, R35, RZ ;                         /* 0x0000002320207226 */
      2         /*0bf0*/                   IDP.4A.S8.S8 R32, R55, R56, R32 ;                        /* 0x0000003837207226 */
      2         /*0c20*/                   IDP.4A.S8.S8 R18, R53, R18, R32 ;                        /* 0x0000001235127226 */
      2         /*0c70*/                   IDP.4A.S8.S8 R17, R21, R17, R18 ;                        /* 0x0000001115117226 */
      2         /*0cc0*/                   IDP.4A.S8.S8 R17, R24, R19, R17 ;                        /* 0x0000001318117226 */
      2         /*0d30*/                   IDP.4A.S8.S8 R17, R26, R38, R17 ;                        /* 0x000000261a117226 */
      2         /*0d60*/                   IDP.4A.S8.S8 R17, R20, R42, R17 ;                        /* 0x0000002a14117226 */
      2         /*0da0*/                   IDP.4A.S8.S8 R17, R54, R46, R17 ;                        /* 0x0000002e36117226 */
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && for i in 3 4 5; do echo \"=== dp4a complet passe $i ===\"; DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a; echo \"E=$?\"; done", "description": "Three more full dp4a pas … [26 caractères tronqués]`

  ```
=== dp4a complet passe 3 ===
tête token_embd.weight : 151936 × 896 · lot dp4a (int8)
  B=8   lot int32      6.5 ms · lot dp4a      4.9 ms · ×1.32 · écart 0.0e0
  B=16  lot int32      9.0 ms · lot dp4a      7.9 ms · ×1.14 · écart 0.0e0
  B=32  lot int32     18.0 ms · lot dp4a     15.0 ms · ×1.20 · écart 0.0e0
  B=64  lot int32     36.2 ms · lot dp4a     27.9 ms · ×1.30 · écart 0.0e0
E=0
=== dp4a complet passe 4 ===
tête token_embd.weight : 151936 × 896 · lot dp4a (int8)
  B=8   lot int32      6.7 ms · lot dp4a      5.1 ms · ×1.31 · écart 0.0e0
  B=16  lot int32      9.6 ms · lot dp4a      9.3 ms · ×1.03 · écart 0.0e0
  B=32  lot int32     19.4 ms · lot dp4a     15.5 ms · ×1.25 · écart 0.0e0
  B=64  lot int32     37.5 ms · lot dp4a     29.6 ms · ×1.27 · écart 0.0e0
E=0
=== dp4a complet passe 5 ===
tête token_embd.weight : 151936 × 896 · lot dp4a (int8)
  B=8   lot int32      6.0 ms · lot dp4a      4.4 ms · ×1.37 · écart 0.0e0
  B=16  lot int32      7.8 ms · lot dp4a      6.9 ms · ×1.14 · écart 0.0e0
  B=32  lot int32     15.2 ms · lot dp4a     13.0 ms · ×1.17 · écart 0.0e0
  B=64  lot int32     30.4 ms · lot dp4a     23.9 ms · ×1.27 · écart 0.0e0
E=0
  ```

### 🤖 Assistant

⏵ SASS confirmé (`IDP.4A.S8.S8`) ; trois passes de plus à 8192 pour le bruit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && for i in 3 4 5; do echo \"=== dp4a 8192 passe $i ===\"; DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a --limit 8192; echo \"E=$?\"; done", "description": "Three more 819 … [36 caractères tronqués]`

  ```
=== dp4a 8192 passe 3 ===
tête token_embd.weight : 8192 × 896 · lot dp4a (int8)
  B=8   lot int32      0.5 ms · lot dp4a      0.5 ms · ×1.16 · écart 0.0e0
  B=16  lot int32      0.7 ms · lot dp4a      0.8 ms · ×0.93 · écart 0.0e0
  B=32  lot int32      1.1 ms · lot dp4a      1.5 ms · ×0.75 · écart 0.0e0
  B=64  lot int32      2.0 ms · lot dp4a      2.7 ms · ×0.75 · écart 0.0e0
E=0
=== dp4a 8192 passe 4 ===
tête token_embd.weight : 8192 × 896 · lot dp4a (int8)
  B=8   lot int32      0.5 ms · lot dp4a      0.4 ms · ×1.18 · écart 0.0e0
  B=16  lot int32      0.8 ms · lot dp4a      0.8 ms · ×0.99 · écart 0.0e0
  B=32  lot int32      1.1 ms · lot dp4a      1.4 ms · ×0.78 · écart 0.0e0
  B=64  lot int32      2.0 ms · lot dp4a      2.7 ms · ×0.75 · écart 0.0e0
E=0
=== dp4a 8192 passe 5 ===
tête token_embd.weight : 8192 × 896 · lot dp4a (int8)
  B=8   lot int32      0.5 ms · lot dp4a      0.4 ms · ×1.09 · écart 0.0e0
  B=16  lot int32      0.7 ms · lot dp4a      0.7 ms · ×0.97 · écart 0.0e0
  B=32  lot int32      1.0 ms · lot dp4a      1.3 ms · ×0.81 · écart 0.0e0
  B=64  lot int32      2.0 ms · lot dp4a      2.4 ms · ×0.81 · écart 0.0e0
E=0
  ```

### 🤖 Assistant

⏵ Contrôles finaux avant le rapport : 16 instructions dp4a, état git, diff inchangé

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"instructions dp4a.s32.s32 dans le PTX: $(grep -c 'dp4a\\.s32\\.s32' drave-core/gpu/drave_gpu.ptx)\"; echo \"entrées dp4a: $(grep -c 'visible .entry tete_q8_lot_dp4a\\|visible .entry proj_q8_lot_dp4a' drave-core/gpu/drave_gpu.p … [259 caractères tronqués]`

  ```
instructions dp4a.s32.s32 dans le PTX: 16
entrées dp4a: 2
s8.s8 restants: 0
=== status ===
 M AGENTS.md
 M docs/methode/continuite.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
?? tools/garde_boucle.py
=== diff drave-core ===
 drave-core/gpu/drave_gpu.cu  |   75 +++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++-
 drave-core/src/main.rs       |   48 +-
 4 files changed, 1161 insertions(+), 367 deletions(-)
  ```

### 🤖 Assistant

⏵ Résultats complets ; transmission au parent puis livrable final

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "dp4a RÉINTRODUIT AVEC .s32.s32 : compile, charge, EXACT, mais gain modeste (~1,2×) — les 4 fichiers sont LAISSÉS MODIFIÉS, aucun commit, rien d'autre touché.\n\n1) RÉAPPLICATION : `git apply --include='drave-core/*' /tmp/dp4a-avant.pat … [3382 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

### 🤖 Assistant

⏵ Livrable final : dp4a réintroduit, mesuré, arbre modifié

## Résultat

`dp4a` **n'est pas mort** : avec `.s32.s32` (le qualifier porte sur les **octets**, pas le registre), le PTX compile, le driver le charge, et le résultat est **exact**. Mais le gain est **modeste (~1,2×)**, pas ×4.

## Commandes et compilation

```
git apply --include='drave-core/*' /tmp/dp4a-avant.patch   → exit 0
# 2× : dp4a.s8.s8 → dp4a.s32.s32 (lignes 698, 734 de drave_gpu.cu)
bash gpu/compiler.sh → exit 0 : « drave_gpu.ptx régénéré (9634 lignes) »
                                « noyaux exportés : 19 »
cargo build --release → exit 0 (56,84 s)
```
PTX : 16 instructions `dp4a.s32.s32` (8 par noyau), 2 entrées dp4a, 0 `s8.s8`. `ptxas -arch=sm_75` → exit 0, et `cuobjdump -sass` montre bien **`IDP.4A.S8.S8`** dans les deux noyaux.

## Les 4 runs (passe 1, aucune erreur `CUDA_ERROR_INVALID_PTX`)

`--gpu-banc-lot-dp4a --limit 8192` :
```
B=8   int32  0.4 ms · dp4a  0.3 ms · ×1.26 · écart 0.0e0
B=16  int32  0.7 ms · dp4a  0.5 ms · ×1.31 · écart 0.0e0
B=32  int32  1.2 ms · dp4a  0.9 ms · ×1.35 · écart 0.0e0
B=64  int32  2.0 ms · dp4a  1.7 ms · ×1.18 · écart 0.0e0
```
`--gpu-banc-lot-dp4a` complet :
```
B=8   int32  6.4 ms · dp4a  5.0 ms · ×1.27 · écart 0.0e0
B=16  int32  9.3 ms · dp4a  7.9 ms · ×1.19 · écart 0.0e0
B=32  int32 17.9 ms · dp4a 14.5 ms · ×1.23 · écart 0.0e0
B=64  int32 34.5 ms · dp4a 27.3 ms · ×1.26 · écart 0.0e0
```
`--gpu-banc-lot --limit 8192` (référence int32/série) : 1.1/0.5 ×2.29 ; 1.9/0.8 ×2.31 ; 3.6/1.6 ×2.32 ; 7.2/2.8 ×2.54 ; écarts 2.2/2.1/1.9/2.3e-7.
`--gpu-banc-lot` complet : 15.7/6.6 ×2.39 ; 28.9/9.9 ×2.92 ; 56.8/18.6 ×3.05 ; 110.0/33.9 ×3.24 ; écarts 2.1/2.3/2.3/3.1e-7.

La référence int32 **n'a pas bougé** (×2,19–2,54 et ×2,07–3,38 selon les passes, contre 2,24–2,39 et 2,07–3,38 avant dp4a).

## Répétitions (5 passes) — honnêtement

La passe 1 à 8192 était un **outlier**. Médianes :
- **Complet, dp4a/int32** : ×1,31 (B=8), ×1,14 (B=16), ×1,20 (B=32), ×1,26 (B=64) → **≈1,2–1,3×**.
- **Limite 8192** : ×1,18, ×0,97, ×0,78, ×0,81 → sur la petite tête dp4a est **plus lent** à B≥16.
- **dp4a vs série** (dérivé, produits de ratios de runs différents) : complet ≈3,1 / 3,3 / 3,8 / 4,0 ; 8192 ≈2,7 / 2,2 / 1,7 / 1,8.

Hypothèse du faible gain : l'emballage des 4 octets (loads + shifts + ors) que l'int32 ne paie pas, et une tête qui reste à ~320 GMAC/s (8,7 GMAC en ~27 ms), très loin du pic int8 → elle n'est pas bornée par le calcul, donc `IDP4A` ne peut pas donner ×4.

## Correction et variante

- **Écart dp4a vs int32 = 0,0e0 partout** (toutes tailles, toutes passes) : produit entier exact, bien sous 1e-4.
- **Variante gagnante : `.s32.s32`** — inutile d'essayer `.u32.s32`/`.u32.u32`, qui interpréteraient mal les poids Q8 négatifs. Réserve : le banc n'emploie que des activations **0/1** (les signes des poids sont exercés, ceux des activations non).

## État

Les **4 fichiers sont laissés modifiés** dans l'arbre (`+75 / 942+−365 / +95−3 / +44−4`), **aucun commit**, aucun `git checkout`. `docs/`, `reports/`, `journal/` non touchés.

