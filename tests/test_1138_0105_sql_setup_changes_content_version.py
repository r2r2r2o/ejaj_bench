"""test_1138_0105_sql_setup_changes_content_version — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
from localbench.tasks import get_task

def test_0105_sql_setup_changes_content_version():
    import copy
    from localbench.tasks_version import sygnatura_zadania
    original = get_task('sqlite-podstawy')
    altered = copy.copy(original)
    altered.sql_setup += "\nINSERT INTO pracownicy VALUES (99,'Inny',4000);"
    assert sygnatura_zadania(original, lambda *_: (0, ''))['content'] != sygnatura_zadania(altered, lambda *_: (0, ''))['content']

