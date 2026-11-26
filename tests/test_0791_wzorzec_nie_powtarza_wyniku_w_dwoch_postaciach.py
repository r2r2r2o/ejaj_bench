"""test_0791_wzorzec_nie_powtarza_wyniku_w_dwoch_postaciach — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorzec_nie_powtarza_wyniku_w_dwoch_postaciach():
    """Wzorzec z tą samą liczbą dwa razy maskuje podmianę wyniku.

    Regresja z audytu 20261111-214702 (`mat-procent-skladany-lata`): `solution`
    brzmiał „Kwota: 11 576 zł (10000·1,05³ = 11576,25)”, czyli wynik występował
    dwa razy — raz z separatorem tysięcy, raz z częścią dziesiętną. Audyt
    podmieniał ten drugi na 999 i ocena zostawała 1.00, bo etykieta nadal miała
    poprawną kwotę. Audyt nie potrafił więc odróżnić odpowiedzi poprawnej od
    zepsutej, a katalog wyglądał na czysty przy realnej dziurze.
    """
    import re

    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "mat-procent-skladany-lata")
    wzorzec = zadanie.solution or zadanie.expect
    assert zadanie.evaluator(wzorzec)[0] == 1.0

    # podstawienie wyniku MUSI zbić ocenę do zera — inaczej audyt jest bez zębów
    zepsuty = re.sub(r"(?<![\w.])11576(?![\w])", "999", wzorzec, count=1)
    assert zepsuty != wzorzec
    assert zadanie.evaluator(zepsuty)[0] == 0.0, "podmiana wyniku nie zbiła oceny"

    # oba zapisy liczby nadal akceptowane (z separatorem i bez)
    assert zadanie.evaluator("Kwota: 11 576 zł")[0] == 1.0
    assert zadanie.evaluator("Kwota: 11576 zł")[0] == 1.0
    assert zadanie.evaluator("Kwota: 12000 zł")[0] == 0.0

