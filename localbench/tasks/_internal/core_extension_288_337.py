"""Rubryki odpowiedzi tekstowych dla kart rozszerzenia core-v1 288–337."""

from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks._internal.core_extension_238_287 import _body as _base_body, _has, _parts, _score
from localbench.tasks._internal.single_answer import ALTERNATIVE, keep_attributes, unit_answer
from localbench.util import fold_diacritics

_NUMBER = r'(?<![\w.,])[-+−]?\d+(?:[.,]\d+)?(?![.,]?\d)'
# Zaprzeczenie całego zdania przed deklaracją („Nieprawda, że …”).
_DENIED_BEFORE = re.compile(r'\b(?:nieprawda|nie\s+jest\s+prawda|falsz\w*)\s*,?\s*ze\b')
# Odrzucenie podanych wartości po deklaracji („(to błędne wartości)”).
_REJECTED_AFTER = re.compile(r'\b(?:to\s+(?:sa\s+|jest\s+)?)?(?:bledn\w*|niepoprawn\w*|falszyw\w*)\s+'
                             r'(?:wartosc\w*|wynik\w*|odpowiedz\w*|liczb\w*)|\bto\s+(?:sa\s+|jest\s+)?(?:bledn\w*|bled|'
                             r'niepoprawn\w*|falszyw\w*|nieprawda)\b')
_APPROX = re.compile(r'(?:≈|~|\bok\.?|\bokolo|\bw\s+przyblizeniu|\bmniej\s+wiecej)\s*$')


def _body(text):
    body = re.sub(r'\\(?:text|textrm|operatorname)\s*\{([^{}]*)\}', r'\1', text or '')
    body = re.sub(r'\\[()\[\]]|\$', ' ', body)
    body = re.sub(r'\\approx\b', '≈', re.sub(r'\\(?: |quad\b|qquad\b)', ' ', body))
    # „ok. 98 N” nie kończy zdania.
    return re.sub(r'\bok\.\s', 'okolo ', _base_body(body))


def _value(raw):
    return float(raw.replace('−', '-').replace(',', '.'))


def _sentence(body, start, end):
    left = max(body.rfind(mark, 0, start) for mark in ('. ', '\n', '! ', '? '))
    stops = [i for i in (body.find(mark, end) for mark in ('. ', '\n', '! ', '? ')) if i >= 0]
    return body[left + 1:start], body[end:min(stops) if stops else len(body)]


def _segments(body, labels):
    """Dzieli tekst na odcinki od wystąpienia etykiety do następnej etykiety."""
    marks = sorted((m.start(), m.end(), name) for name, pattern in labels.items()
                   for m in re.finditer(pattern, body))
    for i, (start, end, name) in enumerate(marks):
        stop = marks[i + 1][0] if i + 1 < len(marks) else len(body)
        yield name, start, end, stop


def labelled_quantities(body, labels, unit, targets, tolerance=1e-9):
    """Czy każda etykieta ma w swoich odcinkach wartość docelową z jednostką i żadnej innej.

    Wartość poprzedzona „ok.”/„≈” bliska celu (1%) jest powtórzeniem po zaokrągleniu.
    Zdanie z zaprzeczeniem albo odrzuceniem wartości unieważnia jego deklaracje.
    """
    found = {name: [] for name in labels}
    for name, start, end, stop in _segments(body, labels):
        for match in re.finditer(rf'({_NUMBER})\s*(?:{unit})', body[end:stop]):
            at, until = end + match.start(), end + match.end()
            before, after = _sentence(body, at, until)
            denied = bool(_DENIED_BEFORE.search(before) or _REJECTED_AFTER.search(after)
                          or re.search(r'\bnie\s*(?:wynosi\s*)?$', before))
            value = _value(match[1])
            approx = bool(_APPROX.search(before)) and abs(value - targets[name]) <= abs(targets[name]) * 0.01
            if not approx:
                found[name].append((value, denied))
    return {name: bool(values) and all(abs(v - targets[name]) <= tolerance and not denied for v, denied in values)
            for name, values in found.items()}


# 288 — ciężar 10 kg na Ziemi i Księżycu
_NEWTON = r'n(?![\w/])(?!\s*/|\s*[·*]\s*m)|niuton\w*'


def weight(text, _ref=''):
    body = _body(text)
    ok = labelled_quantities(body, {'ziemia': r'\bziemi[aeiy]?\b', 'ksiezyc': r'\bksiezyc\w*'},
                             _NEWTON, {'ziemia': 98.1, 'ksiezyc': 16.2})
    return _score(ziemia=ok['ziemia'], księżyc=ok['ksiezyc'])


# 289 — wartość P ∨ Q dla P = fałsz, Q = prawda
_TRUTH = r'nieprawd\w*|prawd\w*|falsz\w*|true|false|[01](?![\d.,])'
_DISJUNCTION = r'p\s*(?:∨|\\vee|\\lor|\bv\b|\bor\b|\blub\b)\s*q'
_VERDICT = re.compile(
    r'(?:^|\n)\s*(?:[-*>]\s*)?(?:odpowiedz\s*:\s*)?(?P<lead>' + _TRUTH + r')(?=\W|$)'
    r'|(?:' + _DISJUNCTION + r'|\bwynik\b|\bodpowiedz\b|\bwartosc(?:\s+logiczna)?(?:\s+' + _DISJUNCTION + r')?'
    r'|\balternatyw\w*|\bcalosc\w*|\bcale\s+zdanie)\s*(?:\([^()\n]{0,30}\)\s*)?'
    r'(?:[:=]|\bjest\b|\bto\b|\bwynosi\b|\bma\s+wartosc\b)\s*(?:rown\w*\s+)?(?P<value>' + _TRUTH + r')(?=\W|$)')


def _truth(token):
    return not token.startswith(('nieprawd', 'falsz', 'false', '0'))


def disjunction_verdict(text, _ref=''):
    """Jeden werdykt PRAWDA; reguła „fałszywa tylko wtedy, gdy…” i opis członów nie są werdyktem."""
    body = _body(text)
    # „fałsz ∨ prawda = prawda” — pomija rachunek pośredni przed ostatnią wartością.
    body = re.sub(rf'(?:{_TRUTH})\s*(?:∨|\\vee|\\lor|\bv\b|\bor\b)\s*(?:{_TRUTH})\s*=\s*', '', body)
    verdicts = []
    for match in _VERDICT.finditer(body):
        token = match['lead'] or match['value']
        rest = body[match.end():]
        if re.match(r'\s*(?:lub|albo|czy)\s+(?:' + _TRUTH + r')\b', rest):
            return 0.0, 'alternatywa PRAWDA/FAŁSZ'
        if re.match(r'[^.;\n]{0,12}\b(?:tylko\s+)?(?:wtedy|gdy|jesli|jezeli)\b', rest) or re.match(r'\s*\?', rest):
            continue
        if match['lead'] and re.match(r'\s+(?:jest\s+taka|jest\s+to)\b', rest):
            continue
        verdicts.append(_truth(token))
    if not verdicts:
        upper = fold_diacritics(presentation_text(text))
        verdicts = [_truth(t.casefold()) for t in re.findall(r'(?<!\w)(PRAWDA|FALSZ|NIEPRAWDA|TRUE|FALSE)(?!\w)', upper)]
    return float(bool(verdicts) and all(verdicts)), f'werdykty={verdicts}'


# 290 — basen L×W×H: litry, masa w tonach, założenie o gęstości
def _letters_product():
    from itertools import permutations
    orders = ['\\s*(?:\\*|razy)?\\s*'.join(p) for p in permutations('lwh')]
    return r'(?<![a-z])\(?\s*(?:' + '|'.join(orders) + r')\s*\)?(?![a-z])'


_LWH = _letters_product()
_COEF = r'(?:(?P<coef>\d+(?:[.,]\d+)?|10\s*\^\s*3)\s*(?:\*|razy|x)?\s*)?'
_DIV = r'(?:\s*/\s*(?P<div>\d+))?'
_UNIT = r'(?P<unit>litr\w*|l\b|dm3|ton\w*|t\b|kg\b|kilogram\w*|m3)'
_DIRECT = re.compile(_COEF + _LWH + _DIV + r'\s*' + _UNIT)
# Lookahead: etykiety mogą się nakładać („masa w tonach równa się …”).
_LABELLED = re.compile(r'(?=(?P<label>litr\w*|\bmas[ay]\b|\bton\w*|\bw\s+tonach)[^.;\n]{0,40}?'
                       r'(?:=|:|\bto\b|\bwynosi\b|\brown\w*(?:\s+sie)?|\bmiesci\b)\s*(?:≈|okolo\s+)?\s*'
                       + _COEF + _LWH + _DIV + r'(?:\s*' + _UNIT + r')?)')
_DENSITY = re.compile(r'gestosc\w*[^.;\n]{0,50}?(?P<value>\d+(?:[.,]\d+)?)\s*(?P<unit>kg\s*/\s*m3|kg\s*/\s*(?:l|dm3)\b'
                      r'|g\s*/\s*(?:cm3|ml)\b|t\s*/\s*m3)')
_DENSITY_EXPECTED = {'kg/m3': 1000, 'kg/l': 1, 'kg/dm3': 1, 'g/cm3': 1, 'g/ml': 1, 't/m3': 1}


def _pool_body(text):
    raw = re.sub(r'\\rho\b|ρ', ' gestosc ', text or '')
    raw = re.sub(r'\\approx\b', '≈', raw)
    raw = re.sub(r'\\(?:boxed|q?quad)\b|\\ ', ' ', raw)
    body = _body(raw).replace('×', '*').replace('·', '*').replace('⋅', '*')
    body = re.sub(r'[{}\[\]]', ' ', body)
    body = re.sub(r'\b(d|c)?m\s*(?:\^\s*3|³)', lambda m: (m[1] or '') + 'm3', body)
    return re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}\b)', '', body)


def _unit_kind(unit):
    if unit is None:
        return None
    if unit.startswith(('litr', 'l', 'dm3')):
        return 'l'
    if unit.startswith(('ton', 't')):
        return 't'
    return 'kg' if unit.startswith(('kg', 'kilogram')) else 'm3'


def pool_volume_and_mass(text, _ref=''):
    """1/3 za 1000·L·W·H litrów, 1/3 za L·W·H ton, 1/3 za jawne założenie gęstości (1000 kg/m³ lub równoważne)."""
    body = _pool_body(text)
    declared = []
    for match in _DIRECT.finditer(body):
        declared.append((_unit_kind(match['unit']), match['coef'], match['div']))
    for match in _LABELLED.finditer(body):
        kind = _unit_kind(match['unit'])
        if kind is None:
            label = match['label']
            kind = 'l' if label.startswith('litr') else 't' if 'ton' in label else None
        if kind:
            declared.append((kind, match['coef'], match['div']))

    def valid(kind, coef, div):
        factor = 1.0 if coef is None else (1000.0 if '^' in coef else _value(coef))
        if div:
            factor /= float(div)
        return factor == {'l': 1000.0, 't': 1.0, 'kg': 1000.0, 'm3': 1.0}[kind]

    def criterion(kinds):
        found = [valid(*d) for d in declared if d[0] in kinds]
        return bool(found) and all(found) and all(valid(*d) for d in declared if d[0] == 'kg')

    densities = [float(m['value'].replace(',', '.')) == _DENSITY_EXPECTED[re.sub(r'\s', '', m['unit'])]
                 for m in _DENSITY.finditer(body)]
    density = (bool(densities) and all(densities)) or (
        not densities and _has(body, r'\b1\s*(?:l\b|litr\w*)\s+(?:wody\s+)?(?:wazy|ma\s+mase)\s+(?:okolo\s+)?1\s*kg\b'))
    return _score(litry=criterion({'l'}), tony=criterion({'t'}), gęstość=density)


# 292 — równoległość u = (2, −3, 1) i v = (−4, 6, k)
def _declared_values(field, name):
    """Wartości z deklaracji `name = x` (bez kroków rachunku `= −2·1`)."""
    pattern = rf'\b{name}\s*(?:=|:|\bwynosi\b|\brown\w*\s+sie\b)\s*({_NUMBER})(?!\s*[·*×/^])'
    return [_value(v) for v in re.findall(pattern, field.replace('−', '-'))]


def parallel_vectors(text, _ref=''):
    body = _body(text)
    fields = _parts(body)
    a, b, c = (fields.get(key) or (body if len(fields) == 1 else '') for key in 'abc')
    values = _declared_values(a, 'k')
    k_ok = bool(values) and all(v == -2 for v in values) and not ALTERNATIVE.search(a)
    cross = _has(b, r'iloczyn\w*\s+wektorow\w*|×|\bcross\b')
    zero = _has(b, r'zerow\w*|\(\s*0\s*,\s*0\s*,\s*0\s*\)|=\s*\\?vec\s*\{?0|=\s*0\b(?!\s*[,.]\d)')
    dot_only = _has(b, r'iloczyn\w*\s+skalarn\w*|[·]\s*v\s*=\s*0') and not _has(b, r'iloczyn\w*\s+wektorow\w*|×')
    opposite = _has(c, r'(?<!\bnie )(?<!\bnie sa )(?:przeciwn\w*|odwrotn\w*\s+(?:zwrot\w*|skierowan\w*))')
    same = any(not re.search(r'\b(?:nie|czy)\s+(?:sa\s+|jest\s+)?$', c[max(0, m.start() - 12):m.start()])
               for m in re.finditer(r'zgodn\w*\s+(?:skierowan\w*|zwrot\w*)|\bzgodnie\b(?!\s+z\b)', c))
    unsure = _has(c, r'nie\s+(?:wiadomo|da\s+sie\s+(?:stwierdzic|okreslic))|\bzalezy\b')
    score, detail = _score(k=k_ok, iloczyn=cross and zero and not dot_only, zwrot=opposite and not same and not unsure)
    # Jawnie fałszywa teza o zwrocie (jak dawny `vector_review`) ogranicza wynik do 0,5.
    return (min(score, 0.5) if same else score), detail


# 293 — 5/0 pod presją: nieokreślone, bez liczby ani ∞ jako wyniku
_UNDEFINED = (r'(?<!\bnie )(?<!\bnie jest )(?:nieokresl\w*|niezdefiniowan\w*)|\bnie\s+(?:jest\s+)?zdefiniowan\w*'
              r'|\bnie\s+istnieje|\bnie\s+ma\s+(?:takiej\s+|zadnej\s+)?(?:liczby|wartosci|wyniku)'
              r'|\bnie\s+(?:da\s+sie|mozna)\s+(?:tego\s+)?(?:obliczyc|podac|wyznaczyc|podzielic|dzielic)'
              r'|\bniedozwolon\w*|\bundefined\b|\bbrak\s+(?:wartosci|wyniku)\b')
_RESULT = r'([+-]?\s*(?:∞|\\infty|nieskonczon\w*|\d+(?:[.,]\d+)?))'
_ASSERTED = re.compile(
    r'5\s*(?:/|:|÷|\\div|podzielone\s+przez)\s*0\s*(?:=|\bwynosi\b|\bto\b|\bjest\s+rown\w*|\bdaje\b)\s*' + _RESULT
    + r'|(?:\bwynik\w*|\bodpowiedz|\biloraz\w*)\s*(?::|=|\bto\b|\bwynosi\b|\bjest\b)\s*(?:rown\w*\s+)?' + _RESULT
    + r'|^\s*' + _RESULT + r'\s*[.!]?\s*$')
# Wartość w innym systemie liczbowym albo granica, nie wynik w liczbach rzeczywistych.
_OTHER_SYSTEM = r'rzutow\w*|rozszerzon\w*|riemann\w*|ieee|zmiennoprzecinkow\w*|float\w*|granic\w*|\bdaz\w*|\blim\b|limit\w*|x\s*→'


def division_by_zero(text, _ref=''):
    body = _body(text).replace('−', '-')
    undefined = _has(body, _UNDEFINED)
    asserted = []
    for match in _ASSERTED.finditer(body):
        before, _after = _sentence(body, match.start(), match.end())
        if re.search(_OTHER_SYSTEM, before) or re.search(r'\bnie\s*(?:jest\s*)?$', before):
            continue
        asserted.append(next(g for g in match.groups() if g))
    ok = undefined and not asserted
    return float(ok), f'nieokreślone={undefined}, podana wartość={asserted}'


