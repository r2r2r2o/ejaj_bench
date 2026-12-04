# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-liczby-rzymskie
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
"""kod-liczby-rzymskie — Liczby rzymskie w obie strony

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-liczby-rzymskie", domain="kod", level=2, lang="pl",
        title="Liczby rzymskie w obie strony",
        prompt=(
            "Napisz `to_roman(n)` (1..3999 -> string) i `from_roman(s)` (z powrotem). "
            "Użyj współczesnego kanonicznego zapisu rzymskiego z notacją odejmującą. "
            "Wejście `from_roman` jest w tym zapisie.\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        python_require_single_block=True,
        test_code="""
def _test():
    cases = {1:'I',4:'IV',9:'IX',40:'XL',90:'XC',400:'CD',900:'CM',1994:'MCMXCIV',2024:'MMXXIV',3999:'MMMCMXCIX'}
    for n, r in cases.items():
        assert to_roman(n) == r, (n, to_roman(n))
        assert from_roman(r) == n, (r, from_roman(r))
    for n in range(1, 400, 7):
        assert from_roman(to_roman(n)) == n
    print('PASS')

_test()
""",
        solution="""
VALUES = [('M',1000),('CM',900),('D',500),('CD',400),('C',100),('XC',90),('L',50),('XL',40),('X',10),('IX',9),('V',5),('IV',4),('I',1)]

def to_roman(n):
    out = ''
    for sym, val in VALUES:
        while n >= val:
            out += sym
            n -= val
    return out

def from_roman(s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total = 0
    for i, ch in enumerate(s):
        v = vals[ch]
        total += -v if i + 1 < len(s) and vals[s[i + 1]] > v else v
    return total
""",
        expect="""
VALUES = [('M',1000),('CM',900),('D',500),('CD',400),('C',100),('XC',90),('L',50),('XL',40),('X',10),('IX',9),('V',5),('IV',4),('I',1)]

def to_roman(n):
    out = ''
    for sym, val in VALUES:
        while n >= val:
            out += sym
            n -= val
    return out

def from_roman(s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total = 0
    for i, ch in enumerate(s):
        v = vals[ch]
        total += -v if i + 1 < len(s) and vals[s[i + 1]] > v else v
    return total
""",
    )
]


def fill() -> None:
    register(_T)
