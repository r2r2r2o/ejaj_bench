"""Regresja F0501: cs-record-pattern — zamiana etykiet X/Y nie przechodzi.

Switch zawierał wszystkie cue strukturalne mimo zamienionych osi.
Wzorzec musi być sparowany z właściwą etykietą.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-record-pattern")
SWAPPED = """```csharp
public record Point(int X, int Y);
public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    (0, _) => "on X axis",
    (_, 0) => "on Y axis",
    _ => "other",
};
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_zamienione_osie_nie_przechodza():
    assert _evaluate(TASK, SWAPPED)[0] < 2 / 3


def test_brak_galezi_nie_przechodzi():
    odp = """```csharp
public record Point(int X, int Y);
public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    _ => "other",
};
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3
