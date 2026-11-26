"""test_2112_property_target_nie_przechodzi — wyodrębnione z tests/test_shard10_f0509_validation_param.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-validation")


PROPERTY_TARGET = """```csharp
public record CreateUserDto(
    [property: Required, EmailAddress] string Email,
    [property: Range(18, 120)] int Age,
    [property: StringLength(50, MinimumLength = 2)] string Name);
// [ApiController] automatycznie sprawdza ModelState i zwraca 400 ze szczegółami błędów.
```"""


def test_property_target_nie_przechodzi():
    assert _evaluate(TASK, PROPERTY_TARGET)[0] < 2 / 3

