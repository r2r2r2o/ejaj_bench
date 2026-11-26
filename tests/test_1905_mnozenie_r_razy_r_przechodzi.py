"""test_1905_mnozenie_r_razy_r_przechodzi — wyodrębnione z tests/test_shard10_f0465_circle_exponent.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_mnozenie_r_razy_r_przechodzi():
    odp = SZABLON.format(circle="Math.PI * shape.r * shape.r", square="shape.a * shape.a")
    assert _evaluate(TASK, odp)[0] == 1.0

