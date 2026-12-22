"""Gradery kanału B dla partii core-v1 832–859 (C, C++, C#, TypeScript, HCL, polityka S3).

C i C++: program jest kompilowany i uruchamiany dwa razy, z danymi z polecenia i ze
zmienionymi. Wynik wpisany na sztywno nie nadąża za zmianą danych. Pozostałe języki
ocenia analiza statyczna kodu bez komentarzy.
"""

import re
from fnmatch import fnmatchcase

from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt

_STRING = r'"(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\'|`(?:[^`\\]|\\.)*`'
_CLOSING = {'(': ')', '{': '}', '[': ']', '<': '>'}


def _strip(code, line=r'//'):
    """Kod bez komentarzy; napisy zostają."""
    return re.sub(rf'({_STRING})|/\*.*?\*/|(?:{line})[^\n]*', lambda m: m[1] or ' ', code, flags=re.S)


def _outside_strings(pattern, replacement, code):
    pieces = re.split(rf'({_STRING})', code)
    return ''.join(piece if i % 2 else re.sub(pattern, replacement, piece) for i, piece in enumerate(pieces))


def _balanced(code, start):
    """Wnętrze nawiasu otwartego na pozycji `start` i pozycja za jego zamknięciem."""
    opening, closing, depth = code[start], _CLOSING[code[start]], 0
    for match in re.finditer(rf'{_STRING}|=>|[{re.escape(opening + closing)}]', code[start:], re.S):
        if match[0] == opening:
            depth += 1
        elif match[0] == closing:
            depth -= 1
            if not depth:
                return code[start + 1:start + match.start()], start + match.end()
    return code[start + 1:], len(code)


def _call(code, name):
    """Argumenty pierwszego wywołania `name(...)` albo None."""
    match = re.search(rf'{name}\s*\(', code)
    return _balanced(code, match.end() - 1)[0] if match else None


def _member(code, signature):
    """Ciało metody lub właściwości C#: blok albo wyrażenie po `=>`."""
    match = re.search(signature + r'\s*(=>|\{)', code)
    if not match:
        return ''
    if match[0].endswith('{'):
        return _balanced(code, match.end() - 1)[0]
    return code[match.end():].split(';', 1)[0]


def _split(text, separator):
    """Podział na najwyższym poziomie zagnieżdżenia."""
    parts, depth, current = [], 0, ''
    for char in text:
        depth += (char in '(<[{') - (char in ')>]}')
        if char == separator and not depth:
            parts.append(current)
            current = ''
        else:
            current += char
    return [part.strip() for part in [*parts, current]]


def _all_or_half(**criteria):
    """Niekompletne rozwiązanie dostaje najwyżej połowę, więc nie zalicza zadania."""
    share = sum(map(bool, criteria.values())) / len(criteria)
    detail = ', '.join(f'{label}={bool(value)}' for label, value in criteria.items())
    return (share if share == 1 else min(share, 0.5)), detail


def _source(text):
    blocks = re.findall(r'```[\w+#-]*[ \t]*\n(.*?)(?:```|\Z)', text or '', re.S)
    return '\n'.join(blocks) if blocks else (text or '')


# ── C i C++ ──────────────────────────────────────────────────────────────────

def _run(kind, code, expected, exact=False):
    from localbench.native import check_stdout, run_native
    result = run_native(kind, code, timeout_s=20)
    ok, detail = check_stdout(result, expected)
    if ok and exact and len([ln for ln in result['output'].splitlines() if ln.strip()]) != len(expected):
        return False, 'nadmiarowe linie wyniku'
    return ok, detail


def _native(needs=(), bans=(), variant=None, exact=False):
    """`needs` i `bans` dotyczą kodu bez komentarzy; `variant` zwraca (kod, oczekiwane linie) albo None."""
    def evaluate(task, code):
        source = _strip(code.replace('\\\n', '\n' if '#define' not in code else '\\\n'))
        for pattern, label in bans:
            if re.search(pattern, source):
                return 0.0, f'niedozwolone: {label}'
        for need, label in needs:
            if not (need(source) if callable(need) else re.search(need, source, re.S)):
                return 0.0, f'brak: {label}'
        ok, detail = _run(task.kind, code, task.expected_stdout, exact)
        if not ok:
            return 0.0, detail
        changed = variant(source) if variant else None
        if changed:
            ok, detail = _run(task.kind, *changed, exact)
            if not ok:
                return 0.0, 'po zmianie danych: ' + detail
        return 1.0, 'PASS' if changed else 'PASS (bez próby na zmienionych danych)'
    return evaluate


def _swap(pattern, replacement, expected):
    """Wariant: zamiana danych wejściowych w kodzie poza napisami."""
    def variant(source):
        changed = _outside_strings(pattern, replacement, source)
        return (changed, expected) if changed != source else None
    return variant


def _first_of(*variants):
    return lambda source: next(filter(None, (variant(source) for variant in variants)), None)


_LOOP = r'\b(?:for|while|do|goto)\b'


def _repeats(source):
    """Pętla albo funkcja wywołująca samą siebie."""
    return re.search(_LOOP, source) or any(
        re.search(rf'\b{match[1]}\s*\(', _balanced(source, match.end() - 1)[0])
        for match in re.finditer(r'\b(\w+)\s*\([^(){}]*\)\s*\{', source) if match[1] not in ('if', 'while', 'for', 'switch'))


def _area_in_class(source):
    match = re.search(r'\bclass\s+Prostokat\b[^{;]*\{', source)
    return bool(match) and re.search(r'\bint\s+pole\s*\(\s*(?:void)?\s*\)\s*const\b', _balanced(source, match.end() - 1)[0])


def _sum_variant(source):
    if re.search(r'\b50\s*\*\s*101\b|\b101\s*\*\s*50\b', source):
        return None  # wzór na pary: 50 zależy od zakresu, więc sama zamiana 101 go psuje
    return _swap(r'\b10([01])(?=[uUlL]*\b)', r'1\1', ['Suma: 55'])(source)


