"""test_1180_0017_prob_set_multiple_values_preserve_correct_answer_and_reject_negation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0017_prob_set_multiple_values_preserve_correct_answer_and_reject_negation():
    from localbench.tasks._internal.ext import prob_set
    ev = prob_set([3.5, 35/12], [None, '35/12'])
    assert ev('E = 3,5; Var = 35/12.')[0] == 1
    assert ev('E = 3,5; Var to nie 35/12, lecz 4.')[0] == 0.5

