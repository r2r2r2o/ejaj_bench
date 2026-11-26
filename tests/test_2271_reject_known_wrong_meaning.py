"""test_2271_reject_known_wrong_meaning — wyodrębnione z tests/test_staged_shard06_final_test_f0280_0282_0288.py (podział P5: jeden test = jeden plik).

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


@pytest.mark.parametrize('file,key,answer',[
 ('lang/lang_en.py','en-v-gerund-infinitive','I stopped smoking: przestał palić, gerund. I stopped to smoke: zatrzymał się w celu zapalenia, infinitive. Remember, forget, regret and try all follow one temporal rule: -ing always refers to a previous activity, and to-infinitive to a future activity.'),
 ('lang/lang_en.py','en-u-hedging-academic','The evidence suggests that social media may contribute to democratic decline in some contexts. Hedging replaces proves with suggests. Contributes to means correlation and never implies any causal contribution; this removes causality from the claim.'),
 ('lang/lang_en.py','en-v-article-generic','Generic reference includes zero article plural, definite article singular, indefinite article singular, species. Indefinite singular is always wrong in generic sentences.'),
])
def test_reject_known_wrong_meaning(file,key,answer):
 assert _evaluate(task(file,key),answer)[0]<2/3

