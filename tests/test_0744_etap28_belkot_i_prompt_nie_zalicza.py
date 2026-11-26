"""test_0744_etap28_belkot_i_prompt_nie_zalicza — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_belkot_i_prompt_nie_zalicza():
    """Bełkot, „nie wiem” i POWTÓRZENIE PROMPTU muszą dać mniej niż próg.
    Powtórzenie promptu to realne ryzyko: gdyby ocena wymagała tylko terminów
    z treści pytania, model mógłby przepisać pytanie i dostać punkt."""
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    BELKOT = ("lorem ipsum dolor sit amet consectetur adipiscing elit "
              "sed do eiusmod tempor incididunt ut labore")
    zle = []
    for d in ("csv", "hurtownia", "olap", "xml"):
        for t in get_tasks(domains=[d]):
            if t.key.split("-")[1] not in "hvu":
                continue
            for nazwa, txt in (("bełkot", BELKOT), ("nie wiem", "Nie wiem."),
                               ("prompt", t.prompt)):
                sc, _ = _evaluate(t, txt)
                if sc >= 0.5:
                    zle.append((t.key, nazwa, sc))
    assert not zle, zle

