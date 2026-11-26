"""test_2077_konkatenacja_nie_przechodzi — wyodrębnione z tests/test_shard10_f0500_appendjoin.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-stringbuilder")


def test_konkatenacja_nie_przechodzi():
    odp = """```csharp
public static string JoinNumbers(int[] numbers)
{
    string s = "";
    foreach (var n in numbers) s += n + ",";
    return s;
}
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3

