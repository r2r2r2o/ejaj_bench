"""test_0681_etap29_tasks_are_not_answerable_from_prompt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap29_tasks_are_not_answerable_from_prompt():
    """Zadanie z etapu 29 nie może dać punktu za PRZEPISANIE treści zadania.

    Etap 29 dodał 18 zadań (9×U, potem 5×H i 4×V) w dziedzinach, którym brakowało
    tych poziomów. Przy pierwszym podejściu `must_have` łapało słowa obecne w samym
    prompcie — `prob-u-oczekiwanie-warunkowe` dawało 0,8 pkt za wklejenie treści,
    a `wniosk-h-sprzecznosc-warunkow` 1,0 pkt (imiona są w pytaniu). Grupy muszą
    wymagać pojęć z ROZWIĄZANIA: tanh, fsync, q/p, normalizacja, przypisanie osoby
    do zawodu.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    # CAŁY etap 29 (U z części 1 + H/V z części 2) — każdy klucz zaczyna się
    # od prefiksu dziedziny i ma w nazwie poziom (h- lub u-)
    prefiksy = (
                       "kod-u-", "prog-u-", "fiz-u-", "fiz-v-", "prawd-u-", "py-u-", "py-v-",
                       "ef-u-", "ef-v-", "wniosk-u-", "wniosk-h-", "anom-u-", "anom-h-",
                       "prob-u-", "prob-h-", "bledy-h-", "algorytmika-h-", "cpp-v-",
                       # etap 30 — drugie zadanie na poziom w siedmiu cienkich dziedzinach
                       "bledy-v-", "bledy-u-", "c-h-", "c-v-", "c-u-", "cpp-h-", "cpp-u-",
                       "postgres-h-", "postgres-v-", "postgres-u-", "prob-v-",
                       "prog-h-", "prog-v-", "prog-u-", "wzorce-h-", "wzorce-v-", "wzorce-u-")
    zadania = [t for t in get_tasks() if t.key.startswith(prefiksy)]
    assert len(zadania) >= 39, f"etapy 29+30 mają 39 zadań, znaleziono {len(zadania)}"
    for t in zadania:
        assert _evaluate(t, t.solution)[0] == 1.0, f"{t.key}: wzorzec nie przechodzi"
        wynik_promptu = _evaluate(t, t.prompt)[0]
        assert wynik_promptu < 0.5, (
            f"{t.key}: przepisanie treści zadania daje {wynik_promptu:.2f} — "
            f"grupy łapią słowa z promptu, nie z rozwiązania")
        assert _evaluate(t, "")[0] == 0.0
    return

