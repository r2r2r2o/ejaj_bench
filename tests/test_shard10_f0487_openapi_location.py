"""Regresja F0487: rest-openapi — Location przy 201 + filtr status w GET.

Wzorzec deklarował samo description pod 201, a ewaluator nie sprawdzał
Location ani wiązania filtra z GET. Brak Location tnie do 0.5.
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


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bez_location_nie_przechodzi():
    assert _evaluate(TASK, BEZ_LOCATION)[0] < 2 / 3


def test_wzorzec_ma_location():
    assert "location" in (TASK.solution or "").lower()
