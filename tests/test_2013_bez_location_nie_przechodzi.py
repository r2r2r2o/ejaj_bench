"""test_2013_bez_location_nie_przechodzi — wyodrębnione z tests/test_shard10_f0487_openapi_location.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-openapi")


BEZ_LOCATION = """openapi: 3.1.0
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
"""


def test_bez_location_nie_przechodzi():
    assert _evaluate(TASK, BEZ_LOCATION)[0] < 2 / 3

