# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-iam-least-privilege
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
"""aws-iam-least-privilege — IAM: zasada minimalnych uprawnień

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import first_json

def _iam_least_privilege() -> callable:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        data = first_json(text)
        if not isinstance(data, dict):
            return 0.0, "brak obiektu JSON (polityka IAM)"
        stmts = data.get("Statement")
        if not isinstance(stmts, list) or not stmts:
            return 0.0, "brak listy Statement"
        stmt = stmts[0]
        action = stmt.get("Action")
        action = action if isinstance(action, list) else [action]
        resource = stmt.get("Resource")
        resource = resource if isinstance(resource, list) else [resource]
        checks = {
            "Action nie jest '*'": all(str(a).strip() != "*" for a in action if a),
            "akcja zawiera s3:GetObject": any("s3:getobject" in str(a).lower() for a in action),
            "Resource wskazuje konkretny prefiks/obiekt": all("*" != str(r).strip() for r in resource)
            and any("/" in str(r) for r in resource),
            "Effect = Allow": str(stmt.get("Effect", "")).lower() == "allow",
        }
        score = sum(checks.values()) / len(checks)
        return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

    return _ev

_T: list[Task] = [
    Task(
        key="aws-iam-least-privilege", domain="aws", level=2, lang="pl",
        title="IAM: zasada minimalnych uprawnień",
        prompt=(
            "Klient chce politykę IAM pozwalającą TYLKO na odczyt obiektów z bucketu `acme-reports` "
            "(prefiks `public/`). Zwróć politykę JSON (tylko JSON, bez komentarzy)."
        ),
        max_tokens=500, kind="json",
        evaluator=_iam_least_privilege(),
        expect='{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetObject"],'
               '"Resource":"arn:aws:s3:::acme-reports/public/*"}]}',
    )
]


def fill() -> None:
    register(_T)
