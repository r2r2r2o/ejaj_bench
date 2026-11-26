"""test_0747_etap28_partie_1_3b_kazda_dziedzina_ma_h_v_u — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


ETAP28_DZIEDZINY = (
    "csv", "hurtownia", "olap", "xml",
    "aws", "docker", "yaml", "terraform",
    "angielski", "polski", "wiedza", "wektory", "logo",
    "bash", "csharp", "debug", "instrukcje", "json", "llm", "rest",
    "typescript", "vbnet", "winforms",
)


def test_etap28_partie_1_3b_kazda_dziedzina_ma_h_v_u():
    """Po partii 3b każda dziedzina etapu 28 ma po jednym zadaniu H, V i U
    (vbnet i winforms świadomie bez U)."""
    from localbench.tasks import get_tasks, level_letter
    braki = []
    for d in ETAP28_DZIEDZINY:
        litery = {level_letter(t.level) for t in get_tasks(domains=[d])}
        wymagane = {"H", "V"} if d in ("vbnet", "winforms") else {"H", "V", "U"}
        if not wymagane <= litery:
            braki.append((d, sorted(wymagane - litery)))
    assert not braki, braki

