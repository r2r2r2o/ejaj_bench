"""test_0255_selected_correct_answers_and_references — wyodrębnione z tests/test_audit_known_contradictions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._cross_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/cross_shard_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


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

