"""test_0871_zero_score_for_python_preserves_the_worker_diagnostic — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zero_score_for_python_preserves_the_worker_diagnostic(monkeypatch):
    from localbench import quality, sandbox
    from localbench.tasks import get_task

    # Sprawdzamy propagację wyniku workera, nie uruchamiamy kodu kandydata.
    monkeypatch.setattr(sandbox, "require_host_isolation", lambda: None)
    monkeypatch.setattr(quality, "_run_python", lambda *args: {
        "passed": False, "output": "ValueError: invalid fixture data",
    })
    task = get_task("kod-fizzbuzz")
    assert task is not None and task.solution
    assert quality._evaluate(task, task.solution) == (0.0, "ValueError: invalid fixture data")

