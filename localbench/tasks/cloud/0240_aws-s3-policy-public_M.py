# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-s3-policy-public
# verifier_kind=exec
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"object","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""aws-s3-policy-public — S3: bezpieczny dostęp publiczny

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import json
from localbench.util import first_json

def _s3_policy() -> callable:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        data = first_json(text)
        if not isinstance(data, dict):
            return 0.0, "brak JSON polityki"
        blob = json.dumps(data).lower()
        checks = {
            "Principal": "principal" in blob,
            "Action s3:GetObject": "s3:getobject" in blob,
            "Resource z ARN": "arn:aws:s3" in blob,
            "warunek (Condition)": "condition" in blob,
            "Deny lub ograniczenie": ("deny" in blob) or ("condition" in blob),
        }
        score = sum(checks.values()) / len(checks)
        return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

    return _ev

_T: list[Task] = [
    Task(
        key="aws-s3-policy-public", domain="aws", level=3, lang="pl",
        title="S3: bezpieczny dostęp publiczny",
        prompt=(
            "Napisz bucket policy JSON, która zezwala anonimowym użytkownikom (Principal '*') tylko na "
            "`s3:GetObject` w prefiksie `public/`, a wszystko inne blokuje. Dodaj Condition ograniczający "
            "do źródła `https://example.com` (Referer). Tylko JSON."
        ),
        max_tokens=1250, kind="json",
        evaluator=_s3_policy(),
        expect='{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":"*",'
               '"Action":"s3:GetObject","Resource":"arn:aws:s3:::bucket/public/*",'
               '"Condition":{"StringLike":{"aws:Referer":"https://example.com/*"}}}]}',
    )
]


def fill() -> None:
    register(_T)
