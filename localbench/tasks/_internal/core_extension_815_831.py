"""Rubryki kanału B dla partii core-v1 815–831."""

import re

from localbench.tasks._internal import main_explanations, shard05_review
from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.single_answer import single_answer

_SUPERSCRIPTS = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')


def _zeros(body, scale, other):
    """Ostatnia liczba zer przypisana do skali: `DŁUGA: 12` albo „w długiej bilion ma 12 zer”."""
    values = re.findall(rf'\b(?:{scale})\w*\b(?:(?!\b(?:{other})|\d)[^.;\n]){{0,45}}?'
                        r'(?::|=|(?<!nie )\bma\b|\bto\b|\bwynosi\b|\boznacza\b)[\s*]*'
                        r'(?:10\s*\^\s*\{?\s*)?(\d+)', body)
    return int(values[-1]) if values else None


def large_numbers(text, _ref=''):
    body = _text(re.sub(r'(?<=10)[⁰¹²³⁴⁵⁶⁷⁸⁹]+', lambda m: '^' + m[0].translate(_SUPERSCRIPTS), text or ''))
    long, short = _zeros(body, 'dlug|polsk', 'krotk|amerykan'), _zeros(body, 'krotk|amerykan', 'dlug|polsk')
    source = _has(body, r'\bbill?ion\w*[^.;\n]{0,60}\bmiliard|\bmiliard\w*[^.;\n]{0,60}\bbill?ion|'
                        r'\b(?:to samo|ta sama|jedno|identyczn\w*)\s+(?:slowo|nazwa|termin)|'
                        r'\bmyl(?:eni|on|i|a)\w*[^.;\n]{0,40}\bskal')
    source &= not _asserts(body, r'\bbillion\w*\W+(?:to|jest|oznacza)\s+(?:nasz\s+|polski\s+)?bilion\b')
    return _score(dluga=long == 12, krotka=short == 9, zrodlo=source and long != short)


_AMOUNT = r'\d+(?:\.\d+)?(?!\s*%|\d)'


def third_salary(text, _ref=''):
    body = re.sub(r'\\mathbf|\\text(?:bf)?|\\[,;! ]|[{}$*]', lambda m: ' ' if m[0] in ('\\,', '\\ ', '\\;') else '',
                  _text(text).replace('{,}', ','))
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))', '', body).replace('−', '-')
    body = re.sub(r'(?<=\d),(?=\d)', '.', body)
    if _has(body, r'\bnie (?:da sie|mozna|sposob)\s+(?:\w+\s+)?(?:obliczyc|policzyc|ustalic|wyznaczyc)'):
        return 0.0, 'odmowa podania wyniku'
    values = []
    for clause in re.split(r'\n|;|\.(?=\s|$)', body):
        for match in re.finditer(r'\btrzeci\w*', clause):
            if re.search(r'\b(?:i|oraz|plus)\s+$', clause[:match.start()]):
                continue  # „pierwszy i trzeci razem”
            tail = re.split(r'\b(?:pierwsz|drug|trzeci)\w*', clause[match.end():])[0]
            tail = re.sub(rf'\bnie\s+(?:\w+\s+)?{_AMOUNT}', '', tail)
            tail = tail.rsplit('=', 1)[-1]
            tail = re.sub(rf'{_AMOUNT}(?:\s*(?:zl)?\s*[-+]\s*\(?{_AMOUNT}\)?)+', '', tail)
            if found := re.search(_AMOUNT, tail):
                values.append(float(found[0]))
    if not values:
        from localbench.tasks import number_is
        return single_answer(number_is(3900.0, tol=0.5))(text)  # wynik bez nazwania osoby
    return float(abs(values[-1] - 3900) <= 0.5), f'pensja trzeciego: {values[-1]:g}'


def _concepts(text):
    """Znormalizowana treść albo pusty napis, gdy odpowiedź jest tylko listą haseł."""
    body = re.sub(r'\b(np|tzn|tzw|itp|ok|r|m\.in)\.', r'\1', _text(text))
    words = re.findall(r'\w+', body)
    return '' if len(words) <= 20 and body.count(',') * 3 >= len(words) else body


def _together(body, *groups):
    """Wszystkie pojęcia w jednym zdaniu; kolejność i odmiana są dowolne."""
    return any(all(_has(sentence, group) for group in groups)
               for sentence in re.split(r'(?<=[.!?;])\s+|\n+', body))


