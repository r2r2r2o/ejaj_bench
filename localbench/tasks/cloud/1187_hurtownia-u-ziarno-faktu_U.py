"""hurtownia-u-ziarno-faktu — Hurtownia: ziarno faktu i podwójne liczenie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-ziarno-faktu", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: ziarno faktu i podwójne liczenie (ultra hard)",
             prompt=(
                 "Tabela faktów `sprzedaz` ma ziarno: jeden wiersz = jedna pozycja "
                 "dokumentu. Ktoś dołączył do niej tabelę `dokument` (nagłówek z kwotą "
                 "całkowitą) i zsumował kolumnę `kwota_dokumentu`.\n"
                 "a) Dlaczego wynik jest zawyżony? Podaj mechanizm.\n"
                 "b) Jak wykryć taki błąd na danych? Podaj konkretne zapytanie/liczbę.\n"
                 "c) Jak zbudować raport poprawnie?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wielokrotn", "kilka razy", "tyle razy ile pozycji", "duplikacj"],
                 ["join", "złączeni", "zlaczeni", "dołączeni", "dolaczeni"],
                 ["count", "distinct", "liczba pozycji", "porównaj", "porownaj", "sume pozycji"],
                 ["nagłówk", "naglowk", "osobna tabela", "dimension", "osobn"],
                 ["pozycj", "na poziomie pozycji", "ziarno"],
                 ["agregacj", "grupowani", "grupując", "grupujac", "najpierw zsumuj"],
             ]),
             solution=(
                 'a) Dołączenie nagłówka do tabeli pozycji rozmnaża wiersz nagłówka przez '
                 'liczbę pozycji — kwota dokumentu jest liczona tyle razy, ile pozycji '
                 '(fan-out).\n'
                 'b) Wykrycie: porównaj `SUM(kwota_dokumentu)` z `SUM(kwota_pozycji)` '
                 'albo policz `COUNT(*)` vs `COUNT(DISTINCT id_dokumentu)` — jeżeli suma '
                 'po joinie jest wielokrotnością sumy z nagłówka, to fan-out.\n'
                 'c) Poprawnie: agreguj na poziomie ziarna (suma pozycji), a kwotę '
                 'nagłówka trzymaj w osobnej tabeli i łącz dopiero po agregacji; albo '
                 'użyj `SUM(DISTINCT ...)` tylko jeśli wiesz, że to bezpieczne.'
             ),
             expect="Fan-out nagłówka przez pozycje; wykrycie COUNT vs COUNT(DISTINCT); agregacja na ziarnie.")
]


def fill() -> None:
    register(_T)
