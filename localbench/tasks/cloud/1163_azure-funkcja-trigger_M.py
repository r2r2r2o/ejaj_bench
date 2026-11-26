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
    Task(key="azure-funkcja-trigger", domain="azure", difficulty=3, tags=STATIC,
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
