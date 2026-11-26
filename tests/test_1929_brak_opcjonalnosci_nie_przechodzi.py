"""test_1929_brak_opcjonalnosci_nie_przechodzi — wyodrębnione z tests/test_shard10_f0469_param_name.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-strict-null")


def test_brak_opcjonalnosci_nie_przechodzi():
    odp = ("```ts\nexport function greet(name: string): string {\n"
           "  return `Cześć, ${name}!`;\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3

