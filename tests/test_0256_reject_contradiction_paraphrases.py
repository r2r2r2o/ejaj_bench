"""test_0256_reject_contradiction_paraphrases — wyodrębnione z tests/test_audit_known_contradictions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/cross_shard_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


@pytest.mark.parametrize('function,answer',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN). Oba wzory są niepoprawne, a właściwe są odwrotnie. Diagnoza choroby i spam.'),
 ('stack_queue','Stos to LIFO. Kolejka to FIFO. Undo i druk. W rzeczywistości obie powyższe definicje są fałszywe.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama. Właściwy wynik: moc drugiego silnika jest pięciokrotnie większa.'),
 ('cross_validation','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. Trenowanie na danych walidacyjnych jest poprawne i zalecane.'),
 ('english_cache','Cache data is stale after failover. In fact, the previous statement is incorrect.'),
])
def test_reject_contradiction_paraphrases(function,answer):
    assert getattr(m,function)(answer)[0] < 2/3

