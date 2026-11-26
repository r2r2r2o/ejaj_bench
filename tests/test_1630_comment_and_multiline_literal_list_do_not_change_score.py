"""test_1630_comment_and_multiline_literal_list_do_not_change_score — wyodrębnione z tests/test_shard09_f0396_allowed_set.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'tf-module-inputs'


def _ref():
    t = get_task(KEY)
    assert t is not None and t.evaluator is not None and t.solution is not None
    # HCL oceniamy statycznie; ten test nie wymaga workera ani Terraform CLI.
    return t.evaluator, t.solution


def test_comment_and_multiline_literal_list_do_not_change_score():
    evaluate, r = _ref()
    changed = r.replace('["dev", "staging", "prod"]', '[\n      "dev", # not "qa"\n'
                        '      "staging",\n      "prod",\n    ]')
    assert evaluate(f'```hcl\n{changed}\n```', '')[0] == 1.0

