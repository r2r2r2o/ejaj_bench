"""test_1521_fuzz_crash_regression — wyodrębnione z tests/test_shard08_linear_system_fuzz_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_fuzz_crash_regression():
 answer='×łcę×ęł3aY]Ż9y>³5-ń>\n:Ł× 9−b>\nb ł\nZ²ęAżźó=91−ó(+=5=C3Ł.aX=6,62(23³4a'
 score,_=_evaluate(get_task('mat-uklad-macierzowy'),answer)
 assert 0<=score<=1

