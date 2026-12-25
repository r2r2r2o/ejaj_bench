"""Wąska korekta wzorców, bez zmiany pytań i scorerów; bez modeli/sieci."""
import hashlib
import json
from pathlib import Path
import re

import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution


DANE = {
    'wzorce-v-singleton-w-testach-rownoleglych': {
        'prompt_sha': '0d5428df85b8f38516f49b01768d707ea9d7782b18fbf39bf8d4b8f9880ae627',
        'old_solution_sha': 'a26b366c6f5e393438d685169a2046cb4b8a0b92c3a0b91cb778db80c2ac8b69',
        'expect': 'Współdzielony stan singletona + kolejność testów = zależność. Wstrzykiwanie zależności i świeża instancja na test.',
        'level': 5,
        # Karta 215 (rozszerzenie core-v1 188–237) świadomie zmieniła scorer: wyliczanka nie dostaje już 1,0,
        # a poprawka wymaga wstrzykiwania z dopełnieniem albo osobnej instancji na test.
        'samples': [('', 0.0), ('Testy działają, ale stan globalny prowadzi do kolejności i zanieczyszczenia. Wstrzykiwanie i izolacja każdej instancji.', 0.5), ('Brak pewności, stan zmienny może nie istnieć.', 0.0), ('stan kolejność ślad wstrzykiwanie izolacja', 0.0)],
    },
    'yaml-safe-load': {
        'prompt_sha': '42bc0da7b297892f84e66901b7d8cf858d89a22d836712dabe6041a89f87515f',
        'old_solution_sha': '3008f484e6d83ab1f1eb818bebee64ab638a49df8481fe3b202a0e601e1bc518',
        'expect': 'yaml.load może tworzyć obiekty Pythona; safe_load = tylko typy; billion laughs = rozwinięcie aliasów',
        'level': 3,
        # Karta z partii 1120–1194 ma trzy kryteria: wyliczanka nie mówi, co groziło bez jawnego loadera.
        'samples': [('', 0.0), ('SafeLoader ogranicza typy; FullLoader, TypeError, aliasy i limit rozmiaru w PyYAML 6, obiekty.', 2 / 3), ('safe_load zapewnia zupełne bezpieczeństwo przed każdą bombą.', 0.0), ('Nie wiem.', 0.0)],
    },
}
DANE['en-u-register-shift'] = {
    'prompt_sha': '8e7136fe0d14e79621dfc8d72293b9d3cc9bc2037d6110d6e321f403a876e796',
    'old_solution_sha': 'f40246d32fe6ed9948bcc6fbc656f52bce7e47ee883b19c38e1c88c497a76522',
    'expect': 'Dear/I am writing, could you please, as soon as possible, bez kinda/like, bez kontrakcji.',
    'level': 6,
    'samples': [('', 0.0), ('Dear Sir, could you please send the report as soon as possible? Usunięto kinda, like, hey; bez kontrakcji, formalny ton.', 1.0), ('Nie wiem.', 0.0), ('Dear could you as soon as possible kinda kontrakcj formaln', 1.0)],
}


@pytest.mark.parametrize('key', DANE)
def test_stale_pytanie_poziom_expect_i_wybrane_wyniki_scorera(key):
    """Próbka nie dowodzi równości scorera dla wszystkich możliwych wejść."""
    task = get_task(key)
    baseline = DANE[key]
    assert hashlib.sha256(task.prompt.encode()).hexdigest() == baseline['prompt_sha']
    assert task.expect == baseline['expect'] and task.level == baseline['level']
    assert [(text, _evaluate(task, text, cs_compile=False)[0]) for text, _ in baseline['samples']] == baseline['samples']
    assert hashlib.sha256(task.solution.encode()).hexdigest() != baseline['old_solution_sha']
    assert reference_solution(task) == task.solution


def test_singleton_opisuje_izolacje_i_ograniczenie_samego_resetu():
    task = get_task('wzorce-v-singleton-w-testach-rownoleglych')
    text = task.solution.lower()
    assert 'hipotez' in text
    assert 'sam reset' in text and 'równoległ' in text
    assert 'wstrzykiwa' in text and ('izolacj' in text or 'izolowan' in text)
    assert _evaluate(task, task.solution, cs_compile=False)[0] == 1.0


def test_yaml_wzorzec_jest_ostrozny_i_wymienia_ograniczenia_zasobow():
    task = get_task('yaml-safe-load')
    text = task.solution.lower()
    assert 'safeloader' in text and 'fullloader' in text and 'unsafeloader' in text
    assert 'timestamp' in text and 'również' in text
    assert 'sam safe' in text and 'alias' in text and 'czas' in text and 'pamię' in text
    assert len(re.findall(r'[.!?](?=\s|$)', task.solution)) <= 4
    assert _evaluate(task, task.solution, cs_compile=False)[0] == 1.0


def test_yaml_6_loader_zachowanie_jednej_lokalnej_instalacji():
    """Przykłady różnic, nie dowód bezpieczeństwa ani przyszłych wersji."""
    yaml = pytest.importorskip('yaml')
    if str(yaml.__version__).split('.')[0] != '6':
        pytest.skip('charakterystyka ograniczona do PyYAML 6')
    snippet = 'value: 2020-01-02'
    assert type(yaml.load(snippet, Loader=yaml.SafeLoader)['value']) is type(yaml.load(snippet, Loader=yaml.FullLoader)['value'])
    snippet = 'value: !!python/tuple [1, 2]'
    with pytest.raises(yaml.constructor.ConstructorError):
        yaml.load(snippet, Loader=yaml.SafeLoader)
    assert yaml.load(snippet, Loader=yaml.FullLoader)['value'] == (1, 2)


def test_formalny_mail_opisuje_tylko_zmiany_wystepujace_w_oryginale():
    task = get_task('en-u-register-shift')
    solution = task.solution.lower()
    assert "i'm" not in task.prompt.lower()
    assert "i'm" not in solution  # unikamy fałszywego przykładu jako zmiany oryginału
    assert 'oryginale nie było kontrakcji' in solution
    assert 'as soon as possible' in solution and 'could you please' in solution
    assert _evaluate(task, task.solution, cs_compile=False)[0] == 1.0


@pytest.mark.parametrize('key', DANE)
def test_manifest_spec_v3_bez_zmian_expected_i_pola_publiczne(key):
    """Kontrola trzech wpisów, nie walidacja całego manifestu ani przecieków."""
    from localbench.v3.spec import TaskSpec
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    saved = manifest['tasks'][key]
    actual = TaskSpec.from_task(get_task(key), source_path=saved['source_path']).to_public_dict()
    assert actual == saved
