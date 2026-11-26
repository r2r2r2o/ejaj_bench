"""test_0762_zaden_wzorzec_nie_dostaje_punktu_za_smiec — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zaden_wzorzec_nie_dostaje_punktu_za_smiec():
    """Żadne zadanie nie może punktować za odpowiedź bez treści.

    Sprawdzamy CAŁY rejestr na dwóch rodzinach śmieci: cyfrach (które wcześniej
    punktowały dzięki dopasowaniu podnapisowemu) i kodzie `print(1)`. Wyjątkiem są
    zadania, których poprawna odpowiedź to JEDNA liczba — tam sama liczba jest
    odpowiedzią, a nie śmieciem (`rozum-ciag` → 42, `zagadka-falszywa-moneta` → 2).
    """
    smieci = ["qwerty", "asdf", "123", "111", "456", "99", "print(1)", "?x?"]
    zle = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue
        for s in smieci:
            # Zadanie niewykonalne bez toolchainu (INFRASTRUKTURA) nie jest
            # dowodem punktowania śmiecia — brak pomiaru, nie wynik > 0.
            try:
                ocena = _evaluate(t, s)[0]
            except Exception as exc:  # noqa: BLE001
                if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                    break
                raise
            if ocena > 0.0:
                zle.append((t.key, s, round(ocena, 2)))
    assert not zle, f"śmieci zbierają punkty ({len(zle)}): {zle[:12]}"

