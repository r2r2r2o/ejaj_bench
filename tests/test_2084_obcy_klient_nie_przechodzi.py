"""test_2084_obcy_klient_nie_przechodzi — wyodrębnione z tests/test_shard10_f0502_di_types.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-di")


WRONG_CLIENT = """```csharp
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IWrongClient, WrongClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));
```"""


def test_obcy_klient_nie_przechodzi():
    assert _evaluate(TASK, WRONG_CLIENT)[0] < 2 / 3

