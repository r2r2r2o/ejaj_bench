# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-v-kontrakty-null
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""kt-v-kontrakty-null — Kotlin: `!!` ukrywa brak wartości (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kt-v-kontrakty-null', domain='kotlin',
             level=5,
             tags=[],
             title='Kotlin: `!!` ukrywa brak wartości (V)',
             prompt='Kod kompiluje się z operatorem `!!`, a w czasie działania wybucha wyjątkiem w miejscu, które „nie może się zdarzyć”. Jak zaprojektować to bez operatora i czym zastąpić?',
             max_tokens=950,
             evaluator=must_have([
                 ['!!', 'non-null', 'non null'],
                 ['null', 'brak wartości', 'brak wartosci'],
                 ['?.', 'elvis', '?:'],
                 ['wymagaj', 'walidacj', 'sprawdz', 'wymagaj niepustego'],
             ]),
             solution='Operator !! mówi kompilatorowi „uwierz mi, tu nie ma null” — i przenosi sprawdzenie na czas działania, gdzie kończy się wyjątkiem. Zamiast tego: używać bezpiecznego dostępu (?.) i operatora ELVIS (?:) z sensowną wartością domyślną, a przy wejściu do funkcji WALIDOWAĆ argumenty (require/check) i zwracać błąd domenowy. Jeśli brak wartości jest normalnym stanem, ogłosić to w typie (typ z null) i obsłużyć jawnie; jeśli nie jest — wymagać niepustego typu na granicy systemu i konwertować raz. Zasada: null powinien być widoczny w typie i obsłużony w jednym miejscu, a nie ukryty wykrzyknikiem rozsianym po kodzie.',
             expect="""Operator !! mówi kompilatorowi „uwierz mi, tu nie ma null” — i przenosi sprawdzenie na czas działania, gdzie kończy się wyjątkiem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ?., elvis, ?:.""")
]


def fill() -> None:
    register(_T)
