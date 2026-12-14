# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-pulapka-plytka-kopia
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""py-pulapka-plytka-kopia — Pułapka Python: płytka kopia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-pulapka-plytka-kopia", domain="python", kind="code", level=4,
             tags=["edge"],
             title="Pułapka Python: płytka kopia",
             # F0412: ćwiczenie ograniczone do komórek skalarnych (macierz liczb) —
             # kopia wierszy nie uniezależnia zagnieżdżonych komórek-list.
             prompt=("Napisz funkcję `gleboka(macierz)`, która zwraca **niezależną** kopię macierzy liczb "
                     "(listy list liczb), tak żeby zmiana kopii nie zmieniała oryginału. "
                     "`list(macierz)` NIE wystarczy. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''orig = [[1, 2], [3, 4]]
kopia = gleboka(orig)
kopia[0][0] = 99
assert orig[0][0] == 1, "to była płytka kopia!"
assert kopia == [[99, 2], [3, 4]]
# wejście żyje w dziecku: funkcja nie może mutować argumentu
chowane = _rpc_keep_list([[1, 2], [3, 4]])
wynik = gleboka(chowane)
assert wynik == [[1, 2], [3, 4]]
assert list(chowane) == [[1, 2], [3, 4]]
assert gleboka([[1.5, -2, 0], [4.25, 8, -3.5]]) == [[1.5, -2, 0], [4.25, 8, -3.5]]
assert gleboka([[], []]) == [[], []]
assert gleboka([]) == []
print("PASS")''',
             solution='''def gleboka(macierz):
    return [list(wiersz) for wiersz in macierz]''',
             expect="""def gleboka(macierz):
    return [list(wiersz) for wiersz in macierz]""",)
]


def fill() -> None:
    register(_T)
