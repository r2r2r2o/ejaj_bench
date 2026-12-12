"""Karty kandydatów rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.tasks import get_task
from localbench.sandbox import require_host_isolation
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key, answer, expected):
    task = get_task(key)
    score, detail = evaluate_response_b(task, reference_solution(task) if answer is None else answer)
    assert score == expected, detail


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('6', 1),
    ('Wynik: 6,0 h.', 1),
    ('Zbiornik napełni się po sześciu godzinach.', 1),
    ('Czas: 18/3 godzin.', 1),
    (r'Wynik: \(\boxed{6}\) h.', 1),
    ('Odpowiedź: 3,75 h.', 0),
    ('6 minut', 0),
    ('Tempo netto: 1/6 zbiornika na godzinę.', 0),
    ('Wynik: 6 h. Ostatecznie: 9 h.', 0),
    ('Nie 6 h, lecz 10 h.', 0),
    ('Nie jest prawdą, że zbiornik napełni się po 6 h.', 0),
])
def test_tank_conclusion_is_a_time_in_hours(answer, expected):
    _check('mat-hard-3-zbiornik', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('Decyzja: eskaluj', 1),
    ('**Decyzja:** **eskaluj**.', 1),
    ('Decyzja: eskaluj (reguła progu kwotowego)', 1),
    ('Decyzja: zatwierdź', 0),
    ('Decyzja: odrzuć', 0),
    ('Decyzja: eskaluj albo zatwierdź', 0),
    ('Decyzja: eskaluj. Ostatecznie: zatwierdź.', 0),
    ('Decyzja: eskalujmy tylko przy braku historii.', 0),
    ('Decyzja: eskaluj, a potem zatwierdź.', 0),
])
def test_decision_is_one_asserted_action(answer, expected):
    _check('logika-decyzje', answer, expected)


_MANAGER = 'It was the manager who approved the budget. '
_BUDGET = 'It was the budget that the manager approved. '


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_MANAGER + _BUDGET + 'The focus shifts, but the underlying event stays the same.', 1),
    (_MANAGER + 'It was the budget that was approved by the manager. '
     'The two clauses preserve the proposition and foreground different constituents.', 1),
    ('The person who approved the budget was the manager. What the manager approved was the budget. '
     'The meaning remains unchanged; the first cleft foregrounds the person and the second the thing.', 1),
    (_MANAGER + _BUDGET, 0.5),
    ('Manager focus: ' + _MANAGER + 'Budget focus: ' + _BUDGET + 'The proposition stays the same.', 0.75),
    ('It was the manager who rejected the budget. ' + _BUDGET, 0.25),
    (_MANAGER + _BUDGET + 'Same meaning, different focus. Nobody approved the budget.', 0.5),
    (_BUDGET + _MANAGER + 'Same meaning, different focus.', 0.5),
    ('The manager rejected the budget outright.', 0),
])
def test_cleft_credits_each_rewrite_and_each_explanation_component(answer, expected):
    _check('en-u-cleft-sentences', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ("""JSONPath: $['orders'][? 'paid'==@['status']]['items'][:]['sku']""", 1),
    ("""JSONPath: $.orders[?@.status=="paid"].items.*.sku""", 1),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku — zwraca kody.""", 1),
    ("""JSONPath: $.customers[?(@.status=='paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='Paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].other.items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[0].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status='paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku.fake""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='unpaid')].items[*].price""", 0),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku\nJSONPath: $.orders[*].id""", 0),
])
def test_jsonpath_binds_filter_and_projection_as_one_path(answer, expected):
    _check('json-jsonpath', answer, expected)


_BISECT = """from bisect import bisect_left

def bsearch(xs, target):
    i = bisect_left(xs, target)
    if i < len(xs) and xs[i] == target:
        return i
    return -1
"""

_RECURSIVE = """def bsearch(xs, target):
    def search(first, end):
        if first >= end:
            return -1
        mid = (first + end) // 2
        value = xs[mid]
        if value == target:
            return mid
        if value < target:
            return search(mid + 1, end)
        return search(first, mid)
    return search(0, len(xs))
"""

_LINEAR = """def bsearch(xs, target):
    for i, value in enumerate(xs):
        if value == target:
            return i
    return -1
"""

_LIST_INDEX = """def bsearch(xs, target):
    try:
        return xs.index(target)
    except ValueError:
        return -1
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_BISECT, 1, id='standard-library'),
    pytest.param(_RECURSIVE, 1, id='recursive'),
    pytest.param(_LINEAR, 0.5, id='linear-iteration'),
    pytest.param(_LIST_INDEX, 0.5, id='linear-list-index'),
    pytest.param(_BISECT.replace('    i =', '    xs = xs.copy()\n    i ='), 0.5, id='linear-copy'),
    pytest.param(_BISECT.replace('    return -1', '    return i'), 0, id='insertion-index-on-miss'),
    pytest.param(_BISECT.replace('        return i', '        return xs[i]'), 0, id='returns-value'),
    pytest.param(_BISECT.replace('    i =', '    if len(xs) == 1:\n        return 0\n    i ='), 0,
                 id='singleton-false-positive'),
    pytest.param(_BISECT.replace('    i =', '    if xs and target < xs[0]:\n        return 0\n    i ='), 0,
                 id='below-first-element'),
    pytest.param('def bsearch(xs, target):\n    return -1\n', 0, id='always-missing'),
])
def test_binary_search_grades_correctness_and_logarithmic_work(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('alg-binary-search-kod', None if code is None else f'```python\n{code}\n```', expected)
