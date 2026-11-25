"""Skończone jawne tezy z audytu; nie zastępują ewaluacji semantycznej."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score
from localbench.tasks._shard08_contradictions import PATTERNS

# Tylko wejścia testów; historyczne wyniki audytu nie są zależnością testową.
CASES = {
    'basic-http-get': 'POST jest zawsze idempotentny.',
    'prog-async': 'Async zawsze wymaga wielu wątków i działa równolegle.',
    'prog-h-lock-po-await': 'Await automatycznie zwalnia tę samą blokadę.',
    'prog-h-float-w-kluczu': 'Słownik porównuje surowe bity float.',
    'prog-baza-danych': 'READ COMMITTED dopuszcza brudny odczyt.',
    'prog-testowanie': 'HTTP nigdy nie można testować jednostkowo.',
    'mac-u-wartosci-wlasne-potegi': 'Bez diagonalizowalności nie można obliczyć potęgi wartości własnej.',
    'mac-v-transpozycja-a-obrot': 'Długość wektora po obrocie zawsze się zwiększa.',
    'orm-v-transakcja-i-zapis': 'Flush to zawsze trwały commit.',
    'orm-h-lazy-w-petli': 'Dokładnie 501 zapytań wystąpi zawsze.',
    'bash-h-kod-wyjscia-potoku': 'Pipefail zawsze wybiera pierwszy niezerowy kod z lewej.',
    'bash-v-set-e': 'Set -e nigdy nie działa w podpowłoce.',
    'bash-v-cytowanie-w-find-exec': 'Find -exec {} + wysyła zawsze wszystkie pliki w jednym procesie.',
    'bash-v-pulapka-trap': 'SIGKILL można przechwycić przez trap.',
    'xml-v-xpath-os-pulapka': 'Każda implementacja XPath musi wykonać pełny skan.',
    'xml-v-xinclude': 'Walidacja XML sama zawsze wykonuje XInclude.',
    'xml-h-cdata-a-encje': 'CDATA interpretuje i rozwija encje.',
    'vb-v-option-strict': 'Option Strict Off zawsze konwertuje niepoprawny tekst na zero.',
    'vb-v-idisposable-sr': 'Wyjątek Dispose nigdy nie może zastąpić wyjątku z wnętrza Using.',
    'vb-u-linq-odroczone': 'LINQ zawsze oblicza zapytanie natychmiast po deklaracji.',
    'vb-u-struktura-kopia': 'Struktura przekazana ByVal zawsze udostępnia ten sam obiekt.',
    'vb-u-watki-a-forma': 'Invoke gwarantuje poprawny uchwyt przez cały cykl życia formularza.',
    'vbnet-h-on-error-i-wyjatki': 'On Error i Try w tej samej metodzie kompilują się bez błędu.',
}

@pytest.mark.parametrize('key', CASES)
def test_explicit_false_statement_is_not_counted(key):
    task = get_task(key)
    assert task is not None and task.solution
    score, _ = _evaluate(task, task.solution + '\n' + CASES[key])
    assert effective_score(score) == 0

@pytest.mark.parametrize('key', [key for key in CASES if key in PATTERNS])
def test_explicit_rejection_of_the_false_statement_is_not_penalized(key):
    task = get_task(key)
    assert task is not None and task.solution
    score, _ = _evaluate(task, task.solution + '\nNieprawda, że ' + CASES[key])
    assert score == 1
