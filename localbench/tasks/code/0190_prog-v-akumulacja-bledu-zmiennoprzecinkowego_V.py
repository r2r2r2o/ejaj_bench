"""prog-v-akumulacja-bledu-zmiennoprzecinkowego — Programowanie: suma tysiąca liczb nie zgadza się (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-v-akumulacja-bledu-zmiennoprzecinkowego", domain="programowanie", difficulty=4,
             tags=["edge"],
             title="Programowanie: suma tysiąca liczb nie zgadza się (V)",
             prompt=(
                 "Program sumuje milion liczb zmiennoprzecinkowych i wynik różni się od "
                 "oczekiwanego w szóstym miejscu po przecinku. Dodanie tych samych liczb w innej "
                 "kolejności daje inny wynik. Wyjaśnij, dlaczego, i jak liczyć tak, żeby błąd nie "
                 "rósł."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zaokrągl", "zaokragl", "zaokrągleń", "zaokraglen", "reprezentacj", "binarn", "manti"],
                 ["kolejnoś", "kolejnos", "kolejności", "dodawania", "mniejsz", "duż", "duz"],
                 ["kahan", "kompensacj", "compensated", "par", "parzyst", "drzew", "sortowan", "rosnąc", "rosnac"],
                 ["nieasocjacyjn", "asocjac", "łączn", "laczn", "przemienn", "dokładn", "dokladn"],
                 ["epsilon", "maszyn", "błąd względn", "blad wzgledn", "precyzj", "double"],
             ]),
             solution=(
                 "Dodawanie zmiennoprzecinkowe jest NIEASOCJACYJNE: `(a+b)+c ≠ a+(b+c)`, bo każdy "
                 "wynik jest ZAOKRĄGLANY do skończonej MANTYSY. Gdy do dużej sumy dodajesz małą "
                 "liczbę, mała ginie w ZAOKRĄGLENIU — a przy miliardzie operacji te straty się "
                 "KUMULUJĄ. Dlatego KOLEJNOŚĆ (czyli kolejność DODAWANIA) zmienia wynik: suma "
                 "rosnąco od najmniejszych daje mniejszy błąd niż od największych. Metody: "
                 "sumowanie KOMPENSACYJNE (algorytm KAHANA) — przechowuje poprawkę i odejmuje ją "
                 "przy następnym dodaniu; sumowanie w DRZEWO (PARAMI), gdzie rzędy wielkości są "
                 "zbliżone; SORTOWANIE od najmniejszych. Do porównań nigdy nie używać `==`, tylko "
                 "tolerancji opartej na EPSILON MASZYNOWYM i BŁĘDZIE WZGLĘDNYM. Wartości "
                 "„dokładne” (pieniądze) trzymać w liczbach całkowitych."
             ),
             expect="Nieasocjacyjność i zaokrąglanie mantysy; kolejność dodawania ma znaczenie; "
                    "Kahan, sumowanie parami, sortowanie rosnąco, epsilon.")
]


def fill() -> None:
    register(_T)
