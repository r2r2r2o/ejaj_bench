"""test_0818_brak_pakietu_w_srodowisku_to_pominiecie_nie_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMError
from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_brak_pakietu_w_srodowisku_to_pominiecie_nie_zero(monkeypatch):
    """Brak pakietu wymaganego przez zadanie to wina środowiska, nie modelu.

    Zmierzone w `bench-20261112-123120`: 3 zadania `dane-pandas-*` dostały 0,
    bo na maszynie nie było pandas — choć kod modelu był poprawny i import
    wymagany wprost przez `test_code`. Ten sam fałszywy zer co `preexec_fn`
    (B.2k2), tylko w warstwie Pythona.

    Rozróżnienie jest istotne: `ModuleNotFoundError` na moduł SPOZA listy
    (np. literówka w kodzie modelu) musi dalej być zerem — to błąd modelu.
    """
    from localbench.quality import LLMError, _brak_zaleznosci, _evaluate
    from localbench.tasks import get_tasks

    # 1) rozpoznanie: znane zależności tak, nieznane nie
    assert _brak_zaleznosci("ModuleNotFoundError: No module named 'pandas'") == "pandas"
    assert _brak_zaleznosci("ModuleNotFoundError: No module named 'numpy.core'") == "numpy"
    assert _brak_zaleznosci("ModuleNotFoundError: No module named 'moj_wymyslony'") is None
    assert _brak_zaleznosci("AssertionError: 5 != 3") is None

    # 2) cała ścieżka: brak pandas -> LLMError (pominięte), nie 0.0
    zad = [t for t in get_tasks() if t.key == "dane-pandas-sprzedaz"][0]
    import localbench.quality as q
    from localbench import sandbox

    # Obie próby podstawiają _run_python; nie uruchamiamy kodu na hoście.
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)

    oryginal = q._run_python
    q._run_python = lambda *a, **k: {
        "passed": False, "safe": True,
        "output": "Traceback (most recent call last):\nModuleNotFoundError: No module named 'pandas'",
    }
    try:
        _evaluate(zad, "```python\nimport pandas as pd\n```")
    except LLMError as exc:
        assert "INFRASTRUKTURA" in str(exc) and "pandas" in str(exc)
    else:
        raise AssertionError("brak pandas policzony jako zero modelu")
    finally:
        q._run_python = oryginal

    # 3) literówka modelu w imporcie NIE jest pominięciem — to jego błąd
    q._run_python = lambda *a, **k: {
        "passed": False, "safe": True,
        "output": "ModuleNotFoundError: No module named 'pandasx'",
    }
    try:
        wynik = _evaluate(zad, "```python\nimport pandasx\n```")
        assert wynik[0] == 0.0, "błąd modelu przepuszczony jako pominięcie"
    finally:
        q._run_python = oryginal

