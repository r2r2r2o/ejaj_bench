"""Celowane, skończone fixture Bash i ograniczony parser jednostki systemd."""
import configparser
import re
import shlex

from localbench.util import extract_code, fold_diacritics

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.infra import GradingInfrastructure
    from localbench.sandbox import run_bash_sandboxed

    score, detail = run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)
    if detail.startswith('POMINIĘTO: INFRASTRUKTURA'):
        raise GradingInfrastructure(detail)
    return score, detail


def _script(text):
    body = text or ''
    return extract_code(body, ('bash', 'sh', 'shell')) or (body if '```' not in body else '')


def _test(text, files, expected):
    script = _script(text)
    if not script.strip():
        return 0., 'brak polecenia Bash'
    return _run_bash(script, files, [('stdout_exact', expected), ('exit_zero', 'EXIT=0')])


def top_ip(text, _reference=''):
    script = _script(text)
    data = [
        [(f'10.0.0.{i}', count) for i,count in enumerate([6,5,4,3,2,1], 1)],
        [('192.0.2.77',3), ('203.0.113.4',6), ('198.51.100.22',1),
         ('10.13.4.8',4), ('198.51.100.10',2), ('192.0.2.11',5)],
        [('2001:db8::1',2), ('192.0.2.25',12), ('198.51.100.42',7)],
        [],
    ]
    results = []
    for pairs in data:
        log = ''.join(f'{ip} - - [01/Jan] GET\n'
                      for index in range(max((count for _, count in pairs), default=0))
                      for ip, count in pairs if index < count)
        expected = ''.join(f'{ip} {count}\n' for ip,count in sorted(pairs, key=lambda x: -x[1])[:5])
        results.append(_test(text, {'access.log': log}, expected))
    score = min(item[0] for item in results)
    detail = ' | '.join(item[1] for item in results)
    # Ograniczony lexer: nazwy w komentarzu i argumentach nie są poleceniami.
    # Nie rozstrzyga rozwinięć, funkcji shell ani zagnieżdżonych skryptów.
    try:
        lexer = shlex.shlex(script, posix=True, punctuation_chars='|;&()\n')
        lexer.whitespace = ' \t\r'
        lexer.whitespace_split = True
        segments, current = [], []
        for token in lexer:
            if all(ch in '|;&()\n' for ch in token):
                if current:
                    segments.append(current)
                    current = []
            else:
                current.append(token)
        if current:
            segments.append(current)
        commands = []
        for segment in segments:
            while segment and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*=.*', segment[0]):
                segment = segment[1:]
            if segment:
                commands.append(segment)
        positions = iter(commands)
        stages = [next((command for command in positions if command[0] == wanted), [])
                  for wanted in ('awk', 'sort', 'uniq', 'sort', 'head')]
        count_sort_options = stages[3][1:]
        short_flags = ''.join(arg[1:] for arg in count_sort_options if re.fullmatch(r'-[a-zA-Z]+', arg))
        numeric = 'n' in short_flags or '--numeric-sort' in count_sort_options
        reverse = 'r' in short_flags or '--reverse' in count_sort_options
        syntax = all(stages) and numeric and reverse
    except ValueError:
        syntax = False
    return (score if syntax else min(score, .5)), f'rozpoznane polecenia={bool(syntax)} | {detail}'


def grep_context(text, _reference=''):
    fixtures = [
        ('zero\none\nbefore\nERROR hit\nafter\ntwo\nerror lower\nthree\nXERRORX\nend\n', 'one\nbefore\nERROR hit\nafter\ntwo\n'),
        ('ERROR first\na\nb\nc\nd\ne\nf\ng\nERROR last\n', 'ERROR first\na\nb\n--\nf\ng\nERROR last\n'),
        ('before\nERROR middle\nERROR again\nafter\ntail\n', 'before\nERROR middle\nERROR again\nafter\ntail\n'),
    ]
    results = [_test(text, {'app.log': log}, expected) for log,expected in fixtures]
    return min(score for score,_ in results), ' | '.join(detail for _,detail in results)


