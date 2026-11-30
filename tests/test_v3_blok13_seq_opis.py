"""Opis ograniczenia sekwencji nie nadaje oceny odpowiedzi."""
from pathlib import Path

import pytest
from localbench.tasks._internal.ext import seq, _seq_groups


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_docstring_nie_gwarantuje_poprawnej_konkluzji():
    assert 'nie gwarantuje poprawnej konkluzji' in seq.__doc__
    assert 'osobne listy wariantów' in _seq_groups.__doc__


def test_readme_ostrzega_o_danych_i_wczesniejszej_probie():
    readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
    assert 'może nagrodzić poprawną sekwencję z danych mimo błędnej końcowej odpowiedzi' in readme
    assert 'lub odrzucić poprawną końcową macierz po wcześniejszej błędnej próbie' in readme