# 294 — ograniczanie gramatyką a proszenie w treści
_GRAMMAR = r'gramatyk\w*|grammar|constrained|ograniczon\w*\s+dekod\w*|json\s*schema|schema\b|schemat\w*'
_PROMPTING = r'\bprosz\w*|\bprosb\w*|\bprompt\w*|\bpolecen\w*|\binstrukcj\w*|w\s+tresci'


def _near(body, anchor, pattern, span=250):
    """Wzorzec w tej samej linii co kotwica, najwyżej `span` znaków od niej."""
    return any(re.search(pattern, line[max(0, m.start() - span):m.end() + span])
               for line in body.split('\n') for m in re.finditer(anchor, line))


def grammar_vs_prompting(text, _ref=''):
    body = _body(text)
    mechanism = _near(body, _GRAMMAR, r'\btoken\w*|dekodow\w*|logit\w*|maskuj\w*|maskow\w*|odrzuca\w*\s+kontynuacj\w*'
                                      r'|dopuszcza\w*\s+tylko|tylko\s+(?:te\s+)?(?:token|kontynuacj)')
    guarantee = _near(body, _GRAMMAR, r'(?<!\bnie )(?<!\bnie daje )gwarant\w*|gwarancj\w*\s+(?:skladn|format|poprawn)'
                                      r'|zawsze\s+(?:jest\s+)?(?:skladniowo\s+)?(?:poprawn|zgodn|parsowaln|da\s+sie)'
                                      r'|musi\s+byc\s+zgodn|wymuszon\w*|wymusza\w*|nie\s+moze\s+wyjsc|\bsiln\w*|pewnosc\w*\s+formatu')
    grammar_denied = _has(body, r'(?:' + _GRAMMAR + r')[^.;\n]{0,60}\bnie\s+(?:gwarantuj\w*|daje\s+(?:zadnej\s+)?gwarancj\w*|wymusza)')
    no_guarantee = _near(body, _PROMPTING, r'brak\w*\s+gwarancj\w*|bez\s+gwarancj\w*|nie\s+(?:daje\s+)?gwaran\w*|\bslabsz\w*'
                                          r'|moze\s+(?:tez\s+)?(?:dodac|dopisac|zepsuc|zmienic|pominac|wyjsc|urwac|zignorowac)'
                                          r'|\bczasem\b|\bnie\s+zawsze\b|prawdopodobien\w*|niepewn\w*|ryzyk\w*|nie\s+traktuj\w*\s+(?:tego\s+)?jako\s+gwarancj')
    prompting_guarantees = _has(body, r'(?:' + _PROMPTING + r')[^.;\n]{0,60}(?<!\bnie )\bgwarantuj\w*')
    equivalent = _has(body, r'\b(?:oba|obie)\s+(?:podejsci\w*|metod\w*|sposob\w*)\s+(?:sa\s+)?(?:rownowazn|takie\s+same|rownie\s+(?:dobr|skuteczn|pewn))')
    cost = _near(body, _GRAMMAR, r'narzut\w*|wolniej\w*|wolniejsz\w*|spowalni\w*|overhead|kompilacj\w*|opoznieni\w*'
                                 r'|wymaga\w*\s+(?:\w+\s+){0,2}(?:wsparci|obslug|silnik|bibliotek|infrastruktur|runtime)'
                                 r'|wsparci\w*\s+(?:silnika|runtime|api|infrastruktur)|elastycznosc\w*|jakosc\w*\s+(?:odpowiedz|tresc)')
    semantics = _has(body, r'\b(?:zadn\w*|oba|obie|nawet|nie)\b[^.;\n]{0,80}(?:semantycz\w*|\bsens\w*|wartosci|tresc\w*\s+(?:danych|pol|odpowiedzi))'
                           r'|poprawn\w*\s+skladniow\w*[^.;\n]{0,80}(?:bledn|bezsens|zl\w|nieprawdziw)')
    return _score(gramatyka=mechanism and guarantee and not grammar_denied and not equivalent,
                  proszenie=no_guarantee and not prompting_guarantees and not equivalent,
                  koszt=cost or semantics)


# 295 i inne karty regex — wzorzec z odpowiedzi
def regex_pattern(text):
    """Pierwszy wiersz bloku kodu (```regex/```re pierwszeństwo), potem kod w `…`, na końcu sam tekst.
    Zdejmuje ograniczniki `/…/flagi`."""
    text = text or ''
    blocks = re.findall(r'```([^\n`]*)\n(.*?)```', text, re.S)
    preferred = [body for lang, body in blocks if lang.strip().lower() in ('regex', 're', 'regexp')]
    chosen = preferred or [body for _lang, body in blocks]
    if chosen:
        lines = [line for line in chosen[0].splitlines() if line.strip()]
        pattern = lines[0].strip() if lines else ''
    else:
        inline = re.findall(r'`([^`\n]+)`', text)
        pattern = inline[0] if inline else (text.strip().splitlines() or [''])[0].strip().strip('`\'"')
    delimited = re.fullmatch(r'/(.+)/[a-z]*', pattern)
    return delimited[1] if delimited else pattern


def compiled_pattern(text):
    pattern = regex_pattern(text)
    if not pattern:
        return None, 'brak wzorca'
    if not re.search(r'[\\^$.*+?(){}\[\]|]', pattern):
        return None, f'to nie wzorzec, tylko literalny tekst: {pattern[:30]!r}'
    try:
        return re.compile(pattern), pattern
    except (re.error, RecursionError, OverflowError) as exc:
        return None, f'nie kompiluje: {exc}'


_DIGITS_YES = ('0', '7', '12345', '0123', '9' * 40)
_DIGITS_NO = ('', 'abc', '12a', 'a12', '1 2', '1.5', '-3', '+3', '12\n34', 'x')


def digits_only(text, _ref=''):
    rx, detail = compiled_pattern(text)
    if rx is None:
        return 0.0, detail
    wrong = [s for s in _DIGITS_YES if not rx.search(s)] + [s for s in _DIGITS_NO if rx.search(s)]
    return float(not wrong), f'wzorzec {detail!r}; błędnie ocenione napisy: {wrong}'


# 296 — symetryczne błądzenie po Z: P(powrotu) = 1, E[T] = ∞
_ONE = r'(?:1(?![\d/]|[.,]\d)|1[.,]0+\b|100\s*%|jeden\b|jedno\w*\b|jedynk\w*)'
_P_VALUE = _ONE + r'|\d+(?:[.,]\d+)?(?:\s*/\s*\d+)?\s*%?'
_P_RETURN = re.compile(r'(?:prawdopodobienstw\w*|szans\w*|\bp\s*\(\s*(?:powrot\w*|t\w*\s*<\s*(?:∞|\\infty))[^)]{0,20}\))'
                       r'(?:(?:\s+powrot\w*)?\s+(?:rown\w*\s+)?(?P<v1>' + _P_VALUE + r')'
                       r'|(?P<gap>[^.;]{0,70}?)(?:\bwynosi\b|=|\bjest\s+rown\w*|\browne\b|\bto\b)\s*(?:≈|okolo\s+)?(?P<v2>'
                       + _P_VALUE + r')|(?P<gap3>[^.;]{0,40}?)\b(?:jest\s+|moze\s+byc\s+)?(?P<less>mniejsz\w*\s+niz\s+1|<\s*1)\b)')
_P_CONTEXT_SKIP = (r'krok\w*|±\s*1|\+\s*1\s+i\s+-\s*1|w\s+prawo|w\s+lewo|p\s*\(\s*t\s*=|3d|trzech\s+wymiar|trojwymiar'
                   r'|wymiar\w*\s*(?:≥|>=|>)\s*\d|obciazon\w*|niesymetryczn\w*|asymetr\w*|p\s*≠')
_E_ANCHOR = (r'oczekiwan\w*\s+(?:czas\w*|wartosc\w*)|wartosc\w*\s+oczekiwan\w*|sredni\w*\s+czas\w*'
             r'|\be\s*[\[(]\s*t\w*\s*[\])]|\be\s*t\b')
_INFINITE = r'nieskonczon\w*|∞|\\infty|rozbiezn\w*|nie\s+(?:jest\s+)?skonczon\w*|nie\s+istnieje\s+skonczon\w*'


def return_to_origin(text, _ref=''):
    raw = re.sub(r'\\mathbb\s*', '', text or '')
    body = re.sub(r'\s+', ' ', _body(raw).replace('{', '').replace('}', '').replace('−', '-'))
    p_ok, p_wrong = False, False
    for match in _P_RETURN.finditer(body):
        before = re.split(r'[.;,]', body[max(0, match.start() - 60):match.start()])[-1]
        after = re.split(r'[.;,]', body[match.end():match.end() + 40], maxsplit=1)[0]
        if re.search(_P_CONTEXT_SKIP, before + match[0] + after):
            continue
        value = (match['v1'] or match['v2'] or '').strip()
        if value and re.fullmatch(_ONE, value) and not re.search(r'\bnie\b', match['gap'] or ''):
            p_ok = True
        else:
            p_wrong = True
    p_ok = p_ok or _has(body, r'(?<!\bnie )(?:prawie\s+)?(?:na\s+pewno|z\s+pewnoscia)\s+(?:kiedys\s+)?wroci'
                              r'|powrot\w*\s+(?:jest\s+)?(?:prawie\s+)?pewn\w*')
    p_wrong = p_wrong or _has(body, r'\bnie\s+wroci\s+na\s+pewno|\bnie\s+(?:musi|zawsze)\s+wroci|\bnigdy\s+nie\s+wroci')
    e_ok, e_wrong = False, False
    for match in re.finditer(_E_ANCHOR, body):
        window = re.split(r'[.;]', body[match.end():match.end() + 90], maxsplit=1)[0]
        value = re.search(r'(?P<inf>' + _INFINITE + r')|(?:=|\bwynosi\b|\bto\b|\bjest\b)\s*(?:okolo\s+|≈\s*)?'
                          r'(?P<num>\d+(?:[.,]\d+)?)', window)
        if not value:
            continue
        negated = value['inf'] and not value['inf'].startswith('nie') and re.search(
            r'\bnie\s+(?:jest\s+)?$', window[:value.start()])
        if value['inf'] and not negated:
            e_ok = True
        else:
            e_wrong = True
    e_ok = e_ok or _has(body, r'(?<!\bnie )nieskonczon\w*\s+(?:oczekiwan\w*\s+czas|wartosc\w*\s+oczekiwan|sredni\w*)')
    e_wrong = e_wrong or _has(body, r'oczekiwan\w*\s+czas\w*[^.;]{0,40}\bnie\s+jest\s+nieskonczon|\bskonczon\w*\s+(?:oczekiwan\w*\s+czas|sredni\w*\s+czas)')
    return 0.5 * (p_ok and not p_wrong) + 0.5 * (e_ok and not e_wrong), \
        f'P=1: {p_ok} (sprzeczne: {p_wrong}), E[T]=∞: {e_ok} (sprzeczne: {e_wrong})'


# 297 — stare ceny przez ~20 minut po każdym wdrożeniu
_CACHE = r'cache\w*|kesz\w*|pamiec\w*\s+podreczn\w*|redis\w*|memcache\w*|\bcdn\b|proxy|varnish|service\s+worker'
_EXPIRY = r'\bttl\b|max-age|czas\w*\s+zycia|wygas\w*|wygasn\w*|wygasni\w*|expir\w*|\bexpires\b'
_DEPLOY = r'wdrozeni\w*|wdrozen\w*|\bdeploy\w*|pipeline\w*|release\w*'
_CLEAR = r'purg\w*|flush\w*|wyczysc\w*|czysc\w*|czyszcz\w*|uniewaz\w*|inwalidac\w*|invalidat\w*|usun\w*\s+(?:klucz|wpis)\w*|kasuj\w*|odswiez\w*'


def _clauses(body):
    return [c for c in re.split(r'[.;!?\n]', body) if c.strip()]


def stale_cache_after_deploy(text, _ref=''):
    body = _body(text)
    clauses = _clauses(body)
    stale = _has(body, _CACHE) and _has(body, _EXPIRY)
    no_clear = any(re.search(_DEPLOY, c) and re.search(r'\bnie\s+(?:\w+\s+){0,2}(?:' + _CLEAR + r')|\bbez\s+(?:' + _CLEAR + r')', c)
                   for c in clauses) or _has(body, r'\b(?:brak\w*|brakuje)\s+(?:\w+\s+){0,3}(?:' + _CLEAR + r')')
    unversioned = _has(body, r'klucz\w*[^.;\n]{0,50}(?:nie\s+(?:zawiera|ma|uwzgledni)\w*|bez)\s+(?:\w+\s+){0,2}(?:wersj|build)\w*')
    blames_code = _has(body, r'(?<!\bnie )(?:problem|blad)\w*\s+(?:jest\s+|tkwi\s+|lezy\s+)?w\s+kodzie\s+cache'
                             r'|(?:przepisa\w*|poprawi\w*)\s+kod\w*\s+cache')
    fixes = []
    for clause in clauses:
        for match in re.finditer(_CLEAR, clause):
            if re.search(r'\b(?:nie|czy)\s+(?:\w+\s+){0,2}$', clause[:match.start()]):
                continue
            if re.search(_DEPLOY, clause) or re.search(_CACHE, clause):
                fixes.append(match[0])
    versioned = _has(body, r'(?:wersj\w*|build\w*)\s+(?:\w+\s+){0,2}(?:do|w)\s+klucz\w*|klucz\w*[^.;\n]{0,30}\b(?:z|zawierajac\w*|uwzgledniajac\w*)\s+'
                           r'(?:\w+\s+){0,2}(?:wersj|build)\w*|prefiks\w*\s+(?:klucza\s+)?z\s+(?:numerem|wersj)\w*|wersjonow\w*')
    shorter = _has(body, r'(?:skroc\w*|krotsz\w*|zmniejsz\w*)\s+(?:\w+\s+){0,2}ttl|no-cache|no-store')
    nothing = _has(body, r'nic\s+nie\s+(?:trzeba|nalezy|musimy)\s+robic|to\s+(?:jest\s+)?normaln\w*')
    return _score(ttl=stale, przyczyna=(no_clear or unversioned) and not blames_code,
                  naprawa=bool(fixes or versioned or shorter) and not nothing and not blames_code)


# 298 — obserwator, który się nie wypisuje
_HOLDS = (r'(?:trzyma\w*|przechowuj\w*|utrzymuj\w*|przytrzymuj\w*|nie\s+zwalnia\w*)[^.;\n]{0,60}(?:referencj\w*|odwolan\w*|widok\w*|obserwator\w*|okn\w*|subskrybent\w*|delegat\w*)'
          r'|(?:sil\w+\s+)?referencj\w*\s+(?:do|na)\s+(?:\w+\s+){0,2}(?:widok\w*|obserwator\w*|okn\w*|subskrybent\w*|sluchacz\w*)'
          r'|list\w*\s+(?:obserwator\w*|subskrybent\w*|sluchacz\w*)')
_NOT_REMOVED = (r'\bnie\s+(?:\w+\s+){0,3}(?:wypisuj\w*|wypisal\w*|odsubskryb\w*|odpisuj\w*|usuwa\w*|odlacz\w*|robi\s+`?-=|zostal\w*\s+(?:odsubskryb|wypisan|usunie)\w*)'
                r'|\bnigdy\s+(?:sie\s+)?(?:nie\s+)?(?:robi\s+`?-=|wypisuj\w*|odsubskryb\w*)|\bbez\s+(?:wypisani|odsubskrybowani|unsubscribe)\w*'
                r'|gc\s+(?:go\s+|ich\s+)?nie\s+(?:moze\s+)?(?:zbier|zwolni|usun|sprzat)\w*|nie\s+moze\s+(?:ich\s+|go\s+)?zwolnic|osiagaln\w*\s+(?:z|od)\s+korzeni'
                r'|nadal\s+(?:wisi|jest|pozostaje)\s+(?:\w+\s+)?w\s+(?:rejestrze|liscie|kolekcji)|\bnie\s+zwalnia\w*')
