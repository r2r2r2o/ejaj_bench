"""Dokumentacja ograniczeń, nie aprobata błędnych wyników numerycznych."""
import pytest
from localbench.logo import run_logo


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_docstring_nie_obiecuje_braku_wyjatkow_ani_finitywnosci():
    assert 'Nie gwarantuje braku wyjątków' in run_logo.__doc__
    assert 'nie gwarantuje skończoności' in run_logo.__doc__
