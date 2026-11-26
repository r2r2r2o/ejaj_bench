"""test_0528_salary_binds_values_and_credits_plain_language_explanation — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_salary_binds_values_and_credits_plain_language_explanation():
    key = 'stat-h-srednia-a-mediana-dochnen'
    explanation = ('Mediana lepiej opisuje typowe wynagrodzenie, ponieważ większość '
                   'osób (9 z 10) zarabia mniej niż średnia.')
    right = ('Średnia wynagrodzenia wynosi **7600 zł**.\n'
             'Mediana wynagrodzeń wynosi **4000 zł**.\n' + explanation)
    assert grade(key, right) == 1.0
    wrong = right.replace('4000 zł', '5000 zł').replace('Mediana lepiej', 'Po posortowaniu wartość środkowa lepiej')
    assert 0 < grade(key, wrong) < PASS_THRESHOLD
    unbound = 'Pensje to 7600 i 4000. ' + explanation
    assert grade(key, unbound) < PASS_THRESHOLD

