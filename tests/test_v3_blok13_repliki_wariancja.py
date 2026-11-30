"""B162: wskazujemy możliwy nadmiar, nie rozstrzygamy pokrycia CI."""
import pytest
from localbench.v3.replicate_reporter import ReplicateComparisonReporter


def _data():
    return {'models': [
        {'name': name, 'quality': {'tasks': [
            {'key': f'k-{i}', 'level': 1, 'replicas': [
                {'replica_id': str(j), 'score': ((i * 7 + j * 11 + off) % 31) / 30}
                for j in range(3)]} for i in range(4)]}}
        for name, off in [('A', 0), ('B', 4)]]}


@pytest.mark.parametrize('pairing', ['independent', 'paired_id'])
def test_wskazano_mozliwe_powtorne_uwzglednienie_szumu(pairing):
    result = ReplicateComparisonReporter(pairing=pairing, bootstrap_reps=100).aggregate(_data())
    assert result['dostepne'] and result['publishable'] is False
    notes = ' '.join(result['uwagi']).lower()
    assert 'task-i-decode' in notes and 'szum' in notes
    assert 'moze' in notes and 'szerok' in notes and 'pokry' in notes
