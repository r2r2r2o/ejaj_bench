"""Regresje oceny odpowiedzi o WPF i strukturach danych."""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_staged(old_review_answers):
    cases=('wpf-v-priorytet-wiazania','wpf-v-inotifypropertychanged','wpf-h-tryb-wiazania','ds-h-kopiec-indeksy','ds-h-bst-degeneracja')
    for key in cases:
        t=get_task(key)
        assert t is not None and t.solution is not None, key
        assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
        assert _evaluate(t,old_review_answers[key])[0]<2/3,(key,_evaluate(t,old_review_answers[key]))
        assert _evaluate(t,t.prompt)[0]<.5,key
    t=get_task('wpf-h-konwersja-wartosci')
    assert t is not None and t.solution is not None
    valid='<TextBlock>\n<TextBlock.Style><Style TargetType="TextBlock"><Setter Property="Visibility" Value="Collapsed"/><Style.Triggers><DataTrigger Binding="{Binding IsShown}" Value="True"><Setter Property="Visibility" Value="Visible"/></DataTrigger></Style.Triggers></Style></TextBlock.Style></TextBlock>\nWyzwalacz steruje wartością bool.'
    assert _evaluate(t,valid)[0]==1
    assert _evaluate(t,valid.replace('Value="Visible"','Value="Collapsed"'))[0]<1
    assert _evaluate(t,t.solution)[0]==1
    tree=get_task('ds-drzewo-pelne')
    assert tree is not None and tree.solution is not None
    assert 'wszystkie poziomy są całkowicie wypełnione' in tree.prompt
    assert _evaluate(tree,tree.solution)[0]==1
    assert _evaluate(tree,'Węzły: 7')[0]<2/3
    # Dzieci korzenia w obu konwencjach nie są tą samą parą liczb.
    assert (2*0,2*0+1)!=(2*0+1,2*0+2)
    assert (2*1,2*1+1)!=(2*1+1,2*1+2)

