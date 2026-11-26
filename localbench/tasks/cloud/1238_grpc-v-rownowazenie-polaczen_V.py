"""grpc-v-rownowazenie-polaczen — gRPC: dziesięć instancji, a obciążona jedna

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-rownowazenie-polaczen", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: dziesięć instancji, a obciążona jedna",
             prompt=(
                 "Za usługą stoi dziesięć instancji, ale niemal cały ruch idzie do jednej. "
                 "Wyjaśnij, dlaczego zwykły balanser tu nie wystarcza, i co zmienić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["połączen", "polaczen", "trwał", "trwal", "długo żyj", "dlugo zyj", "kanał", "kanal"],
                 ["warstw", "l4", "transport", "tcp", "na połączen", "na polaczen", "nie widzi żądań", "nie widzi zadan"],
                 ["żądani", "zadan", "wywołań", "wywolan", "request", "poziom aplikacji", "l7"],
                 ["równoważ", "rownowaz", "balans", "rozproszen", "rozłoż", "rozloz", "round robin", "polityk"],
             ]),
             solution=(
                 "Problem to TRWAŁE POŁĄCZENIE: kanał gRPC utrzymuje jedno DŁUGO ŻYJĄCE "
                 "połączenie, a balanser działający w WARSTWIE TRANSPORTU (L4) widzi tylko TCP — "
                 "NIE WIDZI POJEDYNCZYCH ŻĄDAŃ, więc raz wybrane połączenie zostaje na jednej "
                 "instancji. Rozwiązania: (1) RÓWNOWAŻENIE NA POZIOMIE APLIKACJI (L7), które "
                 "patrzy na WYWOŁANIA, a nie na połączenia; (2) odpowiednia POLITYKA po stronie "
                 "klienta z listą instancji i rozkładem round robin; (3) rozbicie jednego kanału "
                 "na wiele albo okresowe odświeżanie połączeń. Często wystarczy włączyć "
                 "rozwiązywanie nazw przez usługę odkrywania i odpytywanie o instancje, zamiast "
                 "trzymania jednego adresu wirtualnego."
             ),
             expect="Trwałe połączenie sprawia, że L4 widzi tylko TCP; równoważenie L7 lub polityka klienta.")
]


def fill() -> None:
    register(_T)
