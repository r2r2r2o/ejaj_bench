"""hurtownia-h-scd2 — Hurtownia: SCD typ 2 (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-scd2", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 2 (hard)",
             prompt=(
                 "Klient zmienił adres. W hurtowni chcesz zachować HISTORIĘ przypisań "
                 "klienta do adresu, żeby raporty za poprzednie lata pokazywały stary adres.\n"
                 "Opisz kolumny, które trzeba dodać do wymiaru, i jak oznaczyć aktualny wiersz."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["valid_from", "data od", "obowiązuje od", "obowiazuje od", "ważny od"],
                 ["valid_to", "data do", "obowiązuje do", "obowiazuje do", "ważny do"],
                 ["aktualn", "current", "bieżąc", "biezac", "null", "flag"],
                 ["klucz", "key", "surrogate", "naturaln"],
             ]),
             solution=(
                 'To SCD typ 2: do wymiaru dodajesz `valid_from` i `valid_to` (zakres '
                 'obowiązywania wiersza) oraz flagę `is_current` (albo `valid_to = NULL`). '
                 'Zmiana adresu zamyka stary wiersz (valid_to = dziś, is_current = 0) '
                 'i wstawia nowy. Klucz biznesowy (naturalny) się powtarza, więc wymiar '
                 'potrzebuje klucza technicznego (surrogate key) — inaczej fakt nie wskaże, '
                 'której wersji dotyczy.'
             ),
             expect="valid_from/valid_to + flaga is_current; klucz techniczny zamiast naturalnego.")
]


def fill() -> None:
    register(_T)