def salted_password(text, _ref=''):
    body = _concepts(text).strip()
    start = r'\A[\s*_`]*(?:odpowiedz\s*:\s*)?[*_]*'
    if _has(body, start + r'tak\b'):
        return 0.0, 'odpowiedź „tak”'
    answer = _has(body, start + r'nie\b')
    weak = _together(body, r'hasl|qwerty123|\bsol',
                     r'od?gad|zgad|slownik|popularn|przewidywaln|slab|zlam|lama|padnie|\bprob|wytypow|\bpierwsz')
    weak &= not _has(body, r'uniemozliwia\w* (?:od?gad|zgad|zlam)|nie (?:da sie|mozna|zostanie|bedzie mozna)(?: juz)? (?:od?gad|zgad|zlam)')
    return _score(odpowiedz=answer, powod=answer and weak)


def goedel_meaning(text, _ref=''):
    body = _concepts(text)
    overreach = _has(body, r'geometri\w* euklidesow\w*[^.;\n]{0,40}nierozstrzyg|nawet bez arytmetyk|teorie[^.;\n]{0,30}sa sprzeczne')
    system = _has(body, r'niesprzeczn|spojn') and _has(body, r'arytmetyk') and _has(body, r'system|teori|aksj?om')
    incomplete = _has(body, r'\bniezupeln(?:y|a|e|ych|ego|ej)\b|nie (?:jest|sa|bedzie|moze byc) zupeln') or _together(
        body, r'\bzda(?:n|ni\w*)\b|\bprawd\w*|\bformul', r'nieudowadnialn|niedowodliw|nierozstrzyg|niezalezn|bez (?:dowodu|rozstrzyg)|'
        r'\bnie\b[^.;\n]{0,40}(?:udowodn|dowie|dowod|rozstrzyg|obali|wykaz)')
    incomplete &= not _has(body, r'kazde prawdziwe zdanie (?:da sie|mozna)')
    denied = re.search(r'\bnie\b[\s*_]*(?:wynika|znaczy|oznacza|dowodzi|swiadczy|mowi)\b(.{0,420})', body, re.S)
    limits = bool(denied) and _has(denied[1], r'wzgledn|relatywi|niepewn|punktu widzenia|watpliw|podwaz')
    limits |= _together(body, r'wzgledn|relatywi|niepewn|\bpewnosc', r'bledn|falszyw|mylny|nieuprawn|nienarusz|nadinterpret')
    limits &= not _has(body, r'(?:udowodnil|pokazal|wykazal)\w*,? ze (?:matematyka jest niepewna|prawda jest wzgledna)')
    return _score(warunki=system and not overreach, niezupelnosc=incomplete, brak_wniosku=limits)


_MONTHS = {5: 'maja', 7: 'lipca', 8: 'sierpnia', 10: 'pazdziernika', 11: 'listopada'}
_ROMAN = {'v': 5, 'vii': 7, 'viii': 8, 'x': 10, 'xi': 11}


def _date(day, month, year=None):
    numeric = rf'0?{day}\s*\.\s*0?{month}'
    tail = rf'\s*\.?\s*{year}\b' if year else ''
    return rf'(?<!\d)(?:0?{day}\s+{_MONTHS[month]}|{numeric}){tail}'


def historical_dates(text, _ref=''):
    body = re.sub(r'(?<=\d)\s+(viii|vii|xi|x|v)(?=\s+\d{4})', lambda m: f' {_MONTHS[_ROMAN[m[1]]]}', _text(text))
    body = re.sub(r'\bn\.\s*st\.', 'nowy styl', re.sub(r'\bst\.\s*st\.', 'stary styl', body))
    parts = _parts(body)
    if not all(parts.get(name) for name in 'abcd'):
        parts = dict.fromkeys('abcd', body)
    old, new = _date(25, 10), _date(7, 11)
    julian, gregorian = r'julian|star\w* styl', r'gregorian|now\w* styl'
    d = re.sub(r'\br\.', 'r', parts['d'])
    # Data musi stać przy swoim kalendarzu; odwrócone przypisanie nie jest wyjaśnieniem.
    clauses = re.split(r'[,;=/\n]|\.(?=\s|$)|\bczyli\b|\ba\b|\((?=\d)|(?<!byl)(?<!bylo) to\b', d)
    pairs = {(name, style) for clause in clauses for name, date in (('old', old), ('new', new))
             for style, stem in (('j', julian), ('g', gregorian)) if _has(clause, date) and _has(clause, stem)}
    calendars = bool(pairs & {('old', 'j'), ('new', 'g')}) and not pairs & {('old', 'g'), ('new', 'j')}
    return _score(konstantynopol=_has(parts['a'], _date(29, 5, 1453)),
                  kolumb=_has(parts['b'], _date(12, 10, 1492)) or _has(parts['b'], _date(3, 8, 1492)),
                  wojna=_has(parts['c'], _date(28, 7, 1914)),
                  rewolucja=_has(d, r'1917') and (_has(d, old) or _has(d, new)),
                  kalendarze=calendars)


