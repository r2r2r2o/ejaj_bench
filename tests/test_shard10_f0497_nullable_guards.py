"""Regresja F0497: cs-nullable — guard-formatting bez Join/Where przechodzi.

Trim obu stron, koalescencja do pustego i guard każdego braku przed
interpolacją pokrywa wszystkie 4 przypadki obecności — Join nie jest
wymagany przez prompt.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-nullable")
GUARDED = """```csharp
public static string FormatName(string? first, string? last)
{
    var f = first?.Trim() ?? "";
    var g = last?.Trim() ?? "";
    if (f == "" && g == "") return "";
    if (f == "") return g;
    if (g == "") return f;
    return $"{f} {g}";
}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_guarded_formatting_przechodzi():
    assert _evaluate(TASK, GUARDED)[0] == 1.0


def test_bez_laczenia_nie_przechodzi():
    odp = """```csharp
public static string FormatName(string? first, string? last)
{
    return first?.Trim() ?? "";
}
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3
