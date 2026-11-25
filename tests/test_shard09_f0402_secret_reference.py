"""Regresja F0402: referencja ID/ARN to nie pobranie plaintextu do atrybutu.

Stara referencja ('generuj poza Terraformem i tylko referencjonuj') nie mówiła,
że `secret_string` z data source w zwykłym atrybucie nadal ląduje w stanie.
Nowa referencja rozróżnia oba przypadki (g6); szyfrowanie/DOSTĘP bez zmian.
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

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_distinguishes_id_from_plaintext():
    t = get_task(KEY)
    assert 'IDENTYFIKATOR' in (t.solution or '')
    assert 'secret_string' in (t.solution or '')

def test_old_reference_loses_discriminator():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83
