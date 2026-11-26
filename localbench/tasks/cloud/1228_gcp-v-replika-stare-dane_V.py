"""gcp-v-replika-stare-dane — GCP: po zapisie odczyt zwraca starą wartość

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-replika-stare-dane", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: po zapisie odczyt zwraca starą wartość",
             prompt=(
                 "Aplikacja zapisuje rekord, a chwilę później odczyt zwraca poprzednią wersję. "
                 "Po kilku sekundach dane są już właściwe. Wyjaśnij mechanizm i jak zapewnić "
                 "odczyt własnych zapisów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["replik", "opóźnien", "opoznien", "asynchroniczn", "kopi", "dogania", "lag"],
                 ["spójn", "spojn", "consistency", "ostateczn", "siln", "gwarancj"],
                 ["własnych zapisów", "wlasnych zapisow", "read-your-writes", "sesj", "token", "znacznik"],
                 ["główn", "glown", "primary", "lider", "leader", "zapisu", "zapisy"],
                 ["poziom", "poziomy", "silniejsz", "wymusz", "opcjonaln", "wybór", "wybor"],
             ]),
             solution=(
                 "Odczyt trafił na REPLIKĘ, która jeszcze nie DOGONIŁA zapisu — replikacja jest "
                 "ASYNCHRONICZNA, więc panuje SPÓJNOŚĆ OSTATECZNA, a nie SILNA. Widać to jako "
                 "LAG repliki. Gwarancja ODCZYTU WŁASNYCH ZAPISÓW wymaga jednego z trzech "
                 "rozwiązań: (1) czytać z GŁÓWNEGO węzła przez krótki czas po zapisie; (2) użyć "
                 "SESJI/TOKENU znacznika, który mówi, jak świeże dane muszą być, żeby odczyt "
                 "został obsłużony przez wystarczająco aktualną replikę; (3) podnieść POZIOM "
                 "spójności dla wybranych odczytów. Trzeba to rozstrzygnąć ŚWIADOMIE, bo "
                 "silniejsza spójność kosztuje opóźnienie i dostępność — wybiera się POZIOM, "
                 "nie „najlepszy”, tylko właściwy dla danej operacji."
             ),
             expect="Asynchroniczna replikacja i spójność ostateczna; odczyt z głównego, token sesji lub wyższy poziom spójności.")
]


def fill() -> None:
    register(_T)
