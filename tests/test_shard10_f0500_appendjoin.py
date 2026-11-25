"""Regresja F0500: cs-stringbuilder — AppendJoin bez pętli przechodzi.

AppendJoin(char, IEnumerable) na pustym builderze daje pusty wynik dla
pustej sekwencji; prompt nie wymaga pętli ani jawnego guarda. Separator
nadal wymagany.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-stringbuilder")
APPENDJOIN = """```csharp
public static string JoinNumbers(int[] numbers)
{
    var sb = new StringBuilder();
    sb.AppendJoin(',', numbers);
    return sb.ToString();
}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_appendjoin_przechodzi():
    assert _evaluate(TASK, APPENDJOIN)[0] == 1.0


def test_konkatenacja_nie_przechodzi():
    odp = """```csharp
public static string JoinNumbers(int[] numbers)
{
    string s = "";
    foreach (var n in numbers) s += n + ",";
    return s;
}
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3
