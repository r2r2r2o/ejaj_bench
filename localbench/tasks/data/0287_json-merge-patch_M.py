# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-merge-patch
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
"""json-merge-patch — JSON Merge Patch (RFC 7386)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="json-merge-patch", domain="json", level=3, lang="pl",
        title="JSON Merge Patch (RFC 7386)",
        prompt=(
            "Napisz `merge_patch(target, patch)` zgodne z RFC 7386: klucz o wartości `None` usuwa pole, "
            "obiekty są scalane rekurencyjnie, wartości skalarne nadpisują, listy są zastępowane w całości.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert merge_patch({'a': 1, 'b': 2}, {'b': 3}) == {'a': 1, 'b': 3}
    assert merge_patch({'a': 1, 'b': 2}, {'b': None}) == {'a': 1}
    assert merge_patch({'a': {'x': 1, 'y': 2}}, {'a': {'y': 3}}) == {'a': {'x': 1, 'y': 3}}
    assert merge_patch({'l': [1, 2]}, {'l': [3]}) == {'l': [3]}
    assert merge_patch({'a': 1}, {'a': {'nested': True}}) == {'a': {'nested': True}}
    assert merge_patch({}, {'a': {'b': {'c': None}}}) == {'a': {'b': {}}}
    assert merge_patch({'a': [1]}, {'a': {'b': 2, 'c': None}}) == {'a': {'b': 2}}
    out = merge_patch({'a': 1, 'b': 1, 'c': 1, 'd': 1}, {'a': 0, 'b': '', 'c': False, 'd': []})
    assert out == {'a': 0, 'b': '', 'c': False, 'd': []} and out['c'] is False
    assert merge_patch({'l': [1]}, {'l': [None, {'x': None}]}) == {'l': [None, {'x': None}]}
    assert merge_patch({'a': 1}, {'brak': None}) == {'a': 1}
    assert merge_patch({'a': 1}, ['c']) == ['c']
    assert merge_patch(['a'], {'b': 1}) == {'b': 1}
    assert merge_patch({'a': 1}, None) is None
    print('PASS')

_test()
""",
        solution="""
def merge_patch(target, patch):
    if not isinstance(patch, dict):
        return patch
    if not isinstance(target, dict):
        target = {}
    out = dict(target)
    for key, value in patch.items():
        if value is None:
            out.pop(key, None)
        else:
            out[key] = merge_patch(out.get(key), value)
    return out
""",
        expect="""
def merge_patch(target, patch):
    if not isinstance(patch, dict):
        return patch
    if not isinstance(target, dict):
        target = {}
    out = dict(target)
    for key, value in patch.items():
        if value is None:
            out.pop(key, None)
        else:
            out[key] = merge_patch(out.get(key), value)
    return out
""",
    )
]


def fill() -> None:
    register(_T)
