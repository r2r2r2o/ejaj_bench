"""Regresja F0496: cs-async — sam precheck to nie propagacja anulowania.

ThrowIfCancellationRequested tuż przed jednoargumentowym GetStringAsync
nigdy nie obserwuje ct później; token musi dotrzeć do wiszącego I/O.
Sam precheck tnie do 0.5.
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


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_sam_precheck_nie_przechodzi():
    assert _evaluate(TASK, PRECHECK_ONLY)[0] < 2 / 3


def test_getasync_z_tokenem_przechodzi():
    odp = """```csharp
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    var resp = await client.GetAsync(url, ct).ConfigureAwait(false);
    return await resp.Content.ReadAsStringAsync().ConfigureAwait(false);
}
```"""
    assert _evaluate(TASK, odp)[0] == 1.0
