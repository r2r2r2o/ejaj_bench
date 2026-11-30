# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-unicode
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
"""edge-unicode — Edge case: długość stringa i Unicode

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-unicode", domain="kod", level=4, lang="pl", tags=["edge"],
         title="Edge case: długość stringa i Unicode",
         prompt=("Napisz funkcję `char_count(s)`, która liczy rozszerzone klastry grafemów Unicode "
                 "(emoji „👨‍👩‍👧” to 1, polskie „ł” to 1). Wolno użyć zainstalowanego pakietu "
                 "`regex` z wzorcem `\\X`. Zwróć kod w ```python."),
         max_tokens=600, kind="code",
         test_code="""
def _test():
    assert char_count('') == 0
    assert char_count('abc') == 3
    assert char_count('żółć') == 4
    assert char_count('👍') == 1
    assert char_count('👨‍👩‍👧') == 1
    assert char_count('a\\u0301') == 1
    assert char_count('🇵🇱🇫🇷') == 2
    assert char_count('👍🏽') == 1
    assert char_count('👨‍👩‍👧a\\u0301') == 2
    print('PASS')

_test()
""",
         solution="""import regex

def char_count(s):
    return len(regex.findall(r'\\X', s))
""",
         expect=r"""import regex

def char_count(s):
    return len(regex.findall(r'\X', s))
""",)
]


def fill() -> None:
    register(_T)
