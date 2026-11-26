"""test_0611_cs_tasks_are_static_and_require_code — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_cs_tasks_are_static_and_require_code():
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["cs-linq"])[0]
    assert task.kind == "cs"
    # pusty tekst nie moze zdobyc punktow
    assert _evaluate(task, "")[0] == 0.0
    # wzorcowy kod przechodzi ocene statyczna
    assert _evaluate(task, f"```csharp\n{task.solution}\n```")[0] >= 0.8

