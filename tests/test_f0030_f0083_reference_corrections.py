"""Reference-only findings: independent witnesses, active task and alternatives.

F0030/F0083 did not include a scored historical reproduction, so these tests
make no claim about the historical grading score or the complete set of valid
answers. The toy models make the logical direction of each correction explicit.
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


def test_f0083_identity_adapter_requests_page_too_early():
    offsets = [0, 1, 2]
    correct_pages = [offset + 1 for offset in offsets]
    wrong_pages = list(offsets)
    assert correct_pages == [1, 2, 3]
    assert wrong_pages == [0, 1, 2]
    assert all(wrong == correct - 1 for wrong, correct in zip(wrong_pages, correct_pages))
    assert 3 not in wrong_pages

    task = get_task('wzorce-h-adapter-ukrywa-semantyke')
    assert 'za wcześnie' in task.solution.lower()
    assert 'za daleko' not in task.solution.lower()
    assert _evaluate(task, task.solution)[0] == 1
    alternative = ('Adapter ma zachować semantykę i kontrakt: konwersja page = offset + 1. '
        'Bez niej żądania dla offsetów 0, 1, 2 to strony 0, 1, 2, zamiast 1, 2, 3; '
        'żądanie jest o jeden za wcześnie, ostatniej strony brak. '
        'Testuj granice pierwszej i ostatniej strony.')
    assert _evaluate(task, alternative)[0] == 1
