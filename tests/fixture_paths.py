"""Ścieżki do wersjonowanych danych testów, niezależne od katalogu roboczego."""
from pathlib import Path


TEST_DATA = Path(__file__).resolve().parents[1] / 'JSONdata' / 'test_data'
FIXTURES = TEST_DATA / 'fixtures'
