# 2026-12-16 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (11)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 10:28 | `e1c0adaea` | Programme I — I03 interaction (36 demandes, 12 confirmations, invariance 12/12, clarification/annulation/rejeu, 6/6 refus) et I05 modules (6 modules, routage 6/6, domaine D, substitution 6/6, 7/7 refus) | `I03-interaction.md`, `I05-modules.md`, `dependances.md` (+31) |
| 10:38 | `1b3900225` | Programme I — I10 interfaces (parité console/API 12/12, refus 4/4, sécurité/UI 15/15, shell) et I11 cas d'usage (morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête, parité 3/3) | `I10-interfaces.md`, `I11-cas-usage-pilotes.md`, `dependances.md` (+40) |
| 10:43 | `70ac4c4f3` | Programme I — I04 exécuteur : 10/10 exécutions, effets vérifiés 10/10, idempotence 10/10, annulations 4/4, refus 7/7, audit et rejeu | `I04-executeur.md`, `dependances.md`, `index.md` (+20) |
| 10:56 | `283248cb7` | Programme I — I07 corpus et sondes : invariance 12/12, sonde format 0,3333 (fuite 1,0), classe 1,0 (mélangée 0,0), actions 36/36, parité 12/12, refus 6/6 | `I07-corpus-sondes.md`, `dependances.md`, `index.md` (+21) |
| 11:01 | `3c1493dd0` | Programme I — I08 promotion par le fait : candidats dragon/à, patchs 4→1 (3 résorbés), ré-encodage 6/6 fidèle, extension conservatrice, versions et 8/8 refus | `I08-promotion.md`, `dependances.md`, `index.md` (+22) |
| 12:42 | `e490ccc91` | Programme I — A9 sessions persistantes : snapshot JSON atomique 0600, reprise interaction/exécuteur et HTTP ; I12 sessions persistées 8/8 (jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2) | `I12-adaptateurs-lourds.md`, `en-cours.md`, `plan-interactions.md` (+25) |
| 12:46 | `df5866c34` | Programme I — A10 multi-utilisateurs : jetons/rôles (--jetons-fichier), quota par identité, non-élévation 403, jeton UI ; I12 multi-utilisateurs 7/7 | `I12-adaptateurs-lourds.md`, `en-cours.md`, `plan-interactions.md` (+24) |
| 13:31 | `ba687e208` | Programme I — A29 concurrence HTTP 200/200 + 40 sessions + 40/40 refus, A30 fuzz adversarial 300 surfaces + correctif ValueError entiers >4300 chiffres | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+32) |
| 14:31 | `e52697a15` | Programme I — vague 10 : A171 fuzz CLI 80 invocations, A172 fuzz shell 98 lignes + correctif JSON cassé tuait le shell, A173 test A24 réordonné | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+27) |
| 14:41 | `d569fb366` | N — N1 neural naturel, variantes finales : init gabarits + mélange = 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 % ; lr 1e-4 mix base : F1 0,4375, exact 9,84 % ; littérature F1 max 0,295 ; seuil 50 % / F1 0,5 non atteint, N1 classique reste défaut | `modele-natif-3-niveaux.md`, `en-cours.md`, `natif-plan.md` (+29) |
| 15:37 | `3e40d5cd9` | Programme I — vague 22 : A272 charge TLS multi-rôles 120 requêtes 0×500, A273 sessions concurrence 16 sessions/40 événements + redémarrage | `en-cours.md`, `plan-interactions.md`, `interactions.md` (+25) |

## Chiffres du jour

`×500` · `14,75 %` · `97,5 %` · `9,84 %` · `50 %` · `0,431` · `0,4375` · `0,295` · `0,3333`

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

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-i03-interaction.md](../../reports/rapport-i03-interaction.md)
- [reports/rapport-i04-executeur.md](../../reports/rapport-i04-executeur.md)
- [reports/rapport-i05-modules.md](../../reports/rapport-i05-modules.md)
- [reports/rapport-i07-corpus-interactions.md](../../reports/rapport-i07-corpus-interactions.md)
- [reports/rapport-i08-promotion.md](../../reports/rapport-i08-promotion.md)
- [reports/rapport-i10-interfaces.md](../../reports/rapport-i10-interfaces.md)
- [reports/rapport-i10d-concurrence.md](../../reports/rapport-i10d-concurrence.md)
- [reports/rapport-i11-cas-usage.md](../../reports/rapport-i11-cas-usage.md)
- [reports/rapport-i12-adaptateurs.md](../../reports/rapport-i12-adaptateurs.md)
- [reports/rapport-n1-neural-naturel.md](../../reports/rapport-n1-neural-naturel.md)

<!-- notes -->

<!-- /notes -->
