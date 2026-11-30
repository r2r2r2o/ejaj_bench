"""Zakazane wartości domyślne/przykłady/const niezależnie od deklaracji liczbowej."""
from dataclasses import replace
import pytest
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec
from localbench.v3.leakage import leakage_probe


def base(schema):
    s=TaskSpec.from_task(get_task('mat-suma-gaussa'))
    return replace(s,prompt='Podaj liczbę.',answer_schema=schema,forbidden_in_prompt=(),
                   expected=None,legacy_task=None,leakage_shape='liczba')


@pytest.mark.parametrize('field',['example','examples','default','const','przyklad','przykład'])
def test_forbidden_fields_flag_even_without_expected_declaration(field):
    s=base({'typ':'number','extra':{field:5}});probe=leakage_probe(s)
    assert not probe['czysty'] and probe['schema_z_zakazanymi_polami'] is True
    public=replace(s,leakage=probe).to_public_dict()
    assert public['leakage']['schema_z_zakazanymi_polami'] is True


def test_legitimate_property_named_default_is_not_a_schema_keyword():
    s=base({'typ':'object','properties':{'default':{'type':'string'},'example':{'type':'number'}}})
    r=leakage_probe(s)
    assert r['czysty'] and not r['schema_z_zakazanymi_polami']


def test_prohibited_keyword_within_a_named_property_is_still_detected():
    s=base({'typ':'object','properties':{'default':{'type':'string','examples':['x']}}})
    assert not leakage_probe(s)['czysty']
    assert leakage_probe(s)['schema_z_zakazanymi_polami']


def test_non_keyword_schema_and_current_public_contract_unchanged():
    s=base({'typ':'number','wynik_pole':'wynik','max_chars':80})
    probe=leakage_probe(s);assert probe['czysty'] and not probe['schema_z_zakazanymi_polami']
    assert 'schema_z_zakazanymi_polami' not in replace(s,leakage=probe).to_public_dict()['leakage']
