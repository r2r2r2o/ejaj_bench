"""B160: ograniczenie kolejności A/B widoczne, bez zmiany trybu parowania."""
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
def test_wskazano_ograniczenie_losowan_po_odwroceniu_pary(pairing):
    result = ReplicateComparisonReporter(pairing=pairing, bootstrap_reps=100).aggregate(_data())
    assert result['dostepne'] and result['publishable'] is False
    note = ' '.join(result['uwagi']).lower()
    assert 'independent' in note and 'kolejnosci' in note and 'seed' in note
    assert 'pokrycia' in note and 'paired_id' in note
