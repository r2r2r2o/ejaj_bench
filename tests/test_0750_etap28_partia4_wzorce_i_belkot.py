"""test_0750_etap28_partia4_wzorce_i_belkot — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_partia4_wzorce_i_belkot():
    """Partia 4: wzorzec 1.00, a prompt/bełkot/„nie wiem” poniżej progu.

    Uwaga na kolejność: grupy w `must_have` muszą być FRAZAMI-KONKLUZJAMI.
    Gdy grupa zawierała słowo z promptu (np. `kostka`, `udział`), sam prompt
    dawał punkty — dlatego ten test sprawdza oba kierunki.
    """
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    BELKOT = "asdf qwer zxcv lorem ipsum dolor sit amet 1234"
    zle = []
    for d in ("csv", "hurtownia", "olap", "xml"):
        for t in get_tasks(domains=[d]):
            if "-h-" not in t.key and "-v-" not in t.key and "-u-" not in t.key:
                continue
            if not t.solution:
                continue
            sc, det = _evaluate(t, t.solution)
            if sc < 1.0:
                zle.append((t.key, "solution", round(sc, 2), det[:50]))
            for nazwa, txt in (("prompt", t.prompt), ("belkot", BELKOT), ("niewiem", "Nie wiem.")):
                sc2, _ = _evaluate(t, txt)
                if sc2 >= 0.5:
                    zle.append((t.key, nazwa, round(sc2, 2)))
    assert not zle, zle[:12]

