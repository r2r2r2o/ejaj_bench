# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-mediana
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
"""debug-mediana — Naprawa błędu w gotowym kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-mediana", domain="debug", level=2, lang="pl",
        title="Naprawa błędu w gotowym kodzie",
        prompt=(
            "Poniższa funkcja źle liczy medianę dla parzystej liczby elementów i rzuca wyjątek dla pustej listy. "
            "Zwróć CAŁĄ poprawioną funkcję (ta sama nazwa, ta sama sygnatura) w bloku ```python.\n\n"
            "```python\n"
            "def median(values):\n"
            "    values = sorted(values)\n"
            "    n = len(values)\n"
            "    mid = n // 2\n"
            "    if n % 2 == 1:\n"
            "        return values[mid]\n"
            "    return values[mid]\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert median([3, 1, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5
    assert median([]) is None
    assert median([7]) == 7
    assert median([10, 2, 8, 4]) == 6
    # Mediana, nie średnia: zestawy asymetryczne.
    assert median([1, 2, 100]) == 2
    assert median([1, 2, 3, 100]) == 2.5
    assert median([5, -3, 0, 9, 1, 2]) == 1.5
    # Oryginał sortuje kopią (sorted); poprawka nie może zmieniać listy wywołującego.
    data = _rpc_keep_list([3, 1, 2, 4])
    assert median(data) == 2.5
    assert list(data) == [3, 1, 2, 4], list(data)
    print('PASS')

_test()
""",
        solution="""
def median(values):
    values = sorted(values)
    n = len(values)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
""",
        expect="""
def median(values):
    values = sorted(values)
    n = len(values)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
""",
    )
]


def fill() -> None:
    register(_T)
