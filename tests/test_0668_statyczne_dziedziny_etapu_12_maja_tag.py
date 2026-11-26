"""test_0668_statyczne_dziedziny_etapu_12_maja_tag — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_statyczne_dziedziny_etapu_12_maja_tag():
    """Power BI, SOAP, WebForms itd. nie mają toolchaina - muszą być jawnie oznaczone."""
    from localbench.tasks import get_tasks

    # `wzorce` (wzorce projektowe) jest statyczne, ale od etapu 13 dzieli domenę z zadaniami
    # o wykrywaniu wzorców w danych — te nie dotyczą kodu, więc tagu nie mają.
    statyczne = ["soap", "webforms", "mvvm", "powerbi", "vbnet", "nhibernate",
                 "orm", "entityframework", "android", "androidsdk", "docker", "kubernetes"]
    for d in statyczne:
        zadania = get_tasks(domains=[d])
        bez = [t.key for t in zadania if "statyczna" not in (t.tags or [])]
        assert not bez, f"{d}: brak tagu statyczna -> {bez}"

