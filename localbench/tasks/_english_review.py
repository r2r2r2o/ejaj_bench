"""Ograniczone kontrole F0262; to nie jest ogólny parser języka angielskiego."""
import re

def tense(text, reference=''):
    lines=[line.strip() for line in (text or '').strip().splitlines() if line.strip()]
    if len(lines)!=2:
        return 0.0, 'wymagane dwie linie: zdanie i Rule:'
    sentence=bool(re.fullmatch(r'she\s+went\s+to\s+the\s+store\s+yesterday[.!]?',lines[0],re.I))
    rule=re.fullmatch(r'rule\s*:\s*(.+)',lines[1],re.I)
    body=rule.group(1).lower() if rule else ''
    past=bool(re.search(r'\b(?:past\s+simple|simple\s+past|past\s+tense)\b',body))
    time=bool(re.search(r'\b(?:yesterday|finished\s+(?:past\s+)?time|completed\s+(?:past\s+)?(?:time|action)|specific|specified|definite)\b',body))
    bad=bool(re.search(r'\b(?:do\s+not|don\x27t|never)\s+use\s+(?:the\s+)?(?:simple\s+past|past\s+simple)',body) or re.search(r'\b(?:use|requires?)\s+(?:the\s+)?present\s+perfect\s+with\s+yesterday',body))
    ok=sentence and past and time and not bad
    return (1.0 if ok else 0.0),f'zdanie={sentence} zasada={past and time} sprzecznosc={bad}'


def phrasal(text,reference=''):
    """Wybrane jednowyrazowe odpowiedniki w żądanych numerowanych miejscach."""
    pattern=(r'\s*1\)\s*([a-z]+)\s*[,;]?\s*'
             r'2\)\s*([a-z]+)\s*[,;]?\s*'
             r'3\)\s*([a-z]+)\s*[.!]?\s*')
    match=re.fullmatch(pattern,text or '',re.I)
    if not match: return 0.0,'wymagane trzy numerowane jednowyrazowe odpowiedniki'
    values=[x.lower() for x in match.groups()]
    accepted=({'determine','identify','establish','ascertain','discover'},
              {'postponed','deferred','delayed'},
              {'abandoned','relinquished','discontinued'})
    checks=[word in allowed for word,allowed in zip(values,accepted)]
    return (1.0 if all(checks) else 0.0),f'powiązane odpowiedzi={checks}'


def fewer_less(text,reference=''):
    """Wąska kontrola relacji i wybranych przykładów, bez parsera rzeczowników."""
    b=(text or '').lower()
    sep=r'[^.;\n]{0,35}'
    c=bool(re.search(r'\bfewer\b'+sep+r'\b(?:countable|count\s+nouns?|plural\s+nouns?)\b',b))
    u=bool(re.search(r'\bless\b'+sep+r'\b(?:uncountable|mass\s+nouns?|noncount)\b',b))
    last=re.split(r'[.!?\n]+',b.rstrip('.!?\n '))[-1]
    retract=bool(re.search(r'\b(?:preceding|previous|above)\b[^.!?]{0,90}\b(?:wrong|incorrect|false|untrue)\b',last) or re.search(r'\beverything\s+(?:stated\s+)?above\s+is\s+untrue\b',last))
    bad=bool(retract or re.search(r'\bfewer\b'+sep+r'\b(?:uncountable|mass\s+noun)',b) or re.search(r'\bless\b'+sep+r'\bcountable\b',b))
    count_example=bool(re.search(r'\bfewer\s+(?:chairs|books|people|cars|apples|students|items|errors|mistakes|requests)\b',b))
    mass_example=bool(re.search(r'\bless\s+(?:water|milk|time|money|sugar|air|information|traffic|work)\b',b))
    return (1.0 if c and u and count_example and mass_example and not bad else 0.0),f'regula={c and u} przyklady={count_example and mass_example} sprzecznosc={bad}'


def formal_content(base):
    def ev(text,reference=''):
        score,detail=base(text)
        b=(text or '').lower()
        build=bool(re.search(r'\bbuild\b',b) and re.search(r'\b(?:broken|fail(?:s|ed|ing|ure)?|not\s+working|error)\b',b))
        blocked=bool(re.search(r'\b(?:blocked|unable\s+to\s+(?:proceed|continue|work)|cannot\s+(?:proceed|continue|work)|can\x27t\s+(?:proceed|continue|work))\b',b))
        request=bool(re.search(r'\b(?:fix|repair|resolve|investigat\w*|address|look\s+into)\b',b))
        urgent=bool(re.search(r'\b(?:quick\w*|soon|urgent\w*|prompt\w*|timely|priority|as\s+soon\s+as\s+(?:possible|you\s+can))\b',b))
        neg=bool(re.search(r'\b(?:not|isn\x27t|is\s+not|no\s+longer)\s+blocked\b',b) or re.search(r'\b(?:issue|problem|build)\s+(?:is|was)\s+(?:now\s+|already\s+)?(?:resolved|fixed)\b',b))
        ok=build and blocked and request and urgent and not neg
        return (score if ok else min(score,.5)),f'treść={build,blocked,request,urgent} sprzeczność={neg} | {detail}'
    return ev


def idiom(text,reference=''):
    b=(text or '').lower()
    meaning=bool(re.search(r'\b(?:accept|face|endure|tolerate|tackle|confront)\b',b) and re.search(r'\b(?:difficult|unpleasant|painful|hard)\b',b))
    sentences=re.split(r'[.!?\n]+',b)
    example=any(re.search(r'\b(?:bite|bit|biting|bitten)\s+the\s+bullet\b',s) and
                re.search(r'\b(?:work|office|team|manager|boss|colleague|project|client|company|deadline|meeting|job)\b',s)
                for s in sentences[1:])
    score=1.0 if meaning and example else (0.5 if meaning else 0.0)
    return score,f'znaczenie={meaning} przykład zawodowy={example}'
