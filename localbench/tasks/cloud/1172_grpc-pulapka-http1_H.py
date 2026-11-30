# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-pulapka-http1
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
"""grpc-pulapka-http1 — Pułapka gRPC: HTTP/1.1 i proxy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-pulapka-http1", domain="grpc", level=4, tags=STATIC + ["edge"],
             title="Pułapka gRPC: HTTP/1.1 i proxy",
             prompt=("gRPC działa lokalnie, ale za reverse proxy (np. nginx) żądania się wywalają. "
                     "Jaka jest najczęstsza przyczyna i co trzeba włączyć?"),
             max_tokens=700,
             evaluator=must_have([["http/2", "http2", "h2"], ["proxy", "nginx", "tls", "h2c"]]),
             expect="Natywny gRPC wymaga HTTP/2; sprawdź obsługę protokołu po obu stronach proxy. "
                    "W nginx włącz HTTP/2 i użyj grpc_pass do backendu gRPC; TLS lub h2c zależy od konfiguracji.")
]


def fill() -> None:
    register(_T)
