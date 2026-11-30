# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-rodzaje-wywolan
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""grpc-rodzaje-wywolan — gRPC: 4 rodzaje wywołań

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-rodzaje-wywolan", domain="grpc", level=3, tags=STATIC,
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
