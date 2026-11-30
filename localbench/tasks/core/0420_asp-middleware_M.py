# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=asp-middleware
# verifier_kind=exec
# execution_requirement=if_cs_compile
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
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
        key="asp-middleware", domain="csharp", level=3, lang="pl",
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
        expect="""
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
    )
]


def fill() -> None:
    register(_T)
