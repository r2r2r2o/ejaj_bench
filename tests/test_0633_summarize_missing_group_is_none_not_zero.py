"""test_0633_summarize_missing_group_is_none_not_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_summarize_missing_group_is_none_not_zero():
    """Brak zadań w grupie (np. brak polskiego) to None, a nie fałszywe 0%.

    `git` jest domeną programistyczną, więc wystarcza do grupy "kod", ale nie do "języki".
    """
    from localbench.quality import summarize

    s = summarize([{"key": "a", "domain": "git", "difficulty": 1, "score": 1.0}])
    assert s["coding_tasks"] == 1 and s["coding_pct"] == 100.0
    assert s["language_tasks"] == 0
    assert s["language_pct"] is None   # brak zadań ≠ 0%

