"""hurtownia-v-zmiana-wymiaru — Hurtownia: fakt a zmiana wymiaru (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-zmiana-wymiaru", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: fakt a zmiana wymiaru (very hard)",
             prompt=(
                 "Fakt sprzedaży zapisano 1 marca, wskazując wiersz wymiaru klienta "
                 "z adresem A. W kwietniu klient zmienił adres na B (SCD typ 2).\n"
                 "Powiedz, jaki adres pokaże raport sprzedaży marcowej i DLACZEGO to "
                 "jest poprawne — oraz kiedy byłoby to BŁĘDNE."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["adres a", "stary adres", "a —", "a,"],
                 ["klucz", "surrogate", "wskazuj", "wskaźnik", "foreign key"],
                 ["snapshot", "stan na moment", "w momencie", "historyczn"],
                 ["restatement", "przelicz", "nadpis", "aktualizacj", "zmieni historię", "zmieni historie"],
                 ["bieżąc", "aktualny adres", "gdyby raport", "jeśli wymiar nadpisany"],
             ]),
             solution=(
                 'Raport pokaże adres A, bo fakt wskazuje klucz techniczny wiersza, '
                 'który obowiązywał w marcu — to poprawny obraz stanu na moment zdarzenia '
                 '(as-of join, snapshot). BŁĘDNE byłoby, gdyby raport pokazywał bieżący '
                 'adres B (bo wtedy nadpisywałby historię), albo gdyby wymiar działał '
                 'jak SCD typ 1 (nadpisywanie) — wtedy marcowa sprzedaż nagle zmieniłaby '
                 'przypisanie.'
             ),
             expect="Adres A z klucza technicznego faktu; błędem jest nadpisywanie (SCD1).")
]


def fill() -> None:
    register(_T)
