"""Wąskie, statyczne oceny AWS; nie wykonują poleceń ani nie łączą się z AWS."""
import re
from localbench.util import extract_code, fold_diacritics


def _shell_without_comments(text):
    """Ograniczony lexer komentarzy: zachowuje cytowane znaki # i newline.

    Nie jest parserem Bash, zwłaszcza heredoców i zagnieżdżonych podstawień.
    """
    source = extract_code(text or '', ('bash', 'sh', 'shell')) or (text or '')
    out, quote, escaped, i = [], None, False, 0
    while i < len(source):
        c = source[i]
        if escaped:
            out.append(c); escaped = False; i += 1; continue
        if c == '\\' and quote != "'":
            out.append(c); escaped = True; i += 1; continue
        if quote:
            out.append(c)
            if c == quote:
                quote = None
            i += 1; continue
        if c in "'\"":
            quote = c; out.append(c); i += 1; continue
        if c == '#' and (i == 0 or source[i-1].isspace() or source[i-1] in ';&|()'):
            end = source.find('\n', i)
            i = len(source) if end < 0 else end
            continue
        out.append(c); i += 1
    return ''.join(out)


def _aws_command(s, subcommand):
    # Rozpoznajemy polecenie na początku listy lub podstawienia $(...).
    return bool(re.search(r'(?:^|[\n;&|({]|\b(?:if|then|do)\s)\s*(?:command\s+)?aws\s+' + re.escape(subcommand) + r'\b', s))


def _literal_option(s, option, value):
    literal = re.escape(value)
    return bool(re.search(r'(?<![\w-])' + re.escape(option) + r'\s+(?:\'' + literal + r'\'|"' + literal + r'"|' + literal + r')(?=$|[\s;&|)])',s))


def _obvious_no_execution(s):
    # Bezwarunkowe wyjście jako pierwsze polecenie, albo pojedynczy echo
    # zawierający drukowaną (a nie uruchamianą) treść. To nie analiza CFG.
    first = s.lstrip()
    return bool(re.match(r'(?:exit|return)\s*(?:\d+)?\s*(?:;|\n|$)', first) or
                re.match(r'echo\s+[\'\"](?:[^\n]|\\n)*[\'\"]\s*$', first))


def s3_cli(text,_reference=''):
    s=_shell_without_comments(text)
    query = re.search(r'--query\s+[^\n]{0,200}?LastModified\s*<(?![=])[^\n]{0,150}?\$\{?(\w+)\}?[^\n]{0,100}?\]\s*(?:\.Key\b|\.\[\s*Key\s*\])',s)
    # Wspieramy typową formę zmiennej cutoff=$(date ...). Nie jest to
    # ewaluacja powłoki; nieznane wyrażenia arytmetyczne pozostają heurystyką.
    wrong_age = False
    if query:
        variable = re.escape(query.group(1))
        assignment = re.search(r'(?m)^\s*(?:export\s+)?' + variable + r'=\$\(([^\n]*)',s)
        if assignment:
            m = re.search(r'\bdate\b[^\n]*?\b(\d+)\s+days?\s+ago\b', assignment.group(1))
            wrong_age = bool(m and (m.group(1).lstrip('0') or '0') != '30')
        for m in re.finditer(r'\b(\d+)\s*\*\s*24\s*\*\s*60\s*\*\s*60\b',s):
            wrong_age |= (m.group(1).lstrip('0') or '0') != '30'
    # Obcinanie do sekundy lub milisekundy pomija obiekt starszy o ułamek
    # jednostki. Rozpoznajemy tylko prostą bezpośrednią postać date -d.
    truncates_cutoff = bool(re.search(r'\bdate\b[^\n]*30\s+days?\s+ago[^\n]*%S\.(?:000|%3N)Z',s))
    checks=[_aws_command(s, 's3api list-objects-v2') and _literal_option(s, '--bucket','acme-logs') and _literal_option(s, '--prefix','2026/'),
            bool(re.search(r'(?:30\s+days?\s+ago|30\s*\*\s*24\s*\*\s*60\s*\*\s*60|2592000)',s)) and not wrong_age,
            bool(query),
            _literal_option(s, '--output', 'text') and bool(re.search(r'(?<![\d>&])(?:1)?>\s*(?:\'stare\.txt\'|"stare\.txt"|stare\.txt)(?=$|[\s;&|)])',s))]
    score=sum(checks)/4
    stopped = _obvious_no_execution(s)
    return (score if all(checks) and not (stopped or truncates_cutoff) else min(score,.5)), f'bucket/prefix, cutoff 30d, query/key, text/pliku={checks}, błędny cutoff={wrong_age}, obcięta precyzja={truncates_cutoff}, brak wykonania={stopped}; analiza statyczna'


