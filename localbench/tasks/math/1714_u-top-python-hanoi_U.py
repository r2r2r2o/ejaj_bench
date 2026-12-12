# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-python-hanoi
# verifier_kind=exec
# execution_requirement=always
# capability_group=matematyka_statystyka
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
"""u-top-python-hanoi — Algorytmika: Hanoi — liczba ruchów dla n krążków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-python-hanoi", domain="algorytmika", level=6,
             title="Algorytmika: Hanoi — liczba ruchów dla n krążków",
             prompt=(
                 "Napisz funkcję `hanoi(n)` zwracającą liczbę ruchów potrzebnych do przeniesienia "
                 "n krążków. Wypisz `hanoi(1)`, `hanoi(10)`, `hanoi(64)` w trzech liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
              test_code="""
for n in (0, 1, 2, 3, 5, 9, 10, 17, 32, 63, 64, 65, 79, 128):
    moves = hanoi(n)
    assert type(moves) is int and moves == (1 << n) - 1, (n, moves)
""",
              expected_stdout=["1", "1023", "18446744073709551615"],
              python_score_stdout_separately=True,
             tags=["code"],
             expect="""```python
def hanoi(n):
    return 2 ** n - 1
print(hanoi(1))
print(hanoi(10))
print(hanoi(64))
```""",
             solution=(
"def hanoi(n):\n"
                      "    return 2 ** n - 1\n"
                      "print(hanoi(1))\n"
                      "print(hanoi(10))\n"
                      "print(hanoi(64))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
