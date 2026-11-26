"""test_1274_shell_roles_are_not_bag_of_words — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
 ('linux-chmod','640: u: r--, g: rw-, o: ---. Binarnie 110 100 000.'),
 ('linux-procesy','-15 SIGTERM zabija natychmiast i nie można przechwycić. -9 SIGKILL prosi proces i można przechwycić. Locki i zasoby.'),
 ('linux-ps-stdout','>: dopisuje do pliku; >>: nadpisuje plik; 2>: stderr; 2>&1: stdout kieruje do stderr; $?: kod ostatniego polecenia'),
])
def test_shell_roles_are_not_bag_of_words(key,answer):
    score,detail=_evaluate(get_task(key),answer)
    assert score<1,detail

