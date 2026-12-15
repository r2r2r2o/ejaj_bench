"""Wybrane kontrole relacyjne liczb; świadomie ograniczone do typowych zapisów."""
import re
from localbench.util import fold_diacritics


def _fold(text):
    return fold_diacritics(text or '').lower().replace('−','-').replace('≥','>=').replace('·','*').replace(',', '.')


def _plain_tex(text):
    """Karta 198: `\\frac{0{,}3}{0{,}5}`, `\\mid`, `\\ge` i `\\cdot` jako zwykły zapis rachunku."""
    s = (text or '').replace('{,}', ',').replace('{.}', '.')
    for _ in range(3):
        s = re.sub(r'\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}', r'\1/\2', s)
    s = re.sub(r'\\(?:operatorname|mathrm|text)\s*\{(\w+)\}', r'\1', s)
    s = re.sub(r'\\(?:mid|vert)\b', '|', s)
    s = re.sub(r'\\(?:geq?|geqslant)\b', '≥', s)
    s = re.sub(r'\s*\\(?:cdot|times)\b\s*', '·', s)
    return re.sub(r'\\[\[\]()]|\\(?:left|right)\b', ' ', s)


def conditional(text, _reference=''):
    s = _fold(_plain_tex(text))
    # Nie wiążemy samych liczb z rolą: nazwa zdarzenia i masa muszą być razem.
    from fractions import Fraction
    number = r'(?:\d+(?:\.\d+)?|\.\d+)'
    expression = number + r'(?:\s*/\s*' + number + r'|\s*%)?'
    def as_fraction(raw):
        raw = raw.strip().replace(' ', '')
        if raw.endswith('%'):
            return Fraction(raw[:-1])/100
        if '/' in raw:
            a,b = raw.split('/',1)
            return Fraction(a)/Fraction(b)
        return Fraction(raw)
    def mass(i, expected):
        label = r'p\s*\(\s*(?:x\s*=\s*)?' + i + r'\s*(?:\|[^)]*)?\)'
        pattern = label + r'\s*=\s*(' + expression + r')(?!\d|\.\d)(?:\s*=\s*(' + expression + r')(?!\d|\.\d))?'
        found = list(re.finditer(pattern, s))
        if not found:
            return False
        try:
            # Wszystkie jawne przypisania w rozpoznanym formacie muszą być
            # zgodne, także oba człony 0.3/0.5 = 0.6.
            return all(as_fraction(m.group(1)) == expected and
                       (not m.group(2) or as_fraction(m.group(2)) == expected)
                       for m in found)
        except (ValueError, ZeroDivisionError):
            return False
    p1=mass('1',Fraction(3,5))
    p2=mass('2',Fraction(2,5))
    exp=bool(re.search(r'\b1\.4\b|\b7\s*/\s*5\b',s))
    # Konkretne przypisania warunkowej lub nieozdobionej E. Nie traktujemy
    # E[X]=0.7 jako sprzeczności: to poprawna średnia bez warunku.
    e_label = r'e\s*(?:\[\s*x\s*\|[^\]]+\]|\(\s*x\s*\|[^)]+\)|(?!\s*[\[(]))'
    assignment = e_label + r'\s*=\s*\*{0,2}(' + expression + r')\*{0,2}(?!\d|\.\d|\s*[*+/·-])'
    wrong_e = False
    for match in re.finditer(assignment, s):
        try:
            wrong_e |= as_fraction(match.group(1)) != Fraction(7,5)
        except (ValueError, ZeroDivisionError):
            wrong_e = True
    # W warunkowym rozkładzie masa zera jest dokładnie 0. Bezwarunkowe
    # P(X=0)=0.5 jest poprawne i nie może zostać tu potraktowane jako błąd.
    zero_label = r'p\s*\(\s*(?:x\s*=\s*)?0\s*\|[^)]*\)'
    zero_assignments = re.findall(zero_label + r'\s*=\s*(-?' + expression + r')(?!\d|\.\d)',s)
    wrong_zero = False
    for raw in zero_assignments:
        try:
            wrong_zero |= as_fraction(raw) != 0
        except (ValueError, ZeroDivisionError):
            wrong_zero = True
    # Karta 198: samo „warunkowanie” i „rozkład” są w poleceniu; powód to usunięcie zera
    # i ponowne unormowanie mas.
    reason=bool(re.search(r'normaliz|unormow|podziel\w*\s+przez\s+(?:0\.5|p\s*\(\s*x\s*>=\s*1)|obcina|wyklucz|odrzuc'
                          r'|usuwa\w*\s+(?:wartosc\s+)?(?:0|zer)|zer\w*[^;\n]{0,50}(?:nie\s+ma|odpada|wypada|znika)'
                          r'|bez\s+(?:wartosci\s+)?(?:0|zer)\b|(?:warunkowani\w*|warunek)\s+zmienia\w*\s+rozklad|rozklad\w*\s+sie\s+zmienia',s))
    checks=[p1,p2,exp,reason]
    score=sum(checks)/4
    return (score if p1 and p2 and exp and not (wrong_e or wrong_zero) else min(score,.5)), f'P(1), P(2), E, warunkowanie={checks}, sprzeczne E={wrong_e}, masa zera={wrong_zero}; ograniczone formaty'


