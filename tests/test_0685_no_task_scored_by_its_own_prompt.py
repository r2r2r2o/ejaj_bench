"""test_0685_no_task_scored_by_its_own_prompt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_no_task_scored_by_its_own_prompt():
    """Zadanie z wzorcem nie może dać punktu za PRZEPISANIE treści zadania.

    Grupy `must_have` bywają łapane przez słowa obecne w samym prompcie — przy
    `wzorce-falszywy-wzorzec` wystarczyło przepisać „20" z treści, żeby dostać
    połowę punktu. Ten test przechodzi CAŁY rejestr zadań z `solution`: jeśli
    samo `prompt` daje >= 0,5, grupy opisują pytanie, a nie odpowiedź.

    Zadania bez `solution` są poza testem — nie mają czym sprawdzić wzorca
    (422 z 1455, osobny problem do uporządkowania).
    """
    from localbench.quality import PASS_THRESHOLD, _evaluate

    zle = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue
        ocena = _evaluate(t, t.prompt)[0]
        if ocena >= PASS_THRESHOLD:
            zle.append((t.key, ocena))
    assert not zle, f"prompt daje punkt w {len(zle)} zadaniach: {zle[:10]}"

