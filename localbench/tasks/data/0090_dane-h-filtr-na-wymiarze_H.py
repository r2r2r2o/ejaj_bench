"""dane-h-filtr-na-wymiarze — Dane: filtr na wymiarze a liczba wierszy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

def _filtr_kwoty_eval():
    """Dwa mechanizmy; heurystyka tekstowa nie jest dowodem poprawności SQL."""
    signed = must_have([
        ['ujemn', 'minus', '-90', 'zwrot', 'korekt'],
        ['usun', 'usuw', 'odrzuc', 'wyklucz', 'poza warszaw', 'bez krakowa'],
        ['100', 'suma wzr', 'suma rośnie', 'suma rosnie', 'większa suma', 'wieksza suma'],
        ['wiersz', 'rekord', 'przykład', 'przyklad'],
    ])
    join = must_have([
        ['powiela', 'zwielokrotn', 'duplik'],
        ['join', 'złączen', 'zlaczen'],
        ['wymiar', 'klient'],
        ['zmian', 'inny plan', 'inna kwerend', 'innego zapytan', 'różne zapytan', 'rozne zapytan'],
    ])
    def _ev(text, reference=''):
        return max((signed(text, reference), join(text, reference)), key=lambda x: x[0])
    _ev.requires = signed.requires
    return _ev

_T: list[Task] = [
    Task(key='dane-h-filtr-na-wymiarze', domain='dane', difficulty=3, tags=["edge"],
             title='Dane: filtr na wymiarze a liczba wierszy (H)',
             prompt='Raport sprzedaży po filtrze „klienci z Warszawy” pokazuje MNIEJ wierszy, ale suma kwot jest większa niż bez filtra. Jak to możliwe?',
             max_tokens=900,
             evaluator=_filtr_kwoty_eval(),
             solution='Kwoty mogą być ujemne, np. zwrot lub korekta: Warszawa 100, Kraków -90. Bez filtra dwa wiersze dają sumę 10; filtr usunął ujemną kwotę i zostawił jeden wiersz oraz sumę 100. Jeśli wszystkie kwoty są nieujemne, sam filtr identycznego zbioru po złączeniu nie może zwiększyć sumy. Wtedy sprawdź, czy zmieniło się zapytanie lub JOIN: inny join może powielać fakty wskutek wielu wersji wymiaru. Porównaj plany, klucze i liczności; nie traktuj COUNT(DISTINCT id) jako automatycznej naprawy błędnej sumy.',
             expect='Ujemne kwoty usunięte przez filtr mogą podwyższyć sumę; przy nieujemnych kwotach sam filtr tego nie zrobi, więc zbadaj zmiany zapytania i złączeń.')
]


def fill() -> None:
    register(_T)
