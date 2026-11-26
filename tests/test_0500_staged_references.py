"""test_0500_staged_references — wyodrębnione z tests/test_audit_staged_reasoning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import importlib.util
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def get_staged(file,key):
 p=next(root.rglob(f'*_{key}_*.py'))
 spec=importlib.util.spec_from_file_location('localbench.tasks._review_15_'+key,p)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 items=[];m.register=items.extend;m.fill()
 return next(t for t in items if t.key==key)


def test_staged_references():
 cases=[('logic/hard_reasoning.py','rozum-pulapka-ilosc-krokow'),('logic/hard_reasoning.py','rozum-pulapka-wiek'),('logic/hard_reasoning.py','rozum-u-trzej-swiadkowie'),('logic/hard_reasoning.py','rozum-u-paradoks-ktory-nie-jest-paradoksem')]
 for f,key in cases:
  t=get_staged(f,key); assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
  assert _evaluate(t,t.prompt)[0]<.5,(key,_evaluate(t,t.prompt))

