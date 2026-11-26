"""test_1114_0121_csv_reference_empty_quoted_and_crlf — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0121_csv_reference_empty_quoted_and_crlf():
    task = get_task('csv-parser')
    namespace = {}
    exec(task.solution, namespace)
    parse = namespace['parsuj_csv']
    assert parse('""') == [['']]
    assert parse('a,b\r\nc,d\r\n') == [['a', 'b'], ['c', 'd']]
    assert parse('"a\r\nb"') == [['a\r\nb']]
    exec(task.test_code, namespace)

