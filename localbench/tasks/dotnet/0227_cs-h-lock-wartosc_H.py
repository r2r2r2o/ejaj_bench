# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-h-lock-wartosc
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""cs-h-lock-wartosc — C#: `lock` na wartości, nie na obiekcie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-h-lock-wartosc", domain="csharp", level=4, tags=["edge", "statyczna"],
             title="C#: `lock` na wartości, nie na obiekcie (hard)",
             prompt=(
                 "Kod robi `lock (this)` w jednej klasie i `lock (typeof(X))` w drugiej. "
                 "Wyjaśnij, dlaczego to ryzykowne i jak blokować poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["prywatn", "private", "osobny obiekt", "dedykowan", "obiekt blokady"],
                 ["wewnątrz", "zewnętrzn", "wołający", "klient", "inny kod", "nie kontrolujesz"],
                 ["typeof", "typ", "globaln", "proces", "appdomain", "wszystkie instancje"],
                 ["readonly", "deadlock", "zakleszcz"],
             ]),
             solution=(
                 "`lock (this)` blokuje na obiekcie, który widzi ZEWNĘTRZNY kod — wołający może "
                 "równie dobrze zablokować ten sam obiekt i doprowadzić do zakleszczenia. "
                 "`lock (typeof(X))` jest jeszcze gorszy: to blokada GLOBALNA dla całego typu "
                 "(wszystkie instancje, cały proces). Poprawnie: PRYWATNE, dedykowane pole "
                 "`private readonly object _sync = new();`."
             ),
             expect="""Blokowanie na this/typeof jest podatne na zakleszczenie; użyj prywatnego readonly obiektu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wewnątrz, zewnętrzn, wołający, klient, inny kod, nie kontrolujesz.""")
]


def fill() -> None:
    register(_T)
