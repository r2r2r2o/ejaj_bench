"""windbg-v-symbol-path — WinDbg: stos bez nazw funkcji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='windbg-v-symbol-path', domain='windbg',
             difficulty=4,
             tags=['statyczna'],
             title='WinDbg: stos bez nazw funkcji (V)',
             prompt='Debugger pokazuje adresy zamiast nazw funkcji, choć symbole są opublikowane. Co jest przyczyną i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['symbol', 'symbole'],
                 ['ścieżk', 'sciezk', 'path', 'pobierz', 'cache'],
                 ['wersj', 'niezgodn', 'nie pasuj', 'build'],
                 ['lr', 'rejestr', 'stos', 'inspekcj'],
             ]),
             solution='Brak NAZW funkcji to prawie zawsze problem ze ŚCIEŻKĄ symboli albo ich zgodnością z binariem. Debugger musi mieć ustawioną ścieżkę (np. serwer symboli i lokalny CACHE), a binaria muszą odpowiadać dokładnie tej WERSJI, dla której symbole opublikowano — inny BUILD i symbole są odrzucane. Drugi częsty powód: adresy na stosie nie są rozpoznane, bo wątek nie ma poprawnego kontekstu albo jest to stos wywołań w innym module. Diagnostyka: sprawdzić komunikat o ładowaniu symboli, wymusić ponowne wczytanie (reload) i porównać znacznik wersji binariów. Do ręcznego odczytu stosu używa się REJESTRÓW i wskaźników stosu (np. polecenia inspekcji stosu po adresach), ale bez symboli odczyt jest tylko zgadywaniem.',
             expect='Brak NAZW funkcji to prawie zawsze problem ze ŚCIEŻKĄ symboli albo ich zgodnością z binariem.')
]


def fill() -> None:
    register(_T)
