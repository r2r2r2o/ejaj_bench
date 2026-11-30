"""test_0623_kontekst_jest_czyszczony_przed_kazdym_zadaniem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kontekst_jest_czyszczony_przed_kazdym_zadaniem():
    """Sprawdza wyłącznie deklaracje w kodzie wywołującym, nie działanie serwera.

    Po refaktorze obsługa jednego zadania żyje w `_run_one_task`. Tekstowe
    asercje nie dowodzą resetu ani wysłania `cache_prompt` w każdym endpoincie:
    natywny v0 tego pola nie przekazuje. `test_v3_blok13_izolacja_transport.py`
    porównuje ścieżki na fikcyjnym transporcie, ale nie weryfikuje serwera.
    """
    import inspect

    from localbench.quality import _run_one_task, run_quality

    src = inspect.getsource(_run_one_task) + inspect.getsource(run_quality)
    assert "reset_context" in src, "brak czyszczenia kontekstu między zadaniami"
    assert "cache_prompt=False" in src, "prompt nie może być cache'owany między zadaniami"
    assert "context_cleared" in src, "brak zapisu informacji o czyszczeniu"
    # wiadomości: tylko system + user (bez historii).
    # Od B.3 treść użytkownika idzie przez `build_user_prompt()`, który dokleja
    # dyrektywę językową na początek — nadal JEDNA wiadomość, bez historii.
    assert '{"role": "system", "content": task.system}' in src
    assert '{"role": "user", "content": build_user_prompt(task)}' in src
    assert src.count('"role": "user"') == 1, "więcej niż jedna wiadomość użytkownika = historia"

