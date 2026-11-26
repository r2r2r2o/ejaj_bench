"""test_0586_grade_ignores_tests_created_by_agent — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import BANK
from localbench.mini_swe import Sandbox, grade_repo
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_grade_ignores_tests_created_by_agent():
    """Agent nie moze 'zaliczyc' przez dopisanie wlasnego pliku testowego."""
    sb = Sandbox(BANK)
    try:
        # agent tworzy falszywy test, ktory zawsze przechodzi
        sb.write_file("test_account.py", "def test_ok():\n    assert True\n")
        res = grade_repo(sb.root, BANK)
        # nadal nie przechodzi, bo oceniane sa UKRYTE testy na kopii bez plikow test_*
        assert not res["passed"]
        assert "test_account.py" not in res.get("hidden_files", [])
    finally:
        sb.cleanup()

