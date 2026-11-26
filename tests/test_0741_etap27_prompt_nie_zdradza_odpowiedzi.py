"""test_0741_etap27_prompt_nie_zdradza_odpowiedzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


def test_etap27_prompt_nie_zdradza_odpowiedzi():
    """Gdyby prompt zawierał słowo „błąd”/„niemożliwe”, model odpowiada
    poprawnie, bo czyta podpowiedź — zadanie niczego by nie mierzyło."""
    podejrzane = []
    for t in _adv():
        p = t.prompt.lower()
        for slowo in ("to błąd", "niemożliwe", "jest sprzeczne", "bez sensu", "paradoks"):
            if slowo in p:
                podejrzane.append((t.key, slowo))
    assert not podejrzane, podejrzane

