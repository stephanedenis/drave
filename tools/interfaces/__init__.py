"""interfaces — les adaptateurs du programme I : console, API HTTP, UI.

Tous les adaptateurs appellent le **même** routeur (`commandes.executer`) : la parité
console/API est une propriété du contrat, pas une intention.
"""
from __future__ import annotations

__version__ = "0.1.0"
