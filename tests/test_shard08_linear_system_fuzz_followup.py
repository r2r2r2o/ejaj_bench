"""Fuzz znalazł wyjątek dla przecinka dziesiętnego w zadaniu shardu 08."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

@pytest.mark.parametrize('answer', ['x=3,0, y=1,0', 'x=+3.0, y=+1.0', 'x=3, y=1'])
def test_equivalent_solutions(answer):
 assert _evaluate(get_task('mat-uklad-macierzowy'),answer)[0]==1

@pytest.mark.parametrize('answer', ['x=3,32, y=1','x=3, y=1; x=4','x=3, y=1; y=2'])
def test_wrong_or_conflicting_assignments_not_full(answer):
 assert _evaluate(get_task('mat-uklad-macierzowy'),answer)[0]<1


def test_fuzz_crash_regression():
 answer='×łcę×ęł3aY]Ż9y>³5-ń>\n:Ł× 9−b>\nb ł\nZ²ęAżźó=91−ó(+=5=C3Ł.aX=6,62(23³4a'
 score,_=_evaluate(get_task('mat-uklad-macierzowy'),answer)
 assert 0<=score<=1
