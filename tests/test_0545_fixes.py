"""test_0545_fixes — wyodrębnione z tests/test_fixed_tasks_scoring.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_fixes():
    examples=[('fiz-obwod-ohm','I = 3.6 A, P = 36.9 W'),('fiz-pulapka-ciezar-masa','Ziemia: 198 N, Księżyc: 216 N'),('fiz-opor-przewodu','R = 85 Ω'),('rozum-srednia','Wynik: 3.84'),('ds-kopiec-min','Kopiec: [1, 3, 8, 5, 99]'),('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80, 99')]
    for key,bad in examples:
        t=get_task(key)
        assert _evaluate(t,bad)[0]<2/3,(key,_evaluate(t,bad))
        assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,key
    assert _evaluate(get_task('fiz-opor-przewodu'),'R = 8,5 × 10^-1 Ω')[0]==1
    t=get_task('wpf-binding')
    bad='<TextBox Text="{Binding Nazwa, Mode=OneWay}" />; ViewModel INotifyPropertyChanged.'
    assert _evaluate(t,bad)[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    t=get_task('winforms-zdarzenie-click')
    assert _evaluate(t,'przycisk.Click += (s, e) => { przycisk.Text = "Kliknięto"; };')[0]==1
    assert _evaluate(t,t.solution)[0]==1

