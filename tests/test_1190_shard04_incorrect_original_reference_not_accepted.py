"""test_1190_shard04_incorrect_original_reference_not_accepted — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', [
    'git-h-obsluga-duzych-plikow',
    'git-u-rebase-push-force',
    'wniosk-h-konieczny-czy-wystarczajacy',
])
def test_shard04_incorrect_original_reference_not_accepted(key):
    import json
    from fixture_paths import FIXTURES
    originals = json.loads((FIXTURES / 'shard04_reference_cases.json').read_text(encoding='utf-8'))
    task = get_task(key)
    score = _evaluate(task, originals[key])[0]
    if key == 'git-h-obsluga-duzych-plikow':
        # Błędne twierdzenie o deltach nie odbiera punktów za obie poprawki.
        assert score == 2/3
    else:
        assert score < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 2/3

