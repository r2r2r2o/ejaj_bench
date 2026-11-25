import importlib.util
from pathlib import Path
from localbench.tasks import get_task

ROOT=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(file,key):
 spec=importlib.util.spec_from_file_location('localbench.tasks._stage_7',ROOT/file)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 items=[];module.register=items.extend;module.fill()
 return next(t for t in items if t.key==key)

def test_corrected_references():
 for file,key in [('etap28_26.py','ds-u-indeks-a-zapytania'),('etap28_26.py','ds-u-ranking-na-zywo'),('etap35_h.py','ds-h-tablica-mieszajaca-kolizje')]:
  t=load(file,key)
  assert t.evaluator(t.solution,'')[0]==1,(key,t.evaluator(t.solution,''))
  assert t.evaluator(t.prompt,'')[0]<.5,(key,t.evaluator(t.prompt,''))

def test_old_reference_remains_a_known_rubric_gap():
 for file,key in [('etap28_26.py','ds-u-indeks-a-zapytania'),('etap28_26.py','ds-u-ranking-na-zywo'),('etap35_h.py','ds-h-tablica-mieszajaca-kolizje')]:
  t=load(file,key);old=get_task(key).solution
  # Test dokumentuje problem, nie sugeruje naprawy oceniacza.
  assert t.evaluator(old,'')[0]==1,(key,t.evaluator(old,''))
