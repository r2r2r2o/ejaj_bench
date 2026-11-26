"""test_0254_reject_contradictory_answers — wyodrębnione z tests/test_audit_known_contradictions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/cross_shard_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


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

