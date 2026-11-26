"""test_0710_parallel_mode_preserves_order — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_parallel_mode_preserves_order():
    """Tryb równoległy porządkuje rekordy po numerze zadania.

    Bez tego log i raport skakałyby przy każdym przebiegu — dwa przebiegi tych
    samych zadań dawałyby różne kolejności wierszy.

    UWAGA: ten test sprawdzał kiedyś dosłownie `for i in range(1, total + 1):`,
    czyli utrwalał MARTWĄ pętlę „uzupełniającą”, która czytała `wyniki[i]` —
    słownik, którego nikt nigdy nie wypełniał. Pętla nie sortowała niczego,
    tylko nic nie robiła. Teraz sprawdzamy sortowanie, a zachowanie pokrywa
    `test_kolejnosc_rekordow_nie_zalezy_od_czasu_odpowiedzi`.
    """
    import inspect

    from localbench.quality import run_quality

    src = inspect.getsource(run_quality)
    assert "ThreadPoolExecutor" in src
    assert 'records.sort(key=lambda r: r.get("_pozycja"' in src, "brak sortowania po numerze zadania"
    assert "for i in range(1, total + 1):" not in src, "martwa pętla wróciła"
    assert "concurrency" in src

