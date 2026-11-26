"""test_1116_0122_csv_aggregation_formats_amounts_without_false_negatives — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest

def test_0122_csv_aggregation_formats_amounts_without_false_negatives():
    from decimal import Decimal
    task = get_task('csv-agregacja')
    for output in (['North: 301.00', 'South: 75.10', 'East: 10.00'], ['North: 301.0', 'South: 75.1', 'East: 10.0']):
        exec(task.test_code, {'summary': lambda path, values=output: values})
    with pytest.raises(AssertionError):
        exec(task.test_code, {'summary': lambda path: ['North: 301.001', 'South: 75.10', 'East: 10.00']})

