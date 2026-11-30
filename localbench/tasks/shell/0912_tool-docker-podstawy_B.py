# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-docker-podstawy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""tool-docker-podstawy — Narzędzia: Docker — obraz a kontener

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-docker-podstawy", domain="narzedzia", level=1, lang="pl",
         title="Narzędzia: Docker — obraz a kontener",
         prompt=("Czym różni się obraz (image) od kontenera? W poleceniu `docker run -d -p 8080:80 nginx` "
                 "wskaż, który port jest na hoście, a który w kontenerze. Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("obraz", ["obraz", "image", "szablon", "niemutowaln", "read-only", "warstw"]),
                       ("kontener", ["kontener", "uruchomion", "instancj", "proces"]),
                       ("port", ["8080", "hosta", "host"])]),
         expect="Obraz to niemutowalny szablon (zbiór warstw), kontener to jego uruchomiona instancja. "
                "W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze.")
]


def fill() -> None:
    register(_T)
