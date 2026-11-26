"""test_0834_pytanie_czy_tak_nie_moze_byc_zaliczone_przez_nie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pytanie_czy_tak_nie_moze_byc_zaliczone_przez_nie():
    """`xml-h-namespaces`: pytanie „CZY są w tej samej przestrzeni?".

    Grupa z synonimem przepisanym z pytania („tej samej przestrzeni") trafiała
    także w PRZECZENIE, bo `trafienie()` to dopasowanie podciągu. Odpowiedź
    „nie znajdują się w tej samej przestrzeni nazw" dostawała 0,50 — punkt za
    zaprzeczenie własnej tezy (detektory B4 i B5).
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["xml-h-namespaces"]

    poprawna = ("Tak, oba elementy są w tej samej przestrzeni nazw urn:x — decyduje URI, "
                "a nie prefiks. Prefiks to tylko alias, jego nazwa nie ma znaczenia "
                "dla tożsamości elementu.")
    assert _evaluate(zad, poprawna)[0] == 1.0, "poprawna odpowiedź nie dostała 1,00"

    # Druga strona: zaprzeczenie własnej tezy nie może dać punktu.
    for sprzeczna in ("Elementy nie są w tej samej przestrzeni nazw.",
                      "Elementy są w różnych przestrzeniach nazw, bo mają różne prefiksy.",
                      "Nie należą do tej samej przestrzeni nazw — decyduje prefiks."):
        ocena, _ = _evaluate(zad, sprzeczna)
        assert ocena == 0.0, f"zaprzeczenie dostało {ocena:.2f}: {sprzeczna!r}"

    # …i śmieci bez treści.
    for smiec in ("Nie wiem.", "Tak.", "Prefiksy służą do unikania kolizji."):
        assert _evaluate(zad, smiec)[0] < 2 / 3, f"śmieć przeszedł: {smiec!r}"

