"""clean-refactor — Czysty kod: refaktoryzacja funkcji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="clean-refactor", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: refaktoryzacja funkcji",
        prompt=(
            "Zrefaktoryzuj poniższą funkcję: czytelne nazwy, brak powtórzeń, obsługa błędów, wczesny return. "
            "Zwróć tylko kod w ```python.\n\n"
            "```python\n"
            "def f(l, t):\n"
            "    if l != None:\n"
            "        r = []\n"
            "        for i in range(len(l)):\n"
            "            if l[i]['v'] > t:\n"
            "                r.append(l[i]['v']*2)\n"
            "        if len(r) > 0:\n"
            "            return r\n"
            "        else:\n"
            "            return None\n"
            "    else:\n"
            "        return None\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    items = [{'v': 5}, {'v': 15}, {'v': 20}]
    fn = None
    for name in ('double_above', 'filter_double', 'double_values_above', 'double_if_above'):
        if name in globals() and callable(globals()[name]):
            fn = globals()[name]
            break
    # Skopiowanie oryginału nie jest refaktorem: wymagamy opisowej nazwy.
    assert fn is not None, 'brak funkcji o czytelnej (opisowej) nazwie'
    assert fn(items, 10) == [30, 40], fn(items, 10)
    assert fn(items, 100) is None or fn(items, 100) == [], fn(items, 100)
    assert fn(None, 1) is None, fn(None, 1)
    assert items == [{'v': 5}, {'v': 15}, {'v': 20}], 'nie wolno modyfikować wejścia'
    print('PASS')

_test()
""",
        solution="""
def double_above(items, threshold):
    if not items:
        return None
    doubled = [item['v'] * 2 for item in items if item['v'] > threshold]
    return doubled or None
""",
        expect="czytelna funkcja, brak mutacji",
    )
]


def fill() -> None:
    register(_T)
