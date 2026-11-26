"""test_0617_git_polecenia_sa_realnie_wykonywane — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_git_polecenia_sa_realnie_wykonywane():
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["git-real-merge-branch"])[0]
    score, detail = task.evaluator("```bash\n" + task.solution + "\n```")
    assert score == 1.0, detail
    # samo gadanie bez poleceń nie może dać punktów
    score_bad, _ = task.evaluator("Wystarczy użyć git switch i git merge.")
    assert score_bad == 0.0

