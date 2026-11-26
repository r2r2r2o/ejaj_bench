"""test_1917_status_w_konkatenacji_przechodzi — wyodrębnione z tests/test_shard10_f0467_error_status.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-async-error")


def test_status_w_konkatenacji_przechodzi():
    odp = ("```ts\nexport async function fetchJson<T>(url: string): Promise<T> {\n"
           "  const res = await fetch(url);\n"
           "  if (!res.ok) throw new Error('HTTP ' + res.status);\n"
           "  return (await res.json()) as T;\n}\n```")
    assert _evaluate(TASK, odp)[0] == 1.0

