"""pg-v-autovacuum-blokada — PostgreSQL: autovacuum nie nadąża po masowym usuwaniu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pg-v-autovacuum-blokada', domain='postgres',
             difficulty=4,
             tags=[],
             title='PostgreSQL: autovacuum nie nadąża po masowym usuwaniu (V)',
             prompt='Po usunięciu większości wierszy tabela zajmuje tyle samo miejsca, zapytania zwalniają, a pliki rosną. Co robi autovacuum i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['autovacuum', 'vacuum'],
                 ['martw', 'martwe wiersze', 'dead tuple', 'nieużytk'],
                 ['bloat', 'rozmiar', 'puchnie', 'nie zwraca miejsca', 'nie zwraca miejsca'],
                 ['full', 'przebudow', 'przebuduj', 'pg_repack'],
             ]),
             solution='Usunięcie wierszy w PostgreSQL nie zwalnia miejsca — oznacza je jako MARTWE. Odzyskiwanie przestrzeni i aktualizację statystyk robi AUTOVACUUM, ale przy masowym usuwaniu nie nadąża (albo jest wyłączone dla tabeli), więc pliki rosną i powstaje BLOAT — tabela puchnie, a skany czytają martwe wiersze, stąd spadek wydajności. Naprawa: uruchomić VACUUM (zwalnia miejsce do ponownego użycia w obrębie tabeli), a gdy plik ma się faktycznie zmniejszyć — VACUUM FULL (blokuje tabelę, przepisuje ją od zera) albo narzędzie do przebudowy online (pg_repack). Dodatkowo urealnić progi autovacuum (skala przy dużych tabelach) i sprawdzić, czy nie trzyma blokady długotrwała transakcja, która uniemożliwia sprzątanie.',
             expect='Usunięcie wierszy w PostgreSQL nie zwalnia miejsca — oznacza je jako MARTWE.')
]


def fill() -> None:
    register(_T)
