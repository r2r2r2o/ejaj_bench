"""test_0931_80_manifest_widzi_zmiane_oceny_relacyjnej — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_80_manifest_widzi_zmiane_oceny_relacyjnej():
    """#80: zmiana ewaluatora `wiedza-daty` NIE zmieniała rubric_hash.

    Bez próbki „zła kolejność" stary i nowy ewaluator dawały identyczne wyniki
    na wszystkich próbkach (0.0 / 1.0), więc manifest twierdził, że zestaw jest
    ten sam. Teraz RUBRIC musi się różnić.
    """
    from localbench.tasks import any_group, get_task
    from localbench.tasks_version import _probki_dla, sygnatura_zadania

    t = get_task("wiedza-daty")
    probki = _probki_dla(t)
    assert "rel_zla_kolejnosc" in probki
    assert probki["rel_zla_kolejnosc"] == "1969 / 1989 / 2004"

    stary = any_group([["2004"], ["1989"], ["1969"]])
    assert stary(probki["rel_zla_kolejnosc"], "")[0] == 1.0, "stary ewaluator musi przepuszczać"
    a = sygnatura_zadania(t, lambda txt, _r="": t.evaluator(txt, ""))["rubric"]
    b = sygnatura_zadania(t, lambda txt, _r="": stary(txt, ""))["rubric"]
    assert a != b, "RUBRIC musi rozróżniać ocenę relacyjną od obecności słów"

    t2 = get_task("wiedza-stolice")
    assert "rel_zamiana_par" in _probki_dla(t2)
    # Zaprzeczenie z audytu też musi „zapracować" na RUBRIC: bez tej próbki
    # rozszerzenie listy słów o „nieprawda" było dla manifestu niewidoczne.
    assert "rel_odwrocony_sens" in probki
    assert t.evaluator(probki["rel_odwrocony_sens"], "")[0] == 0.0
    assert stary(probki["rel_odwrocony_sens"], "")[0] == 1.0

