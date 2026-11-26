"""test_0761_wzorzec_cyfrowy_wymaga_granicy_liczby — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorzec_cyfrowy_wymaga_granicy_liczby():
    """„1” nie może trafiać w „123”, ale musi trafić w „1 szt.” i „to 4. Suma”.

    To regresja dwóch błędów naraz: (a) pierwotnego — jednocyfrowe wzorce łapały
    podnapisy liczb i odpowiedź „123” zbierała trzy grupy; (b) mojej pierwszej
    poprawki — lookahead blokował też kropkę końca zdania, więc „Poprawna
    odpowiedź to 4. Suma…” przestawała trafiać we wzorzec „4” i wzorzec zadania
    `mac-h-wyznacznik-sumy-nie-jest-suma` spadł z 1,00 do 0,80.
    """
    from localbench.static_eval import trafienie

    assert not trafienie("1", "123")
    assert not trafienie("2", "wynosi 2,5")
    assert not trafienie("1", "1,5")
    assert trafienie("1", "odpowiedź 1 szt.")
    assert trafienie("4", "poprawna odpowiedź to 4. suma macierzy")
    assert trafienie("2", "wynosi 2, 5 to inna liczba")
    assert trafienie("1", "wariant 1)")

