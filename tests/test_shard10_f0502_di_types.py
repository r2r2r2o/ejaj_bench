"""Regresja F0502: cs-di — liczą się typy w rejestracjach, nie konsument.

AddHttpClient z obcym interfejsem dawał 1.0, a same 3 rejestracje bez
słowa „options" tylko 0.8. Wymagane: para IEmailSender+SmtpEmailSender,
IPaymentClient w AddHttpClient, sekcja AppSettings w Configure.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-di")
WRONG_CLIENT = """```csharp
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IWrongClient, WrongClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));
```"""
THREE_REGISTRATIONS = """```csharp
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IPaymentClient, PaymentClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_obcy_klient_nie_przechodzi():
    assert _evaluate(TASK, WRONG_CLIENT)[0] < 2 / 3


def test_same_rejestracje_przechodza():
    assert _evaluate(TASK, THREE_REGISTRATIONS)[0] == 1.0
