# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-pulapka-mutable-default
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
"""py-pulapka-mutable-default — Pułapka Python: mutowalny argument domyślny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-pulapka-mutable-default", domain="python", kind="code", level=4,
             tags=["edge"],
             title="Pułapka Python: mutowalny argument domyślny",
             prompt=("Napisz funkcję `dodaj(x, lista=None)`, która dopisuje x do listy i ją zwraca. "
                     "Kolejne wywołania **nie mogą** dzielić stanu: `dodaj(1)` → `[1]`, "
                     "`dodaj(2)` → `[2]`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''assert dodaj(1) == [1], dodaj(1)
assert dodaj(2) == [2], "wspólny stan między wywołaniami!"
l = [9]
assert dodaj(3, l) == [9, 3]
lista = _rpc_keep_list([])
assert dodaj(4, lista) == [4]
assert list(lista) == [4]
assert dodaj([5, 6], lista) == [4, [5, 6]]
assert list(lista) == [4, [5, 6]]
assert dodaj(7) == [7]
print("PASS")''',
             solution='''def dodaj(x, lista=None):
    if lista is None:
        lista = []
    lista.append(x)
    return lista''',
             expect="""def dodaj(x, lista=None):
    if lista is None:
        lista = []
    lista.append(x)
    return lista""",)
]


def fill() -> None:
    register(_T)
