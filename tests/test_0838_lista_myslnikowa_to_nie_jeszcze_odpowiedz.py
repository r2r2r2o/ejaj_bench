"""test_0838_lista_myslnikowa_to_nie_jeszcze_odpowiedz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_lista_myslnikowa_to_nie_jeszcze_odpowiedz():
    """`yaml-podstawy`: grupa `["-"]` dawała 0,50 za SAMO wypunktowanie.

    Zmierzone: odpowiedź „Nie mam pewności, ale spróbuję: - to zależy - nie wiem
    - trudno powiedzieć" dostawała pół punktu, bo myślnik stoi w każdym
    wypunktowaniu — a pytanie jest o typy w YAML i o listę TRZYELEMENTOWĄ.
    Myślnika usunąć nie można (to składnia YAML), więc tasks prosi o konkretny
    format (TYP: / LISTA:), a bramka liczy POZYCJE listy.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["yaml-podstawy"]

    # Odpowiedź bez treści, ale z trzema myślnikami — nie może dać punktów.
    for smiec in ("Nie mam pewności, ale spróbuję:\n- to zależy\n- nie wiem\n- trudno powiedzieć",
                  "Nie wiem.",
                  "- a\n- b\n- c",
                  "TYP: liczba\nLISTA: - a"):
        ocena, _ = _evaluate(zad, smiec)
        assert ocena < 2 / 3, f"śmieć dostał {ocena:.2f}: {smiec!r}"

    # Poprawne odpowiedzi w OBU formatach listy YAML dostają komplet.
    for poprawna in ("TYP: 123 to liczba (int), a \"123\" to napis (str).\nLISTA:\n- a\n- b\n- c",
                     "TYP: `123` jest liczbą całkowitą, `\"123\"` napisem.\nLISTA: [jabłko, gruszka, śliwka]"):
        ocena, det = _evaluate(zad, poprawna)
        assert ocena == 1.0, f"poprawna odpowiedź dostała {ocena:.2f} ({det})"

    assert _evaluate(zad, zad.solution)[0] == 1.0
    # Prompt nie może sam dawać punktów (synonim przepisany z pytania).
    assert _evaluate(zad, zad.prompt)[0] < 2 / 3