def covariance(text, _reference=''):
    s=_fold(text)
    formula=bool(re.search(r'cov|kowarianc',s)) and bool(re.search(r'\b14\b|1\s*\+\s*4\s*\+\s*9',s)) and bool(re.search(r'2\s*(?:\*|\(|cov|sum|σ|Σ)|podwoj',s))
    lower=bool(re.search(r'(?:minim\w*|doln\w*|ekstrem\w*|\b0\s+i\s+36|\b0\s*(?:do|,|a|i|-)\s*36|wynosza\s+0\s+i\s+36)[^.;\n]{0,60}\b0\b|\b0\s+i\s+36\b',s))
    upper=bool(re.search(r'\b36\b',s))
    sumzero=bool(re.search(r'(?:suma|sum\w*|σ|Σ)[^.;\n]{0,80}kowarianc[^.;\n]{0,80}(?:zero|\b0\b)|kowarianc[^.;\n]{0,80}(?:suma|sum\w*)[^.;\n]{0,80}(?:zero|\b0\b)',s))
    wrong=bool(re.search(r'(?:tylko|wylacznie)[^.;\n]{0,45}(?:wszystkie|kazda)[^.;\n]{0,45}(?:kowarianc|zerow)',s))
    # Jawne przypisanie liczbowych granic, bez próby parsowania całego dowodu.
    for label, expected in ((r'minim\w*|doln\w*\s+granic\w*', 0), (r'maksim\w*|maksym\w*|gorn\w*\s+granic\w*', 36)):
        for m in re.finditer(r'(?:' + label + r')\s*(?:(?:wynosi|jest|=|to)\s*)?(-?\d+(?:\.\d+)?)',s):
            wrong |= float(m.group(1)) != expected
    checks=[formula,lower,upper,sumzero and not wrong]
    score=sum(checks)/4
    return (score if all(checks) else min(score,.5)), f'wzór/minimum/maksimum/suma kowariancji={checks}'
covariance.requires=[['cov','kowarianc'],['14'],['36'],['0 i 36','wynoszą 0'],['suma kowariancji','SUMA kowariancji']]


def product(text, _reference=''):
    s=_fold(_plain_tex(text))
    var = bool(re.search(r'var\s*\(?\s*x\s*y\s*\)?|warianc\w*\s+iloczyn',s))
    base = bool(re.search(r'\b36\b',s))
    means = bool(re.search(r'e\s*[\[(]?\s*x\b|sredni\w*\s+x',s)) and bool(re.search(r'e\s*[\[(]?\s*y\b|sredni\w*\s+y',s))
    # Przypisanie współczynników do właściwej średniej; nie rozpoznaje
    # wszystkich poprawnych notacji symbolicznych.
    def squared_mean(var):
        mean = r'e\s*(?:\(\s*' + var + r'\s*\)|\[\s*' + var + r'\s*\]|' + var + r'\b)'
        return r'(?:\(\s*' + mean + r'\s*\)|' + mean + r')\s*(?:\^\s*2\b|\*\*\s*2\b|²)'
    square_y, square_x = squared_mean('y'), squared_mean('x')
    four_y = bool(re.search(r'\b4\s*\*?\s*' + square_y,s))
    nine_x = bool(re.search(r'\b9\s*\*?\s*' + square_x,s))
    general_xy = bool(re.search(r'var\s*\(\s*x\s*\)[^+;\n]{0,25}' + square_y,s))
    general_yx = bool(re.search(r'var\s*\(\s*y\s*\)[^+;\n]{0,25}' + square_x,s))
    wrong_numeric = (bool(re.search(r'\b4\s*\*?\s*\(?\s*e\s*\(?\s*x\b',s)) or
                     bool(re.search(r'\b9\s*\*?\s*\(?\s*e\s*\(?\s*y\b',s)))
    bound = ((four_y and nine_x) or (general_xy and general_yx)) and not wrong_numeric
    # Karta 213: „nie zawsze” i „tylko wtedy, gdy … średnią zero” też mówią, że same wariancje nie wystarczają.
    unspecified = bool(re.search(r'nie\s+(?:wyznacz|wystarc|jest\s+(?:jednoznacz|okreslon))|zalez\w*\s+(?:tez\s+)?od\s+sredni|same\s+wariancje\s+nie'
                                 r'|\bnie\s+zawsze\b|tylko\s+(?:wtedy|gdy)[^;\n]{0,60}sredni',s))
    zero = bool(re.search(r'zerow\w*\s+sredni|sredni\w*[^.;\n]{0,40}(?:rowne\s+)?zero|sredni\w*[^.;\n]{0,40}\b0\b',s))
    wrong = bool(re.search(r'(?:36\s+(?:jest\s+)?(?:zawsze|nigdy)|(?:nie|nigdy)\s+jest\s+poprawn\w*[^.;\n]{0,25}\b36)',s))
    wrong |= bool(re.search(r'var\s*\(\s*x\s*y\s*\)\s*=\s*36\s+(?:niezaleznie\s+od|dla\s+wszystkich)[^.;\n]{0,45}sredni',s))
    checks=[var,base,means,unspecified,zero and not wrong]
    score=sum(checks)/5
    return (score if all(checks) and bound and not wrong else min(score,.5)), f'iloczyn/36/średnie/niewyznaczenie/zero={checks}, przypisanie={bound}'
