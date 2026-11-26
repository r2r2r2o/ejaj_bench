"""test_1838_wrong_comment_135_no_credit — wyodrębnione z tests/test_shard09_f0454_octagon_comment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-h-wielokat-wewnetrzny'


PASS = 2 / 3


CODE = 'to osmiokat :bok\n repeat 8 [fd :bok rt 45]\nend\n'


def test_wrong_comment_135_no_credit():
    assert _evaluate(get_task(KEY), CODE + '; Kąt skrętu żółwia to 135 stopni.')[0] < PASS
    assert _evaluate(get_task(KEY), CODE + '; żółw skręca o 135 stopni.')[0] < PASS

