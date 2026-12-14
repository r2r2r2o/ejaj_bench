# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-slownik-grupowanie
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""py-slownik-grupowanie — Python: grupowanie słownika

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-slownik-grupowanie", domain="python", kind="code", level=2,
             title="Python: grupowanie słownika",
             prompt=("Napisz funkcję `grupuj(pary)`, która ze listy par `(klucz, wartosc)` buduje "
                     "słownik z listami wartości, np. `[('a',1),('b',2),('a',3)]` → "
                     "`{'a': [1, 3], 'b': [2]}`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''r = grupuj([('a', 1), ('b', 2), ('a', 3)])
assert r == {'a': [1, 3], 'b': [2]}, r
assert grupuj([]) == {}
assert grupuj([('x', 4), ('y', 0), ('x', 1), ('x', 4)]) == {'x': [4, 1, 4], 'y': [0]}
assert grupuj([(2, 'kot'), ('2', None), (2, 'pies')]) == {2: ['kot', 'pies'], '2': [None]}
print("PASS")''',
             solution='''def grupuj(pary):
    out = {}
    for k, v in pary:
        out.setdefault(k, []).append(v)
    return out''',
             expect="""def grupuj(pary):
    out = {}
    for k, v in pary:
        out.setdefault(k, []).append(v)
    return out""",)
]


def fill() -> None:
    register(_T)
