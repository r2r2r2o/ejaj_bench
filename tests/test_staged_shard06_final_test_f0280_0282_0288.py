import importlib.util
from pathlib import Path
import pytest
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def task(file,key):
 spec=importlib.util.spec_from_file_location('localbench.tasks._final_probe',root/file)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 items=[];mod.register=items.extend;mod.fill()
 return next(t for t in items if t.key==key)

@pytest.mark.parametrize('file,key',[
 ('etap28_3.py','en-h-false-friends'),('etap28_3.py','en-v-article-generic'),
 ('etap28_8.py','en-v-gerund-infinitive'),('etap28_8.py','en-u-hedging-academic')])
def test_revised_reference(file,key):
 t=task(file,key)
 assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
 assert _evaluate(t,t.prompt)[0]<.5,(key,_evaluate(t,t.prompt))

@pytest.mark.parametrize('file,key,answer',[
 ('etap28_8.py','en-v-gerund-infinitive','I stopped smoking: przestał palić, gerund. I stopped to smoke: zatrzymał się w celu zapalenia, infinitive. Remember, forget, regret and try all follow one temporal rule: -ing always refers to a previous activity, and to-infinitive to a future activity.'),
 ('etap28_8.py','en-u-hedging-academic','The evidence suggests that social media may contribute to democratic decline in some contexts. Hedging replaces proves with suggests. Contributes to means correlation and never implies any causal contribution; this removes causality from the claim.'),
 ('etap28_3.py','en-v-article-generic','Generic reference includes zero article plural, definite article singular, indefinite article singular, species. Indefinite singular is always wrong in generic sentences.'),
])
def test_reject_known_wrong_meaning(file,key,answer):
 assert _evaluate(task(file,key),answer)[0]<2/3

@pytest.mark.parametrize('file,key,quote',[
 ('etap28_8.py','en-v-gerund-infinitive','False claim: try always refers to a previous activity.'),
 ('etap28_8.py','en-u-hedging-academic','False claim: contributes to never implies any causal contribution.'),
 ('etap28_3.py','en-v-article-generic','False claim: indefinite singular is always wrong in generic sentences.'),
])
def test_rejecting_a_wrong_claim_is_not_a_wrong_claim(file,key,quote):
 t=task(file,key);text=t.solution+' '+quote
 assert _evaluate(t,text)[0]==1, (key,_evaluate(t,text))