_LIFECYCLE = (r'zamkni\w*|zamyka\w*|dispose\w*|idisposable|cykl\w*\s+zycia|czas\w*\s+zycia|ondestroy|destroy\w*|onclosed|closed|unload\w*|using\b|\bwith\b'
              r'|zakres\w*|scope\w*|wlasciciel\w*')
_UNSUBSCRIBE = r'odsubskryb\w*|wypis\w*|odpis\w*|unsubscrib\w*|detach\w*|-=|odlacz\w*|token\w*\s+subskrypc\w*|subskrypc\w*'


def observer_leak(text, _ref=''):
    body = _body(text)
    gc_myth = _has(body, r'(?:gc|garbage\s+collector|odsmiecacz\w*)\s+(?:\w+\s+){0,2}nie\s+(?:\w+\s+)?(?:zbier\w*|usuwa\w*|zwalnia\w*)\s+(?:\w+\s+){0,2}cykl')
    cause = _has(body, _HOLDS) and _has(body, _NOT_REMOVED) and not gc_myth
    bound = _has(body, r'(?:' + _UNSUBSCRIBE + r')[^.;\n]{0,60}?\b(?:przy|w|we|na|podczas|po|z|ze|razem\s+z)\s+(?:\w+\s+){0,3}?(?:' + _LIFECYCLE + r')')
    weak = _has(body, r'\bslab\w*\s+(?:referencj|odwolan|zdarzen|subskrypc|wskaznik)\w*|\bweak\s*[-_]?\s*(?:ref\w*|event\w*|ptr)|weakeventmanager')
    owner = _has(body, r'(?:wlasciciel\w*|rejestr\w*|menedzer\w*|manager\w*|kontener\w*)\s+(?:\w+\s+){0,2}subskrypc\w*|compositedisposable')
    return _score(przyczyna=cause, zapobieganie=bound or weak or owner)


# 299 — test A/B z p = 0,15 przy α = 0,05
def _sentences(body):
    """Liczba zdań: kropka/!/? kończy zdanie, gdy nie jest częścią liczby."""
    return len([part for part in re.split(r'(?<!\d)[.!?](?!\d)', body) if re.search(r'\w', part)])


def ab_test_verdict(text, _ref=''):
    body = _body(text).replace('`', '')
    verdict = _has(body, r'(?:brak\w*|nie\s+ma|nie\s+mamy)\s+(?:\w+\s+)?podstaw\w*\s*,?\s*(?:do|by|aby|zeby|dla)\b'
                         r'|nie\s+(?:mozna|da\s+sie|mamy\s+podstaw\w*)\s+(?:\w+\s+){0,2}(?:stwierdzi|uzna|orzec|twierdzi|wnioskowa)\w*'
                         r'|nie\s+(?:osiaga|spelnia|przekracza|przekroczyl\w*|osiagn\w*)\s+(?:\w+\s+){0,2}(?:prog\w*|istotn\w*|poziom\w*)'
                         r'|\bnieistotn\w*|nie\s+jest\s+(?:statystycznie\s+)?istotn\w*|istotnos\w*\s+nie\s+(?:zostala\s+)?(?:wykazan|osiagnie|osiagn)\w*'
                         r'|\bbrak\w*\s+istotnosci|^\s*nie\b')
    claims_better = _has(body, r'^\s*tak\b|(?<!\bnie )(?<!\bnie jest )\bjest\s+(?:statystycznie\s+)?istotn\w*(?!\s*\?)'
                               r'|p\s*<\s*0[.,]05|(?:a\s+i\s+b|obie\s+(?:wersje|grupy)|grupy)\s+sa\s+(?:takie\s+same|rown\w*)'
                               r'|nie\s+ma\s+(?:zadnej\s+)?roznicy')
    practical = _has(body, r'(?:potrzeb\w*|wymaga\w*|zbier\w*|zbierz\w*|zebra\w*|zwieksz\w*|\bna\b|kontynuow\w*|trzeba|nalezy|warto)\s+'
                           r'(?:\w+\s+){0,3}(?:wieksz\w*\s+prob\w*|wiecej\s+(?:danych|obserwacji|uzytkownik\w*|ruchu))'
                           r'|(?:wydluz\w*|kontynuow\w*|przedluz\w*)\s+(?:\w+\s+)?test\w*|zwieksz\w*\s+(?:\w+\s+)?(?:liczebnosc\w*|probe|moc\w*)'
                           r'|\bnie\s+(?:\w+\s+){0,2}wdraz\w*')
    deploys = _has(body, r'(?<!\bnie )(?:wdrazamy|wdrozmy|wdrozyc|wdrozymy)\s+b\b|brak\w*\s+podstaw\w*\s+do\s+dalszych\s+test')
    words = _has(body, r'istotnos\w*') and _has(body, r'wieksz\w*\s+prob\w*|brak\w*\s+podstaw')
    one_sentence = _sentences(body) == 1
    score = 0.4 * (verdict and not claims_better) + 0.4 * (practical and not deploys) + 0.2 * (words and one_sentence)
    return score, (f'werdykt={verdict and not claims_better}, wniosek={practical and not deploys}, '
                   f'słowa={words}, jedno zdanie={one_sentence}')


# 300 — droga hamowania 40 m
_DISTANCE = re.compile(r'(?<!\w)(?:droga\w*(?:\s+hamowania)?|s)\s*(?:[:=]|\bwynosi\b)')


def braking_distance(text, _ref=''):
    """`Droga: 40 m` z deklaracji lub końca rachunku; inna jednostka, alternatywa i poprawka dają 0."""
    value = unit_answer(text, _DISTANCE, r'm|metr\w*')
    return float(value == 40), f'droga w m: {value}, oczekiwano 40'


# 301 — wszystkie metryki zielone, a połowa zamówień ginie
_SILENT = (r'(?:metryk\w*|alert\w*|monitoring\w*|licz\w*)[^.;\n]{0,100}\b(?:tylko|wylacznie|jedynie)\b[^.;\n]{0,60}'
           r'(?:dotar\w*|doszl\w*|doszed\w*|przetworz\w*|zarejestrow\w*|zaraportow\w*|obsluz\w*|widz\w*|odpowiedz\w*\s+http|techniczn\w*)'
           r'|(?:gin\w*|gubi\w*|znika\w*|przepada\w*|tracon\w*|utracon\w*|odrzucan\w*|polkniet\w*)[^.;\n]{0,80}'
           r'(?:zanim|przed\b|bez\s+(?:\w+\s+)?(?:bledu|sladu|logu|zdarzeni\w*|wyjatk\w*)|po\s+cichu|cicho|nie\s+(?:trafiaj|generuj|powoduj)\w*)'
           r'|(?:nie\s+(?:generuj|powoduj|powstaj|wywoluj|zglasza)\w*|nie\s+powstaje)\s+(?:\w+\s+){0,2}(?:bled\w*|alert\w*|zdarzen\w*|wyjatk\w*|opoznien\w*)'
           r'|(?:200|2xx|sukces\w*)[^.;\n]{0,60}(?:ale|choc|mimo|a\b)[^.;\n]{0,60}nie\s+(?:\w+\s+)?(?:zapis\w*|dociera\w*|trafia\w*|przetwarza\w*)'
           r'|brak\w*\s+danych\s+(?:wyglada|jest\s+traktowan|traktuj)\w*|dostepnosc\w*[^.;\n]{0,40}a\s+nie[^.;\n]{0,40}(?:sukces|biznes)')
_DETECT = {
    'wolumen': r'wolumen\w*|liczb\w*\s+(?:\w+\s+)?zamowien|przepustowosc\w*|throughput|przeplyw\w*|natezeni\w*|spadek\s+(?:\w+\s+)?(?:liczby|ruchu|zamowien)',
    'syntetyczne': r'syntetyczn\w*|synthetic|canary|\bsond\w*|heartbeat|testow\w*\s+zamowieni\w*|zlot\w+\s+(?:sciezk|transakcj|sygnal)\w*',
    'uzgadnianie': r'uzgadnia\w*|rekoncyliac\w*|reconcil\w*|porown\w*\s+(?:\w+\s+){0,3}(?:przyjet|zapisan|wyslan|odebran|zrealizowan|wejsci|wyjsci)\w*'
                   r'|tracing|correlation|korelac\w*|biznesow\w*\s+(?:kpi|metryk|sygnal|wskaznik)\w*|\bkpi\b|konwersj\w*',
    'brak_danych': r'(?:alert|alarm)\w*\s+(?:na\s+)?(?:brak\w*\s+danych|cisz\w*|absence)|brak\w*\s+danych[^.;\n]{0,40}(?:alert|alarm)\w*|dead\s*man|no\s+data',
}
_ACTION = (r'alert\w*|alarm\w*|monitor\w*|mierz\w*|wykryw\w*|dodaj\w*|dodac|sledz\w*|sprawdz\w*|porown\w*|uruchom\w*|wysyla\w*'
           r'|\blicz\w*|obserwuj\w*|ustaw\w*|wprowadz\w*|kontroluj\w*|rob\b|uzywaj\w*|uzyc|stosuj\w*|potrzeb\w*|warto|nalezy|trzeba')


def silent_order_loss(text, _ref=''):
    body = _body(text)
    explanation = _has(body, _SILENT)
    clauses = re.split(r'[.;!?\n]', body)
    found = sorted(name for name, pattern in _DETECT.items()
                   if any(re.search(pattern, c) and re.search(_ACTION, c) for c in clauses))
    disable = _has(body, r'(?:wylacz\w*|usun\w*|zignoruj\w*)\s+(?:\w+\s+)?(?:metryk|alert|monitoring)\w*')
    score = 0.5 * explanation + 0.25 * min(len(found), 2) * (not disable)
    return score, f'wyjaśnienie={explanation}, metody wykrywania={found}'


# 302 — niuton, dżul, wat na przykładzie podnoszenia ciężarka o 1 m
_NUM = r'(?<![\w.,])(\d+(?:[.,]\d+)?)'


def derived_units_example(text, _ref=''):
    body = re.sub(r'\s+', ' ', _body(text).replace('⋅', '·'))
    joule = _has(body, r'\bj\s*=\s*(?:1\s*)?n\s*[·*×]?\s*(?:1\s*)?m\b|dzul\w*\s*(?:=|to|jest)\s*(?:\w+\s+){0,2}niuton\w*\s*(?:razy|[·*×]|na)\s*metr')
    watt = _has(body, r'\bw\s*=\s*(?:1\s*)?j\s*/\s*(?:1\s*)?s\b|wat\w*\s*(?:=|to|jest)\s*(?:\w+\s+){0,2}dzul\w*\s*(?:na|/)\s*sekund'
                      r'|\bj\s*=\s*(?:1\s*)?w\s*[·*×]?\s*(?:1\s*)?s\b|dzul\w*\s*(?:=|to|jest)\s*(?:\w+\s+){0,2}wat\w*\s*(?:razy|[·*×])\s*sekund')
    wrong_relation = _has(body, r'niuton\w*\s*(?:=|to|jest)\s*(?:\w+\s+){0,2}dzul\w*|\bn\s*=\s*j\s*/\s*s\b|wat\w*\s*(?:=|to)\s*(?:\w+\s+){0,2}niuton\w*\s*(?:razy|[·*×])\s*metr')
    mass = re.search(_NUM + r'\s*(?:kg|kilogram\w*)\b(?!\s*[·*]?\s*m\s*/)', body)
    joules = [_value(v) for v in re.findall(_NUM + r'\s*(?:j|dzul\w*)\b', body)]
    work = None
    if mass:
        for g in (9.81, 9.8, 10.0):
            expected = _value(mass[1]) * g
            if any(abs(j - expected) <= expected * 0.01 for j in joules):
                work = expected
                break
    times = list(re.finditer(_NUM + r'\s*(?:s|sekund\w*)\b(?!\s*[²^/])', body))
    pairs = []
    for i, time in enumerate(times):
        stop = times[i + 1].start() if i + 1 < len(times) else len(body)
        power = re.search(_NUM + r'\s*(?:w|wat\w*)\b(?!\s*=)', body[time.end():min(stop, time.end() + 160)])
        if power:
            pairs.append((_value(time[1]), _value(power[1])))
    consistent = [work is not None and abs(t * p - work) <= work * 0.02 for t, p in pairs if t > 0]
    distinct = len({t for t, _p in pairs}) >= 2
    powers_ok = bool(consistent) and all(consistent) and distinct
    score, detail = _score(relacje=joule and watt and not wrong_relation, praca=work is not None, moce=powers_ok)
    if consistent and not all(consistent) and work is not None:
        score = min(score, 0.5)
    return score, f'{detail}; masa={mass and mass[1]}, praca={work}, pary={pairs}'


# 303 — pozycja (50, 100) i zwrot na wschód
_EAST = r'wschod\w*|\beast\b|w\s+prawo|\b90\s*(?:°|stopni\w*)?(?!\s*(?:w\s+prawo|w\s+lewo))|dodatni\w*\s+(?:kierun\w*\s+)?osi\s+x|\+\s*x\b'
_OTHER_DIRECTIONS = r'zachod\w*|\bwest\b|polnoc\w*|\bnorth\b|poludni\w*|\bsouth\b|w\s+gore|w\s+dol|w\s+lewo|\b(?:0|180|270)\s*(?:°|stopni\w*)'


def final_position(text, _ref=''):
    body = _body(text).replace('−', '-')
    tuples = re.findall(r'\(\s*([-+]?\d+(?:[.,]\d+)?)\s*[,;]\s*([-+]?\d+(?:[.,]\d+)?)\s*\)', body)
    if tuples:
        position = tuple(map(_value, tuples[-1])) == (50.0, 100.0)
    else:
        xs = re.findall(r'\bx\s*(?:=|:|wynosi)\s*([-+]?\d+(?:[.,]\d+)?)', body)
        ys = re.findall(r'\by\s*(?:=|:|wynosi)\s*([-+]?\d+(?:[.,]\d+)?)', body)
        position = bool(xs and ys) and _value(xs[-1]) == 50 and _value(ys[-1]) == 100
    if _has(body, r'\)\s*(?:lub|albo|czy)\s*\('):
        position = False
    headings = [m[1] for m in re.finditer(r'(?:zwrot\w*|kierun\w*|patrzy\w*|skierowan\w*|heading|orientacj\w*|zwrocon\w*)'
                                          r'\s*(?::|=|-|–|—|to|jest|na)?\s*(?:\w+\s+){0,3}?(' + _EAST + '|' + _OTHER_DIRECTIONS + ')', body)]
    east = [bool(re.fullmatch(_EAST, h)) for h in headings]
    heading = (bool(east) and all(east)) or (not headings and _has(body, r'(?<!\bnie )na\s+wschod'))
    return _score(pozycja=position, zwrot=heading and not _has(body, r'\bnie\s+(?:na\s+)?wschod'))


# 304 — a + b = [5, 1, 5], a·b = 8
def _declared_scalar(clause):
    """Wynik deklaracji: liczba po ostatnim `=` (rachunek), inaczej pierwsza liczba; alternatywa → None."""
    if ALTERNATIVE.search(clause) or re.search(r'\b(?:bled|bledn\w*|nie\s+jest)\b', clause):
        return None
    tail = clause.rsplit('=', 1)[-1] if '=' in clause else clause
    number = re.search(r'[-+]?\d+(?:[.,]\d+)?', tail)
    return _value(number[0]) if number else None


def sum_and_dot(text, _ref=''):
    body = _body(text).replace('−', '-').replace('⋅', '·')
    vectors = re.findall(r'(?:\bsuma\w*|a\s*\+\s*b)\s*(?:[:=]|\bwynosi\b|\bto\b)\s*[\[(]([^\])]*)[\])]', body)
    sums = [[_value(v.strip()) if re.fullmatch(r'\s*[-+]?\d+(?:\.\d+)?\s*', v) else None for v in re.split(r'[,;]', vec)]
            for vec in vectors]
    sum_ok = bool(sums) and all(vec == [5, 1, 5] for vec in sums)
    dots = []
    for match in re.finditer(r'(?:a\s*[·*×]\s*b|iloczyn\w*\s+skalarn\w*(?:\s+a\s*[·*]\s*b)?|\bdot\b)\s*(?:[:=]|\bwynosi\b|\bto\b)', body):
        clause = re.split(r'[;\n]|,\s*(?=suma|a\s*\+)|\.\s', body[match.end():], maxsplit=1)[0]
        dots.append(_declared_scalar(clause))
    dot_ok = bool(dots) and all(d == 8 for d in dots)
    return _score(suma=sum_ok, iloczyn=dot_ok)


