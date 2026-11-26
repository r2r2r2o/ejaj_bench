"""kod-anagramy — Grupowanie anagramów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-anagramy", domain="kod", difficulty=2, lang="pl",
        title="Grupowanie anagramów",
        prompt=(
            "Napisz `group_anagrams(words)` zwracające listę grup anagramów (każda grupa posortowana "
            "alfabetycznie, grupy posortowane po pierwszym elemencie).\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    r = group_anagrams(['eat','tea','tan','ate','nat','bat'])
    assert r == [['ate','eat','tea'], ['bat'], ['nat','tan']], r
    assert group_anagrams([]) == []
    assert group_anagrams(['a','a']) == [['a','a']]
    print('PASS')

_test()
""",
        solution="""
def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault(''.join(sorted(w)), []).append(w)
    return sorted([sorted(g) for g in groups.values()], key=lambda g: g[0])
""",
        expect="3 grupy",
    )
]


def fill() -> None:
    register(_T)
