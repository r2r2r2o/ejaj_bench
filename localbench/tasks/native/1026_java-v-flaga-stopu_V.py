"""java-v-flaga-stopu — Java: wątek nie widzi, że ma przestać

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-flaga-stopu", domain="java", difficulty=4,
             title="Java: wątek nie widzi, że ma przestać",
             prompt=(
                 "Wątek roboczy sprawdza w pętli pole logiczne i kończy pracę dopiero po "
                 "restarcie procesu. Wyjaśnij, dlaczego nie widzi zmiany, i jak to naprawić bez "
                 "kosztownej synchronizacji całości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["widocznoś", "widocznos", "visibility", "pamięc podręczn", "pamiec podreczn", "rejestr"],
                 ["volatile", "ulotn", "barier", "ogrodzen", "flus"],
                 ["kompilator", "optymalizacj", "hoist", "wyniesion", "raz odczyt", "cache"],
                 ["atomow", "atomic", "synchroniz", "lock", "bariera"],
             ]),
             solution=(
                 "Brakuje WIDOCZNOŚCI: każdy wątek może trzymać zmienną w REJESTRZE albo w "
                 "PAMIĘCI PODRĘCZNEJ i nie musi jej odczytywać ponownie. Kompilator dodatkowo "
                 "wykonuje OPTYMALIZACJĘ i WYNOSI odczyt przed pętlę, więc wątek kręci się na "
                 "starej wartości. Rozwiązanie: oznaczyć pole jako VOLATILE — wymusza odczyt z "
                 "pamięci i ustanawia BARIERĘ; nie daje jednak atomowości złożonych operacji. "
                 "Gdy potrzebny jest licznik albo warunkowa aktualizacja, użyć typu ATOMICznego "
                 "albo SYNCHRONIZACJI na małym fragmencie, a nie na całej pętli."
             ),
             expect="Brak widoczności i wyniesienie odczytu; volatile daje widoczność, atomic dla złożonych.")
]


def fill() -> None:
    register(_T)
