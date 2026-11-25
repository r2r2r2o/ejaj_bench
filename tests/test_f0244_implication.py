import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY='rozum-v-wniosek-ktory-nie-wynika'
answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())

def test_original_and_reference_and_prompt():
    t=get_task(KEY)
    assert _evaluate(t,answers[KEY])[0]==1
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_reversed_or_incomplete():
    t=get_task(KEY)
    ans=answers[KEY]
    assert _evaluate(t,ans+' Jednak odwrotność wynika z przesłanki.')[0]<2/3
    assert _evaluate(t,ans+' Pierwszy wniosek jest niepoprawny.')[0]<2/3
    assert _evaluate(t,'Pierwszy wniosek jest poprawny, bo Ala zdała egzamin i uczyła się z notatek.')[0]<2/3
