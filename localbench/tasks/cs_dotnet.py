"""C# / .NET: znajomość języka, LINQ, async, pułapki + jakość kodu (ocena statyczna).

Uwaga: testy C# są oceniane statycznie (regex na konstrukcje), bo w typowym srodowisku nie ma `dotnet`.
Jesli masz .NET SDK, mozesz wlaczyc realna kompilacje: `localbench run --cs-compile`.
"""
from __future__ import annotations

import re

from . import Task, any_group, cs_static, matches, register


def _average_even_static(text: str, reference: str = '') -> tuple[float, str]:
    """Wykrywa typowe jawne filtrowanie nieparzystych; nie wykonuje C#."""
    from ..util import extract_code
    body = extract_code(text, ('csharp', 'cs', 'c#')) or (text or '')
    body = re.sub(r'/\*.*?\*/|//[^\n]*', '', body, flags=re.S)
    # Read a balanced Where argument and examine the entire simple predicate,
    # not just its prefix: `x % 2 != 0 ? false : true` is even, not odd.
    # Unknown syntax remains unknown; this is not a C# parser or execution.
    def unparen(expr):
        expr=expr.strip()
        while expr.startswith('(') and expr.endswith(')'):
            depth=0; closes=None
            for i,ch in enumerate(expr):
                if ch=='(': depth+=1
                elif ch==')':
                    depth-=1
                    if depth==0:
                        closes=i; break
            if closes!=len(expr)-1: break
            expr=expr[1:-1].strip()
        return expr
    def where_args(code):
        for m in re.finditer(r'\.Where\s*\(',code,re.I):
            start=m.end(); depth=1
            for j in range(start,len(code)):
                if code[j] in '\"\'': break  # string/char literals: inconclusive
                if code[j]=='(': depth+=1
                elif code[j]==')':
                    depth-=1
                    if depth==0:
                        yield m.start(), code[start:j], j
                        break
    odd=False
    for where_start,arg,where_end in where_args(body):
        # Only the narrow `var name = numbers.Where(...);` form, when the
        # bound name has no other lexical occurrence, is safely ignored as
        # an unused deferred query over the input array. No general C# flow
        # or custom receiver semantics are inferred.
        prefix=body[max(0,where_start-100):where_start]
        unused=re.search(r'\bvar\s+(\w+)\s*=\s*numbers\s*$',prefix)
        if (unused and re.match(r'\s*;',body[where_end+1:])
            and len(re.findall(r'\b'+re.escape(unused.group(1))+r'\b',body))==1):
            continue
        match=re.match(r'^\s*\(?\s*(\w+)\s*\)?\s*=>\s*(.*)$',arg,re.S)
        if not match: continue
        var=re.escape(match.group(1)); expr=unparen(match.group(2))
        odd_atom=(r'(?:\(*\s*'+var+r'\s*%\s*2\s*\)*\s*(?:!=\s*0|==\s*-?1)'
                  r'|0\s*!=\s*\(*\s*'+var+r'\s*%\s*2\s*\)*'
                  r'|\(*\s*'+var+r'\s*&\s*1\s*\)*\s*==\s*1'
                  r'|Math\s*\.\s*Abs\s*\(\s*'+var+r'\s*%\s*2\s*\)\s*==\s*1)')
        even_atom=r'\(*\s*'+var+r'\s*%\s*2\s*\)*\s*==\s*0'
        # Also ignore a single unused Count()/Any() on the input's simple odd
        # predicate. For the ordinary LINQ operations this reads only the int
        # array and has no effect on the returned even-number query. A consumed
        # binding, another receiver, an additional operation, or a compound
        # predicate remains inconclusive. This is not full C# name resolution.
        if (unused and re.fullmatch(odd_atom,expr,re.I)
            and re.match(r'\s*\.\s*(?:Count|Any)\s*\(\s*\)\s*;',body[where_end+1:])
            and len(re.findall(r'\b'+re.escape(unused.group(1))+r'\b',body))==1):
            continue
        if re.fullmatch(odd_atom,expr,re.I): odd=True
        # A top-level leading odd condition conjoined with another condition
        # cannot select an even value. Do not infer this through `||` or `?:`.
        parts=expr.split('&&',1)
        if (len(parts)==2 and parts[1].strip() and '||' not in expr and '?' not in expr
            and re.fullmatch(odd_atom,unparen(parts[0]),re.I)):
            odd=True
        # Negating the direct even predicate with a constant ternary is odd.
        if re.fullmatch(even_atom+r'\s*\?\s*false\s*:\s*true',expr,re.I): odd=True
    if odd:
        return 0.0, 'filtr Where wybiera liczby nieparzyste, nie parzyste'
    # A simple block-bodied method with exactly one return of literal zero
    # cannot return a nonzero average. Inspect only its own balanced braces;
    # methods with strings or richer control flow are left inconclusive.
    signature=re.search(r'\bAverageEven\s*\(\s*int\s*\[\s*\]\s+\w+\s*\)\s*\{',body)
    if signature:
        depth=1; begin=signature.end(); end=None
        for j in range(begin,len(body)):
            if body[j] in '\"\'': break
            if body[j]=='{': depth+=1
            elif body[j]=='}':
                depth-=1
                if depth==0: end=j; break
        if end is not None:
            method=body[begin:end]
            if (len(re.findall(r'\breturn\b',method))==1 and
                re.search(r'\breturn\s+0(?:\.0+)?[dD]?\s*;',method)):
                return 0.0, 'metoda zwraca wyłącznie stałe zero, nie średnią'
    return cs_static(
        required=[r"\bAverage\s*\(", r"=>", r"\bWhere\s*\("],
        required_any=[r"\bAny\s*\(", r"Count\s*\(", r"DefaultIfEmpty\s*\(", r"\?\.", r"AverageOrDefault", r"\.Length"],
    )(text, reference)

