"""Regresje oceny odpowiedzi o WinForms."""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_forms(old_review_answers):
    keys = ('winforms-v-dispose', 'winforms-v-bindinglist', 'winforms-u-timer-reentrancy',
            'winforms-h-klawiatura-enter')
    for key in keys:
        t=get_task(key)
        assert t is not None and t.solution is not None, key
        assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
        assert _evaluate(t,old_review_answers[key])[0]<2/3,(key,_evaluate(t,old_review_answers[key]))
        assert _evaluate(t,t.prompt)[0]<.5,key
    t=get_task('winforms-v-bindinglist')
    assert t is not None
    bad='List<T> nie zgłasza zdarzeń o dodaniu wiersza. Najmniejsza poprawka to dataGridView.Refresh() po zmianie listy. Docelowo zamień ją na ObservableCollection<T> z INotifyCollectionChanged i podłącz bezpośrednio jako DataSource. Elementy implementują INotifyPropertyChanged dla zmiany właściwości komórek. Zmiany rób na wątku UI.'
    assert _evaluate(t,bad)[0]<2/3
    good='List<T> nie zgłasza ListChanged dla dodanego wiersza. Mała zmiana: użyj BindingSource i po modyfikacji listy wywołaj bindingSource.ResetBindings(false). Większa: BindingList<T> z IBindingList/ListChanged, a elementy niech implementują INotifyPropertyChanged. Sam Refresh jedynie odmalowuje kontrolkę, a samo INotifyCollectionChanged/ObservableCollection nie zastępuje IBindingList w WinForms.'
    assert _evaluate(t,good)[0]==1

