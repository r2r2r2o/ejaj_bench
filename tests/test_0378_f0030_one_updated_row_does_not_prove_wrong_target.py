"""test_0378_f0030_one_updated_row_does_not_prove_wrong_target — wyodrębnione z tests/test_audit_reference_corrections.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0030_one_updated_row_does_not_prove_wrong_target():
    # One intended target is updated; only the alert marker changes. All
    # observations hold although WHERE selected the correct row.
    target = 7
    data = {7: {'corrupt': True, 'alert': True}}
    selected = [key for key in data if key == target]
    for key in selected:
        data[key]['alert'] = False
    assert len(selected) == 1
    assert selected == [target]
    assert not data[target]['alert'] and data[target]['corrupt']

    task = get_task('bledy-v-komenda-na-zlym-obiekcie')
    solution = task.solution.lower()
    assert 'nie wynika' in solution and 'hipotez' in solution
    assert _evaluate(task, task.solution)[0] == 1
    alternative = ('Możliwy właściwy rekord, ale zmieniono tylko znacznik alertu, '
        'a dane nadal błędne; nie wiadomo, czy błędny był warunek WHERE. '
        'Przed zmianą sprawdź cel i oczekiwaną liczbę rekordów, wykonaj dry-run '
        'i kopię, a po zmianie weryfikuj dane niezależnie od alertów.')
    assert _evaluate(task, alternative)[0] == 1

