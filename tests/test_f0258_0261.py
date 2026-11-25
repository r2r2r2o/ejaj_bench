import importlib.util
from pathlib import Path
from localbench.quality import _evaluate

root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def get_staged(file,key):
 spec=importlib.util.spec_from_file_location('localbench.tasks._review_15',root/file)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 items=[];m.register=items.extend;m.fill()
 return next(t for t in items if t.key==key)

def test_staged_references():
 cases=[('hard_reasoning.py','rozum-pulapka-ilosc-krokow'),('hard_reasoning.py','rozum-pulapka-wiek'),('etap34_u.py','rozum-u-trzej-swiadkowie'),('etap30_4.py','rozum-u-paradoks-ktory-nie-jest-paradoksem')]
 for f,key in cases:
  t=get_staged(f,key); assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
  assert _evaluate(t,t.prompt)[0]<.5,(key,_evaluate(t,t.prompt))

def test_age_and_witness_truth_table():
 assert [c for c in range(101) if 4*c+20==2*(c+20)] == [10]
 assert [c for c in range(101) if 4*c+20==2*c+20] == [0]
 models=[]
 for culprit in 'ABC':
  statements=(culprit in 'BC',culprit!='B',culprit=='A')
  if sum(not x for x in statements)==1:
   liar='ABC'[statements.index(False)];models.append((culprit,liar))
 assert models==[('A','A'),('C','C')]
 assert [c for c,l in models if c!=l]==[]
 assert [c for c,l in models if l!='A']==['C']
