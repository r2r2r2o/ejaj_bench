# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-v-wez-ogrodowy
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""fiz-v-wez-ogrodowy — Fizyka: woda z węża i zwężenie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='fiz-v-wez-ogrodowy', domain='fizyka',
             level=5,
             tags=[],
             title='Fizyka: woda z węża i zwężenie (V)',
             prompt='Woda płynie wężem o stałym ciśnieniu; po zatkaniu wylotu częściowo strumień leci dalej, a woda w środku płynie szybciej. Jak to opisać i dlaczego ciśnienie w zwężeniu spada?',
             max_tokens=950,
             evaluator=must_have([
                 ['bernoulli', 'bernoulliego', 'równanie bernoulliego', 'rownanie bernoulliego'],
                 ['przekrój', 'przekroj', 'przekroju', 'mniejszy przekrój'],
                 ['rośnie', 'rosnie', 'wzrasta', 'większ', 'wieksz'],
             ]),
             solution='Zasada ciągłości: przy stałym przepływie iloczyn PRZEKROJU i prędkości jest stały, więc w ZWĘŻENIU prędkość ROŚNIE (im mniejszy przekrój, tym szybciej). Równanie BERNOULLIEGO mówi, że suma ciśnienia, energii kinetycznej i potencjalnej na jednostkę objętości jest stała — skoro prędkość wzrosła, ciśnienie w zwężeniu SPADA. To nie paradoks, tylko zamiana energii: ciśnienie wykonuje pracę nad przyspieszeniem płynu. Praktyczny skutek: w zwężeniu ciśnienie może spaść poniżej ciśnienia parowania i powstać kawitacja; dlatego przy pomiarze zwężkowym mierzy się różnicę ciśnień przed i w zwężeniu, a nie samo ciśnienie.',
             expect="""Zasada ciągłości: przy stałym przepływie iloczyn PRZEKROJU i prędkości jest stały, więc w ZWĘŻENIU prędkość ROŚNIE (im mniejszy przekrój, tym szybciej).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bernoulli, bernoulliego, równanie bernoulliego, rownanie bernoulliego.""")
]


def fill() -> None:
    register(_T)
