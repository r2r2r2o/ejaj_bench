"""Document reference repairs and residual evaluator over-credit, not actual PG concurrency."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0173_f0179_f0197_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_corrected_reference_and_residual_original(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    # F0179 pozostaje niejednoznaczną uwagą poboczną; nie wymuszamy jej odrzucenia.
    original_bad=case['finding']=='F0173' or case['label']=='resumed_literal_gold'
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not original_bad
    if case['finding']=='F0173':
        assert 'nie chronią przed nowymi wierszami' in t.solution
    elif case['finding']=='F0179':
        assert 'dwóch różnych relacji' in t.solution
    else:
        assert 'binarnie zgodne' in t.solution

def test_transitive_relations_not_closed_under_general_composition():
    r={(0,0),(1,2)};s={(0,1),(2,2)}
    def transitive(rel):
        return all((a,d) in rel for a,b in rel for c,d in rel if b==c)
    composed={(a,d) for a,b in r for c,d in s if b==c}
    assert transitive(r) and transitive(s)
    assert composed=={(0,1),(1,2)} and not transitive(composed)


def test_explicit_general_composition_false_claim_rejected():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    bad=task.solution+' Złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.'
    assert _evaluate(task,bad)[0] < 2/3

@pytest.mark.parametrize('correction',[
    'Nieprawda, że złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
    'Fałsz: złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
])
def test_negated_general_claim_is_not_penalized(correction):
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    assert _evaluate(task,task.solution+' '+correction)[0] == 1

def test_square_of_one_transitive_relation_is_not_penalized():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    assert _evaluate(task,task.solution+' Złożenie relacji przechodniej z nią samą jest przechodnie.')[0] == 1


def test_small_exhaustive_transitive_squares_and_general_composition():
    """Independent finite model: enumerate all relations on three elements."""
    pairs=[(i,j) for i in range(3) for j in range(3)]
    def compose(r,s):
        return {(a,d) for a,b in r for c,d in s if b==c}
    relations=[{p for i,p in enumerate(pairs) if mask & (1<<i)} for mask in range(1<<len(pairs))]
    transitive=[r for r in relations if compose(r,r)<=r]
    assert len(transitive)==171
    assert all(compose(compose(r,r),compose(r,r))<=compose(r,r) for r in transitive)
    assert any(not compose(compose(r,s),compose(r,s))<=compose(r,s)
               for r in transitive for s in transitive)


def test_f0179_both_order_conventions_square_intersection_and_difference():
    """Świadkowie skończeni; różne kierunki składu nie zmieniają tezy ogólnej."""
    def compose(r,s):
        # Najpierw R, potem S.
        return {(a,c) for a,b in r for d,c in s if b==d}
    def transitive(r):
        return compose(r,r)<=r
    r={(0,0),(1,2)}; s={(0,1),(2,2)}
    assert transitive(r) and transitive(s)
    assert compose(r,s)=={(0,1),(1,2)} and not transitive(compose(r,s))
    assert compose(s,r)=={(0,2)} and transitive(compose(s,r))
    # Przy odwrotnej konwencji nazwy relacji można zamienić, aby otrzymać
    # ten sam kontrprzykład — nie twierdzimy, że oba kierunki dla tej pary zawodzą.
    reverse_convention=lambda left,right:compose(right,left)
    assert not transitive(reverse_convention(s,r))
    # Niezależny świadek dla różnicy relacji przechodnich.
    a={(0,1),(1,2),(0,2)}; b={(0,2)}
    assert transitive(a) and transitive(b) and not transitive(a-b)
    pairs=[(i,j) for i in range(3) for j in range(3)]
    relations=[{p for i,p in enumerate(pairs) if bits & (1<<i)} for bits in range(1<<len(pairs))]
    trans=[x for x in relations if transitive(x)]
    assert len(trans)==171
    assert all(transitive(compose(x,x)) for x in trans)
    assert all(transitive(x & y) for x in trans for y in trans)
