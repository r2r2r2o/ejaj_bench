"""grpc-proto-definicja — gRPC: definicja w .proto

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-proto-definicja", domain="grpc", difficulty=2, tags=STATIC,
             title="gRPC: definicja w .proto",
             prompt=("Napisz definicję protobuf dla serwisu `Kalkulator` z metodą `Dodaj`, "
                     "przyjmującą komunikat `Liczby {int32 a; int32 b;}` i zwracającą "
                     "`Wynik {int32 suma;}`."),
             max_tokens=500,
             evaluator=must_have([["syntax", "proto3"], ["service"], ["rpc", "dodaj"],
                                  ["message"], ["int32", "returns"]]),
             expect="syntax = \"proto3\"; message Liczby { int32 a = 1; int32 b = 2; } "
                    "message Wynik { int32 suma = 1; } service Kalkulator { rpc Dodaj (Liczby) "
                    "returns (Wynik); }")
]


def fill() -> None:
    register(_T)
