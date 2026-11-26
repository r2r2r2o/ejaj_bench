"""test_2105_wariant_if_przechodzi — wyodrębnione z tests/test_shard10_f0507_controller_branch.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-controller")


def test_wariant_if_przechodzi():
    odp = TASK.solution.replace("return task is null ? NotFound() : Ok(task);",
                                "if (task is null) return NotFound(); return Ok(task);")
    assert _evaluate(TASK, odp)[0] == 1.0

