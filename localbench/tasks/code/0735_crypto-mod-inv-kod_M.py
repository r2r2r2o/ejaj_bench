# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-mod-inv-kod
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
"""crypto-mod-inv-kod — Kryptografia: odwrotność modularna (rozszerzony Euklides)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="crypto-mod-inv-kod", domain="kryptografia", level=3, lang="pl",
         title="Kryptografia: odwrotność modularna (rozszerzony Euklides)",
         prompt=("Napisz `modinv(a, m)`, która zwraca odwrotność a modulo m (0 ≤ x < m) lub `None`, gdy nie "
                 "istnieje. Nie używaj `pow(a, -1, m)`. Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert modinv(3, 40) == 27
    assert modinv(7, 120) == 103
    assert modinv(17, 3120) == 2753
    assert modinv(6, 9) is None
    assert modinv(2, 7) == 4
    assert modinv(-3, 11) == 7
    assert modinv(53, 12) == 5
    assert modinv(0, 13) is None
    assert modinv(22, 33) is None
    print('PASS')

_test()
""",
         solution="""
def modinv(a, m):
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y
""",
         expect="""
def modinv(a, m):
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y
""",)
]


def fill() -> None:
    register(_T)
