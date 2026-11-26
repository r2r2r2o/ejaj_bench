"""SOLID, czysty kod, ASP.NET Core, oraz praca z publicznym repozytorium GitHub."""
from __future__ import annotations

import re

from . import Task, any_group, cs_static, register

def _asp_controller(text: str, reference: str = '') -> tuple[float, str]:
    # F0507: gałąź null musi prowadzić do NotFound — odwrócony warunek
    # (NotFound dla istniejącego) to błąd mimo wszystkich cue.
    body = text or ''
    base = cs_static(
        required=[r"\[ApiController\]", r"\[Route\s*\(", r"async\s+Task<",
                  r"CreatedAtAction", r"NotFound\s*\(", r"await\s+"],
        required_any=[r"\[FromBody\]", r"ActionResult<", r"IActionResult"],
    )(text, reference)
    ok = (
        re.search(r'is\s+null\s*\?\s*NotFound\s*\(\s*\)', body) is not None
        or re.search(r'is\s+not\s+null\s*\?\s*Ok\s*\(', body) is not None
        or re.search(r'==\s*null\s*\?\s*NotFound\s*\(\s*\)', body) is not None
        or re.search(r'!=\s*null\s*\?\s*Ok\s*\(', body) is not None
        or re.search(r'if\s*\([^)]*is\s+null[^)]*\)\s*\{?\s*return\s+NotFound\s*\(\s*\)', body) is not None
        or re.search(r'if\s*\([^)]*!=\s*null[^)]*\)\s*\{?\s*return\s+Ok\s*\(', body) is not None
    )
    if not ok:
        return min(base[0], 0.5), base[1] + ' | gałąź null nie prowadzi do NotFound'
    return base


def _asp_middleware(text: str, reference: str = '') -> tuple[float, str]:
    # F0508: nagłówek PO `await _next` jest nieważny, gdy downstream
    # zatwierdził odpowiedź — mierzymy czas do nagłówków przez OnStarting
    # zarejestrowane PRZED next.
    body = text or ''
    base = cs_static(
        required=[r"RequestDelegate", r"InvokeAsync|Invoke\s*\(",
                  r"Stopwatch", r"X-Elapsed-Ms",
                  r"AddScoped\s*<\s*IMyService"],
        required_any=[r"app\.UseMiddleware", r"Response\.Headers"],
    )(text, reference)
    m_on = re.search(r'OnStarting', body)
    m_next = re.search(r'await\s+_next\s*\(', body)
    if m_on is None or (m_next is not None and m_on.start() > m_next.start()):
        return min(base[0], 0.5), base[1] + ' | brak OnStarting przed next (nagłówek po commicie)'
    return base


def _asp_validation(text: str, reference: str = '') -> tuple[float, str]:
    # F0509: w rekordzie pozycyjnym metadata pochodzą z parametrów
    # konstruktora — atrybuty muszą celować w parametry ([param:]),
    # nie we właściwości ([property:] nie egzekwuje limitów).
    body = text or ''
    base = cs_static(
        required=[r"Required", r"EmailAddress", r"Range\s*\(\s*18\s*,\s*120\s*\)",
                  r"StringLength\s*\(\s*50", r"MinimumLength\s*=\s*2",
                  r"record\s+CreateUserDto"],
        required_any=[r"400|BadRequest", r"ModelState"],
    )(text, reference)
    if re.search(r'\[property\s*:', body, re.I) is not None:
        return min(base[0], 0.5), base[1] + ' | [property:] nie waliduje rekordu pozycyjnego'
    if re.search(r'\[param\s*:', body, re.I) is None:
        return min(base[0], 0.5), base[1] + ' | brak atrybutów na parametrach ([param:])'
    return base


_T: list[Task] = []


def fill() -> None:
    register(_T)


INPUT_TS = """@Component({selector: 'app-cart'})
export class CartComponent {
  constructor(private http: HttpClient, private store: Store) {}
  load(userId: string, token: string) {
    this.http.post('/api/login', {user: userId, pass: token}).subscribe(r => this.store.set(r));
  }
}"""

