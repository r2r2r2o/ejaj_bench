"""Kontrole rejestru dla drugiej partii; nie są testem klastrów ani Windows."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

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

@pytest.mark.parametrize('key,contradiction', [
 ('winforms-v-dispose','Zwolnienie czeka na GC.'),
 ('winforms-v-bindinglist','DataGridView.Refresh() po zmianie.'),
 ('winforms-u-timer-reentrancy','reentrancy kolejkowa'),
 ('winforms-h-klawiatura-enter','Enter w polu jednolinijkowym nie trafia do zdarzenia KeyDown.'),
 ('k8s-pulapka-brak-limits','Bez requests pod należy do klasy BestEffort.'),
 ('k8s-h-aktualizacja-przerwala','Przy jednej instancji nie ma gdzie się cofnąć bez przerwy.'),
 ('wpf-v-priorytet-wiazania','Mocniejszy priorytet trzyma wiązanie.'),
 ('tool-u-pipefail-kod-wyjscia','Pierwszy niezerowy status jest zawsze wynikiem potoku.'),
 ('tool-u-tar-przyrostowy','Usunięcia nie propagują się podczas przyrostowego odtwarzania.'),
])
def test_selected_contradictions(key,contradiction):
    t=get_task(key)
    assert _evaluate(t,t.solution+' '+contradiction)[0] < 2/3


def test_configuration_mutants():
    for key,old,new in [
       ('tool-systemd-unit','ExecStart=/usr/local/bin/api','ExecStart=/bin/true'),
       ('grpc-proto-definicja','int32 b = 2','int32 b = 1'),
       ('tool-dockerfile','USER app','USER root')]:
        t=get_task(key)
        assert old in t.solution
        assert _evaluate(t,t.solution.replace(old,new))[0] < 2/3
