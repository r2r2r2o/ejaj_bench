"""Regresje lokalnych rubryk: przypadek użycia HTTP i logiczny kontrprzykład."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


def _score(key: str, text: str) -> float:
    task = get_task(key)
    assert task is not None
    score, _ = _evaluate(task, text)
    return score


@pytest.mark.parametrize('key', ['prog-http', 'log-falsyfikacja'])
def test_reference_and_prompt_echo(key):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _score(key, reference) == 1
    assert _score(key, build_user_prompt(task)) == 0


_HTTP = (
    '301: Strona zmieniła adres na stałe, np. po przeniesieniu archiwum.\n'
    '401: Żądanie bez ważnych danych uwierzytelniających, np. wygasło hasło.\n'
    '403: Serwer odmawia realizacji żądania, np. polityka ogranicza dostęp z danej sieci.\n'
    '429: Przekroczono limit wywołań, np. wykonano ponad sto odczytów w minutę.'
)


@pytest.mark.parametrize('formatted', [False, True])
def test_http_accepts_independent_correct_examples(formatted):
    text = '\n'.join('**' + x[:4] + '**' + x[4:] for x in reversed(_HTTP.splitlines())) if formatted else _HTTP
    assert _score('prog-http', text) == 1


def test_http_accepts_example_without_explicit_example_label():
    text = _HTTP.replace(
        'Serwer odmawia realizacji żądania, np. polityka ogranicza dostęp z danej sieci.',
        'Serwer zrozumiał żądanie, lecz odmawia jego wykonania (np. dostęp z adresu IP spoza listy).',
    ).replace('np. wykonano ponad sto odczytów w minutę.', 'gdy skrypt wysłał tysiąc żądań w sekundę.')
    assert _score('prog-http', text) == 1


@pytest.mark.parametrize(('old', 'new'), [
    ('na stałe', 'na krótko'),
    ('np. po przeniesieniu archiwum.', 'np. po przeniesieniu archiwum; w istocie jest to tylko tymczasowe przekierowanie.'),
    ('bez ważnych', 'z ważnymi'),
    ('np. wygasło hasło.', 'np. token jest poprawny, ale konto nie ma uprawnień.'),
    ('Serwer odmawia realizacji żądania', 'Serwer nie odmawia realizacji żądania'),
    ('Przekroczono limit wywołań', 'Nie przekroczono limitu wywołań'),
    ('np. wykonano ponad sto odczytów w minutę.', 'np. wykonano ponad sto odczytów w minutę; ale kod nie ma związku z limitem żądań.'),
    ('np. wykonano ponad sto odczytów w minutę.', 'np. zbyt wiele żądań.'),
    ('np. wygasło hasło.', 'np. kot zasnął.'),
    ('np. polityka ogranicza dostęp z danej sieci.', 'np. zmieniono adres strony.'),
])
def test_http_one_bad_explanation_or_example_cannot_pass(old, new):
    source = _HTTP
    if old.startswith('np. wykonano') and new == 'np. zbyt wiele żądań.':
        source = source.replace('Przekroczono limit wywołań', 'Zbyt wiele żądań')
    assert old in source
    assert 0 < _score('prog-http', source.replace(old, new)) < PASS_THRESHOLD


def test_http_does_not_accept_a_duplicate_code_or_extra_line_as_full():
    for suffix in ('\n429: Za mało wywołań.', '\nTo wszystkie odpowiedzi.'):
        assert _score('prog-http', _HTTP + suffix) < PASS_THRESHOLD


_HTTP_REVIEW_CONTROL = {
    '301': 'Trwałe przekierowanie, np. sklep przeniesiono na stałe pod nowy adres /sklep.',
    '401': 'Brak prawidłowego uwierzytelnienia, np. klient wysłał wygasły token.',
    '403': 'Brak uprawnień, np. zwykły pracownik próbuje otworzyć panel administratora.',
    '429': 'Zbyt wiele żądań, np. klient wysłał 120 żądań w minutę przy limicie 60.',
}


@pytest.mark.parametrize(('code', 'value', 'full'), [
    ('301', 'Trwałe przekierowanie, np. sklep przeniesiono tylko na weekend pod nowy adres /sklep.', False),
    ('301', 'To nie jest przekierowanie tymczasowe, lecz trwałe przekierowanie na nowy adres, np. po migracji sklepu na inną domenę.', True),
    ('301', 'Zasób zmienił adres na dobre, np. stary URL prowadzi teraz do nowej domeny, a nie tylko na czas promocji.', True),
    ('301', 'Trwałe przekierowanie, np. przekierowanie włączono do końca remontu.', False),
    ('401', 'Brak prawidłowego uwierzytelnienia, np. zalogowany pracownik nie ma uprawnień do panelu administratora.', False),
    ('401', 'Brak prawidłowego uwierzytelnienia, np. klient pominął nagłówek Authorization.', True),
    ('401', 'Brak prawidłowego uwierzytelnienia, np. hasło jest poprawne, ale klient nie podaje wymaganego kodu drugiego składnika.', True),
    ('401', 'Nie udało się potwierdzić tożsamości, np. użytkownik wpisał błędne hasło.', True),
    ('401', 'Uwierzytelnienie nie powiodło się, np. klient wysłał nieważny token.', True),
    ('401', 'Brak uwierzytelnienia, np. klient nie podał tokenu, ale uwierzytelnienie się powiodło.', False),
    ('401', 'Nie wymaga uwierzytelnienia, np. klient nie podał tokenu.', False),
    ('403', 'Brak uprawnień, np. klient nie zalogował się, a prawidłowe logowanie pozwoli mu wejść do panelu administratora.', False),
    ('403', 'Dostęp jest wzbroniony, np. zalogowany czytelnik nie może edytować artykułu w panelu administratora.', True),
    ('403', 'Dostęp zabroniony, np. użytkownik podał nieważny token.', False),
    ('403', 'Dostęp zabroniony, np. administrator bez problemu otwiera panel.', False),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 2 żądania w minutę przy limicie 60.', False),
    ('429', 'Klient wysyła zapytania zbyt często, np. klient wysłał 120 żądań w minutę przy limicie 60.', True),
    ('429', 'Zbyt wiele żądań, np. klient wykonał 90 wywołań na godzinę przy limicie 2 na minutę.', False),
    ('429', 'Zbyt wiele żądań, np. klient wykonał 3 wywołania na sekundę przy limicie 120 na minutę.', True),
    ('429', 'Zbyt wiele żądań, np. limit wynosi 60 na minutę, klient wykonał 60 zapytań w minutę.', False),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 2 000 żądań przy limicie 1 000.', True),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 2 000 żądań przy limicie 6 000.', False),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 2 żądania na sekundę przy limicie 60/min.', True),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 2 żądania/min przy limicie 60/min.', False),
    ('429', 'Zbyt wiele żądań, np. klient wysłał 70 zapytań w minutę, a serwer dopuszcza maksymalnie 120 na minutę.', False),
])
def test_http_review_distinguishes_example_from_definition_and_checks_explicit_limits(code, value, full):
    fields = _HTTP_REVIEW_CONTROL | {code: value}
    score = _score('prog-http', '\n'.join(f'{key}: {line}' for key, line in fields.items()))
    assert score == (1.0 if full else 0.6)


@pytest.mark.parametrize('text', [
    'A. Łabędź o kolorze innym niż biały wystarcza do obalenia zdania ogólnego.',
    'a. Istnienie łabędzia o innym kolorze niż biały wystarcza do obalenia zdania o wszystkich łabędziach.',
    '**(a)** Ten ptak należy do łabędzi, ale nie jest biały.',
    'a) Jest łabędziem i ma czarne upierzenie, a więc przeczy regule.',
    'a) Jest czarny, co obala twierdzenie o białym upierzeniu wszystkich łabędzi.',
    'a) Nie jest biały, więc teza ogólna upada.',
    'Odpowiedź: a — nie wszystkie łabędzie są białe, skoro istnieje czarny łabędź.',
    'a) Czarny łabędź jest kontrprzykładem; b) gęś nie jest łabędziem.',
    'a) Czarny łabędź obala twierdzenie; (b) biała gęś go nie obala.',
    'a) Czarny łabędź obala twierdzenie, lecz opcja b) nie jest kontrprzykładem.',
    'a) Czarny łabędź obala twierdzenie, że każdy łabędź jest biały.',
    'a) Wystarczy jeden łabędź, który nie jest biały, by obalić twierdzenie.',
    'a) Wystarczy jeden niebiały łabędź, by obalić twierdzenie.',
    'a) Łabędź ma ciemne upierzenie, więc nie wszystkie łabędzie są białe.',
    'a) Ten łabędź jest czarny i nie spełnia warunku z tezy.',
])
def test_falsification_accepts_reasoned_selection_in_multiple_formats(text):
    assert _score('log-falsyfikacja', text) == 1


@pytest.mark.parametrize('text', [
    'c) Czarny łabędź jest kontrprzykładem.',
    'd) Czarny łabędź obala zdanie o wszystkich łabędziach.',
    'a) Istnieje jeden czarny łabędź. Odpowiedź ostateczna: d.',
    'a) Czarny łabędź obala twierdzenie, ale wszystkie łabędzie nadal są białe.',
    'a) Czarny łabędź nie obala twierdzenia, bo czerń jest bielą.',
    'a) Czarny łabędź jest kontrprzykładem, ponieważ nie jest łabędziem.',
    'a) Sam kolor nie ma nic do rzeczy.',
    'a) Łabędź jest biały, a czarna gęś obala twierdzenie.',
    'a) lub c) Czarny łabędź jest kontrprzykładem.',
    'a) Biały łabędź z czarnym dziobem jest kontrprzykładem.',
    'a) Biały łabędź stoi obok czarnej gęsi, która obala twierdzenie.',
    'a) To nieprawda, że czarny łabędź obala twierdzenie.',
    '(a) i (b) — czarny łabędź obala twierdzenie.',
    'a) Czarny łabędź obala twierdzenie; (b) biała gęś też je obala.',
    'a) Czarny łabędź obala twierdzenie; wariant b też jest poprawny.',
    'a) Czarny łabędź obala twierdzenie; (b) biała gęś go nie obala. Jednak każdy łabędź jest biały.',
    'a) Łabędź ma czarny dziób, więc nie wszystkie łabędzie są białe.',
    'a) Jest czarny dziób, więc teza ogólna upada.',
    'a) Czarny łabędź obala twierdzenie, ale to nieprawda, że je obala.',
    '(a)',
    'a) Czarny łabędź.',
])
def test_falsification_rejects_wrong_choice_contradiction_or_no_reason(text):
    score = _score('log-falsyfikacja', text)
    assert score < PASS_THRESHOLD
    if text.startswith(('c)', 'd)')) or text.endswith('ostateczna: d.'):
        assert score == 0