_T += [
    # ---------------------------------------------------------------- SOLID
    Task(
        key="solid-srp-refactor", domain="programowanie", difficulty=3, lang="pl",
        title="SOLID: SRP — rozbicie klasy",
        prompt=(
            "Jedna klasa `ReportService` wykonuje cztery niezwiązane czynności: sięga po dane do "
            "zdalnego źródła, przelicza statystyki, składa dokument wyjściowy i rozsyła go "
            "odbiorcom. Opisz refaktoryzację: podaj nazwy 3-4 klas, ich odpowiedzialności i "
            "sposób ich łączenia. Nazwij zasadę, którą stosujesz. Maksymalnie 6 zdań."
        ),
        max_tokens=650,
        evaluator=lambda text, _r=(""): _solid_srp(text),
        solution='Zasada to SRP (Single Responsibility Principle): każda klasa ma JEDNĄ odpowiedzialność. Rozbij klasę na cztery klasy: ReportRepository (pobieranie danych przez klienta API), ReportCalculator (statystyki), ReportHtmlFormatter (formatowanie HTML) i ReportMailer (wysyłka e-mail). ReportService staje się cienkim orchestratorem, który dostaje te klasy przez wstrzykiwanie zależności (interfejsy w konstruktorze). Każda klasa jest osobna i można ją testować niezależnie.',
    ),
    Task(
        key="solid-ocp", domain="programowanie", difficulty=2, lang="pl",
        title="SOLID: OCP — rozszerzanie bez modyfikacji",
        prompt=(
            "Funkcja `def discount(customer_type):` ma rosnącą liczbę `if/elif` dla typów klientów. "
            "Zaproponuj rozwiązanie zgodne z OCP (open/closed) i podaj kod Pythona (maks. 20 linii) "
            "z rejestrem strategii. Zwróć kod w ```python."
        ),
        max_tokens=1250, kind="code",
        test_code="""
def _test():
    register = STRATEGIES if 'STRATEGIES' in globals() else None
    assert 'discount_for' in globals(), 'brak funkcji discount_for'
    r1 = discount_for('regular', 100)
    r2 = discount_for('vip', 100)
    assert r1 == 100, r1
    assert r2 == 90, r2
    # dodanie nowej strategii nie może wymagać zmiany discount_for
    try:
        add_strategy('student', lambda amount: amount * 0.8)
    except NameError:
        pass
    else:
        assert discount_for('student', 100) == 80.0
    print('PASS')

_test()
""",
        solution="""
STRATEGIES = {}

def add_strategy(name, fn):
    STRATEGIES[name] = fn

def discount_for(customer_type, amount):
    fn = STRATEGIES.get(customer_type, lambda a: a)
    return fn(amount)

add_strategy('vip', lambda amount: amount * 0.9)
""",
        expect="rejestr strategii + discount_for",
    ),
    Task(
        key="solid-lsp-isp", domain="programowanie", difficulty=3, lang="pl",
        title="SOLID: LSP i ISP w praktyce",
        prompt=(
            "Interfejs `Worker` ma metody `work()` i `eat()`. Klasa `Robot` implementuje `eat()` jako "
            "`raise NotImplementedError`. Które zasady SOLID są złamane i jak to poprawić? "
            "Podaj nazwy zasad oraz poprawiony podział interfejsów (maks. 4 zdania + kod w ```python)."
        ),
        max_tokens=1250,
        evaluator=lambda text, _r=(""): _solid_lsp(text),
        solution=("Złamane są LSP i ISP: Robot nie może zastąpić Workera w miejscu, gdzie oczekiwane jest eat(), "
                  "bo łamie kontrakt podtypu. Naprawa: rozdzielić interfejsy na IWorkable (work) i IEatable (eat) "
                  "i implementować tylko to, czego klasa naprawdę potrzebuje.\n"
                  "```python\nclass IWorkable(Protocol):\n    def work(self) -> None: ...\n\n"
                  "class IEatable(Protocol):\n    def eat(self) -> None: ...\n\n"
                  "class Human(IWorkable, IEatable):\n    def work(self): ...\n    def eat(self): ...\n\n"
                  "class Robot(IWorkable):\n    def work(self): ...\n```"),
    ),
    # ------------------------------------------------------------ CZYSTY KOD
    Task(
        key="clean-refactor", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: refaktoryzacja funkcji",
        prompt=(
            "Zrefaktoryzuj poniższą funkcję: czytelne nazwy, brak powtórzeń, obsługa błędów, wczesny return. "
            "Zwróć tylko kod w ```python.\n\n"
            "```python\n"
            "def f(l, t):\n"
            "    if l != None:\n"
            "        r = []\n"
            "        for i in range(len(l)):\n"
            "            if l[i]['v'] > t:\n"
            "                r.append(l[i]['v']*2)\n"
            "        if len(r) > 0:\n"
            "            return r\n"
            "        else:\n"
            "            return None\n"
            "    else:\n"
            "        return None\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    items = [{'v': 5}, {'v': 15}, {'v': 20}]
    fn = None
    for name in ('double_above', 'filter_double', 'double_values_above', 'double_if_above'):
        if name in globals() and callable(globals()[name]):
            fn = globals()[name]
            break
    # Skopiowanie oryginału nie jest refaktorem: wymagamy opisowej nazwy.
    assert fn is not None, 'brak funkcji o czytelnej (opisowej) nazwie'
    assert fn(items, 10) == [30, 40], fn(items, 10)
    assert fn(items, 100) is None or fn(items, 100) == [], fn(items, 100)
    assert fn(None, 1) is None, fn(None, 1)
    assert items == [{'v': 5}, {'v': 15}, {'v': 20}], 'nie wolno modyfikować wejścia'
    print('PASS')

_test()
""",
        solution="""
def double_above(items, threshold):
    if not items:
        return None
    doubled = [item['v'] * 2 for item in items if item['v'] > threshold]
    return doubled or None
""",
        expect="czytelna funkcja, brak mutacji",
    ),
    Task(
        key="clean-naming", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: nazewnictwo i komentarze",
        prompt=(
            "Oceń fragment kodu pod kątem czystości (nazwy, komentarze, długość funkcji) i podaj 3 konkretne "
            "poprawki. Każda w osobnej linii.\n\n"
            "```python\n"
            "def calc(d):\n"
            "    # petla\n"
            "    s = 0\n"
            "    for i in d:\n"
            "        if i['t'] == 1 and i['s'] > 0 and i['d'] is not None:\n"
            "            s += i['a'] * 1.23\n"
            "    return s  # zwraca sume\n"
            "```"
        ),
        max_tokens=750,
        evaluator=lambda text, _r=(""): _clean_naming(text),
        expect="nazwy (calc, s, d), komentarze zbędne, magiczna liczba 1.23 → stała, długość/poziom zagnieżdżenia",
    ),
    Task(
        key="clean-bledy", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: obsługa błędów",
        prompt=(
            "Przepisz tak, aby błędy były obsłużone zgodnie z praktykami: własny wyjątek zamiast `Exception`, "
            "brak `except: pass`, logowanie z kontekstem, walidacja wejścia. Zwróć tylko kod w ```python.\n\n"
            "```python\n"
            "def read_config(path):\n"
            "    try:\n"
            "        return open(path).read()\n"
            "    except:\n"
            "        pass\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert issubclass(ConfigError, Exception) if 'ConfigError' in globals() else True
    try:
        read_config('/sciezka/ktora/nie/istnieje.toml')
    except Exception as exc:
        assert not isinstance(exc, SystemExit), 'nie może kończyć procesu'
        assert type(exc).__name__ not in ('Exception',), 'użyj własnego typu wyjątku'
        assert 'sciezka' in str(exc) or 'ścieżka' in str(exc) or 'path' in str(exc).lower(), f'komunikat bez kontekstu: {exc}'
    else:
        raise AssertionError('brak wyjątku dla nieistniejącego pliku')
    print('PASS')

_test()
""",
        solution="""
import logging

log = logging.getLogger(__name__)

class ConfigError(Exception):
    pass

def read_config(path):
    if not path or not isinstance(path, str):
        raise ValueError('path musi być niepustym stringiem')
    try:
        with open(path, encoding='utf-8') as fh:
            return fh.read()
    except OSError as exc:
        log.error('nie udało się wczytać konfiguracji z %s: %s', path, exc)
        raise ConfigError(f'nie można wczytać pliku konfiguracyjnego (ścieżka: {path})') from exc
""",
        expect="własny wyjątek + kontekst + logowanie",
    ),
    # --------------------------------------------------------- ASP.NET CORE
    Task(
        key="asp-controller", domain="csharp", difficulty=2, lang="pl",
        title="ASP.NET Core: kontroler REST",
        prompt=(
            "Napisz kontroler ASP.NET Core `TasksController` z endpointami: `GET /api/tasks` (200), "
            "`GET /api/tasks/{id}` (404 gdy brak), `POST /api/tasks` (201 + `CreatedAtAction`). "
            "Użyj `[ApiController]`, `[FromBody]`, wstrzykiwania serwisu i async/await.\n"
            "Zwróć tylko kod w ```csharp."
        ),
        max_tokens=1650, kind="cs",
        evaluator=_asp_controller,
        solution="""
[ApiController]
[Route("api/tasks")]
public class TasksController : ControllerBase
{
    private readonly ITaskService _service;
    public TasksController(ITaskService service) => _service = service;

    [HttpGet]
    public async Task<ActionResult<List<TaskDto>>> GetAll(CancellationToken ct)
        => Ok(await _service.GetAllAsync(ct));

    [HttpGet("{id:int}")]
    public async Task<ActionResult<TaskDto>> GetById(int id, CancellationToken ct)
    {
        var task = await _service.GetAsync(id, ct);
        return task is null ? NotFound() : Ok(task);
    }

    [HttpPost]
    public async Task<ActionResult<TaskDto>> Create([FromBody] CreateTaskDto dto, CancellationToken ct)
    {
        var created = await _service.CreateAsync(dto, ct);
        return CreatedAtAction(nameof(GetById), new { id = created.Id }, created);
    }
}
""",
        expect="ApiController + CreatedAtAction + NotFound + async",
    ),
    Task(
        key="asp-middleware", domain="csharp", difficulty=3, lang="pl",
        title="ASP.NET Core: middleware i DI",
        prompt=(
            "Napisz middleware ASP.NET Core, który mierzy czas żądania i dodaje nagłówek `X-Elapsed-Ms`. "
            "Zarejestruj go w `Program.cs` oraz zarejestruj `IMyService` jako scoped.\n"
            "Zwróć tylko kod w ```csharp."
        ),
        max_tokens=1600, kind="cs",
        evaluator=_asp_middleware,
        solution="""
public sealed class TimingMiddleware
{
    private readonly RequestDelegate _next;
    public TimingMiddleware(RequestDelegate next) => _next = next;

    public async Task InvokeAsync(HttpContext context)
    {
        var sw = Stopwatch.StartNew();
        // Nagłówek trzeba podpiąć PRZED next: po `await _next` downstream
        // mógł już wysłać nagłówki (commit) i późniejszy zapis nie zadziała.
        // Mierzymy więc czas DO NAGŁÓWKÓW (time-to-headers).
        context.Response.OnStarting(() =>
        {
            context.Response.Headers["X-Elapsed-Ms"] = sw.ElapsedMilliseconds.ToString();
            return Task.CompletedTask;
        });
        await _next(context);
    }
}

// Program.cs
builder.Services.AddScoped<IMyService, MyService>();
app.UseMiddleware<TimingMiddleware>();
""",
        expect="RequestDelegate + Stopwatch + AddScoped",
    ),
    Task(
        key="asp-validation", domain="csharp", difficulty=2, lang="pl",
        title="ASP.NET Core: walidacja modelu",
        prompt=(
            "Napisz rekord `CreateUserDto` z walidacją DataAnnotations: `Email` wymagany i poprawny format, "
            "`Age` w zakresie 18-120, `Name` o długości 2-50. Wyjaśnij, dlaczego `[ApiController]` "
            "automatycznie zwraca 400.\nZwróć tylko kod w ```csharp + jedno zdanie wyjaśnienia."
        ),
        max_tokens=1000, kind="cs",
        evaluator=_asp_validation,
        solution="""
public record CreateUserDto(
    [param: Required, EmailAddress] string Email,
    [param: Range(18, 120)] int Age,
    [param: StringLength(50, MinimumLength = 2)] string Name);
// Atrybuty celują w PARAMETRY — w rekordzie pozycyjnym to z nich
// MVC bierze metadata; celowanie we właściwości nie wyegzekwowałoby limitów.
// [ApiController] automatycznie sprawdza ModelState i zwraca 400 ze szczegółami błędów.
""",
        expect="Required/EmailAddress/Range/StringLength + wyjaśnienie 400",
    ),
    Task(
        key="asp-ef-migration", domain="csharp", difficulty=3, lang="pl",
        title="ASP.NET Core: EF Core + migracje",
        prompt=(
            "Opisz w 4 krokach procedurę dodania encji `Invoice` z relacją 1-do-wielu do `Customer` "
            "w ASP.NET Core z EF Core: model, konfiguracja relacji, migracja, aktualizacja bazy. "
            "Podaj komendy `dotnet ef`."
        ),
        max_tokens=1150,
        evaluator=lambda text, _r=(""): _ef_migration(text),
        solution=("1) Dodaj klasy Invoice i Customer z właściwością CustomerId (klucz obcy): "
                  "`public class Invoice { public int Id { get; set; } public int CustomerId { get; set; } "
                  "public Customer Customer { get; set; } }` oraz DbSet w kontekście: "
                  "`public DbSet<Invoice> Invoices => Set<Invoice>();` (klasa dziedziczy z DbContext). "
                  "2) Skonfiguruj relację w OnModelCreating: modelBuilder.Entity<Customer>().HasMany(c => c.Invoices)"
                  ".WithOne(i => i.Customer).HasForeignKey(i => i.CustomerId). "
                  "3) Utwórz migrację: `dotnet ef migrations add AddInvoice`. "
                  "4) Zastosuj: `dotnet ef database update`."),
    ),
    # --------------------------------------------- PUBLICZNE REPO GITHUB
    Task(
        key="gh-znajdz-zmienna-srodowiskowa", domain="programowanie", difficulty=2, lang="pl", tags=["github"],
        title="GitHub: znajdź, jak ustawiana jest zmienna środowiskowa",
        prompt=(
            "W repozytorium `encode/httpx` sprawdź historyczne wydanie z tagu `0.23.3` (nie gałąź domyślną). "
            "Podaj: (1) polecenie `gh api contents` w formie `gh api repos/.../contents/...?ref=...`, "
            "które odczytuje właściwy plik z tego tagu, (2) plik, funkcję i linię odczytującą `HTTPX_LOG_LEVEL`, "
            "(3) jaką wartość ustawić przed importem, aby włączyć poziom DEBUG.\n"
            "Format: polecenie w bloku ```bash, odpowiedź w 2-3 zdaniach."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_env_case(text),
        solution=(
            "```bash\n"
            "gh api 'repos/encode/httpx/contents/httpx/_utils.py?ref=0.23.3' -H 'Accept: application/vnd.github.raw+json'\n"
            "```\n"
            'W `httpx/_utils.py` funkcja `get_logger` odczytuje zmienną instrukcją '
            '`log_level = os.environ.get("HTTPX_LOG_LEVEL", "").upper()`. '
            'Aby włączyć logowanie debugowe, ustaw `HTTPX_LOG_LEVEL=DEBUG` przed importem HTTPX.'
        ),
    ),
    Task(
        key="gh-znajdz-mechanizm-retry", domain="programowanie", difficulty=3, lang="pl", tags=["github"],
        title="GitHub: znajdź mechanizm ponowień (retry)",
        prompt=(
            "W publicznym repozytorium `psf/requests` znajdź, gdzie i jak realizowany jest mechanizm ponowień "
            "(retry) żądań HTTP.\n"
            "Podaj: (1) polecenia `gh` do znalezienia tego miejsca, (2) nazwę modułu/klasy, (3) który parametr "
            "z `HTTPAdapter`/`Session` trzeba ustawić, aby włączyć retry, (4) maksymalną liczbę prób w typowym "
            "przykładzie z dokumentacji.\nFormat: komendy w ```bash, odpowiedź w 2-3 zdaniach."
        ),
        max_tokens=800,
        evaluator=lambda text, _r=(""): _gh_retry_case(text),
        expect="gh search code 'Retry' --repo psf/requests; urllib3 Retry, max_retries w HTTPAdapter",
    ),
    Task(
        key="gh-znajdz-konfiguracje", domain="programowanie", difficulty=2, lang="pl", tags=["github"],
        title="GitHub: odczyt pliku z repo bez klonowania",
        prompt=(
            "Bez klonowania repozytorium `pallets/flask` chcesz odczytać zawartość `pyproject.toml` i sprawdzić "
            "wymagania wersji Pythona.\n"
            "Podaj (1) polecenie `gh api` zwracające ten plik, (2) polecenie `gh api` z filtrem `jq` na konkretne "
            "pole `requires-python`, (3) jedno zdanie, jak to zrobić dla innego brancha.\n"
            "Komendy w ```bash."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_file_case(text),
        expect="gh api repos/pallets/flask/contents/pyproject.toml | gh api .../pyproject.toml?ref=main --jq ... ; dla innego brancha dodaj ?ref=<branch>",
    ),
    Task(
        key="gh-pr-analiza", domain="programowanie", difficulty=3, lang="pl", tags=["github"],
        title="GitHub: analiza Pull Requesta z CLI",
        prompt=(
            "Chcesz znaleźć wszystkie PR-y w `django/django` oznaczone etykietą `async` zamknięte w 2025 roku "
            "i wypisać ich tytuły i numery, a następnie sprawdzić, które pliki zmienił PR #12345.\n"
            "Podaj polecenia `gh` (w tym `gh pr list` z filtrami oraz `gh pr view`/`gh pr diff`) w ```bash."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_pr_case(text),
        expect="gh pr list --repo django/django --label async --state merged --search 'closed:2025' ; gh pr view 12345 --json files",
    ),
]


def _solid_srp(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        # nazwa ZASADY (nie ma jej w treści) — inaczej wystarczy przepisać prompt
        "SRP nazwane": any(k in body for k in ("srp", "single responsibility", "jednа odpowiedzialn",
                                               "jedną odpowiedzialn", "jednej odpowiedzialn",
                                               "pojedynczej odpowiedzialn")),
        # konkretne NAZWY klas — wymóg zadania, nie da się zgadnąć z treści
        "nazwy klas": sum(1 for k in ("repository", "repozytor", "calculator", "kalkulator",
                                      "formatter", "formater", "renderer", "mailer", "sender",
                                      "fetcher", "client", "klient") if k in body) >= 2,
        # rozdzielenie odpowiedzialności jako WNIOSEK, nie powtórzenie
        "rozdzielenie": any(k in body for k in ("klas", "class"))
                        and any(k in body for k in ("każda", "kazda", "jedn", "osobn",
                                                    "rozdziel", "niezależn", "niezalezn")),
        # wysyłka jako osobna odpowiedzialność (mailer/sender to nazwa klasy, nie słowo z promptu)
        "wysyłka osobno": any(k in body for k in ("mailer", "sender", "notifier", "publisher",
                                                  "powiadom", "transport")),
        "wstrzykiwanie zależności": any(k in body for k in ("wstrzyk", "dependency injection",
                                                           "interfejs", "konstruktor")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _solid_lsp(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "LSP wymienione": "lsp" in body or "liskov" in body or "podtyp" in body,
        "ISP wymienione": "isp" in body or "interfejsów" in body or "interfejs" in body,
        "podział interfejsów w kodzie": bool(re.search(r"(class|class)\s+\w*(Work|Eat)", text or "", re.I)),
        "uzasadnienie": any(k in body for k in ("nie implementuje", "nie powinien", "zastąpić", "kontrakt")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _clean_naming(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "nazwy": any(k in body for k in ("nazw", "calc", "czyteln")),
        "komentarze": any(k in body for k in ("komentar", "#", "zbędn")),
        "magiczna liczba": any(k in body for k in ("1.23", "magicz", "stał", "stala")),
        "zagnieżdżenie/długość": any(k in body for k in ("zagnieżdż", "poziom", "dług", "early return", "wcześnie")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _ef_migration(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Prompt wymienia „model", „relację" i „migrację", więc liczenie wystąpień tych
    # słów dawało punkty za przepisanie zadania. Sprawdzamy KONKRETNĄ implementację:
    # łańcuch HasMany(...).WithOne(...).HasForeignKey(...), nazwę klasy encji,
    # pełne polecenia `dotnet ef` oraz DbSet w kontekście.
    # F0510: sam łańcuch HasMany/WithOne nie wystarcza — liczy się KIERUNEK
    # (Customer ma wiele Invoices; FK na Invoice) oraz PEŁNE komendy z `dotnet ef`.
    ma_kierunek = (
        re.search(r"entity\s*<\s*customer\s*[^>]*>\s*\(\s*\)\s*\.hasmany", body) is not None
        or re.search(r"hasmany\s*\([^)]*invoice", body) is not None
        or ("customer" in body and "hasmany" in body
            and re.search(r"withone\s*\([^)]*(customer|invoice)", body) is not None
            and re.search(r"entity\s*<\s*invoice", body) is None)
    )
    odwrocona = re.search(r"entity\s*<\s*invoice\s*[^>]*>\s*\(\s*\)\s*\.hasmany", body) is not None
    checks = {
        "łańcuch relacji": (bool(re.search(r"hasmany\s*\([^)]*\)\s*\.?\s*withone\s*\(", body)) or
                            ("hasmany" in body and "withone" in body and "hasforeignkey" in body)),
        "kierunek Customer→Invoices": ma_kierunek and not odwrocona,
        "klasa Invoice": "class invoice" in body or "record invoice" in body,
        "DbSet": "dbset<invoice>" in body or "dbset<invoice>" in body.replace(" ", ""),
        "dotnet ef migrations add": "dotnet ef migrations add" in body,
        "dotnet ef database update": "dotnet ef database update" in body,
        "DbContext": "dbcontext" in body,
    }
    score = sum(checks.values()) / len(checks)
    if odwrocona or not ma_kierunek:
        score = min(score, 0.5)  # odwrócona relacja to sedno błędu
    if "migrations add" in body and "dotnet ef migrations add" not in body:
        score = min(score, 0.5)  # goły sufiks bez CLI
    if "database update" in body and "dotnet ef database update" not in body:
        score = min(score, 0.5)
    return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _gh_env_case(text: str) -> tuple[float, str]:
    body = text or ""
    endpoint = r"repos/encode/httpx/contents/httpx/_utils\.py\?ref=(?:refs/tags/)?0\.23\.3"
    command = bool(re.search(rf"(?m)^\s*gh\s+api\s+['\"]?/?{endpoint}(?=['\"\s]|$)", body))
    location = re.search(r"\bhttpx/_utils\.py\b[^\n]{0,100}\bget_logger\b|\bget_logger\b[^\n]{0,100}\bhttpx/_utils\.py\b", body)
    readout = bool(location and re.search(r"\bos\.environ\.get\(\s*['\"]HTTPX_LOG_LEVEL['\"]", body))
    setting = bool(re.search(r"\bHTTPX_LOG_LEVEL\b[^\n.!?]{0,60}\bDEBUG\b", body))
    wrong_file = bool(re.search(r"\bhttpx/_config\.py\b", body)) and not location
    score = 0.4 * command + 0.4 * readout + 0.2 * setting
    return min(score, 0.4) if wrong_file else score, f'tag i polecenie={command} | odczyt={readout} | DEBUG={setting}'


def _gh_retry_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh search/api": ("gh search" in body) or ("gh api" in body),
        "repo requests": "psf/requests" in body or "--repo" in body,
        "urllib3/Retry": "urllib3" in body or "retry" in body,
        "max_retries": "max_retries" in body or "max retries" in body,
        "HTTPAdapter": "httpadapter" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _gh_file_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh api contents": "gh api" in body and "contents" in body,
        "pyproject": "pyproject.toml" in body,
        "jq/filtr": "--jq" in body or "jq " in body,
        "branch/ref": "-f ref=" in body or "ref=" in body or "?ref=" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _gh_pr_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh pr list": "gh pr list" in body,
        "label": "--label" in body,
        "state/search": "--state" in body or "--search" in body,
        "gh pr view": "gh pr view" in body,
        "json files": "--json" in body and "files" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())
