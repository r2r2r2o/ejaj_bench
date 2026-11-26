"""test_0565_reference_and_prompt — wyodrębnione z tests/test_integracja_review_2.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

KEYS = (
 'winforms-v-dispose', 'winforms-v-bindinglist', 'winforms-u-timer-reentrancy',
 'winforms-h-klawiatura-enter', 'wpf-v-priorytet-wiazania',
 'wpf-v-inotifypropertychanged', 'wpf-h-tryb-wiazania',
 'k8s-pulapka-brak-limits', 'k8s-v-pamiec-limit',
 'k8s-v-siec-miedzy-uslugami', 'k8s-h-aktualizacja-przerwala',
 'grpc-h-limit-rozmiaru-komunikatu', 'grpc-v-deadline-propagacja',
 'grpc-u-backpressure-strumien', 'tool-u-tar-przyrostowy',
 'tool-u-pipefail-kod-wyjscia', 'tool-dockerfile', 'tool-systemd-unit',
 'grpc-proto-definicja', 'fiz-v-opor-zastepczy',
 'fiz-u-praca-w-ukladzie-nieinercyjnym', 'rozum-v-kto-zawsze-klamie',
 'rozum-h-ryczalt-czy-godziny', 'fiz-h-masa-a-ciezar',
 'fiz-v-spadek-z-oporem', 'rozum-u-trzy-etykiety')


@pytest.mark.parametrize('key', KEYS)
def test_reference_and_prompt(key):
    t=get_task(key)
    assert _evaluate(t,t.solution)[0] == 1
    assert _evaluate(t,t.prompt)[0] < .5

