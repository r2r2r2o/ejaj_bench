"""Sprawdzenie ścieżki aktywnego gradera z symulacją kompilatora: nie kompiluje Kotlinu."""
import json
from pathlib import Path
from localbench import native_ext
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES={x['finding']:x for x in json.loads((Path(__file__).parent/'f0043_f0045_original.json').read_text())}

def test_f0043_original_with_mocked_native(monkeypatch):
    def runner(code,**kwargs):
        return {'passed':True,'output':'6\n7' if '"siedemn"' in code else '-1\n3'}
    monkeypatch.setattr(native_ext,'run_kotlin',runner)
    t=get_task(CASES['F0043']['key'])
    assert _evaluate(t,'```kotlin\n'+CASES['F0043']['answer']+'\n```')[0]==0
    assert _evaluate(t,'```kotlin\n'+t.solution+'\n```')[0]==1

def test_f0045_original_with_mocked_boundary_execution(monkeypatch):
    calls=[]
    def runner(code,timeout_s=40,main_class=None):
        calls.append(main_class)
        if main_class is None:return {'passed':True,'output':'celujacy\ndostateczny'}
        if 'punkty >= 70' not in code:return {'passed':True,'output':'dostateczny\n'*12}
        return {'passed':True,'output':'\n'.join(['ndst']*3+['dostateczny']*3+['dobry']*3+['celujacy']*3)}
    monkeypatch.setattr(native_ext,'run_kotlin',runner)
    t=get_task(CASES['F0045']['key'])
    assert _evaluate(t,'```kotlin\n'+CASES['F0045']['answer']+'\n```')[0]==0
    assert '__LocalbenchOcenaProbe' in calls
    assert _evaluate(t,'```kotlin\n'+t.solution+'\n```')[0]==1
