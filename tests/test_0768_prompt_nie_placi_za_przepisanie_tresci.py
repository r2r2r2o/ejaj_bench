"""test_0768_prompt_nie_placi_za_przepisanie_tresci — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_prompt_nie_placi_za_przepisanie_tresci():
    """Przepisanie treści zadania nie może dać zaliczenia (próg 0,5)."""
    zle = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue
        ocena = _evaluate(t, t.prompt)[0]
        if ocena >= 0.5:
            zle.append((t.key, round(ocena, 2)))
    assert not zle, f"prompt daje punkty ({len(zle)}): {zle[:10]}"

