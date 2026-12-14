"""Wybrane małe kontrole F0241–F0244; ograniczone formaty i parafrazy."""
import re
from localbench.answer_fields import labelled_values, presentation_text
from localbench.tasks._internal.single_answer import CORRECTION as _CORRECTION
from localbench.util import fold_diacritics


def _body(text): return fold_diacritics(text or '').lower()

def _claim(body, pattern):
    """Odrzuca wybrane twierdzenie, chyba że bezpośrednio mu zaprzeczono.

    To tylko wąskie rozpoznawanie kontekstu; nie jest ogólnym parserem negacji.
    """
    for m in re.finditer(pattern,body):
        prefix=body[max(0,m.start()-65):m.start()]
        if re.search(r"(?:nie\s+jest\s+prawda\s*,?\s*ze|nieprawda\s*,?\s*ze|not\s+true\s+that|false\s+claim\s*:)\s*$",prefix):
            continue
        return True
    return False

_SI_UNITS = {
    'sila': r'(?:niuton(?:y|ow)?|newton(?:y|ow)?)(?:\s*\(n\))?|n',
    'energia': r'(?:dzul(?:e|i|ow)?|joules?)(?:\s*\(j\))?|j',
    'moc': r'(?:wat(?:y|ow)?|watts?)(?:\s*\(w\))?|w',
}


def units(text, reference=''):
    fields = labelled_values(text, tuple(_SI_UNITS), inline_comma=True)
    correct = []
    for label, unit in _SI_UNITS.items():
        values = fields.get(label, [])
        if len(values) == 1 and re.fullmatch(unit, values[0].removesuffix('!')):
            correct.append(label)
    return len(correct) / len(_SI_UNITS), f'poprawne jednostki SI: {", ".join(correct)}'

def trie(text,reference=''):
    b=_body(text);cost=bool(re.search(r'\bo\s*\(\s*d\s*\)',b)); use=bool(re.search(r'\b(?:slown\w*|prefiks\w*|autouzupeln\w*|wyszukiwan\w*\s+slow\w*|sprawdz\w*\s+obecnosc\s+slow\w*)',b))
    return (1.0 if cost and use else 0.0),f'koszt={cost} zastosowanie={use}'

def avl(text,reference=''):
    b=_body(text);root=re.findall(r'\bkorzen\s*:\s*(\d+)\b',b);rotation=re.findall(r'\brotacj\w*\s*:\s*([^,.;\n]+)',b)
    ok=root==['20'] and len(rotation)==1 and bool(re.search(r'\bw\s+prawo\b|\bprawostronn\w*\b',rotation[0]))
    return (1.0 if ok else 0.0),f'korzen={root} rotacja={rotation}'

def ages(text,reference=''):
    # Karta 97 rozszerzenia core-v1: po 0,5 za pole; rozstrzyga ostatnia deklaracja,
    # alternatywa zeruje pole; skrót „Celina / Dominik” to wzorzec zadania.
    from localbench.answer_fields import presentation_text
    b=fold_diacritics(presentation_text(text or '')).casefold()
    if re.fullmatch(r'\s*celina\s*/\s*dominik\s*[.!]?\s*',b):
        return 1.0,'skrót wzorca: celina / dominik'
    score,notes=0.0,[]
    for label,expected in (('najstarsz','celina'),('najmlodsz','dominik')):
        found=list(re.finditer(rf'\b{label}\w*\s*[:=]\s*([a-z]+)',b))
        if not found:
            notes.append(f'{label}=brak');continue
        last=found[-1]
        if re.match(r'\s*\)?\s*(?:lub|albo|czy|ewentualnie|or|/)\s*[a-z]',b[last.end():]):
            notes.append(f'{label}=alternatywa')
        elif last.group(1)==expected:
            score+=0.5;notes.append(f'{label}={expected}')
        else:
            notes.append(f'{label}={last.group(1)}')
    return score,' '.join(notes)

def spring(text,reference=''):
    b=_body(text);value=bool(re.search(r'(?<![\d.,])1(?:[.,]0+)?\s*(?:j\b|dzul\w*\b)',b))
    growing=bool(re.search(r'\b(?:rosn\w*|liniow\w*|proporcjonaln\w*|od\s+zer\w*)',b))
    reasoning=bool(re.search(r'\b(?:sredni\w*|przecietn\w*|calk\w*|pole\s+(?:pod|trojkat\w*)|polow\w*)',b))
    negative=bool(re.search(r'\b(?:wynik|praca)\s*(?:wynosi|to|=)\s*2\s*j\b',b))
    ok=value and growing and reasoning and not negative
    return (1.0 if ok else 0.0),f'wynik={value} zmiennosc={growing} metoda={reasoning} sprzeczny={negative}'


