"""Regresja F0498: cs-equals — równość wyznaczają Name I Age.

Implementacja ignorująca Age przechodziła bramki strukturalne i była
niezgodna ze wzorcem dla równych imion przy różnym wieku. Prompt jawnie
stanowi politykę równości; Age musi być w Equals i GetHashCode.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-equals")
IGNORES_AGE = """```csharp
public sealed class Person : IEquatable<Person>
{
    public string Name { get; }
    public int Age { get; }
    public Person(string name, int age) { Name = name; Age = age; }
    public bool Equals(Person? other) => other is not null && Name == other.Name;
    public override bool Equals(object? obj) => Equals(obj as Person);
    public override int GetHashCode() => HashCode.Combine(Name);
    public static bool operator ==(Person? a, Person? b) => Equals(a, b);
    public static bool operator !=(Person? a, Person? b) => !Equals(a, b);
}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_ignores_age_nie_przechodzi():
    assert _evaluate(TASK, IGNORES_AGE)[0] < 2 / 3


def test_prompt_stanowi_politke_rownosci():
    assert "OBA pola" in (TASK.prompt or "") and "Age" in (TASK.prompt or "")
