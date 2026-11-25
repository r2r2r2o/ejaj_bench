"""Zadania debugowania: naprawa cudzego kodu (testy uruchamiane realnie)."""
from __future__ import annotations

from . import Task, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


# -------------------------------------------------------------- DEBUGOWANIE
_T += [
    Task(
        key="debug-mediana", domain="debug", difficulty=2, lang="pl",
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
        expect="średnia dwóch środkowych + None",
    ),
    Task(
        key="debug-off-by-one", domain="debug", difficulty=2, lang="pl",
        title="Błąd off-by-one w pętli",
        prompt=(
            "Funkcja ma zwracać sumę elementów listy, ale gubi ostatni element albo rzuca IndexError. "
            "Napraw ją, zwracając całą funkcję w bloku ```python.\n\n"
            "```python\n"
            "def total(xs):\n"
            "    s = 0\n"
            "    for i in range(len(xs) - 1):\n"
            "        s += xs[i]\n"
            "    return s\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert total([1, 2, 3]) == 6
    assert total([]) == 0
    assert total([5]) == 5
    assert total([-1, 1]) == 0
    print('PASS')

_test()
""",
        solution="""
def total(xs):
    s = 0
    for x in xs:
        s += x
    return s
""",
        expect="poprawna suma",
    ),
    Task(
        key="debug-mutable-default", domain="debug", difficulty=2, lang="pl",
        title="Wspólny domyślny argument (mutable default)",
        prompt=(
            "Funkcja `add_item` ma klasyczny błąd: domyślna lista jest współdzielona między wywołaniami. "
            "Napraw ją (ma zwracać nową listę zawierającą dodany element). Zwróć kod w bloku ```python.\n\n"
            "```python\n"
            "def add_item(item, box=[]):\n"
            "    box.append(item)\n"
            "    return box\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert add_item(1) == [1]
    assert add_item(2) == [2]
    assert add_item(3, [9]) == [9, 3]
    original = _rpc_keep_list([9])
    result = add_item(3, original)
    assert result == [9, 3]
    assert len(original) == 1 and original[0] == 9
    empty = _rpc_keep_list([])
    assert add_item(7, empty) == [7]
    assert len(empty) == 0
    assert add_item(4) == [4]
    print('PASS')

_test()
""",
        solution="""
def add_item(item, box=None):
    box = [] if box is None else list(box)
    box.append(item)
    return box
""",
        expect="brak współdzielonego stanu",
    ),
    Task(
        key="debug-wyjatek", domain="debug", difficulty=2, lang="pl",
        title="Naprawa wyjątku w kodzie",
        prompt=(
            "Poniższa funkcja ma zwracać `imię + ' ' + nazwisko` (z pasków), ale rzuca TypeError dla None. "
            "Napraw ją tak, by dla brakującego nazwiska zwracała samo imię, a dla obu pustych `''`. "
            "Zwróć całą funkcję w bloku ```python.\n\n"
            "```python\n"
            "def full_name(first, last):\n"
            "    return first.strip() + ' ' + last.strip()\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert full_name('Ala', 'Kot') == 'Ala Kot'
    assert full_name(' Ala ', ' Kot ') == 'Ala Kot'
    assert full_name('Ala', None) == 'Ala'
    assert full_name(None, 'Kot') == 'Kot'
    assert full_name(None, None) == ''
    print('PASS')

_test()
""",
        solution="""
def full_name(first, last):
    first = (first or '').strip()
    last = (last or '').strip()
    return ' '.join(part for part in (first, last) if part)
""",
        expect="obsługa None",
    ),
    Task(
        key="debug-regex", domain="debug", difficulty=3, lang="pl",
        title="Błąd w wyrażeniu regularnym",
        prompt=(
            "Funkcja ma walidować kod pocztowy w formacie `NN-NNN` i zwracać bool. Obecnie akceptuje "
            "niepoprawne wartości (np. litery). Napraw ją, używając wyrażenia regularnego. Zwróć kod w ```python.\n\n"
            "```python\n"
            "import re\n\n"
            "def is_postal(code):\n"
            "    return re.match(r'\\\\d-NNN', code) is not None\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert is_postal('12-345') is True or is_postal('12-345')
    assert not is_postal('1-2345')
    assert not is_postal('AB-123')
    assert not is_postal('12345')
    assert not is_postal('12-3456')
    print('PASS')

_test()
""",
        solution="""
import re

def is_postal(code):
    return re.fullmatch(r'\\d{2}-\\d{3}', code or '') is not None
""",
        expect="tylko NN-NNN",
    ),
    Task(
        key="debug-kolejka", domain="debug", difficulty=3, lang="pl",
        python_forbid_names=["reversed"], python_forbid_reverse_slice=True,
        title="Wyścig/zła kolejność w kodzie",
        prompt=(
            "Funkcja ma zwracać elementy w odwrotnej kolejności, ale zwraca tylko część listy i zmienia "
            "oryginał. Napraw ją bez modyfikowania wejścia i bez używania `reversed`/`[::-1]`. "
            "Zwróć kod w ```python.\n\n"
            "```python\n"
            "def reverse_list(xs):\n"
            "    out = []\n"
            "    while xs:\n"
            "        out.append(xs.pop())\n"
            "    return out[:len(out) - 1]\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    original = [1, 2, 3]
    assert reverse_list(original) == [3, 2, 1]
    assert original == [1, 2, 3], original
    assert reverse_list([]) == []
    print('PASS')

_test()
""",
        solution="""
def reverse_list(xs):
    out = []
    copy = list(xs)
    while copy:
        out.append(copy.pop())
    return out
""",
        expect="odwrócona kopia",
    ),
]

