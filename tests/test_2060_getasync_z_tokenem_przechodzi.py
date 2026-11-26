"""test_2060_getasync_z_tokenem_przechodzi — wyodrębnione z tests/test_shard10_f0496_async_token_wiring.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-async")


def test_getasync_z_tokenem_przechodzi():
    odp = """```csharp
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    var resp = await client.GetAsync(url, ct).ConfigureAwait(false);
    return await resp.Content.ReadAsStringAsync().ConfigureAwait(false);
}
```"""
    assert _evaluate(TASK, odp)[0] == 1.0

