"""test_0828_wzmianka_o_przelaczniku_nie_zast_puje_rozwiazania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzmianka_o_przelaczniku_nie_zastępuje_rozwiazania():
    """`-a` wspomniane w opisie problemu to nie to samo, co zalecenie jego wyłączenia."""
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["narzedzia-h-ssh-agent-forward"]
    # odpowiedź, która tylko NAZYWA flagę i nie proponuje ograniczenia
    tylko_nazwa = ("Przez `ssh -a` na serwerze pośrednim widać twoje klucze agenta. "
                   "To zagrożenie bezpieczeństwa, bo agenta można użyć dalej.")
    ocena, powod = zad.evaluator(tylko_nazwa, "")
    grupy = len(zad.evaluator.requires)
    # próg zaliczenia to 2/3 — odpowiedź BEZ rozwiązania musi zostać poniżej
    assert ocena < 2 / 3, (
        f"odpowiedź bez rozwiązania dostała {ocena} przy {grupy} grupach: {powod[:60]}")
    # a pełne rozwiązanie z wyłączeniem przekazywania — musi dać 1.0
    assert zad.evaluator(zad.solution or zad.expect or "", "")[0] == 1.0

