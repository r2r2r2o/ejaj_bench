"""test_0616_nowe_dziedziny_etapu5 — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nowe_dziedziny_etapu5():
    from localbench.tasks import get_tasks

    for domain, minimum in {"llm": 15, "regex": 10, "linux": 12, "javascript": 10,
                            "msbuild": 5, "git": 15, "fizyka": 10, "statystyka": 8}.items():
        assert len(get_tasks(domains=[domain])) >= minimum, domain

