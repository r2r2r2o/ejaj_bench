# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-u-obrazenia-wolumenowe
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""hurtownia-u-obrazenia-wolumenowe — Hurtownia: snapshot stanu magazynu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-obrazenia-wolumenowe", domain="hurtownia", level=6, tags=["statyczna"],
             title="Hurtownia: snapshot stanu magazynu (ultra hard)",
             prompt=(
                 "Potrzebujesz raportu stanu magazynu na koniec każdego dnia oraz możliwości "
                 "policzenia średniego stanu w miesiącu. Opisz model, ziarno i pułapki sumowania."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['snapshot', 'migawk', 'okresow', 'okresowy', 'periodic'],
                 ['jeden wiersz', 'jedna migawka', 'jedną migawkę', 'jedna migawka na dobę'],
                 ['semi-addytywn', 'semi addytywn', 'semi-addytywn', 'semialdd', 'niesumowaln'],
                 ['sumować po produktach', 'sumowac po produktach', 'po produktach'],
                 ['avg', 'uśredniamy', 'usredniamy', 'średnia ze stanów', 'srednia ze stanow'],
                 ['ostatni dzień', 'ostatnim dniu', 'koniec okresu', 'koniec miesiaca', 'koniec miesiąca'],
             ]),
             solution=(
                 "To snapshot okresowy (periodic snapshot) ze stanem na koniec dnia; ziarno = "
                 "dzień × produkt × magazyn, jedna migawka na dobę. Miara stanu jest "
                 "semi-addytywna: NIE WOLNO sumować jej po dniach (wyszłaby bzdura), wolno "
                 "sumować po produktach w jednym dniu. Średni stan w miesiącu liczy się jako "
                 "średnia ze stanów dziennych (AVG), a stan „na koniec miesiąca” bierze "
                 "OSTATNI dzień okresu, nie sumę."
             ),
             expect="""Snapshot dzienny, miara semi-addytywna; AVG po dniach, koniec okresu = ostatni dzień.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden wiersz, jedna migawka, jedną migawkę, jedna migawka na dobę, sumować po produktach, sumowac po produktach, po produktach.""")
]


def fill() -> None:
    register(_T)
