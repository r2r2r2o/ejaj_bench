"""test_0014_original_reference_and_prompt — wyodrębnione z tests/test_audit_avg_null.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

original=json.loads((Path(__file__).parent/'f0139_original_answer.json').read_text())


def test_original_reference_and_prompt():
 t=get_task('dane-h-suma-a-srednia-kontrolna')
 assert _evaluate(t,original)[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

