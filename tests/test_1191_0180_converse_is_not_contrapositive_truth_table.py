"""test_1191_0180_converse_is_not_contrapositive_truth_table — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0180_converse_is_not_contrapositive_truth_table():
    # P=egzamin, Q=stypendium: P⇒Q i ¬Q⇒¬P mają tę samą wartość.
    for p in (False, True):
        for q in (False, True):
            assert ((not p) or q) == (q or (not p))
    assert ((not False) or True) != ((not True) or False)

