"""test_2270_revised_reference — wyodrębnione z tests/test_staged_shard06_final_test_f0280_0282_0288.py (podział P5: jeden test = jeden plik).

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


@pytest.mark.parametrize('file,key',[
 ('lang/lang_en.py','en-h-false-friends'),('lang/lang_en.py','en-v-article-generic'),
 ('lang/lang_en.py','en-v-gerund-infinitive'),('lang/lang_en.py','en-u-hedging-academic')])
def test_revised_reference(file,key):
 t=task(file,key)
 assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
 assert _evaluate(t,t.prompt)[0]<.5,(key,_evaluate(t,t.prompt))

