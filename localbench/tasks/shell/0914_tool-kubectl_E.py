"""tool-kubectl — Narzędzia: kubectl — podstawowe operacje

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-kubectl", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: kubectl — podstawowe operacje",
         prompt=("Podaj polecenia kubectl: (1) lista podów w namespace `prod`, (2) logi poda `api-1` "
                 "z namespace `prod`, (3) wejście do shella w podzie `api-1`. "
                 "Format: trzy linie `1) ...`, `2) ...`, `3) ...`."),
         max_tokens=400,
         evaluator=kw([("get pods", ["get pods", "get po "]),
                       ("namespace", ["-n prod", "--namespace prod", "--namespace=prod", "-n=prod"]),
                       ("logs", ["logs api-1", "logs api-1"]),
                       ("exec", ["exec -it", "exec --stdin", "exec -i", "exec -t"])]),
         expect="1) kubectl get pods -n prod\n2) kubectl logs api-1 -n prod\n"
                "3) kubectl exec -it api-1 -n prod -- /bin/sh")
]


def fill() -> None:
    register(_T)