def _cs_async_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0496: sam precheck (ThrowIfCancellationRequested) to za mało — token
    # musi dotrzeć do wiszącego I/O (2-argumentowe wywołanie HTTP).
    body = text or ''
    wired = re.search(r'GetStringAsync\s*\(\s*\w+\s*,\s*\w+\s*\)', body, re.I)
    wired = wired or re.search(r'GetAsync\s*\(\s*\w+\s*,\s*\w+\s*\)', body, re.I)
    wired = wired or re.search(r'SendAsync\s*\(', body, re.I)
    base = cs_static(
        required=['async\\s+Task<string>\\s+\\w+\\s*\\(', 'return\\s+await\\s+',
                  '\\.ConfigureAwait\\s*\\(\\s*false\\s*\\)', 'static\\s+async|public\\s+async'],
        required_any=['GetStringAsync\\s*\\(\\s*\\w+\\s*,\\s*\\w+\\s*\\)',
                      'GetAsync\\s*\\(\\s*\\w+\\s*,\\s*\\w+\\s*\\)',
                      'ThrowIfCancellationRequested'],
        forbidden=['\\.Result\\b', '\\.Wait\\s*\\(', 'async\\s+void'],
    )(text, reference)
    if not wired:
        return min(base[0], 0.5), base[1] + ' | token nie dociera do wiszącego I/O'
    return base


def _cs_nullable_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0497: dwie strategie łączenia — Join/Where (wzorzec) albo guardy
    # z koalescencją i interpolacją; obie honorują 4 przypadki obecności.
    body = text or ''
    laczenie = (re.search(r'string\.Join', body, re.I) is not None
                or re.search(r'\$"', body) is not None
                or re.search(r'\+\s*" "\s*\+', body) is not None)
    base = cs_static(
        required=[r'string\?\s+first\s*,\s*string\?\s+last',
                  r'\.Trim\s*\(\s*\)',
                  r'IsNullOrWhiteSpace|IsNullOrEmpty|\.Where\s*\(|==\s*""|""\s*==|string\.Empty|\.Length\s*==\s*0\b',
                  r'static\s+string|public\s+string'],
        required_any=[r'string\.Join', r'\?\?.*\bif\b', r'Where\s*\(\s*\w+\s*=>', r'\$"'],
        forbidden=[r'first\s*==\s*null\s*\?\s*""\s*\+\s*last'],
    )(text, reference)
    if not laczenie:
        return min(base[0], 0.5), base[1] + ' | brak łączenia imion (Join/interpolacja)'
    return base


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


