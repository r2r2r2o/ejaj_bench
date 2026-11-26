"""test_0903_wzorzec_liczba_dziesietna_nie_trafia_w_srodek_innej_liczby — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorzec_liczba_dziesietna_nie_trafia_w_srodek_innej_liczby():
    """Wada #55: granica cyfr działała TYLKO dla liczb całkowitych.

    `trafienie(wzorzec, body)` sprawdzało, czy wzorzec nie stoi w środku
    większej liczby wyłącznie wtedy, gdy `wzorzec.isdigit()`. Liczba dziesiętna
    była zwykłym podciągiem, więc:

        must_have(["1.1", "norweski"])("yaml 21.15 norweski")  ->  1.00
        trafienie("273.15", "1273.15")                        ->  True

    Odpowiedź z INNĄ liczbą zbierała pełny punkt — a to najprostszy sposób,
    w jaki model może „trafić” bez podania wyniku.

    Poprawka NIE MOŻE zepsuć list liczb: w polskich zadaniach „2,3,4,3” to lista,
    a „4,3” to jej końcówka — granica po przecinku musi więc zostać otwarta
    (inaczej referencja `instr-u-wieloetapowe` spadała z 1,0 do 0,8 — zmierzone).
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.static_eval import _norm, must_have, trafienie

    def _t(body: str, wzorzec: str) -> bool:
        return trafienie(wzorzec, _norm(body))

    # strona WADY: liczba dziesiętna w środku innej liczby
    assert _t("wynik 21.15", "1.1") is False
    assert _t("yaml 11.13", "1.1") is False
    assert _t("to jest 1273.15", "273.15") is False
    assert _t("vram 13.5 gb", "3.5") is False
    assert _t("wartosc 41.05", "1.0") is False

    # strona NAPRAWY: poprawna liczba dalej trafia
    assert _t("yaml 1.1", "1.1") is True
    assert _t("temperatura 273.15 K", "273.15") is True
    assert _t("vram 3.5 gb", "3.5") is True

    # listy liczb (przecinek = separator) muszą działać jak dotąd
    assert _t("wynik: 2,3,4,3.", "4,3") is True
    assert _t("wynik: 2,3,4,3.", "2,3,4,3") is True
    assert _t("3, 2, 4", "2,3,4,3") is False

    # cały evaluator: bełkot z przypadkową liczbą nie może dostać punktu
    ev = must_have(["1.1", "norweski"])
    assert ev("yaml 21.15 norweski")[0] < 0.999, ev("yaml 21.15 norweski")
    assert ev("yaml 1.1 norweski")[0] == 1.0

