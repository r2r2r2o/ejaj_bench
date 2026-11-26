"""test_1102_0101_0102_android_io_and_permission_conditions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0101_0102_android_io_and_permission_conditions():
    threads = get_task('androidsdk-u-watki-a-glowny')
    answer = ('Sieć blokująca na main thread powoduje zastygnięcie UI. '
              'Użyj withContext(Dispatchers.IO) do blockingRequest(); kontynuacja wraca na Dispatchers.Main. '
              'Obsłuż wyjątki i anulowanie wraz z cyklem życia.')
    assert _evaluate(threads, answer)[0] == 1
    permissions = get_task('androidsdk-h-uprawnienie-a-poziom')
    assert 'targetSdk' in permissions.solution and 'innych aplikacji' in permissions.solution
    assert _evaluate(permissions, permissions.solution)[0] == 1

