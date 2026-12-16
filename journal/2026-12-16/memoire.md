# 2026-12-16 — Mémoire épisodique, consolidation, greffe

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (19)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 02:28 | `114af41ee` | Portes — passe complète 16/12 : 99 portes, 96 vertes, 2 rouges tolérées (indice 851 s, melange 104 s) ; porte-tableaux corrigée au 16/12 et rejouée verte ; porte-trois-niveaux verte (test N1 neural 4/4) | `en-cours.md`, `references-non-regression.md`, `README.md` (+7) |
| 09:17 | `9a525cfd5` | Plan — programme I (interactions, formats, actions, socle Panini-FS) : charte, plan détaillé et 12 fiches I01–I12 ; backlog 49 fiches, frontière 5 ; théorie des modules sémantiques | `README.md`, `README.md`, `I01-formats.md` (+39) |
| 10:49 | `a79a784c9` | Programme I — I06 socle sémantique neutre : dictionnaire socle-v1 versionné, registre d'objets, patchs traces d'échec ; fidélité 10/10, déterminisme 10/10, traçabilité 10/10, 2 candidats, refus 7/7 | `I06-socle-semantique.md`, `dependances.md`, `index.md` (+23) |
| 12:06 | `bf0f1d8d1` | Programme I — A1/I12 partiel : jeton Bearer, quota 429, sessions isolées (interaction/exécuteur), persistance JSONL du socle ; 5/5 jeton, 4/4 quota, 11/11 sessions, 5/5 persistance, 2/2 TTL, concurrence 5/5 | `I12-adaptateurs-lourds.md`, `dependances.md`, `index.md` (+31) |
| 12:23 | `73d8393b0` | Programme I — A4 parité étendue console/API : 27/27 commandes (sur 34), refus/dépendances 9/9 (400/422/503), sécurité 15/15, socle.lire persistant CLI↔API | `I10-interfaces.md`, `en-cours.md`, `plan-interactions.md` (+21) |
| 12:50 | `d815e7b88` | Programme I — A11 concurrence I12 : 5 sessions concurrentes et 5 écritures socle concurrentes fidèles ; multi-utilisateurs 8/8 | `I12-adaptateurs-lourds.md`, `en-cours.md`, `plan-interactions.md` (+20) |
| 12:54 | `5966dc7c0` | Programme I — A12 TLS optionnel (--cert/--cle, TLS 1.2+, HTTPS, refus HTTP en clair, config incomplète refusée) ; TLS 3/3 | `I12-adaptateurs-lourds.md`, `en-cours.md`, `plan-interactions.md` (+22) |
| 13:14 | `56a066b4e` | Programme I — vague 2 : A13 console typée étendue, A14 socle persist durable (flock/fsync/0600/dédup), A15 validation.py, A16 UI étendue, A18 3 modèles DRVM négatifs, A19 perf (p50 0,005–0,490 ms, HTTP 1,15/1,39 ms), A23 intégration + correctif détection HTML | `I06-socle-semantique.md`, `I09-natifs-multisurfaces.md`, `I10-interfaces.md` (+54) |
| 13:19 | `225c68634` | Programme I — vague 2 suite : A20a propriétés formats 320 cas, A20b propriétés actions/socle/interaction 11 tests, A24 schémas 33/34 commandes + 6 refus, A26 diagnostic 14/14 | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+36) |
| 13:39 | `d1390fde9` | Programme I — A17 format XML (5 formats, 8 modules, I01 120/120, I05 8/8+13/13, I07 60 surfaces, robustesse 300, I09 DRVM 0,2/18 appels), A35 guide (9 tests), A36 CLI DRAVE_SESSIONS/DRAVE_SOCLE | `I01-formats.md`, `I05-modules.md`, `I07-corpus-sondes.md` (+49) |
| 14:12 | `48ca6986e` | Programme I — A116 exemples UI via HTTP (9 exemples, 5 tests), A118/A123 socle+promotion HTTP avec dictionnaire actif persisté (sidecar 0600, DEJA_PRESENT/VERSION_DICTIONNAIRE), A122 console diagnostic 16/16 | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+29) |
| 14:44 | `7f6df70c9` | Programme I — vagues 11/12 : A180 fuzz JSONL Socle, A181 validation stricte snapshots Sessions, A183/A190 verrou inter-processus promotions (2/2), A187 TLS+rôles+allowlist, A199 cohérence catalogue/diagnostic | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+27) |
| 14:58 | `0b68fcb84` | Programme I — vagues 13–16 : A201 parcours complet TLS/rôles/promotion/sessions (3,9 s), A204 CLI validation, A206 artefacts 0600, A207/A224 shell typé + socle mémoire partagé, A209 sécurité XML, A215 détection XML DOCTYPE, A221 API sidecar corrompu | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+43) |
| 15:19 | `573529403` | Programme I — vague 19 : A248 enveloppes API validées (5 tests), A251 schémas drave.info et drave.dictionnaire (19 fichiers, 36 clés) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+23) |
| 15:40 | `6ca0a5856` | Programme I — vague 23 : A275 fuzz interaction 300 séquences/3587 transitions, A276/A277 fuzz modules 200 combinaisons + 2 correctifs (substituer non textuel, clés mixtes route) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+24) |
| 15:52 | `ae22f148d` | Programme I — vague 24 : A278/A280 fuzz exécuteur 200 combinaisons + 33 exceptions corrigées, A279/A280 fuzz socle/promotion 200 appels + correctifs (décodage, surrogates, seuil) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+26) |
| 16:00 | `8d8d9ae51` | Programme I — clôture vague 2 : synthèse A13–A280 (476 tests verts, 13/13 portes I, 18 bugs réels corrigés, 6 formats/9 modules/3 capacités/34 commandes/36 clés de schémas), état 1099 fiches/1583 JSON | `en-cours.md`, `README.md`, `distribue.md` (+16) |
| 16:23 | `112944d27` | Programme I — vagues 26/27 : A291/A297 fuzz sessions 150 appels + 3 bugs corrigés, A294/A298 fuzz socle 150 appels + 2 surrogates corrigés, A295 routeur seed 2 300 requêtes | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+33) |
| 16:32 | `6ef4841d9` | Programme I — clôture finale vague 2 : 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés, synthèse A13–A298 (6 formats/9 modules/3 capacités/34 commandes/36 clés) | `en-cours.md`, `README.md`, `distribue.md` (+14) |

