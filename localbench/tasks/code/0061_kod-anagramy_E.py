# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-anagramy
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
"""kod-anagramy — Grupowanie anagramów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-anagramy", domain="kod", level=2, lang="pl",
        title="Grupowanie anagramów",
        prompt=(
            "Napisz `group_anagrams(words)` zwracające listę grup anagramów (każda grupa posortowana "
            "alfabetycznie, grupy posortowane po pierwszym elemencie).\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        python_require_single_block=True,
        test_code="""
def _test():
    r = group_anagrams(['eat','tea','tan','ate','nat','bat'])
    assert r == [['ate','eat','tea'], ['bat'], ['nat','tan']], r
    assert group_anagrams([]) == []
    assert group_anagrams(['a','a']) == [['a','a']]
    # Ten sam zbiór liter nie oznacza tych samych krotności.
    assert group_anagrams(['aab', 'aba', 'abb', 'bab', 'baa']) == [['aab', 'aba', 'baa'], ['abb', 'bab']]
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
        expect="""
def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault(''.join(sorted(w)), []).append(w)
    return sorted([sorted(g) for g in groups.values()], key=lambda g: g[0])
""",
    )
]


def fill() -> None:
    register(_T)
