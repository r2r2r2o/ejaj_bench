"""Ograniczone kontrole tekstowe F0297: nie parser semantyczny JS."""
import re
from localbench.util import fold_diacritics


def closure(text, _reference=''):
    from localbench.util import extract_code
    from localbench.tasks._internal.ext import js_eval
    from localbench.tasks._internal.shard07_review import _without_js_comments
    s = fold_diacritics(text or '').lower()
    order = bool(re.search(r'\b3\s*[,;\s]\s*3\s*[,;\s]\s*3\b',s))
    shared = bool(re.search(r'\bvar\b',s)) and bool(re.search(r'wspoln|ten sam|te sama|jedn\w*\s+zmienn|funkcyjn',s))
    # Opis mechanizmu wystarcza bez powtarzania słowa `var` z pytania.
    prose = re.sub(r'(?s)```.*?```', '', s)
    for clause in re.split(r'[.;\n]', prose):
        if re.search(r'\b(?:to samo|jedno wspolne)\s+wiazanie\b', clause) and re.search(
                r'\b(?:odczyt\w*|czyta\w*|widz\w*|przechwyt\w*|po\s+(?:zakonczeniu\s+)?petli)\b', clause):
            shared = True
            break
    code = extract_code(text or '', ('js', 'javascript', 'mjs', 'node')) or ''
    clean = _without_js_comments(code)
    let = bool(re.search(r'\bfor\s*\(\s*let\s+\w+\s*=\s*0', clean))
    if not let:
        return min((int(order)+int(shared))/3, .5), f'3,3,3/wspólna zmienna/let={order,shared,let}'
    # Sterujemy timerem przed wykonaniem rozwiązania, potem obserwujemy wyniki.
    prelude = '''globalThis.__lb_saved_log = console.log;
 globalThis.__lb_output = []; globalThis.__lb_timers = [];
 console.log = (...args) => globalThis.__lb_output.push(args);
 globalThis.setTimeout = (fn, delay, ...args) => { globalThis.__lb_timers.push(() => fn(...args)); return 1; };\n'''
    test = '''
if (globalThis.__lb_timers.length !== 3 || globalThis.__lb_output.length !== 0) throw Error('oczekiwane trzy odroczone wywołania');
for (const fn of globalThis.__lb_timers) fn();
console.log = globalThis.__lb_saved_log;
if (JSON.stringify(globalThis.__lb_output) !== JSON.stringify([[0],[1],[2]])) throw Error('niepoprawny wynik let');
console.log('PASS');
'''
    runtime, detail = js_eval('', test)('```js\n' + prelude + code + '\n```', '')
    checks=[order,shared,bool(runtime)]
    score=sum(checks)/3
    return (score if all(checks) else min(score,.5)), f'3,3,3/wspólna zmienna/kod let={checks} | {detail}'

closure.requires_exec = True


