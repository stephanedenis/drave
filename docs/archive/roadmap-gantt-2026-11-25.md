# Gantt indicatif des chantiers — 25/11/2026

> **Document daté — dernière vérification : 2026-11-25. Résumé —** affichage indicatif du plan
> au 25/11/2026 : durées en jours, aucune échéance ; l'ordre réel est dans
> [`roadmap.md`](../pilotage/roadmap.md) et [`en-cours.md`](../pilotage/en-cours.md). **Ne pas
> charger par défaut.**

> Déplacé hors de la roadmap le 2026-12-18 pour alléger le plan courant.

```plantuml
@startgantt
scale 2
Title Les chantiers — ordre de dépendance (durées indicatives, aucune échéance)
Project starts 2026-10-29
[A1–A8] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32
[A2.6] lasts 2 days and is 100% complete and is colored in #2e7d32
[A3.4/A5.4] lasts 1 day and is colored in #b03a2e
[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00
[B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e
[B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32
[B12.10] lasts 1 day and is colored in #6a1b9a
[R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
[N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32
[N2] lasts 4 days and is 80% complete and is colored in #b26a00
[N4] lasts 2 days and is 50% complete and is colored in #b26a00
[N5] lasts 1 day and is colored in #9e9e9e
[A8.0/A8.3a] starts at [A1–A8]'s end
[A8.3b/c] starts at [A8.0/A8.3a]'s end
[A2.6] starts at [A8.3b/c]'s end
[A3.4/A5.4] starts at [A2.6]'s end
[A6.2] starts at [A2.6]'s end
[B10.2bis] starts at [B1–B12]'s end
[B10.3] starts at [B10.2bis]'s end
[B11.10] starts at [B1–B12]'s end
[B12.10] starts at [B11.10]'s end
[R4.1–R4.3] starts at [R0.1–R0.3]'s end
[R0.4] starts at [R0.1–R0.3]'s end
[R0.5] starts at [R0.1–R0.3]'s end
[R4.4] starts at [R4.1–R4.3]'s end
[N2] starts at [N0/N1]'s end
[N5] starts at [N4]'s end
@endgantt
```
