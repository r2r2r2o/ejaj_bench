"""test_1087_0077_azure_function_programming_models_are_alternatives — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0077_azure_function_programming_models_are_alternatives():
    task = get_task('azure-funkcja-trigger')
    v2 = '''import json
import azure.functions as func
app = func.FunctionApp()
@app.route(route="ping", auth_level=func.AuthLevel.ANONYMOUS)
def ping(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(json.dumps({"status": "ok"}), mimetype="application/json")
Host Azure Functions obsługuje trigger HTTP; Consumption skaluje instancje do zera.'''
    v1 = '''function.json: {"bindings": [{"type": "httpTrigger", "direction": "in", "name": "req"}, {"type": "http", "direction": "out", "name": "$return"}]}
import json
import azure.functions as func
def main(req: func.HttpRequest):
    return func.HttpResponse(json.dumps({'status': 'ok'}), mimetype='application/json')
Host Azure Functions w planie Consumption skaluje według ruchu.'''
    assert _evaluate(task, v2)[0] == 1
    assert _evaluate(task, v1)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.expect)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Nie wiem.')[0] == 0

