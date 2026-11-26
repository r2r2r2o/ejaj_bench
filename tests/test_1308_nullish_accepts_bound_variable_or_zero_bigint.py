"""test_1308_nullish_accepts_bound_variable_or_zero_bigint — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('example',[
 'Niech x = 0; x ?? 5 daje 0, x || 5 daje 5.',
 'const empty = ""; empty ?? "x" = "", empty || "x" = "x".',
 '0n ?? 5n daje 0n, 0n || 5n daje 5n.',
])
def test_nullish_accepts_bound_variable_or_zero_bigint(example):
    answer='?? dla null i undefined, || dla falsy. '+example
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score==1,detail

