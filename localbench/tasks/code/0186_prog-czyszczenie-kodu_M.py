# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-czyszczenie-kodu
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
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
"""prog-czyszczenie-kodu — Refaktoryzacja (review kodu)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_review(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    names = any(k in body for k in ("nazw", "czyteln", "l jako", "zmiennej", "l  →", "l:"))
    idiom = any(k in body for k in ("enumerate", "for x in", "list comprehension", "wyrażenie listowe", "komprehensja", "python idiom"))
    none_cmp = any(k in body for k in ("is not none", "is none", "== none", "porównani", "porownani"))
    score = (names + idiom + none_cmp) / 3
    return score, f"nazwy={names}, idiom={idiom}, 'is not None'={none_cmp}"

_T: list[Task] = [
    Task(
        key="prog-czyszczenie-kodu", domain="programowanie", level=3, lang="pl",
        title="Refaktoryzacja (review kodu)",
        prompt=(
            "Wskaż trzy problemy w kodzie i zaproponuj poprawki (każda w osobnej linii, krótko):\n\n"
            "```python\n"
            "def f(l):\n"
            "    r = []\n"
            "    for i in range(len(l)):\n"
            "        if l[i] != None:\n"
            "            r.append(l[i] * 2)\n"
            "    return r\n"
            "```"
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _eval_review(text),
        solution=("1. Nazwy `f`, `l`, `r` nic nie mówią: użyć opisowych, np. `double_values(values)`.\n"
                  "2. `l[i] != None`: porównywać przez `is not None`.\n"
                  "3. Pętla po indeksach: iterować wprost, najkrócej `[v * 2 for v in values if v is not None]`."),
        expect="nazwy, Python idiom, 'is not None'",
    )
]


def fill() -> None:
    register(_T)
