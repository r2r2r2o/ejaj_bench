"""test_1657_old_reference_loses_discriminator — wyodrębnione z tests/test_shard09_f0402_secret_reference.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-v-sekret-w-stanie'


OLD_REFERENCE = (
    "Plik STANU przechowuje wartości atrybutów JAWNIE — `sensitive = true` tylko "
    "MASKUJE je w wyjściu, nie szyfruje stanu. Ograniczenie ekspozycji: generować "
    "hasła POZA Terraformem (SECRETS MANAGER/Vault/SSM) i tylko referencjonować, "
    "SZYFROWAĆ backend (KMS, SSE) i ograniczać DOSTĘP do stanu jak do sekretu."
)


def test_old_reference_loses_discriminator():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83

