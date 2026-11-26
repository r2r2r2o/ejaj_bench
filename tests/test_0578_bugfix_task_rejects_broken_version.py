"""test_0578_bugfix_task_rejects_broken_version — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _task(key):
    found = get_tasks(keys=[key])
    if not found:
        raise AssertionError(f"brak zadania o kluczu {key}")
    return found[0]


def test_bugfix_task_rejects_broken_version():
    broken = "```python\ndef median(values):\n    values = sorted(values)\n    n = len(values)\n    return values[n // 2]\n```"
    assert _evaluate(_task("debug-mediana"), broken)[0] == 0.0

