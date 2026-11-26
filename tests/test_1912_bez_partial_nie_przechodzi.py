"""test_1912_bez_partial_nie_przechodzi — wyodrębnione z tests/test_shard10_f0466_omit_set.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-utility-types")


def test_bez_partial_nie_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Omit<User, 'id' | 'createdAt'>;\n```")[0] < 2 / 3

