"""test_2059_sam_precheck_nie_przechodzi — wyodrębnione z tests/test_shard10_f0496_async_token_wiring.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-async")


PRECHECK_ONLY = """```csharp
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    ct.ThrowIfCancellationRequested();
    return await client.GetStringAsync(url).ConfigureAwait(false);
}
```"""


def test_sam_precheck_nie_przechodzi():
    assert _evaluate(TASK, PRECHECK_ONLY)[0] < 2 / 3