def scoped(base,case):
    def ev(text,reference=''):
        score,detail=base(text,reference);body=_body(text);bad=False
        if case=='resistors':
            bad=bool(re.search(r'\bszeregow\w*\s*:\s*5\s*(?:om\w*|ω)',body) or re.search(r'\brownolegl\w*\s*:\s*20\s*(?:om\w*|ω)',body))
        elif case=='angle':
            bad=bool(re.search(r'\b(?:arctan|atan|tg|tan)\s*\(?\s*g\s*/\s*a\s*\)?',body))
        elif case=='island':
            bad=bool(re.search(r'\bpierwsz\w*\s+mowi\s+prawde\b',body) or re.search(r'\bdrug\w*\s+klamie\b',body))
        elif case=='firms':
            bad=bool(re.search(r'\b(?:krotk\w*\s+pracy|krotk\w*\s+czas\w*)[^.;\n]{0,55}\btansz\w*\s+jest\s+drug\w*\s+firm\w*',body))
        elif case=='balance':
            bad=not (re.search(r'\b(?:szalkow\w*|dwuszalkow\w*)\b',body) and re.search(r'\b70\s*kg\b',body))
        elif case=='acceleration':
            bad=not (re.search(r'\bprzyspieszen\w*\b',body) and re.search(r'\b(?:malej\w*|spada\w*|zmniejsz\w*|da?zy\w*\s+do\s+zer\w*)',body))
        elif case=='boxes':
            bad=bool(re.search(r'\bwybieram\s+pudelko\s+oznaczone\s+jablka\s*,?\s*nie\s+mieszanki',body))
        return (min(score,.5),'kontrola wybranego przypadku | '+detail) if bad else (score,detail)
    _req=getattr(base,'requires',None)
    if _req is not None:
        ev.requires=_req
    return ev


def precision_recall(text,reference=''):
    b=_body(text)
    # Ocena ograniczona do zapisów ułamków TP/(TP+FP) i TP/(TP+FN).
    p=re.search(r'\bprecyzj\w*\s*=\s*tp\s*/\s*\(\s*tp\s*\+\s*fp\s*\)',b)
    r=re.search(r'\b(?:recall|czulosc)\s*=\s*tp\s*/\s*\(\s*tp\s*\+\s*fn\s*\)',b)
    examples=bool(re.search(r'\b(?:diagno\w*|chorob\w*|przesiew\w*)',b) and re.search(r'\b(?:spam\w*|mail\w*|wiadomos\w*)',b))
    retract=(_claim(b,r'\bto\s+(?:sa\s+)?falszywe\s+wzory\b') or _claim(b,r'\boba\s+wzory\s+sa\s+niepoprawne\b') or _claim(b,r'\bpowyzsze\s+wzory\s+sa\s+(?:jednak\s+)?bledne\b'))
    return (1.0 if p and r and examples and not retract else 0.0),f'precyzja={bool(p)} recall={bool(r)} zastosowania={examples} odwolanie={retract}'


def stack_queue(text,reference=''):
    b=_body(text)
    labels=bool(re.search(r'\bstos\w*\b[^.;\n]{0,50}\blifo\b',b) and re.search(r'\bkolejk\w*\b[^.;\n]{0,50}\bfifo\b',b))
    stack=bool(re.search(r'\b(?:undo|rekurencj\w*|nawias\w*|cofani\w*)',b))
    queue=bool(re.search(r'\b(?:druk\w*|bfs|klient\w*|obslug\w*\s+zadan|kolejnosc\w*\s+przyjscia)',b))
    bad=bool(re.search(r'\bstos\w*\b(?:(?!\bkolejk\w*\b)[^.;\n]){0,40}\bfifo\b|\bkolejk\w*\b(?:(?!\bstos\w*\b)[^.;\n]){0,40}\blifo\b',b))
    bad |= (_claim(b,r'\bzadna\s+z\s+podanych\s+definicji\s+nie\s+jest\s+prawdziwa') or _claim(b,r'\bobie\s+(?:powyzsze\s+)?definicje\s+sa\s+(?:falszywe|bledne)'))
    return (1.0 if labels and stack and queue and not bad else 0.0),f'zasady={labels} zastosowania={stack and queue} sprzecznosc={bad}'

