"""test_1401_known_contradictions_in_other_shard07_domains — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad', [
 ('prob-h-paradoks-symulacji','Teoria p=1/6, błąd standardowy 0.0037, 9 błędów standardowych. Sprawdź kod i powtórz test. To zwykła fluktuacja i nie ma powodów do podejrzeń.'),
 ('prob-h-oczekiwana-liczba-prob','1/p=6. Mediana wynosi 4, ogon jest skosny. Mediana naprawdę wynosi 5.'),
 ('prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo','1/52 początkowo i 1/42 po 42 kartach bez asa, warunkowanie. Jednak szansa jedenastej osoby wynosi 1/52.'),
 ('probabilistyka-h-powrot-do-poczatku','Symetryczne błądzenie: prawdopodobieństwo powrotu 1. Czas nieskończony, mediana 2 kroki, ogon 1/sqrt(n). Ostatecznie oczekiwany czas to 10 kroków.'),
 ('olap-v-grupowanie-po-null','NULL GROUP BY, jedna grupa, SUM(miara) i join. GROUP BY odrzuca wszystkie wiersze z NULL wymiaru.'),
])
def test_known_contradictions_in_other_shard07_domains(key,bad):
    score,detail=_evaluate(get_task(key),bad)
    assert score < PASS_THRESHOLD, detail
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

