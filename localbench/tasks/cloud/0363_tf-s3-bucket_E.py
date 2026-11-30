# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tf-s3-bucket
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""tf-s3-bucket — Terraform: bucket S3 z wersjonowaniem

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _tf_evaluator(required: list[str], forbidden: list[str] | None = None,
                  required_any: list[str] | None = None):
    req = [re.compile(p, re.I | re.S) for p in required]
    forb = [re.compile(p, re.I | re.S) for p in (forbidden or [])]
    any_rx = [re.compile(p, re.I | re.S) for p in (required_any or [])]

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if not body.strip():
            return 0.0, "pusta odpowiedź"
        missing = [rx.pattern for rx in req if not rx.search(body)]
        bad = [rx.pattern for rx in forb if rx.search(body)]
        any_ok = True if not any_rx else any(rx.search(body) for rx in any_rx)
        # Punkt za „nie ma zakazanego wzorca" jest prawdziwy o DOWOLNYM tekście:
        # „42" zbierało 0,12–0,14, choć nie spełniało ani jednego wymagania.
        # Bez choćby jednego trafionego wymagania wynik to 0.
        if req and len(req) - len(missing) == 0:
            return 0.0, "brak: " + "; ".join(m[:40] for m in missing)
        total = len(req) + len(forb) + (1 if any_rx else 0)
        got = (len(req) - len(missing)) + (len(forb) - len(bad)) + (1 if any_ok and any_rx else 0)
        detail = []
        if missing:
            detail.append("brak: " + "; ".join(m[:40] for m in missing))
        if bad:
            detail.append("niedozwolone: " + "; ".join(b[:40] for b in bad))
        if any_rx and not any_ok:
            detail.append("brak jednej z alternatyw")
        return (got / total if total else 0.0), (" | ".join(detail) or "ok")

    return _ev

_T: list[Task] = [
    Task(
        key="tf-s3-bucket", domain="terraform", level=2, lang="pl",
        title="Terraform: bucket S3 z wersjonowaniem",
        prompt=(
            "Napisz konfigurację Terraform tworzącą bucket S3 o nazwie `acme-reports-2026` z włączonym "
            "wersjonowaniem i szyfrowaniem SSE AES256. Użyj `variable` dla nazwy i `output` z nazwą bucketu.\n"
            "Zwróć tylko kod HCL w ```hcl."
        ),
        max_tokens=900, kind="tf",
        evaluator=_tf_evaluator(
            required=[r'resource\s+"aws_s3_bucket"', r'versioning', r'status\s*=\s*"Enabled"',
                      r'server_side_encryption_configuration', r'AES256', r'variable\s+"', r'output\s+"'],
            forbidden=[r'acl\s*=\s*"public-read"\s*\n.*?aws_s3_bucket_acl'],
        ),
        solution="""
variable "bucket_name" {
  type    = string
  default = "acme-reports-2026"
}

resource "aws_s3_bucket" "reports" {
  bucket = var.bucket_name
}

resource "aws_s3_bucket_versioning" "reports" {
  bucket = aws_s3_bucket.reports.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "reports" {
  bucket = aws_s3_bucket.reports.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

output "bucket_id" {
  value = aws_s3_bucket.reports.id
}
""",
        expect="resource \"aws_s3_bucket\" (bucket = var.bucket_name) + aws_s3_bucket_versioning: versioning_configuration { status = \"Enabled\" } + server_side_encryption_configuration (AES256) + variable \"bucket_name\" + output \"bucket_id\"",
    )
]


def fill() -> None:
    register(_T)
