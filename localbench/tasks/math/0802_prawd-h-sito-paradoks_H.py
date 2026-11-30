# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-h-sito-paradoks
# verifier_kind=rubric_judge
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
"""prawd-h-sito-paradoks — Prawdopodobieństwo: sito testów (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prawd-h-sito-paradoks', domain='prawdopodobienstwo', level=4, tags=["edge"],
             title='Prawdopodobieństwo: sito testów (H)',
             prompt='Dwa niezależne testy wykrywają defekt z prawdopodobieństwem 0,9 każdy. Jaka jest szansa, że defekt wykryje co najmniej jeden z nich i co to znaczy dla liczby testów?',
             max_tokens=900,
             evaluator=must_have([
                 ['0,99', '0.99', '99%'],
                 ['1 -', '1 −', '1-', 'dopełnien', 'dopelnien'],
                 ['0,1', '0.1', '0,01', '0.01'],
                 ['fałszyw', 'falszyw', 'false positive', 'alarm'],
             ]),
             solution='P(co najmniej jeden) = 1 − P(żaden). Pojedynczy test przegapia defekt z prawdopodobieństwem 0,1, więc dwa niezależne testy przegapiają go z 0,1 × 0,1 = 0,01. Stąd P(wykrycia przez co najmniej jeden) = 1 − 0,01 = 0,99, czyli 99%. To pokazuje, dlaczego DWA różne testy są dużo lepsze niż jeden powtórzony: przy trzech testach przegapienie spada do 0,001. Warunek jest jednak twardy — testy muszą być NIEZALEŻNE (badać inne źródło sygnału), bo powtórzenie tego samego testu na tej samej próbce powtarza ten sam błąd. Drugą stronę stanowi FAŁSZYWY ALARM: zwiększanie czułości podnosi liczbę wyników fałszywie dodatnich.',
             expect='1 − 0,1² = 0,99 (99%), ale tylko przy niezależnych testach; rośnie też ryzyko fałszywych alarmów.')
]


def fill() -> None:
    register(_T)
