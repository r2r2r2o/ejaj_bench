"""test_1533_references — wyodrębnione z tests/test_shard08_polish_units.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',[
 'pl-gramatyka-przypadki','pl-czesci-mowy','pl-antonimy','pl-poprawnosc','pl-skladnia',
 'pl-ortografia','pl-homonimy','wiedza-h-przeliczniki','wiedza-nauka','basic-html',
 'clean-naming','wiedza-informatyka'])
def test_references(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

