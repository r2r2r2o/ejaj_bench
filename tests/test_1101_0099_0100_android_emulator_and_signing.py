"""test_1101_0099_0100_android_emulator_and_signing — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0099_0100_android_emulator_and_signing():
    emulator = get_task('androidsdk-v-emulator-wolny')
    assert 'WHPX' in emulator.solution and '36.2' in emulator.solution
    assert _evaluate(emulator, emulator.solution)[0] == 1
    signing = get_task('androidsdk-u-cicd-podpis')
    assert 'zresetować' in signing.solution and 'bez takiego' in signing.solution
    assert 'blokuje aktualizacje w sklepie na zawsze' not in signing.solution
    assert _evaluate(signing, signing.solution)[0] == 1

