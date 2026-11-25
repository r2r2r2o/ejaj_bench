"""Regresja F0397: dockerfile wiąże COPY --from z DEKLAROWANYM aliasem.

Zmiana nazwy etapu build→dependencies w obu miejscach (poprawny Dockerfile)
traciła 1/7 przez literalny wymóg '--from=build'. Po fixie backreference
sprawdza spójność aliasu, nie jego nazwę.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'dockerfile'

def _ref():
    t = get_task(KEY)
    return t, t.solution or t.expect or ''

def test_reference_full_credit():
    t, r = _ref()
    assert _evaluate(t, r)[0] == 1.0

def test_renamed_stage_full_credit():
    t, r = _ref()
    mut = r.replace('AS build', 'AS dependencies').replace('--from=build', '--from=dependencies')
    assert _evaluate(t, mut)[0] == 1.0

def test_dangling_from_reference_loses_group():
    t, r = _ref()
    score, detail = _evaluate(t, r.replace('--from=build', '--from=deps'))
    assert score < 1.0
    assert 'COPY' in detail or 'from' in detail
