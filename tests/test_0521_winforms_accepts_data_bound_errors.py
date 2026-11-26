"""test_0521_winforms_accepts_data_bound_errors — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

FORM = 'winforms-h-errorprovider'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_winforms_accepts_data_bound_errors():
    answer = ('Przypinam DataSource komponentu ErrorProvider do BindingSource. Model przez IDataErrorInfo '
              'zwraca tekst dla danej właściwości, co pokazuje ikonę przy polu. Po poprawieniu danych model '
              'zwraca pusty napis dla tej właściwości i odświeżam powiązanie.')
    assert grade(FORM, answer) == 1.0

