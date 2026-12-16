# 2026-12-16 — Portes et vérifications

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (21)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:28 | `634d9b1fb` | N1 neural — test du générateur riche (4/4 tests sans torch) dans la porte 99 | `README.md`, `README.md`, `digest.md` (+3) |
| 07:29 | `f650c7164` | Clôture nuit 15→16/12 — journal auto, heartbeat et état à 07 h 30 ; N1 neural q28 : 100 % (1000/1000) aléatoire, 99,28 % (1382/1392) lexical, bout en bout 400/400, hors gabarits 2/61 (riche 1–3/61), QA neural ~15 % vs N3 100 % ; passe complète 99 portes, 96 vertes | `en-cours.md`, `README.md`, `memoire.md` (+7) |
| 10:22 | `76ed8a9df` | Programme I — I01 BlocFormat (72/72 miroir, invariance 24/24, sonde format 0,3333) et I02 RSN-action (36/36, parité 12/12, idempotence 36/36, 8/8 refus) : codecs, capacités, schémas, tests et portes | `I01-formats.md`, `I02-actions.md`, `dependances.md` (+36) |
| 11:23 | `1dea8a7df` | Session programme I — vérification finale : 10 portes I vertes, produit/jeux/maths verts, guide et paquet ; I09 partiel, I12 différé | `README.md`, `distribue.md`, `docs.md` (+11) |
| 12:29 | `9547fe775` | Session programme I — A5 vérification finale : 13 portes I vertes, empaquetage 12/12, docs et état à jour | `README.md`, `distribue.md`, `docs.md` (+10) |
| 12:59 | `60f2e00e5` | Session programme I — clôture A1–A12 : plans, vérification finale et bilan ; 13 portes I vertes | `README.md`, `distribue.md`, `docs.md` (+12) |
| 13:27 | `91136238b` | N — N1 neural sur texte naturel : F1 0,295 (littérature 500) / 0,395 (61 réelles), exact 5,2–9,8 %, parse 95–99,6 % ; gabarits 96,5/98,5 % avec mélange, oubli 10–13,5 % sans ; critère 50 % / F1 0,5 NON atteint, N1 classique reste défaut ; 23/23 portes rsn n3 | `modele-natif-3-niveaux.md`, `en-cours.md`, `natif-plan.md` (+28) |
| 13:43 | `37cfc4837` | Programme I — A44 shell console 6 tests, A46 schémas annotation v1/v2 (@version), A48 exemples Markdown/promotion/session du guide | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+24) |
| 13:47 | `a35f1306b` | Programme I — A40 propriétés promotion (20 corpus, 60 promotions), A42 contrats API HTTP (9 tests, 44 requêtes), A54 erreurs DRVM (4 tests), A56 --min-contenus console | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+29) |
| 13:51 | `f11783b18` | Programme I — A39 audit sécurité 13/13 (3 tests), A61 catalogue 5/8/3/34/31, A74 test comparateur DRVM, A78 exemple XML guide | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+27) |
| 14:03 | `f5f0d93d1` | Programme I — A91 détection console par préfixe (CSV prioritaire), A92 fuzz HTTP 80 requêtes sans 500 (3 tests), A94 chaînes promotion D0→D3 (3 tests), catalogue dynamique 6/9 | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+27) |
| 14:08 | `e0cd6439c` | Programme I — A109 concurrence sessions (80 sessions/32 evts/8 execs, 6 tests), A110 serveur queue 128 + Origin https (7 tests), A113 CLI 6 formats (33 appels, 4 tests) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+33) |
| 14:16 | `193d0c03d` | Programme I — A141 route GET /api/v1/diagnostic (auth/quota, 3 tests), A145 schéma drave.diagnostic et validation 16/16 | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+26) |
| 14:19 | `31a779649` | Programme I — vague 8 : A121r fuzz formats 360 surfaces, A124 CLI promotion sidecar (17 sous-processus), A127 paquet 19 tests, A132/A146 sidecar corrompu refusé DICTIONNAIRE_ACTIF_INVALIDE | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+26) |
| 14:25 | `a8a822d2c` | Programme I — vague 9 : A148 CLI sessions typées persistantes (3 tests), A149/A150 fuzz routeur 250 requêtes + 3 bords corrigés, A168 exécuteur HTTP 3 capacités (8 tests), A175/A177 promotions concurrentes 4/4 + JSONL réécrit atomiquement sous D1 | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+33) |
| 15:03 | `e31693e18` | Programme I — vague 17 : A222/A228 fuzz validateur 9 900 appels + 3 bugs corrigés (bool/int, entiers géants, schéma non hachable), A223 serveur CLI 5 tests | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+30) |
| 15:11 | `6f9a09929` | Programme I — vagues 18/19 : A225 CLI serveur TLS+rôles (5 tests), A226 TTL/quota HTTP (5 tests), A241 santé 1583 JSON rapports, A242 métadonnées schémas (8 tests), A249 paquet tools.jeux/lexique | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+35) |
| 15:25 | `0d60ae242` | Programme I — vague 20 : A252 limites corps HTTP (6 tests), A254 propriétés 6 formats 360 cas (6 tests), A259 charge mixte 200 requêtes 0×500 (5 tests) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+31) |
| 15:30 | `f81ba8a26` | Programme I — vague 21 : A263 12 actions executeur (9 tests), A269 fuzz détection formats 400 chaînes, A270/A271 fuzz actions 300 surfaces + 2 correctifs (shlex, surrogates UTF-8) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+28) |
| 16:05 | `f3a2f6fae` | Programme I — vague 25 : A282/A283 fuzz formats.rendre 150 corps ×6 (900 appels) + 2 bugs corrigés (surrogates UTF-8, caractères interdits XML) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+20) |
| 16:09 | `7d439c892` | Programme I — vague 25 : A285 HTTP brut 21 requêtes (codes 200/400/403/404/414/501/505, 0×500), A286 BrokenPipe/ConnectionReset propres dans _send et handle_error (4 tests) | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+20) |

