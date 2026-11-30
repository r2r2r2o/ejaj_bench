# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-funkcja-trigger
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""azure-funkcja-trigger — Azure Functions: trigger HTTP

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import json

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="azure-funkcja-trigger", domain="azure", level=3, tags=STATIC,
             title="Azure Functions: trigger HTTP",
             prompt=("Napisz funkcję Azure Functions (Python) z triggerem HTTP, która zwraca "
                     "`{'status': 'ok'}`. Pokaż dekorator `@app.route` albo `function.json` "
                     "i wyjaśnij model hostingu."),
             max_tokens=550,
             # v1 (function.json) i v2 (dekorator) są alternatywami.
             # Jest to kontrola statyczna elementów, nie wykonanie funkcji.
             evaluator=must_have([["@app.route", "httptrigger"], ["def "],
                                  ["httpresponse"], ["json.dumps", "application/json"],
                                  ["consumption", "skalow", "skaluje", "scale", "plan hosting"]]),
             expect=("```python\nimport json\nimport azure.functions as func\n"
                     "app = func.FunctionApp()\n"
                     "@app.route(route='ping')\n"
                     "def ping(req: func.HttpRequest) -> func.HttpResponse:\n"
                     "    return func.HttpResponse(json.dumps({'status': 'ok'}), "
                     "mimetype='application/json')\n```\n"
                     "Host Azure Functions obsługuje trigger; plan Consumption skaluje instancje "
                     "zależnie od ruchu, również do zera."))
]


def fill() -> None:
    register(_T)
