import json,pytest
from pathlib import Path
OLD=json.loads((Path(__file__).parents[1]/'przed_integracja_wzorce.json').read_text())
@pytest.fixture
def old(request):
 name=request.node.name
 groups={'test_forms':['winforms-v-dispose','winforms-v-bindinglist','winforms-u-timer-reentrancy','winforms-h-klawiatura-enter'],
 'test_k8s_review':['k8s-pulapka-brak-limits','k8s-v-pamiec-limit','k8s-v-siec-miedzy-uslugami','k8s-h-aktualizacja-przerwala'],
 'test_grpc':['grpc-h-limit-rozmiaru-komunikatu','grpc-u-backpressure-strumien','grpc-v-deadline-propagacja'],
 'test_review_tools':['tool-u-tar-przyrostowy','tool-u-pipefail-kod-wyjscia'],
 'test_staged':['wpf-v-priorytet-wiazania','wpf-v-inotifypropertychanged','wpf-h-tryb-wiazania','ds-h-kopiec-indeksy','ds-h-bst-degeneracja']}
 return {k:OLD[k] for k in groups[name]}
