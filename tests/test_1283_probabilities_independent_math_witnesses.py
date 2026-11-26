"""test_1283_probabilities_independent_math_witnesses — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import math

def test_probabilities_independent_math_witnesses():
    import math
    n=10000; p=1/6; k=1320
    terms=[math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log1p(-p) for i in range(k+1)]
    maxlog=max(terms)
    tail=math.exp(maxlog)*sum(math.exp(x-maxlog) for x in terms)
    assert tail < 1e-20
    assert 1-(5/6)**3 < .5 < 1-(5/6)**4
    assert abs((0.9*1+0.1*31)-4)<1e-12
    assert 1/52 < 1/43 < 1/42
    # X=U,Y=2U,Z=-3U gives sum zero; Z=3U gives variance 36.
    assert sum([1,2,-3])**2==0 and sum([1,2,3])**2==36

