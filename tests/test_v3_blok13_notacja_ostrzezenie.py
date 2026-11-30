"""Ograniczenia notacji są jawne; test nie akceptuje ich jako pożądanych."""
from pathlib import Path
import pytest


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_readme_odroznia_ograniczenia_spojnosci_score_i_sondy():
    readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
    assert 'notacja wykładnicza w odpowiedzi B' in readme
    assert 'nie naprawia ani spójności, ani oceny B' in readme
    assert 'fałszywy punkt' in readme
    assert '`numbers` może odczytać `-0,125` jako −125' in readme
