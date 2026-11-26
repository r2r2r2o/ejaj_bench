"""test_0663_static_tasks_are_tagged — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_static_tasks_are_tagged():
    """Zadania bez możliwości uruchomienia muszą być oznaczone tagiem „statyczna”,
    żeby raport nie sugerował, że były wykonane."""
    from localbench.tasks import get_tasks

    for d in ("powershell", "windbg", "winforms", "wpf", "wcf", "azure", "gcp",
              "grpc", "olap", "hurtownia", "ml", "nuget"):
        for t in get_tasks(domains=[d]):
            assert "statyczna" in t.tags, f"{t.key} bez tagu 'statyczna'"

