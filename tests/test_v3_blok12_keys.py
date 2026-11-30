"""Walidacja kluczy tasków na syntetycznych, niepoprawnych danych."""
import pytest


@pytest.mark.parametrize('bad', [1, True, ['fictional'], {'id': 1}])
def test_comparison_rejects_nonstring_task_key_without_collision(bad):
    from localbench.v3.reporter import _records_with_diagnostics
    good = str(bad)
    model = {'quality': {'tasks': [
        {'key': good, 'level': 1, 'score': .7},
        {'key': bad, 'level': 1, 'score': .2},
    ]}}
    records, diag = _records_with_diagnostics(model)
    assert list(records) == [good]
    assert diag['bledne_rekordy'] == 1
    assert diag['duplikaty_klucze'] == 0
    assert records[good]['score'] == .7


@pytest.mark.parametrize('bad', [1, True, ['fictional'], {'id': 1}])
def test_replicate_rejects_nonstring_task_key(bad):
    from localbench.v3.replicate_reporter import _task_records
    row = {'key': bad, 'level': 1, 'replicas': [
        {'replica_id': 'r1', 'score': .1}, {'replica_id': 'r2', 'score': .2}]}
    with pytest.raises(ValueError, match='klucz'):
        _task_records({'quality': {'tasks': [row]}})
