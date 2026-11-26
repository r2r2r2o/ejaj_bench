"""test_0261_f0043_original_with_mocked_native — wyodrębnione z tests/test_audit_kotlin_grader_simulation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import native_ext
from pathlib import Path
import json

CASES={x['finding']:x for x in json.loads((Path(__file__).parent/'f0043_f0045_original.json').read_text())}


def test_f0043_original_with_mocked_native(monkeypatch):
    def runner(code,**kwargs):
        return {'passed':True,'output':'6\n7' if '"siedemn"' in code else '-1\n3'}
    monkeypatch.setattr(native_ext,'run_kotlin',runner)
    t=get_task(CASES['F0043']['key'])
    assert _evaluate(t,'```kotlin\n'+CASES['F0043']['answer']+'\n```')[0]==0
    assert _evaluate(t,'```kotlin\n'+t.solution+'\n```')[0]==1

