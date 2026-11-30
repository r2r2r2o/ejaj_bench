# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-stylistyka-urzędowa
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pl-u-stylistyka-urzędowa — Polski: odżargonowienie tekstu urzędowego (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-stylistyka-urzędowa", domain="polski", level=6, tags=["statyczna"],
             title="Polski: odżargonowienie tekstu urzędowego (ultra hard)",
             prompt=(
                 'Przepisz na język zrozumiały: „W związku z zaistnieniem okoliczności uniemożliwiających realizację przedmiotu umowy, niniejszym informujemy o konieczności dokonania stosownych czynności”. Wskaż, co usuwasz.'
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'odczasownikow'],
                 ['imiesłow', 'imieslow'],
                 ['niniejszym', 'w związku z', 'formuł'],
                 ['konkret', 'krótko', 'wprost'],
                 ['rozbudowan', 'zbyt długie'],
             ]),
             solution=(
                 "Wersja: „Ponieważ nie możemy wykonać umowy, musimy podjąć określone kroki”. "
                 "Usuwamy: NOMINALIZACJE (rzeczowniki odczasownikowe zamiast CZASOWNIKÓW), "
                 "IMIESŁOWY (`zaistnieniem`, `uniemożliwiających`), które rozbijają zdanie, oraz "
                 "formuły (`w związku z`, `NINIEJSZYM`, `stosownych czynności`). Tekst jest ZBYT "
                 "DŁUGI i ROZBUDOWANY, bo piętrzy konstrukcje zamiast powiedzieć WPROST. "
                 "Przepisanie: jedna CZYNNOŚĆ = jedno ORZECZENIE, krótko i KONKRETNIE."
             ),
             expect="Usuń nominalizacje, imiesłowy i formuły (niniejszym, w związku z); pisz krótko i wprost.")
]


def fill() -> None:
    register(_T)
