"""Regresja F0465: ts-union-narrowing — wykładnik przy właściwej zmiennej.

Wyczerpujący switch z błędnym `Math.PI * shape.r` (brak kwadratu) dawał 1.0,
bo ewaluator widział tylko `Math.PI|**|pow` gdziekolwiek. Nowy wymaga r²
przy r oraz a² przy a; brak kwadratu tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-union-narrowing")
SZABLON = """```ts
export function area(shape: Shape): number {{
  switch (shape.kind) {{
    case 'circle': return {circle};
    case 'square': return {square};
    default: {{ const _e: never = shape; throw new Error('x'); }}
  }}
}}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_brak_kwadratu_w_kole_nie_przechodzi():
    odp = SZABLON.format(circle="Math.PI * shape.r", square="shape.a ** 2")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_brak_kwadratu_w_kwadrature_nie_przechodzi():
    odp = SZABLON.format(circle="Math.PI * shape.r ** 2", square="shape.a * 2")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_mnozenie_r_razy_r_przechodzi():
    odp = SZABLON.format(circle="Math.PI * shape.r * shape.r", square="shape.a * shape.a")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_brak_never_nie_przechodzi():
    odp = ("```ts\nexport function area(shape: Shape): number {\n"
           "  switch (shape.kind) {\n"
           "    case 'circle': return Math.PI * shape.r ** 2;\n"
           "    case 'square': return shape.a ** 2;\n  }\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3