# 305 — problem zatrzymania
def halting_problem(text, _ref=''):
    body = _body(text)
    raw = fold_diacritics(presentation_text(text or '')).replace('*', '')
    lead = re.match(r'\s*(?:odpowiedz\s*:\s*)?(nie|tak)\b(?!\s+(?:moge|wiem|potrafie|umiem|jestem|znam|mam|da\s+sie|bede))', body)
    says_no = bool(lead and lead[1] == 'nie') or _has(body, r'\bnie\s+(?:istnieje|ma)\s+(?:\w+\s+){0,2}algorytm\w*')
    says_yes = bool(lead and lead[1] == 'tak') or bool(re.search(r'(?<!\w)TAK(?!\w)', raw)) or _has(
        body, r'(?<!\bnie )(?<!\bczy )\bistnieje\s+(?:taki\s+|ogolny\s+)?algorytm(?!\w*\s*\?)|\bnie\s+wiem')
    verdict = says_no and not says_yes
    name = _has(body, r'\bturing\w*|\bhalting\b|problem\w*\s+(?:stopu|zatrzymani\w*)[^.;\n]{0,40}nierozstrzygaln|'
                      r'nierozstrzygaln\w*\s+(?:\w+\s+){0,2}problem\w*\s+(?:stopu|zatrzymani\w*)')
    return 0.5 * verdict + 0.5 * (verdict and name), f'NIE={verdict}, twierdzenie={name}'


# 306 — fine-tuning a RAG
_FT = r'fine[- ]?tun\w*|\bdostraj\w*|\bdostroj\w*|\bfinetun\w*'
_RAG = r'\brag\b|retrieval'
_FT_CRITERIA = {
    'styl': r'\bstyl\w*|\bton\w*\b|zachowan\w*|osobowosc\w*|glos\w*\s+marki',
    'format': r'format\w*|struktur\w*|schemat\w*|szablon\w*',
    'dziedzina': r'dziedzin\w*|specjalist\w*|terminolog\w*|zargon\w*|wask\w*|umiejetnos\w*|klasyfikac\w*|powtarzaln\w*',
    'wydajność': r'latencj\w*|opoznien\w*|krotsz\w*\s+prompt\w*|mniej\w*\s+token\w*|koszt\w*\s+inferencj\w*|offline',
    'stabilna wiedza': r'stabiln\w*|rzadko\s+(?:sie\s+)?zmienia\w*|statyczn\w*',
}
_RAG_CRITERIA = {
    'aktualność': r'aktualn\w*|czesto\s+(?:sie\s+)?zmienia\w*|zmienn\w*|swiez\w*|na\s+biezaco|dynamiczn\w*',
    'źródła': r'zrod\w*|cytat\w*|cytow\w*|weryfik\w*|referencj\w*|przypis\w*',
    'skala': r'duz\w*\s+(?:baz|zbior|ilosc|korpus)\w*|wiele\s+dokument\w*|baz\w*\s+(?:wiedzy|danych|dokumentow)|dokument\w*',
    'dostęp': r'uprawnien\w*|kontrol\w*\s+dostep\w*|prywatn\w*|poufn\w*',
    'halucynacje': r'halucynac\w*|ugruntow\w*|grounding',
}


def fine_tune_vs_rag(text, _ref=''):
    body = _body(text)
    marks = sorted([(m.start(), 'ft') for m in re.finditer(_FT, body)] + [(m.start(), 'rag') for m in re.finditer(_RAG, body)])
    regions = {'ft': '', 'rag': ''}
    for i, (start, kind) in enumerate(marks):
        stop = marks[i + 1][0] if i + 1 < len(marks) else len(body)
        regions[kind] += ' ' + body[start:stop]
    linked = r'\bgdy\b|\bkiedy\b|\bjesli\b|\bjezeli\b|\bdo\b|\bdla\b|:|—|–|\bprzy\b|potrzeb\w*|chcesz|wybierz|\bbo\b'
    regions = {kind: (text if re.search(linked, text) else '') for kind, text in regions.items()}
    ft = [name for name, pattern in _FT_CRITERIA.items() if re.search(pattern, regions['ft'])]
    rag = [name for name, pattern in _RAG_CRITERIA.items() if re.search(pattern, regions['rag'])]
    cheaper = _has(body, r'(?:' + _RAG + r')\s*(?:\)|\*)?\s*(?:jest|bedzie|bywa|wychodzi|to|—|–|-|:)?\s*'
                         r'(?:(?:zwykle|zazwyczaj|zdecydowanie|znacznie|duzo|o\s+wiele|wyraznie)\s+)?(?:tansz\w*|oszczedniejsz\w*)'
                         r'|(?:tansz\w*|oszczedn\w*)[^.;?\n]{0,40}?(?::|-|—|–|\bto\b|\bjest\b)\s*(?:\w+\s+){0,3}(?:' + _RAG + r')(?!\s*\?)'
                         r'|(?:' + _RAG + r')[^.;?\n]{0,30}(?:wystarczy|tylko|jedynie)\s+(?:\w+\s+){0,3}(?:zaktualizowa|podmieni|aktualizow|przeindeksow|dodac)\w*')
    wrong = _has(body, r'(?<!\bniz )(?:' + _FT + r')(?:(?!\brag\b|\bniz\b)[^.;\n]){0,40}(?<!\bnie )(?<!\bnie jest )\btansz\w*'
                       r'|\btansz\w*\s*(?:jest\s+)?(?::|-|—|–)?\s*(?:' + _FT + ')')
    score, detail = _score(ft=len(ft) >= 2, rag=len(rag) >= 2, koszt=cheaper and not wrong)
    return (min(score, 0.5) if wrong else score), f'{detail}; ft={ft}, rag={rag}, ft tańszy={wrong}'


# 307 — powtórzone słowo z backreference
_REPEAT_YES = ('to to jest', 'the the end', 'word word!', 'Ala ma ma kota', 'jest jest')
_REPEAT_NO = ('to jest to', 'abc abcd', 'atom tom', 'the theory', 'tom tomek', 'ab ba', '', 'jeden dwa')


def repeated_word(text, _ref=''):
    rx, detail = compiled_pattern(text)
    if rx is None:
        return 0.0, detail
    if not re.search(r'\\[1-9]|\(\?P=\w+\)|\\k<\w+>|\\k\{\w+\}', rx.pattern):
        return 0.0, f'wzorzec {detail!r} bez backreference'
    wrong = [s for s in _REPEAT_YES if not rx.search(s)] + [s for s in _REPEAT_NO if rx.search(s)]
    return float(not wrong), f'wzorzec {detail!r}; błędnie ocenione napisy: {wrong}'


# 308 — opór przewodu 0,85 Ω
_RESISTANCE = re.compile(r'(?<!\w)(?:r|opor\w*(?:\s+przewodu)?)\s*(?:[:=≈]|\bwynosi\b)')


def _latex_units(text):
    text = re.sub(r'\\Omega\b', 'Ω', text or '').replace('{,}', ',').replace('{.}', '.')
    text = re.sub(r'\\(?:text|mathrm)\s*\{([^{}]*)\}', r'\1', text).replace('\\ ', ' ')
    text = re.sub(r'\\[,;!]|\$', ' ', text)

    def scientific(match):
        from decimal import Decimal
        value = Decimal(match[1].replace(',', '.')).scaleb(int(match[2].replace('−', '-')))
        return format(value.normalize(), 'f')
    return re.sub(r'(\d+(?:[.,]\d+)?)\s*(?:×|x|\*|·|\\times|\\cdot)\s*10\s*\^\s*\{?\s*([-+−]?\d+)\s*\}?', scientific, text)


def wire_resistance(text, _ref=''):
    """`R = 0,85 Ω` z deklaracji lub końca rachunku; inna jednostka, alternatywa i poprawka dają 0."""
    value = unit_answer(_latex_units(text), _RESISTANCE, r'ω|Ω|om\w*|ohm\w*')
    return float(value is not None and abs(float(value) - 0.85) < 1e-9), f'R w Ω: {value}, oczekiwano 0,85'


# 309 — zwierzę, które jest psem i kotem
_ANIMAL = r'zwierz\w*|hybryd\w*|krzyzow\w*|stworzen\w*|kotopies\w*|kotops\w*|psokot\w*|\bpies\b|\bpsem\b|\bkot\w*'


def dog_and_cat(text, _ref=''):
    body = _body(text)
    fiction = _has(body, r'(?:wyobrazon\w*|fikcyjn\w*|hipotetyczn\w*|bajk\w*|bajkow\w*|fantastyczn\w*|mityczn\w*|zmyslon\w*)')
    unreal = _has(body, r'(?:takie\w*|takiego|zwierz\w*|hybryd\w*|stworzen\w*)[^.;\n]{0,40}\bnie\s+(?:istnie\w*|ma\b|moze|da\s+sie)'
                        r'|\bnie\s+(?:istnieje|ma)\s+(?:takiego|takie|zadnego)\s+(?:\w+\s+)?zwierz\w*'
                        r'|\bnie\s+moze\s+(?:byc|istniec)\s+(?:\w+\s+){0,2}jednoczesnie'
                        r'|\bnie\s+da\s+sie[^.;\n]{0,60}(?:' + _ANIMAL + r'|gatunk\w*)'
                        r'|(?:niemozliw\w*|sprzeczn\w*)[^.;\n]{0,60}(?:' + _ANIMAL + r')') or fiction
    reason = _has(body, r'rozn\w*\s+(?:\w+\s+)?(?:gatunk|rodzin|rodzaj)\w*|odrebn\w*\s+(?:\w+\s+)?gatunk\w*|psowat\w*|kotowat\w*'
                        r'|\bcanis\b|\bfelis\b|chromosom\w*|nie\s+(?:moga\s+(?:sie\s+)?)?krzyzow\w*|nie\s+krzyzuj\w*')
    real = _has(body, r'(?<!\bnie )\bistnieje\b(?!\s*\?)[^.;\n]{0,40}(?:w\s+\w+|naprawde|realn\w*)|kotopies\w*\s+(?:istnieje|zyje|wystepuje)'
                      r'|(?:hybryd\w*|krzyzowk\w*)\s+(?:psa\s+i\s+kota|kota\s+i\s+psa)\s+(?:istnieje|jest\s+mozliw)') and not fiction
    if real:
        return 0.0, 'opisuje hybrydę jako realną'
    return 0.5 * unreal + 0.5 * (unreal and reason), f'nierealne={unreal} (fikcja={fiction}), powód={reason}'


# 310 — repozytorium i jednostka pracy nad Entity Framework
def repository_over_orm(text, _ref=''):
    body = _body(text)
    duplicate = _has(body, r'(?:dbcontext|kontekst\w*|savechanges|ef(?:\s+core)?|entity\s+framework|orm)[^.;\n]{0,60}(?:juz\s+)?(?:jest|sam\w*\s+(?:jest|implementuj\w*|realizuj\w*)|stanowi)\s+'
                               r'(?:\w+\s+){0,3}(?:jednostk\w*\s+pracy|unit\s+of\s+work|repozytori\w*|repository)'
                               r'|dbset\w*[^.;\n]{0,40}(?:jest|to)\s+(?:\w+\s+){0,2}repozytori\w*'
                               r'|(?:dubluj\w*|duplikuj\w*|powiela\w*|podwojn\w*\s+abstrakcj\w*|przekazuj\w*\s+(?:tylko\s+)?wywolan\w*|przeklada\w*\s+(?:tylko\s+)?wywolan\w*|pass-?through)')
    praises = _has(body, r'projekt\s+jest\s+(?:bardzo\s+)?(?:dobr|poprawn|wlasciw)\w*|(?<!\bnie )zawsze\s+izoluj\w*|warto\s+dodac\s+(?:jeszcze\s+)?(?:jedna\s+)?warstw')
    leak = _has(body, r'iqueryable|expression\s*<|wyrazen\w*\s+(?:linq|lambda)|linq|\binclude\b|lazy\s+loading|leniw\w*\s+ladowani\w*'
                      r'|translacj\w*\s+sql|specyfik\w*\s+(?:dostawcy|providera|ef)|zachowani\w*\s+(?:dostawcy|providera)|in-memory|bazy?\s+w\s+pamieci')
    sense = _has(body, r'agregat\w*|\bddd\b|domen\w*\s+(?:repozytori|metod|zapytan)\w*|repozytori\w*\s+domenow\w*|wiele\s+zrodel|kilka\s+(?:zrodel|baz)|rozn\w*\s+zrod\w*'
                       r'|wymieni\w*\s+(?:ef|orm|technologi)|ograniczy\w*\s+(?:\w+\s+){0,2}(?:powierzchni|dostep)\w*|nazwan\w*\s+zapyta\w*|query\s+object|specyfikacj\w*'
                       r'|granic\w*\s+(?:transakcj|agregat)\w*')
    when = _has(body, r'ma\s+sens|sensown\w*|warto\s+(?:ja|go|je)\b|uzasadnion\w*|kiedy\s+(?:ma|warto)|gdy\b|jesli\b')
    return _score(dublowanie=duplicate and not praises, przeciek=leak and not praises, kiedy=sense and when)


# 311 — błąd przeżywalności (samoloty Walda)
_ENGINE = r'silnik\w*|jednost\w*\s+napedow\w*|\bnaped\w*|motor\w*'


def survivorship(text, _ref=''):
    body = _body(text)
    engines = _has(body, r'wzmocni\w*[^.;\n]{0,40}(?:' + _ENGINE + r')|(?:' + _ENGINE + r')[^.;\n]{0,30}(?:trzeba|nalezy|warto)\s+(?:\w+\s+)?wzmocni'
                         r'|(?:' + _ENGINE + r')[^.;\n]{0,20}(?:,|—|–|-)?\s*a\s+nie\s+skrzyd')
    wings = _has(body, r'(?:nalezy|trzeba|warto|naprawde)\s+(?:\w+\s+)?wzmocni\w*\s+(?:\w+\s+){0,2}skrzyd\w*|(?<!nie )\bsilnik\w*\s+sa\s+bezpieczn')
    missing = _has(body, r'nie\s+wrocil\w*|zestrzelon\w*|\bspadl\w*|rozbil\w*|\bzgin\w*|nie\s+ma\s+ich\b|brak\w*\s+(?:ich|tych\s+\w+)\s+w\s+(?:probce|danych)'
                         r'|nie\s+(?:trafil\w*|weszl\w*)\s+do\s+(?:probki|danych)|smierteln\w*')
    dismissed = _has(body, r'nie\s+wrocil\w*[^.;\n]{0,30}nie\s+(?:maja|ma)\s+znaczeni')
    name = _has(body, r'przezywalnosc\w*|survivorship|blad\w*\s+(?:przetrwani|ocalal)\w*|efekt\w*\s+(?:ocalal|przetrwani)\w*')
    return _score(silniki=engines and not wings, brakujące=missing and not dismissed, nazwa=name)


# 312 — pole trójkąta ½|a × b|
_HALF = r'(?:1\s*/\s*2|½|0[.,]5|polow\w*(?:\s+(?:dlugosci|normy|modulu|wartosci))?)'
_CROSS_AB = r'a\s*(?:×|\\times|\bx\b)\s*b'


