"""test_0870_blok_kodu_oceniany_dokladnie_raz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_blok_kodu_oceniany_dokladnie_raz(monkeypatch):
    """Każdy blok kodu wykonuje się DOKŁADNIE raz — nie dwa.

    Wada #20 (zmierzona): etykieta `[blok N/M]` szukała numeru bloku przez
    `next(b for b in bloki if _ocen_blok_python(task, b) == najlepszy)`, czyli
    **wykonywała każdy blok drugi raz**. Odpowiedź z 2 blokami => 4 uruchomienia
    (podwojony czas zadań `code`). Gdy blok jest niedeterministyczny i za drugim
    razem da inny wynik, `next()` bez wartości domyślnej rzucał `StopIteration`,
    a zadanie kończyło się błędem ewaluatora zamiast oceną.
    """
    from dataclasses import replace
    from localbench import quality as Q
    from localbench.tasks import get_task

    task = get_task("kod-fizzbuzz")
    assert task is not None and task.kind == "code"
    t = replace(task, python_require_single_block=False)  # test ścieżki wieloblokowej
    oryginal = Q._ocen_blok_python
    wywolania = []

    def licznik(task, kod):
        wywolania.append(kod)
        return oryginal(task, kod)

    monkeypatch.setattr(Q, "_ocen_blok_python", licznik)

    # 1) zly + poprawny -> ocena 1.0, etykieta wskazuje DRUGI blok, 2 wykonania
    odp = ("Najpierw wersja bledna:\n```python\nprint('x')\n```\n"
           "A oto poprawna:\n```python\n" + t.solution + "\n```\n")
    ocena, detail = Q._evaluate(t, odp)
    assert ocena == 1.0, detail
    assert "[blok 2/2]" in detail, detail
    assert len(wywolania) == 2, f"kazdy blok wykonany {len(wywolania) / 2:.0f}x"

    # 2) poprawny pierwszy -> przerwanie po pierwszym bloku (bez oceniania reszty)
    wywolania.clear()
    ocena, detail = Q._evaluate(t, "```python\n" + t.solution + "\n```\n```python\nprint(1)\n```")
    assert ocena == 1.0 and "[blok 1/2]" in detail, detail
    assert len(wywolania) == 1, wywolania

    # 3) same bledne -> ocena 0, ale kazdy blok sprawdzony raz
    wywolania.clear()
    ocena, _ = Q._evaluate(t, "```python\nprint(1)\n```\n```python\nprint(2)\n```")
    assert ocena == 0.0
    assert len(wywolania) == 2, wywolania

