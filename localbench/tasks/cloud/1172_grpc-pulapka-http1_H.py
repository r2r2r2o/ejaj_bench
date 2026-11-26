"""grpc-pulapka-http1 — Pułapka gRPC: HTTP/1.1 i proxy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="grpc-pulapka-http1", domain="grpc", difficulty=3, tags=STATIC + ["edge"],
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