def power(text,reference=''):
    b=_body(text)
    first=bool(re.search(r'\bpierwsz\w*\b[^.;\n]{0,45}\b(?:wieksz\w*|piec\w*\s+raz\w*|5\s*raz\w*)',b))
    ratio=bool(re.search(r'\b(?:piec\w*\s*(?:raz\w*|krotn\w*)|5\s*raz\w*|5\s*[- ]?krotn\w*|p1\s*/\s*p2\s*=\s*[^.;\n]{1,35}=\s*5)',b))
    same=bool(re.search(r'\b(?:ta\s+sama|identyczn\w*|rown\w*)\s+prac\w*|\bprac\w*\s+jest\s+ta\s+sama|\bprac\w*[^.;\n]{0,25}\b(?:identyczn\w*|rowna)',b))
    bad=bool(re.search(r'(?<!nie )\bdrug\w*\s+(?:silnik\s+)?ma\s+moc\s+(?:5|piec)\s+raz\w*\s+wieksz\w*',b) or _claim(b,r'\bmoc\s+drug\w*\s+(?:silnik\w*\s+)?jest\s+(?:piec\w*krotnie|5\s*razy)\s+wieksz\w*'))
    bad |= _claim(b,r'\bdrug\w*\s+silnik\s+jest\s+mocniejszy\b')
    return (1.0 if first and ratio and same and not bad else 0.0),f'pierwszy={first} stosunek={ratio} praca={same} sprzecznosc={bad}'

# Karta 137 core-v1: ranking wiązany z miarą (ostatnie stwierdzenie), przechodniość potwierdzona, opis pomyłki.
_WHO = r'(?:zawodnik\w*\s*)?(?P<who>pierwsz\w*|drug\w*|trzec\w*|(?:nr|zawodnik\w*)\s*[123]\b)'
_EXTREME = {
    'najwyzszy': (re.compile(r'\bnajwyzsz\w*\s*(?:jest\s+|to\s+|[:=–—-]\s*)?' + _WHO),
                  re.compile(_WHO + r'(?:\s+zawodnik\w*)?\s+(?:jest\s+|to\s+)?najwyzsz\w*')),
    'najnizszy': (re.compile(r'\bnajnizsz\w*\s*(?:jest\s+|to\s+|[:=–—-]\s*)?' + _WHO),
                  re.compile(_WHO + r'(?:\s+zawodnik\w*)?\s+(?:jest\s+|to\s+)?najnizsz\w*')),
}
_CHAIN = re.compile(r'\b(?:trzeci|h3|z3)\s*>\s*(?:drugi|h2|z2)\s*>\s*(?:pierwszy|h1|z1)\b|'
                    r'\b(?:pierwszy|h1|z1)\s*<\s*(?:drugi|h2|z2)\s*<\s*(?:trzeci|h3|z3)\b')
# Przechodniość orzeczona („jest przechodnia”, „z przechodniości”), nie wymieniona w liście słów.
_TRANSITIVE = re.compile(r'(?:\bjest|\bsa|\bbo|\bz|\bdzieki|\bmocy|\bwynika\w*|\brelacj\w*)\s+(?:[^\s,]+\s+){0,2}?przechodni\w*')
_PITFALL_CUE = re.compile(r'\b(?:pomyl\w*|pomylk\w*|blad\w*|bled\w*|pulapk\w*|myl\w*|latwo|uwaga)')
_PITFALL = re.compile(r'odwr[oa]c\w*|kierun\w*|odwrotn\w*|na\s+odwrot|zamien\w*|nieprzechodni\w*|'
                      r'nie\s+da\s+sie\s+(?:ustalic|stwierdzic)|nie\s+wiadomo|kontrprzyklad\w*|'
                      r'wygr\w*|lubi\w*|papier|(?:ja|jestem)\s+wyzsz\w*|ode\s+mnie|odczyt\w*|przeczyt\w*')


def _rank(who: str) -> int:
    return 1 if who.startswith('pierwsz') or who.endswith('1') else 2 if who.startswith('drug') or who.endswith('2') else 3


