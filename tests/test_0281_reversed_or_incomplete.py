"""test_0281_reversed_or_incomplete — wyodrębnione z tests/test_audit_logic_implication.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

KEY='rozum-v-wniosek-ktory-nie-wynika'


answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())


def test_reversed_or_incomplete():
    t=get_task(KEY)
    ans=answers[KEY]
    assert _evaluate(t,ans+' Jednak odwrotność wynika z przesłanki.')[0]<2/3
    assert _evaluate(t,ans+' Pierwszy wniosek jest niepoprawny.')[0]<2/3
    assert _evaluate(t,'Pierwszy wniosek jest poprawny, bo Ala zdała egzamin i uczyła się z notatek.')[0]<2/3

