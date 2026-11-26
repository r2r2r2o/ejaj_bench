"""test_1031_active_overrides_and_selected_bad_answers — wyodrębnione z tests/test_registry_shard07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key,text): return _evaluate(get_task(key),text)[0]


def test_active_overrides_and_selected_bad_answers():
 t=get_task('edge-falsy-zero');assert score(t.key,t.solution.replace('?? 0','?? 10'))<2/3
 t=get_task('linux-edge-exit-code');assert score(t.key,t.solution.replace('ostatniego od prawej niezerowego','pierwszego niezerowego'))<2/3
 t=get_task('linux-h-priorytet-przekierowan');bad=t.solution.replace('celu deskryptora 1 na miejsce deskryptora 2','celu deskryptora 2 na miejsce deskryptora 1');assert score(t.key,bad)<2/3
 assert score('u-top-monty-hall','P: 50%')<2/3

