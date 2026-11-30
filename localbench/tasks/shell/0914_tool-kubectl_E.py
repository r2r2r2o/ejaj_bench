# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-kubectl
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""tool-kubectl — Narzędzia: kubectl — podstawowe operacje

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-kubectl", domain="narzedzia", level=2, lang="pl",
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
