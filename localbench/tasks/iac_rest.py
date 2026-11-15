"""Terraform (HCL), REST/OpenAPI, Docker/Kubernetes — wiedza, projekt i ocena strukturalna."""
from __future__ import annotations

import json
import re

from . import Task, any_group, matches, register
from ..util import first_json

_T: list[Task] = []


def fill() -> None:
    register(_T)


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


_T += [
    # ------------------------------------------------------------ TERRAFORM
    Task(
        key="tf-s3-bucket", domain="terraform", difficulty=2, lang="pl",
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
        expect="aws_s3_bucket + versioning + SSE + variable + output",
    ),
    Task(
        key="tf-locals-count", domain="terraform", difficulty=2, lang="pl",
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
        expect="count, count.index, locals, output",
    ),
    Task(
        key="tf-state", domain="terraform", difficulty=3, lang="pl",
        title="Terraform: stan zdalny i blokada",
        prompt=(
            "Wyjaśnij w maksymalnie 5 zdaniach: (1) dlaczego stan Terraform powinien być w backendzie zdalnym, "
            "(2) jak działa blokada stanu (state locking) i co się dzieje bez niej, (3) jak zabezpieczyć plik stanu "
            "przed wyciekiem sekretów."
        ),
        max_tokens=500,
        evaluator=any_group([["zdaln", "remote", "s3", "backend"], ["blokad", "lock", "dynamodb"], ["sekret", "szyfrow", "wrazliw", "encrypt", "plaintext"]]),
        expect="zdalny backend + locking (DynamoDB) + szyfrowanie/sekretne dane nie w stanie",
    ),
    Task(
        key="tf-plan-review", domain="terraform", difficulty=3, lang="pl",
        title="Terraform: analiza planu (ryzyko)",
        prompt=(
            "W `terraform plan` widzisz: `~ aws_db_instance.main` — `engine_version: \"15.4\" -> \"16.1\"` oraz "
            "`-/+ aws_db_instance.main` z adnotacją `must be replaced` dla `storage_type`. "
            "Wyjaśnij, które zmiany wymagają downtime i co zrobić przed zastosowaniem planu (2-3 zdania)."
        ),
        max_tokens=450,
        evaluator=any_group([["replace", "zastąp", "odtworz", "utrat"], ["snapshot", "kopia", "backup"], ["downtime", "przerw", "maintenance", "okno"]]),
        expect="replace = utrata/downtime; snapshot przed; okno serwisowe",
    ),
    Task(
        key="tf-module-inputs", domain="terraform", difficulty=2, lang="pl",
        title="Terraform: moduł i walidacja zmiennej",
        prompt=(
            "Napisz definicję `variable \"environment\"` z typem, opisem i `validation`, która dopuszcza tylko "
            "wartości z listy `dev`, `staging`, `prod`. Użyj `contains`. Dodaj `error_message`.\n"
            "Zwróć tylko kod HCL w ```hcl."
        ),
        max_tokens=500, kind="tf",
        evaluator=_tf_evaluator(
            required=[r'variable\s+"environment"', r'type\s*=\s*string', r'validation\s*\{',
                      r'contains\s*\(', r'error_message'],
        ),
        solution="""
variable "environment" {
  type        = string
  description = "Środowisko wdrożenia"
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Dozwolone wartości: dev, staging, prod."
  }
}
""",
        expect="validation + contains + error_message",
    ),
    # ----------------------------------------------------------------- REST
    Task(
        key="rest-openapi", domain="rest", difficulty=3, lang="pl",
        title="REST: specyfikacja OpenAPI 3.1",
        prompt=(
            "Napisz minimalną specyfikację OpenAPI 3.1 (YAML) dla API zadań: `GET /tasks` (lista z filtrem "
            "`status`), `POST /tasks` (201 + Location) i `PATCH /tasks/{id}` (404 gdy brak). "
            "Zdefiniuj schemat `Task` z polami `id` (integer), `title` (string), `status` (enum: open, done)."
        ),
        max_tokens=1200,
        evaluator=lambda text, _r=(""): _openapi(text),
        solution="""openapi: 3.1.0
info:
  title: Tasks API
  version: 1.0.0
paths:
  /tasks:
    get:
      parameters:
        - name: status
          in: query
          schema: {type: string, enum: [open, done]}
      responses:
        '200': {description: OK}
    post:
      requestBody:
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Task'}
      responses:
        '201': {description: Created}
  /tasks/{id}:
    patch:
      parameters:
        - name: id
          in: path
          required: true
          schema: {type: integer}
      responses:
        '200': {description: OK}
        '404': {description: Not found}
components:
  schemas:
    Task:
      type: object
      properties:
        id: {type: integer}
        title: {type: string}
        status: {type: string, enum: [open, done]}
      required: [id, title, status]
""",
    ),
    Task(
        key="rest-status-codes", domain="rest", difficulty=2, lang="pl",
        title="REST: dobór kodów odpowiedzi",
        prompt=(
            "Dla operacji `POST /invoices` wskaż kod sukcesu i kod dla: brak pola wymaganego, niepoprawny JSON, "
            "konflikt (duplikat numeru), brak uwierzytelnienia i przekroczenie limitu. "
            "Format: `sukces: XXX, brak pola: XXX, ...`."
        ),
        max_tokens=300,
        evaluator=matches(r"201.*(400|422).*(400|422).*409.*401.*429"),
        expect="201 / 400 lub 422 / 400 / 409 / 401 / 429",
    ),
    Task(
        key="rest-idempotencja", domain="rest", difficulty=2, lang="pl",
        title="REST: idempotencja metod",
        prompt=(
            "Które metody HTTP są idempotentne, a która nie? Wymień: GET, POST, PUT, PATCH, DELETE. "
            "Dla PATCH wyjaśnij jednym zdaniem, dlaczego idempotencja bywa problematyczna. "
            "Format: `GET: tak/nie, POST: ..., ...`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _idempotent(text),
        solution=("GET: tak, POST: nie, PUT: tak, PATCH: tak (zgodnie z semantyką częściowej aktualizacji — "
                  "powtórzenie tego samego merge powoduje ten sam stan), DELETE: tak. PATCH bywa problematyczny, "
                  "bo jego idempotencja zależy od przyjętej semantyki (merge vs. operacje przyrostowe)."),
    ),
    Task(
        key="rest-paginacja", domain="rest", difficulty=2, lang="pl",
        title="REST: paginacja i nagłówki",
        prompt=(
            "Zaprojektuj stronicowanie dla `GET /items` obejmującego milion rekordów, które są "
            "dodawane i usuwane podczas przeglądania. Uzasadnij wybór metody, podaj nazwy parametrów "
            "zapytania oraz pole zwracane w treści odpowiedzi. Maksymalnie 4 zdania."
        ),
        max_tokens=400,
        evaluator=any_group([["kursor", "keyset"], ["duplikat", "pomini", "przesun"],
                             ["next_cursor", "page_token", "pole w odpowiedzi"]]),
        solution=("Użyj paginacji kursorowej (keyset): zamiast offset stosuj kursor oparty na kluczu sortowania, "
                  "bo offset przy zmieniających się danych powoduje duplikaty i pominięcia. Parametry: `limit` i "
                  "`cursor`; w odpowiedzi zwróć `next_cursor` (null na końcu)."),
    ),
    Task(
        key="rest-webhook-retry", domain="rest", difficulty=3, lang="pl",
        title="REST: webhooki i retry",
        prompt=(
            "Dostawca webhooków ma zagwarantować dostarczenie zdarzenia mimo awarii odbiorcy. Opisz: "
            "(1) mechanizm ponowień (backoff), (2) jak uniknąć podwójnego przetworzenia, (3) jak zweryfikować "
            "autentyczność żądania. Po jednym konkretnym rozwiązaniu."
        ),
        max_tokens=800,
        evaluator=any_group([["exponential", "backoff", "wykładnicz"], ["idempotenc", "idempotency", "dedup", "klucz"], ["hmac", "podpis", "signature", "sekret"]]),
        expect="exponential backoff + idempotency key + HMAC",
    ),
    # -------------------------------------------------------------- DOCKER
    Task(
        key="dockerfile", domain="terraform", difficulty=2, lang="pl", tags=["docker"],
        title="Dockerfile: wieloetapowy build",
        prompt=(
            "Napisz wieloetapowy Dockerfile dla aplikacji Python (FastAPI): etap build z instalacją zależności, "
            "etap runtime na `python:3.12-slim`, użytkownik nie-root, `HEALTHCHECK`, port 8000.\n"
            "Zwróć tylko Dockerfile w ```dockerfile."
        ),
        max_tokens=900, kind="tf",
        evaluator=_tf_evaluator(
            required=[r"FROM\s+\S+\s+AS\s+\w+", r"FROM\s+python:3\.12-slim", r"USER\s+(?!root)\w+",
                      r"HEALTHCHECK", r"EXPOSE\s+8000", r"COPY\s+--from=build"],
            forbidden=[r"FROM\s+python:3\.12-slim\s+AS\s+runtime\s*\n.*?USER\s+root"],
        ),
        solution="""
FROM python:3.12 AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=build /install /usr/local
COPY . .
RUN useradd -m appuser
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/health')" || exit 1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
""",
        expect="multi-stage + non-root + healthcheck",
    ),
]


def _openapi(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "openapi 3": bool(re.search(r"openapi:\s*['\"]?3\.\d", body)),
        "GET /tasks": bool(re.search(r"/tasks:", body)) and bool(re.search(r"get:", body, re.I)),
        "POST /tasks": bool(re.search(r"post:", body, re.I)),
        "PATCH + parametr id": bool(re.search(r"patch:", body, re.I)) and bool(re.search(r"\{id\}", body)),
        "schemat Task z enum": bool(re.search(r"Task:", body)) and "enum" in body,
        "201": "201" in body,
        "404": "404" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _idempotent(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "GET tak": re.search(r"get:\s*tak", body) is not None,
        "POST nie": re.search(r"post:\s*nie", body) is not None,
        "PUT tak": re.search(r"put:\s*tak", body) is not None,
        "DELETE tak": re.search(r"delete:\s*tak", body) is not None,
        "PATCH wyjaśnione": "patch" in body and any(k in body for k in ("zależ", "zalez", "zgodnie", "merge patch", "json merge")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())
