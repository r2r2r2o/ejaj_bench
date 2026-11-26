"""android-h-obrot-ekranu — Android: obrót ekranu gubi stan

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-obrot-ekranu", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: obrót ekranu gubi stan",
             prompt=(
                 "Po obróceniu telefonu formularz jest pusty, choć użytkownik wpisał dane. "
                 "Wyjaśnij mechanizm i podaj dwa sposoby zachowania stanu."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["odtworz", "odtworzenie", "recreate", "rekreacj", "zniszcz"],
                 ["saveinstancestate", "onsaveinstancestate", "bundle"],
                 ["viewmodel", "view model", "przetrwa", "przetrwanie"],
                 ["configchanges", "konfiguracj", "orientation", "zablokow"],
             ]),
             solution=(
                 "Obrót to zmiana KONFIGURACJI, więc system ZNISZCZA i ODTWARZA Activity — pola "
                 "widoków startują od zera. Sposób pierwszy: zapisać stan w ONSAVEINSTANCESTATE "
                 "(BUNDLE) i odtworzyć w onCreate/onRestoreInstanceState; nadaje się do małych "
                 "danych. Sposób drugi: trzymać dane w VIEWMODEL, który PRZETRWA rekreację, i "
                 "obserwować je w widoku. Obejściem (nie zalecanym) jest CONFIGCHANGES w "
                 "manifeście, które w ogóle blokuje odtworzenie."
             ),
             expect="Activity jest odtwarzana; Bundle albo ViewModel zachowują stan.")
]


def fill() -> None:
    register(_T)
