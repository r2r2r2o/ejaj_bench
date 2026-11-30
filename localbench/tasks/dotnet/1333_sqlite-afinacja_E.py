# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-afinacja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""sqlite-afinacja — SQLite: typy dynamiczne i afinacja (affinity)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="sqlite-afinacja", domain="sqlite", kind="text", level=2,
             tags=["statyczna"],
             title="SQLite: typy dynamiczne i afinacja (affinity)",
             prompt=("SQLite nie egzekwuje typów kolumn tak jak klasyczne bazy. Wyjaśnij, czym "
                     "jest mechanizm przypisywania typu do kolumny w SQLite, wymień jego główne "
                     "kategorie i wyjaśnij, dlaczego kolumna będąca kluczem głównym zadeklarowanym "
                     "jako liczba całkowita zachowuje się inaczej niż pozostałe. Podaj nazwy "
                     "kategorii."),
             max_tokens=900,
             evaluator=must_have([
                 [["afinit", "affinity"]],
                 [["integer", "text", "blob", "real", "numeric"]],
                 [["rowid", "alias", "autoincrement"]],
                 # „typ" sam nie wystarcza: przy dopasowaniu podciągiem trafiał w „typu"
                 # z treści zadania. Wymagamy nazwy mechanizmu, nie słowa.
                 [["dynamiczn", "dynamic", "deklaracj", "nie wymusza typu", "nie odrzuca wartości"]],
             ]),
             expect="Kolumna ma afinitet (INTEGER/TEXT/BLOB/REAL/NUMERIC), który sugeruje konwersję "
                    "przy zapisie — ale SQLite nie wymusza typu wartości. `INTEGER PRIMARY KEY` staje "
                    "się aliasem rowid (poza wyjątkami typu WITHOUT ROWID). Bez AUTOINCREMENT "
                    "usunięte największe identyfikatory mogą być ponownie użyte.",
             solution="Afinitet to preferencja typu kolumny (INTEGER, TEXT, BLOB, REAL, NUMERIC) — "
                      "SQLite próbuje konwertować, ale nie odrzuca wartości innego typu. INTEGER "
                      "PRIMARY KEY jest aliasem ukrytego rowid, więc klucz jest wydajny i unikalny.")
]


def fill() -> None:
    register(_T)