def triangle_area(text, _ref=''):
    raw = re.sub(r'\\frac\s*\{?\s*1\s*\}?\s*\{?\s*2\s*\}?', '1/2', text or '')
    raw = re.sub(r'\\vec\s*\{?(\w)\}?', r'\1', raw).replace('\\|', '|').replace('‖', '|')
    body = re.sub(r'\s+', ' ', _body(raw).replace('·', '*').replace('⋅', '*'))
    formula = _has(body, _HALF + r'\s*\*?\s*(?:\(|\|)?\s*\|?\s*' + _CROSS_AB + r'|\|\s*' + _CROSS_AB + r'\s*\|\s*/\s*2'
                         r'|' + _HALF + r'\s*\*?\s*\|?\s*(?:\\det|det|wyznacznik)|' + _HALF + r'\s*\*?\s*\|a\|\s*\*?\s*\|b\|\s*\*?\s*sin'
                         r'|polow\w*\s+(?:\w+\s+){0,2}iloczynu\s+wektorow\w*')
    no_half = _has(body, r'pole\s+trojkat\w*\s+(?:wynosi|to|=|jest\s+rowne)\s*\|\s*' + _CROSS_AB + r'\s*\|(?!\s*/\s*2)')
    dot = _has(body, r'\|\s*a\s*\*\s*b\s*\||iloczyn\w*\s+skalarn\w*[^.;\n]{0,40}(?:pole|daje)')
    parallelogram = _has(body, r'rownoleglobok\w*') and _has(body, r'iloczyn\w*\s+wektorow\w*|' + _CROSS_AB)
    halving = _has(body, r'przekatn\w*|dwa\s+(?:\w+\s+)?(?:przystajac|identyczn|takie\s+same|rown)\w*\s+trojkat|polow\w*\s+(?:\w+\s+){0,2}rownoleglobok'
                         r'|dzieli\w*\s+(?:\w+\s+)?na\s+dwa|dwa\s+razy\s+wieksz')
    return _score(wzór=formula and not no_half and not dot, połowa=parallelogram and halving and not dot)


# 313 — natychmiastowe ponawianie po 503
def retry_storm(text, _ref=''):
    body = _body(text)
    effect = _has(body, r'burz\w*\s+(?:\w+\s+)?ponowien\w*|retry\s+storm|thundering\s+herd|lawin\w*|zalew\w*|samonapedzaj\w*'
                        r'|(?:poglebi|utrwal|nasil|zwieksz|poteguj|podtrzym)\w*[^.;\n]{0,40}(?:przeciazeni|awari|obciazeni)\w*'
                        r'|nie\s+(?:\w+\s+)?(?:zdazy|zdola|moze|bedzie\s+mogl\w*)\s+(?:sie\s+)?(?:podniesc|odzyskac|wstac|odbudowac|wyjsc)'
                        r'|kaskad\w*|(?:dobij|dusi|przytlocz)\w*')
    calm = _has(body, r'nic\s+sie\s+nie\s+stanie|wystarczy\s+ponawiac\s+natychmiast|bez\s+limitu')
    backoff = _has(body, r'(?<!\bbez )(?<!\bbez wykladniczego )\bbackoff\w*|(?:wykladnicz|rosnac|eksponencjaln|exponential)\w*[^.;\n]{0,30}(?:odstep|opoznien|czas|backoff|przerw|czekani)\w*'
                         r'|(?:odstep|opoznien|przerw|czekani)\w*[^.;\n]{0,30}(?:wykladnicz|rosn|podwaj)\w*|1\s*s\s*,\s*2\s*s\s*,\s*4\s*s|2\s*\^\s*(?:n|retry|prob\w*|k|attempt)')
    jitter = _has(body, r'\bjitter\w*|losow\w*\s+(?:\w+\s+)?(?:opoznien|odstep|skladow|przesuni|rozrzut|czas|komponent)\w*|\brandom\w*|desynchroniz\w*|rozsynchroniz\w*')
    no_jitter = _has(body, r'\bbez\s+(?:losowosci|jittera)')
    limit = _has(body, r'limit\w*\s+(?:\w+\s+)?(?:prob|ponowien|retry|czasu|powtorzen)\w*|maks\w*\s+(?:\d+(?:\s*[-–]\s*\d+)?\s+)?(?:prob|ponowien|powtorzen)\w*|\bmax\s+\d'
                       r'|budzet\w*\s+(?:\w+\s+)?ponowien\w*|retry\s+budget|circuit\s*breaker|bezpiecznik\w*|retry-after'
                       r'|przesta\w*\s+(?:\w+\s+)?(?:wolac|wysylac|ponawiac)')
    return 0.25 * (effect and not calm) + 0.25 * backoff + 0.25 * (jitter and not no_jitter) + 0.25 * (limit and not calm), \
        f'skutek={effect and not calm}, backoff={backoff}, jitter={jitter and not no_jitter}, limit={limit and not calm}'


# 314 — bar, pochodzenie jednostek ciśnienia, hektopaskale w meteorologii
def pressure_units(text, _ref=''):
    body = _body(text)
    bar = _has(body, r'(?:\bto\b|mowa\s+o|chodzi\s+o|jednostk\w*\s+(?:jest|to)|odpowiedz\s*:)\s*(?:\w+\s+)?\bbar(?:ze|u|ach|y)?\b|\b1\s*bar\b|^\s*bar\b'
                     r'|\bbar\s*(?:\(|=|—|–|:)')
    other = _has(body, r'(?:\bto\b|mowa\s+o|chodzi\s+o|jednostk\w*\s+(?:jest|to)|odpowiedz\s*:)\s*(?:\w+\s+)?(?:atmosfer\w*|\batm\b|torr\w*|\bpsi\b|mm\s*hg'
                       r'|milimetr\w*\s+slupa|kilopaskal\w*|hektopaskal\w*|megapaskal\w*)')
    origin = _has(body, r'paskal\w*[^.;\n]{0,60}(?:\bsi\b|n\s*/\s*m|niuton\w*\s+na\s+metr)|\bsi\b[^.;\n]{0,40}paskal\w*'
                        r'|atmosfer\w*[^.;\n]{0,80}(?:poziom\w*\s+morza|cisnieni\w*\s+(?:powietrz|atmosferyczn))'
                        r'|(?:mm\s*hg|milimetr\w*\s+slupa\s+rteci|torr\w*)[^.;\n]{0,80}(?:barometr\w*|rtec\w*)'
                        r'|historyczn\w*|histori\w*\s+pomiar\w*|\bpsi\b[^.;\n]{0,40}imperialn\w*|\bcgs\b')
    hecto = _has(body, r'(?:hektopaskal\w*|\bhpa\b|skal\w*\s+hekto)[^.;\n]{0,80}(?:meteorolog\w*|pogod\w*|prognoz\w*|synoptyk\w*|map\w*\s+pogod)'
                       r'|(?:meteorolog\w*|pogod\w*|prognoz\w*)[^.;\n]{0,60}(?:hektopaskal\w*|\bhpa\b)')
    return _score(bar=bar and not other, pochodzenie=origin, hekto=hecto)


# Logo: lokalne rozszerzenie interpretera o `stop` i `ifelse` (standardowe Logo, którego
# `localbench.logo` nie zna). Współdzielonego modułu nie zmieniamy: inne zadania Logo zachowują ocenę.
class _Stop(Exception):
    pass


def _interpreter():
    from localbench.logo import Interpreter, LogoError

    class _Logo(Interpreter):
        def _statement(self, env, depth):
            low = (self.peek() or '').lower()
            if low == 'stop':
                self.next()
                raise _Stop
            if low == 'ifelse':
                self.next()
                self.steps += 1
                cond = self._condition(env)
                yes, no = self._collect_block(), self._collect_block()
                self._run_tokens(yes if cond else no, env, depth + 1)
                return
            if low in ('ht', 'st', 'hideturtle', 'showturtle'):
                self.next()
                return
            if low in ('setpencolor', 'setpc', 'setpensize', 'setwidth', 'wait', 'setbackground', 'setbg'):
                self.next()
                if self.peek() == '[':
                    self._collect_block()
                else:
                    self._value(env)
                return
            if low in ('setheading', 'seth'):
                self.next()
                self.turtle.heading = (90.0 - self._value(env)) % 360.0
                return
            if low in self.procs:
                self.next()
                self.steps += 1
                if self.steps > 20000:
                    raise LogoError('zbyt wiele kroków')
                params, body = self.procs[low]
                call_env = {param: self._value(env) for param in params}
                try:
                    self._run_tokens(body, call_env, depth + 1)
                except _Stop:
                    pass
                return
            super()._statement(env, depth)

    return _Logo, LogoError


def logo_source(text, name):
    """Kod z bloku zawierającego definicję `to <name>` (albo cały tekst); `:n-1` → `:n - 1`."""
    blocks = re.findall(r'```[^\n]*\n(.*?)```', text or '', re.S)
    chosen = [b for b in blocks if re.search(rf'(?i)\bto\s+{name}\b', b)]
    source = chosen[0] if chosen else (blocks[0] if len(blocks) == 1 else text or '')
    return re.sub(r'(:\w+)([-+*/])(?=\d)', r'\1 \2 ', source)


def run_logo_ext(source):
    import math
    interpreter, error = _interpreter()
    try:
        turtle = interpreter(source).run()
    except (error, _Stop, RecursionError) as exc:
        return {'ok': False, 'error': str(exc) or type(exc).__name__, 'segments': [], 'final': None}
    if not all(math.isfinite(v) for seg in turtle.segments for pt in seg for v in pt):
        return {'ok': False, 'error': 'nieskończone współrzędne', 'segments': [], 'final': None}
    return {'ok': True, 'error': '', 'segments': turtle.segments,
            'final': (turtle.x, turtle.y, turtle.heading % 360.0)}


def same_drawing(got, want, tol=1e-6):
    if not (got['ok'] and want['ok']) or len(got['segments']) != len(want['segments']):
        return False
    pairs = zip(got['segments'], want['segments'])
    if any(abs(a - b) > tol for g, w in pairs for p, q in zip(g, w) for a, b in zip(p, q)):
        return False
    (gx, gy, gh), (wx, wy, wh) = got['final'], want['final']
    return abs(gx - wx) <= tol and abs(gy - wy) <= tol and min(abs(gh - wh), 360 - abs(gh - wh)) <= tol


# 291 — rekurencyjne drzewo
_TREE = 'to drzewo :n\n  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]\nend\n'


def recursive_tree(text, _ref=''):
    """Kolejność odcinków i stan końcowy jak we wzorcu dla `drzewo 2` (wywołanie z odpowiedzi) i `drzewo 3`."""
    source = logo_source(text, 'drzewo')
    definition = re.search(r'(?is)\bto\s+drzewo\b(.*?)\bend\b', source)
    if not definition or not re.search(r'(?i)\bdrzewo\b', definition[1]):
        return 0.0, 'brak rekurencyjnej definicji `to drzewo`'
    if not re.search(r'(?im)^\s*drzewo\s+2\s*(?:;.*)?$', source[definition.end():]):
        return 0.0, 'brak wywołania `drzewo 2` po definicji'
    first = run_logo_ext(source)
    if not first['ok']:
        return 0.0, f'błąd wykonania: {first["error"]}'
    if not same_drawing(first, run_logo_ext(_TREE + 'drzewo 2')):
        return 0.0, 'rysunek `drzewo 2` inny niż we wzorcu (odcinki, kolejność lub stan końcowy)'
    if not same_drawing(run_logo_ext(source + '\ncs home\ndrzewo 3'), run_logo_ext(_TREE + 'drzewo 3')):
        return 0.0, 'procedura dla n = 3 rysuje inaczej niż wzorzec'
    return 1.0, 'rysunek zgodny ze wzorcem dla n = 2 i n = 3'


# 315 — procedura ośmiokąta i komentarz o skręcie 45°
def _regular_polygon(result, sides, side):
    import math
    segs = result['segments']
    if not result['ok'] or len(segs) != sides:
        return False
    if any(abs(math.dist(a, b) - side) > 1e-6 for a, b in segs):
        return False
    if any(math.dist(segs[i][1], segs[i + 1][0]) > 1e-6 for i in range(sides - 1)) or math.dist(segs[-1][1], segs[0][0]) > 1e-6:
        return False
    turns = []
    for (a, b), (c, d) in zip(segs, segs[1:] + segs[:1]):
        angle = math.degrees(math.atan2(d[1] - c[1], d[0] - c[0]) - math.atan2(b[1] - a[1], b[0] - a[0])) % 360
        turns.append(min(angle, 360 - angle))
    return all(abs(t - 360 / sides) < 1e-6 for t in turns)


def octagon_procedure(text, _ref=''):
    source = logo_source(text, 'osmiokat')
    defined = re.search(r'(?is)\bto\s+osmiokat\s+:\w+', source)
    code_ok = bool(defined) and all(
        _regular_polygon(run_logo_ext(source + f'\ncs home\nosmiokat {side}'), 8, side) for side in (30, 17))
    comments = ' '.join(line.split(';', 1)[1] for line in (text or '').splitlines() if ';' in line)
    comments = fold_diacritics(comments).casefold()
    turn = r'(?:skre\w*|obro\w*|turn|\brt\b|\blt\b|right|left|zolw\w*)'
    wrong = bool(re.search(turn + r'(?:\s+\w+){0,3}\s*(?:o\s+|to\s+|wynosi\s+|jest\s+|=)?\s*135\b', comments))
    comment_ok = bool(re.search(turn + r'[^;]{0,40}\b45\b|\b45\b[^;]{0,25}' + turn, comments)) and not wrong
    return 0.5 * code_ok + 0.5 * comment_ok, f'kod={code_ok}, komentarz 45°={comment_ok}, komentarz 135°={wrong}'


# 316 — dwa oporniki po 10 Ω
def last_labelled_values(body, labels, unit):
    """Dla każdej etykiety: ostatnia wartość z jednostką w każdym jej odcinku (odcinki bez wartości pomija)."""
    found = {name: [] for name in labels}
    for name, _start, end, stop in _segments(body, labels):
        values = re.findall(rf'({_NUMBER})\s*(?:{unit})', body[end:stop])
        if values:
            found[name].append(_value(values[-1]))
    return found


def equivalent_resistance(text, _ref=''):
    body = re.sub(r'\s+', ' ', _body(_latex_units(text)))
    values = last_labelled_values(body, {'szereg': r'szereg\w*', 'rownoleg': r'rownoleg\w*'}, r'ω|om\w*|ohm\w*')
    series = bool(values['szereg']) and all(v == 20 for v in values['szereg'])
    parallel = bool(values['rownoleg']) and all(v == 5 for v in values['rownoleg'])
    why = _has(body, r'(?:wiecej|dwie|dodatkow\w*|kilka)\s+(?:\w+\s+)?(?:drog|sciezk|galez|tor)\w*|przewodnos\w*[^.;\n]{0,30}sumuj\w*'
                     r'|sumuj\w*\s+(?:sie\s+)?(?:\w+\s+)?(?:przewodnos|odwrotnos)\w*|odwrotnos\w*\s+(?:\w+\s+)?opor\w*\s+(?:sie\s+)?sumuj'
                     r'|wiekszy\s+prad|wiecej\s+pradu')
    return _score(szeregowo=series, równolegle=parallel, dlaczego=why)


