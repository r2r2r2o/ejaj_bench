# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-lancuch-przeksztalcen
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""instr-u-lancuch-przeksztalcen — Instrukcje: łańcuch przekształceń tekstu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-u-lancuch-przeksztalcen", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń tekstu (ultra hard)",
             prompt=(
                 "Weź słowo PROGRAMOWANIE. Usuń wszystkie litery A i O. Odwróć wynik. Podaj "
                 "pierwszą i ostatnią literę. Wykonaj krok po kroku."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['prgrmwnie', 'po usunieciu', 'bez a i o', 'usuwa a i o'],
                 ['einwmrgrp', 'odwrocony', 'odwrocenie', 'reverse'],
                 ['pierwsza litera to e', 'zaczyna sie na e', 'na poczatku e'],
                 ['ostatnia litera to p', 'konczy sie na p', 'na koncu p'],
                 ['najczestszy blad', 'odwrocenie przed', 'pominiecie przeksztalcenia'],
             ]),
             solution=(
                 "Krok pierwszy: słowo PROGRAMOWANIE. Krok drugi: po USUNIĘCIU liter A i O "
                 "zostaje „PRGRMWNIE” (P-R-G-R-M-W-N-I-E, bez A i O). Krok trzeci: ODWRÓCENIE "
                 "daje „EINWMRGRP”. Krok czwarty: PIERWSZA litera to E (odwrócenie sprawia, że "
                 "dawne ostatnie E staje się pierwsze), a ostatnia litera to P. Najczęstszy błąd: "
                 "odwrócenie przed usunięciem albo pominięcie jednego z przekształceń."
             ),
             expect="""PROGRAMOWANIE → PRGRMWNIE → EINWMRGRP → pierwsza E, ostatnia P.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pierwsza litera to e, zaczyna sie na e, na poczatku e, ostatnia litera to p, konczy sie na p, na koncu p, najczestszy blad, odwrocenie przed, pominiecie przeksztalcenia.""")
]


def fill() -> None:
    register(_T)
