"""json-merge-patch — JSON Merge Patch (RFC 7386)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="json-merge-patch", domain="json", difficulty=3, lang="pl",
        title="JSON Merge Patch (RFC 7386)",
        prompt=(
            "Napisz `merge_patch(target, patch)` zgodne z RFC 7386: klucz o wartości `None` usuwa pole, "
            "obiekty są scalane rekurencyjnie, wartości skalarne nadpisują, listy są zastępowane w całości.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert merge_patch({'a': 1, 'b': 2}, {'b': 3}) == {'a': 1, 'b': 3}
    assert merge_patch({'a': 1, 'b': 2}, {'b': None}) == {'a': 1}
    assert merge_patch({'a': {'x': 1, 'y': 2}}, {'a': {'y': 3}}) == {'a': {'x': 1, 'y': 3}}
    assert merge_patch({'l': [1, 2]}, {'l': [3]}) == {'l': [3]}
    assert merge_patch({'a': 1}, {'a': {'nested': True}}) == {'a': {'nested': True}}
    print('PASS')

_test()
""",
        solution="""
def merge_patch(target, patch):
    if not isinstance(patch, dict):
        return patch
    if not isinstance(target, dict):
        target = {}
    out = dict(target)
    for key, value in patch.items():
        if value is None:
            out.pop(key, None)
        else:
            out[key] = merge_patch(out.get(key), value)
    return out
""",
        expect="RFC 7386",
    )
]


def fill() -> None:
    register(_T)
