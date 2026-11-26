"""test_1591_wrong_first_value — wyodrębnione z tests/test_shard08_units_format_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('a',['1000.5','1000,1','10000','-1000','2000 (nie 1000)'])
def test_wrong_first_value(a):
 t=get_task('basic-jednostki');assert _evaluate(t,f'1) {a} m, 2) 3600 s, 3) 1000 B')[0]<1

