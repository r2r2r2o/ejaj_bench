# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-merge-sort-kod
# verifier_kind=exec
# execution_requirement=always
# capability_group=algorytmy_struktury_krypto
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
"""alg-merge-sort-kod — Algorytmy: sortowanie przez scalanie (kod, stabilne)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="alg-merge-sort-kod", domain="algorytmy", level=3, lang="pl",
         title="Algorytmy: sortowanie przez scalanie (kod, stabilne)",
         prompt=("Zaimplementuj `merge_sort(xs)` (stabilne, zwraca nową listę, nie modyfikuje wejścia). "
                 "Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([]) == []
    assert merge_sort([5, 5, 1]) == [1, 5, 5]
    data = [(1, 'a'), (0, 'b'), (1, 'c'), (0, 'd')]
    assert merge_sort(data) == [(0, 'b'), (0, 'd'), (1, 'a'), (1, 'c')], merge_sort(data)
    # Uchwyt pozostaje w dziecku; lokalna lista byłaby tylko kopią RPC.
    original = _rpc_keep_list([4, 2, 9])
    _ = merge_sort(original)
    assert list(original) == [4, 2, 9]
    # Równe wartości, lecz różne typy dają obserwowalną kolejność po RPC.
    equal_input = [1, 1.0, 1, 1.0]
    output = merge_sort(equal_input)
    assert [type(item) for item in output] == [int, float, int, float]
    assert equal_input == [1, 1.0, 1, 1.0]
    # „Zwraca nową listę” także dla 0 i 1 elementu. Wynik RPC jest zawsze kopią,
    # więc tożsamość sprawdza funkcja wstrzyknięta do dziecka; rekurencja kandydata
    # (po nazwie globalnej) trafia do oryginału. Musi być ostatnia: podmienia nazwę.
    def _fresh_probe(xs, _orig=merge_sort, _state={'top': True}):
        if not _state['top']:
            return _orig(xs)
        _state['top'] = False
        try:
            out = _orig(xs)
        finally:
            _state['top'] = True
        return [out is not xs, out]
    _rpc_bind_function('merge_sort', _fresh_probe)
    for probe in ([], [7], [2, 1], [3, 1, 2]):
        fresh, out = merge_sort(probe)
        assert fresh, 'merge_sort zwraca listę wejściową zamiast nowej'
        assert out == sorted(probe)
    print('PASS')

_test()
""",
         solution="""
def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left = merge_sort(xs[:mid])
    right = merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
""",
         expect="""
def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left = merge_sort(xs[:mid])
    right = merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
""",)
]


def fill() -> None:
    register(_T)
