"""test_0795_raport_mowi_ktory_odczyt_sprzetu_zawiodl — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_mowi_ktory_odczyt_sprzetu_zawiodl():
    """Gdy CPU/RAM są nieznane, nagłówek ma wskazać poziom fallbacku."""
    from localbench.report import write_markdown

    dane = {
        "meta": {
            "started": "t", "finished": "t", "layers": ["quality"], "version": "1.0.0",
            "host": {
                "platform": "Windows-11", "cpu_count": 12, "cpu_model": "", "ram_gb": None,
                "methods": {"cpu": "brak (powershell/wmic/winreg zawiodły)",
                            "ram": "brak (powershell/kernel32 zawiodły)"},
            },
        },
        "models": [],
    }
    import pathlib as _pathlib

    tekst = _pathlib.Path(write_markdown(dane, "/tmp/_t_host.md")).read_text(encoding="utf-8")
    assert "Nie udało się odczytać danych sprzętowych" in tekst
    assert "winreg" in tekst and "kernel32" in tekst
    # przy udanym odczycie nie ma ostrzeżenia (nie zaśmiecamy normalnego raportu)
    assert "cpu: /proc/cpuinfo" not in tekst

