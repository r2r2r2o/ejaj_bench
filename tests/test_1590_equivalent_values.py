"""test_1590_equivalent_values — wyodrębnione z tests/test_shard08_units_format_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('a,b,c',[
 ('1000','3600','1000'),('1 000','3 600','1 000'),
 ('1000,0','3600,00','+1000.0'),('1\u00a0000','3\u00a0600','1\u00a0000')])
def test_equivalent_values(a,b,c):
 t=get_task('basic-jednostki');assert _evaluate(t,f'1) {a} m, 2) {b} s, 3) {c} B')[0]==1

