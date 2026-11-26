"""bledy-v-zegar-monotoniczny-i-logi — Błędy: log z ujemnym czasem i zagubiona przyczyna (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import time

_T: list[Task] = [
    Task(key="bledy-v-zegar-monotoniczny-i-logi", domain="bledy",
             difficulty=4,
             title="Błędy: log z ujemnym czasem i zagubiona przyczyna (V)",
             prompt=(
                 "W logu zdarzeń jeden wpis ma czas wcześniejszy niż poprzedni, a inny różnicę "
                 "–3600 sekund. Aplikacja liczy czasy przez zegar systemowy, a serwery "
                 "synchronizują się przez NTP. Po awarii nie da się odtworzyć kolejności zdarzeń. "
                 "Wyjaśnij przyczynę i co zmienić, żeby kolejność była zawsze odtwarzalna."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["przestaw", "przeskok", "korekt", "odchylen", "odchylenie"],
                 ["monotoniczn", "monotoniczn", "monotonic", "clock_gettime", "monotonic clock"],
                 ["zegar ścienny", "zegara ściennego", "zegarze ściennym", "wall clock", "wall-clock"],
                 ["uporządk", "uporzadk", "sekwencj", "licznik", "lamport"],
                 ["epoch", "nanosekund", "instant", "identyfikator zdarzenia", "numer"],
             ]),
             solution=(
                 "Wina leży w użyciu ZEGARA ŚCIENNEGO (systemowego) do pomiaru kolejności i "
                 "odstępów. Ten zegar nie jest monotoniczny: NTP może go PRZESTAWIĆ w obie "
                 "strony, żeby zsynchronizować serwer z czasem odniesienia, a przy dużym "
                 "odchyleniu robi to skokiem. Stąd ujemna różnica i wpisy „z przyszłości” — "
                 "czas się cofnął, a log tego nie wie. Do mierzenia upływu czasu i kolejności "
                 "służy ZEGAR MONOTONICZNY (`clock_gettime(CLOCK_MONOTONIC)` w C, `time."
                 "monotonic()` / `time.monotonic_ns()` w Pythonie, `System.nanoTime` w Javie): "
                 "jego wartości nigdy nie maleją i nie podlegają KOREKCIE NTP, więc różnice są "
                 "zawsze nieujemne. Ma jednak wadę: nie da się go porównać MIĘDZY maszynami ani "
                 "przeliczyć na datę. Dlatego potrzebne są oba elementy: (1) do KOLEJNOŚCI "
                 "własny LICZNIK (sekwencja) albo znacznik logiczny (Lamport), a do odstępów "
                 "zegar MONOTONICZNY; (2) do daty w logu zegar ścienny, ale traktowany tylko "
                 "jako informacja, niektórzy zapisują oba znaczniki (wall + monotonic + epoch "
                 "procesu). Jeśli kolejność ma być globalna, użyć identyfikatora zdarzenia z "
                 "SEKWENCJĄ i nazwą węzła, a nie porównywać czasów. Reguła: zegar ścienny mówi, "
                 "KIEDY to się stało; zegar monotoniczny mówi, JAK DŁUGO trwało; kolejność "
                 "zapewnia licznik i porządek w logu, nie zegar."
             ),
             expect="NTP przestawia zegar ścienny; do odstępów i kolejności zegar monotoniczny "
                    "plus licznik/sekwencja.")
]


def fill() -> None:
    register(_T)
