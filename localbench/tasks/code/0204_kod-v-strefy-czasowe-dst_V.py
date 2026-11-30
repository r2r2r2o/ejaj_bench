# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-v-strefy-czasowe-dst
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
"""kod-v-strefy-czasowe-dst — Kod: czas letni gubi godzinę (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-v-strefy-czasowe-dst', domain='kod',
             level=5,
             tags=[],
             title='Kod: czas letni gubi godzinę (V)',
             prompt='Aplikacja liczy termin ważności jako „data utworzenia + 30 dni” w czasie lokalnym. Dwa razy w roku terminy przesuwają się o godzinę, a raz zdarza się termin o dzień wcześniej. Co jest przyczyną i jak liczyć poprawnie?',
             max_tokens=950,
             evaluator=must_have([
                 ['czas letni', 'czasu letniego', 'dst', 'przejście na czas', 'przejscie na czas'],
                 ['utc', 'unix', 'epoch', 'znacznik czasu'],
                 ['stref', 'strefa', 'timezone', 'strefie'],
                 ['dzień', 'dzien', 'doba', 'dobę', 'dobe', '24 godzin', 'dni kalendarzow', '720 godzin'],
             ]),
             solution='Najpierw ustal semantykę terminu: 30 dni kalendarzowych w nazwanej strefie albo dokładnie 30 × 24 godzin. Przy kalendarzowych dniach zachowaj lokalną godzinę i określ reguły dla czasu nieistniejącego lub powtórzonego przy zmianie DST/czasu letniego. Przy czasie upływu dodaj 720 godzin do instant w UTC, a potem wyświetl w strefie. Różnica godziny może wynikać z DST; przesunięcie o dzień wymaga osobnej diagnozy kodu i konwersji, nie wynika automatycznie z DST.',
             expect='Ustal dni kalendarzowe w strefie albo 720 godzin w UTC; DST i błędy konwersji sprawdź osobno.')
]


def fill() -> None:
    register(_T)
