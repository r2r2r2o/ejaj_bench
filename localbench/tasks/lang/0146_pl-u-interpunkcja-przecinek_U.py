# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-interpunkcja-przecinek
# verifier_kind=consistency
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
"""pl-u-interpunkcja-przecinek — Polski: przecinek przed „że”, „który”, „lub” (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-interpunkcja-przecinek", domain="polski", level=6, tags=["statyczna"],
             title="Polski: przecinek przed „że”, „który”, „lub” (ultra hard)",
             prompt=(
                 "Kiedy stawiamy przecinek przed „że”, a kiedy przed „lub”? Podaj reguły "
                 "z przykładami i wyjątki."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["zawsze", "zawsze stawiamy", "obowiązkow"],
                 ["zdanie podrzędn", "podrzedne", "podrzędne"],
                 ["lub", "albo", "czy"],
                 ["współrzędn", "wspolrzedn", "łączne", "laczne"],
                 ["nie stawiamy", "bez przecinka", "nie ma przecinka"],
                 ["wyjątek", "wyjatek", "jednak", "chyba że"],
             ]),
             solution='Przed „że” przecinek stawiamy ZAWSZE, gdy wprowadza ZDANIE PODRZĘDNE („Wiem, że przyjdziesz”) — jest to obowiązkowe. Przed „lub”/„albo”/„czy” przecinka zwykle NIE STAWIAMY, gdy łączy człony WSPÓŁRZĘDNE łączne („kawa lub herbata”). WYJĄTEK: przecinek przed „lub” pojawia się, gdy spójnik się powtarza, a przed „że” wtedy, gdy „że” nie wprowadza zdania podrzędnego. Dodatkowa trudność: „jednak” i „chyba że” zachowują się inaczej niż proste spójniki.',
             expect="Przed „że” zawsze (podrzędne); przed „lub” nie (łączne), chyba że powtórzone.")
]


def fill() -> None:
    register(_T)
