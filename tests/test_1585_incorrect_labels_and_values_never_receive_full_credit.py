"""test_1585_incorrect_labels_and_values_never_receive_full_credit — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('prog-big-o','1) O(1), 2) O(log n), 3) O(n)'),
 ('mat-rzad','rząd = 1'),
 ('mat-macierz-jednostkowa','I3 ma jedynki na przekątnej i zera poza nią. A·I3 = 0'),
 ('mat-mnozenie-nieprzemienne','A·B = [[3,4],[1,2]], B·A = [[2,1],[4,3]]'),
 ('mat-mnozenie','A·B = [[19,22,43,50]]'),
 ('mat-transpozycja','Aᵀ = [[1,4,2,5,3,6]]'),
 ('basic-planety','Planety: Neptun, Uran, Saturn, Jowisz, Mars, Ziemia, Wenus, Merkury.'),
 ('basic-planety','Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun, Pluton.'),
 ('basic-pierwiastek-h2o','Wzór: H2O, Masa: 180 u.'),
 ('wiedza-geografia','1) Rysy, 2) Śniardwy, 3) Wisła'),
 ('basic-jednostki','1) 1000 m, 2) 3600 s, 3) 2048 B'),
])
def test_incorrect_labels_and_values_never_receive_full_credit(key,answer):
 assert _evaluate(get_task(key),answer)[0] < 1

