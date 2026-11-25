"""Ocena statyczna odpowiedzi, gdy nie ma jak uruchomić kodu.

Używana dla obszarów bez toolchaina w tym środowisku: PowerShell, WinDbg,
.NET Framework (WinForms/WPF/WCF), .NET (NuGet). Nie udajemy, że to kompilacja —
raport i `doctor` wyraźnie to oznaczają.

Zasady (te same, co przy innych ocenach):
  * każdy wzorzec musi dostać 1.0 (pilnuje `validate_tasks.py`),
  * bełkot i odmowa muszą dostać 0 (pilnuje `audit_answers.py`),
  * brak wymaganego fragmentu obniża ocenę proporcjonalnie.
"""
from __future__ import annotations

import re

from .util import normalize


_PL = str.maketrans("ąćęłńóśźż", "acelnoszz")


def _norm(text: str) -> str:
    """Normalizacja odporna na wcięcia, wielkość liter, diakrytyki i białe znaki.

    Bez usuwania diakrytyków odpowiedź „z innego wątku” nie dopasowałaby się do
    wzorca „innego watku” (i odwrotnie) — a to kara za poprawną polszczyznę.
    """
    t = (text or "").lower().translate(_PL)
    # Minus typograficzny (U+2212) i różne myślniki to nie to samo co ASCII "-":
    # bez tego „y_w = −8” i wzorzec „y_w = -8” nie pasują do siebie, choć znaczą to samo.
    t = t.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
    t = t.replace("\u00a0", " ")
    # UWAGA (wada #57): był tu `re.sub(r"(?<=[\d]),(?=[\d])", ",", t)` — podmiana
    # przecinka NA przecinek, czyli MARTWY kod. Kuszące „naprawienie” go na kropkę
    # (globalna zamiana cyfra,cyfra) WYCOFANO po pomiarze: psuje wzorce LIST
    # („2,3,4,3” → „2.3.4.3”, zadanie `instr-u-wieloetapowe` spadało z 1,0 do 0,8).
    # Przecinek między cyframi bywa i dziesiętny, i separatorem listy — dlatego
    # polski zapis obsługujemy TYLKO przy porównaniu konkretnej liczby
    # (patrz `trafienie`), a nie globalnie.
    t = re.sub(r"\s+", " ", t)          # kod: wcięcia nie mogą psuć dopasowania
    return t.strip()


