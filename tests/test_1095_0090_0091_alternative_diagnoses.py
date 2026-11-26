"""test_1095_0090_0091_alternative_diagnoses — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0090_0091_alternative_diagnoses():
    queue = get_task('azure-v-queue-widocznosc')
    text = ('Komunikat wraca po wygaśnięciu visibilitytimeout, jeśli nie został usunięty. '
            'Konsument Storage ustawia timeout powyżej maksymalnego czasu przetwarzania '
            'i usuwa komunikat po sukcesie. Przetwarzanie musi być idempotentne.')
    assert _evaluate(queue, text)[0] == 1
    remote = get_task('ps-v-zdalne-wykonanie')
    answer = ('Uwierzytelnienie i autoryzacja to różne etapy. W domenie Kerberos zależy od SPN, '
              'a poza nią Negotiate może użyć NTLM; istotne są konto i poświadczenia oraz WinRM. '
              'Porównaj uprawnienia ACL konfiguracji endpointu i ograniczenia UAC na hostach.')
    assert _evaluate(remote, answer)[0] == 1
    assert _evaluate(remote, remote.solution)[0] == 1
    assert _evaluate(remote, remote.prompt)[0] < .5

