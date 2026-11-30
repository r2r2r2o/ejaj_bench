# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-lambda-memory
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
"""aws-lambda-memory — Lambda: dobór zasobów i timeout

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _lambda_cost(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = bool(re.search(r"\btak\b", body[:40]))
    numbers = {n for n in re.findall(r"\d+(?:[.,]\d+)?", body)}
    has_125 = any(abs(float(n.replace(",", ".")) - 1.25) < 0.01 for n in numbers)
    has_11 = any(abs(float(n.replace(",", ".")) - 1.1) < 0.01 for n in numbers)
    score = 0.4 * yes + 0.3 * has_125 + 0.3 * has_11
    return score, f"Tak={yes}, 1.25 GB-s={has_125}, 1.1 GB-s={has_11}"

_T: list[Task] = [
    Task(
        key="aws-lambda-memory", domain="aws", level=2, lang="pl",
        title="Lambda: dobór zasobów i timeout",
        prompt=(
            "Funkcja Lambda przetwarza obraz w 2,5 s przy 512 MB. Przy 1024 MB trwa 1,1 s. "
            "Cena za GB-s jest stała. Czy warto podnieść pamięć? Odpowiedz `Tak`/`Nie` i podaj wyliczony "
            "koszt względny (GB-s) w obu wariantach."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _lambda_cost(text),
        expect="Tak: 0.5*2.5=1.25 GB-s vs 1*1.1=1.1 GB-s (taniej i szybciej)",
    )
]


def fill() -> None:
    register(_T)