def trafienie(wzorzec: str, body: str, norm=None) -> bool:
    """Czy wzorzec występuje w odpowiedzi — z ochroną przed dopasowaniem w środku liczby.

    Problem, który to rozwiązuje: grupy z jednocyfrowym wzorcem („1”, „2”, „3”)
    dopasowywały się do DOWOLNEJ odpowiedzi zawierającej te cyfry. Odpowiedź
    „123” łapała w jednym zadaniu trzy grupy naraz i dostawała 0,33 punktu za
    nic. Sprawdzenie granicy cyfr: wzorzec cyfrowy musi stać jako osobna liczba,
    a nie jako fragment większej („1” nie pasuje do „123”, ale pasuje do „1 szt.”).
    Kropka/przecinek po cyfrze blokują dopasowanie TYLKO wtedy, gdy po niej idzie
    kolejna cyfra (przecinek dziesiętny): „to 4. Suma” to koniec zdania, nie 4,5.
    """
    n = norm or _norm
    w = n(wzorzec)
    if not w:
        return False
    # Wada #57: polski zapis liczby dziesiętnej. Odpowiedź „VRAM 3,5 GB” nie
    # trafiała we wzorzec „3.5” (4 zadania mają liczbę dziesiętną WYŁĄCZNIE
    # po kropce) — czyli kara za poprawny polski zapis. Wariant liczby tworzymy
    # TYLKO dla wzorca, który jest samą liczbą; zamiana globalna psułaby listy
    # „2,3,4,3” (patrz komentarz w `_norm`).
    warianty = [w]
    # WYJĄTEK: `\d,\d` BEZ spacji to w polskich zadaniach zwykle LISTA („2,3,4,3”),
    # a nie liczba dziesiętna — zmierzone: dopisanie wariantu „4.3” do wzorca
    # „4,3” dawało trafienie w NIEPOWIĄZANE „3, 2, 4” (fałszywy punkt).
    # Wariant z przecinkiem tworzymy więc tylko dla zapisu z KROPKĄ („3.5” ↔ „3,5”).
    if re.fullmatch(r"[+-]?\d+\.\d+", w):
        warianty.append(w.replace(".", ","))
    # Wada #55: granicę sprawdzał TYLKO wzorzec całkowicie cyfrowy („1” vs „123”).
    # Liczba dziesiętna była dopasowywana jako podciąg, więc wzorzec „1.1”
    # trafiał w „21.15”, a „273.15” w „1273.15” — czyli odpowiedź z INNĄ liczbą
    # zbierała punkt (zmierzone: `must_have(["1.1","norweski"])` dawało 1.0 za
    # „yaml 21.15 norweski”). Rozszerzamy granicę na każdy wzorzec, który ZACZYNA
    # się i KOŃCZY cyfrą — tylko wtedy „w środku większej liczby” ma sens.
    # LISTY LICZB („2,3,4,3”): granica cyfr tak, ale „w środku większej liczby”
    # NIE może blokować dopasowania po przecinku — bo wtedy końcówka listy
    # („4,3” w „2,3,4,3”) przestawała pasować, a przecinek jest tu separatorem,
    # nie separatorem dziesiętnym. Zmierzone: referencja `instr-u-wieloetapowe`
    # spadała z 1,0 do 0,8 („brak: 4,3”). Kropka zostaje blokowana (21.15 ≠ 1.1).
    if re.fullmatch(r"\d+(?:,\d+)+", w):
        return any(re.search(rf"(?<![\d.]){re.escape(v)}(?![\d]|\.\d)", body) is not None
                   for v in warianty)
    if w.isdigit():
        return any(re.search(rf"(?<![\d.,]){re.escape(v)}(?![\d]|[.,]\d)", body) is not None
                   for v in warianty)
    if w[0].isdigit() or w[-1].isdigit():
        # Wada #59: granica MUSI być asymetryczna. Lewa strona dokleja się do liczby
        # („112” = …+1+1+2), więc tam pilnujemy CYFR. Prawa strona dokleja się do
        # WYRAŻENIA („1,222^10”, „112 n”), więc pilnować trzeba tylko cyfry
        # i przecinka/kropki dziesiętnej — a NIE potęgi. Zmierzone na starym,
        # symetrycznym wariancie: wzorzec „1,222^” przestawał trafiać we własną
        # odpowiedź `1,222^10` (zadanie `prawd-u-ruina-gracza` spadało z 1,0 do 0,8).
        lewa = r"(?<!\d)(?<![.,](?=\d))" if w[0].isdigit() else ""
        if w[-1].isdigit():
            prawa = r"(?!\d)(?![.,]\d)"
        else:
            # wzorzec kończy się nie-cyfrą (np. „^”) — po nim wolno mieć cyfrę
            prawa = ""
        return any(re.search(rf"{lewa}{re.escape(v)}{prawa}", body) is not None
                   for v in warianty)
    return w in body


def must_have(groups: list[str | list[str]]) -> "callable":
    """Fabryka evaluatora: każda grupa to wymagany fragment (lub lista synonimów).

    Przykład: must_have(["nuget install", ["packages.config", "PackageReference"]])
    """
    def _flatten(g) -> list[str]:
        """Grupa może być napisem, listą synonimów ALBO listą takich list (alternatywy)."""
        if isinstance(g, str):
            return [g]
        out: list[str] = []
        for item in g:
            out.extend(_flatten(item) if not isinstance(item, str) else [item])
        return out

    normalized: list[list[str]] = [_flatten(g) for g in groups]

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text)
        if len(body) < 3:
            return 0.0, "pusta odpowiedź"
        missing = []
        for alts in normalized:
            if not any(trafienie(a, body) for a in alts):
                missing.append(" | ".join(alts))
        score = (len(normalized) - len(missing)) / len(normalized) if normalized else 0.0
        # próg: pojedynczy przypadkowy fragment nie może dać zaliczenia
        return round(score, 2), ("ok" if not missing else "brak: " + ", ".join(missing[:6]))

    _ev.requires = normalized  # type: ignore[attr-defined]
    return _ev


def reject_specific_claim(base, patterns: list[str]):
    """Ogranicza ocenę przy rozpoznanej błędnej tezie; to nie analiza semantyczna."""
    from .util import fold_diacritics
    compiled = [re.compile(p, re.I) for p in patterns]
    def _ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '')
        for pattern in compiled:
            for match in pattern.finditer(body):
                before = body[max(0, match.start()-20):match.start()]
                if not re.search(r'(?i)\b(?:nie|not)\s*$', before):
                    return min(score, 0.5), 'rozpoznano błędną tezę: ' + detail
        return score, detail
    _ev.requires = getattr(base, 'requires', [])
    return _ev


def must_not(text: str, patterns: list[str]) -> tuple[bool, str]:
    """Czy odpowiedź zawiera konstrukcję, która dyskwalifikuje zadanie (pułapka)."""
    body = _norm(text)
    for p in patterns:
        if _norm(p) in body:
            return True, p
    return False, ""


