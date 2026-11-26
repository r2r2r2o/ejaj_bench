"""test_2085_same_rejestracje_przechodza — wyodrębnione z tests/test_shard10_f0502_di_types.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-di")


THREE_REGISTRATIONS = """```csharp
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IPaymentClient, PaymentClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));
```"""


def test_same_rejestracje_przechodza():
    assert _evaluate(TASK, THREE_REGISTRATIONS)[0] == 1.0

