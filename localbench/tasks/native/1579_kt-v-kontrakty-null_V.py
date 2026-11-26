"""kt-v-kontrakty-null — Kotlin: `!!` ukrywa brak wartości (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kt-v-kontrakty-null', domain='kotlin',
             difficulty=4,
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
             expect='Operator !! mówi kompilatorowi „uwierz mi, tu nie ma null” — i przenosi sprawdzenie na czas działania, gdzie kończy się wyjątkiem.')
]


def fill() -> None:
    register(_T)
