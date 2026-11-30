# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-merge-patch-null
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-v-merge-patch-null — Merge Patch: null, rekurencja i tablice

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="json-v-merge-patch-null", domain="json", level=5,
             title="Merge Patch: null, rekurencja i tablice",
             prompt=(
                 "Dokument docelowy: `{\"a\": {\"x\": 1, \"y\": 2}, \"b\": [1, 2]}`. Łatka: "
                 "`{\"a\": {\"x\": null}, \"b\": [3], \"c\": 5}`. Opisz krok po kroku, jak zmieni się "
                 "dokument, i wyjaśnij, dlaczego łatka NIE realizuje wszystkich oczekiwań intuicji."
             ),
             max_tokens=650,
             # F0481: „null usuwa" tylko jako wartość POLA w obiekcie łatki —
             # null na ROOT zastępuje cały dokument, a w tablicy-podmianie
             # zostaje zwykłym elementem.
             evaluator=reject_specific_claim(must_have([
                 ["rekurencyjnie", "łączy", "zagnieżdż"],
                 ["y\": 2", "y\":2", "\"y\"", "y pozostaje", "y zostaje"],
                 ["tablic", "array jest warto", "całkowicie zast", "zastępowan"],
                 ["c\": 5", "\"c\"", "nowy klucz"],
                 ["null usuwa", "usunięcie klucza", "usuwa klucz"],
                 ["root", "korzeń", "korzen", "cały dokument", "caly dokument",
                  "zostaje elementem", "elementem tablicy", "w tablicy"],
             ]), ["null nigdy", "null zawsze usuwa", "zawsze usuniecie",
                   "zawsze usunięcie", "kazdy null usuwa", "każdy null usuwa"]),
             solution=(
                 "Patch przetwarzamy REKURENCYJNIE, klucz po kluczu. Dla `a` zagnieżdżony obiekt "
                 "łączy się z istniejącym: `x` ustawione na null, więc klucz `x` znika, a `y` "
                 "pozostaje równe 2. Dla `b` łatka podaje tablicę, a tablica jest wartością "
                 "atomową — cały array zostaje więc całkowicie zastąpiony przez `[3]`. Klucz `c` "
                 "nie istniał, więc powstaje nowy klucz `c: 5`. Zakres reguły: null usuwa klucz "
                 "tylko jako wartość POLA w obiekcie łatki. Dwa wyjątki: null na ROOT zastępuje "
                 "CAŁY DOKUMENT (nie usuwa wszystkiego po kolei), a null wewnątrz tablicy "
                 "będącej podmienianą wartością ZOSTAJE ELEMENTEM tej tablicy."
             ),
             expect="""Rekurencyjne łączenie, null usuwa klucz, tablica jest zastępowana w całości.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rekurencyjnie, łączy, zagnieżdż, y": 2, y":2, "y", y pozostaje, y zostaje, c": 5, "c", nowy klucz, root, korzeń, korzen, cały dokument, caly dokument, zostaje elementem, elementem tablicy, w tablicy.""")
]


def fill() -> None:
    register(_T)
