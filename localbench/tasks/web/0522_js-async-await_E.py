# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-async-await
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""js-async-await — JS: async i kolejność

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-async-await", domain="javascript", level=2, lang="pl", title="JS: async i kolejność",
         prompt=("W jakiej kolejności wypiszą się logi A, B, C, D? Uzasadnij jednym zdaniem (mikrotaski vs makrotaski).\n\n"
                 "```js\nconsole.log('A');\nsetTimeout(() => console.log('D'), 0);\nPromise.resolve().then(() => console.log('C'));\n"
                 "console.log('B');\n```"),
         max_tokens=350,
         evaluator=kw([("kolejność", ["a, b, c, d", "a b c d", "abcd"]),
                       ("uzasadnienie", ["mikrotask", "mikrozadan", "promise", "kolejk", "settimeout", "makrotask"])]),
         expect="A, B, C, D — synchroniczne A/B, potem mikrotaski (Promise .then → C), na końcu makrotaski (setTimeout → D).")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'A, B, C, D — synchroniczne A/B, potem mikrotaski (Promise .then → C), na końcu makrotaski (setTimeout → D).'
    register(_T)
