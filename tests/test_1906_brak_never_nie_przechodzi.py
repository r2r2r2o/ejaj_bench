"""test_1906_brak_never_nie_przechodzi — wyodrębnione z tests/test_shard10_f0465_circle_exponent.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-union-narrowing")


def test_brak_never_nie_przechodzi():
    odp = ("```ts\nexport function area(shape: Shape): number {\n"
           "  switch (shape.kind) {\n"
           "    case 'circle': return Math.PI * shape.r ** 2;\n"
           "    case 'square': return shape.a ** 2;\n  }\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3

