# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-nullish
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""js-nullish — JS: ?? vs ||

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-nullish", domain="javascript", level=2, lang="pl", title="JS: ?? vs ||",
         prompt=("Czym różni się `a ?? b` od `a || b`? Podaj przykład, gdy wynik jest różny, i wyjaśnij jedną linią."),
         max_tokens=350,
         evaluator=kw([("?? tylko null/undefined", ["null", "undefined", "nullish"]),
                       ("|| falsy", ["falsy", "pusty string", "false", "nan"]),
                       ("0 vs ??", ["0 ??", "0 ||", "zwraca 0", "0 zamiast", "traktuje 0", "0 jako"]),
                       ("przykład", ["0 ?? 5", "0 || 5", "zamiast", "przykład", "np."])]),
         expect="`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN — "
                "więc `0 ?? 5` da 0, a `0 || 5` da 5.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = "`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN — więc `0 ?? 5` da 0, a `0 || 5` da 5."
    register(_T)
