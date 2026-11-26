"""test_1085_0071_0073_gold_exposes_assumptions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0071_0073_gold_exposes_assumptions():
    quantifiers = get_task('fil-v-kwant-istnienie')
    assert quantifiers is not None and 'niepustej dziedzinie' in quantifiers.prompt
    assert 'same trzy twierdzenia nie są formalnie sprzeczne' in get_task('fil-v-problem-zla').solution.lower()
    assert 'niezgodne' in get_task('fil-v-wolna-wola').solution.lower()

