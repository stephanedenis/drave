"""cas_usage — les façades de cas d'usage du programme I (I11) : morpion, maths, traduction.

Chaque façade expose des fonctions pures (entrée typée → enveloppe `ok`/`refus`), sans I/O,
sans session cachée, branchées sur le routeur unique de commandes (`tools.interfaces.commandes`).
"""
from __future__ import annotations

__version__ = "0.1.0"
