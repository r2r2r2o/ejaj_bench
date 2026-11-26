"""test_1225_0171_rls_requires_owner_equality_in_policy — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0171_rls_requires_owner_equality_in_policy():
    task = get_task('pg-rls-statycznie')
    template = ('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
                'CREATE POLICY p ON dokumenty FOR SELECT USING ({});\n'
                'Po samym ENABLE bez polityki obowiązuje default deny dla zwykłych użytkowników.')
    assert _evaluate(task, template.format('wlasciciel = current_user'))[0] == 1
    assert _evaluate(task, template.format('current_user = wlasciciel'))[0] == 1
    for wrong in ('current_user IS NOT NULL', 'wlasciciel = current_user OR TRUE',
                  'NOT (wlasciciel = current_user)', 'wlasciciel <> current_user'):
        assert _evaluate(task, template.format(wrong))[0] == 0
    assert _evaluate(task, template.format('wlasciciel = current_user') +
                     '\nCREATE POLICY p2 ON dokumenty USING (true);')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

