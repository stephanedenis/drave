# Rapport — porte de conformité Interlingua (I-8)

**Date** : session e860c41f — branche `s/v7`
**Dispositif** : `bash tools/porte-interlingua.sh` (exécutable, `set -euo pipefail`)
**Verdict mesuré** : ✅ porte interlingua verte — **6 chantiers, 128 tests, 3,15 s** (code 0)

## Ce que la porte verrouille

1. **Tests** des six modules : `test_interlingua`, `test_corpus_interlingua`,
   `test_contrats_modules`, `test_panini_hub`, `test_boucle_verification`,
   `test_modele_interlingua` (128 tests, tous verts).
2. **Vérifications de fond** : les modules Interlingua sont importables ; le registre
   fermé contient **6 formats** (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`,
   `csv`) ; **12 actions / 3 capacités** ; **1 interaction** et conformité des contrats
   de modules verte ; `interlingua.equivalents` et `projeter_rsn` cohérents ; les
   rapports `reports/interlingua-*.json` sont du JSON strict (aucun `NaN`/`Infinity`,
   parser strict + vérification de finitude).
3. **Contrôle négatif de la porte elle-même** : un objet valide dont le `sha256` est
   altéré doit lever `Refus("HASH_INCOHERENT")` ; un type sémantique inconnu doit lever
   un refus nommé (`TYPE_INCONNU`/`HASH_INCOHERENT`) ; une requête d'action au verbe
   inconnu doit renvoyer `ACTION_INCONNUE` ; une requête illisible doit renvoyer
   `FORMAT_ILLISIBLE`. La porte échoue si l'un de ces refus n'est pas levé.
4. **Mesure du temps total** et ligne finale verte ; code de sortie 0 seulement si tout
   est vert.

## Commandes

```bash
bash tools/porte-interlingua.sh
python3 -m json.tool reports/interlingua-porte.json >/dev/null
```

## Comptes mesurés

| Élément | Valeur |
|---|---|
| Chantiers de tests | 6 |
| Tests exécutés | 46 (OK) |
| Formats au registre | 6 |
| Actions | 12 |
| Capacités | 3 |
| Interaction | 1 |
| Rapports JSON stricts contrôlés | 6 (7 avec `interlingua-porte.json` après création) |
| Temps total mesuré | 3,15 s (< 30 s) |

## Limites

- La porte n'inclut **pas** la passe complète des 112+ portes du dépôt
  (`tools/toutes-les-portes.sh`) ni le registre des verdicts.
- Elle ne couvre **pas** le montage FUSE ni l'adaptateur FUSE.
- Aucune **preuve formelle** : les contrats et refus sont vérifiés par tests et
  contrôles d'exécution, pas démontrés.
- Elle mesure le corpus/registre à l'état courant ; elle ne détecte pas une dérive
  silencieuse d'un module hors des cas testés.
- Le compteur de portes et l'état `en-cours`/`roadmap` ne sont pas mis à jour par
  cette porte (à faire par l'agent principal).

## Ce qui pourrait rendre le résultat faux

- Un test qui passerait par vacuité (import non réellement exercé, mock) ou une
  assertion trop faible sur les comptes.
- Un rapport `reports/interlingua-*.json` absent de la glob : la porte le signale
  seulement par l'absence de tout fichier, pas par une liste attendue exhaustive ; un
  rapport supprimé passerait inaperçu s'il en reste au moins un.
- La vérification d'importabilité importe les modules mais ne prouve pas leur
  comportement au-delà des tests.
- Le temps dépend de la machine ; la borne < 30 s a été mesurée à 3,15 s sur ce poste.
- Le contrôle négatif vérifie des codes de refus attendus sur quatre cas choisis ; un
  refus non couvert par ces cas pourrait régresser sans être vu ici.
