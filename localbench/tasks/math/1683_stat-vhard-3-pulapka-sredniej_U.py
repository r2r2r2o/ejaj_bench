"""stat-vhard-3-pulapka-sredniej — Statystyka: ten sam zbiór, dwie sprzeczne średnie (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-vhard-3-pulapka-sredniej", domain="statystyka", difficulty=5,
             title="Statystyka: ten sam zbiór, dwie sprzeczne średnie (ekstremalne)",
             prompt=("Firma podaje: „nasz klient wydaje średnio 120 zł”. Analityk liczy na tych "
                     "samych danych sprzedażowych z kwartału średnią 45 zł; populacja to klienci "
                     "z co najmniej jednym zakupem. Obie liczby są poprawne przy różnych założeniach. "
                     "Wyjaśnij, jak to możliwe, i podaj, która liczba jest właściwa do pytania "
                     "„ile średnio wydaje jeden klient”."),
             max_tokens=600,
             # F0446: klientów jest MNIEJ niż transakcji, więc średnia NA KLIENTA
             # jest WIĘKSZA (120 zł), a na transakcję mniejsza (45 zł) — wzorzec
             # miał role i nierówność odwrócone. Spójne warianty alternatywne
             # (inna populacja/okno) przechodzą grupami mechanizmu.
             evaluator=must_have([
                 [["paragon", "transakcj", "zamowien", "zamówień", "rachunk"]],
                 [["klient", "osob", "kupujac", "kupując", "kupujacy", "kupujący"]],
                 [["mianownik", "dziel", "dziele", "dzielenie", "przez liczbe", "przez liczbę",
                   "na transakcj", "na klienta", "na osobe", "na osobę"]],
                 [["120 na klienta", "120 zł na klienta", "na klienta 120",
                   "120 to na klienta", "120 — na klienta", "mniejszy mianownik",
                   "mianownik mniejszy", "większa średnia", "wieksza srednia",
                   "klientów jest mniej", "klientow jest mniej",
                   "transakcji jest więcej", "transakcji jest wiecej",
                   "na klienta wypada więcej", "na klienta wypada wiecej"]],
             ]),
             expect="Różnica jest w mianowniku: 120 zł to średnia NA KLIENTA, a 45 zł to średnia "
                    "NA TRANSAKCJĘ (paragon). Klientów jest mniej niż transakcji, więc mniejszy "
                    "mianownik daje większą średnią. Do pytania „ile średnio wydaje jeden klient” "
                    "właściwe jest 120 zł — ale trzeba jawnie powiedzieć, przez co dzielimy.",
             solution="Obie liczby są poprawne, bo dzielą tę samą sumę przez inny mianownik: 120 zł "
                      "to średnia NA KLIENTA, 45 zł — NA TRANSAKCJĘ (paragon). Klientów jest mniej "
                      "niż transakcji (każdy robi co najmniej jeden zakup), więc mniejszy mianownik "
                      "daje większą średnią: 120 na klienta, 45 na paragon. Do pytania o wydatki "
                      "jednego klienta właściwe jest 120 zł; bez zdefiniowania mianownika "
                      "każda średnia jest niejednoznaczna.")
]


def fill() -> None:
    register(_T)
