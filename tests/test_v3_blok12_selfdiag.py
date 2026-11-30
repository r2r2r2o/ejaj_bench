"""Niepoprawne wartości samooceny nie mają psuć diagnostyki ani wyniku jakości."""
import json
import pytest


def record(**extra):
    return {'key':'fictional','domain':'python','level':1,'score':.7,**extra}


@pytest.mark.parametrize('bad',[True,False,float('nan'),float('inf'),float('-inf')])
def test_selfgrade_value_rejects_boolean_or_nonfinite(bad):
    from localbench.scoring import self_grade_value
    assert self_grade_value(record(self_grade_pct=bad)) is None


@pytest.mark.parametrize('bad',[True,False,float('nan'),float('inf'),float('-inf'),1.01,-1.01])
def test_bias_and_gap_ignore_invalid_numbers_and_keep_quality(bad):
    from localbench.scoring import summarize
    rows=[record(self_grade_bias=bad,self_grade_calibration_gap=bad)]
    r=summarize(rows)
    assert r['self_grade_bias_mean'] is None and r['self_grade_calibration_gap_mean'] is None
    assert r['pct']==70.0 and r['score']==0.7 and r['max']==1.0
    # Rekordy `tasks` są zachowane bez redakcji i nadal mogą zawierać NaN.
    json.dumps({'bias':r['self_grade_bias_mean'],'gap':r['self_grade_calibration_gap_mean']},allow_nan=False)


def test_valid_diagnostics_and_numeric_text_compatibility():
    from localbench.scoring import self_grade_value,summarize
    rows=[record(self_grade_pct='25',self_grade_bias=-.25,self_grade_calibration_gap=.5),
          record(self_grade_pct=75,self_grade_bias=.25,self_grade_calibration_gap=0)]
    assert self_grade_value(rows[0])==25
    r=summarize(rows)
    assert r['self_grade_pct']==50 and r['self_grade_bias_mean']==0
    assert r['self_grade_calibration_gap_mean']==.25 and r['pct']==70
    json.dumps(r,allow_nan=False)


def test_mixed_valid_invalid_diagnostics_do_not_count_invalid():
    from localbench.scoring import summarize
    rows=[record(self_grade_pct=50,self_grade_bias=.4,self_grade_calibration_gap=.6),
          record(self_grade_pct=True,self_grade_bias=float('nan'),self_grade_calibration_gap=False)]
    r=summarize(rows)
    assert r['self_grade_pct']==50 and r['self_grade_bias_mean']==.4 and r['self_grade_calibration_gap_mean']==.6
    assert r['pct']==70
