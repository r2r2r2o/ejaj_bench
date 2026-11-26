"""test_1295_envelope_equal_posterior_is_possible — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_envelope_equal_posterior_is_possible():
    # X = 50/100 uniformly, random envelope. After seeing 100, two equally
    # likely worlds remain: (100,50) and (100,200).
    worlds=[(50,100),(100,50),(100,200),(200,100)]
    others=[other for seen,other in worlds if seen==100]
    assert sorted(others)==[50,200] and sum(others)/len(others)==125

