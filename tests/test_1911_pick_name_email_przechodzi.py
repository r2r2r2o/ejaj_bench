"""test_1911_pick_name_email_przechodzi — wyodrębnione z tests/test_shard10_f0466_omit_set.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-utility-types")


def test_pick_name_email_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Partial<Pick<User, 'name' | 'email'>>;\n```")[0] == 1.0

