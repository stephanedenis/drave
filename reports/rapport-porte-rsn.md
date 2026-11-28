# La porte RSN — le moteur refuse un sens invalide

> **Ligne de roadmap** : **N6.6c** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le format est devenu une porte.** Le moteur numpy de `drave-n0` vérifie le
> document RSN **avant de calculer** : un document **valide** le laisse tourner et rend son identité
> (sha256, produit) dans la sortie ; un hash **faux** est refusé **`RSN_HASH`**, code **3** ; un
> fichier **absent** ou **illisible** est refusé **`RSN_LISIBLE`**, code **3**. La porte
> [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) tient les **6** cas, dont le codec et le moteur **Rust** depuis le 28/11. C'est la pièce qui manquait
> au banc à trois colonnes ([fiche](rapport-banc-trois-mondes.md) § 2).
> **Dispositif** : `tools/drvm_infere.py` gagne `--rsn <document>` ; la vérification utilise
> `tools/rsn_codec.py` (`verifier`, 12 refus) ; la porte fabrique un document valide depuis
> `reports/format-rsn.json` (le document 1), le corrompt, et teste l'absence et l'illisible.
> **Contrôles négatifs** : les **4** cas ci-dessus ; le cas valide est le contrôle **positif** (le
> moteur doit tourner, pas seulement refuser).
> **Ce qui pourrait le rendre faux** : seul le moteur **numpy** est couvert ; le moteur **Rust**
> (`drave-core`) ne connaît pas encore `--rsn` (parité à faire, N6.6d) ; le RSN vérifié est un
> **sidecar** passé en argument, pas une section du manifeste DRVM ; et la porte teste la
> **validation**, pas encore l'**exécution** des blocs `identite`/`flou` sur un texte.
> **Porte** : [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) · **Moteur** :
> [`../tools/drvm_infere.py`](../tools/drvm_infere.py) · **Codec** :
> [`../tools/rsn_codec.py`](../tools/rsn_codec.py).

## 1. La question

Le format RSN refuse (12/12), le bloc preuve est exact (42/42), mais **le moteur** ne refusait rien :
un document invalide pouvait circuler sans conséquence. Une porte qui n'est pas dans le moteur n'est
pas une porte du système — c'est un outil à côté. La question : **le moteur refuse-t-il un RSN
invalide avant de calculer ?**

## 2. Le contrat

| | contenu |
|---|---|
| **l'option** | `--rsn <document.json>` sur `tools/drvm_infere.py` |
| **le moment** | la vérification se fait **avant** le chargement du modèle : un document invalide ne coûte rien |
| **le refus** | `REFUS RSN : <CODES>` sur `stderr`, code de sortie **3**, rien n'est calculé |
| **l'acceptation** | le moteur tourne et ajoute `rsn: {valide, sha256, produit}` à sa sortie JSON |

## 3. Les quatre cas

| cas | attendu | obtenu |
|---|---|---|
| document **valide** (le document 1 de `format-rsn.json`) | le moteur tourne, l'identité est dans la sortie | ✅ |
| **hash faux** (`sha256` et `identites.hash` à zéro) | `REFUS RSN : RSN_HASH`, code 3 | ✅ |
| fichier **absent** | `REFUS RSN : RSN_LISIBLE`, code 3 | ✅ |
| fichier **illisible** (pas du JSON) | `REFUS RSN : RSN_LISIBLE`, code 3 | ✅ |
| **codec Rust** (`--rsn-doc`) | le valide passe (code 0), le hash faux est refusé (`RSN_HASH`, code 3) | ✅ |
| **moteur Rust** (`--rsn`) | le refus `RSN_HASH` (code 3) **avant** tout chargement, `RSN VALIDE` sinon | ✅ |

**Ce que cela prouve** : le refus est **nommé** (le code du codec, pas un message générique), il est
**précoce** (avant le chargement du modèle), et il a un **contrôle positif** (le document valide
tourne, sinon la porte refuserait tout).

## 4. Ce que cela change pour les trois mondes

La colonne **M** du banc à trois colonnes ([fiche](rapport-banc-trois-mondes.md)) avait ses blocs mais
pas sa porte. Elle l'a :

| pièce | avant | après |
|---|---|---|
| le format | un codec | un codec **branché sur le moteur** |
| le refus | 12/12 dans le codec | **4/4 dans le moteur**, code 3 |
| l'identité | un hash calculé | un hash **rendu par le moteur** (`rsn.sha256`, `rsn.produit`) |

**Ce qui reste** : le moteur **Rust** (`drave-core`) doit connaître la même option (parité, N6.6d) ;
le RSN est un **sidecar** passé en argument, pas encore une section du manifeste DRVM ; et la porte
teste la **validation**, pas l'**exécution** des blocs `identite`/`flou` sur un texte (N6.6e).

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Seul le moteur numpy est couvert.** Le moteur Rust ne refuse pas encore : la parité est une
   tâche à part (N6.6d). Un utilisateur du moteur Rust n'a pas la porte.
2. **Le RSN est un sidecar.** Il est passé en argument, pas déclaré dans le manifeste ; un DRVM sans
   `--rsn` n'est pas vérifié du tout. La section `rsn` du manifeste est spécifiée
   ([`format-rsn.md`](../docs/implantation/format-rsn.md) § 7), pas implémentée.
3. **La porte teste la validation, pas l'exécution.** Les blocs `identite` et `flou` ne sont pas
   exécutés par le moteur ; ils restent des outils. La composition n'est donc pas encore bout en bout.
4. **Le coût.** Le cas valide charge le modèle (137 Mo) ; les refus sont immédiats. La porte mesure le
   refus, pas la latence d'un pipeline complet.
5. **Le corpus d'or.** Le document valide vient de la DUDH (article 1, anglais) ; c'est un document
   réel, pas un cas de synthèse — mais un seul.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) | la porte : 4 cas, code 3, contrôle positif |
| [`../tools/drvm_infere.py`](../tools/drvm_infere.py) | le moteur, l'option `--rsn` |
| [`../tools/rsn_codec.py`](../tools/rsn_codec.py) | la vérification (12 refus) |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | le format (les 12 refus) |
| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | le banc (la composition) |

Reproduction :

```bash
bash tools/porte-rsn.sh
```

## 7. Verdict

- **Le moteur refuse un RSN invalide** : `RSN_HASH` et `RSN_LISIBLE`, code 3, avant de calculer ;
- **les deux codecs refusent le même document** (Python et Rust, code 3, `RSN_HASH`).
- **Le contrôle positif passe** : un document valide fait tourner le moteur et rend son identité.
- **La colonne M a sa porte** ; la composition a un maillon de plus.
- **Ce qui reste** : la parité Rust, la section `rsn` du manifeste, et l'exécution des blocs — N6.6d/e.
