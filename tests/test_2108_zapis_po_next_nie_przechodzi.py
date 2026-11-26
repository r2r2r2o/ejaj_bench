"""test_2108_zapis_po_next_nie_przechodzi — wyodrębnione z tests/test_shard10_f0508_middleware_onstarting.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-middleware")


AFTER_NEXT = """```csharp
public sealed class TimingMiddleware
{
    private readonly RequestDelegate _next;
    public TimingMiddleware(RequestDelegate next) => _next = next;
    public async Task InvokeAsync(HttpContext context)
    {
        var sw = Stopwatch.StartNew();
        await _next(context);
        sw.Stop();
        context.Response.Headers["X-Elapsed-Ms"] = sw.ElapsedMilliseconds.ToString();
    }
}
builder.Services.AddScoped<IMyService, MyService>();
app.UseMiddleware<TimingMiddleware>();
```"""


def test_zapis_po_next_nie_przechodzi():
    assert _evaluate(TASK, AFTER_NEXT)[0] < 2 / 3

