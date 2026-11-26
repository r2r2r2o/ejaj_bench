"""test_0604_task_registry_is_large_and_balanced — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_task_registry_is_large_and_balanced():
    from localbench.tasks import TASKS, summary

    counts = summary()
    assert len(TASKS) >= 100, len(TASKS)
    coding = sum(counts.get(d, 0) for d in ("kod", "debug", "dane", "programowanie", "csharp"))
    langs = sum(counts.get(d, 0) for d in ("polski", "angielski"))
    assert coding >= 40, coding
    assert langs >= 15, langs
    assert counts.get("csharp", 0) >= 8
    assert counts.get("dane", 0) >= 5

