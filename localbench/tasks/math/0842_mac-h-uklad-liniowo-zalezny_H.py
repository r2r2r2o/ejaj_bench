"""mac-h-uklad-liniowo-zalezny — Macierze: wyznacznik zero i co z tego wynika (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-h-uklad-liniowo-zalezny", domain="macierze", difficulty=3,
             tags=["edge"],
             title="Macierze: wyznacznik zero i co z tego wynika (H)",
             prompt=(
                 "Układ trzech równań z trzema niewiadomymi ma macierz współczynników o "
                 "wyznaczniku zero, a wyrazów wolnych niezerowych. Student liczy dalej metodą "
                 "Cramera i dostaje konkretne liczby. Wyjaśnij, co poszło nie tak i jak opisać "
                 "zbiór rozwiązań."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cramer", "wzór cramera", "wzor cramera", "dzielimy przez zero", "dzielenie przez zero",
                  "wyznacznik główn", "wyznacznika główn"],
                 ["sprzeczn", "brak rozwiązań", "brak rozwiazan", "nie ma rozwiązania", "nie ma rozwiazania"],
                 ["rząd", "rzed", "linearnie niezależn", "linearnie niezalezn", "zależn", "zalezn"],
                 ["elastyczn", "nieskończon", "nieskonczon", "parametr", "prosta", "płaszczyzn", "plaszczyzn"],
                 ["wyznacznik", "det", "zer"],
             ]),
             solution=(
                 "WZÓR CRAMERA dzieli przez WYZNACZNIK macierzy głównej — gdy ten jest ZERO, "
                 "wzór przestaje obowiązywać, a program dzieli przez zero albo (przy zaokrągleniach) "
                 "zwraca śmieci. Wyznacznik zero znaczy, że wiersze (równania) są LINEARNIE "
                 "ZALEŻNE — RZĄD macierzy jest mniejszy niż liczba niewiadomych. Trzeba porównać "
                 "rząd macierzy współczynników z rzędem macierzy uzupełnionej: jeśli rząd "
                 "uzupełnionej jest większy, układ jest SPRZECZNY (BRAK ROZWIĄZAŃ) — jedno równanie "
                 "mówi coś sprzecznego z pozostałymi. Jeśli rzędy są równe, rozwiązań jest "
                 "NIESKOŃCZENIE WIELE i tworzą one PROSTĄ albo PŁASZCZYZNĘ (zależną od liczby "
                 "parametrów = niewiadome − rząd). Odpowiedź musi więc być zbiorem z PARAMETREM, "
                 "nie trzema liczbami."
             ),
             expect="Cramer dzieli przez zero; rząd < liczba niewiadomych; rząd uzupełnionej "
                    "większy → sprzeczny; równe → nieskończenie wiele rozwiązań z parametrem.")
]


def fill() -> None:
    register(_T)
