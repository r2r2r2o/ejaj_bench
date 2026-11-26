"""test_0667_nowe_dziedziny_etapu_12 — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nowe_dziedziny_etapu_12():
    from localbench.tasks import DOMAINS, get_tasks

    wymagane = {"soap", "webforms", "mvvm", "wzorce", "docker", "kubernetes", "powerbi",
                "vbnet", "postgres", "nhibernate", "orm", "entityframework", "sqlite",
                "kotlin", "android", "androidsdk"}
    brak = wymagane - set(DOMAINS)
    assert not brak, brak
    for d in wymagane:
        assert len(get_tasks(domains=[d])) >= 2, d

