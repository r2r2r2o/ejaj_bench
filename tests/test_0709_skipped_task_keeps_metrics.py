"""test_0709_skipped_task_keeps_metrics — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_skipped_task_keeps_metrics():
    """Zadanie POMINIĘTE (brak toolchaina) musi mieć tokeny, tok/s i czas.

    Zgłoszenie użytkownika: „taski z c i cpp nie pokazują żadnego wyniku ani tokenów”.
    Przyczyna: rekord POMINIĘTO nie zapisywał metryk odpowiedzi, więc wiersz logu
    miał same „—”. Model ODPOWIEDZIAŁ — nie jego wina, że nie ma kompilatora.
    """
    import inspect

    from localbench.quality import _run_one_task

    src = inspect.getsource(_run_one_task)
    # w gałęzi POMINIĘTO rekord musi zawierać metryki (dziedziczy je ze słownika `metryki`)
    assert "**metryki" in src, "POMINIĘTO musi zachowywać tokeny/tok-s/czas"
    assert '"tokens_out": resp.out_tokens' in src
    assert '"decode_tps": resp.decode_tps' in src
    assert '"wall_s": round(resp.wall_s, 3)' in src

