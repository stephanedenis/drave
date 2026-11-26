# Continuité — cycles longs, sous-agents, état unique

> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni
> résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
>
> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
> porte sa **prochaine action**, et que la roadmap est à jour — jamais « le temps est écoulé ».

## 1. Les cycles DSH

| réglage | valeur | pourquoi |
|---|---|---|
| `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif |
| goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
| reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |

- **Un cycle = un sous-chantier**, pas un round.
- **Le cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ;
  l'agent lance, vérifie, note. [`plans-tarif`](../pilotage/plans-tarif.md) § 3.
- **On ne s'arrête pas sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), committer,
  puis `update_goal resume`.
- **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.

## 2. L'agent principal coordonne, les sous-agents exécutent

Ce qui prend plus de ~10 min ou se parallélise part en **sous-agent**, **2 à 4
par vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves). Les
sous-agents ne touchent ni `en-cours`, ni `roadmap`, ni `AGENTS`, ni `journal/`, ne commitent pas, et
rendent un **diff** et les **preuves** (commandes, chiffres). L'agent principal garde l'**état**,
l'**intégration**, les **portes** et le **commit** ; un seul écrivain par fichier.

### Quand déléguer

- **deux tâches indépendantes** : **2 à 4** en parallèle ;
- une tâche **longue et isolée** ;
- une **revue adverse** ou une **continuation** : `subagent_fork`.

**On ne délègue pas** : une édition triviale d'une ligne, l'écriture de `en-cours`/`roadmap`/`AGENTS`,
la décision humaine, ou deux agents sur le **même fichier**.

### Comment

| outil | usage |
|---|---|
| `subagent` | tâche autonome, sans contexte de la conversation |
| `subagent_fork` | revue, continuation, analyse qui s'appuie sur la conversation |
| `workflow` | **fan-out** sur beaucoup d'items indépendants (audit, migration) |

**Contrat de prompt** (obligatoire) :

1. **objectif** en une phrase, et le résultat attendu ;
2. **fichiers autorisés** — rien d'autre ;
3. **livrable** : fichier, mesure, diff, rapport ;
4. **critères d'acceptation** et **contrôle négatif** ;
5. **condition d'arrêt** (temps, essais, succès) ;
6. **format de rapport** : les **10 lignes** ci-dessous ;
7. **interdits** : `en-cours`, `roadmap`, `AGENTS`, les fichiers d'un autre agent.

### Le rapport d'un sous-agent (10 lignes)

1. **fait** — ce qui est terminé, avec le chiffre ;
2. **fichiers** — les chemins touchés ;
3. **mesure** — la commande et le résultat ;
4. **contrôle négatif** — ce qui aurait dû échouer ;
5. **ce qui pourrait le rendre faux** ;
6. **limites** — ce qui n'a pas été testé ;
7. **prochaine action** ;
8. **diff d'état** — la ligne exacte à mettre dans `en-cours` ;
9. **commit** — le hash, ou « aucun » ;
10. **blocage** — nommé, ou « aucun ».

Pas de logs, pas de récit de tâtonnements.

### L'intégration

La session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **commite** et **marque la
roadmap** ; sans cela, le résultat n'est **pas fini**.

## 3. Surveiller le débit d'un pas

**Un pas de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même
fragment répété (`**the` : **90 %** puis **98 %** des mots), un **délai inter-token** qui monte
(11 ms → 81 s).

**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**.

**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** (27 h perdues), `maxTokens`
256 000 et `reasoningEffort` max, **sans échéance** ; ni outil ni réseau, l'agent principal était inerte.

**Règle** : ne jamais attendre des heures ; le brief porte **échéance** et **critère d'arrêt**.

## 4. La discipline de `en-cours`

`docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les fiches
des résultats : aucun ne remplace l'état.

| règle | détail |
|---|---|
| **budget** | **≤ 2 000 mots** ; au-delà, on **coupe** (résumé + lien), on ne relève pas |
| **cadence** | mise à jour **à chaque cycle** et **avant chaque commit de clôture** |
| **une ligne par résultat** | le chiffre + le lien vers la fiche ; jamais le protocole |
| **prochaine action** | toujours nommée, avec son identifiant (N0.3b, N2.4…) |
| **écriture** | une session écrit `en-cours` **à la fois** ; aucun fait sans sa ligne (hook `verifie_etat_a_jour.py`) |
| **sessions actives** | une sous-section par session : les **champs** ci-dessous ; le rôle nomme le chantier |
| **plan** | `journal/sessions/<id>/plan.md` |
| **bloquants** | un bloquant par chantier A/B/N/R, même « aucun » |
| **questions ouvertes** | **5 au plus**, chacune avec ce qui la débloque |
| **pas de logs** | pas de tableaux de mesures, pas de séries, pas de récit de round |
| **pas de doublon** | un résultat n'apparaît qu'une fois ; on supprime la ligne périmée |

**Contrat de synergie** : le **plan**, l'**ambition**, la **stratégie** et l'**objectif final** disent ce
que la session réserve, attend des autres, et quand elle s'arrête.

**Lecture** : `AGENTS.md` + `en-cours` (« Sessions en cours », « Les chantiers et leurs bloquants »,
« Ce qui reste ») + **un** document de tâche, puis [`REPRISE`](../../REPRISE.md) ; ni journal ni rapports
« pour suivre » — le journal ne se lit que pour le **récit** d'une journée (`verifie_journal.py`).

**Écriture** : `porte-etat.sh` compare les commits ; Git : `git add` explicite, jamais `-A`/`commit -a`,
jamais `--amend` sur le commit d'un autre.

Pour reprendre sans contexte :

- la **date** est celle du dernier commit ;
- **« Sessions en cours »** : les **champs** (Id, rôle, plan, ambition, stratégie, objectif final, action,
  autres sessions, prochaine action, bloquants, journal, **Fait**) ;
- les **questions ouvertes** bloquent encore ; **commit** et **fiche** liés.

**Sessions terminées** : archivées dans `journal/sessions/<id>/rapport.md`, elles **sortent** d'`en-cours` ;
les éléments finis du jour vont dans `journal/AAAA-MM-JJ/etat-transfere.md`. Chaque rapport renvoie à son
jour, à l'index et à `en-cours` (`verifie_journal.py`).

## 5. Arrimer l'écran à la session

`en-cours`, le plan et le premier item du TUI portent la même identité (`Session <id> — rôle`) ; le premier
item suit le plan, sinon la session est non déclarée ou le plan périmé (`sessions.py --check`). Le TUI
reste une convention.

## 6. Reprendre un goal en pause

`get_goal`, puis `update_goal action="resume"` ; si `max_goal_rounds` est atteint, `edit` d'abord.

## 7. Vérifier

`verifie_en_cours.py`, `verifie_etat_a_jour.py`, `sessions.py --check`, `taille_documents.py`,
`revue_documentation.py` ; un fait sans `en-cours` est refusé.

> *Un état qu'on ne peut pas reprendre en deux minutes n'est pas un état : c'est un journal.*
