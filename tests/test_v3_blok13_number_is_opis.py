"""Dokumentacja reguł jest osobna od merytorycznej poprawności wyniku."""
from pathlib import Path
import pytest


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_readme_number_is_roznicuje_zasieg_domyslny_i_cala_odpowiedz():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    assert 'ostatnią linię z liczbą oraz ewentualny krótki pierwszy wiersz' in text
    assert '`use_last=True`' in text
    assert 'ostatniej etykiecie z liczbą' in text
