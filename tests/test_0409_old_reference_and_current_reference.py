"""test_0409_old_reference_and_current_reference — wyodrębnione z tests/test_audit_replay_0019_0136.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0019_f0112_f0114_f0136.json').read_text())


@pytest.mark.parametrize('finding,key',[
 ('F0112','anom-h-okno-uszrednia-skok'),
 ('F0114','anomalie-v-zmiana-poziomu'),
 ('F0136','dane-pulapka-simpson'),
])
def test_old_reference_and_current_reference(finding,key):
 t=get_task(key)
 assert _evaluate(t,cases[finding])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

