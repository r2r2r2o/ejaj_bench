"""Jawnie zabronione krótkie liczby a wartości schematu odpowiedzi."""
from dataclasses import replace
import pytest
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec
from localbench.v3.leakage import leakage_probe


def sample(schema,forbidden=('5',)):
    spec=TaskSpec.from_task(get_task('mat-suma-gaussa'))
    return replace(spec,prompt='Podaj liczbę.',answer_schema=schema,
                   forbidden_in_prompt=forbidden,leakage_shape='liczba',
                   expected=None,legacy_task=None)


@pytest.mark.parametrize('value',['5','40','1.5','28.26'])
def test_declared_short_numeric_value_in_schema_flagged(value):
    s=sample({'typ':'number','hint':value},(value,));r=leakage_probe(s)
    assert not r['czysty'] and value in r['przecieki']


def test_numeric_json_value_and_nested_schema_are_examined():
    s=sample({'typ':'number','extra':{'examples':[5]}},('5',))
    assert not leakage_probe(s)['czysty'] and leakage_probe(s)['przecieki']==['5']


def test_legitimate_length_limit_not_treated_as_answer():
    s=sample({'typ':'number','wynik_pole':'wynik','max_chars':80},('80',))
    assert leakage_probe(s)['czysty']


def test_no_declared_number_is_not_invented_from_schema():
    s=sample({'typ':'number','hint':'5'},())
    assert leakage_probe(s)['czysty']
