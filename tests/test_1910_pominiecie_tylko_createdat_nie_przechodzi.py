"""test_1910_pominiecie_tylko_createdat_nie_przechodzi — wyodrębnione z tests/test_shard10_f0466_omit_set.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-utility-types")


def test_pominiecie_tylko_createdat_nie_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Partial<Omit<User, 'createdAt'>>;\n```")[0] < 2 / 3

