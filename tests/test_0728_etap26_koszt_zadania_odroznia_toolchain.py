"""test_0728_etap26_koszt_zadania_odroznia_toolchain — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_koszt_zadania_odroznia_toolchain():
    """Waga kosztu musi odróżniać tanie odpowiedzi tekstowe od kompilacji/SQL."""
    from localbench.plan import task_cost
    from localbench.tasks import all_tasks

    reg = {t.key: t for t in all_tasks()}
    tekst = task_cost(reg["wiedza-stolice"])          # krótka odpowiedź
    c_kod = task_cost(reg["c-hello-args"])            # kompilacja + bieg
    sql = task_cost(reg["v-top-sql-topn-grup"])       # zapytanie + PGlite
    assert c_kod > tekst * 2, f"kompilacja ma być wyraźnie droższa ({c_kod} vs {tekst})"
    assert sql > tekst
    assert all(task_cost(t) > 0 for t in all_tasks())

