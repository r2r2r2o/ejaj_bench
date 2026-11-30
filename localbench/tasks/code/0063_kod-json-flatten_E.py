# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-json-flatten
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""kod-json-flatten — Spłaszczanie zagnieżdżonego JSON

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-json-flatten", domain="kod", level=2, lang="pl",
        title="Spłaszczanie zagnieżdżonego JSON",
        prompt=(
            "Napisz `flatten(obj)` zamieniające zagnieżdżony dict w płaski z kluczami łączonymi kropką "
            "(`{'a': {'b': 1}}` -> `{'a.b': 1}`). Listy traktuj jako wartość liściową.\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert flatten({'a': {'b': 1}}) == {'a.b': 1}
    assert flatten({'a': 1, 'b': {'c': {'d': 2}}}) == {'a': 1, 'b.c.d': 2}
    assert flatten({}) == {}
    assert flatten({'x': [1, 2]}) == {'x': [1, 2]}
    print('PASS')

_test()
""",
        solution="""
def flatten(obj, prefix=''):
    out = {}
    for k, v in obj.items():
        key = f'{prefix}.{k}' if prefix else k
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out
""",
        expect="""
def flatten(obj, prefix=''):
    out = {}
    for k, v in obj.items():
        key = f'{prefix}.{k}' if prefix else k
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out
""",
    )
]


def fill() -> None:
    register(_T)