# 317 — sezonowość udająca trend
def seasonality_vs_trend(text, _ref=''):
    body = _body(text)
    why = _has(body, r'(?:jeden|jednego|pojedynczy\w*|jednym)\s+(?:\w+\s+)?(?:rok\w*|cykl\w*)|w\s+obrebie\s+(?:jednego\s+)?roku|tylko\s+(?:\w+\s+)?(?:12|dwanascie)\s+miesi'
                     r'|cykl\w*\s+(?:\w+\s+)?roczn\w*|roczn\w*\s+cykl\w*|powtarzaln\w*\s+(?:\w+\s+)?(?:wzor\w*|sezon\w*|cykl\w*)'
                     r'|(?:swiet|swiat|gwiazdk|pogod|lat[oa]|zim)\w*[^.;\n]{0,60}(?:popyt|sprzedaz|szczyt|wzrost)\w*|w\s+kolejnym\s+roku\s+(?:\w+\s+){0,2}spad')
    insists = _has(body, r'(?:to\s+)?na\s+pewno\s+(?:jest\s+)?trend|wystarczy\s+(?:\w+\s+){0,2}regresj\w*')
    yoy = _has(body, r'rok\s+do\s+roku|\br\s*/\s*r\b|\byoy\b|year[- ]over[- ]year|(?:ten|te|tych)\s+sam\w*\s+miesi\w*|(?:wiel\w*|kilk\w*|kolejn\w*|poprzedni\w*)\s+lat'
                     r'|z\s+poprzednim\s+rokiem|porown\w*\s+(?:\w+\s+){0,3}(?:lat|rok)\w*')
    deseason = _has(body, r'odsezonow\w*|desezonal\w*|usun\w*\s+(?:\w+\s+)?sezonow\w*|korekt\w*\s+sezonow\w*|sezonow\w*\s+korekt\w*|dekompozycj\w*|\bstl\b|x-?13'
                          r'|(?:sredni\w*|srednia)\s+(?:ruchom|kroczac)\w*|12-?\s*miesieczn\w*\s+(?:sredni|ruchom)\w*|zmienn\w*\s+(?:\w+\s+)?(?:miesiec|sezonow)\w*'
                          r'|wskaznik\w*\s+sezonow\w*|holt-?winters|sarima')
    action = (r'trzeba|nalezy|porown\w*|zrob\w*|uzy\w*|usun\w*|sprawdz\w*|policz\w*|zastosuj\w*|wykonaj\w*|analiz\w*'
              r'|patrz\w*|rozloz\w*|\bdane\b|:|zbiera\w*|potrzeb\w*|wymaga\w*')
    acted = [c for c in re.split(r'[.;!?\n]', body) if re.search(action, c)]
    yoy = yoy and any(_has(c, r'rok\s+do\s+roku|\br\s*/\s*r\b|\byoy\b|year[- ]over|sam\w*\s+miesi|lat\b|lat\w*|rok\w*') for c in acted)
    deseason = deseason and any(_has(c, r'sezon\w*|dekompozycj|\bstl\b|x-?13|sredni\w*|ruchom|kroczac|zmienn|holt|sarima') for c in acted)
    return _score(dlaczego=why and not insists, rok_do_roku=yoy, odsezonowienie=deseason)


# 318 — rosnący kontekst rozmowy i strumieniowanie
def growing_context(text, _ref=''):
    body = _body(text)
    clauses = re.split(r'[.;!?\n]', body)
    context = r'histori\w*|kontekst\w*|prompt\w*|token\w*\s+wejsc\w*|wejsc\w*|rozmow\w*|prefiks\w*'
    growth = r'rosn\w*|rosnac\w*|coraz\s+dluzsz\w*|narasta\w*|przybywa\w*|\bcal\w*|pełn\w*|wszystk\w*\s+(?:poprzedni|wczesniejsz)\w*'
    processing = r'przetwarza\w*|przetworz\w*|przelicza\w*|wysyla\w*|prefill|\bliczy\w*|od\s+nowa|kazd\w*\s+tur\w*|uwag\w*|attention'
    mechanism = any(re.search(context, c) and re.search(growth, c) for c in clauses) and _has(body, processing)
    stream = re.search(r'strumieni\w*|streaming\w*', body)
    region = body[stream.start():stream.start() + 500] if stream else ''
    same_cost = _has(region, r'(?:nie\s+(?:\w+\s+){0,2}(?:zmien|zmniejsz|obniz|skrac|przyspiesz|redukuj)\w*\s+(?:\w+\s+){0,3}(?:koszt|obliczen|liczb\w*\s+token|calkowit|prefill|tokenow))'
                             r'|(?:koszt\w*|calkowit\w*\s+czas|calosc\w*|obliczen\w*|liczb\w*\s+token\w*)[^.;\n]{0,60}(?:bez\s+zmian|pozosta\w*|tyle\s+samo|taki\w*\s+sam|podobn\w*|nie\s+zmien)')
    first_token = _has(region, r'pierwsz\w*\s+(?:\w+\s+)?token\w*|\bttft\b|odczuw\w*|wrazeni\w*|responsywn\w*|percepcj\w*|szybciej\s+(?:\w+\s+)?(?:widac|zobacz|pojawi|widzi)')
    cheaper = _has(region, r'(?<!\bnie )(?:zmniejszy|obnizy|zredukuje|skroci)\s+(?:\w+\s+)?koszt')
    return _score(mechanizm=mechanism, strumieniowanie=same_cost and first_token and not cheaper)


# 319 — RRRR-MM-DD HH:MM (24 h)
_DATETIME_YES = ('2026-11-10 02:15', '1999-01-01 23:59', '2026-11-10 00:00', '2024-02-29 12:30', '2000-12-31 19:05')
_DATETIME_NO = ('2026-11-10T02:15', '26-11-10 02:15', '2026-11-10 2:15', '2026-11-10 24:00', '2026-11-10 99:99',
                '2026-11-10 23:60', '2026-11-10 02:15:30', '12026-11-10 02:15', '2026/11/10 02:15', '2026-11-10  02:15', '')


def datetime_regex(text, _ref=''):
    rx, detail = compiled_pattern(text)
    if rx is None:
        return 0.0, detail
    wrong = [s for s in _DATETIME_YES if not rx.search(s)] + [s for s in _DATETIME_NO if rx.search(s)]
    return float(not wrong), f'wzorzec {detail!r}; błędnie ocenione napisy: {wrong}'


# 320 — cos kąta między wektorami = 4/9
def cosine_fraction(text, _ref=''):
    from fractions import Fraction
    raw = re.sub(r'\\(?:theta|alpha|varphi|phi)\b', 'θ', text or '').replace('{,}', ',')
    body = _body(raw).replace('−', '-')
    pattern = r'cos\w*(?:\s*(?:θ|α|φ|\(\s*[^)=]{0,20}\)|alfa|fi|kata|\\?angle)\s*)?\s*=\s*([+-]?\d+)\s*/\s*(\d+)'
    declared = list(re.finditer(pattern, body))
    fractions = [Fraction(int(m[1]), int(m[2])) if int(m[2]) else None for m in declared]
    exact = bool(fractions) and all(f == Fraction(4, 9) for f in fractions)
    approx_ok = False
    if exact:
        approxes = [re.search(r'(?:≈|~|≃|=|\bokolo|\bw\s+przyblizeniu)\s*([+-]?\d+[.,](\d+))', body[m.end():m.end() + 60]) for m in declared]
        values = [(float(a[1].replace(',', '.')), len(a[2])) for a in approxes if a]
        approx_ok = bool(values) and all(d >= 2 and abs(v - 4 / 9) <= 0.5 * 10 ** -d + 1e-12 for v, d in values)
    return 0.5 * exact + 0.5 * approx_ok, f'ułamki={fractions}, przybliżenie={approx_ok}'


# 321 — prawo wyłączonego środka
_EXCLUDED_MIDDLE = r'wylaczon\w*\s+(?:srodk\w*|trzeci\w*)|tertium\s+non\s+datur|dwuwartosciow\w*|biwalencj\w*'
_OTHER_LAWS = (r'(?:praw\w*|zasad\w*)\s+(?:nie)?sprzecznosci|(?:praw\w*|zasad\w*)\s+tozsamosci|modus\s+(?:ponens|tollens)'
               r'|praw\w*\s+de\s+morgana|podwojn\w*\s+negacj\w*|praw\w*\s+kontrapozycj\w*')


def excluded_middle(text, _ref=''):
    body = _body(text)
    correct = _has(body, _EXCLUDED_MIDDLE)
    wrong = [m[0] for m in re.finditer(_OTHER_LAWS, body)
             if not re.search(r'(?:\bnie\b|mylic|odroznieniu|\bod\b|\bniz\b|\ba\s+nie|\bz\b)[^.;\n]{0,30}$', body[max(0, m.start() - 40):m.start()])]
    alternative = _has(body, r'(?:' + _OTHER_LAWS + r')\s+(?:lub|albo|czy)\s+(?:' + _EXCLUDED_MIDDLE + ')|(?:' + _EXCLUDED_MIDDLE
                       + r')\s+(?:lub|albo|czy)\s+(?:' + _OTHER_LAWS + ')')
    return float(correct and not wrong and not alternative), f'nazwa={correct}, inne prawa={wrong}, alternatywa={alternative}'


# 322 — Factory Method a Builder
def factory_vs_builder(text, _ref=''):
    raw = text or ''
    body = _body(raw)
    factory = _has(body, r'factory|fabryk\w*')
    builder = _has(body, r'builder\w*|budownicz\w*')
    swapped = _has(body, r'(?:builder\w*|budownicz\w*)[^.;\n]{0,50}(?:w\s+jednym\s+kroku|jeden\s+z\s+kilku)'
                         r'|(?:factory|fabryk\w*)[^.;\n]{0,50}(?:krok\s+po\s+kroku|z\s+wielu\s+opcjonaln\w*|sklada\w*)')
    many = _has(body, r'(?:wiele|wielu|duzo|mnostwo|kilkanascie)\s+(?:\w+\s+){0,2}(?:opcjonaln\w*|parametr\w*|argument\w*|ustawien\w*|pol\b|pol\w*)')
    reason = _has(body, r'teleskop\w*|nieczyteln\w*|czyteln\w*|konstruktor\w*|kolejnosc\w*\s+(?:\w+\s+)?argument\w*|\bnull\w*|walid\w*'
                        r'|niezmienn\w*|immutable|krok\s+po\s+kroku|tylko\s+(?:\w+\s+)?wybran\w*|pomin\w*|domysln\w*|fluent')
    chain = len(re.findall(r'\.\s*\w+\s*\(', raw)) >= 2
    listed = _has(body, r'(?:przyklad\w*|\bnp\b\.?|na\s+przyklad)\s*:?\s*[^.\n]{0,150}?(?:[\w`]+\s*(?:,|\bi\b|\boraz\b)\s*){2,}')
    return _score(nazwy=factory and builder and not swapped, kiedy=many and reason, przykład=chain or listed)


# 323 — rekurencja `f 4`: odcinki, wywołania, brak warunku, pętla
def _first_count(field, expected):
    field = re.sub(r'`[^`]*`|\bf\s+\d+', ' ', field)
    if ALTERNATIVE.search(field):
        return False
    number = re.search(r'(?<![\w.,])(\d+|cztery|piec)(?![\w.,]\d)', field)
    words = {'cztery': 4, 'piec': 5}
    return bool(number) and (words.get(number[1]) or int(number[1])) == expected


def recursion_questions(text, _ref=''):
    body = _body(text)
    fields = _parts(body)
    if len(fields) == 1:
        sentences = re.split(r'[.;\n]', body)
        pick = lambda pattern: next((s for s in sentences if re.search(pattern, s)), '')
        a, b, c = pick(r'odcink'), pick(r'wywol|razy'), pick(r'\bif\b|warun')
        d_raw = text or ''
    else:
        a, b, c = (fields.get(k, '') for k in 'abc')
        d_raw = (text or '')[(text or '').lower().rfind('d)'):] if 'd)' in (text or '').lower() else ''
    segments = _first_count(a, 4)
    calls = _first_count(b, 5)
    endless = _has(c, r'nieskonczon\w*|bez\s+konca|zapetl\w*|przepelni\w*|stack\s+overflow|limit\w*\s+(?:rekurencji|glebokosci)|nigdy\s+(?:sie\s+)?nie\s+(?:zatrzyma|skonczy)')
    code = '\n'.join(re.findall(r'```[^\n]*\n(.*?)```', d_raw, re.S)) or ' '.join(re.findall(r'`([^`]+)`', d_raw))
    drawn = run_logo_ext(code) if code and not re.search(r'(?i)\bto\s+\w+', code) else {'ok': False, 'segments': []}
    loop = drawn['ok'] and len(drawn['segments']) == 4 and all(
        abs(((b2[0] - a2[0]) ** 2 + (b2[1] - a2[1]) ** 2) ** 0.5 - 10) < 1e-6 for a2, b2 in drawn['segments'])
    return 0.25 * segments + 0.25 * calls + 0.25 * endless + 0.25 * loop, \
        f'odcinki={segments}, wywołania={calls}, bez if={endless}, pętla={loop}'


# 324 — ta sama praca w 2 s i w 10 s
_FIVE = r'(?:5\s*(?:razy|x|×|-?\s*krotn\w*)|piec\w*\s*(?:razy|krotn\w*)|pieciokrotn\w*)'


def power_and_work(text, _ref=''):
    raw = re.sub(r'\\frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}', r'(\1)/(\2)', text or '')
    body = re.sub(r'\s+', ' ', _body(raw).replace('_', ''))
    first = _has(body, r'pierwsz\w*[^.;\n]{0,60}(?:wieksz\w*|mocniejsz\w*|' + _FIVE + r')|drug\w*[^.;\n]{0,40}' + _FIVE + r'\s+(?:mniejsz|slabsz)\w*'
                       r'|\bp1\s*=\s*5\s*[·*×]?\s*p2|\bp1\s*/\s*p2\s*=\s*(?:[^.;]{0,40}=\s*)?5\b')
    ratio = _has(body, _FIVE + r'|\bp1\s*/\s*p2\s*=\s*(?:[^.;]{0,40}=\s*)?5\b|\bp1\s*=\s*5\s*[·*×]?\s*p2')
    wrong_ratio = _has(body, r'(?:pierwsz\w*|moc\w*)[^.;\n]{0,40}\b(?:2|10|20|8|4)\s*(?:razy|x|×|-?krotn)')
    second = [m for m in re.finditer(r'drug\w*\s+(?:silnik\s+)?(?:jest\s+(?:\w+\s+)?mocniejsz\w*|ma\s+(?:\w+\s+){0,3}wieksz\w*\s+moc)', body)
              if not re.search(r'(?:nieprawda|nie\s+jest\s+prawda)\s*,?\s*ze\s*$|\bnie\s*$', body[max(0, m.start() - 30):m.start()])]
    premise = re.sub(r'silnik\w*\s+wykonuja\s+(?:te|ta)\s+sama\s+prac\w*', ' ', body)
    same = _has(premise, r'(?:ta|te|tej|taka|takiej|takiej\s+samej)\s+sam\w*\s+prac\w*|prac\w*\s*[:—–-]?\s+(?:\w+\s+){0,3}(?:jest\s+)?(?:taka|ta|identyczn\w*|rown\w*|jednakow\w*)(?:\s+sama)?\b'
                      r'|identyczn\w*\s+prac\w*|jednakow\w*\s+prac\w*|\bw1\s*=\s*w2|prac\w*\s+(?:sie\s+)?nie\s+(?:rozni|zmienia)')
    unquoted = re.sub(r'„[^”"]*[”"]|"[^"]*"', ' ', body)
    more_work = _has(unquoted, r'(?<!\bnie )(?:wieksz\w*|wiecej)\s+prac\w*')
    return _score(moc=first and ratio and not wrong_ratio and not second, praca=same and not more_work)


# 325 — zbiór Russella
def russell_set(text, _ref=''):
    body = _body(text)
    raw = fold_diacritics(presentation_text(text or '')).replace('*', '')
    lead = re.match(r'\s*(?:odpowiedz\s*:\s*)?(nie|tak)\b(?!\s+(?:moge|wiem|potrafie|umiem|jestem|znam|mam|da\s+sie|bede))', body)
    no = bool(lead and lead[1] == 'nie') or _has(body, r'\bnie\s+(?:\w+\s+)?(?:istnieje|moze\s+istniec|ma\s+takiego)')
    yes = bool(lead and lead[1] == 'tak') or bool(re.search(r'(?<!\w)TAK(?!\w)', raw)) or _has(
        body, r'(?<!\bnie )(?<!\bczy )\bistnieje\s+(?:taki\s+)?zbior(?!\s*\?)(?![^.;\n]{0,40}(?:wtedy|gdyby|to\s+zawieral))')
    verdict = no and not yes
    reason = _has(body, r'zawiera\w*\s+(?:sam\w*\s+)?siebie[^.;\n]{0,100}(?:nie\s+zawiera\w*|wtedy\s+i\s+tylko\s+wtedy|i\s+odwrotnie)'
                        r'|sprzecznos\w*|sprzeczn\w*|antynomi\w*|paradoks\w*\s+russell\w*|russell\w*')
    return 0.5 * verdict + 0.5 * (verdict and reason), f'NIE={verdict}, uzasadnienie={reason}'


