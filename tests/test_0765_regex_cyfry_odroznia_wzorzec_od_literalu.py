"""test_0765_regex_cyfry_odroznia_wzorzec_od_literalu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_regex_cyfry_odroznia_wzorzec_od_literalu():
    """Zadanie o regex wymaga WZORCA: „123” to liczba, nie regex, mimo że się kompiluje."""
    t = get_tasks(keys=["basic-regex-cyfry"])[0]
    assert _evaluate(t, t.solution)[0] == 1.0
    assert _evaluate(t, "123")[0] == 0.0
    # Wzorzec musi ODRZUCAĆ „12a”, więc bez kotwic nie wystarcza — i tak ma być.
    assert _evaluate(t, "[0-9]+")[0] == 0.0
    assert _evaluate(t, "^[0-9]+$")[0] == 1.0

