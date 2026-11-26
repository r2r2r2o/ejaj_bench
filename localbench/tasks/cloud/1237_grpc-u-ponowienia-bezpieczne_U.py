"""grpc-u-ponowienia-bezpieczne — gRPC: ponawianie, które psuje dane

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-u-ponowienia-bezpieczne", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: ponawianie, które psuje dane",
             prompt=(
                 "Klient ma ponawiać wywołania po błędach przejściowych, ale część operacji nie "
                 "wolno powtórzyć. Opisz reguły bezpiecznego ponawiania i miejsca, w których "
                 "ponowienie po cichu psuje dane."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "klucz", "identyfikator", "żądania", "zadania"],
                 ["kod", "status", "przejściow", "przejsciow", "niedostępn", "niedostepn", "wyczerpan"],
                 ["termin", "deadline", "budżet", "czas", "backoff", "wykładnicz", "wykladnicz", "jitter"],
                 ["koszt", "skutek", "zapisa", "zaksięgow", "zaksiengow", "przelew", "płatnoś", "platnos"],
                 ["deduplikacj", "wykryj", "wykrywanie", "powtórzon", "powtorzon", "okno", "okres"],
             ]),
             solution=(
                 "Ponawiać wolno tylko to, co jest IDEMPOTENTNE albo ma IDENTYFIKATOR ŻĄDANIA "
                 "służący do DEDUPLIKACJI. Reguły: (1) ponawiać wyłącznie KODY PRZEJŚCIOWE "
                 "(niedostępna usługa, wyczerpane zasoby, przekroczony TERMIN), nigdy "
                 "nieprawidłowy argument czy brak uprawnień; (2) pilnować TERMINU — ponowienie "
                 "nie może wyjść poza CAŁKOWITY BUDŻET czasu klienta, inaczej mnoży pracę bez "
                 "szansy na odpowiedź; (3) BACKOFF wykładniczy z JITTEREM i limitem prób. Gdzie "
                 "ponowienie psuje dane: operacje ze SKUTKIEM pieniężnym i licznikowe — "
                 "PRZELEW, PŁATNOŚĆ, ZAKSIĘGOWANIE, ZMNIEJSZENIE STANU. Tu ponowienie bez "
                 "DEDUPLIKACJI wykonuje operację dwa razy, a klient widzi jeden błąd. Dlatego "
                 "każde żądanie dostaje identyfikator, a serwer w OKNIE czasu pamięta, że taki "
                 "identyfikator już obsłużył, i zwraca ten sam wynik zamiast wykonywać pracę "
                 "ponownie."
             ),
             expect="Ponawiać tylko kody przejściowe w ramach budżetu czasu; operacje ze skutkiem wymagają klucza i deduplikacji.")
]


def fill() -> None:
    register(_T)
