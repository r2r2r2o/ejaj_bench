"""Dokumentacja nie utożsamia JSON Schema z lokalnym kontraktem A."""
from pathlib import Path


def test_readme_opisuje_zakres_i_ostrzejsza_walidacje():
    readme=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    assert 'nie koduje\nzakresu pewności ani niepustego stringa' in readme
    assert 'postwalidacja dodatkowo odrzuca wartości poza tym zakresem i puste lub białe' in readme
    assert 'schematem nie gwarantuje zgodności z całym protokołem' in readme
