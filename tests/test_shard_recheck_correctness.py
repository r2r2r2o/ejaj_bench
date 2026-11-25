"""Exact adjudicated cases from the d880024 grading recheck, not reference copies."""
import pytest
import yaml

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


@pytest.mark.parametrize(('key', 'full', 'answer'), [
    ('prog-http', True, '301: Zasób przeniesiono na stałe, np. na nowy adres produktu.\n'
     '401: Brakuje ważnych danych uwierzytelniających, np. token wygasł.\n'
     '403: Serwer odmawia dostępu, np. zwykłemu użytkownikowi do panelu administratora.\n'
     '429: Klient wysłał za dużo żądań, np. przekroczył limit na minutę.'),
    ('mat-macierz-jednostkowa', True, 'I₃ = [[1,0,0],[0,1,0],[0,0,1]]. A·I₃ = A.'),
    ('mat-macierz-jednostkowa', False, 'I₃ = [[1,1,0],[0,1,0],[0,0,1]]. A·I₃ = A.'),
    ('pl-gramatyka-przypadki', False, 'M: kota, D: kot, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie'),
    ('pl-homonimy', True, 'Forteca.\nMechanizm zamykający drzwi.\nSuwak w kurtce.'),
    ('pl-homonimy', False, 'Suwak w kurtce i spodniach, zamek do drzwi wejściowych.'),
    ('tf-state', True, 'Zdalny backend daje zespołowi jeden współdzielony obraz infrastruktury. '
     'Backend obsługujący blokady uniemożliwia jednoczesną modyfikację tego samego stanu; bez blokady '
     'operacje mogą się ścigać. Dostęp ogranicz rolami, szyfruj dane w spoczynku i tranzycie oraz '
     'zabezpiecz kopie zapasowe jak sam stan.'),
    ('py-v-domyslny-argument-mutowalny', True, 'Python tworzy wartość domyślnego argumentu raz, przy '
     'definicji funkcji. Oba wywołania bez tego argumentu używają tego samego obiektu listy, więc '
     'drugie widzi element dopisany przez pierwsze.'),
    ('prawd-u-warunkowanie-na-sumie', False, 'P = 5/36, nie 1/6: przy warunkowaniu na sumie 8 jest '
     'pięć par, w tym (3, 5), więc liczę pięć przypadków wśród wszystkich 36.'),
    ('prawd-u-warunkowanie-na-sumie', True, 'Z pięciu uporządkowanych wyników o sumie 8 tylko (3, 5) '
     'spełnia warunek. P = 2/10. Znajomość sumy ogranicza przestrzeń wyników.'),
    ('prawd-v-bez-zwracania-i-wzor', False, 'Po pierwszym asie ubyła jedna karta, więc zostały trzy asy '
     'i w drugim losowaniu mianownik to 51. Z prawidłowego iloczynu dla drugiej karty otrzymujemy '
     '4/2652; wynik jest mniejszy niż przy zwracaniu.'),
    ('prawd-v-bez-zwracania-i-wzor', True, 'P = 24/5304. Pierwszy as nie wraca do talii: drugi '
     'losujemy spośród 51 kart, z których trzy to asy.'),
    ('stat-korelacja', True, '1. r = 0,85 wskazuje silną dodatnią zależność liniową. '
     '2. Sam związek statystyczny nie przesądza, że zakup lodów zwiększa ryzyko utonięcia. '
     '3. Możliwym czynnikiem zakłócającym jest temperatura: w gorące dni częściej kupuje się lody i częściej pływa.'),
    ('logo-podstawy', False, '`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o '
     '90°, `pu` — pióro do góry (nie rysuje), `pd` — pióro nadal nie dotyka kartki, więc żółw dalej '
     'porusza się bez rysowania.'),
    ('logo-podstawy', True, 'fd 50: przesuń żółwia naprzód o 50 jednostek.\n'
     'rt 90: obróć go zgodnie z ruchem wskazówek zegara o 90°.\n'
     'pu: unieś pisak, by dalszy ruch nie zostawiał śladu.\n'
     'pd: opuść pisak, by ruch znów zostawiał linię.'),
    ('logo-podstawy', False, 'fd 50: do przodu o 51 kroków. rt 90: w prawo o 90°. '
     'pu: unosi pióro, nie rysuje. pd: opuszcza pióro, rysuje.'),
    ('cs-review', False, '1) Przenieś ToList() jeszcze wcześniej i filtruj dopiero w pamięci.\n'
     '2) Usuń using i nie wywołuj Dispose dla kontekstu tworzonego przez metodę.\n'
     '3) Wymuś tracking dla zapytania, które służy wyłącznie do odczytu.'),
    ('cs-h-struktura-vs-klasa', True, 'Struktura jest typem wartościowym: parametr dostaje kopię wartości, '
     'więc zmiana pola nie zmienia oryginału. Klasa jest typem referencyjnym: parametr dostaje kopię '
     'odwołania do tej samej instancji, więc zmiana jej pola jest widoczna u wywołującego.'),
    ('crypto-rot13', False, 'ROT13: UryybX — to tylko podstawienie bez klucza, więc nie daje poufności.'),
    ('crypto-rot13', False, 'ROT13: Uryyb — używa tajnego klucza i gwarantuje poufność.'),
    ('crypto-baza64', True, 'Base64: `QWxh` — to kodowanie, więc nie jest szyfrowaniem.'),
    ('crypto-baza64', False, 'Base64: QWxh — zapewnia poufność i każdy może odkodować.'),
])
def test_independently_adjudicated_answers(key, full, answer):
    task = get_task(key)
    assert task is not None
    result, detail = _evaluate(task, answer)
    assert (result == 1.0 if full else result < PASS_THRESHOLD), (result, detail)


