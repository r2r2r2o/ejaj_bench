# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-u-rozklad-sumy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-u-rozklad-sumy — Probabilistyka: rozkład sumy zamiast iloczynu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prob-u-rozklad-sumy', domain='probabilistyka',
             level=6,
             tags=[],
             title='Probabilistyka: rozkład sumy zamiast iloczynu (U)',
             prompt='Zmienna jest sumą stu niezależnych składowych o rozkładzie jednostajnym. Ktoś mnoży prawdopodobieństwa składowych, żeby dostać prawdopodobieństwo sumy. Co jest źle i jakie jest poprawne podejście?',
             max_tokens=1100,
             evaluator=must_have([
                 ['sum', 'sumy'],
                 ['spójnikiem', 'spojnikiem', 'wszystkie naraz', 'różne konstrukcje', 'rozne konstrukcje'],
                 ['splot', 'konwolucj', 'normalnego', 'normaln'],
                 ['wariancji', 'wariancja', 'średnią', 'srednia'],
             ]),
             solution='Iloczyn prawdopodobieństw opisuje zdarzenia połączone spójnikiem „i” (wszystkie naraz), a suma to zdarzenie „albo” — to różne konstrukcje, więc MNOŻENIE prawdopodobieństw składowych dla SUMY jest błędem. Poprawne podejście: wyznaczyć ROZKŁAD SUMY — przez SPLOT (konwolucję) rozkładów składowych albo, przy wielu niezależnych składowych, skorzystać z twierdzenia GRANICZNEGO: suma dąży do rozkładu NORMALNEGO, więc wystarczy znać średnią i wariancję (te dla sumy niezależnych zmiennych się dodają). Dla stu składowych APROKSYMACJA normalna jest zwykle bardzo dobra, a dokładny rozkład wylicza się splotem. Zasada: pytanie „suma” wymaga rozkładu sumy, a nie iloczynu prawdopodobieństw.')
]


def fill() -> None:
    register(_T)
