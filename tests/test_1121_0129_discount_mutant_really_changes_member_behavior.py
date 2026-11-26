"""test_1121_0129_discount_mutant_really_changes_member_behavior — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0129_discount_mutant_really_changes_member_behavior():
    task = get_task('kod-test-jednostkowy')
    assert 'return price * 0.9  # błąd' in task.test_code
    assert .9 * 100 != .85 * 100

