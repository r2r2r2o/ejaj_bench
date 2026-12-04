"""Sprawdzenie liczebności replayu bez plików historycznych i bez wykonania kodu."""

from hashlib import sha256

import pytest

from localbench.tasks import Task
from tools import audyt_pilot_rdzenia as audit


@pytest.mark.parametrize('alias_expected,examples', [
    ('full', {'met': 1}),
    ('zero', {'mismatch': 1}),
])
def test_replay_reports_and_only_grades_each_distinct_answer_once(monkeypatch, alias_expected, examples):
    task = Task(key='sample', domain='matematyka', title='sample', prompt='sample', level=2,
                expect='new')
    calls = []

    def evaluate(task, text):
        calls.append(text)
        return (1.0 if text == 'new' else 0.0), text

    monkeypatch.setattr(audit, 'unsafe_exec_enabled', lambda: False)
    monkeypatch.setattr(audit, 'exec_policy', lambda: {'mode': 'blocked'})
    monkeypatch.setattr(audit, '_evaluate', evaluate)
    card = {'key': 'sample', 'execution': 'none', 'cases': [
        {'id': 'gold', 'family': 'reference', 'answer': 'old', 'expected': 'full'},
        {'id': 'alt', 'family': 'other', 'answer': 'new', 'expected': alias_expected},
    ]}
    result = audit.replay([(card, task)], 'static', {'sample': {'reference_changed': True}})
    gold, alt = result['cases']
    assert calls == ['new', 'old']
    assert result['row_count'] == 2
    assert result['unique_answer_count'] == 1
    assert result['unique_summary'] == examples
    assert result['frozen_summary'] == ({'met': 1, 'mismatch': 1} if alias_expected == 'full'
                                       else {'mismatch': 2})
    assert gold['answer_sha256'] == alt['answer_sha256'] == sha256(b'new').hexdigest()
    assert gold['frozen_reference']['answer_sha256'] == sha256(b'old').hexdigest()
    assert alt['alias_of'] == 'gold'
    assert gold['status'] == 'met'
    assert alt['status'] == ('met' if alias_expected == 'full' else 'mismatch')
