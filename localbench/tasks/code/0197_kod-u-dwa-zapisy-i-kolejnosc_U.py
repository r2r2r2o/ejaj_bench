"""kod-u-dwa-zapisy-i-kolejnosc — Kod: dwa zapisy bez kolejności i zgubiona aktualizacja (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-u-dwa-zapisy-i-kolejnosc", domain="kod",
             difficulty=5,
             title="Kod: dwa zapisy bez kolejności i zgubiona aktualizacja (U)",
             prompt=(
                 "Dwa procesy aktualizują ten sam rekord: pierwszy zwiększa licznik o 1, drugi "
                 "ustawia znacznik czasu. System nie gwarantuje kolejności, a oba zapisy "
                 "przesyłają CAŁY rekord. Po serii operacji licznik jest niższy, niż powinien, "
                 "choć żaden zapis nie zwrócił błędu. Wyjaśnij mechanizm i podaj dwie poprawki "
                 "na różnych poziomach."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["nadpis", "nadpisuj", "zgubion", "zgubion", "ostatni zapis", "last write"],
                 ["odczyt", "przeczyt", "przeczytal", "wersj"],
                 ["częściow", "czesciow", "tylko zmien", "tylko zmienian", "pole", "kolumn"],
                 ["blokad", "lock", "atomow", "inkrement", "increment", "działanie atomowe", "dzialanie atomowe"],
                 ["wersjonowan", "wersjonow", "optimistic", "optymistyczn", "etag", "warunkow"],
             ]),
             solution=(
                 "To ZGUBNIONA AKTUALIZACJA (lost update). Proces A ODCZYTUJE rekord (licznik 5), "
                 "proces B odczytuje ten sam rekord (licznik 5), A zapisuje 5 + 1 = 6, a B "
                 "zapisuje SWÓJ pełny obraz — licznik 5 plus znacznik czasu. Ostatni ZAPIS "
                 "NADPISUJE pierwszy w całości, bo przenosi także stare pole licznika. Żaden "
                 "proces nie dostał błędu: oba zapisy się udały, tylko jeden z nich unieważnił "
                 "pracę drugiego. Dwie poprawki na różnych poziomach: (1) na poziomie "
                 "WARSTWY DANYCH — zapisywać tylko ZMIENIONE POLA (częściowa aktualizacja, "
                 "`UPDATE ... SET licznik = licznik + 1`) albo wykonać inkrementację jako "
                 "DZIAŁANIE ATOMICZNE (inkrement w bazie, `INCR` w Redisie), ewentualnie pod "
                 "BLOKADĄ — wtedy operacja jest niedzielna; (2) na poziomie kontroli "
                 "współbieżności — WERSJONOWANIE (OPTYMISTYCZNE): rekord dostaje numer wersji "
                 "lub ETag, zapis jest WARUNKOWY („zapisz tylko jeśli wersja nadal = 3”), a "
                 "nieudany warunek zwraca błąd i każę odczytać dane ponownie. Pierwsza poprawka "
                 "usuwa przyczynę (pełny obraz nie jest potrzebny), druga dodaje wykrywanie "
                 "konfliktów, które są nieuniknione choćby przy niezależnych polach. Uwaga: "
                 "kolejność operacji nie jest tu problemem samym w sobie — problemem jest "
                 "założenie, że zapis całego rekordu jest bezpieczny, gdy nikt nie pilnuje "
                 "wersji."
             ),
             expect="Lost update: pełny zapis nadpisuje cudze pole. Częściowa aktualizacja / "
                    "atomowa inkrementacja i wersjonowanie warunkowe.")
]


def fill() -> None:
    register(_T)
