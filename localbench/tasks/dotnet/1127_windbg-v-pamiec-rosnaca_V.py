"""windbg-v-pamiec-rosnaca — WinDbg: pamięć rośnie z godziny na godzinę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-pamiec-rosnaca", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: pamięć rośnie z godziny na godzinę",
             prompt=(
                 "Proces zajmuje coraz więcej pamięci, aż zostaje zrestartowany. Opisz, jak w "
                 "debuggerze podejść do takiego problemu i co pozwala odróżnić dwa różne rodzaje "
                 "przyczyn."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["sterta", "heap", "alokacj", "obiekt", "typ", "rozmiar"],
                 ["statystyk", "podsumowan", "zestawien", "grupowan", "najwięcej", "najwiecej"],
                 ["uchwyt", "handle", "uchwyt", "zasob", "zwalnian", "zwolnien", "wyciek"],
                 ["narast", "wzrost", "przyrost", "porownan", "porownan", "dwa zrzuty", "dwóch zrzutów", "dwoch zrzutow"],
             ]),
             solution=(
                 "Zacząć od STATYSTYK STERTY: podsumowanie według TYPÓW z liczbą i ROZMIAREM "
                 "obiektów pokazuje, co dominuje i rośnie. Potem PORÓWNANIE DWÓCH ZRZUTÓW z "
                 "odstępem czasu: PRZYROST według typu wskazuje sprawcę WZROSTU, a nie tylko "
                 "największego konsumenta. Drugi, odrębny rodzaj przyczyny to WYCIEK ZASOBÓW "
                 "poza stertą — UCHWYTY i obiekty systemowe: wtedy sterta wygląda niewinnie, a "
                 "rośnie liczba UCHWYTÓW/ZASOBÓW i trzeba je zliczyć według typu. Dopiero mając "
                 "typ i wzorzec, przegląda się obiekty i ścieżki, które je trzymają. Wniosek: "
                 "najpierw ZESTAWIENIE i GRUPOWANIE, nie przeglądanie pojedynczych obiektów."
             ),
             expect="Statystyki sterty według typów, porównanie dwóch zrzutów; odróżnić wyciek na stercie od wycieku uchwytów/zasobów.")
]


def fill() -> None:
    register(_T)
