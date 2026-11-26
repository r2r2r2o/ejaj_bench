"""test_2076_appendjoin_przechodzi — wyodrębnione z tests/test_shard10_f0500_appendjoin.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-stringbuilder")


APPENDJOIN = """```csharp
public static string JoinNumbers(int[] numbers)
{
    var sb = new StringBuilder();
    sb.AppendJoin(',', numbers);
    return sb.ToString();
}
```"""


def test_appendjoin_przechodzi():
    assert _evaluate(TASK, APPENDJOIN)[0] == 1.0

