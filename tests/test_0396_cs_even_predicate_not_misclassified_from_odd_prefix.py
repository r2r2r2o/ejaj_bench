"""test_0396_cs_even_predicate_not_misclassified_from_odd_prefix — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('predicate',[
 'x => x % 2 != 0 ? false : true',
 'x => (x % 2 != 0) == false',
 'x => x % 2 != 0 == false',
 'x => !(x % 2 != 0)',
])
def test_cs_even_predicate_not_misclassified_from_odd_prefix(predicate):
 code=f'public static double AverageEven(int[] numbers) {{ var q = numbers.Where({predicate}); return q.Any() ? q.Average() : 0; }}'
 assert _evaluate(get_task('cs-linq'),code)[0]==1

