"""hurtownia-h-scd1-vs-scd2 — Hurtownia: SCD typ 1 vs typ 2 (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-scd1-vs-scd2", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 1 vs typ 2 (hard)",
             prompt=(
                 "Klient zmienił nazwę firmy. Kiedy stosujesz SCD typ 1, a kiedy typ 2? "
                 "Podaj konsekwencje dla raportów historycznych."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nadpisuje w miejscu', 'nadpisanie w miejscu', 'nadpisuje wartość', 'nadpisuje wartosc'],
                 ['nowy wiersz', 'nowym wierszem', 'dopisuje wiersz', 'kolejna wersja', 'kolejną wersję'],
                 ['klucz surogat', 'surrogate', 'klucz sztuczn', 'surogat'],
                 ['stan na dzień', 'stan na dzien', 'wersja obowiązująca', 'wersja obowiazujaca'],
                 ['literówk', 'literowk', 'korekt', 'poprawka', 'literowka'],
             ]),
             solution=(
                 "Typ 1 nadpisuje w miejscu — nadpisuje wartość atrybutu bez historii, prosty i szybki, ale traci "
                 "przeszłość (przeszłe raporty pokażą nową nazwę). Typ 2 dopisuje nowy wiersz "
                 "wersji z okresem ważności (od–do) i flagą bieżącego, więc historia zostaje, "
                 "ale wymaga klucza surogatowego, żeby fakt wskazywał właściwą wersję. Wybór: "
                 "typ 2, gdy raporty muszą pokazywać stan na dzień; typ 1 przy czysto "
                 "korektowych zmianach (literówka)."
             ),
             expect="Typ 1 nadpisuje (brak historii), typ 2 wersjonuje z okresem i kluczem surogatem.")
]


def fill() -> None:
    register(_T)