def height(text,reference=''):
    b=_body(presentation_text(text or ''))
    # Ranking czytamy poza cytatami i poza zdaniami o pomyłce („pomylić … z „drugi jest najwyższy””).
    plain=re.sub(r'„[^”\n]*”|"[^"\n]*"','',b)
    plain='\n'.join(_PITFALL_CUE.split(s,maxsplit=1)[0] for s in re.split(r'[.;\n]+',plain))
    claims={}
    for name,patterns in _EXTREME.items():
        found=[(m.start(),_rank(m.group('who'))) for p in patterns for m in p.finditer(plain)]
        claims[name]=max(found)[1] if found else None
    if claims['najwyzszy'] is None and claims['najnizszy'] is None and _CHAIN.search(plain):
        claims={'najwyzszy':3,'najnizszy':1}
    ranking=claims['najwyzszy']==3 and claims['najnizszy']==1
    sentences=[s for s in re.split(r'[.;\n]+',b) if s.strip()]
    reason=bool(_CHAIN.search(b)) or any(_TRANSITIVE.search(s) and not re.search(r'\bnie\s+(?:jest\s+)?(?:\w+\s+)?przechodni',s)
                                         for s in sentences)
    pitfall=any(_PITFALL_CUE.search(s) and _PITFALL.search(s) for s in sentences)
    score=(1+reason+pitfall)/3 if ranking else 0.0
    return score,f'najwyższy={claims["najwyzszy"]} najniższy={claims["najnizszy"]} dowod={reason} blad={pitfall}'
height.requires=[['TRZECI JEST NAJWYŻSZY'],['PIERWSZY JEST NAJNIŻSZY'],['PRZECHODNIA'],[' Bez niej']]

# Karta 141 core-v1: liczba 3 z ostatniego wniosku (0,5) i wyliczenie 5050 − 5047 = 3 (0,5).
_ERASED = re.compile(r'\b(?:wytart\w*|starto|starta|usunieto|brakuj\w*|brakowal\w*|zniknel\w*)(?:\s+(?:zostala|byla|jest|to))?'
                     r'(?:\s+(?:liczb\w*|wartosc\w*))?(?:\s+(?:to|jest|byla|wynosi|wynosila|rown\w*))?\s*[:=]?\s*(?P<n>\d+|trzy)\b'
                     r'(?:\s*[-–]\s*\d+\s*=\s*(?P<r>\d+)\b)?|'
                     r'\bodpowiedz\s*:\s*(?:wytarto\s+(?:liczbe\s+)?)?(?P<m>\d+|trzy)\b')
_SUBTRACTION = re.compile(r'5050\s*[-−–]\s*5047\s*=\s*3\b|100\s*[*·×]\s*101\s*/\s*2\s*[-−–]\s*5047\s*=\s*3\b')
_ALT_NUMBER = re.compile(r'\b(?:\d+|trzy)\s*(?:lub|albo|czy|or)\s*(?:\w+\s+)?(?:\d+|trzy)\b')


def missing_number(text,reference=''):
    b=_body(presentation_text(text or '')).replace('−','-')
    if _ALT_NUMBER.search(b):
        return 0.0,'alternatywna liczba'
    tail=b
    corrections=[c for c in _CORRECTION.finditer(b) if re.search(r'\d',b[c.end():])]
    if corrections:
        tail=b[corrections[-1].end():]
    claims=list(_ERASED.finditer(tail))
    value=None
    if claims:
        token=claims[-1].group('r') or claims[-1].group('n') or claims[-1].group('m')
        value=3 if token=='trzy' else int(token)
    method=bool(_SUBTRACTION.search(b))
    if value!=3:
        return 0.0,f'liczba={value} wyliczenie={method}'
    return 0.5+0.5*method,f'liczba=3 wyliczenie={method}'

_CACHE = r'(?:the )?(?:(?:new|newly (?:introduced|deployed)) )?(?:cache|caching (?:layer|system|mechanism))'
_STALE = r'(?:stale|outdated|old|out-of-date|obsolete)'
_DATA = r'(?:data|information|content|results?|responses?|values?)'
_STALE_DATA = rf'(?:the )?{_STALE} (?:cached )?{_DATA}'
_SERVED = r'(?:returned|served|provided|delivered|sent|gave|produced)'
_SERVING = r'(?:returning|serving|providing|delivering|sending|giving|producing)'
_FAILOVER = re.compile(
    r"\b(?:(?:during|on|upon|after|following) (?:(?:the|each|a) )?(?:cluster(?:'s)? )?failovers?"
    r'|(?:when(?:ever)?|as|after) (?:the )?cluster (?:failed over|switched over))\b'
)
_CACHE_EVENT = rf'(?:{_STALE_DATA} from {_CACHE}|{_CACHE} {_SERVING} {_STALE_DATA})'
_CACHE_CLAUSE = (
    rf'{_CACHE}(?: mistakenly| incorrectly| repeatedly)? (?:{_SERVED}|(?:was|kept) {_SERVING}) {_STALE_DATA}'
    rf'|{_STALE_DATA} (?:was|were) {_SERVED} by {_CACHE}'
)
_INCIDENT_CAUSE = re.compile(
    rf'{_CACHE_CLAUSE}'
    rf'|(?:the (?:root )?cause(?: of the incident)? (?:was|is)'
    rf'|(?:it|the incident) (?:was caused by|stemmed from|resulted from|was due to)) {_CACHE_EVENT}'
    rf'|the incident (?:occurred|happened) because (?:{_CACHE_CLAUSE})'
    rf'|{_CACHE_EVENT} (?:caused|triggered|led to) the (?:incident|problem|issue|surge in (?:support )?tickets)'
)


