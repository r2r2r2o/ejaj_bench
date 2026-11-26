"""test_1097_0093_0095_yaml_reference_scopes — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0093_0095_yaml_reference_scopes():
    merge = get_task('yaml-v-kotwice-merge')
    assert '<<: [*a, *b]' in merge.solution and 'nieprzenośne' in merge.solution
    scope = get_task('yaml-h-kotwica-zakres')
    assert 'wiele dokumentów' in scope.solution and 'ten sam dokument = ten sam plik' not in scope.solution
    assert _evaluate(scope, scope.solution)[0] == 1

