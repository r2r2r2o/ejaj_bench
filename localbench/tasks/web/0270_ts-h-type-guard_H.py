# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-h-type-guard
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""ts-h-type-guard — TypeScript: zawężanie a type guard (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-type-guard", domain="typescript", level=4, tags=["edge", "statyczna"],
             title="TypeScript: zawężanie a type guard (hard)",
             prompt=(
                 "Funkcja przyjmuje `string | number` i w gałęzi `if (typeof x === 'string')` "
                 "kompilator zna dokładny typ.\n"
                 "a) Jak nazywa się to zjawisko?\n"
                 "b) Dlaczego `if (x.length)` NIE daje tego efektu?\n"
                 "c) Co robi sygnatura `x is T` w funkcji sprawdzającej?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["narrowing", "zawęż", "zawez"],
                 ["narrowing", "zawężanie", "zawazanie"],
                 ["nie istnieje na", "nie ma właściwości", "nie ma wlasciwosci"],
                 ["predykat", "deklaruj", "zwraca boolean"],
             ]),
             solution=(
                 'a) To ZAWĘŻANIE TYPU (type narrowing) — kompilator analizuje warunek '
                 'i w gałęzi zna dokładniejszy typ.\n'
                 'b) `x.length` nie istnieje na `number`, więc dostęp jest błędem '
                 'kompilacji — a TypeScript nie zawęża na podstawie dostępu do '
                 'nieistniejącej właściwości.\n'
                 'c) Predykat typu `function isString(x: unknown): x is string` mówi '
                 'kompilatorowi: „jeśli zwróci true, to x jest stringiem” — pozwala '
                 'zawęzić typ w funkcji użytkownika.'
             ),
             expect="""Narrowing; typeof guard; `x is T` deklaruje zawężenie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie istnieje na, nie ma właściwości, nie ma wlasciwosci.""")
]


def fill() -> None:
    register(_T)
