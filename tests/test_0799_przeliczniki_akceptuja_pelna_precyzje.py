"""test_0799_przeliczniki_akceptuja_pelna_precyzje — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_przeliczniki_akceptuja_pelna_precyzje():
    r"""„735,498 W” to poprawna odpowiedź, nie „brak: 735”.

    Regresja z przebiegu 20261112-045256 (`bielik-4.5b`): `wiedza-h-przeliczniki`
    oczekuje 1 KM w watach, a lista wariantów miała tylko `735`, `736`, `735,5`.
    Model odpowiedział „735,498 W” — poprawnie i dokładniej — a ewaluator zgłosił
    „brak: 735” i zbijał ocenę 1.00 → 0.75. To był **fałszywy punkt**.

    Nie naprawiono tego w `trafienie()`, bo jego granica `(?![.,]\d)` chroni
    przed łapaniem cyfr w środku liczby: bez niej wzorzec „2” pasowałby do „25”,
    a „1” do „123”. Poprawka jest lokalna — warianty w zadaniu zawierają pełne
    wartości.
    """
    from localbench.static_eval import trafienie
    from localbench.tasks import get_tasks

    # ochrona w `trafienie` musi zostać nienaruszona
    assert trafienie("2", "wynik 25") is False
    assert trafienie("1", "123") is False
    assert trafienie("80", "wynik 805") is False

    zadanie = next(t for t in get_tasks() if t.key == "wiedza-h-przeliczniki")
    odpowiedz = (
        "(a) 1 KM = **735,498 W (watów)**. "
        "(b) 1 KiB = **1024 B** — to potęga dwójki (binarnie 2^10), a nie 1000. "
        "(c) 0 K = **-273,15°C**."
    )
    wynik, detal = zadanie.evaluator(odpowiedz)
    assert wynik == 1.0, f"poprawna odpowiedź dostała {wynik}: {detal}"

    # zaokrąglona wersja też musi przechodzić
    assert zadanie.evaluator("(a) 735,5 W (b) 1024 B, binarnie 2^10, nie 1000 (c) -273,15°C")[0] == 1.0
    # a zwykła pomyłka w mocy — nie
    assert zadanie.evaluator("(a) 745 W (b) 1024 B, binarnie 2^10, nie 1000 (c) -273,15°C")[0] < 1.0

