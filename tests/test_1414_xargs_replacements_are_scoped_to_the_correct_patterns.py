"""test_1414_xargs_replacements_are_scoped_to_the_correct_patterns — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer', [
 "Nazwy ze spacjami są ryzykowne. `find . -delete`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`.",
 "Nazwy ze spacjami są ryzykowne. `find . -name '*.txt' -exec rm -- {} +`; `find . -type f -printf x | wc -c`.",
 "Spacje są niebezpieczne. `find . -name '*.log' -exec rm -- {} +`; `find . -maxdepth 1 -name '*.txt' -printf x | wc -c`.",
 "Spacje są niebezpieczne. `find . -delete -name '*.txt'`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`.",
])
def test_xargs_replacements_are_scoped_to_the_correct_patterns(answer):
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score < PASS_THRESHOLD, detail

