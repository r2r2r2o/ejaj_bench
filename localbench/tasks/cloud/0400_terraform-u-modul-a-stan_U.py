"""terraform-u-modul-a-stan — Terraform: przeniesienie zasobu do modułu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='terraform-u-modul-a-stan', domain='terraform',
             difficulty=5,
             tags=[],
             title='Terraform: przeniesienie zasobu do modułu (U)',
             prompt='Zasób jest przenoszony z konfiguracji głównej do modułu. Plan pokazuje usunięcie i utworzenie od nowa, choć nazwa zasobu się nie zmieniła. Jak przenieść go bez zniszczenia?',
             max_tokens=1100,
             evaluator=must_have([
                 ['moved', 'instrukcja `moved`'],
                 ['adres w stanie', 'adres', 'module.'],
                 ['pusty', 'plan powinien być pusty', 'plan powinien byc pusty'],
                 ['zachowany', 'pozostaje zachowany', 'pozostaje', 'istniejący'],
             ]),
             solution='Terraform identyfikuje zasób przez ADRES w stanie, a przeniesienie do modułu zmienia adres (dochodzi prefiks module.…). Bez informacji o przeniesieniu plan widzi dwa niezależne zasoby: stary do usunięcia i nowy do utworzenia, więc chce ZNISZCZYĆ istniejący. Rozwiązanie w nowszych wersjach: instrukcja `moved` w konfiguracji, która mapuje stary adres na nowy i jest odtwarzalna w kodzie. Alternatywa: `terraform state mv` na STANIE, ale to operacja ręczna i nie trafia do repozytorium. Po przeniesieniu plan powinien być pusty, co potwierdza, że adres jest tylko etykietą, a zasób pozostaje ZACHOWANY.')
]


def fill() -> None:
    register(_T)
