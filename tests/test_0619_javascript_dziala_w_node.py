"""test_0619_javascript_dziala_w_node — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_javascript_dziala_w_node():
    import shutil

    from localbench.tasks import get_tasks

    if not shutil.which("node"):
        return
    task = get_tasks(keys=["js-debounce"])[0]
    score, detail = task.evaluator("```js\n" + task.solution + "\n```")
    assert score == 1.0, detail

