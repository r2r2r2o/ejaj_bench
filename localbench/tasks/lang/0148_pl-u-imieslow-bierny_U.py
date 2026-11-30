# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-imieslow-bierny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-u-imieslow-bierny — Polski: imiesłów bierny a strona bierna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pl-u-imieslow-bierny', domain='polski',
             level=6,
             tags=[],
             title='Polski: imiesłów bierny a strona bierna (U)',
             prompt='W zdaniach „Drzwi zostały zamknięte” i „Zamknięte drzwi skrzypiały” ten sam wyraz pełni różne funkcje. Wyjaśnij różnicę i podaj, jak to sprawdzić.',
             max_tokens=1100,
             evaluator=must_have([
                 ['imiesłów', 'imieslow'],
                 ['orzeczen', 'orzeczeni', 'czasownik', 'form czasownik'],
                 ['przydawk', 'określa rzeczownik', 'okresla rzeczownik'],
                 ['zostały', 'zostaly', 'zostać', 'zostac', 'być', 'byc'],
             ]),
             solution='W pierwszym zdaniu „zamknięte” jest częścią ORZECZENIA (strona bierna z czasownikiem posiłkowym „zostały”), więc mówi o czynności wykonanej nad podmiotem. W drugim „zamknięte” jest PRZYDWĄKĄ — określa rzeczownik „drzwi”, opisując ich stan, a orzeczeniem jest „skrzypiały”. Formalnie to ten sam IMIESŁÓW BIERNY, ale funkcja zależy od tego, czy towarzyszy mu forma czasownika posiłkowego i czy wyrażenie tworzy orzeczenie. Sprawdzenie: usuń wyraz z zdania — jeśli zdanie traci orzeczenie i się rozpada, był to orzeczeniowy składnik strony biernej; jeśli zdanie nadal ma orzeczenie („skrzypiały”), to przydawka. Druga próba: postaw pytanie „co zrobiono?” (orzeczenie) versus „jakie drzwi?” (przydawka).', expect="""W pierwszym zdaniu „zamknięte” jest częścią ORZECZENIA (strona bierna z czasownikiem posiłkowym „zostały”), więc mówi o czynności wykonanej nad podmiotem. W drugim „zamknięte” jest PRZYDWĄKĄ — określa rzeczownik „drzwi”, opisując ich stan, a orzeczeniem jest „skrzypiały”. Formalnie to ten sam IMIESŁÓW BIERNY, ale funkcja zależy od tego, czy towarzyszy mu forma czasownika posiłkowego i czy wyrażenie tworzy orzeczenie. Sprawdzenie: usuń wyraz z zdania — jeśli zdanie traci orzeczenie i się rozpada, był to orzeczeniowy składnik strony biernej; jeśli zdanie nadal ma orzeczenie („skrzypiały”), to przydawka. Druga próba: postaw pytanie „co zrobiono?” (orzeczenie) versus „jakie drzwi?” (przydawka).""")
]


def fill() -> None:
    register(_T)
