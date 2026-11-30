# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-curl-json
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""tool-curl-json — Narzędzia: curl — POST z JSON

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-curl-json", domain="narzedzia", level=2, lang="pl",
         title="Narzędzia: curl — POST z JSON",
         prompt=("Napisz polecenie `curl`, które wyśle POST z JSON-em `{\"name\": \"Ala\"}` na "
                 "`https://api.example.com/users`. Format: `curl ...`."),
         max_tokens=350,
         evaluator=kw([("POST", ["-x post", "--request post", "-xpost"]),
                       ("json", ["content-type: application/json", "content-type:application/json"]),
                       ("dane", ["-d ", "--data", "--json"])]),
         expect="curl -X POST -H 'Content-Type: application/json' -d '{\"name\": \"Ala\"}' "
                "https://api.example.com/users")
]


def fill() -> None:
    register(_T)
