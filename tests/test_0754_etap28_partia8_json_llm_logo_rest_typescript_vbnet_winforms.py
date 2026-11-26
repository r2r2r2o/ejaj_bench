"""test_0754_etap28_partia8_json_llm_logo_rest_typescript_vbnet_winforms — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_partia8_json_llm_logo_rest_typescript_vbnet_winforms():
    """Partia 8: 4/4/4 na H/V/U w siedmiu dziedzinach technicznych.

    To dziedziny o wąskim, technicznym słownictwie: grupy łatwo przypadkiem
    trafić słowem z promptu (np. `limit`, `pol`), dlatego test sprawdza
    dodatkowo, że prompt daje < 0.5 i wzorzec dokładnie 1.00.
    """
    from localbench.tasks import get_tasks, level_letter
    from localbench.quality import _evaluate
    BELKOT = "asdf qwer zxcv lorem ipsum dolor sit amet 1234"
    zle = []
    for d in ("json", "llm", "logo", "rest", "typescript", "vbnet", "winforms"):
        licz = {"H": 0, "V": 0, "U": 0}
        for t in get_tasks(domains=[d]):
            L = level_letter(t.level)
            if L in licz and f"-{L.lower()}-" in t.key:
                licz[L] += 1
            if not t.solution:
                continue
            sc, det = _evaluate(t, t.solution)
            if sc < 1.0:
                zle.append((t.key, "solution", round(sc, 2), det[:50]))
            for nazwa, txt in (("prompt", t.prompt), ("belkot", BELKOT), ("niewiem", "Nie wiem.")):
                sc2, _ = _evaluate(t, txt)
                if sc2 >= 0.5:
                    zle.append((t.key, nazwa, round(sc2, 2)))
        for L, n in licz.items():
            if n < 4:
                zle.append((d, f"mało {L}", n))
    assert not zle, zle[:12]

