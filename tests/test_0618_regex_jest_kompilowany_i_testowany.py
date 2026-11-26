"""test_0618_regex_jest_kompilowany_i_testowany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_regex_jest_kompilowany_i_testowany():
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["rx-pesel"])[0]
    assert task.evaluator("```regex\n^\\d{11}$\n```")[0] == 1.0
    assert task.evaluator("```regex\n^\\d{9}$\n```")[0] < 0.8
    assert task.evaluator("Nie wiem.")[0] == 0.0

