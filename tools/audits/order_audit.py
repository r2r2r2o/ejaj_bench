"""Offline, opisowe zliczanie zapisanych pozycji samooceny, bez użycia ocen.

To nie test biasu, dowód kalibracji ani weryfikacja pochodzenia zapisów.
Nie wpływa na protokół, score ani ranking.
"""
from __future__ import annotations

import itertools
from typing import Any

_ROLES = ("wlasna", "wzorzec", "kontrola")
_PERMUTATIONS = tuple(itertools.permutations(_ROLES))
_NOTE = (
    "Liczone sa wylacznie zapisane poprawne permutacje w podanej liscie. "
    "Nie weryfikujemy pochodzenia ani pelnosci planu; rownowaga pozycji "
    "nie dowodzi bezstronnosci, braku interakcji ani kalibracji."
)


def audit_order(rows: Any) -> dict[str, Any]:
    """Zlicz pozycje i wykluczenia, nie zwracając treści rekordów.

    Puste `answer_order` oznacza brak pomiaru (np. wyłączony protokół),
    nie jest traktowane jak rzeczywista permutacja.
    """
    if not isinstance(rows, list):
        raise ValueError("wymagana lista rekordow")
    positions = {role: [0, 0, 0] for role in _ROLES}
    permutations = {"/".join(p): 0 for p in _PERMUTATIONS}
    good = missing = invalid = 0
    for row in rows:
        if not isinstance(row, dict):
            invalid += 1
            continue
        order = row.get("self_grade_answer_order")
        if order is None or order == []:
            missing += 1
            continue
        if not isinstance(order, list) or len(order) != 3 or any(not isinstance(x, str) for x in order):
            invalid += 1
            continue
        if set(order) != set(_ROLES):
            invalid += 1
            continue
        good += 1
        permutations["/".join(order)] += 1
        for i, role in enumerate(order):
            positions[role][i] += 1
    return {
        "status": "ograniczony" if good and not missing and not invalid else "niepelny",
        "wszystkie": len(rows), "poprawne": good, "brak": missing,
        "niepoprawne": invalid, "pozycje": positions, "permutacje": permutations,
        "zastrzezenie": _NOTE,
    }