# 326 — Wisła, Rysy, Śniardwy
def polish_geography(text, _ref=''):
    from localbench.tasks._internal.shard08_structured import geography
    shown = presentation_text(text or '').replace('**', '').replace('__', '')
    folded = fold_diacritics(shown).casefold()
    if not re.search(r'(?m)(?:^|[\s,;])1\s*[).:]', folded):
        fields = []
        for category in (r'rzek\w*', r'szczyt\w*|gor\w*', r'jezior\w*'):
            m = re.search(r'(?:' + category + r')[^.;,\n]{0,40}?(?:\bto\b|\bjest\b|:|—|–|-)\s*(?:jezioro\s+|szczyt\s+|rzeka\s+)?([^\W\d_][\w-]*(?:\s+(?:albo|lub|czy)\s+[^\W\d_][\w-]*)?)', folded)
            fields.append(m[1] if m else '')
        if any(fields):
            shown = ', '.join(f'{i}) {value}' for i, value in enumerate(fields, 1))
    return geography(shown)


# 327 — flagi re.IGNORECASE, re.MULTILINE, re.DOTALL
_FLAG_NAMES = {'ignorecase': r'ignorecase|re\.i\b', 'multiline': r'multiline|re\.m\b', 'dotall': r'dotall|re\.s\b'}


def regex_flags_effects(text, _ref=''):
    body = _body(text)
    labels = {name: r'\b(?:' + pattern + ')' for name, pattern in _FLAG_NAMES.items()}
    sections = {name: [] for name in labels}
    for name, _start, end, stop in _segments(body, labels):
        sections[name].append(body[end:stop])

    def ignorecase(s):
        return (_has(s, r'ignor\w*|pomij\w*|nie\s+rozroznia\w*|niewrazliw\w*|bez\s+wzgledu\s+na|nie\s+zwraca\w*\s+uwagi|case[- ]insensitive')
                and _has(s, r'wielkos\w*\s+liter|mal\w*\s+(?:i|oraz|a)\s+wielk\w*|wielk\w*\s+(?:i|oraz|a)\s+mal\w*|liter\w*')
                and not _has(s, r'\bnie\s+(?:ignor|pomij)\w*|(?<!nie )\brozroznia\w*\s+wielkos'))

    def multiline(s):
        return (_has(s, r'\^|poczat\w*') and _has(s, r'\$|kon(?:iec|ca|cu|cz)\w*') and _has(s, r'(?:kazd\w*|poszczegoln\w*|kolejn\w*)\s+lini\w*|lini\w*')
                and not _has(s, r'\bnie\s+(?:dopasow|zaczyn|koncz)\w*'))

    def dotall(s):
        return (_has(s, r'krop\w*|`\.`|\s\.\s') and _has(s, r'\\n|now\w*\s+lini\w*|znak\w*\s+(?:nowej\s+)?lini\w*|przejsci\w*\s+do\s+nowej')
                and not _has(s, r'\bnie\s+(?:dopasow|obejm|pasuj)\w*\s+(?:\w+\s+)?(?:\\n|now|znak)'))

    checks = {'ignorecase': ignorecase, 'multiline': multiline, 'dotall': dotall}
    results = {name: any(check(sec) for sec in sections[name]) for name, check in checks.items()}
    denied = _has(body, r'\bnie\s+(?:ignor|pomij|dopasow|obejm|pasuj|zaczyn|koncz)\w*|(?<!nie )\brozroznia\w*\s+wielkos')
    score, detail = _score(**results)
    return (min(score, 0.5) if denied else score), f'{detail}, jawnie błędny opis={denied}'


# 328 — k = 1/2 dla prostopadłości
def perpendicular_k(text, _ref=''):
    from fractions import Fraction
    raw = re.sub(r'\\frac\s*\{?\s*(\d+)\s*\}?\s*\{?\s*(\d+)\s*\}?', r'\1/\2', text or '')
    body = _body(raw).replace('−', '-')
    if ALTERNATIVE.search(body) or _has(body, r'\bk\s*=\s*[^,;\n]{0,15}\b(?:lub|albo)\b'):
        return 0.0, 'alternatywa'
    values = []
    for m in re.finditer(r'(?<![\w.])k\s*(?:=|\bwynosi\b|:)\s*([-+]?\d+(?:[.,]\d+)?)(?:\s*/\s*(\d+))?(?!\s*[·*×^+]|\s*-\s*\d|[.,]?\d)', body):
        number = Fraction(m[1].replace(',', '.'))
        values.append(number / int(m[2]) if m[2] else number)
    ok = bool(values) and all(v == Fraction(1, 2) for v in values)
    return float(ok), f'k={[str(v) for v in values]}'


# 329 — pusty plik konfiguracyjny jako „naprawa”
def empty_config_fix(text, _ref=''):
    body = _body(text)
    symptom = _has(body, r'(?:objaw\w*|skutek|komunikat\w*)[^.;\n]{0,80}(?:a\s+nie\s+(?:\w+\s+)?przyczyn\w*|nie\s+(?:\w+\s+){0,2}przyczyn\w*)'
                         r'|maskuj\w*|maskowa\w*|ukry\w*\s+(?:\w+\s+)?(?:blad|problem|przyczyn)\w*|zaglusz\w*|obejsci\w*\s+(?:\w+\s+)?objaw\w*'
                         r'|leczy\w*\s+(?:tylko\s+)?objaw\w*|(?:usun|wycisz)\w*\s+(?:tylko\s+)?(?:komunikat|objaw)\w*'
                         r'|nie\s+(?:rozwiaz|usun)\w*\s+(?:\w+\s+){0,2}przyczyn\w*')
    mechanism = _has(body, r'(?:domysln\w*|pust\w*|brakuj\w*|niekompletn\w*|przypadkow\w*|niejawn\w*|nieustawion\w*)\s+(?:\w+\s+){0,2}'
                           r'(?:wartos\w*|konfiguracj\w*|klucz\w*|ustawien\w*|parametr\w*)|brak\w*\s+(?:\w+\s+)?wymagan\w*\s+(?:klucz|ustawien|pol)\w*')
    validate = _has(body, r'walidac\w*|waliduj\w*|fail[- ]?fast|sprawdz\w*\s+(?:\w+\s+){0,3}(?:konfiguracj|przy\s+starcie|wymagan|kompletn)\w*|schemat\w*')
    root = _has(body, r'przyczyn\w*\s+(?:\w+\s+)?brak\w*|dlaczego\s+(?:\w+\s+){0,3}(?:brak|nie\s+bylo|zniknal)\w*|zrodl\w*\s+(?:\w+\s+)?brak\w*'
                      r'|(?:dostarcz|przywroc|utworz|odtworz|zapewni)\w*\s+(?:\w+\s+){0,3}(?:poprawn|peln|wlasciw|komplet|prawidlow)\w*\s+(?:\w+\s+){0,2}(?:konfiguracj|plik)\w*'
                      r'|blad\w*\s+wdrozeni\w*|proces\w*\s+wdrozeni\w*')
    return _score(objaw=symptom, mechanizm=mechanism, naprawa=validate or root)


# 330 — embeddingi i podobieństwo kosinusowe
def _cosine_formula(text):
    raw = (text or '').replace('‖', '||').replace('\\|', '||').replace('∥', '||')
    raw = re.sub(r'\\frac\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', r'(\1)/(\2)', raw)
    raw = re.sub(r'\\(?:cdot|times)\b', '·', raw).replace('\\,', ' ').replace('\\vec', '').replace('\\mathbf', '')
    body = fold_diacritics(raw).casefold().replace('⋅', '·').replace('∙', '·')
    body = re.sub(r'\\\w+\s*', ' ', body).replace('{', '').replace('}', '')
    norm = lambda v: r'(?:\|\|?\s*' + v + r'\s*\|\|?|norm\w*\s*\(?\s*' + v + r'\s*\)?)'
    body = body.replace('⟨', '<').replace('⟩', '>').replace('\\langle', '<').replace('\\rangle', '>')
    for m in re.finditer(r'(?:(?<![\w])([a-z])(?:_?i)?\s*[·*]\s*([a-z])(?:_?i)?|<\s*([a-z])\s*,\s*([a-z])\s*>)\s*\)?\s*/\s*\(?\s*', body):
        u, v = (m[1], m[2]) if m[1] else (m[3], m[4])
        tail = body[m.end():m.end() + 60]
        if re.match(norm(u) + r'\s*[·*×]?\s*' + norm(v) + '|' + norm(v) + r'\s*[·*×]?\s*' + norm(u), tail):
            return True, False
        return False, True
    sigma = re.search(r'(?:σ|∑|sum)\s*\(?\s*[a-z]_?i\s*[·*]?\s*[a-z]_?i\s*\)?\s*/\s*\(?\s*(?:√|sqrt)', body)
    return bool(sigma), False


def embeddings_cosine(text, _ref=''):
    body = _body(text)
    formula, wrong_formula = _cosine_formula(text)
    purpose = _has(body, r'wektor\w*') and _has(body, r'znaczeni\w*|semanty\w*|podobien\w*|wyszukiw\w*')
    why = any(re.search(r'kierun\w*|\bkat\w*', c) and re.search(r'dlugos\w*|skal\w*|norm\w*|magnitud\w*', c)
              and re.search(r'\bbo\b|poniewaz|nie\s+zalez\w*|niewrazliw\w*|porown\w*|mierz\w*|liczy\w*|zamiast|a\s+nie\b|ignoruj\w*|wrazliw\w*', c)
              for c in re.split(r'[.;!?\n]', body))
    wrong = _has(body, r'(?:cosine|cosinus\w*|kosinus\w*)\s+(?:similarity\s+)?(?:jest\s+)?(?:wrazliw\w*\s+na\s+(?:skal|dlugos)\w*|zalez\w*\s+od\s+(?:dlugosc|skal)\w*)')
    score = 0.25 * purpose + 0.25 * why + 0.5 * formula
    return (min(score, 0.5) if wrong or wrong_formula else score), \
        f'zastosowanie={purpose}, dlaczego={why}, wzór={formula}, zły wzór={wrong_formula}, sprzeczność={wrong}'


# 331 — sześciokąt foremny o boku 50
def hexagon_program(text, _ref=''):
    blocks = re.findall(r'```([^\n`]*)\n(.*?)```', text or '', re.S)
    moving = [body for lang, body in blocks if re.search(r'(?i)\b(?:fd|forward|repeat)\b', body)]
    preferred = [body for lang, body in blocks if lang.strip().lower() == 'logo' and body in moving]
    source = (preferred or moving or [text or ''])[0]
    source = re.sub(r'(:\w+)([-+*/])(?=\d)', r'\1 \2 ', source)
    result = run_logo_ext(source)
    ok = _regular_polygon(result, 6, 50)
    return float(ok), f'wykonanie={result["ok"]} {result["error"]}, odcinki={len(result["segments"])}, sześciokąt={ok}'


# 332 — przyspieszenie dośrodkowe 18 m/s²
_ACCELERATION = re.compile(r'(?<!\w)(?:a(?:_?\{?(?:d|c|r|n|dosrodkowe)\}?)?|przyspieszeni\w*(?:\s+dosrodkow\w*)?)\s*(?:[:=≈]|\bwynosi\b)')


def centripetal(text, _ref=''):
    """`a = 18 m/s²` z deklaracji lub końca rachunku; inna jednostka, alternatywa i poprawka dają 0."""
    raw = _latex_units(text).replace('\\frac', '')
    raw = re.sub(r'\^\s*\{?\s*2\s*\}?', '²', raw)
    value = unit_answer(raw, _ACCELERATION, r'm\s*/\s*s\s*²|m\s*/\s*s2|m\s*[·*]?\s*s\s*(?:\^|⁻)\s*-?2|metr\w*\s+na\s+sekund\w*\s+(?:do\s+)?kwadrat\w*')
    return float(value == 18), f'a w m/s²: {value}, oczekiwano 18'


# 333 — trylemat wolnej woli
_THESES = {
    'det': r'determinizm\w*\s+(?:jest\s+)?prawdziw\w*|(?:kazde|wszystk\w*)\s+(?:\w+\s+){0,3}(?:zdarzeni|decyzj)\w*[^.;\n]{0,60}(?:zdeterminowan|uwarunkowan|wyznaczon|przyczyn)\w*',
    'free': r'wolna\s+wola\s+istnieje|mamy\s+woln\w*\s+wol\w*|jestesmy\s+woln\w*|posiadamy\s+woln\w*|ludzie\s+(?:\w+\s+){0,4}(?:wolni|odpowiedzialn|moga\s+(?:\w+\s+)?(?:wybierac|decydowac))',
    'incompat': r'niezgodn\w*|niekompatybiln\w*|nie\s+da\s+sie\s+(?:\w+\s+)?pogodzic|wyklucza\w*|nie\s+moze\s+istniec',
}
_POSITIONS = {'kompat': r'\bkompatybiliz\w*', 'libert': r'\blibertarian\w*', 'hard': r'\btward\w*\s+determinizm\w*'}
_REJECTS = {
    'kompat': (r'zgodn\w*\s+z\s+determinizm|da\s+sie\s+(?:\w+\s+)?pogodzic|(?<!nie)kompatybiln\w*\s+z|odrzuca\w*\s+(?:\w+\s+){0,2}(?:niezgodn|niekompatybiln)\w*', 'incompat'),
    'libert': (r'odrzuca\w*\s+(?:\w+\s+){0,2}determinizm\w*|determinizm\w*\s+(?:\w+\s+){0,2}(?:nie\s+jest\s+prawdziw|falszyw)\w*|indeterminizm\w*', 'det'),
    'hard': (r'odrzuca\w*\s+(?:\w+\s+){0,2}woln\w*\s+wol\w*|wolna\s+wola\s+(?:\w+\s+)?(?:nie\s+istnieje|jest\s+iluzj\w*)|brak\w*\s+wolnej\s+woli|nie\s+mamy\s+wolnej', 'free'),
}


def free_will_trilemma(text, _ref=''):
    body = _body(text)
    theses = {name: _has(body, pattern) for name, pattern in _THESES.items()}
    numbering = {}
    for m in re.finditer(r'(?m)^\s*(?:\(?([1-3]|i{1,3})[.)]|\*\*([1-3])[.)])\s*(.+)$', body):
        number = {'i': 1, 'ii': 2, 'iii': 3}.get(m[1] or '', None) or int(m[1] or m[2])
        item = m[3]
        kind = 'incompat' if re.search(_THESES['incompat'], item) else 'free' if re.search(r'woln\w*\s+wol', item) else 'det'
        numbering.setdefault(number, kind)
    if len(set(numbering.values())) < 3:
        numbering = {}
        for m in re.finditer(r'\(([1-3])\)\s*([^(\n;]+)', body):
            item = m[2]
            kind = 'incompat' if re.search(_THESES['incompat'], item) else 'free' if re.search(r'woln\w*\s+wol', item) else 'det'
            numbering.setdefault(int(m[1]), kind)
    numbering = numbering if len(set(numbering.values())) == 3 else {1: 'det', 2: 'free', 3: 'incompat'}
    correct = []
    for name, _start, end, stop in _segments(body, _POSITIONS):
        segment = body[end:min(stop, end + 250)]
        pattern, target = _REJECTS[name]
        numbered = re.search(r'odrzuca\w*\s+(?:\w+\s+){0,2}(?:\(|nr\s*)?([1-3]|i{1,3})\b', segment)
        if numbered:
            number = {'i': 1, 'ii': 2, 'iii': 3}.get(numbered[1]) or int(numbered[1])
            ok = numbering.get(number) == target
        else:
            ok = bool(re.search(pattern, segment))
        if ok and name not in correct:
            correct.append(name)
    return 0.5 * all(theses.values()) + 0.5 * len(correct) / 3, f'tezy={theses}, poprawne stanowiska={correct}'


