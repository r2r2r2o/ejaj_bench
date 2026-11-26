"""test_0669_realne_dziedziny_nie_sa_statyczne — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_realne_dziedziny_nie_sa_statyczne():
    """Kotlin, PostgreSQL i SQLite są naprawdę uruchamiane - nie mogą być tagowane statycznie."""
    from localbench.tasks import get_tasks

    # Wyjątki są świadome: (1) RLS w PGlite działa jak superuser, więc efektu nie
    # sprawdzimy wykonaniem; (2) pytania o afinację typu i pułapkę :memory: dotyczą
    # mechaniki, nie wyniku zapytania. Reszta MUSI być wykonywana.
    dozwolone_statyczne = {"pg-rls-statycznie", "sqlite-afinacja", "sqlite-pulapka-persystencja"}
    for d in ("kotlin", "postgres", "sqlite"):
        zadania = get_tasks(domains=[d])
        oznaczone = {t.key for t in zadania if "statyczna" in (t.tags or [])}
        assert oznaczone <= dozwolone_statyczne, f"{d}: {oznaczone - dozwolone_statyczne}"
        wykonawcze = [t for t in zadania if t.kind in ("kotlin", "postgres", "sql")]
        assert len(wykonawcze) >= 2, f"{d}: za mało zadań z realnym wykonaniem"