def _swap_harness(source):
    return ('#include <stdio.h>\n#define main lb_answer_main\n' + source + '\n#undef main\n'
            'int main(void) { int p = 11, q = -4; zamiana(&p, &q); printf("LB %d %d\\n", p, q); return 0; }\n',
            ['LB -4 11'])


_HEAP = '''#include <stdio.h>
#include <stdlib.h>
static void *lb_block; static size_t lb_size; static int lb_open;
static void *lb_malloc(size_t n) { lb_open++; lb_size = n; return lb_block = malloc(n); }
static void lb_free(void *p) {
    if (p && p == lb_block) {
        volatile unsigned char *b = p;
        for (size_t i = 0; i < lb_size; i++) b[i] = 0xAA;
        lb_open--;
    }
    free(p);
}
__attribute__((destructor)) static void lb_report(void) {
    printf("\\nLB %d\\n", lb_block && !lb_open && lb_size >= 5 * sizeof(int));
}
#define malloc(n) lb_malloc(n)
#define free(p) lb_free(p)
'''


def _main_calls_swap(source):
    match = re.search(r'\bmain\s*\([^)]*\)\s*\{', source)
    return bool(match) and re.search(r'\bzamiana\s*\(', _balanced(source, match.end() - 1)[0])


def _range_for_sum(source):
    for match in re.finditer(r'\bfor\s*\(', source):
        head, end = _balanced(source, match.end() - 1)
        parts = re.split(r'(?<!:):(?!:)', head)
        if ';' in head or len(parts) != 2:
            continue
        rest = source[end:].lstrip()
        body = _balanced(rest, 0)[0] if rest.startswith('{') else rest.split(';', 1)[0]
        target = parts[1].strip()
        is_vector = 'vector' in target or re.search(rf'\bvector\s*<\s*int\s*>\s*&?\s*{re.escape(target)}\b', source)
        if is_vector and re.search(r'\+=|=\s*\w+\s*\+\s*\w+', body):
            return True
    return False


def _sort_with_lambda(source):
    arguments = _call(source, r'\bsort')
    if arguments is None:
        return False
    last = _split(re.sub(r'\[([^\]]*)\](?=\s*[({])', '@lambda', arguments), ',')
    return '@lambda' in arguments or any('@lambda' in part for part in last) or bool(
        re.search(rf'\b{re.escape(last[-1])}\s*=\s*\[', source))


def _counts_in_map(source):
    match = re.search(r'\bmap\s*<\s*char\s*,\s*int\s*(?:,[^;{(]*)?>\s*(\w+)', source)
    return bool(match) and re.search(rf'\b{match[1]}\s*(?:\[|\.\s*(?:insert|emplace|try_emplace|find|at)\b)', source)


