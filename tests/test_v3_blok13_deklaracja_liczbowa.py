"""Jawny ograniczony kontrprzykład dla deklaracji numerycznej sondy."""
from dataclasses import replace
from pathlib import Path

import pytest
from localbench.tasks import Task, build_user_prompt, get_task
from localbench.tasks._internal.ext import num
from localbench.v3.leakage import leakage_probe
from localbench.v3.spec import TaskSpec


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_odtworzenie_speca_moze_zgubic_deklaracje():
    task = Task(key='fikcyjna-liczba', domain='matematyka', title='Test',
                prompt='Podaj liczbę.', expect='42', evaluator=num(42), level=2)
    original = TaskSpec.from_task(task)
    changed = replace(task, prompt='Podaj liczbę. Odpowiedź to 42.')
    old_declaration = replace(original, prompt=build_user_prompt(changed))
    rebuilt = TaskSpec.from_task(changed)
    assert original.forbidden_in_prompt == ('42',)
    assert leakage_probe(original)['czysty'] is True
    assert leakage_probe(old_declaration)['czysty'] is False
    assert leakage_probe(old_declaration)['przecieki'] == ['42']
    assert rebuilt.forbidden_in_prompt == ()
    assert leakage_probe(rebuilt)['czysty'] is True  # znana luka, nie akceptacja wycieku


def test_dopisek_wyniku_do_promptu_jest_wykrywany_przez_straz():
    """Po poprawce generatora (2026-11-29, pelna akceptacja usera) deklaracja
    liczbowa to fragment odpowiedzi ewaluatora, wiec dopisanie wyniku do promptu
    jest WYKRYWANE. Przypina po-naprawiane zachowanie (wczesniej heurystyka
    deklarowala '5' i dopisany wynik 2 umykal strazy)."""
    task = get_task('mat-logarytm')
    original = TaskSpec.from_task(task)
    assert original.forbidden_in_prompt == ('2',)
    changed = replace(task, prompt=task.prompt + '\nWynik: 2.')
    unchanged_declaration = replace(original, prompt=build_user_prompt(changed))
    rebuilt = TaskSpec.from_task(changed)
    assert leakage_probe(unchanged_declaration)['czysty'] is False
    assert leakage_probe(rebuilt)['czysty'] is True
    assert rebuilt.forbidden_in_prompt == ('5',)
    # Oryginalny task nie zawiera dopisanego zdania; to tylko hipotetyczna edycja.
    assert changed.prompt != task.prompt


def test_readme_ostrzega_przed_odtwarzaniem_i_nadmiernym_zaufaniem():
    text = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
    section = text.split('`manifest/task-spec-v3.json` zawiera deklaratywny', 1)[1].split('\n\n', 1)[0]
    assert 'ponownym' in section and 'deklarac' in section
    assert '`czysty` nie dowodzi' in section
    assert 'może być daną wejściową' in section
