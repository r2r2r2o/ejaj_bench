"""test_0049_old_reference_remains_a_known_rubric_gap — wyodrębnione z tests/test_audit_ds_index_ranking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(file,key):
 p=next(ROOT.rglob(f'*_{key}_*.py'))
 spec=importlib.util.spec_from_file_location('localbench.tasks._stage_7_'+key,p)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 items=[];module.register=items.extend;module.fill()
 return next(t for t in items if t.key==key)


def test_old_reference_remains_a_known_rubric_gap():
 for file,key in [('ds/structures.py','ds-u-indeks-a-zapytania'),('ds/structures.py','ds-u-ranking-na-zywo'),('ds/structures.py','ds-h-tablica-mieszajaca-kolizje')]:
  t=load(file,key);old=get_task(key).solution
  # Test dokumentuje problem, nie sugeruje naprawy oceniacza.
  assert t.evaluator(old,'')[0]==1,(key,t.evaluator(old,''))

