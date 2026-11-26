"""test_1934_podwojne_cudzyslowy_przechodza — wyodrębnione z tests/test_shard10_f0470_guard_predicate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-type-guard")


def test_podwojne_cudzyslowy_przechodza():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           '  return Array.isArray(x) && x.every((v) => typeof v === "string");\n}\n```')
    assert _evaluate(TASK, odp)[0] == 1.0

