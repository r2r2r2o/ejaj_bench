"""Regresja F0396: tf-module-inputs wymaga dokładnego zestawu allowed.

Zamiana staging→qa (i każdy nadzbiór z obcą wartością) dawała 1.0, bo grader
sprawdzał tylko obecność contains(. Po fixie: dokładny zestaw dev/staging/prod
(dowolna kolejność), obca wartość jawnie zeruje wynik.
"""
from localbench.tasks import get_task

KEY = 'tf-module-inputs'

def _ref():
    t = get_task(KEY)
    assert t is not None and t.evaluator is not None and t.solution is not None
    # HCL oceniamy statycznie; ten test nie wymaga workera ani Terraform CLI.
    return t.evaluator, t.solution

def test_reference_full_credit():
    evaluate, r = _ref()
    assert evaluate(r, '')[0] == 1.0

def test_wrong_allowed_value_zero():
    evaluate, r = _ref()
    assert evaluate(r.replace('staging', 'qa'), '')[0] == 0.0

def test_superset_with_foreign_value_zero():
    evaluate, r = _ref()
    assert evaluate(r.replace('"prod"', '"prod", "qa"'), '')[0] == 0.0

def test_reordered_set_full_credit():
    evaluate, r = _ref()
    mut = r.replace('["dev", "staging", "prod"]', '["prod", "dev", "staging"]')
    assert evaluate(mut, '')[0] == 1.0

def test_incomplete_set_partial_credit():
    evaluate, r = _ref()
    score, _ = evaluate(r.replace(', "prod"', ''), '')
    assert 0.0 < score < 2 / 3


def test_unknown_extra_value_zero():
    evaluate, r = _ref()
    assert evaluate(r.replace('"prod"', '"prod", "sandbox"'), '')[0] == 0.0


def test_comment_and_multiline_literal_list_do_not_change_score():
    evaluate, r = _ref()
    changed = r.replace('["dev", "staging", "prod"]', '[\n      "dev", # not "qa"\n'
                        '      "staging",\n      "prod",\n    ]')
    assert evaluate(f'```hcl\n{changed}\n```', '')[0] == 1.0


def test_contains_must_be_the_validation_expression():
    evaluate, r = _ref()
    assert evaluate(r.replace('var.environment)', 'var.environment) || true'), '')[0] == 0.0


def test_contains_must_check_this_variable():
    evaluate, r = _ref()
    assert evaluate(r.replace('var.environment)', 'var.other)'), '')[0] == 0.0


def test_contains_cannot_expand_the_string_as_an_argument_list():
    evaluate, r = _ref()
    assert evaluate(r.replace('var.environment)', 'var.environment...)'), '')[0] == 0.0


def test_missing_description_does_not_get_full_credit():
    evaluate, r = _ref()
    assert evaluate(r.replace('  description = "Środowisko wdrożenia"\n', ''), '')[0] < 1.0
