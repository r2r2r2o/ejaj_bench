"""test_0566_selected_contradictions — wyodrębnione z tests/test_integracja_review_2.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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