## Chiffres du jour

`3,9 s` · `0,490 ms` · `1,39 ms` · `0,005` · `0,490` · `5 jeton` · `851 s` · `104 s`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `00d455f6-dc02-4c75-aa56-df9dd15d6303` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:14, 0.1 h) → [rapport](../sessions/00d455f6-dc02-4c75-aa56-df9dd15d6303/rapport.md) · [digest](../sessions/00d455f6-dc02-4c75-aa56-df9dd15d6303/digest.md)
- `0124af69-7cbe-4330-8c32-7dfea1ae54f1` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:45, 0.1 h) → [rapport](../sessions/0124af69-7cbe-4330-8c32-7dfea1ae54f1/rapport.md) · [digest](../sessions/0124af69-7cbe-4330-8c32-7dfea1ae54f1/digest.md)
- `099fab7a-65ee-4083-95dc-737083ac34d3` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:25, 0.1 h) → [rapport](../sessions/099fab7a-65ee-4083-95dc-737083ac34d3/rapport.md) · [digest](../sessions/099fab7a-65ee-4083-95dc-737083ac34d3/digest.md)
- `0f1e48d4-757c-4137-8a2e-fe6191a2ad3b` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:01, 0.0 h) → [rapport](../sessions/0f1e48d4-757c-4137-8a2e-fe6191a2ad3b/rapport.md) · [digest](../sessions/0f1e48d4-757c-4137-8a2e-fe6191a2ad3b/digest.md)
- `11f02c31-4065-40b6-bd24-e973433a94a3` — — (début 2026-12-16 07:40, 0.0 h) → [rapport](../sessions/11f02c31-4065-40b6-bd24-e973433a94a3/rapport.md) · [digest](../sessions/11f02c31-4065-40b6-bd24-e973433a94a3/digest.md)
- `14b1c5cc-81b4-46a0-895f-f8a9ba25d247` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:00, 0.2 h) → [rapport](../sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/rapport.md) · [digest](../sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/digest.md)
- `15ae5402-8763-4270-959c-e777e3f69f57` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:33, 0.1 h) → [rapport](../sessions/15ae5402-8763-4270-959c-e777e3f69f57/rapport.md) · [digest](../sessions/15ae5402-8763-4270-959c-e777e3f69f57/digest.md)
- `17d6da27-9f66-4a5b-a18b-a705f11d8cac` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:35, 0.1 h) → [rapport](../sessions/17d6da27-9f66-4a5b-a18b-a705f11d8cac/rapport.md) · [digest](../sessions/17d6da27-9f66-4a5b-a18b-a705f11d8cac/digest.md)
- `1ee3e863-1d0f-42c7-b46e-a3af52a9863c` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:07, 0.0 h) → [rapport](../sessions/1ee3e863-1d0f-42c7-b46e-a3af52a9863c/rapport.md) · [digest](../sessions/1ee3e863-1d0f-42c7-b46e-a3af52a9863c/digest.md)
- `204d383f-123e-4fea-ab71-f1a299c82f92` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:26, 0.1 h) → [rapport](../sessions/204d383f-123e-4fea-ab71-f1a299c82f92/rapport.md) · [digest](../sessions/204d383f-123e-4fea-ab71-f1a299c82f92/digest.md)
- `27892486-c04a-4907-8399-16325de0a4e4` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:51, 0.1 h) → [rapport](../sessions/27892486-c04a-4907-8399-16325de0a4e4/rapport.md) · [digest](../sessions/27892486-c04a-4907-8399-16325de0a4e4/digest.md)
- `2f5b6e04-898a-47c0-9289-1321f8d32f26` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:53, 0.2 h) → [rapport](../sessions/2f5b6e04-898a-47c0-9289-1321f8d32f26/rapport.md) · [digest](../sessions/2f5b6e04-898a-47c0-9289-1321f8d32f26/digest.md)
- `30df7382-e062-45fd-a238-673c84591357` — Tu travailles dans le dépôt (début 2026-12-16 13:09, 0.1 h) → [rapport](../sessions/30df7382-e062-45fd-a238-673c84591357/rapport.md) · [digest](../sessions/30df7382-e062-45fd-a238-673c84591357/digest.md)
- `31dbd130-b376-42c0-9d3d-faaafcd20615` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:37, 0.0 h) → [rapport](../sessions/31dbd130-b376-42c0-9d3d-faaafcd20615/rapport.md) · [digest](../sessions/31dbd130-b376-42c0-9d3d-faaafcd20615/digest.md)
- `327fd9ef-2a20-4714-83cb-3e3d83bd9d9d` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:14, 0.0 h) → [rapport](../sessions/327fd9ef-2a20-4714-83cb-3e3d83bd9d9d/rapport.md) · [digest](../sessions/327fd9ef-2a20-4714-83cb-3e3d83bd9d9d/digest.md)
- `329e2c2b-74e7-4ed0-b094-d42c74b992dd` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:28, 0.1 h) → [rapport](../sessions/329e2c2b-74e7-4ed0-b094-d42c74b992dd/rapport.md) · [digest](../sessions/329e2c2b-74e7-4ed0-b094-d42c74b992dd/digest.md)
- `347c9cea-3bb1-4db5-8b61-936b763f858f` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:14, 0.1 h) → [rapport](../sessions/347c9cea-3bb1-4db5-8b61-936b763f858f/rapport.md) · [digest](../sessions/347c9cea-3bb1-4db5-8b61-936b763f858f/digest.md)
- `34ffd6df-eb0d-417f-a97d-01d6447cbc71` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:21, 0.0 h) → [rapport](../sessions/34ffd6df-eb0d-417f-a97d-01d6447cbc71/rapport.md) · [digest](../sessions/34ffd6df-eb0d-417f-a97d-01d6447cbc71/digest.md)
- `37a1b490-ba9d-4631-b20d-be6debfff5a6` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:53, 0.1 h) → [rapport](../sessions/37a1b490-ba9d-4631-b20d-be6debfff5a6/rapport.md) · [digest](../sessions/37a1b490-ba9d-4631-b20d-be6debfff5a6/digest.md)
- `395388c9-685b-4024-9552-cddf41a67023` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:00, 0.1 h) → [rapport](../sessions/395388c9-685b-4024-9552-cddf41a67023/rapport.md) · [digest](../sessions/395388c9-685b-4024-9552-cddf41a67023/digest.md)
- `3c168dca-f02b-44d6-880b-0b08ef6c33f7` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:32, 0.1 h) → [rapport](../sessions/3c168dca-f02b-44d6-880b-0b08ef6c33f7/rapport.md) · [digest](../sessions/3c168dca-f02b-44d6-880b-0b08ef6c33f7/digest.md)
- `3d2812b8-9fbc-48b5-a8d7-77420a6e5498` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:15, 0.1 h) → [rapport](../sessions/3d2812b8-9fbc-48b5-a8d7-77420a6e5498/rapport.md) · [digest](../sessions/3d2812b8-9fbc-48b5-a8d7-77420a6e5498/digest.md)
- `3dcb4f26-9220-41dc-bcc1-ce817e3b59d7` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:12, 0.2 h) → [rapport](../sessions/3dcb4f26-9220-41dc-bcc1-ce817e3b59d7/rapport.md) · [digest](../sessions/3dcb4f26-9220-41dc-bcc1-ce817e3b59d7/digest.md)
- `4558394f-6c97-48e9-97cc-4f4b80fbfd92` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:14, 0.1 h) → [rapport](../sessions/4558394f-6c97-48e9-97cc-4f4b80fbfd92/rapport.md) · [digest](../sessions/4558394f-6c97-48e9-97cc-4f4b80fbfd92/digest.md)
- `470955db-6bf6-49a3-8194-c2e9666e88c5` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:42, 0.2 h) → [rapport](../sessions/470955db-6bf6-49a3-8194-c2e9666e88c5/rapport.md) · [digest](../sessions/470955db-6bf6-49a3-8194-c2e9666e88c5/digest.md)
- `4a79f18f-7bf2-4d9c-95f1-a8e577c1d6ca` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:08, 0.1 h) → [rapport](../sessions/4a79f18f-7bf2-4d9c-95f1-a8e577c1d6ca/rapport.md) · [digest](../sessions/4a79f18f-7bf2-4d9c-95f1-a8e577c1d6ca/digest.md)
- `566ca693-5b2a-4f0b-b492-ca643fb18fb8` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:14, 0.1 h) → [rapport](../sessions/566ca693-5b2a-4f0b-b492-ca643fb18fb8/rapport.md) · [digest](../sessions/566ca693-5b2a-4f0b-b492-ca643fb18fb8/digest.md)
- `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Avancement des travaux sans FPGA (début 2026-12-14 17:27, 47.2 h) → [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md)
- `5c5afa17-316b-4d7f-bed5-bc70e07b9f07` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:05, 0.1 h) → [rapport](../sessions/5c5afa17-316b-4d7f-bed5-bc70e07b9f07/rapport.md) · [digest](../sessions/5c5afa17-316b-4d7f-bed5-bc70e07b9f07/digest.md)
- `5fc55d93-42d3-4b27-85b1-e61458a0fd31` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:58, 0.0 h) → [rapport](../sessions/5fc55d93-42d3-4b27-85b1-e61458a0fd31/rapport.md) · [digest](../sessions/5fc55d93-42d3-4b27-85b1-e61458a0fd31/digest.md)
- `6024af30-8450-46b8-861f-924674e43124` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:04, 0.0 h) → [rapport](../sessions/6024af30-8450-46b8-861f-924674e43124/rapport.md) · [digest](../sessions/6024af30-8450-46b8-861f-924674e43124/digest.md)
- `61d05b45-280e-407e-b7b1-a3a0335295c9` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:31, 0.1 h) → [rapport](../sessions/61d05b45-280e-407e-b7b1-a3a0335295c9/rapport.md) · [digest](../sessions/61d05b45-280e-407e-b7b1-a3a0335295c9/digest.md)
- `62ec670d-0849-4e73-bfe0-4245dec0dc27` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:28, 0.1 h) → [rapport](../sessions/62ec670d-0849-4e73-bfe0-4245dec0dc27/rapport.md) · [digest](../sessions/62ec670d-0849-4e73-bfe0-4245dec0dc27/digest.md)
- `6321d734-b4fc-47eb-8bf0-b985b4c10b44` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:14, 0.1 h) → [rapport](../sessions/6321d734-b4fc-47eb-8bf0-b985b4c10b44/rapport.md) · [digest](../sessions/6321d734-b4fc-47eb-8bf0-b985b4c10b44/digest.md)
- `64f41a3e-c48b-4af7-8c09-e3018b095cee` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:12, 0.2 h) → [rapport](../sessions/64f41a3e-c48b-4af7-8c09-e3018b095cee/rapport.md) · [digest](../sessions/64f41a3e-c48b-4af7-8c09-e3018b095cee/digest.md)
- `67f133bd-8103-4e2f-a760-0c44226e95c2` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:42, 0.1 h) → [rapport](../sessions/67f133bd-8103-4e2f-a760-0c44226e95c2/rapport.md) · [digest](../sessions/67f133bd-8103-4e2f-a760-0c44226e95c2/digest.md)
- `6bc48a78-65e2-4315-8f2e-498b9e2c7e6e` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:37, 0.0 h) → [rapport](../sessions/6bc48a78-65e2-4315-8f2e-498b9e2c7e6e/rapport.md) · [digest](../sessions/6bc48a78-65e2-4315-8f2e-498b9e2c7e6e/digest.md)
- `6bdad588-dcf0-4407-96f3-31d586dcae96` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:21, 0.1 h) → [rapport](../sessions/6bdad588-dcf0-4407-96f3-31d586dcae96/rapport.md) · [digest](../sessions/6bdad588-dcf0-4407-96f3-31d586dcae96/digest.md)
- `6d453f11-4b81-4e2c-9b0f-b0684186d221` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:48, 0.1 h) → [rapport](../sessions/6d453f11-4b81-4e2c-9b0f-b0684186d221/rapport.md) · [digest](../sessions/6d453f11-4b81-4e2c-9b0f-b0684186d221/digest.md)
- `6f9c07cc-9a7f-407f-a1d3-7eaea9ce0a98` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:41, 0.1 h) → [rapport](../sessions/6f9c07cc-9a7f-407f-a1d3-7eaea9ce0a98/rapport.md) · [digest](../sessions/6f9c07cc-9a7f-407f-a1d3-7eaea9ce0a98/digest.md)
- `7252db5e-a5e4-4bde-94d3-9cb9f6f1b485` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:52, 0.1 h) → [rapport](../sessions/7252db5e-a5e4-4bde-94d3-9cb9f6f1b485/rapport.md) · [digest](../sessions/7252db5e-a5e4-4bde-94d3-9cb9f6f1b485/digest.md)
- `746cc83e-2784-42ec-a24e-cfc1f745b61b` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:05, 0.0 h) → [rapport](../sessions/746cc83e-2784-42ec-a24e-cfc1f745b61b/rapport.md) · [digest](../sessions/746cc83e-2784-42ec-a24e-cfc1f745b61b/digest.md)
- `78333d87-c544-44ea-be8f-710ec60a6705` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:41, 0.0 h) → [rapport](../sessions/78333d87-c544-44ea-be8f-710ec60a6705/rapport.md) · [digest](../sessions/78333d87-c544-44ea-be8f-710ec60a6705/digest.md)
- `78ffe312-3346-40e6-a267-8252fb5c128f` — Tu travailles dans le dépôt (début 2026-12-16 13:09, 0.1 h) → [rapport](../sessions/78ffe312-3346-40e6-a267-8252fb5c128f/rapport.md) · [digest](../sessions/78ffe312-3346-40e6-a267-8252fb5c128f/digest.md)
- `791a9665-94a5-458b-a44e-1edafd8c163f` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:08, 0.1 h) → [rapport](../sessions/791a9665-94a5-458b-a44e-1edafd8c163f/rapport.md) · [digest](../sessions/791a9665-94a5-458b-a44e-1edafd8c163f/digest.md)
- `7d07b5ba-25f1-489f-98fd-5954d9fe805a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:00, 0.1 h) → [rapport](../sessions/7d07b5ba-25f1-489f-98fd-5954d9fe805a/rapport.md) · [digest](../sessions/7d07b5ba-25f1-489f-98fd-5954d9fe805a/digest.md)
- `7f4ad517-4b8b-4927-92c9-6dc97d8e7f20` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:32, 0.1 h) → [rapport](../sessions/7f4ad517-4b8b-4927-92c9-6dc97d8e7f20/rapport.md) · [digest](../sessions/7f4ad517-4b8b-4927-92c9-6dc97d8e7f20/digest.md)
- `7ff42ada-3e95-4bf3-a686-d97ec80115fc` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:18, 0.0 h) → [rapport](../sessions/7ff42ada-3e95-4bf3-a686-d97ec80115fc/rapport.md) · [digest](../sessions/7ff42ada-3e95-4bf3-a686-d97ec80115fc/digest.md)
- `85dc69d6-3636-43d2-a55c-e88f902764ea` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:35, 0.0 h) → [rapport](../sessions/85dc69d6-3636-43d2-a55c-e88f902764ea/rapport.md) · [digest](../sessions/85dc69d6-3636-43d2-a55c-e88f902764ea/digest.md)
- `85ec4e6a-fb2a-4266-b616-d367b6caf791` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:15, 0.1 h) → [rapport](../sessions/85ec4e6a-fb2a-4266-b616-d367b6caf791/rapport.md) · [digest](../sessions/85ec4e6a-fb2a-4266-b616-d367b6caf791/digest.md)
- `86de3d08-3b33-4796-a38e-eb3f2e74c117` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:26, 0.1 h) → [rapport](../sessions/86de3d08-3b33-4796-a38e-eb3f2e74c117/rapport.md) · [digest](../sessions/86de3d08-3b33-4796-a38e-eb3f2e74c117/digest.md)
- `89d5748e-3e0e-4a77-abbd-33ccc48bec9f` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:46, 0.0 h) → [rapport](../sessions/89d5748e-3e0e-4a77-abbd-33ccc48bec9f/rapport.md) · [digest](../sessions/89d5748e-3e0e-4a77-abbd-33ccc48bec9f/digest.md)
- `8f719e63-9336-4508-a8ba-5d00b43098cb` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:48, 0.1 h) → [rapport](../sessions/8f719e63-9336-4508-a8ba-5d00b43098cb/rapport.md) · [digest](../sessions/8f719e63-9336-4508-a8ba-5d00b43098cb/digest.md)
- `94c115ce-2ecd-467a-ba4d-eacecb10eb5e` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:21, 0.1 h) → [rapport](../sessions/94c115ce-2ecd-467a-ba4d-eacecb10eb5e/rapport.md) · [digest](../sessions/94c115ce-2ecd-467a-ba4d-eacecb10eb5e/digest.md)
- `95cc9a70-4d64-412e-a281-b10a0db44f88` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:25, 0.1 h) → [rapport](../sessions/95cc9a70-4d64-412e-a281-b10a0db44f88/rapport.md) · [digest](../sessions/95cc9a70-4d64-412e-a281-b10a0db44f88/digest.md)
- `a3de771a-4210-4e9c-bf13-9f1c9d590642` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:33, 0.1 h) → [rapport](../sessions/a3de771a-4210-4e9c-bf13-9f1c9d590642/rapport.md) · [digest](../sessions/a3de771a-4210-4e9c-bf13-9f1c9d590642/digest.md)
- `a770d9a9-a563-4375-a182-055959be2456` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:58, 0.1 h) → [rapport](../sessions/a770d9a9-a563-4375-a182-055959be2456/rapport.md) · [digest](../sessions/a770d9a9-a563-4375-a182-055959be2456/digest.md)
- `ac3c78f0-dbe5-4827-8316-4f6337bce5dc` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:53, 0.0 h) → [rapport](../sessions/ac3c78f0-dbe5-4827-8316-4f6337bce5dc/rapport.md) · [digest](../sessions/ac3c78f0-dbe5-4827-8316-4f6337bce5dc/digest.md)
- `af220fb8-e300-4565-a66e-2ac5604c62f6` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:25, 0.0 h) → [rapport](../sessions/af220fb8-e300-4565-a66e-2ac5604c62f6/rapport.md) · [digest](../sessions/af220fb8-e300-4565-a66e-2ac5604c62f6/digest.md)
- `b044037a-6bb0-4cc6-84c8-1057cbc95743` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:14, 0.1 h) → [rapport](../sessions/b044037a-6bb0-4cc6-84c8-1057cbc95743/rapport.md) · [digest](../sessions/b044037a-6bb0-4cc6-84c8-1057cbc95743/digest.md)
- `b1967b55-aaa0-4f59-9130-e1bbd3064dbf` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:18, 0.1 h) → [rapport](../sessions/b1967b55-aaa0-4f59-9130-e1bbd3064dbf/rapport.md) · [digest](../sessions/b1967b55-aaa0-4f59-9130-e1bbd3064dbf/digest.md)
- `b68b9cee-c3d1-4e83-9043-d5058b949f0d` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:58, 0.1 h) → [rapport](../sessions/b68b9cee-c3d1-4e83-9043-d5058b949f0d/rapport.md) · [digest](../sessions/b68b9cee-c3d1-4e83-9043-d5058b949f0d/digest.md)
- `b77ab61b-e9c5-49b1-9268-4bc54a270c4d` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:32, 0.1 h) → [rapport](../sessions/b77ab61b-e9c5-49b1-9268-4bc54a270c4d/rapport.md) · [digest](../sessions/b77ab61b-e9c5-49b1-9268-4bc54a270c4d/digest.md)
- `b8d8c79d-85f0-4607-8b2f-141fc4ea19fe` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:31, 0.1 h) → [rapport](../sessions/b8d8c79d-85f0-4607-8b2f-141fc4ea19fe/rapport.md) · [digest](../sessions/b8d8c79d-85f0-4607-8b2f-141fc4ea19fe/digest.md)
- `bc0161d3-ba02-4419-bd8a-0dcb7fa884ea` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:41, 0.1 h) → [rapport](../sessions/bc0161d3-ba02-4419-bd8a-0dcb7fa884ea/rapport.md) · [digest](../sessions/bc0161d3-ba02-4419-bd8a-0dcb7fa884ea/digest.md)
- `bc3c0b97-cae0-4773-921d-ef27c8285461` — Cohérence de la documentation et recommandations (début 2026-10-27 08:56, 1199.8 h) → [rapport](../sessions/bc3c0b97-cae0-4773-921d-ef27c8285461/rapport.md) · [digest](../sessions/bc3c0b97-cae0-4773-921d-ef27c8285461/digest.md)
- `bdfe22e5-b3b4-4226-9712-22260491cce6` — Tu travailles dans le dépôt (début 2026-12-16 13:09, 0.0 h) → [rapport](../sessions/bdfe22e5-b3b4-4226-9712-22260491cce6/rapport.md) · [digest](../sessions/bdfe22e5-b3b4-4226-9712-22260491cce6/digest.md)
- `c6596fe8-9499-42bb-b003-c50668795c0a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:04, 0.1 h) → [rapport](../sessions/c6596fe8-9499-42bb-b003-c50668795c0a/rapport.md) · [digest](../sessions/c6596fe8-9499-42bb-b003-c50668795c0a/digest.md)
- `c806b1b8-40ee-436c-8a01-34c619eca8ae` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:21, 0.1 h) → [rapport](../sessions/c806b1b8-40ee-436c-8a01-34c619eca8ae/rapport.md) · [digest](../sessions/c806b1b8-40ee-436c-8a01-34c619eca8ae/digest.md)
- `caa1d860-f7e4-449f-8f49-4def4ab86dab` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:46, 0.0 h) → [rapport](../sessions/caa1d860-f7e4-449f-8f49-4def4ab86dab/rapport.md) · [digest](../sessions/caa1d860-f7e4-449f-8f49-4def4ab86dab/digest.md)
- `cc104d78-594c-4c62-adb1-369b18435551` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:07, 0.1 h) → [rapport](../sessions/cc104d78-594c-4c62-adb1-369b18435551/rapport.md) · [digest](../sessions/cc104d78-594c-4c62-adb1-369b18435551/digest.md)
- `d25141e8-c9f9-43ed-bc13-023a0e451d60` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:41, 0.1 h) → [rapport](../sessions/d25141e8-c9f9-43ed-bc13-023a0e451d60/rapport.md) · [digest](../sessions/d25141e8-c9f9-43ed-bc13-023a0e451d60/digest.md)
- `d32a2556-e116-413f-9113-81a5217c62fe` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:18, 0.1 h) → [rapport](../sessions/d32a2556-e116-413f-9113-81a5217c62fe/rapport.md) · [digest](../sessions/d32a2556-e116-413f-9113-81a5217c62fe/digest.md)
- `d49fc0c4-5ecf-4d2a-a829-64381674bbde` — Tu travailles dans le dépôt (début 2026-12-16 13:09, 0.1 h) → [rapport](../sessions/d49fc0c4-5ecf-4d2a-a829-64381674bbde/rapport.md) · [digest](../sessions/d49fc0c4-5ecf-4d2a-a829-64381674bbde/digest.md)
- `d4a25f15-6589-4425-8335-032d8c12e634` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:21, 0.0 h) → [rapport](../sessions/d4a25f15-6589-4425-8335-032d8c12e634/rapport.md) · [digest](../sessions/d4a25f15-6589-4425-8335-032d8c12e634/digest.md)
- `d8aef111-28a9-42bc-8433-8a9d90eade92` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:48, 0.1 h) → [rapport](../sessions/d8aef111-28a9-42bc-8433-8a9d90eade92/rapport.md) · [digest](../sessions/d8aef111-28a9-42bc-8433-8a9d90eade92/digest.md)
- `da92c962-7778-4d5d-b28d-f90e6ded486a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 13:51, 0.0 h) → [rapport](../sessions/da92c962-7778-4d5d-b28d-f90e6ded486a/rapport.md) · [digest](../sessions/da92c962-7778-4d5d-b28d-f90e6ded486a/digest.md)
- `e03719fb-def5-484c-a2c3-daefe8bf4d69` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:11, 0.0 h) → [rapport](../sessions/e03719fb-def5-484c-a2c3-daefe8bf4d69/rapport.md) · [digest](../sessions/e03719fb-def5-484c-a2c3-daefe8bf4d69/digest.md)
- `e3e4d00f-3136-4c4e-be42-034d3709b4d1` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:04, 0.0 h) → [rapport](../sessions/e3e4d00f-3136-4c4e-be42-034d3709b4d1/rapport.md) · [digest](../sessions/e3e4d00f-3136-4c4e-be42-034d3709b4d1/digest.md)
- `e4d50800-6f02-4cc0-af72-d31dda54065a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:01, 0.1 h) → [rapport](../sessions/e4d50800-6f02-4cc0-af72-d31dda54065a/rapport.md) · [digest](../sessions/e4d50800-6f02-4cc0-af72-d31dda54065a/digest.md)
- `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — Comment le Cerveau de Drave allie logique symbolique et rése … [15 caractères tronqués] (début 2026-12-16 07:42, 9.0 h) → [rapport](../sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md) · [digest](../sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md)
- `f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:08, 0.1 h) → [rapport](../sessions/f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a/rapport.md) · [digest](../sessions/f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a/digest.md)
- `fd773894-d169-4379-a18f-985c416e1004` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:21, 0.0 h) → [rapport](../sessions/fd773894-d169-4379-a18f-985c416e1004/rapport.md) · [digest](../sessions/fd773894-d169-4379-a18f-985c416e1004/digest.md)

## Mesures et rapports touchés

- [reports/rapport-i01-formats.md](../../reports/rapport-i01-formats.md)
- [reports/rapport-i02-actions.md](../../reports/rapport-i02-actions.md)
- [reports/rapport-i03-interaction.md](../../reports/rapport-i03-interaction.md)
- [reports/rapport-i05-modules.md](../../reports/rapport-i05-modules.md)
- [reports/rapport-i06-socle.md](../../reports/rapport-i06-socle.md)
- [reports/rapport-i07-corpus-interactions.md](../../reports/rapport-i07-corpus-interactions.md)
- [reports/rapport-i07-robustesse.md](../../reports/rapport-i07-robustesse.md)
- [reports/rapport-i08-promotion.md](../../reports/rapport-i08-promotion.md)
- [reports/rapport-i09-natifs-multisurfaces.md](../../reports/rapport-i09-natifs-multisurfaces.md)
- [reports/rapport-i09b-drvm.md](../../reports/rapport-i09b-drvm.md)
- [reports/rapport-i10-interfaces.md](../../reports/rapport-i10-interfaces.md)
- [reports/rapport-i10b-parite-etendue.md](../../reports/rapport-i10b-parite-etendue.md)
- [reports/rapport-i10c-performance.md](../../reports/rapport-i10c-performance.md)
- [reports/rapport-i10d-concurrence.md](../../reports/rapport-i10d-concurrence.md)
- [reports/rapport-i12-adaptateurs.md](../../reports/rapport-i12-adaptateurs.md)
- [reports/rapport-vague2-programme-i.md](../../reports/rapport-vague2-programme-i.md)

<!-- notes -->

<!-- /notes -->
