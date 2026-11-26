"""rx-v-zachlanne-a-leniwe — Regex: zachłanne i leniwe dopasowanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rx-v-zachlanne-a-leniwe', domain='regex',
             difficulty=4,
             tags=[],
             title='Regex: zachłanne i leniwe dopasowanie (V)',
             prompt='Wzorzec `<.*>` na tekście `<a><b>` dopasowuje całość, a nie dwa znaczniki. Wyjaśnij dlaczego i podaj dwa sposoby naprawy.',
             max_tokens=950,
             evaluator=must_have([
                 ['zachłann', 'zachlann', 'greedy', 'jak najwięcej', 'maksymaln'],
                 ['leniw', 'lazy', 'niechętn', 'niechet', 'jak najmniej', 'minimaln'],
                 ['*?', '+?', '??', 'kwantyfikator leniwy', 'kwantyfikator leniwy'],
                 ['[^>]', '[^]', 'klasa negacji', 'negacji `[^'],
             ]),
             solution='Kwantytator domyślnie jest ZACHŁANNY: próbuje dopasować JAK NAJWIĘCEJ znaków, więc `.*` pożera `<a><b>` do samego końca, a potem cofa się tylko tyle, ile trzeba, by dopasować ostatnie `>` — stąd jeden wielki wynik zamiast dwóch. Dwa sposoby naprawy: (1) kwantyfikator LENIWY, czyli `*?` / `+?` / `??` — dopasowuje JAK NAJMNIEJ znaków, więc kończy się na pierwszym `>`; (2) użycie KLASY NEGACJI `[^>]*`, która w ogóle nie pozwala przekroczyć znaku kończącego. Wariant z klasą negacji jest zwykle szybszy i odporniejszy na katastroficzne cofanie. Uwaga: dla zagnieżdżonych struktur regex nie wystarcza — potrzebny parser, bo HTML i XML nie są językami regularnymi.',
             expect='Kwantytator domyślnie jest ZACHŁANNY: próbuje dopasować JAK NAJWIĘCEJ znaków, więc `.*` pożera `<a><b>` do samego końca, a potem cofa się tylko tyle, ile trzeba, by dopasować ostatnie `>` — stąd jeden wielki wynik zamiast dwóch.')
]


def fill() -> None:
    register(_T)
