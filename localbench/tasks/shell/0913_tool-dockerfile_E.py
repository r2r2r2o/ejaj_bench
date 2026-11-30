# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-dockerfile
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
"""tool-dockerfile — Narzędzia: Dockerfile dla aplikacji Python

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-dockerfile", domain="narzedzia", level=2, lang="pl",
         title="Narzędzia: Dockerfile dla aplikacji Python",
         prompt=("Napisz Dockerfile dla aplikacji Python z `requirements.txt`, uruchamianej jako "
                 "nieuprzywilejowany użytkownik. Wymagane: bazowy obraz slim (nie `latest`), instalacja "
                 "zależności, `USER`, `CMD`. Zwróć kod w ```dockerfile."),
         max_tokens=600,
         evaluator=kw([("FROM", ["from python", "from alpine", "from debian", "from ubuntu"]),
                       ("zależności", ["requirements.txt", "pip install"]),
                       ("USER", ["user "]),
                       ("CMD", ["cmd "])],
                      forbidden=["from python:latest"]),
         expect="```dockerfile\nFROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\n"
                "RUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\n"
                "RUN useradd -m app\nUSER app\nCMD [\"python\", \"app.py\"]\n```")
]


def fill() -> None:
    register(_T)
