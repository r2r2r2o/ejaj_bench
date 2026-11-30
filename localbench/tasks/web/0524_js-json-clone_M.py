# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-json-clone
# verifier_kind=consistency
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
"""js-json-clone — JS: kopiowanie obiektów (edge)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-json-clone", domain="javascript", level=3, lang="pl", title="JS: kopiowanie obiektów (edge)",
         prompt=("Dlaczego `JSON.parse(JSON.stringify(obj))` nie jest poprawnym deep clone? Wymień 3 rzeczy, "
                 "które gubi lub psuje, i podaj lepsze rozwiązanie (`structuredClone`)."),
         max_tokens=800,
         evaluator=kw([("gubi typy", ["date", "dat", "dated", "regexp", "map", "set", "bigint", "funkcj", "function", "undefined"]),
                       ("cykle", ["cykl", "robot", "rekuren", "circular", "self"]),
                       ("structuredClone", ["structuredclone"]),
                       ("referencje", ["referenc", "współdziel", "wspoldziel", "kopia", "odtworz", "głębok", "glebok", "deep",
                                       "nie zachowuje", "gubi", "nie kopiuje"])]),
         expect="Gubi `undefined`, funkcje, `Date` (staje się stringiem), `Map`/`Set`, `BigInt` (rzuca), nie radzi "
                "sobie z cyklami. Poprawnie: `structuredClone(obj)` (obsługuje cykle i większość typów wbudowanych).")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'Gubi `undefined`, funkcje, `Date` (staje się stringiem), `Map`/`Set`, `BigInt` (rzuca), nie radzi sobie z cyklami. Poprawnie: `structuredClone(obj)` (obsługuje cykle i większość typów wbudowanych).'
    register(_T)
