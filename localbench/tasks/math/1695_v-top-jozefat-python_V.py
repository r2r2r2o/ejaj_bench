# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-jozefat-python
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
"""v-top-jozefat-python — Algorytmika: problem Józefata (n=41, k=3)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-jozefat-python", domain="algorytmika", level=5,
             title="Algorytmika: problem Józefata (n=41, k=3)",
             prompt=(
                 "Napisz funkcję `jozefat(n, k)`, która zwraca numer ocalałego (liczony od 1) "
                 "w problemie Józefata: n osób w kręgu, co k-ta jest eliminowana. "
                 "Rozwiązanie iteracyjne O(n), bez listy osób. "
                 "Wypisz `print(jozefat(41, 3))` i `print(jozefat(100, 7))` w dwóch liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
              test_code="""
for n, k in ((1, 3), (2, 9), (5, 2), (7, 3), (10, 1), (12, 21), (41, 3),
             (100, 7), (127, 10**8 + 7), (257, 29)):
    survivor = 0
    for size in range(2, n + 1):
        survivor = (survivor + k) % size
    actual = jozefat(n, k)
    assert type(actual) is int and actual == survivor + 1, (n, k, actual)
""",
             expected_stdout=["31", "50"],
             tags=["code"],
             expect="""```python
def jozefat(n, k):
    r = 0
    for i in range(2, n + 1):
        r = (r + k) % i
    return r + 1
print(jozefat(41, 3))
print(jozefat(100, 7))
```""",
             solution=(
"def jozefat(n, k):\n"
                      "    r = 0\n"
                      "    for i in range(2, n + 1):\n"
                      "        r = (r + k) % i\n"
                      "    return r + 1\n"
                      "print(jozefat(41, 3))\n"
                      "print(jozefat(100, 7))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
