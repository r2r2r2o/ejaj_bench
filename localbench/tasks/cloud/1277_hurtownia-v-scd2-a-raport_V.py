"""hurtownia-v-scd2-a-raport — Hurtownia: historia zmian a raport bieżący (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='hurtownia-v-scd2-a-raport', domain='hurtownia',
             difficulty=4,
             tags=['statyczna'],
             title='Hurtownia: historia zmian a raport bieżący (V)',
             prompt='Raport po wdrożeniu historii zmian pokazuje każdy klient wielokrotnie, a sumy sprzedaży rosną. Jak przechowywana jest historia i jak zapytać o stan bieżący?',
             max_tokens=950,
             evaluator=must_have([
                 ['kilka wersji', 'wersji tego samego klienta', 'okresem obowiązywania'],
                 ['aktualn', 'bieżąc', 'biezac', 'ważn', 'wazn'],
                 ['zawyżone', 'zawyszkone', 'policzona wielokrotnie'],
                 ['aktualności', 'aktualnosci', 'wersja bieżąca', 'wersji obowiązującej'],
                 ['test kontrolny', 'liczba wierszy powinna', 'liczba transakcji'],
             ]),
             solution='Historia typu SCD (wolno zmieniające się wymiary) trzyma KILKA WERSJI tego samego klienta, każdą z okresem obowiązywania. Raport bez WARUNKU wybiera wszystkie WERSJE, więc sprzedaż zostaje policzona wielokrotnie i SUMY są ZAWYŻONE, a klient pojawia się wiele razy. Poprawnie: filtrować po AKTUALNOŚCI (wersja bieżąca, np. znacznik albo otwarty okres) albo po dacie zdarzenia — przypisać sprzedaż do wersji OBOWIĄZUJĄCEJ w dniu transakcji. Wybór zależy od pytania: „stan bieżący” wymaga filtra wersji, „stan historyczny” wymaga przypisania po dacie i OGRANICZENIA do jednego wiersza na zdarzenie. Test kontrolny: liczba wierszy powinna się zgadzać z liczbą transakcji.',
             expect='Historia typu SCD (wolno zmieniające się wymiary) trzyma KILKA WERSJI tego samego klienta, każdą z okresem obowiązywania.')
]


def fill() -> None:
    register(_T)