def async_order(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    order = bool(re.search(r'\ba\s*(?:,|→|->|\s)\s*b\s*(?:,|→|->|\s)\s*c\s*(?:,|→|->|\s)\s*d\b',s))
    sync = bool(re.search(r'synchronicz|synchronic|wykon\w*\s+od razu',s))
    micro = bool(re.search(r'promise|mikrotask|mikrozadan',s))
    timer = bool(re.search(r'settimeout|makrotask|makrozadan|timer|callback\w*\s+zegara|zadani\w*\s+zegara',s))
    # Jeśli odpowiedź podaje inną pełną kolejność, sama poprawna sekwencja
    # gdzie indziej w tekście nie rozstrzyga sprzeczności na jej korzyść.
    sequences = list(re.finditer(r'(?<![a-z])([abcd])\s*(?:,|→|->)\s*([abcd])\s*(?:,|→|->)\s*([abcd])\s*(?:,|→|->)\s*([abcd])(?![a-z])',s))
    conflicting = False
    for match in sequences:
        seq = match.groups()
        prefix = s[max(0, match.start()-25):match.start()]
        negated = bool(re.search(r'(?:\bnie|zamiast|bledn\w*)\s*[:„\"`]*\s*$',prefix))
        conflicting |= len(set(seq)) == 4 and seq != ('a','b','c','d') and not negated
    score = sum([order,sync,micro,timer])/4
    return (score if order and not conflicting else min(score,.5)), f'kolejność/synchroniczne/promise/timer={order,sync,micro,timer}, sprzeczna kolejność={conflicting}'


def nullish(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    nulls = '??' in s and 'null' in s and ('undefined' in s or 'nullish' in s)
    falsy = '||' in s and bool(re.search(r'falsy|false|nan|pust\w*\s+(?:tekst|string)|[\'\"]{2}|\b0\b',s))
    # Sprawdzamy proste, jawnie przypisane wyniki obu operatorów.
    # To nie jest evaluator JS ani analiza dowolnej składni i parafrazy.
    raw = text or ''  # Wielkość liter w literałach JS i nazwach zmiennych ma znaczenie.
    lit = r'''(?:false|true|null|undefined|NaN|-?\d+n|-?\d+(?:\.\d+)?|'[^'\n]*'|"[^"\n]*")'''
    identifier = r'[A-Za-z_$][A-Za-z0-9_$]*'
    operand = r'(?:' + lit + r'|' + identifier + r')'
    expr = re.compile(r'(' + operand + r')\s*(\?\?|\|\|)\s*(' + operand +
                      r')\s*(?:`?\s*)(?:daje|da|zwraca|wynosi|(?:wynik\s+)?to|={1,3}|→|->)\s*`?\s*(' + operand + r')', re.I)
    def literal_value(token):
        token=token.strip()
        if token in ('false','true','null','undefined','NaN'):
            return ('js',token.lower())
        if token[:1] in ("'", '"'):
            return ('string',token[1:-1])
        if re.fullmatch(r'-?\d+n', token):
            try:
                return ('bigint',int(token[:-1]))
            except ValueError:
                return None
        try:
            return ('number',float(token))
        except ValueError:
            return None
    bindings = {}
    for m in re.finditer(r'(?<![.\w$])(' + identifier + r')\s*=(?!=)\s*(' + lit + r')(?![\w.])',raw):
        name = m.group(1)
        # Nie wnioskujemy przy powtórnym przypisaniu, które może zmienić wartość.
        if len(re.findall(r'(?<![.\w$])' + re.escape(name) + r'\s*=(?!=)',raw)) == 1:
            bindings[name] = literal_value(m.group(2))
    def value(token):
        token = token.strip()
        return bindings.get(token) if token in bindings else literal_value(token)
    # Ta sama lewa i prawa wartość w obu wyrażeniach oraz różny wynik;
    # sam falsy argument nie wystarczy, np. `0 ?? 0` i `0 || 0` są równe.
    raw_expr = re.compile(r'(' + operand + r')\s*(\?\?|\|\|)\s*(' + operand + r')', re.I)
    examples = []
    for m in raw_expr.finditer(raw):
        left, op, right = m.groups()
        lv, rv = value(left), value(right)
        falsy_nonnull = lv in (('js','false'), ('js','nan'), ('number',0.0), ('bigint',0), ('string',''))
        if falsy_nonnull and rv is not None:
            examples.append((lv, op, rv))
    example = any(a[0] == b[0] and a[2] == b[2] and a[0] != a[2]
                  for a in examples for b in examples if a[1] == '??' and b[1] == '||')
    wrong = False
    for match in expr.finditer(raw):
        left, op, right, claimed = match.groups()
        left_v, right_v, claimed_v = value(left), value(right), value(claimed)
        if left_v is None or right_v is None:
            continue
        left_nullish = left_v in (('js','null'),('js','undefined'))
        left_falsy = left_nullish or left_v in (('js','false'),('js','nan'),('number',0.0),('bigint',0),('string',''))
        actual = right_v if (left_nullish if op == '??' else left_falsy) else left_v
        if actual is not None and claimed_v is not None and actual != claimed_v:
            wrong = True
    # Wąska kontrola osobnych jawnych tez, a nie ogólne rozumienie zdania.
    wrong |= bool(re.search(r'\|\|[^.;\n]{0,50}(?:zawsze\s+(?:zwraca|daje|wybiera)|(?:zwraca|daje|wybiera)\s+zawsze)\s+(?:praw\w*|b\b)',s))
    wrong |= bool(re.search(r'\?\?[^.;\n]{0,60}(?:dla|gdy)[^.;\n]{0,25}(?:\b0\b|false|nan)[^.;\n]{0,30}(?:zwraca|wybiera|daje)\s+(?:praw\w*|b\b)',s))
    score = sum([nulls,falsy,example])/3
    return (min(score,.5) if wrong or not example else score), f'nullish/falsy/przykład={nulls,falsy,example}, błędny wynik={wrong}'


def clone(text, _reference=''):
    s = fold_diacritics(text or '').lower()
    losses = [bool(re.search(p,s)) for p in (r'\bundefined\b',r'\b(?:funkcj\w*|function)\b',r'\bdate\b|\bdata\b',r'\bmap\b',r'\bset\b',r'\bbigint\b',r'cykl|circular',r'\bregexp\b|wyrazen\w* regularn',r'\bnan\b|infinity')]
    clone = 'structuredclone' in s
    # Wąskie, jawne sprzeczności; `nie kopiuje` może być poprawną tezą,
    # dlatego nie jest traktowane tak jak `nie gubi`.
    denied = bool(re.search(r'\bnie\s+(?:gubi|traci|psuje|pomija)\b[^.;\n]{0,100}(?:undefined|funkcj|date|\bmap\b|\bset\b|bigint|cykl)',s))
    worse = False
    for m in re.finditer(r'\bstructuredclone\b[^.;\n]{0,35}?(?P<claim>gorsz)',s):
        before = s[m.start():m.start('claim')]
        if not re.search(r'\bnie\s+(?:jest\s+)?$',before):
            worse = True
    # structuredClone nie obsługuje funkcji i rzuca DataCloneError; w prostym
    # zdaniu rozróżniamy afirmację od prawidłowego `nie kopiuje funkcji`.
    functions_cloned = False
    for m in re.finditer(r'\bstructuredclone\b[^.;\n]{0,45}?\b(kopiuje|klonuje|obsluguje)\b[^.;\n]{0,45}\bfunkcj',s):
        before = s[m.start():m.start(1)]
        if not re.search(r'\bnie\s+(?:zawsze\s+)?$',before):
            functions_cloned = True
    contradiction = denied or worse or functions_cloned
    complete = sum(losses) >= 3 and clone
    score = (min(sum(losses),3)+int(clone))/4
    return (score if complete and not contradiction else min(score,.5)), f'kategorie={sum(losses)}, structuredClone={clone}, sprzeczność={contradiction}'


def parseint(base):
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        s=fold_diacritics(text or '').lower()
        # Sondy wartości są celowo wąskie; nie rozstrzygają wszystkich parafraz.
        wrong=bool(re.search(r"parseint\s*\(\s*['\"]08['\"]\s*\)[^.;\n]{0,35}(?:daje|wynosi|zwraca|=|→)\s*(?:0|nan)\b",s))
        wrong |= bool(re.search(r'(?:bez\s+radixu|pominiet\w*\s+radix)[^.;\n]{0,80}(?:zawsze|wymusza)[^.;\n]{0,40}(?:dziesietn|\b10\b)',s))
        return (min(score,.5) if wrong else score), f'znana błędna teza parseInt={wrong} | {detail}'
    return evaluate


def equality(base):
    def evaluate(text, reference=''):
        score,detail=base(text,reference)
        s=fold_diacritics(text or '').lower()
        wrong=bool(re.search(r'(?:dla\s+pozostalych\s+przypadkow|(?<!nie\s)zawsze|wszystk\w*\s+przypadk)[^.;\n]{0,90}(?:oba|obie)[^.;\n]{0,60}(?:liczb|number)',s))
        return (min(score,.5) if wrong else score),f'uniwersalna koercja do liczb={wrong} | {detail}'
    return evaluate