NATIVE_CHECKS = {
    'c-struct-srednia': (_native(
        needs=((r'struct\s+Punkt\s*\{[^}]*\bdouble\b', 'struct Punkt'), (r'(?:\.|->)\s*x\b', 'odczyt pola x')),
        bans=((r'"[^"\n]*3\.00', 'wynik wpisany w napisie'),),
        variant=_first_of(_swap(r'\b1(?:\.0*)?(\s*,\s*(?:\.y\s*=\s*)?2\b)', r'4\1', ['Srednia x: 4.00']),
                          _swap(r'(\.x\s*=\s*)1(?:\.0*)?(?=\s*;)', r'\g<1>4', ['Srednia x: 4.00']))),
        'c:mean-of-struct-field-on-changed-points-v1'),
    'u-top-c-liczby-doskonale': (_native(
        needs=((_repeats, 'pętla'),), bans=((r'(?<!\d)(?:496|8128)(?!\d)', 'liczby wpisane na sztywno'),),
        variant=_swap(r'\b(?:10000|9999)\b', lambda m: {'10000': '500', '9999': '499'}[m[0]], ['6', '28', '496']),
        exact=True), 'c:perfect-numbers-on-changed-limit-exact-lines-v1'),
    'c-tablica-max': (_native(
        needs=((r'-\s*2\b', 'tablica z polecenia'),), bans=((r'"[^"\n]*Maks: 9', 'wynik wpisany w napisie'),),
        variant=_swap(r'\b4\s*,\s*-\s*2\s*,\s*9\s*,\s*9\s*,\s*1\s*,\s*0\b', '4, -2, 12, 9, 1, 0', ['Maks: 12'])),
        'c:array-maximum-on-changed-data-v1'),
    'c-wskazniki-zamiana': (_native(
        needs=((r'\bvoid\s+zamiana\s*\(\s*int\s*\*\s*\w+\s*,\s*int\s*\*\s*\w+\s*\)', 'void zamiana(int *, int *)'),
               (_main_calls_swap, 'wywołanie zamiana w main')),
        bans=((r'"[^"\n]*a=7 b=3', 'wynik wpisany w napisie'),), variant=_swap_harness),
        'c:swap-function-called-on-other-values-v1'),
    'c-petla-suma': (_native(
        needs=((lambda source: _repeats(source) or '*' in source, 'obliczenie sumy'),
               (r'\b10[01][uUlL]*\b', 'zakres do 100')), bans=((r'\b50[05]0\b', 'wynik wpisany na sztywno'),),
        variant=_sum_variant), 'c:range-sum-on-changed-limit-v1'),
    'c-napisy-dlugosc': (_native(
        needs=((lambda source: _repeats(source) or 'sizeof' in source, 'liczenie znaków'),),
        bans=((r'\bstrn?len\b', 'strlen'), (r'"[^"\n]*Dlugosc: 10', 'wynik wpisany w napisie')),
        variant=lambda source: (source.replace('"localbench"', '"abc"'), ['Dlugosc: 3'])
        if '"localbench"' in source else None), 'c:string-length-without-strlen-on-changed-text-v1'),
    'c-malloc-tablica': (_native(
        needs=((r'\bmalloc\s*\(', 'malloc'), (r'\bfree\s*\(', 'free')),
        bans=((r'"[^"\n]*0 1 4 9 16', 'wynik wpisany w napisie'),),
        variant=lambda source: (_HEAP + source, ['0 1 4 9 16', 'LB 1'])),
        'c:heap-array-size-release-and-use-before-free-v1'),
    'cpp-unique-ptr': (_native(
        needs=((r'\bmake_unique\s*<\s*int\s*>\s*\(\s*42\s*\)', 'make_unique<int>(42)'),
               (r'(?:=|\w\s*[({])\s*(?:std\s*::\s*)?move\s*\(', 'przekazanie własności przez move')),
        bans=((r'"[^"\n]*42', 'wynik wpisany w napisie'),),
        variant=_swap(r'(make_unique\s*<\s*int\s*>\s*\(\s*)42', r'\g<1>43', ['Wartosc: 43', 'Po move: 43'])),
        'cpp:ownership-transfer-on-changed-value-v1'),
    'cpp-sort-lambda': (_native(
        needs=((_sort_with_lambda, 'std::sort z lambdą'),
               (r'5\s*,\s*2\s*,\s*8\s*,\s*1\s*,\s*9|push_back', 'dane z polecenia')),
        bans=((r'"[^"\n]*9 8 5 2 1', 'wynik wpisany w napisie'),),
        variant=_swap(r'\b5\s*,\s*2\s*,\s*8\s*,\s*1\s*,\s*9\b', '5, 2, 8, 1, 3', ['8 5 3 2 1'])),
        'cpp:sort-with-lambda-on-changed-data-v1'),
    'cpp-mapa-czestosc': (_native(
        needs=((_counts_in_map, 'zliczanie w std::map<char, int>'), (r'"aba"|\'a\'\s*,\s*\'b\'\s*,\s*\'a\'', 'napis aba')),
        bans=((r'"[^"\n]*(?:a=2|b=1)', 'wynik wpisany w napisie'),),
        variant=lambda source: (source.replace('"aba"', '"cabcc"'), ['a=1', 'b=1', 'c=3'])
        if '"aba"' in source else None), 'cpp:map-frequencies-on-changed-text-v1'),
    'cpp-vector-suma': (_native(
        needs=((r'\bvector\s*<\s*int\s*>', 'std::vector<int>'), (_range_for_sum, 'suma w range-based for po wektorze')),
        bans=((r'\b15\b', 'wynik wpisany na sztywno'),),
        variant=_swap(r'\b1\s*,\s*2\s*,\s*3\s*,\s*4\s*,\s*5\b', '1, 2, 3, 4, 50', ['Suma: 60'])),
        'cpp:range-for-vector-sum-on-changed-data-v1'),
    'cpp-klasa-prostokat': (_native(
        needs=((_area_in_class, 'class Prostokat z metodą int pole() const'),
               (r'(?:\.|->)\s*pole\s*\(', 'wywołanie pole()')),
        bans=((r'"[^"\n]*Pole: 20', 'wynik wpisany w napisie'),),
        variant=_first_of(
            _swap(r'\b4(\s*,\s*)5\b', r'6\g<1>8', ['Pole: 48']),
            lambda source: (_outside_strings(r'(\bh\s*[={]\s*)5\b', r'\g<1>8', _outside_strings(
                r'(\bw\s*[={]\s*)4\b', r'\g<1>6', source)), ['Pole: 48'])
            if re.search(r'\bw\s*[={]\s*4\b', source) and re.search(r'\bh\s*[={]\s*5\b', source) else None)),
        'cpp:const-area-method-on-changed-size-v1'),
}


# ── C# ───────────────────────────────────────────────────────────────────────

def aspnet_middleware(text, _ref=''):
    code = _strip(_source(text))
    names = {'next', '_next', *re.findall(r'\bRequestDelegate\s+(\w+)', code)}
    forward = re.search(rf'\b(?:await|return)\s+(?:this\.)?(?:{"|".join(names)})(?:\.Invoke)?\s*\(', code)
    hook = re.search(r'\bOnStarting\s*\(', code)
    callback = _balanced(code, hook.end() - 1)[0] if hook else ''
    constants = re.findall(r'(\w+)\s*=\s*"X-Elapsed-Ms"', code)
    header = '"X-Elapsed-Ms"' in callback or any(re.search(rf'\b{name}\b', callback) for name in constants)
    middleware = (forward and hook and hook.start() < forward.start() and header
                  and re.search(r'Elapsed(?!-Ms)', callback) and re.search(r'\bStopwatch\b', code[:hook.start()])
                  and re.search(r'\bRequestDelegate\b|\bapp\.Use\s*\(', code))
    registered = re.search(r'\bUseMiddleware\s*(?:<\s*\w+\s*>|\(\s*typeof)|\bapp\.Use\s*\(', code)
    scoped = re.search(r'\bAddScoped\s*(?:<\s*IMyService\s*,\s*\w+\s*>|\(\s*typeof\(IMyService\)\s*,\s*typeof)', code)
    score = 0.5 * bool(middleware) + 0.25 * bool(registered) + 0.25 * bool(scoped)
    return score, f'naglowek={bool(middleware)}, rejestracja={bool(registered)}, scoped={bool(scoped)}'


