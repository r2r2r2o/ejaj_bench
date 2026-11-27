"""test_0666_kotlin_tasks_reject_wrong_output — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kotlin_tasks_reject_wrong_output():
    """Kotlin oceniany po realnym wyjściu, nie po słowach: zła liczba = 0 pkt."""
    from localbench.native_ext import toolchain_status
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    if not toolchain_status()["kotlin"]["ok"]:
        import pytest as _pt
        _pt.skip("brak kompilatora Kotlin/JVM")
    task = [t for t in get_tasks(domains=["kotlin"]) if t.key == "kt-podstawy"][0]
    good = "```kotlin\n" + task.solution + "\n```"
    bad = good.replace("sum()", "sum() + 1")
    assert _evaluate(task, good)[0] == 1.0
    assert _evaluate(task, bad)[0] == 0.0

