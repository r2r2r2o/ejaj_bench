"""grpc-u-obserwowalnosc — gRPC: nie da się ustalić, która usługa spowalnia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-u-obserwowalnosc", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: nie da się ustalić, która usługa spowalnia",
             prompt=(
                 "System ma trzydzieści usług i skargi na opóźnienia. Logi są, metryki są, ale "
                 "nikt nie potrafi wskazać, gdzie ginie czas. Zaproponuj plan obserwowalności "
                 "i wskaż pułapki pomiaru."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ślad", "slad", "trace", "span", "kontekst", "propagacj", "korelacj"],
                 ["identyfikator", "request id", "id żądania", "id zadania", "korelacyjn", "nagłów", "naglow"],
                 ["metryk", "histogram", "percentyl", "p99", "sredni", "średni", "rozkład", "rozklad"],
                 ["narzut", "próbkowan", "probkowan", "sampl", "koszt", "obciążeni", "obciazeni"],
                 ["próg", "prog", "alert", "budżet", "budzet", "slo", "cel"],
             ]),
             solution=(
                 "Podstawa to rozproszony ŚLAD: każdy SPAN opisuje jedno wywołanie i jest "
                 "spięty wspólnym KONTEKSTEM, który musi być PRZEKAZANY przez gRPC dalej "
                 "(propagacja w metadanych). Bez propagacji ślady urywają się na granicy usług "
                 "i znowu nie wiadomo, gdzie ginie czas. Drugi filar: IDENTYFIKATOR ŻĄDANIA w "
                 "nagłówkach, obecny w każdym LOGU, oraz METRYKI opóźnień jako HISTOGRAM, a nie "
                 "średnia — średnia ukrywa ogon, a problemy siedzą w P99. Pułapki: (1) NARZUT — "
                 "śledzenie wszystkiego zmienia wydajność i kosztuje, więc próbkuje się "
                 "rozsądnie (SAMPLING); (2) zegary różnych maszyn nie są zsynchronizowane; (3) "
                 "brakuje STRONy wywołującej w metrykach, więc widać objaw, a nie źródło. Na "
                 "końcu ALERTY oparte na BUDŻECIE błędu (SLO), a nie na pojedynczych skokach, "
                 "bo inaczej zespół przestaje reagować."
             ),
             expect="Ślady z propagacją kontekstu, identyfikator w logach, histogramy i P99; narzut próbkowania.")
]


def fill() -> None:
    register(_T)