def grep_count(text, _reference=''):
    fixtures = [
        ('ERROR first\nINFO mentions ERROR\nerror lower\nERRORsecond\nERROR final\n', '3\n'),
        ('ERROR only\nINFO ERROR\n', '1\n'),
        ('ERROR\nERROR\nERROR\nERROR\n', '4\n'),
    ]
    results = [_test(text, {'app.log': log}, expected) for log,expected in fixtures]
    score = min(item[0] for item in results)
    detail = ' | '.join(item[1] for item in results)
    body = fold_diacritics(text or '').lower()
    explanation = bool(re.search(r'poczatek\s+(?:wiersza|linii)|poczatk\w*\s+(?:wiersza|linii)|start\s+of\s+line', body))
    return (score if explanation else min(score,.5)), f'wyjaśnienie ^={explanation} | {detail}'


def awk_sum(text, _reference=''):
    fixtures = [
        ('data;produkt;kwota\n1;100;-7.50\n2;200;3.25\n3;300;0.00\n', 'SUMA: -4.25\n'),
        ('data;produkt;kwota\n2026-01-01;herbata;15.10\n2026-01-02;kawa;2.35\n', 'SUMA: 17.45\n'),
        ('data;produkt;kwota\n1;A;12.05\n2;B;12.05\n3;C;-2.50\n4;D;10.01\n5;E;0.10\n', 'SUMA: 31.71\n'),
        ('data;produkt;kwota\n', 'SUMA: 0.00\n'),
    ]
    results = [_test(text, {'sales.csv': data}, expected) for data,expected in fixtures]
    return min(score for score,_ in results), ' | '.join(detail for _,detail in results)


def systemd(text, _reference=''):
    from localbench.util import extract_code
    body = extract_code(text or '', ('ini','systemd')) or (text or '')
    # Powtórzone dyrektywy są w systemd dozwolone; parser INI nie może ich
    # automatycznie odrzucać ani ukrywać wcześniejszego ExecStartPre.
    p = configparser.ConfigParser(interpolation=None, strict=False, delimiters=('='), inline_comment_prefixes=None)
    p.optionxform = str
    try:
        p.read_string(body)
        s = p['Service']
        checks = [s.get('ExecStart','').strip() == '/opt/app/serwer --port 8080',
                  s.get('User','').strip() == 'app', s.get('Restart','').strip().lower() == 'on-failure',
                  s.get('MemoryMax','').strip().upper() in ('512M','536870912')]
        # Dyrektywy listowe są dopisywane; puste przypisanie resetuje listę.
        # Ta kontrola nie obsługuje wszystkich rozwinięć i kontynuacji wierszy.
        lists = {'ExecStart': [], 'ExecStartPre': [], 'ExecCondition': [], 'SuccessExitStatus': [], 'RestartPreventExitStatus': []}
        section = ''
        for line in body.splitlines():
            line = line.strip()
            if line.startswith('[') and line.endswith(']'):
                section = line[1:-1]
                continue
            match = re.match(r'([^=\s]+)\s*=\s*(.*)',line)
            if section != 'Service' or not match or match.group(1) not in lists:
                continue
            key, value = match.groups()
            if value:
                lists[key].append(value.strip())
            else:
                lists[key].clear()
        # Konkretne polecenia świadomie przerywające start. Prefiks '-' dla
        # ExecStartPre oznacza ignorowanie błędu i nie jest tu blokowany.
        failing = any(re.match(r'^(?!-)[!+@:]*\s*/(?:usr/)?bin/false(?:\s|$)', pre) for pre in lists['ExecStartPre'])
        condition_failed = any(re.match(r'^[!+@:]*\s*/(?:usr/)?bin/false(?:\s|$)', cond) for cond in lists['ExecCondition'])
        # ExecCondition kontynuuje dla kodu objętego SuccessExitStatus.
        success_codes = set(' '.join(lists['SuccessExitStatus']).upper().split())
        failing |= condition_failed and not ({'1','FAILURE'} & success_codes)
        # Typ inny niż oneshot dopuszcza tylko jedno aktywne ExecStart.
        invalid_start = len(lists['ExecStart']) != 1 and s.get('Type','simple').strip() != 'oneshot'
        failing |= invalid_start
        # Jawne wyłączenie restartu przy kodzie 1 (FAILURE) osłabia wymagany
        # restart po błędzie głównego procesu. To nie analiza wszystkich kodów.
        prevent_codes = set(' '.join(lists['RestartPreventExitStatus']).upper().split())
        restart_blocked = bool({'1','FAILURE'} & prevent_codes)
        failing |= restart_blocked
    except (KeyError, configparser.Error):
        return 0., 'niepoprawny unit albo brak sekcji Service'
    score = sum(checks)/4
    return (score if all(checks) and not failing else min(score,.5)), f'ExecStart/User/Restart/MemoryMax={checks}, blokada startu={failing}; to nie jest systemd-analyze'

