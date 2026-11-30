# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-ps-zabij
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
"""linux-ps-zabij — Linux: znajdź i zatrzymaj proces

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-ps-zabij", domain="linux", level=2, lang="pl",
         title="Linux: znajdź i zatrzymaj proces",
         prompt=("Serwer `api_server` zjada CPU. Podaj polecenia: (1) znalezienie PID po nazwie "
                 "(z pełną linią polecenia), (2) wysłanie grzecznego sygnału zakończenia. "
                 "Format: blok ```bash."),
         max_tokens=500,
         evaluator=kw([("szukanie", ["pgrep", "ps aux | grep", "ps -ef", "ps ax"]),
                       ("sygnał", ["-15", "-term", "sigterm", "kill "])]),
         expect="```bash\npgrep -af api_server\nkill -15 <PID>   # SIGTERM = grzeczna prośba o zakończenie\n```")
]


def fill() -> None:
    register(_T)
