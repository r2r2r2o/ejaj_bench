"""test_0048_corrected_references — wyodrębnione z tests/test_audit_ds_index_ranking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(file,key):
 p=next(ROOT.rglob(f'*_{key}_*.py'))
 spec=importlib.util.spec_from_file_location('localbench.tasks._stage_7_'+key,p)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 items=[];module.register=items.extend;module.fill()
 return next(t for t in items if t.key==key)


def test_corrected_references():
 for file,key in [('ds/structures.py','ds-u-indeks-a-zapytania'),('ds/structures.py','ds-u-ranking-na-zywo'),('ds/structures.py','ds-h-tablica-mieszajaca-kolizje')]:
  t=load(file,key)
  assert t.evaluator(t.solution,'')[0]==1,(key,t.evaluator(t.solution,''))
  assert t.evaluator(t.prompt,'')[0]<.5,(key,t.evaluator(t.prompt,''))

