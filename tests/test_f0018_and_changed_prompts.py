"""Os exemplos antigos sob prompts novos não são comparações de score."""
from decimal import Decimal, ROUND_HALF_UP
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0018_precision_and_original_cases():
    exact=Decimal(10000)*Decimal('1.05')**3
    assert exact==Decimal('11576.250000')
    assert exact.quantize(Decimal('1'),rounding=ROUND_HALF_UP)==Decimal('11576')
    for key,bad,good in [('mat-procent-skladany','11577.25 zł','11576.25 zł'),('mat-procent-skladany-lata','Kwota: 11578 zł','Kwota: 11576 zł')]:
        task=get_task(key)
        assert _evaluate(task,bad)[0]<2/3
        assert _evaluate(task,good)[0]==1
        assert _evaluate(task,task.solution)[0]==1

def test_f0249_f0287_explicit_prompts():
    tree=get_task('ds-drzewo-pelne')
    assert 'wszystkie poziomy są całkowicie wypełnione' in tree.prompt
    assert _evaluate(tree,'Węzły: 15')[0]==1
    t=get_task('en-collocations')
    assert 'good ___ maths' in t.prompt
    assert _evaluate(t,'1) on, 2) of, 3) at, 4) in')[0]==1
    # „good with children” jest poprawne po angielsku; nie pasuje do nowego promptu.
    assert _evaluate(t,'1) on, 2) of, 3) with, 4) in')[0]<2/3

def test_f0280_prompt_new_concrete_intended_meaning():
    t=get_task('en-h-false-friends')
    assert 'Aktualnie pracuję' in t.prompt and 'currently' in t.solution
    assert _evaluate(t,t.solution)[0]==1
