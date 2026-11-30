# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-proto-definicja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""grpc-proto-definicja — gRPC: definicja w .proto

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-proto-definicja", domain="grpc", level=2, tags=STATIC,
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
