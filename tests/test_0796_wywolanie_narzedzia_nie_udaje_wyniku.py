"""test_0796_wywolanie_narzedzia_nie_udaje_wyniku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wywolanie_narzedzia_nie_udaje_wyniku():
    """JSON z `{"name": ..., "arguments": ...}` to nie odpowiedź.

    Regresja z przebiegu 20261111-214702: `mat-logarytm` pyta „log2(32) +
    log10(0,001), format `Wynik: <liczba>`”. Model odpowiedział
    `{"name": "log_sum_product", "arguments": {"a": 5, "b": 2}}`. Ewaluator
    szukał liczby 2, znalazł ją jako ARGUMENT `b` i dał pełny punkt — mimo że
    model w ogóle nie podał wyniku. W całym przebiegu takich odpowiedzi było
    87 z 1455 (6,0%), więc bramka ma znaczenie systemowe, nie jednostkowe.

    Klient nie wysyła żadnych narzędzi (`tools` nieużywane w `client.py`) —
    to halucynacja modelu, nie brak obsługi po stronie harnessu.
    """
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "mat-logarytm")

    # wywołanie narzędzia z poprawną liczbą w środku NIE może dostać punktu
    wynik, detal = zadanie.evaluator(' {"name": "log_sum_product", "arguments": {"a": 5, "b": 2}}')
    assert wynik == 0.0, f"wywołanie narzędzia dostało {wynik}: {detal}"
    assert "narzędzia" in detal

    # ...ale prawdziwe odpowiedzi nadal działają
    assert zadanie.evaluator("Wynik: 2")[0] == 1.0
    assert zadanie.evaluator("2")[0] == 1.0
    assert zadanie.evaluator("Wynik: 7")[0] == 0.0

