# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-di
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
"""cs-di — Dependency Injection: rejestracja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_di_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0502: liczą się TYPY w rejestracjach (para serwis+implementacja,
    # właściwy interfejs klienta, sekcja konfiguracji) — nie konsument.
    body = text or ''
    base = cs_static(
        required=[r'AddScoped\s*<\s*IEmailSender\s*,\s*SmtpEmailSender',
                  r'AddHttpClient\s*<\s*IPaymentClient',
                  r'Configure\s*<\s*AppSettings\s*>\s*\([^)]*GetSection\s*\(\s*"AppSettings"',
                  r'builder\.Services'],
    )(text, reference)
    ok = [re.search(r'AddScoped\s*<\s*IEmailSender\s*,\s*SmtpEmailSender', body),
          re.search(r'AddHttpClient\s*<\s*IPaymentClient', body),
          re.search(r'Configure\s*<\s*AppSettings\s*>\s*\([^)]*GetSection\s*\(\s*"AppSettings"', body)]
    if not all(ok):
        return min(base[0], 0.5), base[1] + ' | rejestracja bez właściwych typów/sekcji'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-di", domain="csharp", level=2, lang="pl",
        title="Dependency Injection: rejestracja",
        prompt=(
            "W `Program.cs` (minimal hosting) zarejestruj: interfejs `IEmailSender` z implementacją "
            "`SmtpEmailSender` (scoped), `HttpClient` dla `IPaymentClient` (typed client) oraz `IOptions<AppSettings>` "
            "z sekcji konfiguracji. Napisz odpowiednie wywołania.\n" + CS_ONLY
        ),
        max_tokens=1250, kind="cs",
        evaluator=_cs_di_static,
        solution="""
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IPaymentClient, PaymentClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));

// AppSettings jest wstrzykiwane przez IOptions<T> — tak wygląda użycie rejestracji:
public sealed class NotificationService
{
    private readonly AppSettings _options;
    public NotificationService(IOptions<AppSettings> options) => _options = options.Value;
}
""",
        expect="""
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IPaymentClient, PaymentClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));

// AppSettings jest wstrzykiwane przez IOptions<T> — tak wygląda użycie rejestracji:
public sealed class NotificationService
{
    private readonly AppSettings _options;
    public NotificationService(IOptions<AppSettings> options) => _options = options.Value;
}
""",
    )
]


def fill() -> None:
    register(_T)
