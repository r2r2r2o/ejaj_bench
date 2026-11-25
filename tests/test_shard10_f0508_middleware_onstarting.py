"""Regresja F0508: asp-middleware — nagłówek przez OnStarting przed next.

Zapis po `await _next` jest nieważny, gdy downstream zatwierdził nagłówki.
Wzorzec mierzy czas-do-nagłówków; stary zapis po next tnie do 0.5.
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


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_zapis_po_next_nie_przechodzi():
    assert _evaluate(TASK, AFTER_NEXT)[0] < 2 / 3


def test_wzorzec_uzywa_onstarting():
    assert "OnStarting" in (TASK.solution or "")