def word_boundaries(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'podciag|\bsrod(?:ku|ek)|w obrebie|dluzsz\w* (?:slow|wyraz)|pasuje (?:do|tez|takze)|wewnatrz|fragment|czesci\w*|bez granic|ciag\w* (?:znak|liter)|'
                           r'(?:dowoln|kazd)\w* (?:miejsc|wystap)|nie (?:zna|wie|wymaga|sprawdza)\b|'
                           r'(?:takze|tez|rowniez)\s+(?:w|z)?\s*`')
    boundary = bool(body) and _has(text or '', r'\\b') and not _has(text or '', r'`\\B`[^.;\n]{0,60}granic|\\b`? to (?:znak )?spacj')
    difference = _has(body, r'podkresl|cyfr|ascii|unicode|diakryt|polsk\w* (?:liter|znak)|lacznik|myslnik|apostrof|'
                            r'lookaround|lookahead|lookbehind|asercj|token|spacj|bial\w* znak|interpunkc')
    return _score(mechanizm=mechanism, granica=boundary, roznice=difference and boundary)


def decision_explanation(text, _ref=''):
    body = _concepts(text)
    method = _has(body, r'\bcech|czynnik|zmienn|atrybuc|\bshap\b|\blime\b|\bpowod(?:y|ow|ami)\b|musialoby|kontrfakt|'
                        r'\bregul|\bwklad|\budzial|interpretowaln')
    method &= not _has(body, r'nie da sie podac|nie trzeba niczego wyjasn')
    limit = _has(body, r'przybliz|naslad|upraszcz|zawie(?:sc|dzie)|niestabil|niepeln|przypadkow|(?:rozne|inne) udzial|'
                       r'(?:moze|moga|bywa\w*) (?:sie |byc )?(?:zmien|rozni|bledn|myla)|'
                       r'\bnie\b[^.;\n]{0,60}(?:przyczyn|powoduj|odpowiada|rzeczywist|gwaran)|a nie[^.;\n]{0,30}(?:swiat|rzeczywist)')
    limit &= not _has(body, r'(?<!nie )dowodzi, ze|w pelni wiarygodn|zawsze wiernie|pewniejsza jest przyczyna|obiektywnym dowodem')
    return _score(metoda=method, granica=limit)


def quantization(text, _ref=''):
    parts = _parts(_concepts(text))
    a, b, c, d = (parts.get(name, '') for name in 'abcd')
    meaning = _has(a, r'mniejsz|mniej|nizsz|obniz|zmniejsz|zaokragl|mapuj|zastep|zamien|kompres|przybliz|\bmal\w* (?:liczb|precyz)')
    bits = _has(a, r'(?<![\d,.])4(?:[.,]\d+)?(?:\s*[-–]\s*\d(?:[.,]\d+)?)?[\s*-]*bit|\bczter\w+ bit') and not _has(
        a, r'4\s*bajt|usuwa\w*[^.;\n]{0,20}warstw')
    nonlinear = _has(b, r'poziom|wartosc|odstaj|outlier|kumul|nielini|nie (?:\w+ )?linio|wykladnicz|narasta|zaokragl|zakres|przedzial|bled\w*[^.;\n]{0,60}warstw')
    nonlinear &= not _has(b, r'dokladnie proporcjonaln')
    size = _has(c, r'(?<![\d,.])(?:3[.,]5|3[.,]2[56]|4(?:[.,][0-5]\d*)?)[\s*]*(?:gb|gib)\b') and not _has(
        c, r'(?<![\d,.])(?:28|7|14)[\s*]*gb\b')
    mixed = _has(d, r'miesza|dokladniej|rozn\w* (?:precyz|tensor|blok|warstw)|(?:wiecej|wyzsz\w*|6)[^.;\n]{0,15}(?:bit|precyz)') or (
        _has(d, r'jakosc') and _has(d, r'rozmiar|\bmal\w*|mniejsz|plik|polow|miejsc|pamiec'))
    mixed &= not _has(d, r'jakosc identyczn')
    return _score(kwantyzacja=meaning and bits, q2=nonlinear, rozmiar=size, kompromis=mixed)


