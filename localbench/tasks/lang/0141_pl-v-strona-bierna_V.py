# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-v-strona-bierna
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
"""pl-v-strona-bierna — Polski: strona bierna i jej ograniczenia (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-strona-bierna", domain="polski", level=5, tags=["statyczna"],
             title="Polski: strona bierna i jej ograniczenia (very hard)",
             prompt=(
                 'Dlaczego czasownik „zostać” jest wygodny w stronie biernej, a „być” bywa mylący? Podaj przykłady i regułę wyboru.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['zostać', 'zostac'],
                 ['być', 'byc'],
                 ['dokonan', 'czynność', 'czynnosc'],
                 ['stan', 'rezultat', 'wynik'],
                 ['imiesłów', 'imieslow'],
             ]),
             solution=(
                 "„Zostać” + IMIESŁÓW bierny podkreśla CZYNNOŚĆ i jej sprawcę: „Raport został "
                 "napisany przez Annę”. „Być” + imiesłów opisuje raczej STAN/REZULTAT: „Raport "
                 "jest napisany” — interesuje nas skutek, nie kto i kiedy. Reguła: `zostać` do "
                 "zdarzeń (dokonanych) i gdy ważny jest sprawca, `być` do opisu stanu. Przy "
                 "czasownikach NIEDOKONANYCH `zostać` brzmi źle — wtedy strona bierna z `być` "
                 "jest naturalna."
             ),
             expect="Zostać = czynność/dokonane, być = stan/wynik; imiesłów bierny.")
]


def fill() -> None:
    register(_T)
