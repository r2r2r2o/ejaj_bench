# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=typescript-h-readonly-a-stale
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""typescript-h-readonly-a-stale — TypeScript: readonly nie chroni danych (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='typescript-h-readonly-a-stale', domain='typescript', level=4, tags=["edge"],
             title='TypeScript: readonly nie chroni danych (H)',
             prompt='Pole readonly items: string[] w interfejsie nie powstrzymało zmiany zawartości tablicy. Dlaczego i co daje realną ochronę?',
             max_tokens=900,
             evaluator=must_have([
                 ['readonly array', 'readonlyarray', 'tylko do odczytu', 'readonly nie'],
                 ['mutowaln', 'mutabiln', 'referencj', 'wskazuj'],
                 ['push', 'splice', 'sort', 'element'],
                 ['kopi', 'skopiow', 'klon', 'nową tablic', 'nowa tablic'],
             ]),
             solution='„readonly items: string[]” chroni WYŁĄCZNIE przypisanie pola (nie podmienisz referencji na inną tablicę), ale tablica pod tą referencją pozostaje MUTOWALNA: push, splice, sort i przypisanie po indeksie działają normalnie. Realną ochronę daje typ „readonly string[]” (alias ReadOnlyArray<string>), który nie ma metod mutujących i jest sprawdzany już przez kompilator; jeśli potrzebujesz niezmienności także w czasie wykonania, użyj Object.freeze (płytko!) albo nowej tablicy zamiast modyfikacji w miejscu. Reguła: przy przekazywaniu danych do funkcji przyjmuj „readonly T[]”, a przy zwracaniu KOPIUJ — [...items] — żeby nikt nie zmienił wewnętrznego stanu obiektu przez otrzymaną REFERENCJĘ.',
             expect="""readonly blokuje tylko podmianę referencji; tablica dalej jest mutowalna (push/splice). Ochrona: readonly T[] + kopiowanie przy zwrocie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: readonly array, readonlyarray, tylko do odczytu, readonly nie.""")
]


def fill() -> None:
    register(_T)
