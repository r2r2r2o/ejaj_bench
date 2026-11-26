"""grpc-rodzaje-wywolan — gRPC: 4 rodzaje wywołań

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-rodzaje-wywolan", domain="grpc", difficulty=3, tags=STATIC,
             title="gRPC: 4 rodzaje wywołań",
             prompt=("Wymień cztery rodzaje metod gRPC i podaj po jednym przykładzie zastosowania "
                     "każdego."),
             max_tokens=700,
             evaluator=must_have([["unary", "jedno"], ["server streaming", "streaming serwera",
                                                       "strumien serwera"],
                                  ["client streaming", "streaming klienta", "strumien klienta"],
                                  ["bidirectional", "dwukierunkow"]]),
             expect="1) unary — klasyczne żądanie/odpowiedź (np. pobierz użytkownika). 2) server "
                    "streaming — serwer wysyła wiele odpowiedzi (np. strumień logów). 3) client "
                    "streaming — klient wysyła wiele żądań (np. upload porcjami). 4) bidirectional "
                    "— oba strumienie (np. czat).")
]


def fill() -> None:
    register(_T)
