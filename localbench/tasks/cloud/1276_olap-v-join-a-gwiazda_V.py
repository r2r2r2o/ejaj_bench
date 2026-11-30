# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-v-join-a-gwiazda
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""olap-v-join-a-gwiazda — OLAP: złączenie dwóch tabel faktów (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='olap-v-join-a-gwiazda', domain='olap',
             level=5,
             tags=['statyczna'],
             title='OLAP: złączenie dwóch tabel faktów (V)',
             prompt='Raport łączy dwie tabele faktów po wspólnym wymiarze i liczby się zawyżają. Sumy są większe niż w raportach pojedynczych. Co się dzieje i jak to policzyć poprawnie?',
             max_tokens=950,
             evaluator=must_have([
                 ['fan-out', 'rozmnoż', 'rozmnozen', 'kartezjańsk', 'kartezjansk', 'iloczyn'],
                 ['ziarnistośc', 'ziarnistos', 'poziom szczegół', 'poziom szczegol'],
                 ['agregacj', 'przed złączeniem', 'przed zlaczeniem', 'osobno'],
                 ['wspóln', 'wspoln', 'wspólny wymiar', 'wspolny wymiar'],
                 ['miary', 'osobnych zapytaniach', 'osobne zapytanie'],
             ]),
             solution='Złączenie dwóch tabel faktów po WSPÓLNYM wymiarze daje efekt FAN-OUT: każdy wiersz jednej tabeli łączy się z wieloma wierszami drugiej, więc liczby są ROZMNOŻONE (w skrajnym przypadku to ILOCZYN kartezjański grup). Sumy rosną, choć dane są poprawne. Naprawa: AGREGACJA PRZED ZŁĄCZENIEM — zsumować każdą tabelę osobno do wspólnego ZIARNISTOŚCI i dopiero potem połączyć wyniki. Wtedy każda liczba jest liczona raz. Druga droga: policzyć miary w osobnych zapytaniach i połączyć na poziomie raportu. Zasada: nigdy nie łączyć dwóch tabel faktów bez wcześniejszej agregacji do tego samego POZIOMU SZCZEGÓŁOWOŚCI.',
             expect="""Złączenie dwóch tabel faktów po WSPÓLNYM wymiarze daje efekt FAN-OUT: każdy wiersz jednej tabeli łączy się z wieloma wierszami drugiej, więc liczby są ROZMNOŻONE (w skrajnym przypadku to ILOCZYN kartezjański grup).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ziarnistośc, ziarnistos, poziom szczegół, poziom szczegol, agregacj, przed złączeniem, przed zlaczeniem, osobno, miary, osobnych zapytaniach, osobne zapytanie.""")
]


def fill() -> None:
    register(_T)
