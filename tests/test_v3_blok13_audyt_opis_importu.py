"""Opis audytu nie powinien obiecywać niewykonania kodu importu."""
from tools import v3_audyt


def test_docstring_rozroznia_import_i_wykonanie_odpowiedzi():
    text = v3_audyt.__doc__
    assert 'import repo wykonuje kod importowanych modulow' in text
    assert 'nie uruchamia odpowiedzi modeli' in text
    assert 'wskazany plik wynikowy moze zostac nadpisany' in text
