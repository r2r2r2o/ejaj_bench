"""test_1319_independent_two_point_distribution_confirms_squared_mean_formula — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import itertools

def test_independent_two_point_distribution_confirms_squared_mean_formula():
    import itertools
    samples=[(x,y) for x,y in itertools.product((-1,3),(-1,5))]
    mean_x=sum(x for x,_ in samples)/4
    mean_y=sum(y for _,y in samples)/4
    mean_xy=sum(x*y for x,y in samples)/4
    variance_xy=sum((x*y-mean_xy)**2 for x,y in samples)/4
    assert (mean_x,mean_y,mean_xy,variance_xy)==(1,2,2,61)
    assert variance_xy == 36+4*mean_y**2+9*mean_x**2
    assert variance_xy != 36+4*mean_y+9*mean_x