def cloudwatch(text,_reference=''):
    s=_shell_without_comments(text)
    checks=[_aws_command(s, 'logs start-query') and _literal_option(s, '--log-group-name', '/aws/lambda/api'),
            bool(re.search(r'\b900\b|15\s*\*\s*60|15\s+minutes?\s+ago',s)) and '--start-time' in s and '--end-time' in s,
            bool(re.search(r'\bfilter\s+level\s*={1,2}\s*[\'\"]ERROR[\'\"]',s)) and
            bool(re.search(r'\bstats\s+count\s*\(\s*\*\s*\)\s+(?:as\s+\w+\s+)?by\s+endpoint\b',s)),
            'queryId' in s and _aws_command(s, 'logs get-query-results') and ('Complete' in s) and '--query' in s and '--output' in s]
    failure = bool(re.search(r'\b(?:Failed|Cancelled|Timeout|TimedOut)\b|\bexit\s+[1-9]\d*\b',s))
    # Wykrywamy konkretną odwróconą parę, jeśli zmienna początku została
    # zdefiniowana jako koniec minus 900; nie jest to ogólny interpreter Bash.
    rel = re.search(r'\b(\w+)\s*=\s*\$\(\(\s*(\w+)\s*-\s*(?:900|15\s*\*\s*60)\s*\)\)',s)
    start = re.search(r'--start-time\s+[\'\"]?\$(?:\{(\w+)\}|(\w+))',s)
    end = re.search(r'--end-time\s+[\'\"]?\$(?:\{(\w+)\}|(\w+))',s)
    reversed_times = bool(rel and start and end and (start.group(1) or start.group(2)) == rel.group(2)
                          and (end.group(1) or end.group(2)) == rel.group(1))
    # Only diagnose a concrete, recognizable pattern: a start-query whose
    # queryId is assigned directly, and a get-query-results using a literal
    # ID instead of any variable. Different variables might be aliases, so we
    # deliberately do not claim they are wrong without shell data-flow.
    start_id = re.search(r'(?m)^\s*(\w+)\s*=\s*\$\(\s*aws\s+logs\s+start-query\b[^\n]*--query\s+(?:[\'\"]?queryId[\'\"]?)',s)
    fetches = re.findall(r'\baws\s+logs\s+get-query-results\b[^\n]*',s)
    literal_id = bool(start_id and any(
        (m := re.search(r'--query-id\s+([^\s;&|)]+)',line)) and '$' not in m.group(1)
        for line in fetches))
    # For the canonical status assignment / Complete branch, flag only
    # recognized literal projections that explicitly select the wrong field.
    status_line = re.search(r'(?m)^\s*(\w+)\s*=\s*\$\(\s*aws\s+logs\s+get-query-results\b([^\n]*)',s)
    complete_line = re.search(r'(?m)^\s*Complete\s*\)\s*aws\s+logs\s+get-query-results\b([^\n]*)',s)
    def wrong_projection(match,expected):
        if not match: return False
        m = re.search(r'--query\s+[\'\"]?(status|results)[\'\"]?(?=$|[\s;&|)])',match.group(match.lastindex))
        return bool(m and m.group(1) != expected)
    wrong_fields = wrong_projection(status_line,'status') or wrong_projection(complete_line,'results')
    stopped = _obvious_no_execution(s)
    score=sum(checks)/4
    ok = all(checks) and failure and not (stopped or reversed_times or literal_id or wrong_fields)
    return (score if ok else min(score,.5)), f'grupa/okno/zapytanie/pobranie wyników={checks}, odwrócone czasy={reversed_times}, stały ID={literal_id}, błędne pola={wrong_fields}, obsługa niepowodzenia={failure}, brak wykonania={stopped}; analiza statyczna'


def lambda_limit(text,_reference=''):
    s=fold_diacritics(text or '').lower()
    asynchronous=bool(re.search(r'asynchro|sqs|kolejk',s)) and bool(re.search(r'poll|webhook|odpyty|identyfikator',s))
    synchronous=bool(re.search(r'synchronicz',s)) and bool(re.search(r'ecs|fargate|\balb\b|kontener|serwer|ec2',s))
    checks=[asynchronous,synchronous, bool(re.search(r'timeout|limit',s))]
    score=sum(checks)/3
    return (score if asynchronous and synchronous else min(score,.5)),f'asynchroniczne/synchroniczne/limity={checks}; analiza tekstowa'
