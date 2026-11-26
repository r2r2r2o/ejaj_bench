"""test_0280_original_and_reference_and_prompt — wyodrębnione z tests/test_audit_logic_implication.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

KEY='rozum-v-wniosek-ktory-nie-wynika'


answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())


def test_original_and_reference_and_prompt():
    t=get_task(KEY)
    assert _evaluate(t,answers[KEY])[0]==1
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

