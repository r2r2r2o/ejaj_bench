"""Doprecyzowanie pytań bez zmiany funkcji oceniania ani wyników historycznych."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


DANE = {
    'bash-v-set-e': {'old_sha': 'bc30da33ba6e36506d019e1ac5c8c0dda8c592155615b577d8e85caac110834f',
        'level': 5, 'scores': [('', 0.0), ('Nie wiem.', 0.0),
            ('if && || pipefail potok ostatni subshell inherit', 1.0),
            ('W potoku błąd zawsze ginie.', 1/7)]},
    'hurtownia-v-zmiana-wymiaru': {'old_sha': '760b5a26d326950c7aaf408781428f1f48056839527b20b4894c8db08d193024',
        # karta 541 (core-v1): osobny punkt za odpowiedź na drugie pytanie, a sama lista haseł nie deklaruje adresu
        'level': 5, 'scores': [('', 0.0), ('Nie wiem.', 0.0),
            ('Raport historyczny pokaże adres A; klucz wskazuje snapshot. Gdyby nadpisano, zmieniłby się aktualny adres.', 0.5),
            ('Adres A klucz historyczny nadpis bieżąc', 0.0)]},
}


@pytest.mark.parametrize('key', DANE)
def test_oceny_na_stalych_wejsciach_i_poziom_bez_zmiany(key):
    t = get_task(key); d = DANE[key]
    assert hashlib.sha256(t.prompt.encode()).hexdigest() != d['old_sha']
    assert t.level == d['level']
    assert [(text, _evaluate(t, text, cs_compile=False)[0]) for text, _ in d['scores']] == d['scores']


def test_pytanie_bash_nie_zaklada_ze_kazdy_taki_potok_maskuje():
    t = get_task('bash-v-set-e')
    assert 'nie zawsze' in t.prompt.lower()
    assert 'kiedy' in t.prompt.lower()
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0


def test_historyczny_raport_i_odrebna_aktualna_klasyfikacja():
    t = get_task('hurtownia-v-zmiana-wymiaru')
    assert 'na dzień sprzedaży' in t.prompt.lower() and 'wskazanym wierszem' in t.prompt.lower()
    assert 'aktualnego adresu' in t.prompt.lower()
    assert _evaluate(t, t.prompt, cs_compile=False)[0] < 2/3
    assert 'bez nadpisywania' in t.solution.lower()
    assert 'niezgodn' in t.solution.lower()
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0


@pytest.mark.parametrize('key', DANE)
def test_publiczny_manifest_spec_v3_zgodny(key):
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    saved = manifest['tasks'][key]
    assert TaskSpec.from_task(get_task(key), source_path=saved['source_path']).to_public_dict() == saved


def test_dwa_stale_przypadki_bash_pipefail_rozny_kontekst():
    """Tylko lokalny Bash i zaufane stałe, bez odpowiedzi modelu."""
    bash = shutil.which('bash')
    if not bash:
        pytest.skip('brak bash')
    fail = "set -euo pipefail; printf 'x\\n' | while read -r x; do false; done; echo AFTER"
    handled = "set -euo pipefail; if printf 'x\\n' | while read -r x; do false; true; done; then echo AFTER; fi"
    a = subprocess.run([bash, '-c', fail], capture_output=True, text=True, timeout=5)
    b = subprocess.run([bash, '-c', handled], capture_output=True, text=True, timeout=5)
    assert a.returncode != 0 and 'AFTER' not in a.stdout
    assert b.returncode == 0 and 'AFTER' in b.stdout
