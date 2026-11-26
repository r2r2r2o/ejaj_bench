"""test_0913_podsumowanie_nie_udaje_ze_nie_oceniono_zerem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_podsumowanie_nie_udaje_ze_nie_oceniono_zerem():
    """Wada #66: 1786 zadań pominiętych przez środowisko wyglądało jak „-”.

    `pct` liczy się tylko z ocenionych zadań, więc przy `max == 0` podsumowanie
    pokazywało „-” — bez informacji, że model **nie został oceniony wcale**.
    Użytkownik widział jedno zadanie, jeden błąd i pustą kolumnę jakości.

    Kolumna ma teraz mówić, CZEGO brakuje: pominięcia środowiska, braku
    odpowiedzi, czy naprawdę braku danych.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.report import _jakosc_komorka, console_summary

    assert _jakosc_komorka({"pct": 0.0, "max": 0.0, "infra_skips": 1786}) == "n/d (1786 pominięte)"
    assert _jakosc_komorka({"pct": 0.0, "max": 0.0, "model_errors": 42}) == "n/d (42 bez odpowiedzi)"
    assert _jakosc_komorka({"pct": None, "max": None}) == "-"

    # strona NAPRAWY: prawdziwe wyniki liczą się normalnie, także 0%
    assert _jakosc_komorka({"pct": 63.5, "max": 1786.0}) == "63.50%"
    assert _jakosc_komorka({"pct": 0.0, "max": 1786.0}) == "0.00%"

    tresc = console_summary({"meta": {}, "models": [
        {"name": "m", "quality": {"pct": 0.0, "max": 0.0, "infra_skips": 1786}}]})
    assert "1786 pominięte" in tresc, tresc

