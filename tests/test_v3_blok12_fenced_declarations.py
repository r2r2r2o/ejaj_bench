"""Sygnał słów w blokach to nie dowód przecieku i nie zmienia bramki."""
from dataclasses import replace
import pytest
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec
from localbench.v3.leakage import leakage_probe


def sample(prompt,forbidden=('sekret',),shape='tekst'):
    base=TaskSpec.from_task(get_task('mat-suma-gaussa'))
    return replace(base,prompt=prompt,answer_schema={'typ':'string','wynik_pole':'wynik'},
                   expected='inna calkowita fraza',legacy_task=None,
                   forbidden_in_prompt=forbidden,leakage_shape=shape)


def test_declared_word_inside_fence_is_signal_not_automatic_leak():
    s=sample('Wykonaj zadanie.\n```text\nsekret\n```')
    probe=leakage_probe(s)
    assert probe['czysty'] and probe['przecieki']==[]
    assert probe['deklaracje_w_blokach_count']==1
    public=replace(s,leakage=probe).to_public_dict()['leakage']
    assert public['deklaracje_w_blokach_count']==1 and 'sekret' not in str(public)


def test_repeated_occurrences_are_unique_tokens_and_only_declared():
    s=sample('```x\nsekret sekret\n```\n```x\nsekret zwykle\n```',('sekret','zwykle','brakujacy'))
    assert leakage_probe(s)['deklaracje_w_blokach_count']==2


def test_no_declaration_or_only_outside_no_fenced_signal():
    assert leakage_probe(sample('```txt\nsekret\n```',()))['deklaracje_w_blokach_count']==0
    p=leakage_probe(sample('sekret\n```txt\ncos innego\n```'))
    assert p['deklaracje_w_blokach_count']==0 and not p['czysty']
    assert 'deklaracje_w_blokach_count' not in replace(sample('tekst'),leakage=p).to_public_dict()['leakage']


def test_number_path_still_checks_raw_prompt_and_schema():
    p=leakage_probe(sample('```\n5\n```',('5',),'liczba'))
    assert p['deklaracje_w_blokach_count']==0 and not p['czysty'] and '5' in p['przecieki']


def test_synthetic_input_data_warning_does_not_block():
    # W zadaniu o formatowaniu dany wyraz może być jednocześnie deklaracją;
    # sama kolizja nie rozstrzyga, czy autor zdradził rozwiązanie.
    p=leakage_probe(sample('Zamień wielkość liter: ```tekst\nsekret\n```'))
    assert p['czysty'] and p['deklaracje_w_blokach_count']==1
