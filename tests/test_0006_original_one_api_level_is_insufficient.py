"""test_0006_original_one_api_level_is_insufficient — wyodrębnione z tests/test_audit_android_sdk_static.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json

def test_original_one_api_level_is_insufficient():
    case=json.loads((Path(__file__).parent/'f0104_original.json').read_text())
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

