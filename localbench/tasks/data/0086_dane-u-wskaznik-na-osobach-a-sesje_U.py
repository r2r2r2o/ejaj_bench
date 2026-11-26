"""dane-u-wskaznik-na-osobach-a-sesje — Dane: konwersja liczona na sesjach, decyzja o osobach (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-u-wskaznik-na-osobach-a-sesje", domain="dane",
             difficulty=5,
             title="Dane: konwersja liczona na sesjach, decyzja o osobach (U)",
             prompt=(
                 "Raport pokazuje, że konwersja wzrosła z 2% do 4%, więc firma zwiększa budżet "
                 "na kampanię. Po miesiącu przychód spadł. Dane: liczba sesji wzrosła trzykrotnie, "
                 "a użytkowników przybyło niewielu; konwersję liczy się jako zamówienia / sesje. "
                 "Co przeoczono?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["sesje", "sesjach", "sesja"],
                 ["na osob", "na osobę", "unikaln", "jedna osoba", "jednej osoby"],
                 ["mianownik", "inna jednostka", "różne mianownik", "rozne mianownik", "nie ta sama"],
                 ["wielokrotn", "kilka razy", "te same osoby", "powracaj", "ponownie"],
                 ["przychod", "wartosc zamow", "koszt klienta", "cac", "roas"],
             ]),
             solution=(
                 "Konwersja liczy się jako zamówienia / SESJE, a decyzję podjęto o LICZBIE "
                 "UŻYTKOWNIKÓW i pieniądzach — to INNA JEDNOSTKA. Wzrost sesji trzykrotny przy "
                 "niewielkim wzroście użytkowników oznacza, że TE SAME OSOBY generują WIELE "
                 "SESJI (powracają, kampania je „łapie” wielokrotnie), a konwersja na sesję może "
                 "wręcz wzrosnąć, gdy więcej sesji pochodzi od osób już zdecydowanych. "
                 "Zwiększanie budżetu na podstawie takiej miary prowadzi do kupowania "
                 "powtórnych odwiedzin, nie nowych klientów — stąd spadek PRZYCHODU przy rosnących "
                 "kosztach. Poprawne miary: konwersja na UŻYTKOWNIKA (zamówienia / unikalne "
                 "osoby), koszt pozyskania klienta, wartość zamówienia i przychód na sesję — "
                 "wszystkie w MIANOWNIKU zgodnym z decyzją, którą podejmujesz. Zasada ogólna: "
                 "MIANOWNIK decyduje o znaczeniu wskaźnika; jeśli mierzysz SESJE, a decydujesz o "
                 "OSOBACH, mierzysz coś innego niż myślisz. Dodatkowo: przed porównaniem "
                 "okresów trzeba sprawdzić, czy nie zmieniła się definicja sesji albo sposób "
                 "atrybucji — to najczęstsza przyczyna cudownych wzrostów konwersji."
             ),
             expect="Konwersja na sesje ≠ na osoby: te same osoby generowały wiele sesji. "
                    "Mierzyć na użytkowniku, przychód i koszt klienta.")
]


def fill() -> None:
    register(_T)
