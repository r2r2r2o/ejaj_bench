"""test_1720_fix_only_no_credit — wyodrębnione z tests/test_shard09_f0420_why_only.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-v-domyslny-argument-mutowalny'


FIX_ONLY = 'Użyj None jako wartości domyślnej i twórz nową listę w środku funkcji. Kopiuj argument.'


def test_fix_only_no_credit():
    assert _evaluate(get_task(KEY), FIX_ONLY)[0] == 0.0

