"""test_1054_review_0028_tank_reference_is_approximate — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_review_0028_tank_reference_is_approximate():
    task = get_task('v-top-zbiornik-trzy-krany')
    assert '36/11 h ≈ 3 h 16 min' in task.expect

