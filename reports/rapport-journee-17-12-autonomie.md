# Journée du 17/12 — synthèse autonome (N, R, D, docs)

**Objet** : point de 17 h sur les cibles restantes, exécutées en autonomie avec sous-agents
(2–4 par vague), mesures, contrôles négatifs, fiches, état, roadmap et commits. **Tous les
chiffres sont sourcés dans les fiches liées** ; aucun résultat n'est déclaré sans contrôle.

| cible | résultat mesuré | contrôle / statut | fiche |
|---|---|---|---|
| N1 neural naturel **10×** | 45 000 paires multi-sources, 500 externes ; **24k** : **13/61 exact (21,31 %)**, F1 **0,474** ; **32k** : 11/61 (18,03 %), **F1 0,505**, littérature **32/300 (10,67 %)**, externe **33/500 (6,6 %)**, gabarits 96–99 % ; littérature 1000 : 6,2 % / F1 0,307 | critère 50 % / F1 0,5 **non atteint** (F1 seul franchi à 32k) ; N1 classique reste défaut ; contrôles q28 sans SFT 0/61 | [`n1-neural-naturel-10x.md`](rapport-n1-neural-naturel-10x.md) |
| cibles **nettoyées** | normalisation 12,37 % rôles / 14,82 % faits ; norm 8k→16k : réel 4→**9/61**, F1 0,375→**0,425**, test F1 0,187→**0,266**, externe F1 0,138→**0,244** | apprenable mais reste sous le brut à budget comparable ; non retenue | [`n1-neural-naturel-10x.md`](rapport-n1-neural-naturel-10x.md) |
| décodage structuré | grammaire RSN1, greedy masqué/beam 2 : parse 100 %, **8/61 exact** (F1 0,373/0,378) vs 9/61 standard (F1 0,431) | **négatif nommé** ; 9/9 malformées refusées | [`n1-neural-decode.md`](rapport-n1-neural-decode.md) |
| intégration avec repli | `N1Neural` 8/8 ; meilleur checkpoint : 61/61 neural, **13/61 exact, F1 0,4742** ; naturel 30/30 neural, F1 0,347 | défaut inchangé 22/22 + 20/20 + 3/3 ; adapter non défaut | [`n1-neural-adapter.md`](rapport-n1-neural-adapter.md) |
| N1 surface miroir/fuite | corps neutres : langue/spans/surface 2 438 → **0**, 171/171 prédications ; annotation assistée 64/64 | miroir sémantique **28/64 inchangé** ; le 64/64 assisté n'est pas sémantique | [`n1-surface-v2.md`](rapport-n1-surface-v2.md) |
| N4.9 / N4.10 | analogues : inédites **10/20 préf, 9/20 exact** (0/10 crochets + 9/10 trois_fois) ; tenues 15/20 ; 34 M 9/20/3 | base 0/20 ; **N4.10 analogie casse 0/20** (négatif) | [`n4-9-regles-analogues.md`](rapport-n4-9-regles-analogues.md) |
| N2 porte + palier 1 | porte re-pinnée 142m_rope_8k : val **2,6835**, test 2,7368, manque **0,1835** ; archive 2,7856 | **v4 : aucun candidat ne passe A** (q28 R1 24/25 + trigramme 4 ; 142m R2/R3 ; 73M/34M refusés), **B échoue** → **palier 1 non validé** ; 25/25 reproductibilité | [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) · [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`rapport-palier1-critere-v4-confirmation.md`](rapport-palier1-critere-v4-confirmation.md) |
| N6.6f preuve + v14 | Python **et** Rust : parité **42/42** verdict+code+preuve+trace, 36/36 altérées, 6/6 refus, 3/3 DUDH identiques, 22/22 contrôles ; CLI Rust 5,24 ms vs 87,33 ms | `porte-rsn` **12 cas**, `cargo test --release` **174** ; **v14 non intégré** (chef sous le lexique, checkpoint/adaptateur/calibration manquants) | [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) |
| N6.7 OCR français | 186 docs `fra` (76 uniques), 11 690 obs, taux **0,4770** vs 0,1529 (p 0,0001) ; bruts 0,5481 vs 0,1649 ; anglais 0,511 | blocage nommé : texte brut de la campagne non conservé | [`rapport-n6-7-ocr-fr.md`](rapport-n6-7-ocr-fr.md) |
| N2 plongement | cosinus natif faible ; sonde ridge texte→RSN **0,738/0,825** (TF-IDF 0,984/0,992), question→fait **0,571/0,724** (domaine synthétique) | contrôles au hasard ; pas d'intégration au noyau | [`rapport-n2-plongement.md`](rapport-n2-plongement.md) · [`rapport-n2-plongement-probe.md`](rapport-n2-plongement-probe.md) |
| D — traductions DE | **3/3 intégrées** dans Panini (`metamorphosis`, `pride_prejudice`, `frankenstein`) ; sauvegardes Qtrinet, métadonnées+sha256 vérifiés | Panini **non committé** (propriétaire) ; **Dracula FR bloquée** | [`rapport-integration-traductions-de.md`](rapport-integration-traductions-de.md) |
| décisions humaines | J4 **41/46** désaccords (CSV) ; Panini 26 signatures/21 langues inventoriées ; R4.4 30 pages/10 prêtes | dossier consolidé J4/B13/Panini/R4.4/D/Windows | [`dossier-decisions-2026-12-17.md`](dossier-decisions-2026-12-17.md) · [`inventaire-panini-v14.md`](inventaire-panini-v14.md) · [`paquet-r44-verite-humaine.md`](paquet-r44-verite-humaine.md) |
| budgets docs | reports/README 2 776, docs/README 956, carte 1 060, ressources 946, continuité 947, contexte 934, format-rsn 2 499 ; **T0 3 999 ≤ 4 000** | revue, liens, tableaux, portes verts | [`../docs/methode/ressources.md`](../docs/methode/ressources.md) |

**Portes** : passe complète du 17/12 11 h 36 → 13 h 36 : **112 portes, 109 vertes, 3 rouges** —
`porte-indice` (859 s) et `porte-melange` (105 s) **tolérées** ; `porte-sessions` rouge de
circonstance (plan d'une session clôturée dont l'état était du texte libre), **corrigée et
rejouée verte** ; `porte-trois-niveaux` verte avec les nouveaux tests N1 ; `porte-rsn` 12 cas ;
`porte-n2` 2,6835 ; `cargo test --release` 174 verts. Journal `work/portes/jour-1217/registre.txt`.

**Commits** : `aed66be91` (résultats et fiches), `19fd1278c` (passe complète et état), puis le
commit de cette synthèse. **Ce qui reste ouvert** : seuil N1 50 %/F1 0,5 ; N2 < 2,5 (0,1835) ;
palier 1 v4 (A refusé, B échoue) ; N6.6f v14 ; N4.10 0/20 ; N6.7 texte brut OCR ; Dracula FR ;
décisions humaines (J4, B13, Panini, R4.4, Windows).
