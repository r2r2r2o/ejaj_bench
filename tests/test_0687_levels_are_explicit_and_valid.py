"""test_0687_levels_are_explicit_and_valid — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Dawniej porównywał `level` z autorską skalą 1–5; po konsolidacji poziom
jest jawny w każdej definicji zadania. Test pilnuje kompletności skali
oraz fail-closed w `register()`.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_levels_are_explicit_and_valid():
    """Każde zadanie ma jawny `level` 1–6 zgodny z LEVELS (B/E/M/H/V/U)."""
    from localbench.tasks import TASKS, LEVELS, Task, level_letter, register

    assert TASKS
    for t in TASKS:
        assert isinstance(t.level, int) and 1 <= t.level <= 6, t.key
        assert level_letter(t.level) == LEVELS[t.level][0], t.key
    assert {t.level for t in TASKS} == set(LEVELS)

    # brak jawnego poziomu nie może cicho dostać wagi neutralnej
    bez = Task(key="bez-poziomu", domain="test", lang="pl", prompt="p",
               max_tokens=10, title="t")
    try:
        register([bez])
    except ValueError as e:
        assert "level" in str(e)
    else:
        raise AssertionError("register() przyjął zadanie bez jawnego `level`")
