"""grpc-v-streaming-vs-unary — gRPC: kiedy strumień, a kiedy zwykłe wywołanie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-streaming-vs-unary", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: kiedy strumień, a kiedy zwykłe wywołanie",
             prompt=(
                 "Zespół przepisał wszystkie wywołania na strumienie, bo „są szybsze”, i "
                 "dostał gorsze wyniki oraz trudniejsze błędy. Wyjaśnij, co naprawdę daje "
                 "strumień, a co jest jego kosztem."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["narzut", "nagłów", "naglow", "handshake", "jedno połączen", "połączen", "polaczen"],
                 ["małe", "małych", "malych", "wiele wiadomoś", "wiele wiadomos", "porcj", "kawałk"],
                 ["kolejnoś", "kolejnos", "kolejn", "zamówien", "zamowien", "head-of-line", "blokuj"],
                 ["stan", "sesj", "sesję", "utrzymuj", "połączen trwał", "polaczen trwal", "reconnect", "wznów", "wznow"],
                 ["ponowien", "błąd", "blad", "połowicz", "polowicz", "idempotenc", "trudniejsz"],
             ]),
             solution=(
                 "Strumień nie jest uniwersalnie szybszy. Daje jedno: NARZUT połączenia i "
                 "NAGŁÓWKA płaci się raz, więc przy WIELU MAŁYCH WIADOMOŚCIACH wygrywa, a przy "
                 "jednym żądaniu–jednej odpowiedzi nie daje nic. Koszty są realne: (1) KOLEJNOŚĆ "
                 "— w jednym strumieniu wiadomości idą po kolei i jedna wolna blokuje następne "
                 "(head-of-line), więc niezależne zapytania trzeba rozdzielić; (2) STAN — trzeba "
                 "utrzymywać SESJĘ, obsłużyć zerwanie i WZNOWIENIE, a nie tylko pojedynczy "
                 "timeout; (3) BŁĘDY — awaria w połowie strumienia zostawia POŁOWICZNY efekt i "
                 "wymaga ustalenia, co już się stało, czyli IDEMPOTENCJI i punktów wznawiania. "
                 "Dlatego strumień stosuje się tam, gdzie jest ich naturalny kształt: "
                 "przesyłanie plików porcjami, subskrypcja zdarzeń, długie obliczenia z postępem."
             ),
             expect="Oszczędność narzutu przy wielu małych wiadomościach; koszt to kolejność, stan sesji i błędy częściowe.")
]


def fill() -> None:
    register(_T)
