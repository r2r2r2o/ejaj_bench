# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-mnozenie-macierzy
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
"""v-top-mnozenie-macierzy — Macierze: mnożenie i ślad iloczynu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-mnozenie-macierzy", domain="macierze", level=5,
             title="Macierze: mnożenie i ślad iloczynu",
             prompt=(
                 "Dane są macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]]. "
                 "Policz iloczyn C = A·B i wypisz jego ŚLAD (sumę elementów na przekątnej). "
                 "Napisz to w Pythonie bez numpy i wypisz samą liczbę. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             expected_stdout=["69"],
             tags=["code"],
             expect="""```python
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
C = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
print(C[0][0] + C[1][1])
```""",
             solution="A = [[1, 2], [3, 4]]\nB = [[5, 6], [7, 8]]\n"
                      "C = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]\n"
                      "print(C[0][0] + C[1][1])")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
