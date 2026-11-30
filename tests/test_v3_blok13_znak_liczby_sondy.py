"""Znany zakres literalnego rozpoznawania liczb, nie semantyczny werdykt."""
from dataclasses import replace
from pathlib import Path
import pytest
from localbench.tasks import get_task, build_user_prompt
from localbench.v3.spec import TaskSpec
from localbench.v3.leakage import _liczby, leakage_probe


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')


@pytest.mark.parametrize('text', ['14','-14','−14','+14'])
def test_aktualny_parser_pomija_znak(text):
    assert _liczby(text) == ['14']


@pytest.mark.parametrize('signed_value', ['14','-14','−14'])
def test_opposite_sign_and_original_sign_match_same_old_declaration(signed_value):
    task=get_task('mat-wyznacznik-2x2')
    initial=TaskSpec.from_task(task)
    assert task.evaluator.expected == -14
    assert initial.forbidden_in_prompt == ('14',)
    modified=replace(task,prompt=task.prompt+'\nWynik: '+signed_value+'.')
    held=replace(initial,prompt=build_user_prompt(modified))
    assert leakage_probe(held)['przecieki'] == ['14']
    assert not leakage_probe(held)['czysty']
    rebuilt=TaskSpec.from_task(modified)
    assert rebuilt.forbidden_in_prompt == () and rebuilt.leakage['czysty']


def test_readme_ujawnia_pominiecie_znaku():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    section=text.split('`manifest/task-spec-v3.json` zawiera deklaratywny',1)[1].split('\n\n',1)[0]
    assert 'znaku' in section and 'ujemn' in section
