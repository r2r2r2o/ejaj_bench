# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tf-locals-count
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
"""tf-locals-count — Terraform: locals, count i pętle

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
        key="tf-locals-count", domain="terraform", level=2, lang="pl",
        title="Terraform: locals, count i pętle",
        prompt=(
            "Napisz konfigurację, która tworzy trzy instancje EC2 o typie `t3.micro` w podsieciach z listy "
            "`var.subnet_ids` (użyj `count`), a ich nazwy ustawia z `locals` + `count.index`. Dodaj `output` "
            "z listą ID instancji.\nZwróć tylko kod HCL w ```hcl."
        ),
        max_tokens=900, kind="tf",
        # UWAGA: to zadanie „napisz kod", więc prompt z definicji wymienia konstrukcje
        # (`count`, `locals`, `output`). Gdyby ocena wymagała tych samych napisów, sam prompt
        # dawałby punkty. Dlatego oceniamy KONKRETNE, poprawne użycie:
        #   * count = 3 (dokładnie trzy instancje) i dostęp po count.index,
        #   * subnet_id wybierany z listy przez indeks (bez wyjścia za zakres),
        #   * output zwracający listę ID przez splat,
        #   * locals faktycznie użyte w nazwie/amii, nie zadeklarowane na próżno.
        evaluator=_tf_evaluator(
            required=[r'resource\s+"aws_instance"', r'count\s*=\s*3\b',
                      r'count\.index', r'subnet_id\s*=\s*var\.subnet_ids\[',
                      r'output\s+"'],
            required_any=[r'\*\s*\.|\[\*\]|\[for\b|join\(', r'\blocals\b'],
        ),
        solution="""
locals {
  name_prefix = "web"
}

resource "aws_instance" "web" {
  count         = 3
  ami           = data.aws_ami.amazon_linux.id
  instance_type = "t3.micro"
  subnet_id     = var.subnet_ids[count.index % length(var.subnet_ids)]

  tags = {
    Name = "${local.name_prefix}-${count.index}"
  }
}

output "instance_ids" {
  value = aws_instance.web[*].id
}
""",
        expect="resource \"aws_instance\" with count = 3, count.index, subnet_id = var.subnet_ids[count.index % length(var.subnet_ids)]; locals { name_prefix = \"web\" }; output \"instance_ids\" { value = aws_instance.web[*].id }",
    )
]


def fill() -> None:
    register(_T)
