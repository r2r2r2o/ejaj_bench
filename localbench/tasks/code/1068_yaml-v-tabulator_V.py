"""yaml-v-tabulator — YAML: tabulator psuje dokument (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='yaml-v-tabulator', domain='yaml',
             difficulty=4,
             tags=[],
             title='YAML: tabulator psuje dokument (V)',
             prompt='Plik YAML w edytorze wygląda poprawnie, a parser zgłasza błąd wcięcia. Winne są znaki, których nie widać. Co to takiego i jak to naprawić hurtowo?',
             max_tokens=950,
             evaluator=must_have([
                 ['tabulator', 'tab', '\\t'],
                 ['spacj', 'spacja', 'odstęp', 'odstep'],
                 ['niedozwolon', 'nie wolno', 'zakazan', 'błąd wcięcia', 'blad wciecia'],
                 ['zamień', 'zamien', 'konwertuj', 'rozwiń', 'rozwin'],
             ]),
             solution='W YAML TABULATOR jest ZAKAZANY jako wcięcie składniowe: zamiast niego używaj SPACJI. ZAMIEŃ tylko tabulatory pełniące rolę wcięcia, zachowując tabulatory będące treścią cytowanych lub blokowych wartości. Dla wielu plików użyj narzędzia rozpoznającego kontekst lub sprawdzonego przeglądu, nie globalnego zastępowania. Ustaw edytor na spacje, a wynik sprawdź parserem i porównaj dane.',
             expect='Tabulator jest niedozwolony jako wcięcie. Zamień tylko taby wcięcia na spacje, zachowaj wartości skalarne i zweryfikuj wynik.')
]


def fill() -> None:
    register(_T)
