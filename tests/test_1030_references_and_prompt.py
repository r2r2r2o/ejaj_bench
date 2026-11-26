"""test_1030_references_and_prompt — wyodrębnione z tests/test_registry_shard07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key,text): return _evaluate(get_task(key),text)[0]


def test_references_and_prompt():
 for key in ('edge-falsy-zero','u-top-monty-hall','linux-edge-exit-code','linux-h-priorytet-przekierowan'):
  t=get_task(key)
  assert score(key,t.solution)==1,(key,t.solution)
  assert score(key,t.prompt)<2/3,key

