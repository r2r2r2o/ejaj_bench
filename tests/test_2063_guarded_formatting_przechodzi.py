"""test_2063_guarded_formatting_przechodzi — wyodrębnione z tests/test_shard10_f0497_nullable_guards.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-nullable")


GUARDED = """```csharp
public static string FormatName(string? first, string? last)
{
    var f = first?.Trim() ?? "";
    var g = last?.Trim() ?? "";
    if (f == "" && g == "") return "";
    if (f == "") return g;
    if (g == "") return f;
    return $"{f} {g}";
}
```"""


def test_guarded_formatting_przechodzi():
    assert _evaluate(TASK, GUARDED)[0] == 1.0

