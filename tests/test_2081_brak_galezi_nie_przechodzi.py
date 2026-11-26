"""test_2081_brak_galezi_nie_przechodzi — wyodrębnione z tests/test_shard10_f0501_record_axes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-record-pattern")


def test_brak_galezi_nie_przechodzi():
    odp = """```csharp
public record Point(int X, int Y);
public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    _ => "other",
};
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3

