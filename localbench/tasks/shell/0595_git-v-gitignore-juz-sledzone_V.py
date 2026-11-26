"""git-v-gitignore-juz-sledzone — Git: wpis w gitignore nie działa (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='git-v-gitignore-juz-sledzone', domain='git',
             difficulty=4,
             tags=[],
             title='Git: wpis w gitignore nie działa (V)',
             prompt='Plik dopisano do pomijanych, a i tak jest w repozytorium i wraca po każdym usunięciu. Dlaczego i jak to posprzątać bez szkody dla historii?',
             max_tokens=950,
             evaluator=must_have([
                 ['już śledzon', 'juz sledzon', 'śledzon', 'sledzon', 'tracked'],
                 ['działa tylko', 'tylko dla', 'nie działa dla', 'nie dziala dla', 'dotyczy'],
                 ['rm --cached', 'git rm', 'cached'],
                 ['commit', 'zacommituj', 'zatwierdz', 'zacommitow'],
             ]),
             solution='Wpis w gitignore DZIAŁA TYLKO dla plików jeszcze nieśledzonych: jeśli plik JUŻ ŚLEDZONY trafił do repozytorium, reguła jest ignorowana — Git ma go w indeksie i dalej porównuje zmiany. Dlatego usunięcie pliku z dysku nie pomaga, a `git pull` go przywraca. Sprzątanie: `git rm --cached <plik>` usuwa go z INDEKSU, zostawiając na dysku, i dopiero ten stan trzeba ZACOMMITOWAĆ — od tego commita plik znika z repozytorium, ale zostaje lokalnie i przestaje być śledzony. Historia wcześniejszych wersji pozostaje; jeśli plik zawierał sekrety, samo usunięcie nie wystarcza — trzeba wyczyścić historię i unieważnić klucze.',
             expect='Wpis w gitignore DZIAŁA TYLKO dla plików jeszcze nieśledzonych: jeśli plik JUŻ ŚLEDZONY trafił do repozytorium, reguła jest ignorowana — Git ma go w indeksie i dalej porównuje zmiany.')
]


def fill() -> None:
    register(_T)
