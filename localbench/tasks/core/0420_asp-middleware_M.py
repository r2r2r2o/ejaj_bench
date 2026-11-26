"""asp-middleware — ASP.NET Core: middleware i DI

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _asp_middleware(text: str, reference: str = '') -> tuple[float, str]:
    # F0508: nagłówek PO `await _next` jest nieważny, gdy downstream
    # zatwierdził odpowiedź — mierzymy czas do nagłówków przez OnStarting
    # zarejestrowane PRZED next.
    body = text or ''
    base = cs_static(
        required=[r"RequestDelegate", r"InvokeAsync|Invoke\s*\(",
                  r"Stopwatch", r"X-Elapsed-Ms",
                  r"AddScoped\s*<\s*IMyService"],
        required_any=[r"app\.UseMiddleware", r"Response\.Headers"],
    )(text, reference)
    m_on = re.search(r'OnStarting', body)
    m_next = re.search(r'await\s+_next\s*\(', body)
    if m_on is None or (m_next is not None and m_on.start() > m_next.start()):
        return min(base[0], 0.5), base[1] + ' | brak OnStarting przed next (nagłówek po commicie)'
    return base

_T: list[Task] = [
    Task(
        key="asp-middleware", domain="csharp", difficulty=3, lang="pl",
        title="ASP.NET Core: middleware i DI",
        prompt=(
            "Napisz middleware ASP.NET Core, który mierzy czas żądania i dodaje nagłówek `X-Elapsed-Ms`. "
            "Zarejestruj go w `Program.cs` oraz zarejestruj `IMyService` jako scoped.\n"
            "Zwróć tylko kod w ```csharp."
        ),
        max_tokens=1600, kind="cs",
        evaluator=_asp_middleware,
        solution="""
public sealed class TimingMiddleware
{
    private readonly RequestDelegate _next;
    public TimingMiddleware(RequestDelegate next) => _next = next;

    public async Task InvokeAsync(HttpContext context)
    {
        var sw = Stopwatch.StartNew();
        // Nagłówek trzeba podpiąć PRZED next: po `await _next` downstream
        // mógł już wysłać nagłówki (commit) i późniejszy zapis nie zadziała.
        // Mierzymy więc czas DO NAGŁÓWKÓW (time-to-headers).
        context.Response.OnStarting(() =>
        {
            context.Response.Headers["X-Elapsed-Ms"] = sw.ElapsedMilliseconds.ToString();
            return Task.CompletedTask;
        });
        await _next(context);
    }
}

// Program.cs
builder.Services.AddScoped<IMyService, MyService>();
app.UseMiddleware<TimingMiddleware>();
""",
        expect="RequestDelegate + Stopwatch + AddScoped",
    )
]


def fill() -> None:
    register(_T)
