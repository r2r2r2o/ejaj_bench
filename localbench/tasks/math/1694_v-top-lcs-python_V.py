"""v-top-lcs-python — Algorytmika: najdłuższy wspólny podciąg (LCS)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-lcs-python", domain="algorytmika", difficulty=4,
             title="Algorytmika: najdłuższy wspólny podciąg (LCS)",
             prompt=(
                 "Napisz w Pythonie funkcję `lcs(a, b)` zwracającą DŁUGOŚĆ najdłuższego wspólnego "
                 "podciągu (nie podłańcucha!) dwóch napisów. Złożoność O(len(a)·len(b)). "
                 "Na końcu wypisz `print(lcs('AGGTAB', 'GXTXAYB'))`. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code="\nassert lcs('', 'abc') == 0\nassert lcs('abc', 'abc') == 3\nassert lcs('abcde', 'ace') == 3\nassert lcs('abc', 'def') == 0\nassert lcs('aaaa', 'aa') == 2\nassert lcs('AGGTAB', 'GXTXAYB') == 4\n",
             expected_stdout=["4"],
             tags=["code"],
             expect="4. LCS('AGGTAB','GXTXAYB') = 'GTAB' (długość 4). Pułapka: 'podciąg' "
                    "pozwala pomijać znaki; dla „podłańcucha” (spójnego) wynikiem byłoby 1.",
             solution=(
"def lcs(a, b):\n"
                      "    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]\n"
                      "    for i in range(1, len(a) + 1):\n"
                      "        for j in range(1, len(b) + 1):\n"
                      "            m[i][j] = m[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(m[i-1][j], m[i][j-1])\n"
                      "    return m[len(a)][len(b)]\n"
                      "print(lcs('AGGTAB', 'GXTXAYB'))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
