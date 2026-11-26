"""test_0740_etap27_kazde_zadanie_ma_wymagane_konkrety — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


def test_etap27_kazde_zadanie_ma_wymagane_konkrety():
    """Każde zadanie musi wymagać treści merytorycznej, nie tylko
    słów odmowy — inaczej „nie da się” wystarcza."""
    bez = []
    for t in _adv():
        if t.key == 'adv-h-srednia-z-niczego':
            # Ten grader wymaga statusu dla każdej miary zamiast grup słów.
            assert _evaluate(t, t.solution)[0] == 1.0
            assert _evaluate(t, 'Średnia: nieokreślona\nOdchylenie: 0')[0] == 0.5
            continue
        import inspect
        inner = inspect.unwrap(t.evaluator)
        clo = [c.cell_contents for c in (inner.__closure__ or [])]
        musi = next((c for c in clo if isinstance(c, list)), None)
        if not musi:
            bez.append(t.key)
    assert not bez, f"bez wymogów: {bez}"

