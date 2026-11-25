"""Oryginalne przypadki i sprawdzenie aktywnego rejestru; nie pełny dowód regex."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

CASES=json.loads((Path(__file__).parent/'f0206_f0209_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
    score,_=_evaluate(get_task(case['key']),case['answer'])
    assert (score>=2/3)==(case['label']=='valid-alternative-capture-names')

@pytest.mark.parametrize('key',['rx-email','rx-datetime','rx-slowa-palindrom','rx-ipv4','rx-pulapka-cena','rx-nazwane-grupy'])
def test_references(key):
    t=get_task(key)
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

PATTERN=r'(?P<date>\d{4}-\d{2}-\d{2}) (?P<severity>[A-Z]+) user=(?P<username>\w+)'
def wrap(explanation): return '```regex\n'+PATTERN+'\n```\n'+explanation

@pytest.mark.parametrize('explanation',["m.group('foo')",'m.group(0)','m.group(99)',"m['other']"])
def test_wrong_group_access(explanation):
    assert _evaluate(get_task('rx-nazwane-grupy'),wrap(explanation))[0]<2/3

@pytest.mark.parametrize('explanation',["m.group('date')",'m.group(1)',"m['username']",'m.groupdict()'])
def test_correct_group_access(explanation):
    assert _evaluate(get_task('rx-nazwane-grupy'),wrap(explanation))[0]==1