def incremental_load(text, _ref=''):
    body = _concepts(text)
    denied = _has(body, r'duplikatow nie ma|nie ma duplikatow|ladunek jest idempotentny')
    duplicates = _together(body, r'dopis|pojawia|wstaw|insert|doklej|dodaw|dodaj|tworz|pobier|pobra|wpad|trafi|zaladow|laduj',
                           r'kopi|wersj|kolejn|ponown|drugi|dwa razy|dwukrot|podwoj|nowy|osobn|dwoch|kilka|duplik|obok|zamiast|'
                           r'wielokrot|kazdym razem|powtorz')
    repeat = _together(body, r'powtor|ponow|drugi|znacznik|watermark|\bokno|zakres|granic|przebieg',
                       r'\bpust|\bzero\b|\bnic\b|niczego|nie (?:mial|bylo|znalaz|dowod|jest dowod|potwierdz)|przesun|nowsz')
    repair = _has(body, r'\bmerge\b|\bupsert|deduplik|on conflict')
    return _score(duplikaty=duplicates and not denied, powtorzenie=repeat and not denied, naprawa=repair)


def duplicated_records(text, _ref=''):
    body = _concepts(text)
    both = (_has(body, r'trening|\bucz(?:a|e)|\buczen') and _has(body, r'\btest|\btesc|walidac')) or _has(
        body, r'\b(?:obu|obie|obydwu|roznych) (?:czesci|zbior|stron)')
    effect = _has(body, r'zawyz|(?:za|zbyt) (?:wysok|optymist|dobr)|zapamiet|przypomin|wyciek|przeciek|rozpozna|odtwarza|'
                        r'\bpamiec|widzial')
    grouping = _has(body, r'(?:usun|scal|odfiltr|polacz|wykry)\w*[^.;\n]{0,40}(?:duplik|kopi|powtorz|podobn|identyczn)|zdeduplik|deduplik|'
                          r'grup|(?:wylacznie|calosci|tylko)[^.;\n]{0,15}\bjedn|\bjedn(?:ej|ym) (?:czesci|zbior)|wedlug (?:obiekt|klient|pacjent|osob)')
    grouping &= not _has(body, r'powielic rekord|rozwiazaniem jest losowy podzial')
    return _score(przeciek=both and effect and not _has(body, r'duplikaty nie wplywaja'), podzial=grouping)


def single_metric(text, _ref=''):
    body = _concepts(text)
    if _has(body, r'mozna od razu podniesc prog|to falszywy alarm'):
        return 0.0, 'zgoda na podniesienie progu bez sprawdzenia'
    counts = _together(body, r'liczb|\bile\b|\bilu\b|licznik|bezwzgl|wielkosc|\bmal|\bduz|surow',
                       r'bled|zadan|zdarzen|mianownik|\bprob|ruch|wolumen')
    definition = _together(body, r'definicj|klasyfik|logowan|loguj|instrument|etykiet|zbieran|zliczan|(?:liczy|zalicza|oznacza)\w* jako|uznaj\w* za',
                           r'zmien|zmian|porown|wyklucz|wersj|zweryf|\bczy\b|zacz')
    definition &= not _has(body, r'definicja bledu nie ma znaczenia')
    scope = _has(body, r'endpoint|uzytkownik|klien[tc]|uslug|segment|sciezk|region|podstron')
    return _score(liczebnosc=counts, pomiar=definition, zakres=scope)


def removed_cache(text, _ref=''):
    body = _concepts(text)
    shield = _has(body, r'odciaz|odpowiadal|obciazyl\w* baz|oslon|chron|przejmow|amortyz|zdejmow|pelny ruch|nie docier|pochlani|dostala cal|pomniejszon|zatka|od nowa|'
                        r'(?:cal[ay]|caly|kazde|wszystk\w*|niemal)[^.\n]{0,75}(?:baz|do niej)') and _has(body, r'\bbaz')
    shield &= not _has(body, r'cache (?:byl zbedny|obciazal baze)')
    environment = _together(body, r'\btest|\btesc', r'\bmal|mniej|niewiel|znikom|kilk|\binn|brak|zapas|ulamek|'
                                                   r'nie (?:mial|bylo|odwzor|odtwarz|odpowiad)')
    environment &= not _has(body, r'(?:identyczn|taki sam|taka sam)\w* (?:ruch|skal)')
    check = _has(body, r'obciazeniow|wydajnosc|kanark|\b1\s*%|stopniow|trafien|hit rate|czesci ruchu')
    return _score(oslona=shield, srodowisko=environment, sprawdzenie=check)


