# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-bitowe
# verifier_kind=exec
# execution_requirement=always
# capability_group=logika_rozumowanie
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
"""logika-bitowe — Logika bitowa (implementacja)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="logika-bitowe", domain="logika", level=2, tags=["code"],
        python_forbid_names=["bin", "bit_count"],
        title="Logika bitowa (implementacja)",
        prompt=(
            "Napisz `count_bits(n)` zwracające liczbę jedynek w binarnej reprezentacji liczby całkowitej "
            "nieujemnej, bez wbudowanych funkcji typu `bin`/`bit_count`. Zwróć tylko kod w ```python."
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert count_bits(0) == 0
    assert count_bits(1) == 1
    assert count_bits(7) == 3
    assert count_bits(255) == 8
    assert count_bits(2**20) == 1
    # karta 237: liczby całkowite Pythona nie mają 32 ani 64 bitów
    assert count_bits(2**100 - 1) == 100
    assert count_bits(2**64 + 2**70) == 2
    print('PASS')

_test()
""",
        solution="""
def count_bits(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c
""",
        expect="""
def count_bits(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c
""",
    )
]


def fill() -> None:
    register(_T)
