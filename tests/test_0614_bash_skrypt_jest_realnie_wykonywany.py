"""test_0614_bash_skrypt_jest_realnie_wykonywany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_bash_skrypt_jest_realnie_wykonywany():
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["bash-logi-bledow"])[0]
    skrypt = task.solution
    score, detail = task.evaluator(f"```bash\n{skrypt}\n```")
    assert score == 1.0, detail
    # skrypt, ktory nic nie robi, nie moze dostac punktow
    score_bad, _ = task.evaluator("```bash\necho gotowe\n```")
    assert score_bad == 0.0

