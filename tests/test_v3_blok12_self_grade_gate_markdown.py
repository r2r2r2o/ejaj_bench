"""B120: diagnostyczna flaga w MD nie traktuje truthy wartości jako True."""
import pytest
from localbench.answers_report import write_details

@pytest.mark.parametrize(('v','label'),[(True,'OK'),(False,'bramka: nie'),(None,'?'),('false','?'),('true','?'),(1,'?'),(0,'?'),(['true'],'?'),({'a':1},'?')])
def test_tylko_bool_jest_jawnym_stanem(tmp_path,v,label):
    doc={'models':[{'name':'m','quality':{'tasks':[{'key':'fake','score':1.,'answer':'x','self_grade_pct':80,'self_grade_gate_ok':v}]}}]}
    p=tmp_path/'d.md';write_details(doc,str(p));row=next(x for x in p.read_text().splitlines() if x.startswith('| **m**'))
    assert f'\\| {label} \\| waga w rankingu 0.0' in row


def test_brak_pola_to_stan_nieznany(tmp_path):
    doc={'models':[{'name':'m','quality':{'tasks':[{'key':'fake','score':1.,'answer':'x','self_grade_pct':80}]}}]}
    p=tmp_path/'d.md';write_details(doc,str(p));row=next(x for x in p.read_text().splitlines() if x.startswith('| **m**'))
    assert r'\| ? \| waga w rankingu 0.0' in row
