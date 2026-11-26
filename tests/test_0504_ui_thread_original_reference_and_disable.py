"""test_0504_ui_thread_original_reference_and_disable — wyodrębnione z tests/test_audit_wpf_datacontext.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_ui_thread_original_reference_and_disable():
 t=get_task('winforms-watki-ui')
 assert _evaluate(t,answers[t.key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 assert _evaluate(t,answers[t.key]+' Control.CheckForIllegalCrossThreadCalls = false;')[0]<2/3

