"""test_1134_0127_unicode_grapheme_clusters_not_code_points — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0127_unicode_grapheme_clusters_not_code_points():
    task = get_task('edge-unicode')
    assert 'regex' in task.prompt and 'klastry grafemów' in task.prompt
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'def char_count(s):\n    return len(s)')[0] == 0
    from localbench.quality import _brak_zaleznosci
    assert _brak_zaleznosci("ModuleNotFoundError: No module named 'regex'") == 'regex'

