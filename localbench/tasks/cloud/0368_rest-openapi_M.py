# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-openapi
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""rest-openapi — REST: specyfikacja OpenAPI 3.1

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _required_checks(checks: dict[str, bool]) -> tuple[float, str]:
    missing = [name for name, met in checks.items() if not met]
    if not missing:
        return 1.0, "ok"
    return min(sum(checks.values()) / len(checks), 0.5), "brak: " + ", ".join(missing)

def _openapi(text: str) -> tuple[float, str]:
    import yaml

    from localbench.util import extract_code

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

_T: list[Task] = [
    Task(
        key="rest-openapi", domain="rest", level=3, lang="pl",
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
""", expect="""openapi: 3.1.0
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
    )
]


def fill() -> None:
    register(_T)
