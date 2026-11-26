"""test_0518_json_standards_reference_uses_current_rfc — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

PATCH = 'json-u-diff-patch'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_json_standards_reference_uses_current_rfc():
    task = get_task(PATCH)
    assert task is not None and task.solution
    assert '7396' in task.solution
    assert 'w całości' in task.solution and 'tablic' in task.solution
    alternative = ('RFC 6902 opisuje uporządkowane operacje; test sprawdza wartość bazową, a indeks '
                   'tablicy zmienia się po wstawieniu, więc inna baza grozi konfliktem. RFC 7396 zastępuje tablice w całości. '
                   'Zastosowanie do właściwej wersji daje nowy dokument; cofnięcie wymaga starych wartości.')
    assert grade(PATCH, alternative) == 1.0
    assert grade(PATCH, alternative.replace('7396', '9999')) < 1.0
    checked_version = alternative.replace(
        'test sprawdza wartość bazową', 'serwer przez If-Match porównuje ETag klienta z bieżącą wersją',
    )
    assert grade(PATCH, checked_version) == 1.0

