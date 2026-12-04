"""Oba profile kart korzystają z tej samej walidacji kontraktu i eksportu."""

from hashlib import sha256
import json
from types import SimpleNamespace

import pytest

from tools import audyt_pilot_rdzenia as audit


@pytest.fixture
def expanded_pilot(monkeypatch):
    groups = []
    tasks = {}
    cards = []
    for group in range(6):
        stratum = f'group-{group}'
        keys = [f'{stratum}-{i}' for i in range(5 if group == 5 else 4)]
        groups.append({'stratum': stratum, 'tasks': [{'key': key} for key in keys]})
        for key in keys:
            task = SimpleNamespace(domain='test', level=1, lang='pl', kind='text',
                                   system='system', prompt=key, reference='reference')
            tasks[key] = task
            cases = [dict(id=str(i), answer='reference' if i == 0 else str(i),
                          family='reference' if i == 0 else 'correct_alternative' if i < 3 else 'negative',
                          expected='full' if i < 3 else 'below_pass') for i in range(7)]
            cards.append(dict(key=key, stratum=stratum, domain=task.domain, level=task.level,
                              language=task.lang, kind=task.kind, system=task.system,
                              prompt=task.prompt, execution='none', criteria='hidden', cases=cases))
    monkeypatch.setattr(audit, 'get_task', tasks.get)
    monkeypatch.setattr(audit, 'build_user_prompt', lambda t: t.prompt)
    monkeypatch.setattr(audit, 'reference_solution', lambda t: t.reference)
    monkeypatch.setattr(audit, 'execution_requirement', lambda _: 'none')
    selection = json.dumps(dict(schema='localbench-core-pilot-selection-v1',
                                scope='review_candidate', groups=groups)).encode()
    document = dict(schema='localbench-core-pilot-v2', scope='review_candidate',
                    selection_sha256=sha256(selection).hexdigest(), cards=cards)
    return document, selection


def test_frozen_expansion_binds_all_cases_and_hides_roles(expanded_pilot):
    document, selection = expanded_pilot
    bound, changes = audit.bind(document, selection_payload=selection)
    assert len(bound) == 25 and not changes
    prompts = audit.review_pack(bound, 'prompts')['cards']
    assert all(set(c) == {'key', 'system', 'prompt'} for c in prompts)
    answers = audit.review_pack(bound, 'answers')['cards']
    assert all(set(c) == {'key', 'system', 'prompt', 'answers'} for c in answers)
    assert sum(len(c['answers']) for c in answers) == 175
    assert all(set(a) == {'id', 'answer'} for c in answers for a in c['answers'])
    assert all(len(a['id']) == 16 for c in answers for a in c['answers'])


def test_frozen_expansion_rejects_missing_or_different_selection(expanded_pilot):
    document, selection = expanded_pilot
    with pytest.raises(ValueError, match='wyboru'):
        audit.bind(document)
    with pytest.raises(ValueError, match='odcisk'):
        audit.bind(document, selection_payload=selection + b'\n')


@pytest.mark.parametrize('change', ['missing_card', 'wrong_stratum', 'duplicate_case', 'unrelated_key'])
def test_frozen_expansion_rejects_card_drift(expanded_pilot, change):
    document, selection = expanded_pilot
    cards = document['cards']
    if change == 'missing_card':
        cards.pop()
    elif change == 'wrong_stratum':
        cards[0]['stratum'], cards[4]['stratum'] = cards[4]['stratum'], cards[0]['stratum']
    elif change == 'duplicate_case':
        cards[0]['cases'][1]['answer'] = cards[0]['cases'][0]['answer']
    else:
        cards[0]['key'] = 'another-key'
    with pytest.raises(ValueError):
        audit.bind(document, selection_payload=selection)


def test_historical_profile_keeps_24_without_selection(expanded_pilot):
    document, _ = expanded_pilot
    document['schema'] = 'localbench-core-pilot-v1'
    document['cards'].pop()
    bound, changes = audit.bind(document)
    assert len(bound) == 24 and not changes
