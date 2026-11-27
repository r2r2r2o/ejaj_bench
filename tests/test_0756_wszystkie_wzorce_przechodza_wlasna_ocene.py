"""test_0756_wszystkie_wzorce_przechodza_wlasna_ocene — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wszystkie_wzorce_przechodza_wlasna_ocene():
    """Każdy dopisany wzorzec musi dawać pełny punkt u siebie.

    `_internal/uzupelnienia.py` dopina odpowiedzi referencyjne 422 zadaniom, które miały
    tylko `expect`. Literówka albo zły wariant w którymkolwiek z nich oznacza, że
    zadanie jest nierozwiązywalne — model nie ma jak trafić, a raport pokaże 0.
    """
    from localbench.quality import _evaluate
    from localbench.tasks._internal.uzupelnienia import UZUPELNIENIA

    assert len(UZUPELNIENIA) >= 400, f"zbyt mało wzorców: {len(UZUPELNIENIA)}"
    mapa = {t.key: t for t in TASKS}
    brak = sorted(set(UZUPELNIENIA) - set(mapa))
    assert not brak, f"wzorce dla nieistniejących zadań: {brak[:10]}"

    zle = []
    for key in UZUPELNIENIA:
        t = mapa[key]
        ocena, opis = _evaluate(t, t.solution)
        if ocena < 1.0:
            zle.append((key, round(ocena, 2), opis[:60]))
    assert not zle, f"wzorzec nie przechodzi własnej oceny ({len(zle)}): {zle[:10]}"

