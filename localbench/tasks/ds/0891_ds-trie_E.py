# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-trie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""ds-trie — Struktury: drzewo trie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="ds-trie", domain="struktury_danych", level=2, lang="pl",
         title="Struktury: drzewo trie",
         prompt=("Do czego służy drzewo trie (prefiksowe) i jaka jest złożoność wyszukania słowa o długości d? "
                 "Format: `Złożoność: O(...)` + jedno zdanie zastosowania."),
         max_tokens=300,
         evaluator=kw([("złożoność", ["o(d)", "o(dług", "o(dlug", "długoś", "dlugos", "liniow"]),
                       ("zastosowanie", ["prefiks", "autouzupełn", "autouzupeln", "słownik", "slownik",
                                         "podpowied", "wyszukiwan", "t9"])]),
         expect="Złożoność O(d) — zależy od długości słowa, nie od liczby słów; używa się jej do "
                "autouzupełniania (prefiksy) i słowników.")
]


def fill() -> None:
    register(_T)