## Chiffres du jour

`×500` · `×6` · `9,8 %` · `99,6 %` · `98,5 %` · `13,5 %` · `50 %` · `0,295` · `0,395` · `0,3333` · `100 %` · `99,28 %`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `00d455f6-dc02-4c75-aa56-df9dd15d6303` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:14, 0.1 h) → [rapport](../sessions/00d455f6-dc02-4c75-aa56-df9dd15d6303/rapport.md) · [digest](../sessions/00d455f6-dc02-4c75-aa56-df9dd15d6303/digest.md)
- `0124af69-7cbe-4330-8c32-7dfea1ae54f1` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:45, 0.1 h) → [rapport](../sessions/0124af69-7cbe-4330-8c32-7dfea1ae54f1/rapport.md) · [digest](../sessions/0124af69-7cbe-4330-8c32-7dfea1ae54f1/digest.md)
- `099fab7a-65ee-4083-95dc-737083ac34d3` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:25, 0.1 h) → [rapport](../sessions/099fab7a-65ee-4083-95dc-737083ac34d3/rapport.md) · [digest](../sessions/099fab7a-65ee-4083-95dc-737083ac34d3/digest.md)
- `0f1e48d4-757c-4137-8a2e-fe6191a2ad3b` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 16:01, 0.0 h) → [rapport](../sessions/0f1e48d4-757c-4137-8a2e-fe6191a2ad3b/rapport.md) · [digest](../sessions/0f1e48d4-757c-4137-8a2e-fe6191a2ad3b/digest.md)
- `11f02c31-4065-40b6-bd24-e973433a94a3` — — (début 2026-12-16 07:40, 0.0 h) → [rapport](../sessions/11f02c31-4065-40b6-bd24-e973433a94a3/rapport.md) · [digest](../sessions/11f02c31-4065-40b6-bd24-e973433a94a3/digest.md)
- `14b1c5cc-81b4-46a0-895f-f8a9ba25d247` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:00, 0.2 h) → [rapport](../sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/rapport.md) · [digest](../sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/digest.md)
- `15ae5402-8763-4270-959c-e777e3f69f57` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 15:33, 0.1 h) → [rapport](../sessions/15ae5402-8763-4270-959c-e777e3f69f57/rapport.md) · [digest](../sessions/15ae5402-8763-4270-959c-e777e3f69f57/digest.md)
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
- `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Avancement des travaux sans FPGA (début 2026-12-14 17:27, 47.0 h) → [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md)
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
- `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — Comment le Cerveau de Drave allie logique symbolique et rése … [15 caractères tronqués] (début 2026-12-16 07:42, 8.8 h) → [rapport](../sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md) · [digest](../sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md)
- `f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:08, 0.1 h) → [rapport](../sessions/f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a/rapport.md) · [digest](../sessions/f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a/digest.md)
- `fd773894-d169-4379-a18f-985c416e1004` — Dépôt /home/stephane/Data13TB/stephane (début 2026-12-16 14:21, 0.0 h) → [rapport](../sessions/fd773894-d169-4379-a18f-985c416e1004/rapport.md) · [digest](../sessions/fd773894-d169-4379-a18f-985c416e1004/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-i01-formats.md](../../reports/rapport-i01-formats.md)
- [reports/rapport-i02-actions.md](../../reports/rapport-i02-actions.md)
- [reports/rapport-i08-promotion.md](../../reports/rapport-i08-promotion.md)
- [reports/rapport-i09b-drvm.md](../../reports/rapport-i09b-drvm.md)
- [reports/rapport-i10-interfaces.md](../../reports/rapport-i10-interfaces.md)
- [reports/rapport-i10e-securite.md](../../reports/rapport-i10e-securite.md)
- [reports/rapport-i12-adaptateurs.md](../../reports/rapport-i12-adaptateurs.md)
- [reports/rapport-n1-neural-naturel.md](../../reports/rapport-n1-neural-naturel.md)
- [reports/rapport-n1-neural.md](../../reports/rapport-n1-neural.md)

<!-- notes -->

<!-- /notes -->
