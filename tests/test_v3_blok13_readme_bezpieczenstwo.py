"""B131: opis nie obiecuje niezweryfikowanej izolacji serwera."""
from pathlib import Path

README=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf-8')
SEC=README.split('## Bezpieczeństwo i izolacja',1)[1].split('\n## ',1)[0]
START=README.split('## Szybki start',1)[1].split('\n## ',1)[0]


def test_przeglad_izolacji_nie_deklaruje_tego_czego_harness_nie_wie():
    assert 'Model **nie ma dostępu**' not in SEC
    assert 'każde zadanie zaczyna się od zera' not in SEC
    assert '**czysty kontekst**' not in SEC
    assert 'nie jest gwarancją' in SEC and 'serwera' in SEC
    assert '/api/v0/chat/completions' in SEC
    assert '--jobs' in SEC and 'reset_context_per_task' in SEC


def test_rownolegly_reset_dotyczy_harnessu_nie_stanu_serwera():
    assert 'serwer **nie**\nczyści kontekstu' not in START
    assert 'harness' in START and 'pomija' in START
    assert 'nie dowodzi' in ' '.join(START.lower().split())


def test_pozostaly_tmp_moze_miec_dane_i_byc_aktywny():
    assert 'pliki tymczasowe mogą zawierać' in README
    assert 'aktywn' in README.split('pliki tymczasowe mogą zawierać',1)[1][:600]
