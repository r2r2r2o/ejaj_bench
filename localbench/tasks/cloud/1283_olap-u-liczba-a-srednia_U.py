# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-u-liczba-a-srednia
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
"""olap-u-liczba-a-srednia — OLAP: średnia ze średnich (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='olap-u-liczba-a-srednia', domain='olap',
             level=6,
             tags=['statyczna'],
             title='OLAP: średnia ze średnich (U)',
             prompt='Raport liczy średnią wartość z gotowych średnich z dzielnic, a wynik różni się od średniej po wszystkich rekordach. Dlaczego i co trzeba zmienić w modelu?',
             max_tokens=1100,
             evaluator=must_have([
                 ['średnia ze średnich', 'srednia ze srednich'],
                 ['wag', 'mianownik', 'liczebnoś', 'liczebnos'],
                 ['sum', 'licznik', 'agregat addytywn'],
                 ['nie jest addytywn', 'nieaddytywn', 'addytywn'],
                 ['ta sama zasada', 'procent', 'wskaźnik'],
                 ['przechodzenie', 'spójne', 'spojne', 'w górę', 'w gore'],
             ]),
             solution='Średnia NIE JEST miarą ADDYTYWNĄ — nie da się jej poprawnie zsumować ani uśrednić z gotowych wartości, bo każda z nich ma inny MIANOWNIK. Policzona „średnia ze średnich” daje każdej dzielnicy tę samą wagę, niezależnie od LICZBY rekordów, i stąd różnica. Poprawnie: w modelu trzymać LICZNIK (SUMA) i MIANOWNIK (LICZBA), a średnią liczyć jako ich iloraz na każdym poziomie. Wtedy przechodzenie w górę i w dół jest spójne. Ta sama zasada dotyczy wskaźników i procentów. Zasada: jeśli miara nie jest addytywna, model musi przechowywać składniki, z których ją policzyć.', expect="""Średnia NIE JEST miarą ADDYTYWNĄ — z gotowych średnich jej zsumowanie ani uśrednienie nie daje poprawnej wartości, bo każda z nich ma inny MIANOWNIK. Policzona „średnia ze średnich” daje każdej dzielnicy tę samą wagę, niezależnie od LICZBY rekordów, i stąd różnica. Poprawnie: w modelu trzymać LICZNIK (SUMA) i MIANOWNIK (LICZBA), a średnią liczyć jako ich iloraz na każdym poziomie. Wtedy przechodzenie w górę i w dół jest spójne. Ta sama zasada dotyczy wskaźników i procentów. Zasada: jeśli miara nie jest addytywna, model musi przechowywać składniki, z których ją policzyć.""")
]


def fill() -> None:
    register(_T)
