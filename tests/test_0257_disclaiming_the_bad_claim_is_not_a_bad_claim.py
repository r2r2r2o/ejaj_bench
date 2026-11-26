"""test_0257_disclaiming_the_bad_claim_is_not_a_bad_claim — wyodrębnione z tests/test_audit_known_contradictions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/cross_shard_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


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

