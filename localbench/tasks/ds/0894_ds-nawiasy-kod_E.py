# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-nawiasy-kod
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
"""ds-nawiasy-kod — Struktury: stos — zbalansowane nawiasy (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="ds-nawiasy-kod", domain="struktury_danych", level=2, lang="pl",
         title="Struktury: stos — zbalansowane nawiasy (kod)",
         prompt=("Napisz `balanced(s)`, która sprawdza poprawność nawiasów (), [] i {} w stringu. "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert balanced('()[]{}') is True
    assert balanced('([{}])') is True
    assert balanced('(]') is False
    assert balanced('(((') is False
    assert balanced('') is True
    assert balanced('a(b)c[d]') is True
    assert balanced('([)]') is False, 'nawiasy krzyżują się'
    assert balanced(')([') is False, 'zamknięcie przed otwarciem'
    assert balanced('}{') is False
    assert balanced('([]') is False
    assert balanced('x{a[(b)c]}y') is True
    print('PASS')

_test()
""",
         solution="""
def balanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
""",
         expect="""
def balanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
""",)
]


def fill() -> None:
    register(_T)
