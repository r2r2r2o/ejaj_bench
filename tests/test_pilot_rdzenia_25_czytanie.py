import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution


@pytest.mark.parametrize('answer', [
    'The new caching layer returned stale data during failover.',
    'When the cluster failed over, the new cache was serving outdated information.',
    'Out-of-date data was served by the new caching layer on cluster failover.',
    'Stale responses from the new cache during cluster failover caused the incident.',
    'The root cause was the cache returning stale data whenever the cluster failed over.',
    'The incident stemmed from the new cache serving stale data during failover.',
    'The incident occurred because the new caching layer served outdated data during failover.',
    'The cache served outdated data on failover',
])
def test_reading_accepts_asserted_cause_in_one_sentence(answer):
    task = get_task('en-reading')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 1.0, detail


@pytest.mark.parametrize('answer', [
    'Stale data from the new caching layer during failover.',
    'The cache data was stale after failover.',
    'The incident stemmed from the new cache containing stale data during failover.',
    'The incident did not stem from the new cache serving stale data during failover.',
    'The cache did not return stale data during failover.',
    "The cache didn't serve outdated information during failover.",
    'Stale data was never served by the cache during failover.',
    'The root cause was not stale data from the cache during failover.',
    'The cache removed stale data during failover.',
    'The cache returned stale data before failover.',
    'The cache returned stale data during failover. The rollback took eleven minutes.',
    'Cache data is stale after failover. It is not true that the preceding claim is wrong.',
    'The cache served stale data during failover, but the root cause was overload.',
    'The cache was suspected of returning stale data during failover.',
    'If the cluster failed over, the cache might return stale data.',
    'The rollback fixed stale data; the cache performed correctly during failover.',
    'The support tickets tripled after failover.',
    'The cache returned stale data during failover?',
])
def test_reading_rejects_unasserted_misbound_or_wrong_format(answer):
    task = get_task('en-reading')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 0.0, detail


def test_reading_reference_is_an_asserted_sentence():
    task = get_task('en-reading')
    assert task is not None
    reference = reference_solution(task)
    assert reference == 'The new caching layer returned stale data during failover.'
    assert _evaluate(task, reference)[0] == 1.0
