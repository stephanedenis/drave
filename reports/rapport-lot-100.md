# Le lot de 100 documents — la phase 0 est faite

> **Ligne de roadmap** : **N6.6e / l'usage** (les trois mondes) · **Date** : 2026-11-29
> **Verdict** : ✅ **le critère de sortie de la phase 0 est atteint.** **100** documents hétérogènes
> (50 anglais, 50 français ; 60 articles de la DUDH, 40 passages de Verne) sont **signés** (la RSN),
> **vérifiés par les deux codecs** — Python **100/100**, Rust **100/100** —, et **5/5** documents
> corrompus sont **refusés** (`RSN_HASH`). Le temps : **12,06 ms** par document anglais, **0,28 ms**
> par document français. La couverture : **0,41** en anglais, **0,77** en français. Les statuts :
> **702 vrai / 643 inconnu / 55 faux** sur les 1 400 atomes des 100 documents.
> **Dispositif** : `tools/drave_lot.py` ; `tools/drave_quotidien.py` (les deux signataires) ; les
> textes de `data/udhr/articles.jsonl` et `data/alignement/verne_fr_en.json` ; le codec Python
> (`rsn_codec`) et le codec Rust (`drave --rsn-doc`) ; 5 corruptions (un hash sur 20 documents).
> **Contrôles** : les deux codecs sur chaque document ; les 5 corruptions ; et le contrôle croisé
> du hash : l'article 1 anglais signé par le CLI a le hash `4cfe5c19…` de la composition N6.6e.
> **Ce qui pourrait le rendre faux** : 100 documents (la DUDH et Verne, deux domaines) ; **la
> couverture anglaise de 0,41** — le décomposeur a un lexique de 7 542 mots et le **repli
> morphologique** devine le reste : les atomes anglais sont majoritairement **devinés**, et c'est
> écrit dans l'annotation (`inconnu` 0,59) ; le français n'a **pas de rôles** (`?`).
> **JSON** : [`lot-100.json`](lot-100.json) · **Outils** :
> [`../tools/drave_lot.py`](../tools/drave_lot.py) · [`../tools/drave_quotidien.py`](../tools/drave_quotidien.py).

## 1. Le dispositif

Le lot : **60 articles de la DUDH** (30 anglais, 30 français) et **40 passages de Verne** (20 + 20),
— deux domaines (le droit international, le roman du XIXe), deux langues, deux instruments de
signature. Chaque document : le corps RSN (les atomes, l'ordre, les niveaux), l'annotation (les
degrés, la couverture, l'inconnu, le statut Ł3, la langue), les identités (le produit, le hash), et
la vérification par les deux codecs.

## 2. Les résultats

| mesure | anglais | français |
|---|---:|---:|
| documents | 50 | 50 |
| **couverture** | **0,41** | **0,77** |
| inconnu (repli) | 0,59 | 0,23 |
| temps / document | 12,06 ms | 0,28 ms |
| vérifiés (Python / Rust) | 50/50 · 50/50 | 50/50 · 50/50 |

**Les statuts** (sur les 1 400 atomes) : **702 vrai**, **643 inconnu**, **55 faux**. **Les corruptions** :
5/5 refusées (`RSN_HASH`, code 3). **Le contrôle croisé** : l'article 1 anglais signé par le CLI
donne le hash `4cfe5c19…` — celui de la composition N6.6e, et celui du document 1 de
`format-rsn.json` : trois chemins, un même corps.

## 3. La lecture — l'instrument compte

**Le français est mieux couvert (0,77) que l'anglais (0,41)**, et c'est un résultat d'instrument, pas
de langue : le décomposeur Panini a un lexique anglais de **7 542** mots et un **repli morphologique**
qui rend toujours un atome (avec une confiance basse) ; le lexique français consolidé a **22 999**
mots. Sur la DUDH et Verne, **59 % des mots anglais** passent par le repli — leurs atomes sont
**devinés**, et l'annotation le dit (`inconnu` 0,59). La leçon de N6.3a se répète : **le lexique est
le gagnant**, et la couverture est le premier chiffre à regarder avant toute composition.

**Ce que le lot prouve** : la chaîne **signe, vérifie et refuse** à l'échelle d'une centaine de
documents, avec les deux codecs, en quelques minutes. **Ce qu'il ne prouve pas** : la qualité
sémantique des atomes anglais (majoritairement devinés) ni les rôles français (absents).

## 4. Ce qui pourrait rendre cette fiche fausse

1. **100 documents, deux domaines** (la DUDH, Verne) : la couverture d'autres corpus (la presse, le
   technique) n'est pas mesurée.
2. **La couverture anglaise de 0,41** : le lot ne mesure pas la **qualité** des atomes devinés, il
   mesure qu'ils sont devinés — le statut `inconnu` le déclare.
3. **Les rôles français manquent** (`niveaux` = `?`) : le corps français ne porte que les atomes et
   l'ordre.
4. **5 corruptions** seulement : le contrôle négatif est un échantillon, pas une preuve exhaustive.
5. **Le temps** (12 ms / 0,28 ms) est mesuré sur cette machine, à chaud ; le lot complet est dominé
   par le chargement du décomposeur.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/drave_lot.py`](../tools/drave_lot.py) | le lot : la collecte, la signature, la vérification, les corruptions |
| [`../tools/drave_quotidien.py`](../tools/drave_quotidien.py) | les deux signataires (en : le décomposeur ; fr : le lexique) |
| [`lot-100.json`](lot-100.json) | les 100 documents (les mesures par document) et les agrégats |
| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | le lexique (la couverture française) |
| [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | la porte (les deux codecs) |

Reproduction :

```bash
python3 tools/drave_lot.py --docs 100
```

## 6. Verdict

- **100/100 documents vérifiés par les deux codecs**, **5/5 corrompus refusés** : la chaîne tient.
- **La couverture française (0,77) bat l'anglaise (0,41)** : le lexique consolidé, pas le décomposeur,
  est l'instrument de la signature.
- **Les atomes anglais sont majoritairement devinés** (59 % de repli) — l'annotation le déclare.
- **La phase 0 est faite** ; la suite est l'observateur de dossier (la phase 1).