def dependency_injection(text, _ref=''):
    code = _strip(_source(text))
    section = r'\w+(?:\.\w+)*\.Get(?:Required)?Section\s*\('
    options = re.search(rf'\bConfigure\s*<\s*AppSettings\s*>\s*\(\s*{section}', code) or re.search(
        rf'\bAddOptions\s*<\s*AppSettings\s*>\s*\(\s*\)\s*\.\s*(?:Bind\s*\(\s*{section}|BindConfiguration\s*\()', code)
    sender = re.search(r'\bAddScoped\s*(?:<\s*IEmailSender\s*,\s*SmtpEmailSender\s*>|'
                       r'<\s*IEmailSender\s*>\s*\([^;]*new\s+SmtpEmailSender|'
                       r'\(\s*typeof\(IEmailSender\)\s*,\s*typeof\(SmtpEmailSender\))', code)
    return _all_or_half(nadawca=sender, opcje=options and re.search(r'\bServices\b', code),
                        klient=re.search(r'\bAddHttpClient\s*<\s*IPaymentClient\s*,\s*\w+\s*>', code))


def async_download(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\basync\s+Task\s*<\s*string\s*>\s+GetDataAsync\s*\([^)]*\bCancellationToken\s+(\w+)', code)
    token = signature[1] if signature else 'ct'
    request = _call(code, r'\.\s*(?:GetStringAsync|GetAsync|SendAsync)') or ''
    linked = re.search(rf'CreateLinkedTokenSource\s*\([^)]*\b{token}\b', code) and re.search(r'\.Token\b', request)
    awaits = len(re.findall(r'\bawait\b(?!\s+using\b)', code))
    configured = len(re.findall(r'\.\s*ConfigureAwait\s*\(\s*(?:continueOnCapturedContext\s*:\s*)?false\s*\)', code))
    return _all_or_half(
        metoda=signature and awaits and re.search(r'\b(?:GetStringAsync|ReadAsStringAsync)\s*\(', code),
        token=re.search(rf'\b{token}\b', request) or linked, kontekst=awaits and configured >= awaits,
        bez_blokowania=signature and not re.search(r'\.Result\b|\.Wait\s*\(|GetResult\s*\(', code))


def _axis(pattern, value):
    pattern = pattern.strip()
    if re.fullmatch(r'_|(?:var|int)\s+\w+', pattern):
        return True
    negated = pattern.startswith('not ')
    number = re.fullmatch(r'-?\d+', pattern[4:].strip() if negated else pattern)
    return bool(number) and (int(number[0]) == value) != negated


def _arm_matches(pattern, x, y):
    if pattern is None:
        return True
    inner = pattern[pattern.index('(' if '(' in pattern else '{') + 1:-1]
    if '(' in pattern:
        parts = inner.split(',')
        return len(parts) == 2 and _axis(parts[0], x) and _axis(parts[1], y)
    fields = dict(re.findall(r'\b([XY])\s*:\s*([^,]+)', inner))
    return bool(fields) and _axis(fields.get('X', '_'), x) and _axis(fields.get('Y', '_'), y)


def record_patterns(text, _ref=''):
    code = _strip(_source(text))
    arms, previous = [], 0
    for literal in re.finditer(r'"(origin|on Y axis|on X axis|other)"', code):
        patterns = re.findall(r'\([^(){}]*\)|\{[^{}();]*:[^{}();]*\}|(?<!\w)_(?!\w)', code[previous:literal.start()])
        arms.append((None if not patterns or patterns[-1] == '_' else patterns[-1], literal[1]))
        previous = literal.end()

    def describe(x, y):
        return next((label for pattern, label in arms if _arm_matches(pattern, x, y)), None)

    return _all_or_half(
        rekord=re.search(r'\brecord\s+(?:class\s+|struct\s+)?Point\s*\(\s*int\s+X\s*,\s*int\s+Y\s*\)', code)
        and re.search(r'\bstring\s+Describe\s*\(\s*Point\s+\w+\s*\)', code),
        origin=describe(0, 0) == 'origin', os_y=describe(0, 5) == 'on Y axis',
        os_x=describe(5, 0) == 'on X axis', inne=describe(5, -3) == 'other')


def dispose_pattern(text, _ref=''):
    code = _strip(_source(text))
    opened = r'(\w+)\s*=\s*(?:System\.IO\.)?(?:File\.Open\w*\s*\(|new\s+(?:System\.IO\.)?(?:FileStream|StreamReader)\s*\()'
    declaration = re.search(r'\bclass\s+FileReader\s*(\()?[^{]*\bIDisposable\b', code)
    constructor = code if declaration and declaration[1] else _member(
        code, r'(?<![\w~])(?<!new )FileReader\s*\([^)]*\)(?:\s*:\s*\w+\s*\([^)]*\))?')
    stream = re.search(opened, constructor) or re.search(  # `FileStream f = new(path)`
        r'\b(?:FileStream|StreamReader)\s*\??\s+(\w+)\s*=\s*new\s*\(', constructor)
    inner = _member(code, r'\bvoid\s+Dispose\s*\(\s*bool\s+\w+\s*\)')
    outer = _member(code, r'\bvoid\s+Dispose\s*\(\s*\)')
    invalid = re.search(r'\bsealed\s+class\s+FileReader', code) and re.search(r'\bvirtual\s+void\s+Dispose', code)
    return _all_or_half(
        otwarcie=declaration and stream,
        zamkniecie=stream and re.search(rf'\b{stream[1]}\s*[?!]?\.\s*(?:Dispose|Close)\s*\(', inner),
        jednokrotnosc=re.search(r'\bif\s*\(\s*!?\s*_disposed\b', inner) and re.search(r'\b_disposed\s*=\s*true\b', inner),
        wzorzec=re.search(r'\bDispose\s*\(\s*(?:\w+\s*:\s*)?true\s*\)', outer) and not invalid)


def person_equality(text, _ref=''):
    code = _strip(_source(text))
    typed = _member(code, r'\bbool\s+Equals\s*\(\s*Person\s*\??\s*\w+\s*\)')
    untyped = _member(code, r'\boverride\s+bool\s+Equals\s*\(\s*object\s*\??\s*\w+\s*\)')
    hashed = _member(code, r'\boverride\s+int\s+GetHashCode\s*\(\s*\)')
    equal = _member(code, r'\boperator\s*==\s*\([^)]*\)')
    unequal = _member(code, r'\boperator\s*!=\s*\([^)]*\)')
    either = re.search(r'\bName\s*==[^;&|]*\|\|\s*\(?\s*Age\s*==|\bAge\s*==[^;&|]*\|\|\s*\(?\s*Name\s*==', typed)
    null_safe = r'\bis\s+(?:not\s+)?null\b|[!=]=\s*null\b|ReferenceEquals\s*\(|\bis\s*\{|\bis\s+Person\b'
    safe_operator = (r'(?<![.\w])(?:object\.|Object\.)?Equals\s*\(\s*\w+\s*,\s*\w+\s*\)|\?\.\s*Equals|'
                     r'\bis\s+null\b|ReferenceEquals\s*\(|EqualityComparer|\(object\??\)')
    recursive = re.search(r'(?<!\))\b\w+\s*==\s*null\b', re.sub(r'\(object\??\)\s*\w+', '(x)', equal))
    return _all_or_half(
        rowne=all(re.search(rf'\b{field}\b', typed) for field in ('Name', 'Age')) and not either
        and re.search(null_safe, typed) and re.search(r'\bIEquatable\s*<\s*Person\s*>', code),
        obiekt=re.search(r'\bEquals\s*\(', untyped) and 'Person' in untyped + ' ' or (
            all(field in untyped for field in ('Name', 'Age')) and 'Person' in untyped),
        skrot=all(re.search(rf'\b{field}\b', hashed) for field in ('Name', 'Age')),
        operator_rowne=re.search(safe_operator, equal) and not recursive,
        operator_rozne=re.search(r'!(?!=)', unequal))


def counter(text, _ref=''):
    raw = _source(text)
    code = _strip(raw)
    comments = ' '.join(m[0] for m in re.finditer(rf'{_STRING}|/\*.*?\*/|//[^\n]*', raw, re.S)
                        if m[0].startswith(('//', '/*'))).lower()
    increment = _member(code, r'\bvoid\s+Increment\s*\(\s*\)')
    value = _member(code, r'\bint\s+Value')
    atomic = re.search(r'\bInterlocked\s*\.\s*(?:Increment\s*\(\s*ref\s+(\w+)\s*\)|Add\s*\(\s*ref\s+(\w+)\s*,\s*1\s*\))', increment)
    lock = re.search(r'\block\s*\(\s*(\w+)\s*\)', increment)
    field = lock and re.search(r'(\w+)\s*(?:\+\+|\+=\s*1\b)|\+\+\s*(\w+)|(\w+)\s*=\s*\3\s*\+\s*1\b', increment[lock.end():])
    safe_read = False
    if atomic:
        name = atomic[1] or atomic[2]
        safe_read = re.search(rf'\b(?:Volatile\s*\.\s*Read|Interlocked\s*\.\s*\w+)\s*\(\s*ref\s+{name}\b', value) or (
            re.search(rf'\bvolatile\s+int\s+{name}\b', code) and re.search(rf'\b{name}\b', value))
        if not re.search(rf'\b{name}\b', value):
            atomic = None  # Value czyta inne pole
    elif field:
        name = next(filter(None, field.groups()))
        safe_read = re.search(rf'\block\s*\(\s*{lock[1]}\s*\)', value) and re.search(rf'\b{name}\b', value)
    explained = re.search(r'odczyt|odczyta|pobra|\bread|\bload', comments) and re.search(
        r'zapis|\bwrit|\bstor|trzy|three|kilk|osobn', comments)
    score = 0.5 * bool(atomic or field) + 0.25 * bool(safe_read) + 0.25 * bool(explained)
    return score, f'zwiekszenie={bool(atomic or field)}, odczyt={bool(safe_read)}, komentarz={bool(explained)}'


def dto_validation(text, _ref=''):
    code = _strip(_source(text))
    record = re.search(r'\brecord\s+(?:class\s+)?CreateUserDto\s*([({])', code)
    body = _balanced(code, record.end() - 1)[0] if record else ''
    attributes = {name: groups for groups, name in re.findall(
        r'((?:\[[^\]]*\]\s*)+)(?:public\s+)?(?:required\s+)?\w+\??\s+(Email|Age|Name)\b', body)}
    if record and record[1] == '(':
        # [property: …] w rekordzie pozycyjnym: MVC zgłasza wyjątek zamiast walidować.
        attributes = {name: groups for name, groups in attributes.items() if not re.search(r'\[\s*property\s*:', groups)}
    email, age, name = (attributes.get(key, '') for key in ('Email', 'Age', 'Name'))
    length = re.search(r'\bStringLength\s*\(\s*(?:maximumLength\s*:\s*)?50\s*,[^)]*\bMinimumLength\s*=\s*2\b', name) or re.search(
        r'\bLength\s*\(\s*2\s*,\s*50\s*\)', name) or (
        re.search(r'\bMinLength\s*\(\s*2\b', name) and re.search(r'\bMaxLength\s*\(\s*50\b|\bStringLength\s*\(\s*50\b', name))
    prose = re.sub(r'\bnie\s+(?:musi\w*|trzeba|wymaga)\b', '', (text or '').lower())
    explained = re.search(r'modelstate|walid|sprawdz', prose) and re.search(r'\b400\b|badrequest', prose) and not re.search(
        r'\bnie\s+(?:zwraca|zwróci|sprawdza|waliduje)\b', prose)
    return _all_or_half(email=re.search(r'\bRequired\b', email) and re.search(r'\bEmailAddress\b', email),
                        wiek=re.search(r'\bRange\s*\(\s*18\s*,\s*120\b', age), nazwa=length, wyjasnienie=explained)


# ── TypeScript ───────────────────────────────────────────────────────────────

def string_array_guard(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\bisStringArray\s*(?:=\s*(?:function\s*\w*\s*)?)?\(\s*(\w+)\s*:\s*unknown\s*\)\s*:\s*'
                          r'\1\s+is\s+(?:string\[\]|Array\s*<\s*string\s*>)', code)
    if not signature:
        return _all_or_half(sygnatura=False, tablica='Array.isArray' in code, elementy=False)
    x, body = signature[1], code[signature.end():]
    body = re.sub(rf'\(\s*{x}\s+as\s+[^)]*\)', x, body)
    is_string, not_string = (rf'typeof\s+\w+\s*{sign}==?\s*[\'"]string[\'"]' for sign in ('=', '!'))
    array = re.search(rf'(?<!!)\bArray\.isArray\(\s*{x}\s*\)\s*&&|\bif\s*\(\s*!\s*Array\.isArray\(\s*{x}\s*\)\s*\)\s*\{{?\s*'
                      rf'return\s+false|\bif\s*\(\s*Array\.isArray\(\s*{x}\s*\)\s*\)', body)
    every, some = (re.search(rf'(!?)\s*\b{x}\s*\.\s*{name}\s*\(', body) for name in ('every', 'some'))
    callback = _balanced(body, every.end() - 1)[0].strip() if every else ''
    if re.fullmatch(r'\w+', callback) and (named := re.search(rf'\b{callback}\s*(?:=|\()', code)):
        callback = code[named.end():].split(';', 1)[0]
    elements = every and not every[1] and re.search(is_string, callback)
    elements = elements or (some and some[1] and re.search(not_string, _balanced(body, some.end() - 1)[0]))
    loop = re.search(rf'\bfor\s*\(\s*(?:const|let)\s+(\w+)\s+of\s+{x}\s*\)', body)
    elements = elements or (loop and re.search(
        rf'if\s*\(\s*typeof\s+{loop[1]}\s*!==?\s*[\'"]string[\'"]\s*\)\s*\{{?\s*return\s+false', body)
        and re.search(r'return\s+true', body))
    return _all_or_half(sygnatura=True, tablica=array and '||' not in body, elementy=elements)


_USER = frozenset({'id', 'name', 'email', 'createdAt'})


def _type_fields(expression, aliases, depth=0):
    """Pola typu jako {nazwa: czy opcjonalne} albo None dla nieznanej konstrukcji."""
    expression = expression.strip()
    if depth > 8 or not expression:
        return None
    parts = _split(expression, '&')
    if len(parts) > 1:
        resolved = [_type_fields(part, aliases, depth + 1) for part in parts]
        if None in resolved:
            return None
        return {name: all(fields[name] for fields in resolved if name in fields)
                for fields in resolved for name in fields}
    if expression == 'User':
        return dict.fromkeys(_USER, False)
    if expression in aliases:
        return _type_fields(aliases[expression], aliases, depth + 1)
    generic = re.fullmatch(r'(Partial|Pick|Omit|Readonly)\s*<(.*)>', expression, re.S)
    if not generic:
        return None
    arguments = _split(generic[2], ',')
    fields = _type_fields(arguments[0], aliases, depth + 1)
    if fields is None:
        return None
    if generic[1] == 'Partial':
        return dict.fromkeys(fields, True)
    if generic[1] == 'Readonly':
        return fields
    keys = arguments[1] if len(arguments) > 1 else ''
    names = set(re.findall(r'[\'"](\w+)[\'"]', aliases.get(keys, keys)))
    return {name: optional for name, optional in fields.items() if (name in names) == (generic[1] == 'Pick')}


def user_patch(text, _ref=''):
    code = _strip(_source(text))
    aliases = dict(re.findall(r'\btype\s+(\w+)\s*=\s*([^;]+?)\s*(?:;|(?=\n\s*(?:export|type|interface)\b)|\Z)', code))
    aliases.update(re.findall(r'\binterface\s+(\w+)\s+extends\s+([^{]+?)\s*\{\s*\}', code))
    fields = _type_fields(aliases.pop('UserPatch', ''), aliases) or {}
    return _all_or_half(pola=set(fields) == {'name', 'email'}, opcjonalne=fields and all(fields.values()))


def _statement(code, start):
    """Blok albo pojedyncza instrukcja zaczynająca się na pozycji `start`."""
    rest = code[start:].lstrip()
    if rest.startswith('{'):
        return _balanced(rest, 0)[0]
    return re.split(r';|\n\s*\n', rest, maxsplit=1)[0]


def fetch_json(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\basync\s+function\s+fetchJson\s*<\s*T\b[^>]*>\s*\(\s*\w+\s*:\s*string|'
                          r'\bfetchJson\s*=\s*async\s*<\s*T\b[^>]*>\s*\(\s*\w+\s*:\s*string', code)
    response = re.search(r'\b(?:const|let)\s+(\w+)(?:\s*:\s*Response)?\s*=\s*await\s+fetch\s*\(', code)
    failure = parsed = False
    if response:
        name = response[1]
        guard = re.search(rf'\bif\s*\(\s*(?:!\s*{name}\.ok|{name}\.ok\s*===?\s*false)\s*\)', code)
        if guard:
            branch = _statement(code, guard.end())
            carriers = re.findall(rf'\b(\w+)\s*=\s*[^;]*\b{name}\.status\b', branch)
            thrown = re.search(r'\bthrow\b(.*)', branch, re.S)
            failure = thrown and (re.search(rf'\b{name}\.status\b', thrown[1])
                                  or any(re.search(rf'\b{carrier}\b', thrown[1]) for carrier in carriers))
        data = re.findall(rf'\b(\w+)(?:\s*:\s*[\w<>]+)?\s*=\s*\(?\s*(?:await\s+)?{name}\.json\s*\(', code)
        parsed = re.search(rf'\breturn\b[^;]*\b{name}\.json\s*\(\s*\)', code) or any(
            re.search(rf'\breturn\s+{variable}\b', code) for variable in data)
    return _all_or_half(sygnatura=signature and re.search(r'\bPromise\s*<\s*T\s*>', code), blad=failure, json=parsed)


def _factors(expression, shape):
    value = re.sub(rf'\b{shape}\s*\.\s*|\s|[()](?![\w.]*,)', '', expression)
    value = re.sub(r'Math\.pow\(?(\w+),2\)?|(\w+)\*\*2', lambda m: '{0}*{0}'.format(m[1] or m[2]), value)
    return sorted(value.replace('Math.PI', 'PI').split('*'))


def shape_area(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\barea\s*(?:=\s*)?\(\s*(\w+)\s*:\s*Shape\s*\)', code)
    shape = signature[1] if signature else 'shape'
    branches = {}
    for match in re.finditer(r'\bcase\s*[\'"](circle|square)[\'"]\s*:(.*?)(?=\bcase\b|\bdefault\b|\Z)', code, re.S):
        returned = re.search(r'\breturn\s+([^;\n}]+)', match[2])
        branches[match[1]] = _factors(returned[1], shape) if returned else None
    helpers = re.findall(r'\b(?:function\s+)?(\w+)\s*(?:=\s*)?\(\s*\w+\s*:\s*never\b', code)
    exhaustive = re.search(rf':\s*never\s*=\s*{shape}\b(?!\s*(?:as\b|\.))|\b{shape}\s+satisfies\s+never\b', code) or any(
        re.search(rf'\b{helper}\s*\(\s*{shape}\s*\)', code) for helper in helpers)
    return _all_or_half(switch=re.search(rf'\bswitch\s*\(\s*{shape}\.kind\s*\)', code),
                        kolo=branches.get('circle') == ['PI', 'r', 'r'], kwadrat=branches.get('square') == ['a', 'a'],
                        never=exhaustive)


def debounced_hook(text, _ref=''):
    code = _strip(_source(text))
    state = re.search(r'\[\s*(\w+)\s*,\s*(\w+)\s*\]\s*=\s*(?:React\.)?useState\b', code)
    match = re.search(r'\buseEffect\s*\(', code)
    if not state or not match:
        return 0.0, 'brak useState albo useEffect'
    effect, end = _balanced(code, match.end() - 1)
    timer = re.search(r'([\w.]+)(?:\s*:[^=;]+)?\s*=\s*(?:window\.|globalThis\.)?setTimeout\s*\(', effect)
    arguments = _balanced(effect, timer.end() - 1)[0] if timer else ''
    delayed = re.search(rf'\b{state[2]}\b', arguments) and re.search(r'\bvalue\b', arguments) and any(
        part == 'delayMs' for part in _split(arguments.replace('=>', ''), ',')[1:])
    cleanup = timer and re.search(r'\breturn\s*(?:\(\s*\)\s*=>|function\s*\(\s*\))\s*\{?\s*(?:if\s*\([^)]*\)\s*)?'
                                  rf'(?:window\.|globalThis\.)?clearTimeout\s*\(\s*{re.escape(timer[1])}\b', effect)
    dependencies = re.search(r'\[([^\[\]]*)\]\s*,?\s*\Z', effect)
    names = {name.strip() for name in dependencies[1].split(',')} if dependencies else set()
    return _all_or_half(opoznienie=delayed, sprzatanie=cleanup, zaleznosci={'value', 'delayMs'} <= names,
                        wynik=re.search(rf'\breturn\s+{state[1]}\b', code[end:]))


def safe_greeting(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\bgreet\s*(?::[^=]+)?(?:=\s*(?:function\s*\w*\s*)?)?\(\s*(\w+)\s*(\?)?\s*'
                          r'(?::\s*([^,)=]+))?(?:=\s*([^,)]+))?\)', code)
    if not signature:
        return 0.0, 'brak funkcji greet z parametrem'
    name, optional, kind, default = signature.groups()
    body = code[signature.end():]
    # Zostają wyrażenia: `!` w treści powitania nie jest operatorem.
    bare = re.sub(_STRING, lambda m: ' ; '.join(re.findall(r'\$\{([^}]*)\}', m[0])) + ' ;' if m[0][0] == '`' else '""', body)
    if re.search(r'[\w\])]!(?!=)', bare):
        return 0.0, 'operator `!` zakazany w poleceniu'
    fallback = default and default.strip() not in ('undefined', 'null')
    condition = (rf'(?:!\s*{name}|{name}(?:\s*[!=]==?\s*(?:null|undefined|""))?|typeof\s+{name}\s*[!=]==?\s*""|'
                 rf'{name}\.(?:trim\(\)|length)(?:\s*[!=>]+\s*(?:""|0))?)')
    handled = fallback or re.search(rf'\b{name}(?:\?\.trim\(\))?\s*(?:\?\?|\|\|)|(?<![\w$]){condition}\s*\)?\s*\?(?![?.])', bare)
    for branch in re.finditer(rf'\bif\s*\(\s*{condition}(?:\s*(?:\|\||&&)\s*{condition})*\s*\)', bare):
        handled = handled or re.search(rf'\breturn\b|\b{name}\s*=(?!=)', _statement(bare, branch.end()))
    accepts_none = optional or default or re.search(r'\b(?:undefined|null)\b', kind or '')
    return _all_or_half(opcjonalne=accepts_none, brak_imienia=handled)


# ── polityka S3 i Terraform ──────────────────────────────────────────────────

def _list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def bucket_policy(text, _ref=''):
    from localbench.util import first_json
    data = first_json(text)
    statements = [s for s in _list(data.get('Statement')) if isinstance(s, dict)] if isinstance(data, dict) else []
    if not statements:
        return 0.0, 'brak JSON polityki'

    def everyone(statement):
        principal = statement.get('Principal')
        return principal == '*' or isinstance(principal, dict) and '*' in _list(principal.get('AWS'))

    def referer(statement):
        condition = statement.get('Condition')
        for operator, keys in (condition.items() if isinstance(condition, dict) else ()):
            if operator in ('StringLike', 'StringEquals') and isinstance(keys, dict):
                values = [v for key, value in keys.items() if key.lower() == 'aws:referer' for v in _list(value)]
                if values:
                    return all(re.fullmatch(r'https://example\.com(?:/.*)?', str(v)) for v in values)
        return False

    def covers(statement, field, sample):
        patterns, excluded = statement.get(field), statement.get('Not' + field)
        if patterns is not None:
            return any(fnmatchcase(sample.lower(), str(p).lower()) for p in _list(patterns))
        return excluded is not None and not any(fnmatchcase(sample.lower(), str(p).lower()) for p in _list(excluded))

    allows = [s for s in statements if s.get('Effect') == 'Allow']
    target = next((s for s in allows if everyone(s)), allows[0] if allows else {})
    resources = [str(r) for r in _list(target.get('Resource'))]
    prefix = bool(resources) and all(re.fullmatch(r'arn:aws:s3:::[^/]+/public/\*', r) for r in resources)
    sample = resources[0].replace('*', 'plik.txt') if resources else ''
    blocked = any(s.get('Effect') == 'Deny' and (everyone(s) or 'NotPrincipal' in s) and not s.get('Condition')
                  and covers(s, 'Action', 's3:GetObject') and covers(s, 'Resource', sample) for s in statements)
    if blocked:
        return 0.0, 'bezwarunkowe Deny blokuje także dozwolony odczyt'
    return _all_or_half(wszyscy=target and everyone(target), tylko_odczyt=_list(target.get('Action')) == ['s3:GetObject'],
                        prefiks=prefix, referer=referer(target), bez_innych_zezwolen=len(allows) == 1)


def terraform_instances(text, _ref=''):
    code = _strip(_source(text), r'//|\#')
    values = {}
    for block in re.finditer(r'\blocals\s*\{', code):
        for name, value in re.findall(r'(?m)^\s*(\w+)\s*=\s*(\[[^\]]*\]|[^\n]+)', _balanced(code, block.end() - 1)[0]):
            values['local.' + name] = value.strip()
    for block in re.finditer(r'\bvariable\s+"(\w+)"\s*\{', code):
        if default := re.search(r'\bdefault\s*=\s*(\[[^\]]*\]|[^\n}]+)', _balanced(code, block.end() - 1)[0]):
            values['var.' + block[1]] = default[1].strip()
    resource = re.search(r'\bresource\s+"aws_instance"\s+"(\w+)"\s*\{', code)
    if not resource:
        return 0.0, 'brak zasobu aws_instance'
    body = _balanced(code, resource.end() - 1)[0]

    def argument(name):
        found = re.search(rf'(?m)^\s*{name}\s*=\s*([^\n]+)', body)
        value = found[1].strip() if found else ''
        return values.get(value, value)

    count = argument('count')
    if sized := re.fullmatch(r'length\(\s*([\w.]+)\s*\)', count):
        entries = values.get(sized[1], '')
        count = str(len([e for e in entries.strip('[]').split(',') if e.strip()])) if entries.startswith('[') else ''
    named = re.search(r'\bName"?\s*[=:]\s*([^\n]+)', body)
    used = re.findall(r'\blocal\.\w+', named[1]) if named else []
    outputs = ' '.join(_balanced(code, m.end() - 1)[0] for m in re.finditer(r'\boutput\s+"[^"]+"\s*\{', code))
    address = rf'aws_instance\.{resource[1]}'
    return _all_or_half(
        instancje=count == '3' and argument('instance_type') == '"t3.micro"',
        podsieci=re.search(r'\bsubnet_id\s*=\s*(?:var\.subnet_ids\s*\[\s*count\.index\b|'
                           r'element\(\s*var\.subnet_ids\s*,\s*count\.index\b)', body),
        nazwy=any(name in values for name in used) and 'count.index' in named[1],
        lista_id=re.search(rf'{address}(?:\[\*\]|\.\*)\.id\b|\[\s*for\s+(?:\w+\s*,\s*)?(\w+)\s+in\s+{address}\s*:\s*\1\.id\s*\]',
                           outputs))


RUBRICS = {
    'asp-middleware': (aspnet_middleware, 'csharp:elapsed-header-before-commit-and-registrations-v1'),
    'cs-di': (dependency_injection, 'csharp:three-registrations-any-section-name-v1'),
    'cs-async': (async_download, 'csharp:token-reaches-request-and-every-await-configured-v1'),
    'cs-record-pattern': (record_patterns, 'csharp:evaluated-pattern-arms-in-order-v1'),
    'cs-dispose': (dispose_pattern, 'csharp:stream-opened-closed-once-in-dispose-pattern-v1'),
    'cs-equals': (person_equality, 'csharp:null-safe-two-field-equality-members-v1'),
    'cs-thread-safe': (counter, 'csharp:atomic-increment-safe-read-and-comment-v1'),
    'asp-validation': (dto_validation, 'csharp:annotations-bound-to-fields-and-400-reason-v1'),
    'ts-type-guard': (string_array_guard, 'typescript:array-and-every-element-string-v1'),
    'ts-utility-types': (user_patch, 'typescript:resolved-fields-and-optionality-v1'),
    'ts-async-error': (fetch_json, 'typescript:status-in-thrown-error-and-returned-json-v1'),
    'ts-union-narrowing': (shape_area, 'typescript:area-factors-per-case-and-never-v1'),
    'ts-hooks': (debounced_hook, 'typescript:debounce-timer-cleanup-dependencies-result-v1'),
    'ts-strict-null': (safe_greeting, 'typescript:optional-name-handled-without-assertion-v1'),
    'aws-s3-policy-public': (bucket_policy, 'aws:evaluated-public-prefix-read-policy-v1'),
    'tf-locals-count': (terraform_instances, 'terraform:three-instances-subnets-names-and-id-list-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            task.evaluator = _guard(_exclude_prompt(details[0], task.prompt), task.evaluator)
