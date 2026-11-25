"""Oryginały i poprawne wzorce F0043/F0045 z prawdziwym kotlinc + JVM.

Przypadek F0043 jest odrzucany statycznie przed kompilacją, a jego poprawny
wzorzec jest kompilowany. Wyniki nie dowodzą odporności na manipulację JVM.
"""
import json
from pathlib import Path
import pytest
from localbench import native_ext
from localbench.quality import _evaluate
from localbench.tasks import get_task

CASES=json.loads((Path(__file__).parent/'f0043_f0045_original.json').read_text())
pytestmark=pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc')

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_rejected_and_reference_runs_with_real_kotlin(case):
    task=get_task(case['key'])
    bad,detail=_evaluate(task,'```kotlin\n'+case['answer']+'\n```')
    assert bad==0,detail
    good,detail=_evaluate(task,'```kotlin\n'+task.solution+'\n```')
    assert good==1,detail


def test_original_f0043_compiles_and_shows_why_stdout_alone_is_insufficient():
    case=next(c for c in CASES if c['finding']=='F0043')
    result=native_ext.run_kotlin(case['answer'])
    assert result['passed'],result
    assert result['output'].splitlines()==['-1','3']


def test_original_f0045_stdout_alone_matches_despite_wrong_branches():
    case=next(c for c in CASES if c['finding']=='F0045')
    result=native_ext.run_kotlin(case['answer'])
    assert result['passed'],result
    assert result['output'].splitlines()==['celujacy','dostateczny']
