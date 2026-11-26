"""test_0577_code_task_fails_on_infinite_loop — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_code_task_fails_on_infinite_loop(monkeypatch):
    import localbench.quality as q

    monkeypatch.setattr(q, "_run_python", lambda code, extra, data_files=None, timeout_s=60: {"passed": False, "output": "TIMEOUT"})
    code = "```python\ndef fizzbuzz(n):\n    while True:\n        pass\n```"
    assert _evaluate(_task("kod-fizzbuzz"), code)[0] == 0.0

