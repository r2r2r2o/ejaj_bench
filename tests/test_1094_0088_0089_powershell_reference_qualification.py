"""test_1094_0088_0089_powershell_reference_qualification — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0088_0089_powershell_reference_qualification():
    errors = get_task('ps-u-blad-a-terminacja')
    assert 'nieobsłużony' in errors.solution.lower() and 'kod wyjścia 1' in errors.solution.lower()
    assert 'sam wyjątek nie oznacza' not in errors.solution.lower()
    pipeline = get_task('powershell-h-pipeline-a-zmienna')
    assert '$x[0]' in pipeline.solution and 'działają' in pipeline.solution
    assert 'już się nie uda' not in pipeline.solution
    assert _evaluate(pipeline, pipeline.solution)[0] == 1

