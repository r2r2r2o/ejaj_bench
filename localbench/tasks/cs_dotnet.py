"""C# / .NET: znajomość języka, LINQ, async, pułapki + jakość kodu (ocena statyczna).

Uwaga: testy C# są oceniane statycznie (regex na konstrukcje), bo w typowym srodowisku nie ma `dotnet`.
Jesli masz .NET SDK, mozesz wlaczyc realna kompilacje: `localbench run --cs-compile`.
"""
from __future__ import annotations

import re

from . import Task, any_group, cs_static, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T += [
    Task(
        key="cs-linq", domain="csharp", difficulty=2, lang="pl",
        title="LINQ: średnie i filtrowanie",
        prompt=(
            "Napisz metodę `double AverageEven(int[] numbers)`, która zwraca średnią liczb parzystych, "
            "używając LINQ. Dla braku liczb parzystych zwróć 0.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
        evaluator=cs_static(
            required=[r"\bAverage\s*\(", r"=>", r"\bWhere\s*\("],
            required_any=[r"\bAny\s*\(", r"Count\s*\(", r"DefaultIfEmpty\s*\(", r"\?\.", r"AverageOrDefault", r"\.Length"],
        ),
        solution="""
public static double AverageEven(int[] numbers)
{
    var evens = numbers.Where(n => n % 2 == 0).ToArray();
    return evens.Length == 0 ? 0 : evens.Average();
}
""",
        expect="LINQ: Where + Average, obsługa pustej sekwencji",
    ),
    Task(
        key="cs-async", domain="csharp", difficulty=3, lang="pl",
        title="async/await i ConfigureAwait",
        prompt=(
            "Napisz asynchroniczną metodę `Task<string> GetDataAsync(HttpClient client, string url, "
            "CancellationToken ct)`, która pobiera zawartość URL i zwraca ją jako string, z obsługą anulowania "
            "i prawidłowym `ConfigureAwait(false)`.\n" + CS_ONLY
        ),
        max_tokens=700, kind="cs",
                                                evaluator=cs_static(
            required=['async\\s+Task<string>\\s+\\w+\\s*\\(', 'return\\s+await\\s+', '\\.ConfigureAwait\\s*\\(\\s*false\\s*\\)', 'static\\s+async|public\\s+async'],
            required_any=['GetStringAsync\\s*\\(\\s*\\w+\\s*,\\s*\\w+\\s*\\)', 'ThrowIfCancellationRequested'],
            forbidden=['\\.Result\\b', '\\.Wait\\s*\\(', 'async\\s+void'],
        ),
        solution="""
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    return await client.GetStringAsync(url, ct).ConfigureAwait(false);
}
""",
        expect="async Task<string>, ConfigureAwait(false), bez .Result",
    ),
    Task(
        key="cs-nullable", domain="csharp", difficulty=2, lang="pl",
        title="Nullable reference types",
        prompt=(
            "Napisz metodę `string FormatName(string? first, string? last)`, która zwraca imię i nazwisko "
            "rozdzielone spacją, pomija braki (null/whitespace) i zwraca pusty string, gdy oba są puste. "
            "Użyj nullable reference types i operatorów `?.` / `??` / `is not null`.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
                                                evaluator=cs_static(
            required=[r'string\?\s+first\s*,\s*string\?\s+last',
                      r'string\.Join\s*\(\s*\'',
                      r'\.Trim\s*\(\s*\)',
                      r'IsNullOrWhiteSpace|Where\s*\(',
                      r'static\s+string|public\s+string'],
            required_any=[r'Where\s*\(\s*\w+\s*=>', r'\?\?'],
            forbidden=[r'first\s*==\s*null\s*\?\s*""\s*\+\s*last'],
        ),
        solution="""
public static string FormatName(string? first, string? last)
{
    var parts = new[] { first?.Trim(), last?.Trim() }
        .Where(p => !string.IsNullOrWhiteSpace(p));
    return string.Join(' ', parts);
}
""",
        expect="nullable + pomijanie braków",
    ),
    Task(
        key="cs-equals", domain="csharp", difficulty=3, lang="pl",
        title="Pułapka: Equals vs ==",
        prompt=(
            "Napisz klasę `Person` z polami `Name` (string) i `Age` (int), implementującą `IEquatable<Person>`, "
            "z poprawnymi `Equals`, `GetHashCode`, operatorami `==` i `!=`. Zadbaj o wszystkie przypadki wpisane "
            "w wzorzec implementacji.\n" + CS_ONLY
        ),
        max_tokens=1000, kind="cs",
        evaluator=cs_static(
            required=[
                r"IEquatable<Person>",
                r"public\s+override\s+bool\s+Equals",
                r"GetHashCode",
                r"operator\s*==\s*\(Person",
                r"operator\s*!=\s*\(Person",
            ],
            required_any=[r"ReferenceEquals", r"is\s+not", r"HashCode\.Combine", r"StringComparison"],
        ),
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
        expect="IEquatable, Equals, GetHashCode, ==/!=",
    ),
    Task(
        key="cs-ef-core", domain="csharp", difficulty=3, lang="pl",
        title="EF Core: zapytanie i N+1",
        prompt=(
            "Masz `DbContext` z `DbSet<Order> Orders` i `DbSet<OrderItem> Items` (Order ma kolekcję Items). "
            "Napisz metodę EF Core zwracającą listę zamówień z klientem `x` wraz z pozycjami, używając "
            "`Include`/`ThenInclude` i `AsNoTracking()`; nie pobieraj całej tabeli. Wynik posortuj po dacie malejąco.\n"
            + CS_ONLY
        ),
        max_tokens=800, kind="cs",
                        evaluator=cs_static(
            required=['\\.Include\\s*\\(\\s*\\w+\\s*=>', '\\.AsNoTracking\\s*\\(\\s*\\)', 'ToListAsync\\s*\\(|ToList\\s*\\(\\s*\\)', 'async\\s+Task<List<'],
            required_any=['\\.Where\\s*\\(', 'OrderByDescending|OrderBy', '\\.ThenInclude\\s*\\('],
            forbidden=['\\.Result\\b', 'ToList\\(\\)\\s*\\.\\s*Include'],
        ),
        solution="""
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders
        .Include(o => o.Items)
        .AsNoTracking()
        .Where(o => o.CustomerId == customerId)
        .OrderByDescending(o => o.CreatedAt)
        .ToListAsync(ct);
""",
        expect="Include + AsNoTracking + filtr + sort",
    ),
    Task(
        key="cs-stringbuilder", domain="csharp", difficulty=1, lang="pl",
        title="Wydajne składanie stringów",
        prompt=(
            "Napisz metodę `string JoinNumbers(int[] numbers)`, która zwraca liczby rozdzielone przecinkiem. "
            "Wymóg: użyj `StringBuilder` (nie konkatenacji w pętli) i obsłuż pustą tablicę.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
                evaluator=cs_static(
            required=['new\\s+StringBuilder\\s*\\(', '\\.Append\\w*\\s*\\(', '\\.ToString\\s*\\(\\s*\\)', 'foreach|for\\s*\\('],
            required_any=['Length\\s*==\\s*0|Count\\s*==\\s*0|numbers\\.Length\\s*==\\s*0'],
            forbidden=['\\+\\=\\s*"', 'ToString\\(\\)\\s*\\.TrimEnd'],
        ),
        solution="""
public static string JoinNumbers(int[] numbers)
{
    if (numbers.Length == 0) return string.Empty;
    var sb = new StringBuilder();
    for (int i = 0; i < numbers.Length; i++)
    {
        if (i > 0) sb.Append(',');
        sb.Append(numbers[i]);
    }
    return sb.ToString();
}
""",
        expect="StringBuilder bez konkatenacji",
    ),
    Task(
        key="cs-record-pattern", domain="csharp", difficulty=2, lang="pl",
        title="Records i pattern matching",
        prompt=(
            "Napisz `record` o nazwie `Point(int X, int Y)` oraz metodę `string Describe(Point p)`, "
            "która używa pattern matchingu: (0,0) -> 'origin', (0,_) -> 'on Y axis', (_,0) -> 'on X axis', "
            "w przeciwnym razie 'other'.\n" + CS_ONLY
        ),
        max_tokens=700, kind="cs",
        evaluator=cs_static(
            required=[r"\brecord\s+Point", r"\bswitch\b", r"=>"],
            required_any=[r"\(\s*0\s*,\s*0\s*\)", r"_", r"p\s+is", r"Point\s*\{"],
        ),
        solution="""
public record Point(int X, int Y);

public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    (0, _) => "on Y axis",
    (_, 0) => "on X axis",
    _ => "other",
};
""",
        expect="record + switch expression",
    ),
    Task(
        key="cs-di", domain="csharp", difficulty=2, lang="pl",
        title="Dependency Injection: rejestracja",
        prompt=(
            "W `Program.cs` (minimal hosting) zarejestruj: interfejs `IEmailSender` z implementacją "
            "`SmtpEmailSender` (scoped), `HttpClient` dla `IPaymentClient` (typed client) oraz `IOptions<AppSettings>` "
            "z sekcji konfiguracji. Napisz odpowiednie wywołania.\n" + CS_ONLY
        ),
        max_tokens=1250, kind="cs",
        evaluator=cs_static(
            required=[r"AddScoped\s*<\s*IEmailSender", r"AddHttpClient\s*<", r"Configure\s*<|AddOptions", r"\boptions\b"],
            required_any=[r"builder\.Services", r"AddScoped", r"builder\.Configuration|Configuration"],
        ),
        solution="""
builder.Services.AddScoped<IEmailSender, SmtpEmailSender>();
builder.Services.AddHttpClient<IPaymentClient, PaymentClient>();
builder.Services.Configure<AppSettings>(builder.Configuration.GetSection("AppSettings"));

// AppSettings jest wstrzykiwane przez IOptions<T> — tak wygląda użycie rejestracji:
public sealed class NotificationService
{
    private readonly AppSettings _options;
    public NotificationService(IOptions<AppSettings> options) => _options = options.Value;
}
""",
        expect="AddScoped + AddHttpClient + Configure",
    ),
    Task(
        key="cs-thread-safe", domain="csharp", difficulty=3, lang="pl",
        title="Współbieżność: thread-safe licznik",
        prompt=(
            "Napisz klasę `Counter` z metodą `void Increment()` i `int Value { get; }`, bezpieczną "
            "wielowątkowo. Użyj `Interlocked` lub `lock` — nie `volatile int++`. Wyjaśnij w komentarzu, "
            "dlaczego `counter++` nie jest atomowe.\n" + CS_ONLY
        ),
        max_tokens=1000, kind="cs",
                        evaluator=cs_static(
            required=['Interlocked\\.\\w+\\s*\\(\\s*ref\\s+\\w+', '(private|internal)\\s+\\w*int\\s+_\\w+', 'public\\s+int\\s+Value', 'void\\s+Increment\\s*\\(\\s*\\)'],
            required_any=['Volatile\\.Read', 'Interlocked\\.CompareExchange', 'lock\\s*\\(\\s*\\w+\\s*\\)'],
            forbidden=['_value\\s*\\+\\+\\s*;', '_value\\s*\\+=\\s*1\\s*;'],
        ),
        solution="""
public sealed class Counter
{
    private int _value;
    // i++ to odczyt, inkrementacja i zapis — trzy operacje, które mogą się przeplatać.
    public void Increment() => Interlocked.Increment(ref _value);
    public int Value => Volatile.Read(ref _value);
}
""",
        expect="Interlocked / lock",
    ),
    Task(
        key="cs-review", domain="csharp", difficulty=3, lang="pl",
        title="Code review kodu C#",
        prompt=(
            "Wskaż trzy problemy w poniższym kodzie C# i zaproponuj poprawki (każdy w osobnej linii):\n\n"
            "```csharp\n"
            "public class OrderService {\n"
            "    public List<Order> Get(int id) {\n"
            "        var db = new AppDbContext();\n"
            "        var all = db.Orders.ToList();\n"
            "        return all.Where(o => o.CustomerId == id).ToList();\n"
            "    }\n"
            "}\n"
            "```"
        ),
        max_tokens=1000,
        evaluator=lambda text, _r=(""): _eval_cs_review(text),
        expect=("1) ToList() jest wywołane przed filtrem — pobiera całą tabelę; filtr powinien być w IQueryable.\n"
                "2) AppDbContext nie jest zwalniany (brak using/Dispose) — powinien być wstrzykiwany przez DI, nie tworzony ręcznie.\n"
                "3) Brak AsNoTracking — zbędny tracking encji obniża wydajność."),
    ),
    Task(
        key="cs-dotnet-pojecia", domain="csharp", difficulty=2, lang="pl",
        title=".NET: pojecia",
        prompt=(
            "Wyjaśnij jednym zdaniem różnice: (1) `struct` vs `class`, (2) `IEnumerable<T>` vs `IQueryable<T>`, "
            "(3) `Task` vs `ValueTask`. Każda odpowiedź w osobnej linii."
        ),
        max_tokens=450,
        evaluator=any_group([["wartoś", "stos", "value type", "referen"], ["baz", "sql", "wyrażen", "drzewo", "zapyta"], ["aloka", "przydzia", "krótk", "cache", "opakow"]]),
        expect="value/reference; in-memory vs SQL; alokacja",
    ),
    Task(
        key="cs-dispose", domain="csharp", difficulty=2, lang="pl",
        title="Wzorzec IDisposable",
        prompt=(
            "Napisz klasę `FileReader` implementującą `IDisposable` ze wzorcem Dispose(bool), która otwiera "
            "plik w konstruktorze i zamyka go w dispose. Dodaj flagę `_disposed` i zabezpieczenie przed "
            "podwójnym zwolnieniem.\n" + CS_ONLY
        ),
        max_tokens=900, kind="cs",
        evaluator=cs_static(
            required=[r"IDisposable", r"protected\s+virtual\s+void\s+Dispose\s*\(\s*bool", r"_disposed", r"GC\.SuppressFinalize"],
            required_any=[r"~FileReader|finalizer", r"Dispose\s*\(\s*\)"],
        ),
        solution="""
public sealed class FileReader : IDisposable
{
    private readonly Stream _stream;
    private bool _disposed;

    public FileReader(string path) => _stream = File.OpenRead(path);

    public void Dispose()
    {
        Dispose(true);
        GC.SuppressFinalize(this);
    }

    protected virtual void Dispose(bool disposing)
    {
        if (_disposed) return;
        if (disposing) _stream.Dispose();
        _disposed = true;
    }
}
""",
        expect="Dispose(bool) + _disposed + SuppressFinalize",
    ),
]


def _eval_cs_review(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    issues = {
        "ToList przed filtrem / pobieranie całości": any(k in body for k in ("tolist()", "całej tabeli", "calej tabeli", "wszystkie zamówienia", "wszystkie zamowienia", "materializ")),
        "brak using/Dispose dla DbContext": any(k in body for k in ("dispose", "using", "idbcontextfactory", "dependency injection", "wstrzykiw", "wstrzykni", "scoped", "kontener")),
        "blokujące I/O / brak async": any(k in body for k in ("async", "await", "asynchronicz", "blokując", "blokujac")),
        "brak AsNoTracking / tracking": any(k in body for k in ("asnotracking", "tracking")),
    }
    hits = sum(issues.values())
    return min(1.0, hits / 3), "wykryte: " + ", ".join(k for k, v in issues.items() if v)
