"""test_0627_logo_interpreter_geometria — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_logo_interpreter_geometria():
    """Mini-interpreter Logo: kwadrat się domyka, zły kąt nie, penup tworzy przerwy."""
    from localbench.logo import discontinuities, path_closed, run_logo

    kwadrat = run_logo("repeat 4 [ fd 100 rt 90 ]")
    assert kwadrat["ok"] and len(kwadrat["segments"]) == 4 and path_closed(kwadrat)
    assert all(abs(v - 100) < 1e-9 for v in kwadrat["lengths"])

    zly = run_logo("repeat 4 [ fd 100 rt 45 ]")
    assert zly["ok"] and not path_closed(zly)

    kreski = run_logo("repeat 4 [ pu fd 50 pd fd 10 pu fd 40 rt 90 ]")
    assert kreski["ok"] and discontinuities(kreski) == 3

    proc = run_logo("to sq :n\n repeat 4 [ fd :n rt 90 ]\nend\nsq 50")
    assert proc["ok"] and path_closed(proc) and abs(proc["lengths"][0] - 50) < 1e-9

    assert not run_logo("fd")["ok"]          # brak argumentu
    assert not run_logo("nieznane 5")["ok"]  # nieznane polecenie

