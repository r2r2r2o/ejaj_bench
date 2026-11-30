# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-h-readonly-tablica
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""ts-h-readonly-tablica — TypeScript: readonly i płytkość ochrony

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-readonly-tablica", domain="typescript", level=4, tags=["edge", "statyczna"],
             title="TypeScript: readonly i płytkość ochrony",
             prompt=(
                 "Funkcja ma nie modyfikować przekazanej tablicy. Zapisz sygnaturę i wyjaśnij, "
                 "dlaczego to nie chroni przed zmianą zawartości obiektów w środku."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["readonly", "readonlyarray"],
                 ["płytk", "shallow"],
                 ["wewnątrz", "element", "referencj"],
                 ["kopia", "spread", "skopiuj", "deep"],
             ]),
             solution=(
                 "Sygnatura: `function f(items: readonly T[]): void` — albo `ReadonlyArray<T>`. "
                 "Ochrona jest PŁYTKA: blokuje `push`, `sort` i przypisanie elementu po indeksie, "
                 "ale obiekt WEWNĄTRZ tablicy jest tą samą REFERENCJĄ, więc zmiana jego pola "
                 "skompiluje się bez błędu. Chcesz pełnej ochrony — użyj `readonly` także w typie "
                 "ELEMENTU (albo `as const`) lub zrób KOPIĘ (spread) i pracuj na niej; przy "
                 "zagnieżdżonych strukturach potrzebna jest kopia DEEP."
             ),
             expect="""readonly T[] chroni płytko; elementy to te same referencje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopia, spread, skopiuj, deep.""")
]


def fill() -> None:
    register(_T)
