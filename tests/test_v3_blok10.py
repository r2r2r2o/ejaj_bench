"""Celowane regresje bloku 10, bez modyfikacji score ani rankingu."""
from decimal import Decimal
import math

import pytest

from localbench import tasks as registry


def task_with_level(level):
    return registry.Task(key='synt-level', domain='logika', title='T', prompt='P', level=level)


@pytest.mark.parametrize('raw', [True, False, 1.9, 5.001, 6.9, float('nan'),
                                 float('inf'), float('-inf'), Decimal('2.9'),
                                 None, 0, -1, 7, '2.1', 'x'])
def test_register_rejects_invalid_discrete_levels(monkeypatch, raw):
    monkeypatch.setattr(registry, '_REGISTRY', [])
    with pytest.raises(ValueError, match='level'):
        registry.register([task_with_level(raw)])
    assert not registry._REGISTRY


@pytest.mark.parametrize('raw,expected', [(1,1), (6,6), ('2',2), (3.0,3), (Decimal('4'),4)])
def test_register_preserves_valid_integral_levels(monkeypatch, raw, expected):
    monkeypatch.setattr(registry, '_REGISTRY', [])
    task = task_with_level(raw)
    registry.register([task])
    assert task.level == expected and type(task.level) is int
    assert registry._REGISTRY == [task]


def test_all_registered_task_levels_are_exact_integers():
    assert len(registry.TASKS) == 1786
    assert all(type(t.level) is int and 1 <= t.level <= 6 for t in registry.TASKS)


@pytest.mark.parametrize('bad', [False, None, 0, 1, 'true', 'false', [], [True], {}, {'ok': True}])
def test_self_grade_gate_requires_explicit_true_confirmation(bad):
    from localbench.v3.calibration import SelfGradeGate
    ok, reasons = SelfGradeGate().dopuszczony(
        kalibracja=0.8, self_bias=0.0, context_cleared=bad)
    assert not ok
    assert any('czyszczenia' in r for r in reasons)


def test_self_grade_gate_explicit_confirmation_and_opt_out():
    from localbench.v3.calibration import SelfGradeGate
    assert SelfGradeGate().dopuszczony(kalibracja=.8, self_bias=.0,
                                      context_cleared=True)[0]
    assert SelfGradeGate(wymagany_context_cleared=False).dopuszczony(
        kalibracja=.8, self_bias=.0, context_cleared=False)[0]


@pytest.mark.parametrize('confidence', ['NaN', 'Infinity', '-Infinity', '1e9999',
                                         'true', 'false', '"NaN"', '9' * 1000])
def test_direct_consistency_rejects_nonfinite_or_bool_confidence(confidence):
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import ConsistencyVerifier
    spec = TaskSpec(key='synt', domain='test', level=1, prompt='p',
                    verifier_kind=VerifierKind.CONSISTENCY,
                    answer_schema={'wynik_pole': 'wynik', 'typ': 'string'})
    a = '{"wynik":"Paryż","pewnosc":' + confidence + '}'
    assert ConsistencyVerifier().consistency(spec, a, 'Paryż') == (0.0, None)


def test_deep_json_fails_closed_in_direct_verifiers():
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import StructuredVerifier, ConsistencyVerifier
    spec = TaskSpec(key='deep-json', domain='test', level=1, prompt='p',
                    verifier_kind=VerifierKind.STRUCTURED,
                    answer_schema={'wynik_pole': 'wynik', 'typ': 'string'},
                    expected='ok')
    malformed = '[' * 10000 + '0' + ']' * 10000
    structured = StructuredVerifier().verify(spec, malformed)
    assert structured.score == 0.0
    assert ConsistencyVerifier().consistency(spec, malformed, 'ok') == (0.0, None)
    assert ConsistencyVerifier().verify(spec, malformed, 'ok').score == 0.0
    from dataclasses import replace
    legacy_spec = replace(spec, legacy_task=object())
    assert ConsistencyVerifier().verify(legacy_spec, malformed, 'ok').score == 0.0


def test_deep_json_fails_closed_in_channel_a_validation():
    from localbench.v3.self_grade import _channel_a_valid
    malformed = '{"wynik":' + '[' * 10000 + '0' + ']' * 10000 + ',"pewnosc":0.5}'
    assert not _channel_a_valid(malformed, 'wynik', 'string')
