"""test_0746_etap28_partie_1_3b_belkot_nie_zalicza — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys
import re
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


ETAP28_DZIEDZINY = (
    "csv", "hurtownia", "olap", "xml",
    "aws", "docker", "yaml", "terraform",
    "angielski", "polski", "wiedza", "wektory", "logo",
    "bash", "csharp", "debug", "instrukcje", "json", "llm", "rest",
    "typescript", "vbnet", "winforms",
)


def _etap28_zadania():
    """Zadania dopisane w etapie 28 — rozpoznawane po poziomie H/V/U.

    Uwaga na klucze: nie każdy ma trzy człony (`bash-h-ifsciezka` ma, ale
    np. `dockerfile` nie), więc dzielenie `key.split("-")[1]` wysypywało test.
    """
    from localbench.tasks import get_tasks, level_letter
    return [t for d in ETAP28_DZIEDZINY for t in get_tasks(domains=[d])
            if level_letter(t.level) in ("H", "V", "U")
            and re.search(r"-(h|v|u)-", t.key)]


def test_etap28_partie_1_3b_belkot_nie_zalicza():
    """Bełkot, „nie wiem” i powtórzenie promptu nie mogą dać punktu."""
    from localbench.quality import _evaluate
    BELKOT = "lorem ipsum dolor sit amet consectetur adipiscing elit"
    zle = []
    for t in _etap28_zadania():
        for nazwa, txt in (("bełkot", BELKOT), ("nie wiem", "Nie wiem."), ("prompt", t.prompt)):
            sc, _ = _evaluate(t, txt)
            if sc >= 0.5:
                zle.append((t.key, nazwa, round(sc, 2)))
    assert not zle, zle[:12]

