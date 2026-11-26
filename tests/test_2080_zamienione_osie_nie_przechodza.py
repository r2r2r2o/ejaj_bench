"""test_2080_zamienione_osie_nie_przechodza — wyodrębnione z tests/test_shard10_f0501_record_axes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-record-pattern")


SWAPPED = """```csharp
public record Point(int X, int Y);
public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    (0, _) => "on X axis",
    (_, 0) => "on Y axis",
    _ => "other",
};
```"""


def test_zamienione_osie_nie_przechodza():
    assert _evaluate(TASK, SWAPPED)[0] < 2 / 3