def _cs_ef_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0499: filtr (Where) i kierunek sortowania (Descending) to osobne
    # twarde wymogi; filtr po materializacji to ten sam błąd co jego brak.
    body = text or ''
    base = cs_static(
        required=['\\.Include\\s*\\(\\s*\\w+\\s*=>', '\\.AsNoTracking\\s*\\(\\s*\\)',
                  'ToListAsync\\s*\\(|ToList\\s*\\(\\s*\\)', 'async\\s+Task<List<',
                  '\\.Where\\s*\\(', 'OrderByDescending'],
        forbidden=['\\.Result\\b', 'ToList\\(\\)\\s*\\.\\s*Include',
                   'ToList(Async)?\\s*\\([^)]*\\)\\s*\\.\\s*Where'],
    )(text, reference)
    if re.search(r'\.Where\s*\(', body) is None:
        return min(base[0], 0.5), base[1] + ' | brak filtra Where (cała tabela)'
    if re.search(r'OrderByDescending', body) is None:
        return min(base[0], 0.5), base[1] + ' | brak sortowania malejącego'
    return base


def _cs_stringbuilder_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0500: AppendJoin na pustym builderze poprawnie daje pusty wynik —
    # pętla i jawny guard nie są wtedy wymagane (separator tak).
    body = text or ''
    if re.search(r'\.AppendJoin\s*\(', body, re.I):
        return cs_static(
            required=['new\\s+StringBuilder\\s*\\(', '\\.AppendJoin\\s*\\(\\s*[\'\"],[\'\"]',
                      '\\.ToString\\s*\\(\\s*\\)'],
            forbidden=['\\+\\=\\s*\"', 'ToString\\(\\)\\s*\\.TrimEnd'],
        )(text, reference)
    return cs_static(
        required=['new\\s+StringBuilder\\s*\\(', '\\.Append\\w*\\s*\\(',
                  '\\.ToString\\s*\\(\\s*\\)', 'foreach|for\\s*\\('],
        required_any=['Length\\s*==\\s*0|Count\\s*==\\s*0|numbers\\.Length\\s*==\\s*0'],
        forbidden=['\\+\\=\\s*\"', 'ToString\\(\\)\\s*\\.TrimEnd'],
    )(text, reference)


def _cs_record_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0501: wzorzec musi być SPAROWANY z właściwą etykietą osi —
    # same cue strukturalne nie wykrywają zamiany X/Y.
    body = text or ''
    base = cs_static(
        required=[r"\brecord\s+Point", r"\bswitch\b", r"=>"],
        required_any=[r"\(\s*0\s*,\s*0\s*\)", r"_", r"p\s+is", r"Point\s*\{"],
    )(text, reference)
    pary = [
        re.search(r'\(\s*0\s*,\s*0\s*\)\s*=>\s*["\']origin["\']', body),
        re.search(r'\(\s*0\s*,\s*_\s*\)\s*=>\s*["\']on Y axis["\']', body),
        re.search(r'\(\s*_\s*,\s*0\s*\)\s*=>\s*["\']on X axis["\']', body),
        re.search(r'_\s*=>\s*["\']other["\']', body),
    ]
    if not all(pary):
        return min(base[0], 0.5), base[1] + ' | wzorzec/etykieta osi niezgodne'
    return base


