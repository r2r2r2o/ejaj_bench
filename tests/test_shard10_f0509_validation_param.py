"""Regresja F0509: asp-validation — atrybuty na parametrach rekordu.

W rekordzie pozycyjnym MVC bierze metadata z parametrów konstruktora;
[property:] nie egzekwuje limitów. Wymagane [param:] + MinimumLength.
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


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_property_target_nie_przechodzi():
    assert _evaluate(TASK, PROPERTY_TARGET)[0] < 2 / 3


def test_wzorzec_ma_param_i_minimum():
    sol = TASK.solution or ""
    assert "[param:" in sol and "MinimumLength = 2" in sol
