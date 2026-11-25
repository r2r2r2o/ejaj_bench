"""Tekstowy rejestr i niezależne kontrmodele, bez ogólnego dowodu znaczenia zdań."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0257_f0261_original.json').read_text())

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_and_reference(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_original_cake_planes():
    # Dwa równoległe cięcia w poprzek tworzą 3 paski; jedno wzdłuż dzieli każdy na dwa.
    assert 3*2==6
    assert 2*2*2==8

def test_age_trap_equations():
    solutions=[c for c in range(101) if 4*c+20==2*c+20]
    correct=[c for c in range(101) if 4*c+20==2*(c+20)]
    assert solutions==[0] and correct==[10]

def test_witness_exhaustive():
    rows=[]
    for culprit in 'ABC':
        statements=(culprit in 'BC',culprit!='B',culprit=='A')
        liars=[p for p,truth in zip('ABC',statements) if not truth]
        if len(liars)==1:rows.append((culprit,liars[0]))
    assert rows==[('A','A'),('C','C')]

def test_sampling_no_forced_direction():
    sample=[4]*6;night=[4]*18
    assert sum(sample)/len(sample)==sum(sample+night)/len(sample+night)

@pytest.mark.parametrize('reason',[
 'Wyrazy to kolejne liczby n*(n+1), zatem 6*7 = 42.',
 'Różnice wynoszą 4, 6, 8, 10, 12 i rosną o dwa.',
 'Różnice rosną o dwa, dlatego dodajemy dwanaście do trzydziestu.',
])
def test_sequence_valid_explanations(reason):
    assert _evaluate(get_task('rozum-ciag'),'Następna: 42\n'+reason)[0]==1
