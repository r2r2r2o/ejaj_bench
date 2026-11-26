"""debug-mutable-default — Wspólny domyślny argument (mutable default)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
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
    )
]


def fill() -> None:
    register(_T)
