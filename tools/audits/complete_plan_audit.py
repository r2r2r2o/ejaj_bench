"""Opcjonalna diagnostyka braków na pełnym deklarowanym planie, nie ranking.

Nie wyprowadza planu z rejestru ani wyników uruchomień. Import wspólnej wagi
ze scoring ładuje moduł tasks; nie uruchamia evaluatorów. Oblicza osiągalne
granice uzupełnień [0,1] dla jawnego wejścia; nie jest CI, imputacją ani
dowodem wcześniejszego ustalenia planu. Nie podłączona do produkcyjnego reportera.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from localbench.scoring import weight_factor

_MAX_TASKS = 50000
_WARNING = (
    "Granice uzupełnień różnicy A minus B w pp dla zadeklarowanego planu, "
    "nie CI ani decyzja rankingowa. "
    "Plan i jego pochodzenie, wcześniejsze ustalenie oraz kompletność nie zostały "
    "zweryfikowane; błąd lub brak rekordu oznacza nieznany score w [0,1]."
)


def _plan(raw: Any) -> dict[str, int]:
    if not isinstance(raw, list) or not 1 <= len(raw) <= _MAX_TASKS:
        raise ValueError("plan musi byc niepusta lista o dopuszczalnym rozmiarze")
    out: dict[str, int] = {}
    for entry in raw:
        if not isinstance(entry, dict) or set(entry) != {"key", "level"}:
            raise ValueError("niepoprawny rekord planu")
        key, level = entry["key"], entry["level"]
        if not isinstance(key, str) or not key or key in out:
            raise ValueError("brak, typ lub duplikat klucza w planie")
        if type(level) is not int or not 1 <= level <= 6:
            raise ValueError("niepoprawny poziom w planie")
        out[key] = level
    return out


def _records(raw: Any, plan: dict[str, int]) -> tuple[dict[str, float], int]:
    if not isinstance(raw, list) or len(raw) > _MAX_TASKS:
        raise ValueError("rekordy musza byc lista o dopuszczalnym rozmiarze")
    seen: set[str] = set()
    valid: dict[str, float] = {}
    errors = 0
    for row in raw:
        if not isinstance(row, dict) or not set(row) <= {"key", "level", "score", "error"}:
            raise ValueError("niepoprawny rekord wyniku")
        key = row.get("key")
        if not isinstance(key, str) or not key or key not in plan or key in seen:
            raise ValueError("nieznany, zly lub powtorzony klucz wyniku")
        seen.add(key)
        level = row.get("level")
        if type(level) is not int or level != plan[key]:
            raise ValueError("brak lub konflikt poziomu wyniku")
        error = row.get("error", False)
        if type(error) is not bool:
            raise ValueError("error musi byc flaga logiczna")
        if error:
            if row.get("score") is not None:
                raise ValueError("blad i niepusty score w tym samym rekordzie")
            errors += 1
            continue
        score = row.get("score")
        if isinstance(score, bool) or not isinstance(score, (float, int)):
            raise ValueError("score musi byc liczba")
        try:
            score = float(score)
        except (OverflowError, ValueError, TypeError) as exc:
            raise ValueError("niepoprawny score") from exc
        if not math.isfinite(score) or not 0 <= score <= 1:
            raise ValueError("score niefinitywny lub poza [0,1]")
        valid[key] = score
    return valid, errors


def declared_plan_bounds(document: Any) -> dict[str, Any]:
    """Granice ważonej różnicy A minus B w pp dla planu i zakresu [0,1].

    Obliczenia dokładne dla binarnych floatów po konwersji, zaokrąglone na
    zewnątrz w dziesiętnej reprezentacji setnych pp. Nie ocenia wiarygodności
    planu ani tego, czy zadania wybrano przed zobaczeniem wyników.
    """
    if not isinstance(document, dict) or set(document) != {"plan", "a", "b"}:
        raise ValueError("wymagane dokladnie pola plan, a, b")
    plan = _plan(document["plan"])
    a, errors_a = _records(document["a"], plan)
    b, errors_b = _records(document["b"], plan)
    denom = lo = hi = Fraction(0)
    paired = only_a = only_b = neither = 0
    for key, level in plan.items():
        w = Fraction.from_float(weight_factor(level))
        av = Fraction.from_float(a[key]) if key in a else None
        bv = Fraction.from_float(b[key]) if key in b else None
        if av is not None and bv is not None:
            lower = upper = av - bv
            paired += 1
        elif av is not None:
            lower, upper = av - 1, av
            only_a += 1
        elif bv is not None:
            lower, upper = -bv, 1 - bv
            only_b += 1
        else:
            lower, upper = Fraction(-1), Fraction(1)
            neither += 1
        denom += w
        lo += w * lower
        hi += w * upper
    scaled_lo, scaled_hi = 10000 * lo / denom, 10000 * hi / denom
    low_cents = max(-10000, scaled_lo.numerator // scaled_lo.denominator)
    high_cents = min(10000, -((-scaled_hi.numerator) // scaled_hi.denominator))
    return {
        "status": "diagnostyka", "n_plan": len(plan), "pary": paired,
        "tylko_a": only_a, "tylko_b": only_b, "brak_u_obu": neither,
        "bledy_a": errors_a, "bledy_b": errors_b,
        "dolna_pp": low_cents / 100, "gorna_pp": high_cents / 100,
        "ranking_decision": None, "zastrzezenie": _WARNING,
    }
