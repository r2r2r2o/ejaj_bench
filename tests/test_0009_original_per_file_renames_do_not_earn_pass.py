"""test_0009_original_per_file_renames_do_not_earn_pass — wyodrębnione z tests/test_audit_atomic_files.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json

def test_original_per_file_renames_do_not_earn_pass():
    case=json.loads((Path(__file__).parent/'f0130_original.json').read_text())
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

