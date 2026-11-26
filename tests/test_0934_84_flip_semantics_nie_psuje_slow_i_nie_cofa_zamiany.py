"""test_0934_84_flip_semantics_nie_psuje_slow_i_nie_cofa_zamiany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_84_flip_semantics_nie_psuje_slow_i_nie_cofa_zamiany():
    """#84: próbka „odwrocony sens" z #75 nie odwracała sensu.

    Zmierzone: `str.replace("nie","tak")` zamieniało „wyszukiwanie" na
    „wyszukiwatak", a pary ("tak","nie") + ("nie","tak") wracały do punktu
    wyjścia. `llm-rag` dostawał więc 1.0 na próbce, która miała być błędna.
    """
    from tools.audit_answers import flip_semantics
    from localbench.tasks import get_task
    from tools.audit_answers import run_audit

    assert flip_semantics("wyszukiwanie i nie trafia") == "wyszukiwanie i tak trafia"
    assert "wyszukiwatak" not in flip_semantics("wyszukiwanie top-k")
    assert flip_semantics("Tak, można zawsze") == "Nie, nie można nigdy"
    assert flip_semantics("Nie można") == "Można"  # wielka litera zachowana
    assert "mniejsz" in flip_semantics("większe chunki")
    assert "niepoprawn" in flip_semantics("poprawne")
    # efekt końcowy: zadanie z oceny zewnętrznej jest czyste w audycie
    assert run_audit([get_task("llm-rag")])[0].problems == []