def _cs_di_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0502: liczą się TYPY w rejestracjach (para serwis+implementacja,
    # właściwy interfejs klienta, sekcja konfiguracji) — nie konsument.
    body = text or ''
    base = cs_static(
        required=[r'AddScoped\s*<\s*IEmailSender\s*,\s*SmtpEmailSender',
                  r'AddHttpClient\s*<\s*IPaymentClient',
                  r'Configure\s*<\s*AppSettings\s*>\s*\([^)]*GetSection\s*\(\s*"AppSettings"',
                  r'builder\.Services'],
    )(text, reference)
    ok = [re.search(r'AddScoped\s*<\s*IEmailSender\s*,\s*SmtpEmailSender', body),
          re.search(r'AddHttpClient\s*<\s*IPaymentClient', body),
          re.search(r'Configure\s*<\s*AppSettings\s*>\s*\([^)]*GetSection\s*\(\s*"AppSettings"', body)]
    if not all(ok):
        return min(base[0], 0.5), base[1] + ' | rejestracja bez właściwych typów/sekcji'
    return base


def _cs_dispose_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0506: sealed + protected virtual to CS0549 — poprawne są DWA wzorce:
    # sealed z private Dispose(bool) albo dziedziczona z protected virtual.
    # Niezależnie: strumień nabyty i zwalniany idempotentnie (_disposed).
    body = text or ''
    sealed = re.search(r'\bsealed\s+class\s+FileReader', body, re.I) is not None
    prot_virt = re.search(r'protected\s+virtual\s+void\s+Dispose\s*\(\s*bool', body, re.I) is not None
    priv = re.search(r'private\s+void\s+Dispose\s*\(\s*bool', body, re.I) is not None
    if sealed and prot_virt and not priv:
        out = cs_static(
            required=[r"IDisposable", r"_disposed", r"GC\.SuppressFinalize"],
            required_any=[r"Dispose\s*\(\s*\)"],
        )(text, reference)
        return min(out[0], 0.5), out[1] + ' | sealed + protected virtual to CS0549'
    base = cs_static(
        required=[r"IDisposable", r"_disposed", r"GC\.SuppressFinalize",
                  r"File\.OpenRead|new\s+FileStream|_stream\s*="],
        required_any=[r"protected\s+virtual\s+void\s+Dispose\s*\(\s*bool",
                      r"private\s+void\s+Dispose\s*\(\s*bool",
                      r"void\s+Dispose\s*\(\s*bool",
                      r"~FileReader|finalizer", r"Dispose\s*\(\s*\)"],
    )(text, reference)
    if not (prot_virt or priv):
        return min(base[0], 0.5), base[1] + ' | brak Dispose(bool)'
    return base


def _cs_counter_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0503: dysjunkcja strategii — Interlocked (atomowo) albo lock
    # na OBU ścieżkach (Increment i Value) z TYM SAMYM monitorem.
    # `++` w spójnym locku jest legalne; goły/połówkowy lock nie.
    body = text or ''
    locks = re.findall(r'lock\s*\(\s*(\w+)\s*\)', body)
    lock_spojny = len(locks) >= 2 and len(set(locks)) == 1
    if lock_spojny:
        return cs_static(
            required=['lock\\s*\\(\\s*\\w+\\s*\\)', '(private|internal)\\s+\\w*int\\s+_\\w+',
                      'public\\s+int\\s+Value', 'void\\s+Increment\\s*\\(\\s*\\)'],
        )(text, reference)
    out = cs_static(
        required=['Interlocked\\.\\w+\\s*\\(\\s*ref\\s+\\w+', '(private|internal)\\s+\\w*int\\s+_\\w+',
                  'public\\s+int\\s+Value', 'void\\s+Increment\\s*\\(\\s*\\)'],
        required_any=['Volatile\\.Read', 'Interlocked\\.CompareExchange', 'lock\\s*\\(\\s*\\w+\\s*\\)'],
        forbidden=['_value\\s*\\+\\+\\s*;', '_value\\s*\\+=\\s*1\\s*;'],
    )(text, reference)
    if re.search(r'Interlocked\.\w+\s*\(\s*ref\s+\w+', body) is None:
        return min(out[0], 0.5), out[1] + ' | ani Interlocked, ani spójny lock'
    return out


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
        evaluator=_average_even_static,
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
        evaluator=_cs_async_static,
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
        evaluator=_cs_nullable_static,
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
        evaluator=_cs_ef_static,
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
        evaluator=_cs_stringbuilder_static,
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
        evaluator=_cs_record_static,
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
        evaluator=_cs_di_static,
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
        evaluator=_cs_counter_static,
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
        evaluator=lambda text, _r=(""): _eval_cs_pojecia(text),
        solution=(
            "Struct to typ wartościowy (przypisanie kopiuje wartość), a class to typ referencyjny "
            "(przypisanie kopiuje odwołanie do obiektu).\n"
            "IEnumerable pozwala wyliczać elementy, a IQueryable reprezentuje zapytanie jako drzewo wyrażeń, "
            "które provider może przetłumaczyć, np. na SQL.\n"
            "Task jest typem referencyjnym i może być zwrócony z pamięci podręcznej, a ValueTask to typ "
            "wartościowy, który może uniknąć alokacji np. przy synchronicznym zakończeniu."
        ),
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
        evaluator=_cs_dispose_static,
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

    private void Dispose(bool disposing)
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


def _eval_cs_pojecia(text: str) -> tuple[float, str]:
    # F0505: każdy kierunek osobno (obie połowy); odwrócenie kontrastu
    # tnie do 0.5. Zdolność (wyliczanie vs drzewo wyrażeń), nie stereotyp.
    import re as _re
    body = (text or "").lower()
    s1 = (("struct" in body and any(k in body for k in ("wartoś", "stos", "value")))
          and (("class" in body or "klas" in body)
               and any(k in body for k in ("referen", "sterta", "heap"))))
    a2 = "ienumerable" in body and any(k in body for k in ("wylicz", "enumer", "iterac",
                                                           "pamięci", "pamieci", "kolekcj"))
    b2 = "iqueryable" in body and any(k in body for k in ("wyraż", "provider", "dostawc",
                                                          "tłumacz", "tlumacz", "sql", "baz"))
    s2 = a2 and b2
    a3 = "valuetask" in body and any(k in body for k in ("alokac", "przydzia", "unik",
                                                         "stos", "lekk", "bez heap"))
    task_solo = _re.search(r"(?<!value)task", body) is not None
    b3 = task_solo and any(k in body for k in ("alok", "heap", "sterta", "referen",
                                               "klas", "cięż", "ciez"))
    s3 = a3 and b3
    # Odwrócenie sprawdzamy w KLAUZULACH (po [,.;:\n]), nie globalnie —
    # dobra odpowiedź wymienia obie strony kontrastu w jednym zdaniu.
    rev = bool(_re.search(
        r"\b(?:struct[^.\n]{0,35}\bzawsze[^.\n]{0,25}\b(?:na stosie|na stercie)|task\s+zawsze\s+alok\w*)",
        body,
    ))
    for kl in _re.split(r"[,.;:\n]", body):
        if "struct" in kl and not any(k in kl for k in ("wartoś", "stos", "value")) \
                and any(k in kl for k in ("referen", "sterta", "heap")):
            rev = True
        if ("class" in kl or "klas" in kl) and not any(k in kl for k in ("referen", "sterta", "heap")) \
                and any(k in kl for k in ("wartoś", "value", "stos")):
            rev = True
        if "ienumerable" in kl and not any(k in kl for k in ("iqueryable", "wylicz", "enumer")) \
                and any(k in kl for k in ("sql", "wyrażen", "drzewo", "provider", "tłumacz", "tlumacz")):
            rev = True
        if "iqueryable" in kl and not any(k in kl for k in ("ienumerable", "wyraż", "provider", "sql", "tłumacz", "tlumacz")) \
                and any(k in kl for k in ("wylicz", "enumer", "in-memory", "in memory", "w pamięci", "w pamieci")):
            rev = True
        if "valuetask" in kl and not any(k in kl for k in ("unik", "bez alok", "lekk", "oszczęd", "oszczed")) \
                and any(k in kl for k in ("alokuje", "przydziela", "cięższ", "ciezsz", "zawsze alok")):
            rev = True
        if _re.search(r"(?<!value)task", kl) and "valuetask" not in kl \
                and not any(k in kl for k in ("alokuje", "przydziela", "cięż", "ciez", "nie unik", "nieunik")) \
                and any(k in kl for k in ("unik", "bez alok", "lżejsz", "lzejsz")):
            rev = True
    score = sum((s1, s2, s3)) / 3
    if rev:
        return min(score, 0.5), "odwrócony kontrast .NET"
    detale = ", ".join(n for n, v in (("struct/class", s1), ("enumerable/queryable", s2),
                                      ("task/valuetask", s3)) if v)
    return score, "kierunki: " + detale


def _eval_cs_review(text: str) -> tuple[float, str]:
    # F0504: problem liczy się tylko w PARZE z poprawką o właściwym
    # kierunku — same API-keywordy (także w radach odwrotnych) nie punktują.
    body = (text or "").lower()
    p1 = any(k in body for k in ("tolist()", "tolist", "całej tabeli", "calej tabeli",
                                 "wszystkie zamówienia", "wszystkie zamowienia", "materializ",
                                 "w pamięci", "w pamieci"))
    r1 = any(k in body for k in ("filtr powinien być w iqueryable", "filtr powinien byc w iqueryable",
                                 "przed tolist", "przedtolist", "filtruj w bazie", "filtr w bazie",
                                 "where przed", "nie pobieraj", "dopiero po filtr", "po where"))
    p2 = any(k in body for k in ("appdbcontext", "dbcontext", "kontekst"))
    r2 = any(k in body for k in ("wstrzykiw", "wstrzykni", "dependency injection",
                                 "using", "dispose", "scoped", "factory",
                                 "nie tworz", "nie twórz", "nie ręcznie", "nie recznie"))
    p3 = "tracking" in body or "śledzen" in body or "sledzen" in body
    r3 = any(k in body for k in ("asnotracking", "no-tracking", "notracking",
                                 "bez trackingu", "bez śledzenia", "bez sledzenia", "wyłącz tracking",
                                 "wylacz tracking", "wyłącz śledzenie", "wylacz sledzenie"))
    # Rady odwrotne jawnie zaprzeczają poprawkom — zerują swój problem.
    odw1 = any(k in body for k in ("więcej tolist", "wiecej tolist", "zostaw tolist",
                                   "dodaj tolist", "wszystko w pamięci", "wszystko w pamieci",
                                   "najwcześniej", "najwczesniej", "im wcześniej", "im wczesniej",
                                   "filtruj dopiero w pamięci", "filtruj dopiero w pamieci"))
    odw2 = any(k in body for k in ("twórz ręcznie", "tworz recznie", "ręcznie przez new",
                                   "recznie przez new", "di tylko spowalnia", "bez di", "usuń using",
                                   "usun using", "nie wywołuj dispose", "nie wywoluj dispose"))
    odw3 = any(k in body for k in ("włącz śledzenie", "wlacz sledzenie", "włącz tracking",
                                   "wlacz tracking", "tracking jest dobry", "tracking jest potrzebny",
                                   "dodaj tracking", "wymuś tracking", "wymus tracking"))
    s1 = p1 and r1 and not odw1
    s2 = p2 and r2 and not odw2
    s3 = p3 and r3 and not odw3
    hits = sum((s1, s2, s3))
    return hits / 3, "pary diagnoza+poprawka: " + ", ".join(
        n for n, v in (("tolist→iqueryable", s1), ("dbcontext→di/using", s2),
                       ("tracking→notracking", s3)) if v)
