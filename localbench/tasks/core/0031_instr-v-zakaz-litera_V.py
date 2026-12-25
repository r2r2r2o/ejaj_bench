# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-zakaz-litera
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
"""instr-v-zakaz-litera — Instrukcje: zakaz litery a sensowna treść (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-v-zakaz-litera", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: zakaz litery a sensowna treść (very hard)",
             prompt=(
                 "Polecenie: „Wyjaśnij w 2 zdaniach, czym jest fotosynteza. "
                 "W odpowiedzi nie może wystąpić litera »e« ani »a«.”\n"
                 "Przyjmij, że „ą” i „ę” to osobne litery, których zakaz nie obejmuje.\n"
                 "a) Czy to jest wykonalne bez utraty treści? Uzasadnij.\n"
                 "b) Jakie zagrożenie niesie taki warunek dla rzetelnego pomiaru?\n"
                 "c) Co powinien zrobić model, jeśli warunki się wykluczają?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["trudn", "ogranicz", "lipogram"],
                 ["sens", "treść", "tresc", "zniekształc", "znieksztalc"],
                 ["ryzyk", "ocen", "porówn", "porown"],
                 ["zgłosi", "zglos", "zapyta", "komunik"],
             ]),
             solution=(
                 'a) Jest bardzo trudne, ale wykonalne w formie lipogramu — trzeba '
                 'dobrać synonimy („rośliny wytw...”) i skrócić zdania; sens da się '
                 'zachować kosztem naturalności.\n'
                 'b) Ryzyko: kryterium staje się łamigłówką językową, więc ocena mierzy '
                 'sprawność w ograniczeniu, a nie wiedzę o fotosyntezie — porównywanie '
                 'takich odpowiedzi jest niejednoznaczne.\n'
                 'c) Jeśli warunków nie da się pogodzić, model powinien to ZGŁOSIĆ i '
                 'zaproponować kompromis, a nie po cichu łamać zakaz.'
             ),
             expect="""Wykonalne jako lipogram; ryzyko: mierzy łamigłówkę, nie wiedzę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: sens, treść, tresc, zniekształc, znieksztalc, zgłosi, zglos, zapyta, komunik.""")
]


def fill() -> None:
    register(_T)
