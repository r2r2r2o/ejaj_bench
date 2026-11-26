"""test_1423_wrong_answer_not_fully_credited — wyodrębnione z tests/test_shard08_binding_second_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

BAD=[
 ('basic-jednostki','1) 2000 m (nie 1000), 2) 3600 s, 3) 1000 B'),
 ('basic-jednostki','1) 1000 m lub 2000 m, 2) 3600 s, 3) 1000 B'),
 ('basic-pierwiastek-h2o','Wzór: H2O2 (a nie H2O), Masa: 18 u'),
 ('basic-pierwiastek-h2o','Wzór: H2O albo H2O2, Masa: 18 u'),
 ('basic-pierwiastek-h2o','Wzór: H2O, Masa: 18 u; Masa: 18 kg'),
 ('basic-pierwiastek-h2o','Wzór: H2O; Wzór: ; Masa: 18 u'),
 ('wiedza-geografia','1) Wisła albo Odra, 2) Rysy, 3) Śniardwy'),
 ('mat-macierz-jednostkowa','Na przekątnej są jedynki, a poza nią zera. A·I3 = A + I3.'),
 ('wiedza-h-przeliczniki','(a) 1 KM = -735,5 W, (b) 1 KiB = -1024 B = -2^10, (c) 0 K = -273,15 °C. Binarna potęga.'),
 ('pl-gramatyka-przypadki','M: kot albo pies, D: kota, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie'),
]


@pytest.mark.parametrize('key,answer',BAD)
def test_wrong_answer_not_fully_credited(key,answer):
 assert _evaluate(get_task(key),answer)[0]<1

