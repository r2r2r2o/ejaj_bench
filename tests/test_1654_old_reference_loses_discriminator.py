"""test_1654_old_reference_loses_discriminator — wyodrębnione z tests/test_shard09_f0401_backend_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-u-srodowiska-jeden-kod'


OLD_REFERENCE = (
    "Wspólny MODUŁ z parametrami (zmienne/`tfvars`) i osobne wywołanie na każde środowisko — "
    "dzięki temu kod jest jeden, a różnice są danymi. Każde środowisko musi mieć OSOBNY STAN i osobny "
    "BACKEND (workspaces albo osobne katalogi), bo wspólny stan miesza środowiska. Różnice między "
    "środowiskami wyrażaj ZMIENNYMI, a nie kopiowaniem modułu; unikaj rozgałęzień `if` w środku modułu. "
    "Ryzyka: DRYF między środowiskami (dev bywa „ręcznie poprawiany”), więc `plan` w CI na każdym "
    "środowisku i okresowa kontrola NIEZMIENNOŚCI."
)


def test_old_reference_loses_discriminator():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.86

