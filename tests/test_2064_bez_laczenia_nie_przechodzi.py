"""test_2064_bez_laczenia_nie_przechodzi — wyodrębnione z tests/test_shard10_f0497_nullable_guards.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-nullable")


def test_bez_laczenia_nie_przechodzi():
    odp = """```csharp
public static string FormatName(string? first, string? last)
{
    return first?.Trim() ?? "";
}
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3