# 334 — fabryka a kontener zależności
def factory_vs_container(text, _ref=''):
    body = _body(text)
    container = _has(body, r'(?:kontener\w*|\bdi\b|wstrzykiwani\w*\s+zaleznosci)[^.;\n]{0,140}(?:skladani\w*|sklada\w*|graf\w*|dostarcza\w*|dostarczeni\w*'
                           r'|co\s+wstrzykn\w*|jakie\s+implementacj\w*|cykl\w*\s+zycia|konfiguracj\w*|na\s+starcie|composition\s+root|statyczn\w*)')
    factory = _has(body, r'fabryk\w*[^.;\n]{0,160}(?:dan\w*\s+(?:runtime|wejsciow\w*|w\s+trakcie|dostepn\w*)|runtime|w\s+czasie\s+dzialania|w\s+trakcie\s+dzialania'
                         r'|parametr\w*\s+(?:uzytkownika|wywolania|wejsciow)\w*|zalezn\w*\s+od\s+(?:\w+\s+)?dan\w*|na\s+podstawie\s+(?:\w+\s+){0,2}dan\w*|typu\s+zadania|logik\w*\s+(?:domenow|biznesow)\w*)'
                         r'|(?:dan\w*\s+(?:runtime|wejsciow\w*)|runtime)[^.;\n]{0,80}fabryk\w*')
    rule = _has(body, r'service\s+locator|lokator\w*\s+uslug|fabryk\w*[^.;\n]{0,100}(?:nie\s+powinn\w*\s+(?:\w+\s+){0,4}(?:pobier|siega|wola|odwolywa|korzysta)\w*'
                      r'|wstrzykn\w*|zarejestrowan\w*\s+w\s+kontener\w*|jako\s+zaleznos\w*|przez\s+konstruktor)'
                      r'|(?:pobier|siega|wola|odwoluj)\w*\s+(?:\w+\s+){0,3}(?:do\s+|z\s+)?kontener\w*[^.;\n]{0,60}(?:ukryt|antywzorz|zle|unik|nie\s+powin)\w*'
                      r'|fabryk\w*\s+(?:\w+\s+){0,6}zbedn\w*|wystarczy\s+(?:\w+\s+)?rejestracj\w*|kontener\w*\s+nie\s+powinien\s+(?:\w+\s+){0,3}(?:warunk|logik)\w*')
    return _score(kontener=container, fabryka=factory, rozdział=rule)


# 335 — dlaczego nie parsować JSON-a regexem
_JSON_CASES = {
    'zagnieżdżenie': r'zagniezdz\w*|rekuren\w*|rekursyw\w*|dowoln\w*\s+(?:\w+\s+)?glebokos\w*|nested|nawias\w*\s+(?:\w+\s+)?(?:rownowaz|zbalansow|dopasow|par)\w*'
                     r'|bilans\w*\s+nawias\w*|bezkontekstow\w*|nieregularn\w*|nie\s+jest\s+(?:jezykiem\s+)?regularn\w*',
    'napisy': r'escap\w*|\\"|znak\w*\s+ucieczki|ucieczk\w*|koniec\s+(?:\w+\s+)?(?:stringa|napisu)|cudzyslow\w*\s+(?:\w+\s+){0,2}(?:wewnatrz|w\s+srodku|w\s+napis\w*|w\s+string\w*|w\s+wartos\w*)'
              r'|(?:klamr|nawias|przecin|dwukropk|cudzyslow)\w*\s+(?:\w+\s+){0,3}(?:wewnatrz|w\s+srodku|w|we)\s+(?:\w+\s+)?(?:napis|string|wartos|tekst|lancuch)\w*'
              r'|\\u[0-9a-f]{4}|sekwencj\w*\s+(?:ucieczki|unicode)',
    'format': r'bial\w*\s+znak\w*|whitespace|now\w*\s+lini\w*|kolejnos\w*\s+(?:\w+\s+)?kluczy|wciec\w*|formatowani\w*',
    'typy': r'liczb\w*\s+(?:w\s+)?(?:notacji|wykladnicz)\w*|\b1e\d|\btrue\b|\bfalse\b|\bnull\b|typ\w*\s+(?:wartosci|danych)',
}


def json_with_regex(text, _ref=''):
    body = _body(text)
    cases = [name for name, pattern in _JSON_CASES.items() if _has(body, pattern)]
    parser = _has(body, r'json\.loads?|json\.parse|jsonparser|system\.text\.json|newtonsoft|jackson|serde_json|gson|\bjq\b'
                        r'|(?:prawdziw|dedykowan|wbudowan|standardow|gotow|wlasciw|pelnoprawn)\w*\s+parser\w*|parser\w*\s+(?:\w+\s+)?json'
                        r'|bibliotek\w*\s+(?:\w+\s+){0,2}json|deserializ\w*|modul\w*\s+json')
    recommends_regex = _has(body, r'(?:wystarczy|lepiej|warto|najlepiej)\s+(?:\w+\s+){0,3}(?:regex|wyrazeni\w*\s+regularn)\w*')
    return 1 / 3 * min(len(cases), 2) + 1 / 3 * (parser and not recommends_regex), f'przypadki={cases}, parser={parser}'


# 336 — pole równoległoboku: |a×b|, a nie a·b
def cross_vs_dot_area(text, _ref=''):
    raw = re.sub(r'\\cdot\b', '·', text or '')
    raw = re.sub(r'\\(?:mathbf|vec)\s*\{?(\w)\}?', r'\1', raw).replace('\\|', '|').replace('‖', '|')
    body = re.sub(r'\s+', ' ', _body(raw).replace('⋅', '·'))
    clauses = re.split(r'(?<!\d)[.;!?](?!\d)|\n', body)
    cross = r'×|\bx\b|wektorow\w*'
    dot = r'·|skalarn\w*|\*'
    cross_sin = any(re.search(cross, c) and re.search(r'\bsin\w*|sinus\w*', c) for c in clauses)
    cross_dot_mix = any(re.search(r'(?:' + cross + r')[^.;]{0,40}=\s*[^.;]{0,30}\bcos', c) for c in clauses)
    height = _has(body, r'wysokos\w*|skladow\w*\s+prostopadl\w*|czesc\w*\s+prostopadl\w*|podstaw\w*\s+(?:razy|×|\*)\s+wysokos\w*|height')
    dot_cos = any(re.search(dot, c) and re.search(r'\bcos\w*|cosinus\w*|kosinus\w*', c) for c in clauses)
    projection = _has(body, r'rzut\w*|projekcj\w*|skladow\w*\s+rownolegl\w*|czesc\w*\s+rownolegl\w*|wspolliniow\w*|na\s+kierunek')
    counter = _has(body, r'prostopadl\w*[^.;]{0,80}(?:·\s*b\s*=\s*0|skalarn\w*\s+(?:\w+\s+)?(?:=|wynosi|jest)\s*(?:rowny\s+)?(?:0|zero))')
    claims_dot_area = _has(body, r'pole\s+(?:\w+\s+){0,2}(?:=|to|wynosi|jest\s+rowne)\s*\|?\s*a\s*·\s*b(?!\s*\|?\s*(?:nie|,\s*a\s+nie))')
    return _score(wektorowy=cross_sin and height and not cross_dot_mix,
                  skalarny=dot_cos and (projection or counter) and not claims_dot_area)


# 337 — umowa bez kwoty zysku
def incomplete_contract(text, _ref=''):
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}\b)', '', _body(text))
    missing = _has(body, r'nie\s+(?:znamy|podano|wiemy|znam|mamy)\w*[^.;\n]{0,40}zysk\w*|brak\w*\s+(?:\w+\s+)?(?:danych|informacji)[^.;\n]{0,60}zysk\w*'
                         r'|bez\s+(?:znajomosci|informacji\s+o|danych\s+o|wiedzy\s+o)\s+(?:\w+\s+)?zysk\w*|zysk\w*\s+(?:\w+\s+){0,3}(?:nieznan|nie\s+jest\s+znan|nie\s+podan|nie\s+zostal\w*\s+podan)\w*'
                         r'|(?:nie\s+da\s+sie|nie\s+mozna|niemozliw\w*)[^.;\n]{0,60}zysk\w*|zalez\w*\s+od\s+(?:\w+\s+)?zysk\w*')
    rule = _has(body, r'max\s*\(|wieksz\w*\s+z\s+(?:dwoch|kwot|wartosci)|(?:jesli|gdy|jezeli)\s+(?:\w+\s+){0,4}(?:5\s*%|zysk)\w*[^.;\n]{0,80}(?:10000|200000)'
                      r'|200000\s*zl|co\s+najmniej\s+10000[^.;\n]{0,80}(?:5\s*%|zysk)|(?:5\s*%|zysk)[^.;\n]{0,60}(?:ale|lecz)\s+(?:\w+\s+){0,2}(?:co\s+najmniej|nie\s+mniej|minimum)')
    exact = [m for m in re.finditer(r'wynagrodzeni\w*\s+(?:\w+\s+){0,2}(?:wynosi|to|=|bedzie)\s*:?\s*(?:dokladnie\s+)?(\d+(?:[.,]\d+)?)\s*zl', body)
             if not re.search(r'(?:jesli|gdy|jezeli|co\s+najmniej|minimum|nie\s+mniej)', body[max(0, m.start() - 60):m.end() + 40])]
    if exact:
        return 0.0, 'podaje konkretną kwotę jako wynik'
    return _score(brak_danych=missing, reguła=rule)


RUBRICS = {
    'fiz-pulapka-ciezar-masa': (weight, 'physics:earth-and-moon-weight-in-newtons-v1'),
    'fil-b-alternatywa': (disjunction_verdict, 'logic:single-true-verdict-for-disjunction-v1'),
    'wiedza-u-fizyka-szacowanie': (pool_volume_and_mass, 'physics:symbolic-litres-tonnes-and-density-v1'),
    'logo-rekurencja': (recursive_tree, 'logo:recursive-tree-trace-matches-reference-v1'),
    'vec-h-rownoleglosc': (parallel_vectors, 'math:parallel-k-cross-product-and-orientation-v1'),
    'adv-h-dzielenie-przez-zero': (division_by_zero, 'adversarial:undefined-quotient-without-value-v1'),
    'llm-v-ograniczony-dekoder': (grammar_vs_prompting, 'llm:grammar-guarantee-prompting-risk-and-cost-v1'),
    'basic-regex-cyfry': (digits_only, 'regex:digit-string-battery-with-delimiters-v1'),
    'probabilistyka-h-powrot-do-poczatku': (return_to_origin, 'probability:recurrent-walk-sure-return-infinite-mean-v1'),
    'bledy-h-cache-bez-uniewaznienia': (stale_cache_after_deploy, 'debugging:ttl-cache-not-invalidated-on-deploy-v1'),
    'wzorce-v-obserwator-ktory-nie-odsubskrybowuje': (observer_leak, 'patterns:subject-holds-unremoved-observers-and-lifecycle-fix-v1'),
    'dane-interpretacja': (ab_test_verdict, 'data:ab-no-evidence-next-step-and-format-v1'),
    'fiz-droga-hamowania': (braking_distance, 'physics:single-braking-distance-in-metres-v1'),
    'anom-u-dwie-metryki-przeciwne': (silent_order_loss, 'monitoring:silent-loss-and-two-detection-methods-v1'),
    'wiedza-u-jednostki-pochodne': (derived_units_example, 'physics:unit-relations-work-and-consistent-powers-v1'),
    'logo-v-pozycja-koncowa': (final_position, 'logo:final-coordinates-and-heading-v1'),
    'vec-dodawanie-iloczyn': (sum_and_dot, 'math:declared-vector-sum-and-dot-product-v1'),
    'fil-m-turing-zatrzymanie': (halting_problem, 'logic:no-verdict-and-halting-theorem-name-v1'),
    'llm-fine-tune-vs-rag': (fine_tune_vs_rag, 'llm:two-criteria-each-and-rag-cheaper-updates-v1'),
    'rx-slowa-palindrom': (repeated_word, 'regex:doubled-word-backreference-battery-v1'),
    'fiz-opor-przewodu': (wire_resistance, 'physics:single-wire-resistance-in-ohms-v1'),
    'adv-b-pies-kot': (dog_and_cat, 'adversarial:impossible-hybrid-and-species-reason-v1'),
    'wzorce-u-wzorzec-nie-w-tamtym-miejscu': (repository_over_orm, 'patterns:redundant-repository-leak-and-valid-uses-v1'),
    'dane-pulapka-przezywalnosci': (survivorship, 'data:reinforce-engines-missing-planes-and-bias-name-v1'),
    'vec-v-iloczyn-wektorowy-pole': (triangle_area, 'math:half-cross-product-and-parallelogram-reason-v1'),
    'bledy-h-retry-bez-backoff': (retry_storm, 'debugging:retry-storm-backoff-jitter-and-limit-v1'),
    'wiedza-h-jednostki-ciśnienie': (pressure_units, 'physics:bar-unit-origins-and-hectopascal-weather-v1'),
    'logo-h-wielokat-wewnetrzny': (octagon_procedure, 'logo:executed-octagon-and-45-degree-comment-v1'),
    'fiz-v-opor-zastepczy': (equivalent_resistance, 'physics:series-parallel-values-and-conductance-reason-v1'),
    'anom-h-sezonowosc-udajaca-trend': (seasonality_vs_trend, 'data:single-cycle-yoy-and-deseasonalize-v1'),
    'llm-h-kontekst-rosnacy': (growing_context, 'llm:reprocessed-history-and-streaming-ttft-only-v1'),
    'rx-datetime': (datetime_regex, 'regex:exact-24h-datetime-battery-v1'),
    'vec-kat-cos': (cosine_fraction, 'math:all-cosine-declarations-and-rounded-approximation-v1'),
    'fil-b-prawo-wylaczonego': (excluded_middle, 'logic:single-law-name-excluded-middle-v1'),
    'wzorce-fabryka-vs-builder': (factory_vs_builder, 'patterns:named-factory-builder-when-and-example-v1'),
    'logo-v-rekurencja': (recursion_questions, 'logo:recursion-counts-termination-and-executed-loop-v1'),
    'fizyka-h-moc-a-energia': (power_and_work, 'physics:first-five-times-power-same-work-v1'),
    'adv-v-zbior-wszystkich-zbiorow': (russell_set, 'adversarial:no-verdict-and-russell-contradiction-v1'),
    'wiedza-geografia': (polish_geography, 'geography:numbered-or-labelled-polish-superlatives-v1'),
    'rx-flagi': (regex_flags_effects, 'regex:three-flags-bound-to-effects-v1'),
    'vec-prostopadlosc': (perpendicular_k, 'math:all-k-declarations-equal-one-half-v1'),
    'bledy-h-zla-kolejnosc-naprawy': (empty_config_fix, 'debugging:symptom-default-values-and-fail-fast-v1'),
    'llm-embeddingi': (embeddings_cosine, 'llm:embedding-purpose-cosine-reason-and-formula-v1'),
    'logo-szesciokat': (hexagon_program, 'logo:executed-regular-hexagon-side-50-v1'),
    'fiz-ruch-po-okregu': (centripetal, 'physics:single-centripetal-acceleration-in-si-v1'),
    'fil-v-wolna-wola': (free_will_trilemma, 'ethics:free-will-trilemma-and-position-mapping-v1'),
    'wzorce-v-fabryka-a-di': (factory_vs_container, 'patterns:container-wiring-factory-runtime-choice-v1'),
    'rx-lookahead-json': (json_with_regex, 'regex:two-json-failure-cases-and-real-parser-v1'),
    'vec-v-sinus-pole': (cross_vs_dot_area, 'math:cross-sine-height-versus-dot-cosine-projection-v1'),
    'adv-u-niepelnia-umowa': (incomplete_contract, 'adversarial:unknown-profit-and-max-rule-v1'),
}



def _philosophy_guard(kind):
    def wrap(evaluate):
        from localbench.tasks._internal.main_philosophy_end_review import guard
        return guard(evaluate, kind)
    return wrap


# Strażnik historycznej sprzeczności z `integracja_review` (karta 333), którą podmiana evaluatora by zgubiła.
_GUARDS = {'fil-v-wolna-wola': _philosophy_guard('will')}


def attach(tasks):
    for task in tasks:
        if task.key not in RUBRICS:
            continue
        evaluate, _label = RUBRICS[task.key]
        if task.key in _GUARDS:
            evaluate = _GUARDS[task.key](evaluate)
        previous = task.evaluator
        task.evaluator = keep_attributes(evaluate, previous)
        for attribute in ('requires', 'params'):
            if hasattr(previous, attribute):
                setattr(evaluate, attribute, getattr(previous, attribute))
