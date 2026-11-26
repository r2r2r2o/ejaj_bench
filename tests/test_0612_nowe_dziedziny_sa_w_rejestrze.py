"""test_0612_nowe_dziedziny_sa_w_rejestrze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nowe_dziedziny_sa_w_rejestrze():
    from localbench.tasks import DOMAINS, get_tasks

    wymagane = {"aws", "typescript", "terraform", "json", "xml", "csv", "rest", "bash",
                "llm", "regex", "linux", "javascript", "msbuild", "git", "fizyka", "statystyka"}
    assert wymagane <= set(DOMAINS), wymagane - set(DOMAINS)
    for domain in wymagane:
        assert len(get_tasks(domains=[domain])) >= 2, f"za mało zadań w dziedzinie {domain}"
    assert len(get_tasks()) >= 360

