"""test_0836_poprawny_wniosek_w_innej_skladni_nie_jest_karany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_poprawny_wniosek_w_innej_skladni_nie_jest_karany():
    """`mat-u-dowod-nie-wprost`: „nie jest LICZBĄ wymierną" nie trafiało.

    Wzorzec „nie jest wymiern" nie występuje, gdy między słowami stoi rzeczownik:
    „pierwiastek z dwóch NIE JEST LICZBĄ WYMIERNĄ". Odpowiedź 20261112-123120
    napisała to dwa razy i dostawała 0,75 mimo poprawnego dowodu.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["mat-u-dowod-nie-wprost"]
    odpowiedz = (
        "Załóżmy nie wprost, że pierwiastek z dwóch jest liczbą wymierną p/q w postaci "
        "skróconej, gdzie p i q są względnie pierwsze. Po podniesieniu do kwadratu "
        "2q² = p², więc p jest parzyste (p = 2k), a stąd q też jest parzyste. "
        "Sprzeczność z założeniem. Zatem pierwiastek z dwóch nie jest liczbą wymierną."
    )
    ocena, _ = _evaluate(zad, odpowiedz)
    assert ocena == 1.0, f"poprawny dowód dostał {ocena:.2f}"

    # Druga strona: twierdzenie przeciwne musi dać zero.
    for sprzeczna in ("Pierwiastek z dwóch jest liczbą wymierną.",
                      "Nie wiem.", "To oczywiste."):
        o, _ = _evaluate(zad, sprzeczna)
        assert o == 0.0, f"odpowiedź przeciwna dostała {o:.2f}: {sprzeczna!r}"

