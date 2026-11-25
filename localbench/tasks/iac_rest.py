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


def _tf_env_scisla_lista(text: str, _r: str = "") -> tuple[float, str]:
    """F0396: sprawdza drzewo HCL, bez wykonania konfiguracji Terraform."""
    import hcl2
    from lark import Tree, UnexpectedInput

    from ..util import extract_code

    code = (extract_code(text, ("hcl", "terraform", "tf")) or text).strip() + "\n"
    try:
        ast = hcl2.parses(code)
    except UnexpectedInput:
        return 0.0, "niepoprawna składnia HCL"

    def parts(node):
        return [part for part in node.children
                if isinstance(part, Tree) and part.data != "new_line_or_comment"]

    def single(node, rule):
        children = parts(node)
        return children[0] if len(children) == 1 and children[0].data == rule else None

    def expression(node):
        while node is not None and node.data == "expr_term" and len(parts(node)) == 1:
            node = parts(node)[0]
        return node

    def atom(node):
        if node is not None and node.data == "identifier" and len(node.children) == 1:
            return str(node.children[0])
        return None

    def literal(node):
        if node is None or node.data != "string":
            return None
        chunks = parts(node)
        if any(chunk.data != "string_part" or len(chunk.children) != 1 or parts(chunk)
               for chunk in chunks):
            return None  # bez interpolacji i dyrektyw szablonów
        raw = "".join(str(chunk.children[0]) for chunk in chunks)
        try:
            return json.loads('"' + raw + '"')
        except ValueError:
            return None

    def block_bodies(body, kind, label=None):
        prefix = [kind] if label is None else [kind, label]
        for block in parts(body):
            if block.data == "block":
                *labels, inner = parts(block)
                if [atom(node) or literal(node) for node in labels] == prefix:
                    yield inner

    def attributes(body):
        pairs = [(atom(name), expression(value)) for node in parts(body)
                 if node.data == "attribute" for name, value in (parts(node),)]
        result = dict(pairs)
        return result if len(result) == len(pairs) else {}

    root = single(ast, "body")
    variables = list(block_bodies(root, "variable", "environment")) if root is not None else []
    if len(variables) != 1:
        return 0.0, 'wymagana jedna definicja variable "environment"'
    variable = attributes(variables[0])
    validations = list(block_bodies(variables[0], "validation"))
    if atom(variable.get("type")) != "string" or len(validations) != 1:
        return 0.0, "wymagany typ string i jeden blok validation"
    validation = attributes(validations[0])
    condition = validation.get("condition")
    expected_form = "condition musi być contains([lista], var.environment)"
    if condition is None or condition.data != "function_call":
        return 0.0, expected_form
    call = parts(condition)
    if len(call) != 2 or atom(call[0]) != "contains" or call[1].data != "arguments":
        return 0.0, expected_form
    arguments = call[1]
    args = parts(arguments)
    if len(args) != 2:
        return 0.0, expected_form
    # HCL2 pomija w AST token rozwinięcia argumentów; sprawdzamy jego pozycję.
    if code[args[1].meta.end_pos:arguments.meta.end_pos].lstrip().startswith("..."):
        return 0.0, expected_form
    items, reference = map(expression, args)
    if (items is None or items.data != "tuple" or reference is None
            or reference.data != "get_attr_expr_term"):
        return 0.0, expected_form
    obj, attr = parts(reference)
    if atom(expression(obj)) != "var" or atom(single(attr, "identifier")) != "environment":
        return 0.0, expected_form

    allowed = {"dev", "staging", "prod"}
    actual = {literal(expression(item)) for item in parts(items)}
    if actual - allowed:
        return 0.0, "lista zawiera wartości spoza dev, staging, prod lub wyrażenia nieliteralne"
    if not actual:
        return 0.0, "lista dozwolonych wartości jest pusta"
    if actual != allowed:
        return 0.5, f"brak wartości: {', '.join(sorted(allowed - actual))}"
    if not all((literal(node) or "").strip() for node in
               (variable.get("description"), validation.get("error_message"))):
        return 0.5, "wymagane niepuste description i error_message"
    return 1.0, "dokładny zestaw dev, staging, prod"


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
        expect="Współdzielony stan w zdalnym backendzie, blokada serializuje zapisy, szyfrowanie i ograniczony dostęp.",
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
            "Napisz definicję `variable \"environment\"` typu `string` z opisem i jednym blokiem `validation`. "
            "Warunek ma mieć postać `contains([…], var.environment)` z literalną listą dopuszczającą "
            "dokładnie `dev`, `staging`, `prod` w dowolnej kolejności. Dodaj `error_message`.\n"
            "Zwróć tylko kod HCL w ```hcl."
        ),
        max_tokens=500, kind="tf",
        evaluator=_tf_env_scisla_lista,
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
        '201':
          description: Created
          headers:
            Location:
              description: URL utworzonego zadania
              schema: {type: string}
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
        evaluator=lambda text, _r=(""): _status_codes(text),
        expect="201 / 400 lub 422 / 400 / 409 / 401 / 429",
    ),
    Task(
        key="rest-idempotencja", domain="rest", difficulty=2, lang="pl",
        title="REST: idempotencja metod",
        prompt=(
            "Które metody HTTP są idempotentne, a która nie? Wymień: GET, POST, PUT, PATCH, DELETE. "
            "Dla PATCH wyjaśnij jednym zdaniem, dlaczego idempotencja bywa problematyczna. "
            "Format: `GET: tak/nie, ..., PATCH: tak/nie/zależy, ...`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _idempotent(text),
        # F0489: RFC 5789 nie gwarantuje idempotencji PATCH — zależy od dokumentu
        # (merge bywa idempotentny, operacje przyrostowe nie). Bezwarunkowe „tak" to błąd.
        solution=("GET: tak, POST: nie, PUT: tak, PATCH: zależy (sama metoda, RFC 5789, NIE jest idempotentna "
                  "z definicji — powtórzenie tego samego merge daje ten sam stan, ale dokument z operacjami "
                  "przyrostowymi już nie), DELETE: tak. PATCH bywa problematyczny, bo jego idempotencja zależy "
                  "od przyjętej semantyki."),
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
        evaluator=lambda text, _r=(""): _paginacja(text),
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
        max_tokens=900, kind="text",
        evaluator=lambda text, _r="": _dockerfile(text),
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


def _dockerfile(text: str) -> tuple[float, str]:
    """Sprawdza etapy oraz instrukcje obrazu końcowego, bez budowania obrazu."""
    from ..util import extract_code

    body = extract_code(text, ("dockerfile",)) or text
    body = re.sub(r"\\[ \t]*\r?\n", " ", body)
    stages: list[tuple[str, str | None, list[tuple[str, str]]]] = []
    for instruction, args in re.findall(r"(?m)^[ \t]*([A-Za-z]+)[ \t]+([^\r\n]+)", body):
        instruction = instruction.upper()
        if instruction == "FROM":
            match = re.fullmatch(r"(?:--platform=\S+\s+)?(\S+)(?:\s+AS\s+([\w.-]+))?\s*", args, re.I)
            if not match:
                return 0.0, "niepoprawna instrukcja FROM"
            stages.append((match[1], match[2].lower() if match[2] else None, []))
        elif stages:
            stages[-1][2].append((instruction, args.strip()))
    if not stages:
        return 0.0, "brak etapów FROM"

    image, _, runtime = stages[-1]
    builders = {str(i) for i, (_, _, code) in enumerate(stages[:-1])
                if any(op == "RUN" and re.search(r"\b(?:pip3?\s+install|uv\s+(?:pip\s+install|sync)|poetry\s+install)\b", arg)
                       for op, arg in code)}
    aliases = {alias: str(i) for i, (_, alias, _) in enumerate(stages[:-1]) if alias is not None}
    copy_sources = [m[1].lower() for op, arg in runtime if op == "COPY"
                    for m in re.finditer(r"(?:^|\s)--from=(\S+)", arg)]
    users = [arg.split()[0].split(":")[0].lower() for op, arg in runtime if op == "USER"]
    health = [arg for op, arg in runtime if op == "HEALTHCHECK"]
    checks = {
        "instalacja w etapie build": bool(builders),
        "runtime python:3.12-slim": image.removeprefix("docker.io/library/").split("@")[0] == "python:3.12-slim",
        "COPY --from wskazuje etap build": any(aliases.get(src, src) in builders for src in copy_sources)
            and all(not src.isdecimal() or int(src) < len(stages) - 1 for src in copy_sources),
        "użytkownik końcowy nie-root": bool(users) and users[-1] not in {"root", "0"},
        "HEALTHCHECK": bool(health) and health[-1].upper() != "NONE",
        "EXPOSE 8000": any(op == "EXPOSE" and any(p in {"8000", "8000/tcp"} for p in arg.split())
                          for op, arg in runtime),
    }
    return _required_checks(checks)


def _required_checks(checks: dict[str, bool]) -> tuple[float, str]:
    missing = [name for name, met in checks.items() if not met]
    if not missing:
        return 1.0, "ok"
    return min(sum(checks.values()) / len(checks), 0.5), "brak: " + ", ".join(missing)


def _openapi(text: str) -> tuple[float, str]:
    import yaml

    from ..util import extract_code

    body = extract_code(text, ("yaml", "yml", "json")) or text
    try:
        document = yaml.safe_load(body)
    except (yaml.YAMLError, RecursionError):
        return 0.0, "niepoprawny dokument YAML"

    def mapping(value):
        return value if isinstance(value, dict) else {}

    def resolve(value):
        # Tylko odwołania lokalne, nie pobieramy zewnętrznych dokumentów.
        seen = set()
        while isinstance(ref := mapping(value).get("$ref"), str) and ref.startswith("#/"):
            if ref in seen:
                return {}
            seen.add(ref)
            value = document
            for name in ref[2:].split("/"):
                value = mapping(value).get(name.replace("~1", "/").replace("~0", "~"))
        return mapping(value)

    def parameters(path, operation):
        result = {}
        for source in (path, operation):
            entries = source.get("parameters")
            if isinstance(entries, list):
                for entry in entries:
                    param = resolve(entry)
                    name, location = param.get("name"), param.get("in")
                    if isinstance(name, str) and isinstance(location, str):
                        result[name, location] = param
        return result

    doc = mapping(document)
    paths = mapping(doc.get("paths"))
    tasks = mapping(paths.get("/tasks"))
    detail = mapping(paths.get("/tasks/{id}"))
    get, post, patch = (mapping(tasks.get("get")), mapping(tasks.get("post")), mapping(detail.get("patch")))
    created = mapping(post.get("responses"))
    created = resolve(created.get("201", created.get(201)))
    absent = mapping(patch.get("responses"))
    absent = resolve(absent.get("404", absent.get(404)))
    headers = mapping(created.get("headers"))
    schemas = mapping(mapping(doc.get("components")).get("schemas"))
    task_schema = resolve(schemas.get("Task"))
    properties = mapping(task_schema.get("properties"))
    status = resolve(properties.get("status"))
    states = status.get("enum")
    location = next((resolve(v) for k, v in headers.items()
                     if isinstance(k, str) and k.lower() == "location"), {})
    return _required_checks({
        "OpenAPI 3.1": bool(re.fullmatch(r"3\.1\.\d+", str(doc.get("openapi", "")))),
        "GET /tasks z filtrem query status": ("status", "query") in parameters(tasks, get)
            and bool(mapping(get.get("responses"))),
        "POST /tasks: Location przy 201": isinstance(created.get("description"), str)
            and (bool(resolve(location.get("schema"))) or bool(mapping(location.get("content")))),
        "PATCH /tasks/{id}: wymagany id w ścieżce i odpowiedź 404":
            parameters(detail, patch).get(("id", "path"), {}).get("required") is True
            and isinstance(absent.get("description"), str),
        "Task z id, title i status": resolve(properties.get("id")).get("type") == "integer"
            and resolve(properties.get("title")).get("type") == "string"
            and isinstance(states, list) and sorted(x for x in states if isinstance(x, str)) == ["done", "open"]
            and len(states) == 2,
    })


def _paginacja(text: str) -> tuple[float, str]:
    """F0490: rozpoznaje nazwy parametrów zapytania osobno od pól odpowiedzi."""
    from ..util import fold_diacritics

    low = fold_diacritics((text or "").replace("`", "")).lower()
    name = r"[a-z_][a-z0-9_-]*"
    sep = r"(?:\s*,\s*(?:(?:i|oraz|and)\s+)?|[ \t]+(?:i|oraz|and)[ \t]+)"
    param_list = rf"{name}(?:{sep}{name})*"
    params = set()
    for names in re.findall(
        rf"\b(?:parametr(?:y)?(?:[ \t]+(?:zapytania|wejsciowe|query|url))?\s*[:=]\s*"
        rf"|parametry(?:[ \t]+zapytania)?[ \t]+to[ \t]+"
        rf"|klient[ \t]+(?:wysyla|przesyla|przekazuje|podaje)[ \t]+)({param_list})\b",
        low,
    ):
        params.update(re.split(sep, names))
    for query in re.findall(rf"\?({name}=[^\s<>;\[\]()]+)", low):
        params.update(re.findall(rf"(?:^|&)({name})=", query))
    response_fields = set()
    for names in re.findall(
        rf"\b(?:pole[ \t]+(?:w[ \t]+)?odpowiedzi|w[ \t]+(?:tresci[ \t]+)?odpowiedzi"
        rf"|odpowiedz\s*:|odpowiedz[ \t]+(?:zawiera|zwraca)|serwer[ \t]+zwraca)\s*:?\s*"
        rf"(?!nie\b)"
        rf"(?:(?:zwroc|zwracaj|zwraca|umiesc|przekaz)[ \t]+)?"
        rf"(?:pol[ea][ \t]+)?({param_list})\b",
        low,
    ):
        response_fields.update(re.split(sep, names))
    noise = {"get", "null", "pole", "pola", "zwroc", "zwracaj", "zwraca"}
    response_fields -= noise
    # Nazwa pola może też być parametrem (np. cursor używany w obie strony),
    # ale tylko jeśli została niezależnie nazwana w kontekście zapytania.
    params -= noise
    checks = {
        "metoda kursorowa": "kursor" in low or "keyset" in low,
        "uzasadnienie": any(k in low for k in ("duplikat", "pomini", "przesun", "przesuw")),
        "pole odpowiedzi": bool(response_fields),
        f"2 parametry ({sorted(params)})": len(params) >= 2,
    }
    score = sum(checks.values()) / len(checks)
    if len(params) < 2 or not response_fields:
        score = min(score, 0.5)  # prompt wymaga nazw po obu stronach interfejsu
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _status_codes(text: str) -> tuple[float, str]:
    """F0488: kody wiązane z ETYKIETOWANYMI przypadkami, nie z kolejnością.

    Stare `matches(201.*(400|422).*(400|422)...)` pozwalało na 422 przy
    niepoprawnym JSON — a 422 zakłada poprawną składniowo treść (walidacja
    semantyczna PO udanym parsowaniu). Tu: slot JSON przyjmuje tylko 400,
    jawne 422 w tym slocie tnie do 0.5.
    """
    from ..util import fold_diacritics

    def _slot(label: str) -> str:
        lab = fold_diacritics(label.lower())
        if "uwierzyteln" in lab or "auth" in lab:
            return "auth"
        if "pol" in lab or "wymagan" in lab:  # pole/pola/polu…
            return "pole"
        if "json" in lab or "niepoprawny" in lab or "skladni" in lab:
            return "json"
        if "konflikt" in lab or "duplikat" in lab:
            return "konflikt"
        if "limit" in lab or "przekrocz" in lab or "throttl" in lab or "ratelimit" in lab:
            return "limit"
        if "sukces" in lab or "success" in lab or "ok" in lab:
            return "sukces"
        return ""

    oczekiwane = {"sukces": {201}, "pole": {400, 422}, "json": {400},
                  "konflikt": {409}, "auth": {401}, "limit": {429}}
    dane: dict[str, int] = {}
    for m in re.finditer(r"([^:,\n]{2,40}?):\s*(\d{3})", text or ""):
        slot = _slot(m.group(1))
        if slot and slot not in dane:
            dane[slot] = int(m.group(2))
    traf = {s: (dane.get(s) in dozw) for s, dozw in oczekiwane.items()}
    score = sum(traf.values()) / len(oczekiwane)
    if dane.get("json") == 422:
        score = min(score, 0.5)  # 422 wymaga poprawnej składni
    notes = [f"{s}={dane.get(s, '?')}({'ok' if ok else 'NIE'})" for s, ok in traf.items()]
    return round(score, 2), " | ".join(notes)


def _idempotent(text: str) -> tuple[float, str]:
    # F0489: bezwarunkowe „PATCH: tak" to błąd (metoda nie jest idempotentna
    # z definicji) — wymagana kwalifikacja (zależy/warunkowo/nie zawsze).
    body = (text or "").lower()
    m_patch = re.search(r"patch\s*:\s*tak\b", body)
    patch_tak = m_patch is not None
    kw = ("zależ", "zalez", "warunk", "nie zawsze", "może być",
          "moze byc", "merge patch", "json merge", "json patch",
          "przyrostow", "z definicji")
    patch_kw = any(k in body for k in kw)
    # Kwalifikator musi stać PRZY „PATCH: tak" (okno ±80) — odległe „zależy"
    # ze śmiecia nie legalizuje bezwarunkowego tak (dryf testu śmieciowego).
    kw_blisko = (m_patch is not None and any(
        k in body[max(0, m_patch.start() - 80):m_patch.end() + 80] for k in kw))
    patch_ok = (patch_kw and not patch_tak) or (patch_tak and kw_blisko)
    checks = {
        "GET tak": re.search(r"get:\s*tak", body) is not None,
        "POST nie": re.search(r"post:\s*nie", body) is not None,
        "PUT tak": re.search(r"put:\s*tak", body) is not None,
        "DELETE tak": re.search(r"delete:\s*tak", body) is not None,
        "PATCH warunkowo": patch_ok,
    }
    score = sum(checks.values()) / len(checks)
    if patch_tak and not kw_blisko:
        score = min(score, 0.5)  # bezwarunkowe „PATCH: tak" to sedno błędu
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())
