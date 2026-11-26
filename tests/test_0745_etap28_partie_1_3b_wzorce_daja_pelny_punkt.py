"""test_0745_etap28_partie_1_3b_wzorce_daja_pelny_punkt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_etap28_partie_1_3b_wzorce_daja_pelny_punkt():
    """Każde zadanie H/V/U z etapu 28 musi mieć `solution` oceniane na 1.00.

    Bez tego testu partia 3b nie miała żadnego zabezpieczenia: regresja escapowania
    `\n` potrafiła cicho wyzerować wzorzec (np. kod C z prawdziwą nową linią
    w napisie `printf`), a walidator z progiem 0.8 tego nie pokazywał.
    """
    from localbench.quality import _evaluate
    zle = []
    for t in _etap28_zadania():
        if not t.solution:
            zle.append((t.key, "brak solution"))
            continue
        sc, det = _evaluate(t, t.solution)
        if sc < 1.0:
            zle.append((t.key, round(sc, 2), det[:70]))
    assert not zle, zle[:12]

