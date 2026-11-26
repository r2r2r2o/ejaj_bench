"""test_0686_every_task_has_level_in_range — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_every_task_has_level_in_range():
    from localbench.tasks import TASKS

    for t in TASKS:
        assert 1 <= t.level <= 6, f"{t.key}: level={t.level}"

