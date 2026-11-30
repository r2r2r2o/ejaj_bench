# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-equals
# verifier_kind=exec
# execution_requirement=if_cs_compile
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""cs-equals — Pułapka: Equals vs ==

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_equals_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0498: równość wyznaczają OBA pola (prompt) — Age musi wystąpić
    # w ciele Equals i w GetHashCode, nie tylko w deklaracji.
    body = text or ''
    eq = re.search(r'Equals\s*\([^)]*\)\s*(=>|{)', body)
    eq_age = eq is not None and 'age' in body[eq.end():eq.end() + 300].lower()
    gh = re.search(r'GetHashCode\s*\(\s*\)\s*(=>|{)', body)
    gh_age = gh is not None and 'age' in body[gh.end():gh.end() + 200].lower()
    base = cs_static(
        required=[r"IEquatable<Person>", r"public\s+override\s+bool\s+Equals",
                  r"GetHashCode", r"operator\s*==\s*\(Person", r"operator\s*!=\s*\(Person"],
        required_any=[r"ReferenceEquals", r"is\s+not", r"HashCode\.Combine", r"StringComparison"],
    )(text, reference)
    if not (eq_age and gh_age):
        return min(base[0], 0.5), base[1] + ' | Equals/GetHashCode ignorują Age'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-equals", domain="csharp", level=3, lang="pl",
        title="Pułapka: Equals vs ==",
        prompt=(
            "Napisz klasę `Person` z polami `Name` (string) i `Age` (int), implementującą `IEquatable<Person>`, "
            "z poprawnymi `Equals`, `GetHashCode`, operatorami `==` i `!=`. Równość wyznaczają OBA pola: "
            "dwa obiekty są równe, gdy mają ten sam Name I ten sam Age. Zadbaj o wszystkie przypadki wpisane "
            "w wzorzec implementacji.\n" + CS_ONLY
        ),
        max_tokens=1000, kind="cs",
        evaluator=_cs_equals_static,
        solution="""
public sealed class Person : IEquatable<Person>
{
    public string Name { get; }
    public int Age { get; }
    public Person(string name, int age) { Name = name; Age = age; }

    public bool Equals(Person? other) =>
        other is not null && Name == other.Name && Age == other.Age;

    public override bool Equals(object? obj) => Equals(obj as Person);
    public override int GetHashCode() => HashCode.Combine(Name, Age);
    public static bool operator ==(Person? a, Person? b) => Equals(a, b);
    public static bool operator !=(Person? a, Person? b) => !Equals(a, b);
}
""",
        expect="""
public sealed class Person : IEquatable<Person>
{
    public string Name { get; }
    public int Age { get; }
    public Person(string name, int age) { Name = name; Age = age; }

    public bool Equals(Person? other) =>
        other is not null && Name == other.Name && Age == other.Age;

    public override bool Equals(object? obj) => Equals(obj as Person);
    public override int GetHashCode() => HashCode.Combine(Name, Age);
    public static bool operator ==(Person? a, Person? b) => Equals(a, b);
    public static bool operator !=(Person? a, Person? b) => !Equals(a, b);
}
""",
    )
]


def fill() -> None:
    register(_T)
