"""Blok 12: grupowanie bez zgadywania nieznanych domen."""
from types import SimpleNamespace

import pytest


@pytest.mark.parametrize('domain', ['', 'syntetyczna_nieznana_domena', 'MATEMATYKA'])
def test_unknown_domain_is_explicitly_unknown(domain):
    from localbench.v3.classification import capability_group
    assert capability_group(domain) == 'nieznana'


def test_group_resolver_reports_unknown_domain_without_assigning_last_group(monkeypatch):
    from localbench.v3 import reporter
    monkeypatch.setattr(reporter, 'get_task', lambda key: SimpleNamespace(domain='nieznana_testowa'))
    resolver = reporter.GroupResolver()
    assert resolver.grupa('syntetyczny-task') == 'nieznana'
    assert not resolver.unknown_keys  # task istnieje: to nie brak klucza
    assert any('syntetyczny-task' in err and 'nieznana_testowa' in err for err in resolver.errors)


def test_comparison_never_publishes_unknown_domain_group(monkeypatch):
    from localbench.v3 import reporter
    monkeypatch.setattr(reporter, 'get_task', lambda key: SimpleNamespace(domain='nieznana_testowa'))
    tasks_a = [{'key': f'k{i}', 'level': 1, 'score': .8 if i % 2 else .9} for i in range(60)]
    tasks_b = [{'key': f'k{i}', 'level': 1, 'score': .2} for i in range(60)]
    results = {'models': [{'name': 'A', 'quality': {'tasks': tasks_a}},
                          {'name': 'B', 'quality': {'tasks': tasks_b}}]}
    result = reporter.ComparisonReporter().aggregate(results)
    assert result['dostepne'] is True
    assert result['grupy_liczba'] == 1
    group = result['grupy'][0]
    assert group['grupa'] == 'nieznana'
    assert group['publishable'] is False and group['powod_braku_rankingu'] == 'nieznana grupa'
    assert result['bledy_lookupu_grup']
    assert result['korekta_grup']['rodzina'] == 10


def test_task_spec_does_not_hide_unknown_domain():
    from localbench.tasks import Task
    from localbench.v3.spec import TaskSpec
    task = Task(key='synthetic-task', domain='synthetic-domain', title='title',
                prompt='prompt', level=1)
    spec = TaskSpec.from_task(task)
    assert spec.capability_group == 'nieznana'
    assert spec.to_public_dict()['capability_group'] == 'nieznana'


def test_all_existing_task_domains_are_assigned_exactly_one_group():
    from localbench.tasks import TASKS
    from localbench.v3.classification import CAPABILITY_GROUPS, capability_group
    for task in TASKS:
        groups = [name for name, domains in CAPABILITY_GROUPS if task.domain in domains]
        assert len(groups) == 1, (task.key, task.domain, groups)
        assert capability_group(task.domain) == groups[0]
