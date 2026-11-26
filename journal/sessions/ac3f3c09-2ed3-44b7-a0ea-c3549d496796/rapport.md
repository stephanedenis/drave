# Session ac3f3c09 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-11-26/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ac3f3c09-2ed3-44b7-a0ea-c3549d496796` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-26 17:47 |
| Durée | 0.6 h |
| Tours | 2 |
| Messages | 68 |
| Appels d'outils | 74 |
| Fichiers touchés | 1 |
| Commandes | 37 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu modifies UNIQUEMENT docs/methode/continuite.md : deux sections ajoutées, ≤ 45 lignes au total, style du fichier. Ne touche ni AGENTS.md, ni docs/pilotage/en-cours.md, ni roadmap, ni journal/, ni tools/. Ne commit pas. Réponds en français.  CONTEXTE. (1) La session DSH f0a900f6 a perdu 27 h dans deux pas de raisonnement dégénérés (8 h 47 et  … [2476 caractères tronqués]

**Tour 2** — Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message:  Ta mesure du budget est la bonne alerte : il faut passer sous 1 200 mots SANS perdre de règle, et le T0 (AGENTS + en-cours + le plus gros doc de docs/methode) doit rester ≤ 4 000. Cible : continuite.md ≤ 1 160 mots.  Fais une passe de COMPRESSION par redites uniquement, en gardant intactes toutes les règles. Sont candidats (vérifie chaque … [1120 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu modifies UNIQUEMENT docs/methode/continuite.md : deux sections … [2756 caractères tronqués]

*41 appels d'outils.* Actions notables :

- bash — Count lines and list tools
- read
- bash — Check tools and anchor references
- bash — Show git status and recent log
- bash — Run document size check
- bash — Run documentation review baseline
- bash — Measure exact word counts and margins
- bash — Check tool and doc dependencies
- bash — Inspect en-cours checker expectations
- bash — Re-check file state and word count
- bash — Inspect working-tree changes
- bash — Count words per section
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- bash — Measure words, lines, diff stats
- … et 23 autres

**Synthèse produite :**

⏵ Rendu final : diff et sorties des vérifications

\## Livrable

`docs/methode/continuite.md` seul fichier modifié (non commité), reparti de HEAD : **26 insertions, 5 suppressions** (4 = titres renumérotés, 1 = titre §2 renommé). Aucune autre suppression ni reformulation.

\### Diff exact

```diff
diff --git a/docs/methode/continuite.md b/docs/methode/continuite.md
index 86df3060a..0e1dcba13 100644
--- a/docs/methode/continuite.md
+++ b/docs/methode/continuite.md
@@ -22,7 +22,13 @@
   [`REPRISE`](../../REPRISE.md), committer, puis `update_goal resume`.
 - **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.
 
-## 2. Les sous-agents
+## 2. L'agent principal coordonne, les sous-agents exécutent
+
+**Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallélise part en **sous-agent**,
+**2 à 4 par vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves à
+rendre). Les sous-agents ne touchent ni `en-cours`, ni `roadmap`, ni `AGENTS`, ni `journal/`, et ne
+commitent pas ; ils rendent un **diff** et leurs **preuves** (commandes, chiffres). L'agent principal
+garde l'**état**, l'**intégration**, les **portes** et le **commit**.
 
\ ### Quand déléguer
 
@@ -75,7 +81,22 @@ La session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **
 **marque la roadmap**. Un résultat de sous-agent n'est **pas fini** tant qu'il n'est pas intégré :
 le sous-agent ne clôt pas la tâche, il la rend intégrale.
 
-## 3. La discipline de `en-cours`
+## 3. Surveiller le débit d'un pas
+
+**Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même
+fragment répété — `**the` pesait **90 %** puis **98 %** des mots — et un **délai inter-token** qui monte
+(11 ms → 81 s).
+
+**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**. Jamais de
+relance à l'identique.
+
+**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** — 27 h perdues —, `maxTokens`
+256 000 et `reasoningEffort` max **sans échéance** ; ni outil bloqué ni réseau, l'agent principal était
+inerte.
+
+**Règle** : ne jamais attendre des heures ; le brief porte une **échéance** et un **critère d'arrêt**.
+
+## 4. La discipline de `en-cours`
 
 `docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les
 fiches sont des résultats, la roadmap est le plan : aucun ne remplace l'état.
@@ -123,17 +144,17 @@ Un nouvel agent lit `AGENTS
… [2417 caractères tronqués]

### Tour 2 — Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message:  Ta mesure du budget est la bonne alerte : il faut passer sou … [1400 caractères tronqués]

*33 appels d'outils.* Actions notables :

- read
- bash — List blocks with word counts
- bash — Check new AGENTS weight and T0 feasibility
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- bash — Measure after compression pass
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- bash — Measure second compression pass
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md`
- bash — Measure exact current word count
- … et 18 autres

**Synthèse produite :**

⏵ Rendu final : chiffres, vérifications et fusions

\## Résultat

`docs/methode/continuite.md` : **1 158 mots** (cible 1 158), 147 lignes, seul fichier modifié, non commité.

```text
1 file changed, 57 insertions(+), 51 deletions(-)
```

\## Vérifications

```text
$ python3 tools/taille_documents.py        → EXIT 0
  T0 max : 3991 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
```

```text
$ python3 tools/revue_documentation.py     → EXIT 1
  ❌ 3 anomalie(s) :
     · compteurs : en-cours.md dit 1242 JSON, le disque en a 1243
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)  ×2
```

**Aucune anomalie sur `continuite.md`** : les 3 restantes viennent de changements concurrents (`en-cours.md`, `roadmap.md`, hors de mon périmètre). `tools/garde_boucle.py` existe désormais : le chemin mort a disparu.

\## Fusions (mots avant → après)

| bloc | avant | après | gain |
|---|---|---|---|
| §1 tableau — ligne « fin de cycle » absorbée par la Règle d'or | 101 | 68 | 33 |
| §1 puces — compteur, sous-chantier, cycle de nuit | 77 | 61 | 16 |
| §2 « Un seul écrivain » absorbé dans le paragraphe | 23 | 0 | 23 |
| §2 « L'intégration » | 39 | 23 | 16 |
| §2 « Pas de logs…tableau de mesures » | 14 | 8 | 6 |
| §4 tableau — `sessions actives` → renvoi, `écriture` → hook nommé | 197 | 178 | 19 |
| §4 « Lecture » + « Un nouvel agent » (REPRISE, journal conservés) | 38+43 | 51 | 30 |
| §4 « Écriture » — règle déjà au tableau, garde `porte-etat.sh` + Git | 49 | 22 | 27 |
| §4 liste de reprise — champs donnés une seule fois, puces couvertes | 87 | 45 | 42 |
| §4 « Sessions terminées » + « chaque rapport renvoie… » | 18+43 | 30 | 31 |
| §4 intro, « Contrat de synergie », §5, §7 | 145 | 129 | 16 |

**Gardés intacts** : les 11 règles du tableau §4 (comptées : 11), le contrat de prompt en 7 points, le rapport en 10 lignes, les sections 1–7, les deux sections neuves. Chiffres vérifiés par `grep` : 8 h 47, 18 h 17, 27 h, 90 %, 98 %, 11 ms → 81 s, `maxTokens`, `reasoningEffort`, `tools/garde_boucle.py`, règle des 30 min.

La compression a dû toucher l'existant : les deux sections neuves pèsent +174 mots (68 + 106), il fallait donc en retirer 216. Détails absorbés (restaurables si besoin) : « il n'explore pas » (4), « plusieurs heures et délégations possibles » (6), « si la limite tombe avant un résultat » (7), « la roadmap est le plan » (5), « le sous-agent possède son périmètre » (5), « pas de tableau de
… [31 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md` | 3 | 25 |

### Commandes exécutées (échantillon)

- **T1** Count lines and list tools
- **T1** Check tools and anchor references
- **T1** Show git status and recent log
- **T1** Run document size check
- **T1** Run documentation review baseline
- **T1** Measure exact word counts and margins
- **T1** Check tool and doc dependencies
- **T1** Inspect en-cours checker expectations
- **T1** Re-check file state and word count
- **T1** Inspect working-tree changes
- **T1** Count words per section
- **T1** Measure words, lines, diff stats
- **T1** Compute T0 with updated AGENTS
- **T1** Re-measure word count
- **T1** Restore file from HEAD and list headings
- **T1** Check garde_boucle existence and AGENTS mention
- **T1** Confirm restored state and word count
- **T1** Show exact diff and headings
- **T1** Run document budget check
- **T1** Run documentation review
- **T1** Capture real exit codes and messages
- **T1** Final line, status, word counts
- **T2** List blocks with word counts
- **T2** Check new AGENTS weight and T0 feasibility
- **T2** Measure after compression pass
- **T2** Measure second compression pass
- **T2** Measure exact current word count
- **T2** Measure after section trims
- **T2** Measure final word count
- **T2** Run budget and doc review checks
- **T2** Check rules, sections, and incident figures
- **T2** Check tool existence and diff stats
- **T2** Compare sections and key blocks before/after
- **T2** Final checks after last edit
- **T2** Show full review output and file status
- **T2** Measure key blocks before and after
- **T2** Measure list block and show full diff

## 4. Mesures et résultats marquants

- **T1** `+fragment répété — `**the` pesait **90 %** puis **98 %** des mots — et un **délai inter-token** qui monte`
- **T1** `+(11 ms → 81 s).`
- **T2** `1 11 ms → 81 s`
- **T2** `+fragment répété (`**the` : **90 %** puis **98 %** des mots), un **délai inter-token** qui monte`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)   ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigatio
- **T1** : revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)   ❌ 2 anomalie(s) :      · chemin mort : docs/methode/continuite.md:90 → tools/garde_boucle.py      · chemi

