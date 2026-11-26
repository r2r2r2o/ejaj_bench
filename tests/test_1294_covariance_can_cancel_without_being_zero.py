"""test_1294_covariance_can_cancel_without_being_zero — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import math
import itertools

def test_covariance_can_cancel_without_being_zero():
    import itertools, math
    points=[(u,2*u,-2*u/3+math.sqrt(77)*v/3) for u,v in itertools.product((-1,1),repeat=2)]
    cov=lambda i,j: sum(p[i]*p[j] for p in points)/len(points)
    assert [round(cov(i,i),8) for i in range(3)]==[1,4,9]
    assert abs(sum(cov(i,j) for i,j in ((0,1),(0,2),(1,2))))<1e-12
    assert cov(0,1)!=0 and abs(sum(sum(p)**2 for p in points)/4-14)<1e-12

