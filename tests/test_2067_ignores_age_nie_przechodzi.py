"""test_2067_ignores_age_nie_przechodzi — wyodrębnione z tests/test_shard10_f0498_equals_age.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_ignores_age_nie_przechodzi():
    assert _evaluate(TASK, IGNORES_AGE)[0] < 2 / 3

