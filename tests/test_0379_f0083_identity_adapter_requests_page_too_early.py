"""test_0379_f0083_identity_adapter_requests_page_too_early — wyodrębnione z tests/test_audit_reference_corrections.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0083_identity_adapter_requests_page_too_early():
    offsets = [0, 1, 2]
    correct_pages = [offset + 1 for offset in offsets]
    wrong_pages = list(offsets)
    assert correct_pages == [1, 2, 3]
    assert wrong_pages == [0, 1, 2]
    assert all(wrong == correct - 1 for wrong, correct in zip(wrong_pages, correct_pages))
    assert 3 not in wrong_pages

    task = get_task('wzorce-h-adapter-ukrywa-semantyke')
    assert 'za wcześnie' in task.solution.lower()
    assert 'za daleko' not in task.solution.lower()
    assert _evaluate(task, task.solution)[0] == 1
    alternative = ('Adapter ma zachować semantykę i kontrakt: konwersja page = offset + 1. '
        'Bez niej żądania dla offsetów 0, 1, 2 to strony 0, 1, 2, zamiast 1, 2, 3; '
        'żądanie jest o jeden za wcześnie, ostatniej strony brak. '
        'Testuj granice pierwszej i ostatniej strony.')
    assert _evaluate(task, alternative)[0] == 1

