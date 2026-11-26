"""test_1627_reordered_set_full_credit — wyodrębnione z tests/test_shard09_f0396_allowed_set.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'tf-module-inputs'


def _ref():
    t = get_task(KEY)
    assert t is not None and t.evaluator is not None and t.solution is not None
    # HCL oceniamy statycznie; ten test nie wymaga workera ani Terraform CLI.
    return t.evaluator, t.solution


def test_reordered_set_full_credit():
    evaluate, r = _ref()
    mut = r.replace('["dev", "staging", "prod"]', '["prod", "dev", "staging"]')
    assert evaluate(mut, '')[0] == 1.0

