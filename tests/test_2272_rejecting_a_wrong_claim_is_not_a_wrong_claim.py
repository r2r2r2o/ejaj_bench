"""test_2272_rejecting_a_wrong_claim_is_not_a_wrong_claim — wyodrębnione z tests/test_staged_shard06_final_test_f0280_0282_0288.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest
import importlib.util
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def task(file,key):
 p=next(root.rglob(f'*_{key}_*.py'))
 spec=importlib.util.spec_from_file_location('localbench.tasks._final_probe_'+key,p)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 items=[];mod.register=items.extend;mod.fill()
 return next(t for t in items if t.key==key)


@pytest.mark.parametrize('file,key,quote',[
 ('lang/lang_en.py','en-v-gerund-infinitive','False claim: try always refers to a previous activity.'),
 ('lang/lang_en.py','en-u-hedging-academic','False claim: contributes to never implies any causal contribution.'),
 ('lang/lang_en.py','en-v-article-generic','False claim: indefinite singular is always wrong in generic sentences.'),
])
def test_rejecting_a_wrong_claim_is_not_a_wrong_claim(file,key,quote):
 t=task(file,key);text=t.solution+' '+quote
 assert _evaluate(t,text)[0]==1, (key,_evaluate(t,text))

