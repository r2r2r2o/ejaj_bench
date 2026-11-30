# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-null-vs-brak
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""json-h-null-vs-brak — JSON: null a brak klucza (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-null-vs-brak", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON: null a brak klucza (hard)",
             prompt=(
                 "Oba obiekty: `{\"a\": null}` i `{}`.\n"
                 "a) Czym się różnią semantycznie?\n"
                 "b) Co zwróci `obj.get(\"a\")` w Pythonie w obu przypadkach?\n"
                 "c) Kiedy różnica ma znaczenie praktyczne?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["klucz istnieje", "klucz jest", "z kluczem", "ma klucz", "klucz \"a\"",
                  "klucz a", "brak klucza", "nie ma klucza"],
                 ["none", "null"],
                 ["patch", "aktualizacj", "aktualizacja", "merge", "nadpisa"],
                 ["brak", "nieobecn", "usun"],
             ]),
             solution=(
                 'a) `{"a": null}` ma klucz `a` o wartości null (jawna informacja „brak '
                 'wartości”); `{}` nie ma klucza wcale (informacja nieobecna).\n'
                 'b) `obj.get("a")` zwraca `None` w OBU przypadkach — dlatego łatwo '
                 'pomylić te sytuacje.\n'
                 'c) Różnica ma znaczenie przy aktualizacjach typu merge/patch: `null` '
                 'może znaczyć „wyczyść pole”, a brak klucza „nie zmieniaj”. W JSON '
                 'Merge Patch (RFC 7386) `null` USUWA pole.'
             ),
             expect="""Klucz istnieje vs nie; get() daje None w obu; znaczenie przy patch/merge.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: brak, nieobecn, usun.""")
]


def fill() -> None:
    register(_T)