@pytest.mark.parametrize('bad_source', ['dependencies_extra', 'dependencies-extra'])
def test_docker_stage_binding_uses_the_entire_alias(bad_source):
    task = get_task('dockerfile')
    assert task is not None and task.solution and task.evaluator
    valid = task.solution.replace('AS build', 'AS dependencies').replace('--from=build', '--from=dependencies')
    assert task.evaluator(valid, '')[0] == 1.0
    wrong = valid.replace('--from=dependencies', '--from=' + bad_source)
    assert task.evaluator(wrong, '')[0] < PASS_THRESHOLD


def test_docker_can_use_a_declared_hyphenated_alias():
    task = get_task('dockerfile')
    assert task is not None and task.solution and task.evaluator
    valid = task.solution.replace('AS build', 'AS build-deps').replace('--from=build', '--from=build-deps')
    assert task.evaluator(valid, '')[0] == 1.0


@pytest.mark.parametrize('misplaced', ['location', 'status', 'id', 'get_responses', 'location_schema'])
def test_openapi_checks_the_exact_operation_and_response(misplaced):
    task = get_task('rest-openapi')
    assert task is not None and task.solution
    payload = yaml.safe_load(task.solution)
    assert _evaluate(task, task.solution)[0] == 1.0
    tasks = payload['paths']['/tasks']
    detail = payload['paths']['/tasks/{id}']
    if misplaced == 'location':
        responses = tasks['post']['responses']
        responses['202'] = {'description': 'Pending', 'headers': responses['201'].pop('headers')}
    elif misplaced == 'status':
        payload['paths']['/other'] = {'get': {'parameters': tasks['get'].pop('parameters')}}
    elif misplaced == 'id':
        detail['patch']['parameters'][0]['in'] = 'query'
    elif misplaced == 'get_responses':
        del tasks['get']['responses']
    else:
        del tasks['post']['responses']['201']['headers']['Location']['schema']
    answer = '```yaml\n' + yaml.safe_dump(payload, sort_keys=False, allow_unicode=True) + '```'
    assert _evaluate(task, answer)[0] < PASS_THRESHOLD
