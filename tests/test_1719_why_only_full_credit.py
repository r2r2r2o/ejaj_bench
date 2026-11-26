"""test_1719_why_only_full_credit — wyodrębnione z tests/test_shard09_f0420_why_only.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-v-domyslny-argument-mutowalny'


WHY_ONLY = ('Argumenty domyślne są obliczane RAZ, przy DEFINICJI funkcji — lista z nagłówka '
            'jest JEDNYM WSPÓLNYM obiektem. Dopisanie trwa między wywołaniami, więc drugie '
            'wywołanie widzi dwa elementy.')


def test_why_only_full_credit():
    assert _evaluate(get_task(KEY), WHY_ONLY)[0] == 1.0

