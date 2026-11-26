"""test_2262_new_negation_variant — wyodrębnione z tests/test_staged_shard06_final_test_f0267.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import importlib.util
import pytest
from pathlib import Path

p=next((Path(__file__).resolve().parents[1]/'localbench/tasks/lang').glob('*en-v-modal-perfect*.py'))


s=importlib.util.spec_from_file_location('localbench.tasks._modal_review_probe',p)


m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


@pytest.fixture
def task():
 items=[];m.register=items.extend;m.fill()
 return next(t for t in items if t.key=='en-v-modal-perfect')


def test_new_negation_variant(task):
 a='MUST HAVE: nie odnosi się do przeszłości, ale do przyszłości; wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność.'
 assert _evaluate(task,a)[0]<2/3

