"""test_1935_test_w_komentarzu_nie_wystarcza — wyodrębnione z tests/test_shard10_f0470_guard_predicate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-type-guard")


def test_test_w_komentarzu_nie_wystarcza():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           "  // typeof v === 'string'\n  return Array.isArray(x) && x.every(Boolean);\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3

