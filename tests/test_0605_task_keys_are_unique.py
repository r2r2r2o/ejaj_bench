"""test_0605_task_keys_are_unique — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_task_keys_are_unique():
    from localbench.tasks import TASKS

    keys = [t.key for t in TASKS]
    assert len(keys) == len(set(keys))

