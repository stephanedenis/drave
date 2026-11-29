# L'usage — le CLI et le lot de 100

**Le CLI du quotidien** (`tools/drave_quotidien.py`, 28/11) : `sign` (le français par le lexique,
l'anglais par le décomposeur), `verify` (les deux codecs d'accord), `compose` (5/5), `search`
(l'article 1 fr : 1,000 contre −0,153), `chat`, `serve`. Le produit `tools/drave.py` (1 735 lignes,
les gestes linguistiques) est intact — un incident de nom a été corrigé le jour même (restauré à
l'identique).

**Le lot de 100** (`tools/drave_lot.py`, 29/11) : 50 documents anglais + 50 français (60 DUDH + 40
Verne), **100/100 vérifiés par les deux codecs**, **5/5 corrompus refusés**, la couverture **0,41**
en anglais (59 % de repli morphologique) contre **0,77** en français (le lexique consolidé), 12,06 ms
contre 0,28 ms par document. Le contrôle croisé : l'article 1 anglais signé par le CLI donne le hash
`4cfe5c19…` de la composition N6.6e.

**Le dossier vivant est allé au bout (29/11 11 h 28)** : **17 537** documents, **16 300** succès, **1 237** erreurs (1 232 scans), couverture fra **0,64** / eng **0,33**, **2 h 25**, une session sans reprise ; 6 doublons de démarrage expliquent les 17 543 lignes. Le récit du lancement :

**Le dossier vivant** (`tools/observateur.py`, 29/11 08 h 58) : les trois bibliothèques liées (17 537 documents, 4 738 AZW/KFX, 1 136 liens cassés), l'extraction parallèle, la signature, l'index, l'ETA à chaque document. Le premier ETA (18 h 47) est biaisé par les livres lourds ; deux livres signés (0,35/0,36), trois erreurs nommées (scans, timeout).

**La leçon** : l'instrument compte plus que la langue — le lexique français (22 999 mots) couvre
mieux que le décomposeur anglais (7 542 mots + le repli). La phase 0 est faite ; la phase 1 est
l'observateur de dossier.
