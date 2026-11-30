# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-closure
# verifier_kind=consistency
# execution_requirement=always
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""js-closure — JS: domknięcie w pętli (edge)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _closure(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    checks = {
        "wynik 3,3,3": bool(_re.search(r"3[,\s]+3[,\s]+3", body)) or "3 3 3" in body,
        "var zasieg funkcyjny": "var" in body and any(k in body for k in ("funkcyjn", "hoist", "wspóln", "wspoln", "jedn")),
        "let poprawka": "let" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="js-closure", domain="javascript", level=3, lang="pl", title="JS: domknięcie w pętli (edge)",
         prompt=("Co wypisze poniższy kod i dlaczego? Podaj poprawioną wersję z `let`. Zwróć krótkie wyjaśnienie "
                 "oraz kod w ```js.\n\n```js\nfor (var i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}\n```"),
         max_tokens=500,
         evaluator=lambda text, _r=(""): _closure(text),
         expect="Wypisze 3, 3, 3 — `var` ma zasięg funkcyjny, wszystkie domknięcia widzą tę samą zmienną po pętli. "
                "Z `let` każda iteracja ma własne wiązanie: 0, 1, 2.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'Wypisze 3, 3, 3, ponieważ var jest wspólną zmienną; z let każda iteracja ma osobne wiązanie.\n```js\nfor (let i=0; i<3; i++) setTimeout(() => console.log(i), 0);\n```'
    register(_T)
