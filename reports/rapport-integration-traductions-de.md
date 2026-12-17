# D — intégration des 3 traductions allemandes vérifiées dans le corpus Panini

> **Statut** : ✅ **3/3 intégrées** dans `../Panini/data/gutenberg_multilingual_verified/` ;
> **Dracula FR reste bloqué** (aucune source libre valide). **Date** : 2026-12-17 · **Ligne** : D.
> **Dispositif** : [`../tools/integrer_traductions_de.py`](../tools/integrer_traductions_de.py)
> (dry-run par défaut, `--appliquer` après contrôle sha256, sauvegarde des anciens faux dans
> `work/livres_paralleles/backups/2026-12-17/`, mise à jour des métadonnées, vérification).
> **JSON** : [`integration-traductions-de.json`](integration-traductions-de.json).

## Ce qui a été fait

| œuvre | cible Panini | candidat Qtrinet | octets | sha256 | ancien faux sauvegardé |
|---|---|---|---:|---|---|
| Métamorphose DE | `metamorphosis/metamorphosis_de.txt` | `work/livres_paralleles/candidats/metamorphosis_de.txt` | 123 737 | `739c057c…389f7b` | 809 302 o (`metamorphosis_de.txt.faux`) |
| Orgueil et Préjugés DE | `pride_prejudice/pride_prejudice_de.txt` | `work/livres_paralleles/candidats/pride_prejudice_de.txt` | 662 639 | `91694e20…57251` | 705 378 o (`pride_prejudice_de.txt.faux`) |
| Frankenstein DE | `frankenstein/frankenstein_de.txt` (créé) | `work/livres_paralleles/candidats/frankenstein_de.txt` | 425 659 | `b3810026…c702d` | aucun (entrée `download_success=false`) |
| Dracula FR | — | aucun | — | — | **bloqué** |

- Chaque copie est refaite après contrôle du **sha256 candidat** épinglé et relue : les octets
  écrits égalent les octets candidats et le sha256 cible est identique (vérifié `True`).
- Métadonnées `multilingual_verified_metadata.json` mises à jour pour les trois œuvres :
  `download_success: true`, `content_length`, `file_path`, `url` source Projekt Gutenberg-DE,
  `source`, `edition`, `sha256`, `octets`, `mots`, `date_integration` ; `collection_summary.total_characters`
  recalculé ; JSON validé.
- **Contrôles négatifs** : le sha256 d'un candidat altéré ferait échouer l'intégration (code 2) ;
  le mode dry-run n'écrit rien ; `--appliquer` refuse un sha256 inattendu ou un UTF-8 invalide ;
  un fichier cible corrompu ne peut pas être confondu avec le candidat (relecture + sha256).
- **Ce qui n'est pas fait / limites** : le dépôt `../Panini` est laissé **modifié non committé**
  (3 fichiers + métadonnées ; `git -C ../Panini status` les liste) ; la validation éditoriale
  humaine (notes, préface, éventuelles coupures de l'édition PG-DE) reste à confirmer ; Dracula
  FR n'a toujours pas de source libre ; l'original EN lu pour les ratios est dans Panini
  `gutenberg_multilingual_verified` (lecture seule).
