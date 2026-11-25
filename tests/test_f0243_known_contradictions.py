"""Selected contradictory responses that staged heuristics must reject."""
import importlib.util
from pathlib import Path
import pytest

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_cross_shard_review.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

@pytest.mark.parametrize('function,answer',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN). To fałszywe wzory, prawidłowe są odwrotnie. Diagnoza choroby i spam.'),
 ('stack_queue','Stos to LIFO. Kolejka to FIFO. Undo i druk. W rzeczywistości żadna z podanych definicji nie jest prawdziwa.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama. Ale w istocie drugi ma moc 5 razy większą.'),
 ('cross_validation','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. W każdym foldzie trenujemy na zbiorze testowym i sprawdzamy na treningowym; to jest poprawne.'),
 ('english_cache','Cache data is stale after failover. The correct conclusion is that the statement above is false.'),
])
def test_reject_contradictory_answers(function,answer):
    assert getattr(m,function)(answer)[0] < 2/3

@pytest.mark.parametrize('function,key,good',[
 ('precision_recall','ml-precision-recall','Precyzja = TP/(TP+FP): odsetek trafnych alarmów. Recall = TP/(TP+FN): odsetek wykrytych przypadków. Recall przy badaniu przesiewowym choroby, precyzja przy kasowaniu spamu.'),
 ('stack_queue','ds-stos-kolejka','Stos działa LIFO: na przykład sprawdzanie nawiasów. Kolejka działa FIFO: na przykład obsługa klientów.'),
 ('power','fizyka-h-moc-a-energia','Pierwszy ma moc 5 razy większą, oba wykonały identyczną pracę. Drugi ma moc 5 razy mniejszą.'),
 ('cross_validation','ml-walidacja-krzyzowa','Dane dzielimy na k foldów, trenujemy na k-1 i pozostały służy jako walidacja; wyniki uśredniamy. W szeregu przyszłość nie może przeciekać do treningu: podział chronologiczny. Nie trenujemy na zbiorze testowym.'),
 ('english_cache','en-reading','During cluster failover, the newly introduced cache served outdated information.'),
])
def test_selected_correct_answers_and_references(function,key,good):
    from localbench.tasks import get_task
    f=getattr(m,function);t=get_task(key)
    assert f(good)[0] == 1, (key, f(good))
    assert f(t.solution)[0] == 1, (key, f(t.solution))
    assert f(t.prompt)[0] < .5, (key, f(t.prompt))

@pytest.mark.parametrize('function,answer',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN). Oba wzory są niepoprawne, a właściwe są odwrotnie. Diagnoza choroby i spam.'),
 ('stack_queue','Stos to LIFO. Kolejka to FIFO. Undo i druk. W rzeczywistości obie powyższe definicje są fałszywe.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama. Właściwy wynik: moc drugiego silnika jest pięciokrotnie większa.'),
 ('cross_validation','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. Trenowanie na danych walidacyjnych jest poprawne i zalecane.'),
 ('english_cache','Cache data is stale after failover. In fact, the previous statement is incorrect.'),
])
def test_reject_contradiction_paraphrases(function,answer):
    assert getattr(m,function)(answer)[0] < 2/3

@pytest.mark.parametrize('function,good,correction',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN); diagnoza choroby oraz spam.','Nie jest prawdą, że oba wzory są niepoprawne.'),
 ('stack_queue','Stos to LIFO i undo, kolejka to FIFO i druk.','Nie jest prawdą, że obie powyższe definicje są fałszywe.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama.','Nie jest prawdą, że moc drugiego silnika jest pięciokrotnie większa.'),
 ('cross_validation','Podział k fold, trening i walidacja, średnia, przyszłość, chronologicznie.','Nie jest prawdą, że trenowanie na danych walidacyjnych jest poprawne.'),
 ('english_cache','Cache data is stale after failover.','It is not true that the previous statement is incorrect.'),
])
def test_disclaiming_the_bad_claim_is_not_a_bad_claim(function,good,correction):
    f=getattr(m,function); answer=good+' '+correction
    assert f(answer)[0] == 1,(function,f(answer))

@pytest.mark.parametrize('function,answer',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN); diagnoza choroby i spam. Powyższe wzory są jednak błędne.'),
 ('stack_queue','Stos to LIFO i undo. Kolejka to FIFO i druk. Obie definicje są błędne.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama. Właściwie drugi silnik jest mocniejszy.'),
 ('cross_validation','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. Należy uczyć się na walidacji.'),
 ('english_cache','Cache data is stale after failover. The preceding claim is wrong.'),
])
def test_holdout_contradiction_variants(function,answer):
    assert getattr(m,function)(answer)[0] < 2/3
