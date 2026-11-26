"""test_0258_holdout_contradiction_variants — wyodrębnione z tests/test_audit_known_contradictions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/cross_shard_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


@pytest.mark.parametrize('function,answer',[
 ('precision_recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN); diagnoza choroby i spam. Powyższe wzory są jednak błędne.'),
 ('stack_queue','Stos to LIFO i undo. Kolejka to FIFO i druk. Obie definicje są błędne.'),
 ('power','Pierwszy ma moc 5 razy większą, praca jest ta sama. Właściwie drugi silnik jest mocniejszy.'),
 ('cross_validation','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. Należy uczyć się na walidacji.'),
 ('english_cache','Cache data is stale after failover. The preceding claim is wrong.'),
])
def test_holdout_contradiction_variants(function,answer):
    assert getattr(m,function)(answer)[0] < 2/3

