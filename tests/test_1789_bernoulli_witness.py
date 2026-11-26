"""test_1789_bernoulli_witness — wyodrębnione z tests/test_shard09_f0442_clt.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_bernoulli_witness():
    # P(średnia z 20 prób Bernoulli(0,01) = 0) ≈ 0,82 — dalekie od normalności.
    assert abs(0.99**20 - 0.8179) < 1e-3