def has_any(text: str, needles: list[str]) -> bool:
    body = _norm(text)
    return any(_norm(n) in body for n in needles)


def python_forbidden_construct(code: str, names: list[str], reverse_slice: bool, require_decimal: bool = False) -> str | None:
    """Heurystyczna kontrola jawnych konstrukcji AST; nie śledzi dynamicznych aliasów."""
    if not names and not reverse_slice and not require_decimal:
        return None
    import ast
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return "niepoprawna składnia Pythona"
    forbidden = set(names)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in forbidden:
            return f"użyto zakazanej nazwy: {node.id}"
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            return f"użyto zakazanej nazwy: {node.attr}"
        if isinstance(node, ast.alias) and node.name.rsplit('.', 1)[-1] in forbidden:
            return f"użyto zakazanego importu: {node.name}"
        if reverse_slice and isinstance(node, ast.Slice):
            step = node.step
            if (isinstance(step, ast.UnaryOp) and isinstance(step.op, ast.USub)
                    and isinstance(step.operand, ast.Constant) and step.operand.value == 1):
                return "użyto zakazanego kroku wycinka -1"
    if require_decimal:
        decimal_names, module_names = set(), set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == "decimal" and node.level == 0:
                decimal_names.update(alias.asname or alias.name for alias in node.names if alias.name == "Decimal")
            elif isinstance(node, ast.Import):
                module_names.update(alias.asname or "decimal" for alias in node.names if alias.name == "decimal")
        used = any(
            (isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and node.id in decimal_names)
            or (isinstance(node, ast.Attribute) and node.attr == "Decimal"
                and isinstance(node.value, ast.Name) and node.value.id in module_names)
            for node in ast.walk(tree)
        )
        if not used:
            return "wymagany jawny import i użycie decimal.Decimal"
    return None


def c_significant_code(code: str) -> str:
    """Kod C/C++ bez komentarzy, literałów napisowych/znakowych i białych znaków.

    Do kontroli `require_in_code` (F0421): wymagany fragment ma być w kodzie,
    nie w komentarzu ani w napisie formatującym. Heurystyka leksykalna, nie
    pełny parser — trigrafy i kontynuacje linii celowo pominięte.
    """
    bez = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
    bez = re.sub(r"//[^\n]*", "", bez)
    bez = re.sub(r'"(?:[^"\\\n]|\\.)*"', '""', bez)
    bez = re.sub(r"'(?:[^'\\\n]|\\.)*'", "''", bez)
    return re.sub(r"\s+", "", bez)


def sql_has_top_level_limit_one(sql: str) -> bool:
    """Leksykalny test LIMIT 1 na poziomie zapytania, bez literałów i komentarzy."""
    token_rx = re.compile(r"--[^\n]*|/\*[\s\S]*?\*/|'(?:''|[^'])*'|\"(?:\"\"|[^\"])*\"|`(?:``|[^`])*`|\[[^\]]*\]|[A-Za-z_][A-Za-z_0-9]*|\d+|[^\s]", re.I)
    tokens = []
    depth = 0
    for match in token_rx.finditer(sql or ''):
        token = match.group()
        if token.startswith(('--', '/*', "'", '"', '`', '[')):
            continue
        if token == '(':
            depth += 1
        elif token == ')':
            depth = max(0, depth - 1)
        else:
            tokens.append((token.lower(), depth))
    for i in range(len(tokens) - 1):
        if tokens[i] == ('limit', 0) and tokens[i + 1] == ('1', 0):
            return i + 2 == len(tokens) or tokens[i + 2] in ((';', 0), ('offset', 0))
    return False


def sql_reads_users(sql: str) -> bool:
    """Heurystycznie rozpoznaje SELECT z tabeli users, również cytowanej i kwalifikowanej."""
    token_rx = re.compile(r"--[^\n]*|/\*[\s\S]*?\*/|'(?:''|[^'])*'|\"(?:\"\"|[^\"])*\"|`(?:``|[^`])*`|\[[^\]]*\]|[A-Za-z_][A-Za-z_0-9]*|[^\s]", re.I)
    tokens = []
    for m in token_rx.finditer(sql or ''):
        token = m.group()
        if token.startswith(('--', '/*', "'")):
            continue
        if token[0] in ('"', '`', '['):
            token = token[1:-1]
        tokens.append(token.lower())
    if 'select' not in tokens:
        return False
    for i, token in enumerate(tokens):
        if token not in ('from', 'join') or i + 1 >= len(tokens):
            continue
        j = i + 1
        if j + 2 < len(tokens) and tokens[j + 1] == '.':
            j += 2
        if tokens[j] == 'users':
            return True
    return False
