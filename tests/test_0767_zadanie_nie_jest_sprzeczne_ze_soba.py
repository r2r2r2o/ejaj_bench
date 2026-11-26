"""test_0767_zadanie_nie_jest_sprzeczne_ze_soba — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
from localbench.util import normalize
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zadanie_nie_jest_sprzeczne_ze_soba():
    """Prompt, rozwiązanie i grupy muszą mówić to samo.

    `rozum-u-relacja-nieprzechodnia` miało kiedyś sprzeczność: prompt pytał „dlaczego
    wniosek NIE wynika”, rozwiązanie twierdziło, że porządek jest JEDYNY, a grupy
    wymagały jednocześnie „nie da się” i „c > b > a” — uczciwa odpowiedź nie mogła
    dostać 1,00. Teraz zadanie ma jedno spójne rozwiązanie i grupy je opisujące.
    """
    t = get_tasks(keys=["rozum-u-relacja-nieprzechodnia"])[0]
    assert _evaluate(t, t.solution)[0] == 1.0
    assert _evaluate(t, t.prompt)[0] < 0.5
    wym = t.evaluator.requires
    for grupa in wym:
        assert any(normalize(a) in normalize(t.solution) for a in grupa), grupa

