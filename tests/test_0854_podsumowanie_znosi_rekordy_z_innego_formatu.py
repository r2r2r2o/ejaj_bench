"""test_0854_podsumowanie_znosi_rekordy_z_innego_formatu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_podsumowanie_znosi_rekordy_z_innego_formatu():
    """Rekord z pliku może mieć inne typy niż te, które pisze ten kod.

    Pliki wyników bywają pisane ręcznie, przez starsze wersje, albo składane
    skryptem. Zmierzone awarie **przed naprawą** (każda kładła całe
    podsumowanie modelu, nie jedno zadanie):

    | rekord | wcześniej |
    |---|---|
    | brak `score` | `KeyError: 'score'` |
    | `"score": "0.5"` | `TypeError: '>=' not supported between 'str' and 'float'` |
    | `"score": null` | `TypeError: '>=' not supported between 'NoneType' and 'float'` |
    | `"level": "x"` | `ValueError: invalid literal for int()` |
    | `"level": "2"` | **cichy błąd**: waga 1,0 zamiast √2 — poziom nie był liczony |

    Ostatni wiersz jest najgorszy: bez wyjątku, tylko zaniżona waga trudnego
    zadania — wynik wygląda poprawnie, a jest policzony źle.
    """
    import io
    from contextlib import redirect_stdout

    from localbench import quality as Q

    warianty = {
        "brak score": {"key": "a", "domain": "math", "level": 1, "error": False},
        "brak domain": {"key": "a", "level": 1, "score": 0.5, "error": False},
        "score jako tekst": {"key": "a", "domain": "math", "level": 1, "score": "0.5", "error": False},
        "score śmieci": {"key": "a", "domain": "math", "level": 1, "score": "n/a", "error": False},
        "score None": {"key": "a", "domain": "math", "level": 1, "score": None, "error": False},
        "score lista": {"key": "a", "domain": "math", "level": 1, "score": [1], "error": False},
        "level tekst": {"key": "a", "domain": "math", "level": "2", "score": 0.5, "error": False},
        "level śmieci": {"key": "a", "domain": "math", "level": "x", "score": 0.5, "error": False},
        "rekord pusty": {},
        "tylko score": {"key": "a", "score": 0.5, "error": False},
    }
    funkcje = (("_print_run_summary", (1.0,)), ("summarize", ()),
               ("score_pct", ()), ("weighted_pct", ()))

    for nazwa, rec in warianty.items():
        for fname, args in funkcje:
            buf = io.StringIO()
            try:
                with redirect_stdout(buf):
                    getattr(Q, fname)([rec], *args)
            except Exception as exc:                       # noqa: BLE001
                raise AssertionError(f"{nazwa} / {fname}: {type(exc).__name__}: {exc}") from exc

    # `"level": "2"` musi ważyć tyle co `2`, nie tyle co brak poziomu
    assert Q.weight_factor("2") == Q.weight_factor(2) == (Q.level_weight(2) ** 0.5)
    assert Q.weight_factor("2") > Q.weight_factor(None), "poziom nie może dać wagi neutralnej"

    # a na POPRAWNYCH danych wynik musi być dokładnie ten sam, co wcześniej.
    # Punktacja proporcjonalna: ocena 0.5 (poniżej progu 2/3) nadal daje
    # punkty — próg służy wyłącznie klasyfikacji w logu, nie zerowaniu wyniku.
    recs = [{"key": "a", "domain": "math", "level": 2, "score": 1.0, "error": False},
            {"key": "b", "domain": "math", "level": 2, "score": 0.5, "error": False},
            {"key": "c", "domain": "code", "level": 1, "score": 0.0, "error": False}]
    oczekiwane = 100 * (Q.effective_score(1.0, 2) + Q.effective_score(0.5, 2) + Q.effective_score(0.0, 1)) \
        / (2 * Q.weight_factor(2) + Q.weight_factor(1))
    assert abs(Q.summarize(recs)["pct"] - oczekiwane) < 0.01, Q.summarize(recs)["pct"]

