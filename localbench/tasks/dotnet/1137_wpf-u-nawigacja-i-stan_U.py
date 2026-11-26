"""wpf-u-nawigacja-i-stan — WPF: stan ekranów gubi się przy przełączaniu widoków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-u-nawigacja-i-stan", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: stan ekranów gubi się przy przełączaniu widoków",
             prompt=(
                 "Aplikacja przełącza ekrany, ale po powrocie filtry i rozwinięcia są "
                 "wyzerowane, a dane pobierane od nowa. Opisz, jak zorganizować to, co ma "
                 "przetrwać przełączenie, i jak zarządzać życiem poszczególnych ekranów."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan", "zapamiętan", "zapamietan", "przechowywan", "utrzyman"],
                 ["model", "viewmodel", "danych", "warstw", "oddziel", "wlasciwosc"],
                 ["cykl", "życia", "zycia", "utworzen", "odtworzen", "cache", "bufor", "trzyman"],
                 ["ład", "lad", "odśwież", "odswiez", "ponown", "raz", "leniw"],
                 ["nawigacj", "przełączan", "przelaczan", "widok", "ekran", "zakres"],
             ]),
             solution=(
                 "Stan powinien mieszkać w MODELU WIDOKU (albo szerzej: w WARSTWIE stanu), a nie "
                 "w kontrolkach: WTEDY przełączanie WIDOKÓW go nie gubi, bo nowy widok wiąże się "
                 "z tym samym modelem. Drugi element to CYKL ŻYCIA: decyzja, czy widok/model jest "
                 "TWORZONY za każdym razem, czy TRZYMANY w BUFORZE/CACHE przez czas życia "
                 "NAWIGACJI. Trzeci: ŁADOWANIE DANYCH — raz na wejście albo LENIWE, z jawnym "
                 "odświeżeniem, zamiast przy każdym powrocie. Czwarty: ZAKRES stanu — co jest "
                 "wspólne dla aplikacji, co dla ekranu, a co dla okna dialogowego. Wniosek: "
                 "problemy z „gubieniem się” stanu biorą się z trzymania go w miejscu o krótkim "
                 "ŻYCIU i z braku jawnej decyzji o ODTWORZENIU."
             ),
             expect="Stan w modelu widoku, jawny cykl życia i bufor widoków, ładowanie raz/leniwie, wyraźny zakres stanu.")
]


def fill() -> None:
    register(_T)
