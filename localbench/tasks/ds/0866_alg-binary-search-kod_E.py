# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-binary-search-kod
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
"""alg-binary-search-kod — Algorytmy: wyszukiwanie binarne (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register


_CORRECTNESS = """
def _check_index(xs, target, valid):
    index = bsearch(xs, target)
    assert type(index) is int and index in valid, (target, index, valid)

def _check_results():
    cases = (
        ([], 5, (-1,)),
        ([7], 7, (0,)),
        ([7], 8, (-1,)),
        ([-9, -5, 0, 7, 13, 30], -10, (-1,)),
        ([-9, -5, 0, 7, 13, 30], 6, (-1,)),
        ([-9, -5, 0, 7, 13, 30], 31, (-1,)),
        ([-4, -4, 0, 0, 0, 7, 7], 0, (2, 3, 4)),
        (['ala', 'dom', 'kot', 'las'], 'kot', (2,)),
        (['ala', 'dom', 'kot', 'las'], 'kosa', (-1,)),
    )
    for xs, target, valid in cases:
        _check_index(xs, target, valid)
    xs = [-9, -5, 0, 7, 13, 30]
    for index, target in enumerate(xs):
        _check_index(xs, target, (index,))
    xs = [100 + i * i for i in range(1537)]
    for index in (0, 731, len(xs) - 1):
        _check_index(xs, xs[index], (index,))
    _check_index(xs, xs[731] + 1, (-1,))

_check_results()
"""

_COMPLEXITY = """
def _check_cost():
    for size in (257, 1537):
        xs = [100 + i * i for i in range(size)]
        limit = 4 * size.bit_length()
        for target, index in ((xs[0], 0), (xs[size // 3], size // 3),
                              (xs[-1], size - 1), (xs[-1] + 1, -1)):
            observed = _rpc_tracked_list(xs)
            _check_index(observed, target, (index,))
            assert observed.reads <= limit, ('zbyt wiele odczytów', size, observed.reads)
            assert observed.equalities <= limit, ('zbyt wiele porównań', size, observed.equalities)

_check_cost()
"""

_T: list[Task] = [
    Task(key="alg-binary-search-kod", domain="algorytmy", level=2, lang="pl",
         title="Algorytmy: wyszukiwanie binarne (kod)",
         prompt=("Napisz `bsearch(xs, target)`, która zwraca indeks elementu w posortowanej liście albo −1. "
                 "Złożoność O(log n). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code=_CORRECTNESS + _COMPLEXITY,
         python_partial_test=(0.5, _CORRECTNESS),
         solution="""
def bsearch(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""",
         expect="""
def bsearch(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""",)
]


def fill() -> None:
    register(_T)
