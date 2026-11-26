"""test_1761_scaled_support_full_credit — wyodrębnione z tests/test_shard09_f0436_scaled_support.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci'


def test_scaled_support_full_credit():
    valid = ('Kowariancja zero oznacza jedynie brak związku liniowego, nie brak zależności. '
             'Kontrprzykład: X przyjmuje wartości -2, 0, 2 z prawdopodobieństwem 1/3 każde, '
             'a Y = X^2. Wtedy E[X]=0, E[XY]=E[X^3]=0, więc cov=0, a znając X znasz Y dokładnie '
             '— zależność nieliniowa (kwadrat) jest zgodna z zerową kowariancją. Niezależność '
             'pociąga za sobą zerową kowariancję, ale nie odwrotnie.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0

