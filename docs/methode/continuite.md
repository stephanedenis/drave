# Continuité — cycles longs, sous-agents, état unique

> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md) : **qui écrit l'état,
> quand et comment on reprend**.
>
> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
> porte sa **prochaine action** et que la roadmap est à jour — jamais « le temps est écoulé ».

## 1. Les cycles DSH

| réglage | valeur | pourquoi |
|---|---|---|
| `max_goal_rounds` | **1 000** (ou max harnais) | **filet**, pas objectif |
| goal | **un par programme** (N, B, docs) | recréer casse continuité/historique |
| reprise | `update_goal resume` | on reprend le **même** goal |

- **Un cycle = un sous-chantier**, pas un round.
- **Cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ; l'agent lance, vérifie,
  note ([`plans-tarif`](../pilotage/plans-tarif.md) § 3).
- **Pas d'arrêt sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), committer,
  puis `update_goal resume`.
- **Cycle bloqué** : le **nommer** et prendre la **ligne suivante**.

## 2. L'agent principal coordonne, les sous-agents exécutent

Ce qui prend > ~10 min ou se parallélise part en **sous-agent**, **2 à 4 par vague**, **brief autoporteur**
(dépôt, conventions, livrable, preuves). Ils ne touchent ni `en-cours`, `roadmap`, `AGENTS`, `journal/`, ne commitent pas ;
rendent **diff** + **preuves**. Le principal garde **état**, **intégration**, **portes**,
**commit** ; un seul écrivain par fichier.

### Quand déléguer

Deux tâches indépendantes (**2 à 4** en parallèle), une tâche **longue et isolée**, une **revue adverse** ou
**continuation** (`subagent_fork`). **Pas de délégation** : édition triviale, écriture de
`en-cours`/`roadmap`/`AGENTS`, décision humaine, deux agents sur un même fichier.

### Comment

**Outils** : `subagent` (tâche autonome sans contexte) · `subagent_fork` (revue/continuation sur la conversation) ·
`workflow` (**fan-out** sur items indépendants : audit, migration).

**Contrat de prompt** :

1. **objectif** en une phrase + résultat attendu ;
2. **fichiers autorisés** — rien d'autre ;
3. **livrable** : fichier, mesure, diff, rapport ;
4. **critères d'acceptation**, **contrôle négatif** ;
5. **arrêt** (temps, essais, succès) ;
6. **format** : les **10 lignes** ci-dessous ;
7. **interdits** : `en-cours`, `roadmap`, `AGENTS`, fichiers d'un autre agent.

### Le rapport de sous-agent (10 lignes)

1. **fait** — chiffre ;
2. **fichiers** — chemins ;
3. **mesure** — commande, résultat ;
4. **contrôle négatif** — ce qui doit échouer ;
5. **ce qui pourrait le rendre faux** ;
6. **limites** — non testé ;
7. **prochaine action** ;
8. **diff d'état** — ligne pour `en-cours` ;
9. **commit** — hash ou « aucun » ;
10. **blocage** — nommé ou « aucun ».

Pas de logs ni récit de tâtonnements.

### L'intégration

La session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **commite**, **marque la roadmap** ;
sinon, résultat **pas fini**.

## 3. Surveiller le débit d'un pas

**Un pas de plus de 30 min sans résultat est suspect** (hors job de fond) : fragment répété (`**the` : **90 %**
puis **98 %**), **délai inter-token** qui monte (11 ms → 81 s).

**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**.

**L'incident** : deux pas de **8 h 47** et **18 h 17** (27 h perdues), `maxTokens` 256 000, `reasoningEffort` max,
**sans échéance** ; ni outil ni réseau.

**Règle** : ne jamais attendre des heures ; le brief porte **échéance** et **critère d'arrêt**.

## 4. La discipline de `en-cours`

`docs/pilotage/en-cours.md` est **la seule source de l'état** ; journal (histoire) et fiches (résultats) ne le
remplacent pas.

| règle | détail |
|---|---|
| **budget** | **≤ 2 000 mots** ; au-delà, **couper** (résumé + lien), pas relever |
| **cadence** | chaque cycle, avant chaque commit de clôture |
| **une ligne par résultat** | chiffre + lien vers fiche ; jamais le protocole |
| **prochaine action** | nommée + identifiant (N0.3b, N2.4…) |
| **écriture** | une session à la fois ; aucun fait sans sa ligne (hook `verifie_etat_a_jour.py`) |
| **sessions actives** | une sous-section/session : **champs** ci-dessous ; rôle = chantier |
| **plan** | `journal/sessions/<id>/plan.md` |
| **bloquants** | un par chantier A/B/N/R/I, même « aucun » |
| **questions ouvertes** | **5 au plus**, chacune avec son déblocage |
| **pas de logs** | ni tableaux, séries ou récit de round |
| **pas de doublon** | un résultat une fois ; supprimer la ligne périmée |

**Contrat de synergie** : **plan**, **ambition**, **stratégie**, **objectif final** — ce que la session réserve/attend
et son arrêt.

**Lecture** : `AGENTS.md` + `en-cours` (sessions, chantiers/bloquants, « Ce qui reste ») + **un** document de tâche,
puis [`REPRISE`](../../REPRISE.md) ; ni journal ni rapports « pour suivre » (`verifie_journal.py`).

**Écriture** : `porte-etat.sh` compare les commits ; Git : `git add` explicite, jamais `-A`/`commit -a`,
jamais `--amend` sur le commit d'un autre.

Reprise : **date** = dernier commit ; **« Sessions en cours »** : **champs** (Id, rôle, plan, ambition, stratégie,
objectif final, action, autres sessions, prochaine action, bloquants, journal, **Fait**) ; les **questions ouvertes**
bloquent ; **commit** et **fiche** liés.

**Sessions terminées** : archivées dans `journal/sessions/<id>/rapport.md`, elles **sortent** d'`en-cours` ; fins du
jour dans `journal/AAAA-MM-JJ/etat-transfere.md` ; chaque rapport renvoie au jour, à l'index et à `en-cours`
(`verifie_journal.py`).

## 5. Arrimer l'écran à la session

`en-cours`, plan et premier item du TUI portent la même identité (`Session <id> — rôle`) ; le premier item suit le
plan, sinon session non déclarée ou plan périmé (`sessions.py --check`) ; convention TUI.

## 6. Reprendre un goal en pause

`get_goal`, puis `update_goal action="resume"` ; si `max_goal_rounds` est atteint, `edit` d'abord.

## 7. Vérifier

`verifie_en_cours.py`, `verifie_etat_a_jour.py`, `sessions.py --check`, `taille_documents.py`,
`revue_documentation.py` ; fait sans `en-cours` refusé.

> *Un état qu'on ne peut pas reprendre en deux minutes n'est pas un état : c'est un journal.*
