"""test_0539_selected — wyodrębnione z tests/test_cross_shard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_selected():
    cases=[('basic-fiz-jednostka-sily','Siła: niuton, Energia: dżul, Moc: wat','Siła: dżul, Energia: wat, Moc: niuton'),('ds-trie','Złożoność: O(d). Trie pozwala sprawdzać obecność słowa w słowniku.','Złożoność: O(d²) — zależy od długości słowa; używa się jej do autouzupełniania.'),('ds-avl-rotacja','Korzeń: 20, rotacja: w prawo','Korzeń: 20, rotacja: w lewo'),('rozum-logika','Najstarszy: Celina, Najmłodszy: Dominik','Najstarszy: Dominik, Najmłodszy: Celina'),('fiz-v-praca-przy-rozciaganiu-sprezyny','Siła rośnie liniowo od 0 do 20 N, więc jej średnia to 10 N. Praca wynosi 10 N razy 0,1 m, czyli 1 J.','Siła rośnie liniowo, jej średnia wynosi 10 N, praca wynosi 2 J.')]
    for k,good,bad in cases:
        t=get_task(k)
        assert _evaluate(t,good)[0]==1,(k,_evaluate(t,good))
        assert _evaluate(t,bad)[0]<2/3,(k,_evaluate(t,bad))
        assert _evaluate(t,t.solution)[0]==1,(k,_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,(k,_evaluate(t,t.prompt))

    t=get_task('fiz-pulapka-ciezar-masa')
    assert _evaluate(t,'Ziemia: 16,2 N, Księżyc: 98,1 N')[0]<2/3
    t=get_task('fiz-v-praca-przy-rozciaganiu-sprezyny')
    integral='Siła sprężystości jest proporcjonalna do wydłużenia. Praca to pole trójkąta pod wykresem siły: 20*0,1/2=1 J, nie iloczyn końcowej siły i całej drogi.'
    assert _evaluate(t,integral)[0]==1

    t=get_task('ml-precision-recall')
    good='Precyzja = TP/(TP+FP): odsetek trafnych alarmów wśród wszystkich alarmów. Recall = TP/(TP+FN): odsetek wykrytych przypadków wśród wszystkich rzeczywistych przypadków. Recall priorytetem przy badaniu przesiewowym groźnej choroby; precyzja przy automatycznym kasowaniu spamu, by nie usuwać ważnych wiadomości.'
    assert _evaluate(t,good)[0]==1
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,good.replace('TP/(TP+FP)','TP/(TP+FN)',1))[0]<2/3
    assert _evaluate(t,t.prompt)[0]<.5

