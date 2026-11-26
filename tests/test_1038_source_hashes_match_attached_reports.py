"""test_1038_source_hashes_match_attached_reports — wyodrębnione z tests/test_rejestr_zadan_01_07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import hashlib
import pytest
import json

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())


def test_source_hashes_match_attached_reports(registry):
    for name,expected in registry['summary']['source_sha256'].items():
        path=Path('/home/user/uploads')/name
        if not path.exists():pytest.skip('źródłowe załączniki niedostępne')
        assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,name