for _fn in (top_ip,grep_context,grep_count,awk_sum):
    _fn.requires_exec = True


def chmod(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    checks = [
        bool(re.search(r'\b(?:u|user|wlasciciel)\s*[:=]?\s*(?:rw-|(?:czyta|odczyt)\w*\s+i\s+(?:pisze|zapis)\w*)',s)),
        bool(re.search(r'\b(?:g|group|grupa)\s*[:=]?\s*(?:r--|(?:tylko\s+)?(?:czyta|odczyt)\w*)',s)),
        bool(re.search(r'\b(?:o|other|reszta|inni)\s*[:=]?\s*(?:---|nic|brak\s+uprawnien)',s)),
        bool(re.search(r'\b640\b',s)) and bool(re.search(r'\b110\s+100\s+000\b',s)),
    ]
    # Tylko bezpośrednie afirmacje dodatkowych uprawnień; nie rozumiemy
    # wszystkich parafraz, ale samo poprawne rw- nie maskuje jawnej sprzeczności.
    wrong = bool(re.search(r'\b(?:wlasciciel|user)\s+(?:moze|ma\s+prawo)\s+(?:wykonyw|uruchamia)',s))
    wrong |= bool(re.search(r'\b(?:grupa|group)\s+(?:moze|ma\s+prawo)\s+(?:zapis|pisac|wykonyw|uruchamia)',s))
    wrong |= bool(re.search(r'\b(?:inni|other|reszta)\s+(?:moga|moze|maja\s+prawo)\s+(?:czyt|odczyt|pis|zapis|wykonyw|uruchamia)',s))
    score = sum(checks)/4
    return (score if all(checks[:3]) and not wrong else min(score,.5)), f'user/group/other/dziesiętnie i binarnie={checks}, sprzeczność={wrong}'


def signals(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    # Ograniczamy fragmenty do następnej nazwy sygnału, by prawidłowe
    # przeciwstawienie „SIGTERM można, SIGKILL nie można” nie było błędem.
    labels = list(re.finditer(r'(?<!\d)-15\b|(?<!\d)-9\b|\bsigterm\b|\bsigkill\b',s))
    term, kill = [], []
    for i,label in enumerate(labels):
        end = labels[i+1].start() if i+1 < len(labels) else len(s)
        segment = re.split(r'[.;\n]',s[label.end():end],maxsplit=1)[0]
        (term if label.group() in ('-15','sigterm') else kill).append(segment)
    neg = r'nie\s+(?:(?:moz\w*|da\s+sie)\s+)?(?:go\s+)?(?:przechwyc|obsluzyc)|nieprzechwytywal'
    wrong_term = any(re.search(neg,c) for c in term)
    t = any(re.search(r'przechwyc|obsluzyc|posprzat|grzeczn|prosi|zako?nczen',c) and not re.search(neg,c) for c in term) and not wrong_term
    k = any(re.search(r'nie\s+(?:mozna\s+)?(?:przechwyc|obsluzyc)|bez\s+mozliwosci\s+(?:przechwyc|obsluz)|natychmiast|zabija',c)
            and not re.search(r'(?<!nie )\bmozna\s+(?:go\s+)?(?:przechwyc|obsluzyc)',c) for c in kill)
    harm = bool(re.search(r'lock|zasob|czyszczen|posprzat|plik\w* tymczas|niedokoncz|transakc',s))
    score=sum([t,k,harm])/3
    return (score if t and k else min(score,.5)), f'SIGTERM/SIGKILL/skutek={t,k,harm}'


def redirects(text, _reference=''):
    s = fold_diacritics(text or '').lower().replace('`','')
    records = {}
    for line in re.split(r'[\n;]+',s):
        m = re.match(r'^\s*(?:[-*]\s*)?(2>&1|2>|>>|>|\$\?)\s*:?\s*(.*)$',line)
        if m:
            records[m.group(1)] = m.group(2)
    a,b,c,d,e = (records.get(x,'') for x in ('>','>>','2>','2>&1','$?'))
    checks = [bool(re.search(r'nadpis|obcin|truncate',a)) and not re.search(r'dopis|append',a),
              bool(re.search(r'dopis|append',b)) and not re.search(r'nadpis|obcin|truncate',b),
              bool(re.search(r'stderr|standardow\w*\s+(?:strumien\s+)?bled|bled\w*',c)),
              bool(re.search(r'(?:stderr|strumien\w*\s+bled)[^.;]{0,70}(?:stdout|standardow\w*\s+wyjsc)',d))
              and bool(re.search(r'kier|przekier|kopiu',d))
              and not bool(re.search(r'(?:stdout|standardow\w*\s+wyjsc)[^.;]{0,30}\b(?:do|na)\s+(?:stderr|strumien\w*\s+bled)',d)), 
              bool(re.search(r'kod|status',e)) and bool(re.search(r'ostatni|poprzedni',e))]
    score = sum(checks)/5
    return (score if all(checks) else min(score,.5)), f'>/>>/2>/2>&1/$?={checks}'


def xargs(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    has_risk = bool(re.search(r'spac|ifs|nowej linii|newline|nul|niebezpiecz|cytow|dziel',s))
    # Utrzymujemy wzorzec -name przy właściwym poleceniu: samo `find . -delete`
    # albo zamiana rozszerzeń nie może zastąpić dwóch wymaganych działań.
    fragments = [part for part in re.split(r'(?<!\\);|[\n`]', s) if re.search(r'\bfind\b',part)]
    txt = r'''-name\s+(?:['"]\*\.txt['"]|\\?\*\.txt)(?=\s|$)'''
    log = r'''-name\s+(?:['"]\*\.log['"]|\\?\*\.log)(?=\s|$)'''
    action = r'(?:-exec\s+rm\b[^`\n]{0,70}?\{\}\s*(?:\+|\\;)|-delete|-print0[^`\n]{0,100}?xargs\s+[^\n]*-0[^\n]*\brm\b)'
    deletion = any(re.search(r'\bfind\b[^`\n]{0,150}?' + txt + r'[^`\n]{0,150}?' + action, part) for part in fragments)
    count_action = r'''(?:-printf\s+(?:['"][x.]['"]|[x.])\s*\|\s*wc\s+-c\b|-print0[^`\n]*(?:grep\s+-zc|awk\b))'''
    counting = any(re.search(r'\bfind\b', part) and re.search(log,part) and
                   re.search(r'-maxdepth\s+1\b',part) and re.search(count_action,part) for part in fragments)
    checks=[has_risk,deletion,counting]
    score = sum(checks)/3
    # Wymagane są oba zamienniki, nie tylko jedno z dwóch poleceń.
    return (score if all(checks) else min(score,.5)), f'ryzyko/usuwanie/liczenie={checks}; ograniczony parser tekstu'
