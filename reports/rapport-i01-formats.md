# I01 — BlocFormat : 6 formats, miroir 144/144, invariance 24/24, sonde de format au hasard

> **Ligne de roadmap** : I0.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **le format est une
> surface, pas un corps** — **144/144** miroirs exacts (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`),
> **24/24** invariants (même corps → même empreinte), **0** fuite de format dans le corps,
> **0** collision ; la **sonde de format** est au **hasard (0,1667)** et la **sonde de classe**
> réussit (**1,0**, hasard 0,5) ; **6/6** refus nommés.
>
> **Dispositif** : CPU seul, bibliothèque standard, aucun modèle, hors ligne ; registre fermé
> [`formats.json`](../tools/interactions/formats.json), codecs
> [`formats.py`](../tools/interactions/formats.py), sondes
> [`sondes.py`](../tools/interactions/sondes.py), schémas
> [`drave-format-v1.json`](../tools/schemas/drave-format-v1.json) et
> [`drave-formats-v1.json`](../tools/schemas/drave-formats-v1.json) ; tests
> [`test_formats.py`](../tools/tests/interactions/test_formats.py) ; porte
> [`porte-format.sh`](../tools/porte-format.sh) ; JSON brut
> [`i01-formats.json`](i01-formats.json). Fiche :
> [`I01-formats.md`](../docs/pilotage/backlog/I01-formats.md).

## La question

Un **format de présentation** peut-il être traité comme une **langue** : une surface qui se
lit et se rend par un contrat unique, sans que le format entre dans le corps sémantique ? Trois
formats pilotes (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) portent le même corps neutre
`{type:"document", titre, paragraphes, liste}` (clés fermées, aucun flottant).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| documents × formats | **24 × 3 = 72** | corpus synthétique déterministe, deux classes lexicales |
| miroirs exacts `c(d(c(s))) = c(s)` | **144/144** | `rendre` puis `lire` : corps identique, empreinte identique |
| invariance multi-formats | **24/24** | même corps rendu dans les 6 formats → même empreinte |
| fuites de format dans le corps | **0** | l'identifiant du format n'apparaît jamais dans le corps canonique |
| collisions d'empreinte | **0** | 24 corps distincts → 24 empreintes distinctes |
| **sonde de format** (corps → format) | **0,1667** (hasard 0,1667) | Naïve Bayes, découpage **par document** (16 train / 8 test) |
| **sonde de classe** (corps → classe) | **1,0** (hasard 0,5) | mêmes features, même découpage |
| refus nommés | **6/6** | format inconnu, surface vide, balise HTML inconnue, flottant JSON, flottant de corps, clé de corps inconnue |

**Lecture des sondes.** La sonde de format ne voit que le **corps** ; le même document existe
dans les six formats, donc pour un corps donné elle rend **une** prédiction, qui ne peut
correspondre qu'à un format sur six : **8/48 = 0,1667 exactement**, soit le hasard. La sonde
de classe, elle, récupère la classe lexicale du document (0,5 → **1,0**) : le corps porte bien
le sens. C'est le couple *neutre + informatif*.

## Les contrôles négatifs

- **format injecté dans le corps** : la sonde de format réussirait et l'invariance tomberait ;
  ici, `fuites_format = 0` et la sonde reste à 0,1667.
- **même corps dans deux formats** : une prédiction unique par corps interdirait une exactitude
  supérieure à 1/6 ; mesurée à 0,1667.
- **corps invalide** (flottant, clé inconnue) : refus `CORPS_FLOTTANT` / `CORPS_INVALIDE` ;
  la mesure des refus est 6/6.
- **collision** : 24 corps distincts donnent 24 empreintes uniques.
- **format inconnu** : `FORMAT_INCONNU`, jamais de repli silencieux.

## Ce qui pourrait le rendre faux

- **corpus synthétique** : 24 documents construits par le code, deux classes, une seule forme
  de corps (`document`) ; la sonde de classe réussit sur un lexique volontairement distinct —
  ce n'est pas une mesure de format sur des documents réels.
- **le format `html` est fermé** : les balises non supportées sont refusées (h1, p, ul, li,
  titre, html, head, meta, title, body) ; un HTML réel avec d'autres balises sera refusé.
- **la sonde de format est un Naïve Bayes sur des mots** ; une sonde plus puissante (ou un
  corpus déséquilibré par format) pourrait changer le chiffre — le découpage par document et
  l'équilibre 6 formats sont la garde.
- **le corps neutre pilote est petit** : un seul schéma (`document`) ; six formats seulement.
- **l'invariance porte sur le corps et l'empreinte**, pas sur une décision aval : la décision
  est mesurée par I11 (cas d'usage).

## Limites nommées

- Trois formats pilotes, pas tous les formats (tableau, diagramme, Markdown, audio, vision) :
  I07 étendra le corpus, I01 ne prétend pas couvrir la présentation générale.
- Le format `console-texte` est une grammaire à trois étiquettes (`TITRE:`, `PARAGRAPHE:`,
  `ITEM:`) ; ce n'est pas une console interactive.
- Aucun rendu stylé (CSS, largeur, thème) : le format est la surface, le style sera une
  annotation ou un planificateur de présentation (I08/I10).

## Reproduire

```bash
bash tools/porte-format.sh
python3 -m tools.interactions.formats --mesure reports/i01-formats.json
```

## Fichiers

- [`tools/interactions/commun.py`](../tools/interactions/commun.py) — canon, empreinte, refus.
- [`tools/interactions/formats.py`](../tools/interactions/formats.py) — `BlocFormat`, registre, 4 formats, mesure.
- [`tools/interactions/formats.json`](../tools/interactions/formats.json) — registre fermé.
- [`tools/interactions/sondes.py`](../tools/interactions/sondes.py) — sondes Naïve Bayes.
- [`tools/tests/interactions/test_formats.py`](../tools/tests/interactions/test_formats.py) — 6 tests.
- [`tools/porte-format.sh`](../tools/porte-format.sh) — porte I01.

**A282/A283 — fuzz `rendre` sur corps malformés (16/12)** : `test_fuzz_formats_rendre.py`
(4 tests, 0,031 s : 150 corps × 6 formats = 900 appels + 72 négatifs + 6 positifs) a révélé
**86 anomalies** : surrogates isolés dans les corps (84 cas) → `UnicodeEncodeError` dans
l'empreinte, `\x00` dans un titre XML (2 cas) → surface `ok:true` relue en `FORMAT_ILLISIBLE` ;
**A283** valide l'encodage UTF-8 des textes du document (`CORPS_INVALIDE`) et refuse les
caractères de contrôle interdits XML à l'écriture ; 39 tests formats verts (rendre/lire,
XML, sécurité XML, propriétés A20a/A254).

**A209/A215 — sécurité XML et DOCTYPE (16/12)** : `test_format_xml_securite.py` (8 tests,
0,008 s, 37 appels chronométrés, max 3,2 ms) : entité interne simple développée, entité externe
`file:///etc/passwd` → `FORMAT_ILLISIBLE` sans lecture ni fuite, DTD externe/paramètre ignorée,
bombe 8×10 refusée par la limite d'amplification Expat (aucune expansion, réponse <5 Ko),
imbrication 1000 niveaux refusée sans `RecursionError`, entrées malformées refusées, positif
ok ; **A215** : `Xml.score_detection` reconnaît `<!DOCTYPE document` (insensible à la casse) et
`Html.score_detection` n'accepte que `<!doctype html` → un XML à DOCTYPE est détecté `xml` et
relu en auto, un HTML `<!DOCTYPE html>` reste `html`.

**A91 — détection CSV vs console (16/12)** : `ConsoleTexte.score_detection` n'accepte que si la
première ligne non vide commence par `TITRE: ` ; un CSV multi-ligne dont un champ quoté contient
`TITRE: `, `PARAGRAPHE: ` ou `ITEM: ` est donc détecté `csv` (0,9) et non console (0,95),
relu exactement en mode auto ; test `test_ambiguite_csv_console`, 30 tests ciblés verts.

**A62 — format CSV (16/12)** : 6ᵉ format `csv` (RFC 4180 strict, `type,valeur`, `TITRE/PARAGRAPHE/ITEM`, `csv.reader` strict, `StringIO(newline="")`) + module `format.csv` (9 modules) ; I01 **144/144** miroirs, sonde format **0,1667**.

**A17 — format XML (16/12)** : 5ᵉ format pilote `xml` (schéma fermé `document`/`titre`/`paragraphes`/`liste`, échappement strict `& < >` et `\r` → `&#13;`, détection par préfixe `<?xml`/`<document`) + module `format.xml` (8 modules). I01 **120/120** miroirs, invariance 24/24, sonde format **0,2** (hasard 0,2), refus 6/6.

**A20a — propriétés formats (16/12)** : `test_proprietes_formats.py` (seed 20261216, **80
documents** de bord + aléatoires × 6 formats = **480 cas**, 7 tests, 0,28 s) vérifie rendre/lire
exact, empreinte, miroir, annotation, absence de clé de format et de flottant, détection,
refus nommés (`CORPS_FLOTTANT`, `FORMAT_INCONNU`, `FORMAT_ILLISIBLE`) ; aucun bug produit, deux
points de bord documentés (HTMLParser permissif sur balises non fermées ; test de fuite évite
le faux positif de sous-chaîne `<html>` dans un contenu).

**Correctif A23 (16/12)** : `Html.score_detection` regarde désormais le **préfixe** de la surface (`<!doctype`, `<html`, `<h1`, `<p`) au lieu de chercher `<html` n'importe où ; un JSON contenant la chaîne `<html>` était auparavant détecté comme HTML (0,9 > 0,85). Test d'intégration et `test_formats` verts.

**A296/A306 (17/12)** : `test_fuzz_formats_lire_surfaces.py` (3 tests, 0,043 s, seed 20261217) :
120 surfaces malformées (surrogates isolés, NUL, JSON cassé, XML/CSV/Markdown/HTML/console,
Unicode long) sur `lire`/`miroir`/`detecte` et formats ciblés → aucun `UnicodeEncodeError` :
`formats.py` refuse désormais les surfaces non encodables UTF-8 (`FORMAT_ILLISIBLE` nommé)
avant détection/lecture ; 15 négatifs + 6 formats positifs ; déterminisme.
