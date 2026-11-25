import importlib.util
from pathlib import Path
import pytest
from localbench.quality import _evaluate
p=Path(__file__).resolve().parents[1]/'localbench/tasks/etap28_8.py'
s=importlib.util.spec_from_file_location('localbench.tasks._modal_review_probe',p)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
@pytest.fixture
def task():
 items=[];m.register=items.extend;m.fill()
 return next(t for t in items if t.key=='en-v-modal-perfect')

def test_time_belongs_to_correct_section(task):
 good='MUST HAVE: przeszłość, wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 bad='MUST HAVE: przyszłość, wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 absent='MUST HAVE: wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 negative='MUST HAVE: nie jest przeszłością, wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 for answer in (good,task.solution):assert _evaluate(task,answer)[0]==1,(answer,_evaluate(task,answer))
 for answer in (bad,absent,negative,task.prompt):assert _evaluate(task,answer)[0]<2/3,(answer,_evaluate(task,answer))

def test_paraphrased_negation(task):
 text='MUST HAVE: przeszłości nie dotyczy, przyszłość, wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 assert _evaluate(task,text)[0]<2/3

def test_new_negation_variant(task):
 a='MUST HAVE: nie odnosi się do przeszłości, ale do przyszłości; wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 assert _evaluate(task,a)[0]<2/3