def llama_license(text, _ref=''):
    body = _concepts(text)
    if _has(body, r'apache[^.;\n]{0,25}(?:zabrania|zakazuje)[^.;\n]{0,20}komercyjn|licencje sa identyczne|'
                  r'llama[^.;\n]{0,30}na wszystko bez'):
        return 0.0, 'fałszywy opis licencji'
    threshold = _has(body, r'700\s*(?:mln|milion|m\b)') and _has(body, r'zgod|licencj|umow|wystap')
    policy = _has(body, r'acceptable use|(?:zasad|polityk)\w* (?:\w+ )?uzy[ct]|(?:zakazan|zabronion)\w* (?:zastosowan|uzyc)')
    label = _has(body, r'built with[^.;\n]{0,12}llama|llama[^.;\n]{0,25}nazw')
    training = _has(body, r'nie (?:wolno|mozna)[^.;\n]{0,70}(?:model|llm)|zakaz[^.;\n]{0,60}(?:trenow|ulepsz)')
    differences = sum((_has(body, r'patentow'), _has(body, r'permisywn|open source|dowoln|nie ogranicza|bez ograniczen'),
                       threshold, policy, label, training))
    limitation = threshold or policy or label or training
    return (min(differences, 2) + limitation) / 3, f'różnice={differences}, ograniczenie={limitation}'


def temperature(text, _ref=''):
    body = _concepts(text)
    scaling = _together(body, r'logit|rozklad|prawdopodob|szans|softmax',
                        r'skal|dziel|splaszcz|wyostrz|ksztalt|wyzsz|nisk|reguluj|wieksz|wyrown|\bostr|wzmacn|zmienia') or _has(body, r'e\^\{?z')
    scaling &= not _has(body, r'temperatura (?:zmienia wiedze|okresla maksymalna dlugosc)')
    nondeterminism = _has(body, r'batch|\bgpu\b|zmiennoprzec|zaokragl|remis|numeryczn|rownoleg|wspolbiez|kolejnosc')
    nondeterminism &= not _has(body, r'zawsze (?:sa identyczne|gwarantuje identyczn|daje to samo)')
    control = _has(body, r'gramaty|schema|grammar|walid|\btop[-_ ][pk]\b|dekodowani\w* ograniczon')
    control &= not _has(body, r'gwarantuje sama niska|nie da sie[^.;\n]{0,30}wymus|format jest zawsze poprawny')
    return _score(rozklad=scaling, zero=nondeterminism, ograniczenie=control)


RUBRICS = {
    'crypto-pulapka-sol-sila': (salted_password, 'crypto:salt-does-not-stop-online-guessing-v1'),
    'fil-u-godel-znaczenie': (goedel_meaning, 'philosophy:incompleteness-conditions-and-nonconsequences-v1'),
    'wiedza-v-daty': (historical_dates, 'knowledge:four-bound-dates-and-calendar-assignment-v1'),
    'rx-v-granice-slow': (word_boundaries, 'regex:substring-word-boundary-and-character-classes-v1'),
    'ml-u-wyjasnienie-decyzji': (decision_explanation, 'ml:decision-attribution-and-explanation-limits-v1'),
    'llm-u-kwantyzacja': (quantization, 'llm:bits-q2-error-size-and-mixed-precision-v1'),
    'dane-v-przyrostowe-ladowanie-i-duplikaty': (main_explanations.historical_claim_guard(incremental_load, 'replay'),
                                                 'data:incremental-duplicates-replay-and-idempotent-repair-v1'),
    'ml-h-powtorzenia-zbioru': (duplicated_records, 'ml:near-duplicate-leak-and-group-split-v1'),
    'anom-v-odchylenie-jednej-metryki': (single_metric, 'monitoring:error-ratio-counts-definition-and-scope-v1'),
    'bledy-u-usuniecie-cache-pogarsza': (removed_cache, 'debugging:cache-shield-test-scale-and-verification-v1'),
    'llm-mit-apache': (shard05_review.wrap(llama_license, 'llama3'), 'llm:apache-llama3-differences-and-limitation-v1'),
    'llm-v-temperatura-a-powodzenie': (temperature, 'llm:temperature-scaling-nondeterminism-and-format-control-v1'),
    'wiedza-v-wielkie-liczby': (large_numbers, 'knowledge:billion-zeros-by-scale-and-confusion-source-v1'),
    'blad-kotwica-wyplaty': (third_salary, 'logic:third-salary-bound-to-person-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator, _ = details
            task.evaluator = _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
