"""test_2117_gole_sufiksy_nie_przechodza — wyodrębnione z tests/test_shard10_f0510_migration_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-ef-migration")


def test_gole_sufiksy_nie_przechodza():
    odp = TASK.solution.replace("dotnet ef migrations add", "migrations add")
    assert _evaluate(TASK, odp)[0] < 2 / 3

