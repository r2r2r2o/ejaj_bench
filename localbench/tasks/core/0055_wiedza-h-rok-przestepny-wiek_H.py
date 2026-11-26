"""wiedza-h-rok-przestepny-wiek — Wiedza: urodziny 29 lutego a licznik lat (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wiedza-h-rok-przestepny-wiek', domain='wiedza', difficulty=3, tags=["edge"],
             title='Wiedza: urodziny 29 lutego a licznik lat (H)',
             prompt='Ktoś urodził się 29 lutego 2000 roku. Dziś jest 28 lutego 2021. Ile razy obchodził swoje urodziny w kalendarzu? Podaj liczbę i wyjaśnij, dlaczego licznik „lat” w dokumentach bywa inny.',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć', 'piec', '5 razy', '5 uro'],
                 ['nie ma 29', 'brak 29', 'nie istnieje'],
                 ['rok przestępny', 'rok przestepny', 'co cztery lata', 'co 4 lata'],
                 ['liczy wiek', 'wiek liczy', 'pełne lata', 'pelne lata', 'rocznic'],
             ]),
             solution='Urodziny 29 lutego wypadają tylko w ROKU PRZESTĘPNYM, czyli co cztery lata: 2004, 2008, 2012, 2016 i 2020 — razem PIĘĆ razy (2020 mieści się przed 28 lutego 2021). W latach nieprzestępnych data 29 lutego po prostu NIE ISTNIEJE, więc nie ma czego obchodzić. Dokumenty i systemy liczą jednak PEŁNE LATA (wiek) od daty urodzenia, a nie liczbę urodzin — stąd różnica między „mam 21 lat” a „obchodziłem urodziny pięć razy”. Dodatkowa pułapka: rok 2000 był przestępny (podzielny przez 400), ale 1900 już nie.',
             expect='5 razy (2004, 2008, 2012, 2016, 2020); wiek w dokumentach liczy się w pełnych latach, nie w liczbie urodzin.')
]


def fill() -> None:
    register(_T)
