"""test_1645_old_reference_capped — wyodrębnione z tests/test_shard09_f0399_interpolation_visible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-v-depends-on'


OLD_REFERENCE = (
    "Terraform buduje GRAF zależności z jawnych ODNIESIEŃ w konfiguracji — jeśli atrybut zasobu "
    "jest użyty bezpośrednio, zależność jest NIEJAWNA i kolejność wynika z grafu. Gdy identyfikator "
    "jest wklejony do szablonu tekstowego (heredoc, interpolacja w niepowiązanym polu), zależność "
    "znika i Terraform może utworzyć zasób PRZED tym, od którego zależy. Wtedy trzeba wymusić "
    "zależność JAWNIE przez depends_on. Różnica: niejawna jest precyzyjniejsza i sama się aktualizuje, "
    "jawna to deklaracja poczekaj na ten zasób, bez przekazywania wartości."
)


def test_old_reference_capped():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.5

