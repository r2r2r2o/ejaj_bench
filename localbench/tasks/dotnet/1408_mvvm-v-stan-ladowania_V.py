"""mvvm-v-stan-ladowania — MVVM: interfejs pozwala klikać w trakcie ładowania

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-stan-ladowania", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: interfejs pozwala klikać w trakcie ładowania",
             prompt=(
                 "W trakcie pobierania danych użytkownik może uruchamiać akcje i wysyłać "
                 "operacje, co kończy się podwójnym zapisem. Wyjaśnij, jak opisać to w warstwie "
                 "prezentacji, żeby ekran sam się zabezpieczał."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stan", "status", "tryb", "faza", "etap"],
                 ["zajęty", "zajety", "busy", "ładowani", "ladowani", "toczy", "w trakcie", "w toku"],
                 ["warunek", "dostępnośc", "dostepnosc", "canexecut", "zablokuj", "wyłącz", "wylacz"],
                 ["jeden", "spójn", "spojn", "z jednego miejsca", "wynika", "pochodn", "wyliczan", "wyliczan"],
             ]),
             solution=(
                 "Stan pracy trzeba wyeksponować jako część modelu widoku — nie wystarczy "
                 "lokalna zmienna w metodzie obsługi. Najprościej: właściwość „ZAJĘTY” (albo "
                 "FAZA), która jest prawdą w TRAKCIE operacji. Dostępność wszystkich akcji, "
                 "które nie mogą działać równolegle, musi WYNIKAĆ z tego samego WARUNKU — wtedy "
                 "interfejs sam wyłącza przyciski i nie trzeba pamiętać o każdym z osobna. "
                 "Uwaga na wznowienie: stan trzeba wyłączyć także przy BŁĘDZIE, nie tylko przy "
                 "sukcesie, inaczej interfejs zostaje zablokowany na zawsze — najczęstszy błąd "
                 "polega na ustawianiu stanu w ścieżce szczęśliwej. Jeżeli operacje mogą być "
                 "współbieżne, potrzebny LICZNIK aktywnych zadań, a nie jedna flaga logiczna."
             ),
             expect="Właściwość zajętości jako źródło dostępności akcji; wyłączać także przy błędzie, licznik przy współbieżności.")
]


def fill() -> None:
    register(_T)