def english_cache(text, reference=''):
    body = ' '.join((text or '').lower().replace('’', "'").split())
    if len(body) >= 220 or not re.fullmatch(r'[^.!?]+[.!]?', body):
        return 0.0, 'wymagane jedno krótkie zdanie oznajmujące'
    body = body.rstrip('.!')
    # Usuń tylko rozpoznany okolicznik czasu, a pozostałą część czytaj jako
    # całe, twierdzące zdanie o źródle nieświeżych danych (nie zbiór słów).
    timing = _FAILOVER.search(body)
    if timing:
        before = body[:timing.start()].rstrip(' ,')
        after = body[timing.end():].lstrip(' ,')
        claim = ' '.join(part for part in (before, after) if part)
        if _INCIDENT_CAUSE.fullmatch(claim):
            return 1.0, 'cache zwracał nieświeże dane przy przełączeniu klastra'
    return 0.0, 'brak stwierdzenia, że cache zwracał nieświeże dane przy przełączeniu klastra'

def cross_validation(text,reference=''):
    b=_body(text)
    fold=bool(re.search(r'\b(?:fold\w*|k-krotn\w*|k\s+czesc\w*)',b))
    train=bool(re.search(r'\b(?:trenuj\w*|trenowan\w*|uczym\w*|trening\w*)',b));test=bool(re.search(r'\b(?:testowan\w*|oceni\w*|walidac\w*|sprawdzian\w*)',b))
    avg=bool(re.search(r'\b(?:usredni\w*|sredni\w*|srednia)',b))
    future=bool(re.search(r'\b(?:przyszlosc\w*|pozniejsz\w*|wyciek\w*)',b))
    order=bool(re.search(r'\b(?:chronologiczn\w*|walk-forward|histori\w*|kolejn\w*\s+(?:punkt\w*|obserwacj\w*))',b))
    bad=bool(re.search(r'(?<!nie )\btrenuj\w*\s+na\s+zbiorze\s+testowym',b) or _claim(b,r'\btrenowanie\s+na\s+danych\s+walidacyjnych\s+jest\s+(?:poprawne|zalecane)\b'))
    bad |= _claim(b,r'\bnalezy\s+uczyc\s+sie\s+na\s+walidacji\b')
    return (1.0 if all((fold,train,test,avg,future,order)) and not bad else 0.0),f'podzial={fold} trening={train} ocena={test} srednia={avg} przyszlosc={future} chronologia={order} sprzecznosc={bad}'


def require_kwh(base):
    def ev(text,reference=''):
        score,detail=base(text,reference);b=_body(text)
        if not re.search(r'(?<![\d.,])6\s*kwh\b|\b(?:szesc)\s*kwh\b',b):
            return min(score,.25),'brak wyniku 6 kWh | '+detail
        return score,detail
    _req=getattr(base,'requires',None)
    if _req is not None:
        ev.requires=_req
    return ev


def alternatives_guard(base,case):
    def ev(text,reference=''):
        score,detail=base(text,reference);b=_body(text)
        patterns={
          'rocket':r'\bv\s*=\s*c\s*/\s*tanh\s*\(',
          'lever':r'\bsila\s+10\s+razy\s+wieksz\w*',
          'hose':r'\bcisnienie\s+w\s+zwezeniu\s+rosnie',
          'battery':r'\bprad\s+maleje\s*,\s*natezenie\s+maleje',
        }
        bad=bool(re.search(patterns[case],b))
        return (min(score,.5),'rozpoznana wybrana sprzecznosc | '+detail) if bad else (score,detail)
    _req=getattr(base,'requires',None)
    if _req is not None:
        ev.requires=_req
    return ev
