"""Kontrole z treści zadań, niezależne od odpowiedzi z przebiegu."""

import json

import pytest

from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b


@pytest.mark.parametrize(('key', 'answer', 'expected'), [
    ('instr-wyklucz',
     'API to umowa określająca, jakie polecenia jedna aplikacja może wysłać drugiej. '
     'Dzięki niej dwie aplikacje mogą wymieniać dane według ustalonych zasad.', 1.0),
    ('instr-wyklucz',
     'API to sposób na pieczenie chleba. Program używa go zgodnie z zasadami komunikacji.', 0.0),
    ('log-dowod-wprost',
     r'Załóżmy, że \(n\) jest nieparzyste. Jeśli \(n=2j+1\), to '
     r'\(n^2=2(2j^2+2j)+1\). To sprzeczność z parzystością kwadratu. Wniosek: \(n\) jest parzyste.', 1.0),
    ('log-dowod-wprost',
     'Załóżmy, że n jest nieparzyste. Z n=2k+1 wynika n²=4k²+4k+1. '
     'Stąd kwadrat dzieli się przez 2; otrzymujemy sprzeczność. Zatem n jest parzyste.', 0.0),
    ('log-obwod-bramki', 'Tak. (A ∧ B) ∨ (A ∧ ¬B) = A ∧ (¬B ∨ B) = 1 ∧ A = A.', 1.0),
    ('log-obwod-bramki', 'Tak.', 0.5),
    ('log-obwod-bramki', 'Nie: (A ∧ B) ∨ (A ∧ ¬B) = A ∧ (B ∨ ¬B) = A ∧ 1 = A.', 0.0),
    ('stat-h-pvalue-to-nie-szanse',
     'Jeżeli metody są równie skuteczne, to w warunkach tego testu wynik co najmniej tak ekstremalny '
     'występuje z prawdopodobieństwem 3%. Nie daje nam to pewności przewagi którejkolwiek metody.', 1.0),
    ('stat-h-pvalue-to-nie-szanse',
     'Jeśli hipoteza zerowa jest prawdziwa, prawdopodobieństwo wyniku co najmniej tak skrajnego wynosi 3%.', 0.5),
    ('stat-h-pvalue-to-nie-szanse',
     'Jeśli hipoteza zerowa jest prawdziwa, prawdopodobieństwo wyniku co najmniej tak skrajnego wynosi 3%. '
     'Zatem hipoteza zerowa ma 3% szans na prawdziwość.', 0.0),
    ('wniosk-h-konieczny-czy-wystarczajacy',
     'Pierwsze zdanie: nie. Egzamin wystarcza do otrzymania stypendium. '
     'Drugie zdanie: tak. Zdanie egzaminu jest konieczne.', 1.0),
    ('wniosk-h-konieczny-czy-wystarczajacy',
     'Wniosek nie wynika z pierwszego zdania, bo student mógł dostać stypendium z innego powodu.', 0.5),
    ('wniosk-h-konieczny-czy-wystarczajacy',
     'Pierwsze zdanie: tak. Stypendium → zdał. Drugie zdanie: nie. Zdał → stypendium.', 0.0),
    ('wniosk-h-kwantyfikatory-i-zaprzeczenie',
     'Poprawne jest zaprzeczenie kolegi: choć jeden student, który nie zna Pythona, wystarczy do obalenia. '
     'Trzecia osoba się myli. To twierdzenie jest za mocne.', 1.0),
    ('wniosk-h-kwantyfikatory-i-zaprzeczenie',
     'Oba zaprzeczenia są poprawne. Jeden student, który nie zna Pythona, wystarczy do obalenia.', 0.0),
    ('en-h-countable',
     'She gave me plenty of information and some advice. Both nouns are uncountable.', 0.5),
    ('en-h-countable', 'She gave me many pieces of information and few pieces of advice.', 0.5),
    ('en-idiom',
     'It means to confront something unpleasant; for instance, I bit the bullet and called the client '
     'to explain our error.', 1.0),
    ('en-idiom',
     'It means to face something difficult; for example, I bit the bullet by postponing the meeting.', 0.5),
    ('en-register',
     'Dear colleagues, the build is now failing again, blocking further work. '
     'Please diagnose and repair it immediately.', 1.0),
    ('en-register',
     'Dear colleagues, the build is now failing again, blocking further work. '
     'Please diagnose and repair it whenever convenient.', 0.5),
    ('pl-homonimy', 'Rezydencja warowna.\nPrzyrząd na klucz do zamykania kufra.\nZapięcie błyskawiczne.', 1.0),
    ('pl-homonimy', 'Twierdza.\nUfortyfikowana budowla.\nForteca.', 0.25),
    ('yaml-v-listy-wcięcia', 'Sprawdzam strukturę po odczycie.\n```json\n{"rows":[{"tags":["a"]}]}\n```', 0.5),
    ('yaml-v-listy-wcięcia', 'Wcięcia zapisuj wyłącznie tabulatorami.\n```yaml\n- tags: [a]\n```', 0.0),
])
def test_correctness_and_partial_credit(key, answer, expected):
    score, detail = evaluate_response_b(get_task(key), answer)
    assert score == expected, detail


@pytest.mark.parametrize(('fault', 'expected'), [
    (None, 1.0),
    ('no_pitfall', 0.5),
    ('missing_trigger_check', 0.5),
    ('requires_trigger_instead', 0.5),
    ('impossible_trigger', 0.5),
    ('open_object', 0.5),
])
def test_literal_json_schema_checks_roles_not_field_names(fault, expected):
    schema = {
        'type': 'object',
        'properties': {'mode': {'type': 'string'}, 'email': {'type': 'string'}},
        'additionalProperties': False,
        'if': {'properties': {'mode': {'const': 'email'}}, 'required': ['mode']},
        'then': {'required': ['email']},
    }
    if fault == 'missing_trigger_check':
        del schema['if']['required']
    if fault == 'requires_trigger_instead':
        schema['then']['required'] = ['mode']
    if fault == 'impossible_trigger':
        schema['properties']['mode']['enum'] = ['sms']
    if fault == 'open_object':
        schema['additionalProperties'] = True
    pitfall = ('W allOf lokalne additionalProperties nie widzi pól zadeklarowanych w innej gałęzi.'
               if fault != 'no_pitfall' else '')
    answer = f'```json\n{json.dumps(schema)}\n```\n{pitfall}'
    score, detail = evaluate_response_b(get_task('json-v-schema-warunkowy'), answer)
    assert score == expected, detail


def test_http_forbidden_allows_authorization_label_but_not_invalid_credentials():
    task = get_task('prog-http')
    answer = ('301: Trwałe przekierowanie, np. po migracji na nową domenę.\n'
              '401: Brak uwierzytelnienia, np. klient wysyła wygasły token.\n'
              '403: Brak autoryzacji, np. zalogowany pracownik nie ma uprawnień do panelu.\n'
              '429: Za dużo żądań, np. klient przekroczył limit na minutę.')
    assert evaluate_response_b(task, answer)[0] == 1
    wrong = answer.replace('zalogowany pracownik nie ma uprawnień do panelu',
                           'klient nie podał danych logowania')
    assert evaluate_response_b(task, wrong)[0] == 0.6
