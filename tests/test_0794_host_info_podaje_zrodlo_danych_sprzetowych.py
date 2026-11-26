"""test_0794_host_info_podaje_zrodlo_danych_sprzetowych — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_host_info_podaje_zrodlo_danych_sprzetowych():
    """Raport musi umieć powiedzieć, KTÓRY odczyt zawiódł.

    Regresja z przebiegu 20261111-214702: nagłówek pokazywał „Sprzęt: ? |
    RAM: ? GB” bez żadnej informacji, czy zawiódł PowerShell, `wmic`, czy
    rejestr. Z samego raportu nie dało się tego zdiagnozować — trzeba było
    zgadywać albo odtwarzać środowisko. `host_info()` zwraca teraz `methods`.
    """
    from localbench import runner

    info = runner.host_info()
    assert "methods" in info
    metody = info["methods"]
    assert set(metody) == {"cpu", "ram"}, metody
    for co, metoda in metody.items():
        assert isinstance(metoda, str) and metoda, f"pusta metoda dla {co}"
    # Na Linuksie /proc jest zawsze — metoda musi to odzwierciedlać.
    import platform
    if platform.system() == "Linux":
        assert metody["cpu"] == "/proc/cpuinfo"
        assert metody["ram"] == "/proc/meminfo"

