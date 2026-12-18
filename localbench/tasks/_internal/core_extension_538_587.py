"""Rubryki kanału B dla kart 538–587."""

from __future__ import annotations

import re
from functools import wraps

from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.util import extract_code, fold_diacritics


def _sentences(body):
    return [part for part in re.split(r'(?<=[.?!])\s+|\n+', body) if part.strip()]


def _segments(body, entities):
    """Fragmenty tekstu przypisane do ostatnio wymienionej encji (np. gwiazda / płatek)."""
    marks = sorted((m.start(), name) for name, pattern in entities.items() for m in re.finditer(pattern, body))
    segments = {name: [] for name in entities}
    for index, (start, name) in enumerate(marks):
        end = marks[index + 1][0] if index + 1 < len(marks) else len(body)
        segments[name].append(body[start:end])
    return segments


def _head_segments(body, entities):
    """Jak `_segments`, ale fragment zaczyna tylko nagłówkowa wzmianka (początek zdania lub linii albo „X:”)."""
    marks = []
    for name, pattern in entities.items():
        for m in re.finditer(pattern, body):
            before, after = body[max(0, m.start() - 12):m.start()], body[m.end():m.end() + 4]
            if re.search(r'(?:^|[.;?!\n]|\d[.)])\s*(?:[-•*+]\s*)?(?:(?:git|w|we|dla|przy|z)\s+)?$', before) or m.start() < 6 \
                    or re.match(r'\s*[:—–(]', after):
                marks.append((m.start(), name))
    marks.sort()
    segments = {name: [] for name in entities}
    for index, (start, name) in enumerate(marks):
        end = marks[index + 1][0] if index + 1 < len(marks) else len(body)
        segments[name].append(body[start:end])
    return segments


# --- 538 ---------------------------------------------------------------------

_STAR = r'gwiazd\w*|\bstar\b'
_SNOW = r'platk\w*|platek|snowflake'
_NORMALIZED = r'\bz?normaliz|hierarchi|podtabel|rozbit\w*|rozbij\w*|wiele poziomow|wielopoziom'
_DENORMALIZED = r'\bz?denormaliz|plask\w*|jeden poziom|jednopoziom'


def star_snowflake(text, _ref=''):
    body = _text(text)
    parts = _segments(body, {'star': _STAR, 'snow': _SNOW})
    star, snow = ' '.join(parts['star']), ' '.join(parts['snow'])
    swapped = _asserts(star, r'\bz?normaliz') or _asserts(snow, _DENORMALIZED)
    structure = _asserts(star, _DENORMALIZED) and _asserts(snow, _NORMALIZED) and not swapped
    joins_wrong = (_asserts(star, r'wiecej (?:join|zlacz|polacz)|wolniejsz')
                   or _asserts(snow, r'mniej (?:join|zlacz|polacz)|szybsz'))
    joins = (_asserts(star, r'mniej (?:join|zlacz|polacz)|mniejsz\w* liczb\w* (?:join|zlacz)|szybsz|prostsz')
             or _asserts(snow, r'wiecej (?:join|zlacz|polacz)|wieksz\w* liczb\w* (?:join|zlacz)|wolniejsz|bardziej zlozon'))
    redundancy = (_asserts(snow, r'(?:mniej|zmniejsz\w*|ogranicz\w*) (?:redundanc|powtorz|duplikac|miejsc)|oszczedza\w* (?:miejsc|pamiec)|'
                                 r'unika\w* (?:powtorz|redundanc|duplikac)|integralnosc')
                  or _asserts(star, r'wiecej (?:redundanc|powtorz|duplikac|miejsc)|redundancj\w* (?:danych )?(?:wieksz|rosn)'))
    choice_pattern = (r'(?:wybier|wybierz|wybral|wybrac|wybor|domysln|zwykle|zalec|rekomend|preferuj)\w*'
                      r'(?:(?!platk|platek|snowflake|zamiast)[^.;\n]){0,40}(?:' + _STAR + r')|'
                      r'(?:' + _STAR + r')(?:(?!platk|platek|snowflake)[^.;\n]){0,140}'
                      r'(?:domysln\w* wybor|lepsz\w* wybor|zalecan|rekomendowan)')
    reason = r'szybsz|wydajn|prost|mniej (?:join|zlacz|polacz)|analityk|\bbi\b|czyteln|latwiej'
    choice = any(_asserts(sentence, choice_pattern) and _has(sentence, reason)
                 and not _has(sentence, r'zamiast (?:schematu )?gwiazd')
                 for sentence in _sentences(body))
    return _score(struktura=structure, kompromis=joins and redundancy and not joins_wrong, wybor=choice)


# --- 539 ---------------------------------------------------------------------

def recursion_depth(text, _ref=''):
    body = _text(text)
    depth = _has(body, r'glebok\w*|stos\w*|lancuch\w* wywolan|ramk\w*|zagniezdz\w* wywolan')
    limit = _has(body, r'limit\w*|1000|1 000|tysiac|przepelni')
    memo = _asserts(body, r'(?:nie (?:skraca|zmniejsza|ogranicza|redukuje|zmienia|pomaga)|nie wplywa)[^.;\n]{0,60}'
                          r'(?:glebok|stos|lancuch|wywolan|sciezk|rekurencj)|'
                          r'(?:glebok|stos|lancuch|ramk)\w*[^.;\n]{0,60}(?:rosnie|liniow|niezaleznie)|'
                          r'cache\w*[^.;\n]{0,30}(?:pust|jeszcze nie)|dopiero,? gdy wynik|wyniki? nie (?:sa|jest) jeszcze')
    wrong_cause = _asserts(body, r'(?:cache|memoizac\w*|pamiec\w* wynikow|slownik)[^.;\n]{0,40}'
                                 r'(?:przepelni|zajmuje za duzo|zjada pamiec|brak pamieci)')
    fixes = {
        'iteracja': _asserts(body, r'iteracyj\w*|\bpetl\w*|bottom-up|od dolu|\bwhile\b|\bfor\b'),
        'jawny stos': _asserts(body, r'(?:jawn|wlasn|reczn)\w* stos|stos\w* na (?:liscie|stercie)|lista zadan'),
        'limit': _asserts(body, r'setrecursionlimit|(?:zwieksz|podnies|podniesc|podwyz)\w* limit'),
        'rozgrzanie': _asserts(body, r'rozgrz\w*|stopniowo|kolejno (?:od|dla)|po kolei dla|od najmniejszych'),
    }
    wrong_fix = _asserts(body, r'rekurencj\w* ogonow\w*|tail[- ]call|lru_cache\w*[^.;\n]{0,30}(?:rozwiaz|naprawi)|'
                               r'(?:uzyj|dodaj|zastosuj)\w*[^.;\n]{0,15}lru_cache')
    found = sum(fixes.values()) if not wrong_fix else min(sum(fixes.values()), 1)
    return _score(mechanizm=depth and limit and memo and not wrong_cause,
                  pierwsza_poprawka=found >= 1, druga_poprawka=found >= 2)


# --- 540 ---------------------------------------------------------------------

def memory_limit(text, _ref=''):
    body = _text(text)
    growth = _asserts(body, r'(?:slownik|map[ayi]?\b|dict|cache|bufor|hash|struktur)\w*[^.;\n]{0,80}'
                            r'(?:rosnie|nieograniczon|bez (?:limitu|ograniczen)|wszystkie klucze|unikaln|liniow|narzut)|'
                            r'nieograniczon\w*[^.;\n]{0,40}(?:slownik|cache|bufor|map|dan)')
    killer = _has(body, r'\boom\b|out of memory|sigkill|zabij\w*|zabit\w*|\bkill|jadr\w*|cgroup')
    silent = _has(body, r'bez wyjatk|nie (?:zdazy|ma szans|moze|da sie)[^.;\n]{0,40}(?:zglos|obslu[zg]|zalogow|zlapa|przechwyc)|'
                        r'nieprzechwyt|z zewnatrz|nie ma wyjatku|zanim aplikacja|nie da sie (?:go )?(?:przechwyc|zlapa|obsluz)|'
                        r'niczego nie zlapie')
    catch_claim = _asserts(body, r'(?:zlap|przechwyc|obsluz)\w*[^.;\n]{0,40}(?:memoryerror|sigkill|oom)|try\s*/\s*except memoryerror')
    structures = _asserts(body, r'\blru\b|\bcap\b|limit\w* (?:wpis|rozmiar|bufor|cache|kluczy)|ograniczon\w* (?:cache|bufor|rozmiar|slownik)|'
                                r'bounded|na dysk|dysk\w*|sortowan\w* zewn|zewnetrzn|partycjon|strumieni\w*|przyrostow|'
                                r'hyperloglog|count-min|sqlite|baz\w* (?:tymczas|danych)|flush\w*')
    operations = _asserts(body, r'monitor\w*|\brss\b|metryk\w*|alert\w*|rlimit|exit code|\b137\b|restart\w*|wznaw\w*|checkpoint|'
                                r'w partiach|partiami|podzi\w*[^.;\n]{0,25}(?:plik|parti|czesc)|graceful|kontrolowan\w*|elegancko|backpressure')
    return _score(struktura=growth, oom=killer and silent and not catch_claim,
                  zmiana_struktur=structures, zmiana_obslugi=operations and not catch_claim)


# --- 541 ---------------------------------------------------------------------

def dimension_version(text, _ref=''):
    body = _text(text)
    shows_b = any(_asserts(sentence, r'(?:pokaz|wyswietl|zwroc|bedzie|widac)\w*[^.;\n]{0,25}adres\w* b\b')
                  for sentence in _sentences(body)
                  if not _has(sentence, r'aktualn|biezac|inny raport|as-is|grupuj'))
    shows_a = _asserts(body, r'(?:pokaz|wyswietl|zwroc|bedzie|widac)\w*[^.;\n]{0,25}adres\w* a\b|'
                             r'(?:^|[.?!\n]\s*)adres\w* a\b\s*(?:[,:;—-]|\bbo\b|\bponiewaz\b)')
    reason = _has(body, r'(?:klucz|surrogate|wskazuj|wskazan|wiersz|wersj|powiazan)\w*[^.;\n]{0,90}'
                        r'(?:histor|pierwotn|star|obowiazujac|z dnia|na dzien|w dniu|1 marca|z marca|snapshot|stan na)|'
                        r'nie nadpisuje|nowy wiersz|nowa wersj|zamiast nadpisa')
    old_data = _has(body, r'(?:nie (?:zmienia|modyfikuje|nadpisuje|narusza|przepisuje)|bez (?:nadpisywania|zmiany|zmian))'
                          r'[^.;\n]{0,60}(?:star|histor|dan|wiersz|fakt)|'
                          r'(?:star|histor)\w* (?:dane|wiersz\w*)[^.;\n]{0,40}(?:pozostaj|zostaj|nietkni|bez zmian)|'
                          r'(?:^|[.?!\n]\s*)nie\b[^.;\n]{0,10}(?:—|-|,|:)[^.;\n]{0,60}(?:tylko|jedynie|perspektyw|grupowan|prezentac)')
    changes = _asserts(body, r'(?:^|[.?!\n]\s*)tak\b[^.;\n]{0,60}(?:zmienia|przepisuje|nadpisuje)|'
                             r'(?:przepisuje|nadpisuje) histori|zmienia (?:stare|historyczne) dane')
    return _score(adres=shows_a and reason and not shows_b, stare_dane=old_data and not changes)


# --- 542 ---------------------------------------------------------------------

def dax_share(text, _ref=''):
    body = _text(text)
    mechanism = _asserts(body, r'kontek\w* filtr\w*|filter context|kontek\w* (?:filtrowania|zapytania)')
    wrong_mechanism = _asserts(body, r'(?:przez|to|winny|odpowiada)\w*[^.;\n]{0,10}kontekst\w* wiersza')
    remove = r'(?:all|removefilters)\s*\('
    measure = _has(body, r'calculate\s*\(\s*(?:\[[^\]]+\]|sum\w*\s*\([^)]*\))\s*,\s*' + remove) and \
        _has(body, r'divide\s*\(|\]\s*/|\)\s*/')
    names = (_has(body, r'\bcalculate\b') and _has(body, r'\b(?:all|removefilters)\b')
             and not _has(body, r'\b(?:all|removefilters)\b(?:\s*\([^)]*\))?[^.;\n]{0,10}nie (?:uzywa|stosuj|potrzeb)'))
    wrong_selected = _has(body, r'allselected[^.;\n]{0,40}(?:ignoruj|pomija)\w*[^.;\n]{0,30}(?:wybor|krajalnic|segmentator|slicer|zaznacz)')
    return _score(mechanizm=mechanism and not wrong_mechanism, miara=measure, funkcje=names and not wrong_selected)


# --- 543 ---------------------------------------------------------------------

def two_stack_queue(text, _ref=''):
    body = _text(text)
    roles = _has(body, r'wejsciow|wyjsciow|\bin\b|\bout\b|\bwe\b|\bwy\b|inbox|outbox|pierwsz\w* stos|drugi\w* stos')
    transfer = _has(body, r'przerzuc|przelew|przenos|przenies|przeklada|przelozy|\w+\.push\(\s*\w+\.pop\(')
    when_empty = _has(body, r'(?:gdy|jesli|jezeli|kiedy|tylko wtedy)[^.;\n]{0,40}(?:pust|nie ma (?:w nim )?element|brak element)|'
                            r'if (?:not )?\w+\.?(?:empty|is_empty|isempty)|if not \w+\s*:|dopiero (?:gdy|po oproznieniu)')
    back = _asserts(body, r'z powrotem|ponownie (?:na|do) (?:pierwsz|wejsciow|a\b)')
    single = any(not _has(re.split(r'[,;:(]', body[max(0, m.start() - 50):m.start()])[-1], r'lacznie|calkowit|sumaryczn|n operacji')
                 and not _has(body[m.end():m.end() + 12], r'lacznie|calkowit')
                 for m in re.finditer(r'o\(n\)|liniow\w*|proporcjonaln', body))
    amortized = (_has(body, r'kazd\w* element\w*[^.;\n]{0,80}(?:najwyzej raz|\braz\b|jednokrotn|stal\w* liczb|dwa razy|trzy|cztery)|'
                            r'(?:lacznie|calkowit\w*|sumaryczn\w*)[^.;\n]{0,40}o\(n\)')
                 and _has(body, r'o\(1\)|stal\w*'))
    return _score(projekt=roles and transfer and when_empty and not back,
                  koszt_pojedynczy=single and not back, amortyzacja=amortized and not back)


# --- 544 ---------------------------------------------------------------------

_MODE = r'(?<![\w-])([rwx-]{9,10})(?![\w-])'


def chmod_750(text, _ref=''):
    body = re.sub(r'[`*"]', '', fold_diacritics(text or '').casefold())
    declared = re.findall(r'uprawnienia\s*[:=]\s*' + _MODE, body)
    modes = [m for m in re.finditer(_MODE, body) if re.search(r'[rwx]', m[1])]
    kept = [m[1] for m in modes if _asserts(body[max(0, m.start() - 70):m.end()], re.escape(m[1]) + r'$')]
    ok = bool(declared) and all(mode == 'rwxr-x---' for mode in declared + kept)
    return float(ok), f'uprawnienia: {declared!r}, wzmianki: {kept!r}'


# --- 545 ---------------------------------------------------------------------

def grpc_deadline(text, _ref=''):
    body = _text(text)
    cause = _has(body, r'(?:nie (?:propaguje|przekazuje|przenosi)|brak\w* (?:propagacji|przekazania))[^.;\n]{0,50}'
                       r'(?:termin|deadline|kontekst|timeout|anulow|cancel)|'
                       r'(?:wlasn\w*|now\w*|dluzsz\w*)[^.;\n]{0,30}(?:timeout|kontekst|limit|termin)|'
                       r'termin\w*[^.;\n]{0,30}gini|mismatch timeout')
    propagate = _asserts(body, r'(?:propaguj|propagowa|przekaz|przekazuj|przekazac|przenies)\w*[^.;\n]{0,60}'
                               r'(?:termin|deadline|kontekst|pozostal\w* czas|anulow|cancel)|deadline propagation|'
                               r'timeout\w*[^.;\n]{0,40}(?:<=|≤|nie dluzszy|krotszy)')
    server = _asserts(body, r'(?:serwer|zaplecz|usluga docelow|backend)\w*[^.;\n]{0,80}'
                            r'(?:po anulow|na anulow|anulowani\w*|sygnal\w* anul|przerywa\w* prac|przerwac prac|zatrzym\w* prac|'
                            r'sprawdz\w*[^.;\n]{0,20}(?:kontekst|anul))|ctx\.done|context\.done|iscancelled|cancellationtoken|'
                            r'anulowani\w*[^.;\n]{0,60}(?:dotrze|rozchodz|propag|do serwera|po calym)|sprawdzac stan kontekstu')
    finish = _asserts(body, r'serwer\w*[^.;\n]{0,40}(?:zawsze )?(?:powinien|musi) dokonczyc')
    return _score(przyczyna=cause, propagacja=propagate, anulowanie=server and not finish)


# --- 546 ---------------------------------------------------------------------

_COUNTS = {'trzy': 3, 'cztery': 4, 'piec': 5, 'dwa': 2, 'szesc': 6}


def _grouping_sets(segment):
    found = set()
    for inner in re.findall(r'\(([^()]*)\)', segment):
        items = tuple(sorted(x.strip() for x in inner.split(',') if x.strip()))
        if all(x in ('a', 'b') for x in items):
            found.add(items)
    pattern = (r'(?:razem|lacznie|liczba[^.:\n]{0,30}?|daje|tworzy)\s*[:=]?\s*(\d+|trzy|cztery|piec)\b|'
               r'\b(\d+|trzy|cztery|piec|dwa|szesc)\s+zestaw')
    counts = {int(word) if word.isdigit() else _COUNTS[word]
              for match in re.finditer(pattern, segment) for word in match.groups() if word}
    return found, counts


def rollup_cube(text, _ref=''):
    body = re.sub(r'\b(rollup|cube)\s*\(\s*a\s*,\s*b\s*\)', r'\1', _text(text))
    parts = _segments(body, {'rollup': r'\brollup\b', 'cube': r'\bcube\b'})
    rollup, cube = ' '.join(parts['rollup']), ' '.join(parts['cube'])
    r_sets, r_counts = _grouping_sets(rollup)
    c_sets, c_counts = _grouping_sets(cube)
    full = {('a', 'b'), ('a',), ()}
    rollup_ok = r_sets == full and r_counts == {3}
    cube_ok = c_sets == full | {('b',)} and c_counts == {4}
    usage = {'rollup': [], 'cube': []}
    current = None
    for clause in re.split(r'[,;.\n]', re.sub(r'\([^()]*\)', ' ', body)):
        named = [name for name in usage if re.search(rf'\b{name}\b', clause)]
        current = named[0] if len(named) == 1 else (None if named else current)
        if current:
            usage[current].append(clause)
    r_use, c_use = ' '.join(usage['rollup']), ' '.join(usage['cube'])
    swapped = _asserts(r_use, r'kombinac|krzyzow|podzbior') or _asserts(c_use, r'hierarch')
    choice = (_asserts(r_use, r'hierarch') and _asserts(c_use, r'kombinac|podzbior|krzyzow|wielowymiar|kazd\w* przekroj')
              and not swapped)
    return _score(rollup=rollup_ok, cube=cube_ok, wybor=choice)


# --- 547 ---------------------------------------------------------------------

def clock_order(text, _ref=''):
    body = _text(text)
    limit = (_has(body, r'(?:nie da sie|nie mozna|niemozliw\w*|nie sposob|nierozstrzygaln\w*|nie (?:jest )?(?:do )?ustalen\w*)'
                        r'[^.;\n]{0,90}(?:kolejnosc|pierwsz|uporzadkowa|ustal|rozstrzyg|przyczyn)|'
                        r'(?:kolejnosc|ktore\w* (?:bylo )?pierwsz)\w*[^.;\n]{0,60}(?:nierozstrzygaln|nieustalaln|nie do ustalenia)|'
                        r'nierozstrzygaln')
             and _has(body, r'\b50\b|niepewnos|dokladnos|blad\w* synchroniz|margines'))
    wrong = _asserts(body, r'kolejnosc bedzie pewna|wystarczy (?:dokladniej|lepiej) zsynchronizowac|wystarczy posortowac|'
                           r'problemem bylo tylko')
    remedy = _asserts(body, r'lamport|wektorow|vector clock|happens-before|porzad\w* przyczynow|zegar\w* logiczn|logiczn\w* znacznik|'
                            r'identyfikator\w* korelac|trace id|request id|numer\w* sekwenc|licznik\w* sekwenc|sekwencj\w*|sekwencer|'
                            r'wspolbiezn\w*|nieuporzadkowan\w*|przedzial\w* niepewnosc|relacj\w* przyczynow')
    return _score(granica=limit and not wrong, co_zrobic=remedy and not wrong)


# --- 548 ---------------------------------------------------------------------

_SUBMODULE = r'submodu\w*|submodul\w*|podmodul\w*'
_SUBTREE = r'subtree\w*|poddrzew\w*'


def submodule_subtree(text, _ref=''):
    body = _text(text)
    parts = _head_segments(body, {'sub': _SUBMODULE, 'tree': _SUBTREE})
    sub, tree = ' '.join(parts['sub']), ' '.join(parts['tree'])
    sub_pro = r'oddziel|niezalezn|osobn\w* (?:repo|histori)|czyst\w* histori|mniejsz\w* (?:rozmiar|repo)|przypiet|dokladn\w* wersj|kontrol\w* wersj'
    sub_con = r'\binit\b|update|dodatkow\w* (?:komend|polecen|krok)|wskaznik|zapomn|pust\w* katalog|detached|odlaczon\w* head|recurs'
    tree_pro = (r'zwykl\w* (?:clone|klon|plik)|jak zwykl|skopiowan|w (?:jednym|glownym) repo|bez dodatkow|nie wymaga|'
                r'prostsz\w*|jeden klon|nie trzeba')
    tree_con = (r'wieksz\w* (?:repo|rozmiar|histori)|histori\w*[^.;\n]{0,30}(?:rozrasta|zagmatw|puchnie|zasmieca|miesza)|'
                r'trudniejsz\w*[^.;\n]{0,30}(?:merg|aktualiz|wypchn|push|synchroniz)|(?:wypchn|push|odeslan)\w*[^.;\n]{0,40}(?:trudn|upstream)')
    swapped = _asserts(sub, r'skopiowan|zwykl\w* (?:clone|klon)') or _asserts(tree, r'submodule update|\binit\b|wskaznik')
    verbs = r'\b(?:wybier\w*|wybierz|wybor\w*|wybrac|polecam\w*|polecan\w*|zalecam\w*|zalecan\w*|rekomend\w*)'
    choice_pattern = (verbs + r'(?:(?!submodu|submodul|zamiast)[^.;\n]){0,60}(?:subtree)|'
                      r'subtree(?:(?!submodu|submodul)[^.;\n]){0,60}(?:lepsz|zalecan|polecan|prostsz)')
    reason = r'zwykl|bez dodatkow|nie wymaga|prostsz|klon|\binit\b|update|nie trzeba|nie musz|latw|polecen|komend|krok'
    wrong_choice = _asserts(body, verbs + r'(?:(?!subtree|zamiast)[^.;\n]){0,30}(?:submodu|submodul)')
    chosen = any(_asserts(sentence, choice_pattern) for sentence in _sentences(body)) or \
        _has(body, r'dla (?:zespol|nowicjusz|poczatkuj|osob|ludzi)\w*[^.;\n]{0,60}(?:—|-|:)\s*(?:git )?subtree')
    justified = any(_asserts(sentence, choice_pattern) and _has(sentence, reason) for sentence in _sentences(body)) or \
        _asserts(tree, tree_pro)
    return _score(submodule=_asserts(sub, sub_pro) and _asserts(sub, sub_con) and not swapped,
                  subtree=_asserts(tree, tree_pro) and _asserts(tree, tree_con) and not swapped,
                  wybor=chosen and justified and not wrong_choice and not swapped)


# --- 549 ---------------------------------------------------------------------

def postgres_deadlock(text, _ref=''):
    body = _text(text)
    cause = (_has(body, r'deadlock|zakleszcz')
             and _has(body, r'cykl|nawzajem|wzajemn|kazda (?:czeka|trzyma)|czeka\w* na[^.;\n]{0,60}(?:drug|trzyma)|'
                            r'trzyma\w*[^.;\n]{0,60}czeka|odwrotn\w* kolejnosc'))
    detected = _has(body, r'wykryw|wykryj|wykryc|detekc|detektor|deadlock_timeout|graf\w* oczekiw') and \
        _has(body, r'przerywa|wycofu|abort|ofiar|rollback|anuluj|zwalnia\w*[^.;\n]{0,10}blokad|40p01|deadlock_detected')
    waits = _asserts(body, r'baza czeka,? az|zwykly timeout sieci')
    retry = _asserts(body, r'(?:pono\w*|retry|powtorz\w*|wykona\w* ponownie)[^.;\n]{0,60}transakcj|transakcj\w*[^.;\n]{0,40}(?:pono|retry|powtorz)')
    partial_retry = _asserts(body, r'(?:pono\w*|powtorz\w*|retry)[^.;\n]{0,30}(?<!\bnie )(?:tylko|jedynie) (?:ostatni|pojedyncz|to)\w* (?:zapytan|polecen|update)')
    prevent = _asserts(body, r'(?:stal|ustalon|deterministyczn|jednakow|tej samej|tej sam|identyczn|wspoln|spojn|rosnac|globaln)\w*'
                             r'[^.;\n]{0,25}kolejnos|kolejnos\w*[^.;\n]{0,30}(?:po id|wedlug id|rosnac|ustalon|stal|deterministyczn)|'
                             r'order by id[^.;\n]{0,30}for update|(?:krotk|skrac)\w*[^.;\n]{0,20}transakcj|blokad\w*[^.;\n]{0,25}jak najkrocej|nowait')
    bad_prevent = _asserts(body, r'zwieksz\w*[^.;\n]{0,20}deadlock_timeout')
    return _score(przyczyna=cause and not waits, baza=detected and not waits,
                  aplikacja=retry and not partial_retry, zapobieganie=prevent and not bad_prevent)


# --- 551 ---------------------------------------------------------------------

def asyncio_blocking(text, _ref=''):
    body = _text(text)
    sentences = _sentences(body)
    blocking = any(_has(s, r'time\.sleep|sleep\(1\)') and _has(s, r'blok|zatrzym|wstrzym|usypia|zamraz')
                   and _has(s, r'petl\w* zdarzen|event loop|watek|watk|wszystk\w* zadan|inne zadania|pozostale zadania')
                   for s in sentences)
    cpu_cause = any(_has(s, r'cpu|rdzen|rdzenia|procesor|obciaz')
                    and _has(s, r'oblicz|cpu-bound|busy|aktywn\w* czekan|bez (?:realnego )?(?:await|oddawania)|synchroniczn\w* (?:licz|kod|prac|oblicz)|'
                                r'parsowan|nie oddaje sterowania|kreci sie|petl\w* bez')
                    for s in sentences)
    separated = _has(body, r'(?:sleep|spanie)\w*[^.;\n]{0,40}nie (?:spala|obciaza|zuzywa|zajmuje)|nie sam\w* (?:time\.)?sleep|'
                           r'watek spi|osobn\w* przyczyn|inn\w* przyczyn|co innego|nie przez sleep|sleep nie')
    burns = _asserts(body, r'(?:time\.)?sleep\w*(?:\(1\))?(?:(?!\bnie\b)[^.;\n]){0,40}(?:spala|obciaza|zuzywa|zajmuje)\w*[^.;\n]{0,20}(?:cpu|rdzen|procesor)|'
                           r'(?:time\.)?sleep[^.;\n]{0,20}aktywnie czeka')
    return _score(blokada_petli=blocking, przyczyna_cpu=cpu_cause and separated and not burns)


# --- 552 ---------------------------------------------------------------------

def http_get_post(text, _ref=''):
    body = _text(text)
    parts = _segments(body, {'get': r'\bget\b', 'post': r'\bpost\b'})
    get, post = ' '.join(parts['get']), ' '.join(parts['post'])
    differences = {
        'cel': _asserts(get, r'pobier|odczyt|retriev|czyta|pobran') and _asserts(post, r'przetwar|tworz|zmian|modyfik|zapis|submit|zleca'),
        'idempotencja': _asserts(get, r'idempotent|bezpieczn|nie zmienia stanu|bez skutkow') and
        _has(post, r'nie\w*(?: \w+){0,3} idempotent|nieidempotent|brak\w* gwarancj|zmienia stan|skutk'),
        'miejsce_danych': _asserts(get, r'\burl|adres|query|parametr\w* zapytania|pasek') and _asserts(post, r'ciel|\bbody|tresc\w* zadania'),
        'cache': _asserts(get, r'cache|buforow|zakladk') and _has(post, r'nie\w*[^.;\n]{0,25}(?:cache|buforow)|domysln\w* nie'),
    }
    wrong = (_asserts(body, r'\bpost\b[^.;\n]{0,30}?(?<!\bnie )(?:jest|sa) (?:zawsze |tez )?idempotentn')
             or _asserts(post, r'szyfr|bezpieczniejsz')
             or _asserts(get, r'zmienia dane|w ciele|\bbody') or _asserts(post, r'\bw url|query'))
    found = sum(differences.values())
    score = min(found, 2) / 2 if not wrong else min(found, 2) / 2 - .5
    return max(score, 0.0), ', '.join(f'{k}={v}' for k, v in differences.items()) + f', bledne={wrong}'


# --- 553 ---------------------------------------------------------------------

def warehouse_timezone(text, _ref=''):
    body = _text(text)
    zone = _has(body, r'stref\w* czasow|stref\w*|timezone|\butc\b|czas\w* lokaln')
    shift = _has(body, r'polnoc|granic\w* (?:dnia|doby)|(?:nastepn|poprzedni|inn)\w* (?:dzien|dnia|dob\w*)|przesuw\w*|przycin\w*|'
                       r'wieczor\w*|doba|dob[ey]\b|odciec\w* dnia')
    wrong_cause = _asserts(body, r'(?:przyczyn\w*|winn\w*)[^.;\n]{0,30}(?:sa |jest )?(?:niezgodn\w* |zle |bledn\w* )?(?:klucz|wymiar)')
    fix = _asserts(body, r'(?:jedn\w*|jednolit\w*|wspoln\w*|tej samej|ustal\w*|ujednolic\w*|zapisan\w*)[^.;\n]{0,40}'
                         r'(?:stref|utc|zasad|regul|dat\w* biznes|definicj|godzin|konwers)|'
                         r'(?:przechowyw|zapisyw|trzyma|przechowuj|zapisuj)\w*[^.;\n]{0,30}\butc\b|'
                         r'(?:konwer|przelicz)\w*[^.;\n]{0,60}(?:jednym miejscu|jednej warstwie|tej samej stref|do utc|do jednej)')
    return _score(przyczyna=zone and shift and not wrong_cause, ujednolicenie=fix and not wrong_cause)


# --- 554 ---------------------------------------------------------------------

def queue_visibility(text, _ref=''):
    body = _text(text)
    timeout = _has(body, r'visibility\s*timeout|visibilitytimeout|(?:limit|czas|okres)\w*[^.;\n]{0,15}(?:nie)?widocznosc|'
                         r'niewidoczn\w*[^.;\n]{0,60}(?:czas|okres|limit)|ukryt\w*[^.;\n]{0,40}(?:czas|okres)')
    returns = _has(body, r'nie (?:zostanie |zostal )?(?:jeszcze )?(?:usuni|skasowan)|nieusuni\w*|bez usuniec|przed usunieciem|'
                         r'nie usunie|nie skasuje|wraca|ponownie widoczn|udostepni\w* ponownie')
    early_delete = _asserts(body, r'usun\w*[^.;\n]{0,30}(?:od razu|natychmiast|zaraz) po (?:odebraniu|pobraniu)|'
                                  r'(?:od razu|zaraz) po (?:odebraniu|pobraniu)[^.;\n]{0,30}usun')
    extend = _asserts(body, r'(?:przedluz|wydluz|odnaw|odswiez|renew)\w*[^.;\n]{0,30}(?:widocznosc|visibility|timeout|limit|niewidoczn|czas|lease)|update ?message|'
                            r'(?:przedluz|wydluz|odnaw|uzyj|wywol|heartbeat)\w*[^.;\n]{0,40}changemessagevisibility|changemessagevisibility\s*\(|'
                            r'(?:ustaw|zwieksz|wydluz)\w*[^.;\n]{0,40}(?:visibility|widocznosc|timeout|limit)[^.;\n]{0,50}(?:dluzsz|wieksz|ponad|powyzej)|'
                            r'(?:visibility|widocznosc|timeout|limit)\w*[^.;\n]{0,30}dluzsz\w*[^.;\n]{0,10}niz')
    exactly_once = _asserts(body, r'dokladnie (?:jedno|jeden raz|raz)\w*[^.;\n]{0,10}dostarcz|exactly[- ]once')
    idempotent = _asserts(body, r'(?:przetwarzan|konsument|funkcj|operacj|obslug|handler|zadani|prac)\w*[^.;\n]{0,40}idempotent|'
                                r'idempotent\w*[^.;\n]{0,40}(?:przetwarzan|konsument|funkcj|operacj|obslug|handler)|'
                                r'deduplik|duplikat|co najmniej (?:jedno|raz|jednokrotn)|at[- ]least[- ]once|'
                                r'messageid[^.;\n]{0,40}(?:sprawdz|zapisz|pamiet)')
    return _score(mechanizm=timeout and returns and not exactly_once, naprawa=extend and not early_delete,
                  idempotencja=idempotent and not exactly_once)


# --- 555 ---------------------------------------------------------------------

def cache_minute_key(text, _ref=''):
    body = _text(text)
    boundary = (_has(body, r'granic\w*|przelom\w*|zmian\w* minut|przeskok|tuz (?:przed|po)|:59\b|zaokraglen\w*[^.;\n]{0,40}(?:rozn|inn)')
                and _has(body, r'(?:rozn\w*|inn\w*|dwa|osobn\w*|dwoch|dwu) (?:klucz|wpis|kubel)|klucz\w*[^.;\n]{0,30}(?:rozn|inny|inne)'))
    source = _asserts(body, r'star\w* wynik|nieaktualn\w*|przestarza\w*|\bstale\b|obliczon\w*[^.;\n]{0,40}(?:wczesniej|innym czasie|przed zmian)|'
                            r'zmian\w* danych|dan\w* (?:sie )?zmieni|zmienion\w*[^.;\n]{0,25}dan|zalez\w*[^.;\n]{0,20}od czasu|niedeterminizm|'
                            r'niedeterministyczn|wyscig|\brace\b|wygas\w*|liczon\w* od nowa|wygenerowa\w* nowy')
    wrong = _asserts(body, r'kolizj\w* (?:hasz|hash)')
    return _score(granica_minuty=boundary and not wrong, zrodlo_roznicy=source and not wrong)


# --- 556 ---------------------------------------------------------------------

def stderr_order(text, _ref=''):
    body = _text(text)
    err = r'(?:stderr|strumien\w* bledow|deskryptor\w* 2|wyjsci\w* bledow)'
    out = r'(?:stdout|standardow\w* wyjsci\w*|deskryptor\w* 1|wyjsci\w* standardow\w*)'
    direction = _has(body, r'2>&1') and _asserts(
        body, err + r'[^.;\n]{0,25}?(?:\([^)]*\)\s*)?(?:do|tam,? gdzie|na|tak,? by wskazywal tam,? gdzie)[^.;\n]{0,40}' + out + '|' +
        r'(?:kieruj|przekierow|duplik|kopiuj|dolacz|lacz|wysyla)\w*\s+' + err + r'[^.;\n]{0,50}' + out)
    reversed_claim = _asserts(body, r'(?:przekierow|kieruj)\w*\s+stdout\s+(?:do|na)\s+stderr')
    order = _asserts(body, r'najpierw[^.;\n]{0,80}(?:stdout|out\.log|wyjsci|deskryptor\w* 1)|'
                           r'(?:odwrotn|zamien|2>&1 > ?out)\w*[^.;\n]{0,120}(?:terminal|ekran|konsol|starego|poprzedni)|'
                           r'od lewej[^.;\n]{0,60}(?:stdout|out\.log|plik)')
    no_matter = _has(body, r'kolejnosc nie ma znaczenia|niezalezn\w* od kolejnosc|kolejnosc (?:jest )?obojetn|oba zapisy daja to samo')
    return _score(przekierowanie=direction and not reversed_claim, kolejnosc=order and not no_matter)


# --- 557 ---------------------------------------------------------------------

def _braced(code, header):
    """Treść jedynego bloku `header { … }` z zagnieżdżonymi klamrami albo None."""
    found = list(re.finditer(header + r'\s*\{', code))
    if len(found) != 1:
        return None
    depth, start = 0, found[0].end() - 1
    for index in range(start, len(code)):
        depth += {'{': 1, '}': -1}.get(code[index], 0)
        if depth == 0:
            return code[start + 1:index]
    return None


def proto_definition(text, _ref=''):
    code = extract_code(text or '', ('proto', 'protobuf')) or (text or '')
    code = re.sub(r'/\*.*?\*/|//[^\n]*', '', code, flags=re.S)
    proto3 = re.search(r'\bsyntax\s*=\s*["\']proto3["\']\s*;', code) is not None

    def fields(name, expected):
        block = _braced(code, r'\bmessage\s+' + name)
        if block is None:
            return False
        statements = [part.strip() for part in block.split(';') if part.strip()]
        parsed = [re.fullmatch(r'(?:(optional|required)\s+)?(\w+)\s+(\w+)\s*=\s*(\d+)', part) for part in statements]
        if not parsed or not all(parsed):
            return False
        names = sorted(m[3] for m in parsed)
        tags = [int(m[4]) for m in parsed]
        return (names == sorted(expected) and all(m[2] == 'int32' for m in parsed) and len(set(tags)) == len(tags)
                and all(1 <= tag <= 536870911 and not 19000 <= tag <= 19999 for tag in tags)
                and (proto3 or all(m[1] for m in parsed)))

    service = _braced(code, r'\bservice\s+Kalkulator')
    rpc = service is not None and re.fullmatch(
        r'\s*rpc\s+Dodaj\s*\(\s*Liczby\s*\)\s*returns\s*\(\s*Wynik\s*\)\s*(?:;|\{\s*\})\s*', service) is not None
    ok = fields('Liczby', ('a', 'b')) and fields('Wynik', ('suma',)) and rpc
    return float(ok), f'definicja={ok}'


# --- 558 ---------------------------------------------------------------------

def iam_role(text, _ref=''):
    body = _text(text)
    lead = re.sub(r'^\W*(?:odpowiedz\w*\s*[:=-]\s*)?', '', body)
    decision = lead.startswith('rola') and not _has(body, r'\brola\b[^.;\n]{0,10}\b(?:albo|lub|czy)\b[^.;\n]{0,10}uzytkownik|'
                                                         r'(?:wybierz|wybieram|lepszy|lepiej)\w*[^.;\n]{0,15}uzytkownik')
    rotation = _asserts(body, r'automatyczn\w*[^.;\n]{0,40}(?:rotac|rotow|odnaw|wymian)|(?:rotowan|rotuj|odnawian|odnawia)\w*[^.;\n]{0,30}'
                              r'(?:przez aws|automatyczn|sam)|(?:aws|ec2|platforma)[^.;\n]{0,25}(?:sam\w* )?(?:rotuje|odnawia|wymienia)|'
                              r'tymczasow\w* (?:poswiadcz|klucz|token|dane uwierzyt)|krotkotrwal\w*|wygasaj\w*|'
                              r'(?:bez|nie ma|brak\w*) (?:trwalych |stalych |dlugotrwalych |statycznych )?kluczy')
    return _score(decyzja=decision, uzasadnienie=decision and rotation)


# --- 559 ---------------------------------------------------------------------

def _not_denied(body, pattern, near=None):
    for m in re.finditer(pattern, body):
        before, after = body[max(0, m.start() - 12):m.start()], body[m.end():m.end() + 40]
        if re.search(r'\b(?:bez|nie)\s*$', before) or re.match(r'\w*\s+nie\s+(?:jest\s+)?(?:uzywan\w*|potrzebn\w*|wymagan\w*)', after):
            continue
        if near is None or re.search(near, body[max(0, m.start() - 35):m.end() + 35]):
            return True
    return False


def atomic_files(text, _ref=''):
    body = _text(text)
    why = _has(body, r'zasilani|awari\w* (?:system|maszyn|zasilan|w trakcie|podczas|w dowolnym)|\bkill|sigkill|crash|zabici\w* procesu|'
                     r'kasowan\w*[^.;\n]{0,60}(?:nie jest atomow|moze sie (?:tez )?przerwa|przerw|zniszcz|niszczy|star\w* dan)|'
                     r'sprzatan\w*[^.;\n]{0,40}(?:nie wykona|przerw)|nie wykona sie|'
                     r'(?:wyjatek|except)\w*[^.;\n]{0,60}nie (?:obejmuje|obsluz|zlapie|chroni|gwarantuj)|bufor\w* systemu|nie (?:sa|jest) (?:jeszcze )?na dysku')
    naive = _asserts(body, r'(?:try|except|finally|wyjat\w*)[^.;\n]{0,60}(?:gwarantuje|zapewnia) wszystko albo nic|wystarczy try')
    durable = _has(body, r'fsync|flush|\bsync\b|zsync')
    publish = _not_denied(body, r'manifest\w*|wskaznik\w*|symlink\w*|dowiazani\w*|link\w* symboliczn\w*|generacj\w*|renameat2|exchange|'
                                r'dziennik\w*|journal|write-ahead|transakcyjn\w* system',
                          near=r'przelacz|podmian|podmien|zamian|zamien|wskazuj|aktywn')
    sequential = _asserts(body, r'rename\w*[^.;\n]{0,25}(?:plikow )?(?:po kolei|kolejno)[^.;\n]{0,40}(?:zapewnia|gwarantuje)')
    staging = _has(body, r'(?:katalog|folder)\w* (?:tymczasow|robocz)|staging|\.tmp')
    role = _has(body, r'(?:tym samym|tej samej) (?:systemie plikow|partycj|wolumin|dysku|urzadzen)|ta sama partycja|same filesystem|'
                      r'nieopublikowan|niewidoczn\w*[^.;\n]{0,40}(?:czytelnik|dla)|recovery|odzyskiw|'
                      r'(?:sprzat|usuwa)\w*[^.;\n]{0,40}(?:restart|po awarii|nieopublik|niedokoncz)|przechowuje\w*[^.;\n]{0,30}now\w* wersj')
    temp_unneeded = _asserts(body, r'katalog\w* tymczasow\w* (?:nie jest potrzebn|jest zbedn)')
    return _score(dlaczego_nie=why and not naive, protokol=durable and publish and not sequential and not naive,
                  katalog_tymczasowy=staging and role and not temp_unneeded)


# --- 560 ---------------------------------------------------------------------

def srp_refactor(text, _ref=''):
    raw = text or ''
    body = _text(text)
    principle = _has(body, r'\bsrp\b|single responsibility|pojedynczej odpowiedzialn|jednej odpowiedzialn')
    wrong_principle = _has(body, r'(?:stosuj\w*|zasad\w*)[^.;\n]{0,25}(?:otwart\w*-zamknie|open[/-]closed|\bocp\b|liskov|\bdip\b)') and not principle
    names = {re.sub(r'^I(?=[A-Z])', '', name) for name in re.findall(r'\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]*)+\b', raw)}
    names.discard('ReportService')
    concerns = [
        r'pobier|pobran|zdaln\w* zrodl|fetch|dane ze|danych z',
        r'statyst|oblicz|przelicz|kalkul|stats',
        r'dokument|format|render|sklad|html|pdf|compos|build',
        r'wysyl|rozsyl|send|mail|notif|dostarcz|odbiorc|deliver|distribut|publish',
    ]
    duties = all(_has(body, concern) for concern in concerns)
    wiring = _has(body, r'orkiestr|orchestr|fasad|koordynator|(?:wstrzyk|przekaz|injection)\w*[^.;\n]{0,40}(?:konstruktor|zaleznosc|interfejs|obiekt|klas)|'
                        r'(?:przez|w) konstruktor|kompozycj|deleguj|wywoluje (?:je|te|kolejno)|pipeline|potok')
    single_class = _asserts(body, r'(?:zostaw|pozostaw)\w*[^.;\n]{0,20}jedn\w* klas|metod\w* prywatn')
    criteria = dict(zasada=principle and not wrong_principle, klasy=3 <= len(names) <= 4 and not single_class,
                    odpowiedzialnosci=duties and not single_class, laczenie=wiring and not single_class)
    score, detail = _score(**criteria)
    sentences = [part for part in re.split(r'(?<=[.!?])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ`*\-])|\n+\s*(?:[-*•]|\d+[.)])\s+', raw.strip()) if part.strip()]
    if len(sentences) > 6:
        return min(score, .5), detail + f', zdan={len(sentences)} > 6'
    return score, detail + f', klasy={sorted(names)}'


# --- 561 ---------------------------------------------------------------------

def idle_transaction(text, _ref=''):
    body = _text(text)
    locks = _has(body, r'(?:trzyma|utrzymuje|blokuje|zaklada)\w*[^.;\n]{0,30}(?:blokad|\block)|(?:blokad|\block)\w*[^.;\n]{0,60}(?:czeka|oczekuj|wstrzym)|'
                       r'czeka\w*[^.;\n]{0,60}(?:blokad|\block)') and _has(body, r'otwart\w* transakcj|transakcj\w*[^.;\n]{0,30}(?:otwart|niezamknie|wisi|nie zostal)|'
                                                         r'idle in transaction|niezamknie\w* transakcj|wisi')
    bloat = _asserts(body, r'vacuum\w*[^.;\n]{0,60}(?:nie moze|nie usun|wstrzym|blok)|(?:martw\w*|star\w*) (?:wiersz|wersj|krotk)\w*[^.;\n]{0,60}'
                           r'(?:nie (?:moga|moze|zostan)|zostaj|pozostaj)|(?:wstrzymuje|blokuje|uniemozliwia)\w*[^.;\n]{0,40}(?:sprzatan|vacuum|usuwan)|'
                           r'\bbloat|puchn|nadmuchan|nie (?:moze|da sie) usun\w*[^.;\n]{0,30}(?:star|martw)|snapshot\w*[^.;\n]{0,50}vacuum')
    close = _asserts(body, r'finally|\bwith\b|context manager|menedzer\w* kontekstu|try-with-resources|@transactional|'
                           r'rollback\w*[^.;\n]{0,40}(?:sciezc|bled|wyjat|zawsze)|(?:zawsze|w kazdej sciezce)[^.;\n]{0,40}(?:konc|zamyk|rollback|commit)')
    timeout = _asserts(body, r'idle_in_transaction_session_timeout|(?:limit\w*|timeout\w*) (?:czasu )?(?:bezczynnosci|bezczynn)|'
                             r'statement_timeout|lock_timeout|zrywa\w*[^.;\n]{0,30}sesj')
    wrong = _asserts(body, r'wyciek\w* pamieci|reindex\w*[^.;\n]{0,30}(?:wystarczy|naprawi)|wystarczy[^.;\n]{0,20}reindex')
    return _score(blokady=locks and not wrong, rozrost=bloat and not wrong, zawsze_zakoncz=close and not wrong, limit_czasu=timeout and not wrong)


# --- 562 ---------------------------------------------------------------------

def gcp_budget(text, _ref=''):
    body = _text(text)
    monitor = _has(body, r'(?:monitor|powiadom|ostrzeg|alert)\w*') and _has(
        body, r'nie (?:jest )?(?:twardym )?limit|nie (?:zatrzymuj|wstrzymuj|blokuj|wylacz)\w*|nie ogranicz\w*|nie (?:jest )?(?:twarda )?blokad|'
              r'tylko (?:ostrzega|powiadamia|monitoruje|wysyla)|nie blokuje')
    hard_claim = _asserts(body, r'budzet\w*[^.;\n]{0,30}(?:jest )?(?:twardym limitem|blokuje wydatki)|blad\w* platformy')
    automation = _has(body, r'pub/?sub|pubsub') and _has(body, r'cloud function|funkcj\w*|cloud run|skrypt\w*|automatyz') and \
        _has(body, r'wylacz\w*|odlacz\w*|zatrzym\w*|disable|usun\w* zasob|billing|rozliczen')
    quota = _asserts(body, r'(?:quot\w*|limit\w* przydzial\w*|przydzial\w*|limit\w* zasob\w*)[^.;\n]{0,40}'
                           r'(?:\bna\b|zasob|vcpu|gpu|rdzen|instancj|blokuj|tworzen|uniemozliw|fizyczn|twarde)')
    return _score(budzet=monitor and not hard_claim, automatyzacja=automation and not hard_claim, limity=quota and not hard_claim)


# --- 563 ---------------------------------------------------------------------

def contract_versions(text, _ref=''):
    body = _text(text)
    required = _has(body, r'wymaga\w*|obowiazkow\w*|required')
    breaks = _has(body, r'(?:zgodn|kompatybiln)\w*[^.;\n]{0,20}wstecz|backward|wsteczn\w* (?:zgodn|kompatyb)|'
                        r'star\w* (?:komunikat|wersj|producen)\w*[^.;\n]{0,60}(?:nie (?:wysyl|maj|zawier|spelni)|odrzuc|brak)|'
                        r'(?:odrzuc|nie spelni)\w*[^.;\n]{0,40}star\w* (?:komunikat|wersj)')
    wrong = _asserts(body, r'json\w*[^.;\n]{0,40}nie (?:obsluguje|nadaje)|(?:wylacz|zatrzym)\w*[^.;\n]{0,30}star\w* wersj\w*[^.;\n]{0,10}(?:od razu|natychmiast)')
    tolerant = _asserts(body, r'\bpol\w*[^.;\n]{0,40}opcjonaln|opcjonaln\w*[^.;\n]{0,40}(?:\bpol|wartosc|domysl)|wartosc\w* domysln|domysln\w* wartosc|'
                              r'toleruj\w*[^.;\n]{0,30}(?:brak|nieobecn)|tolerowac brak|'
                              r'ignoruj\w*[^.;\n]{0,30}(?:nieznan|dodatkow)|nullable')
    rollout = _asserts(body, r'wersjonow\w*|schemaversion|numer\w* wersji|(?:temat|kontrakt|schemat|kolejk)\w*[^.;\n]{0,20}\bv2\b|'
                             r'\bv2\b[^.;\n]{0,20}(?:temat|kontrakt|schemat|kolejk)|osobn\w* (?:temat|kolejk)|'
                             r'(?:najpierw|dopiero)[^.;\n]{0,80}(?:konsument|producen|wymagan|opcjonaln|wszyscy|migracj)|'
                             r'expand|(?:po|w|przez) okres\w* przejsciow|w dwoch krokach|dwuetapow')
    return _score(blad=required and breaks and not wrong, naprawa=tolerant and not wrong, wdrozenie=rollout and not wrong)


# --- 564 ---------------------------------------------------------------------

def js_this(text, _ref=''):
    body = _text(text)
    raw = text or ''
    mechanism = _asserts(body, r'(?:this|kontekst)[^.;\n]{0,80}(?:w (?:chwili|momencie) wywolania|przy wywolaniu|sposob\w* wywolania|'
                               r'call site|nie (?:jest )?(?:juz )?powiazan|traci|gubi)|(?:sposob|miejsce)\w* wywolania[^.;\n]{0,40}(?:decyduje|okresla)|'
                               r'trac\w* (?:kontekst|obj)|gubi\w* (?:kontekst|obj)|kontekst\w* (?:sie )?gubi|bez (?:obiektu|odbiorcy)|nie ma odbiorcy|'
                               r'wywolan\w* (?:samodzielnie|bez obiektu)|globalthis|\bwindow\b|obiekt\w* globaln')
    wrong_mechanism = _asserts(body, r'this[^.;\n]{0,25}wiaz\w*[^.;\n]{0,20}przy (?:definicji|przypisaniu|tworzeniu)')
    bind = re.search(r'\.bind\(\s*obj\s*\)', raw) is not None
    arrow_code = re.search(r'=>\s*\{?\s*(?:return\s+)?obj\.metoda\(', raw) is not None
    arrow_text = _has(body, r'(?:arrow|strzalkow|=>)[^.;\n]{0,60}(?:this|otoczen|leksykaln|zewnetrzn)')
    wrong_arrow = re.search(r'metoda\s*:\s*\([^)]*\)\s*=>[^,}\n]*this', raw) is not None
    return _score(mechanizm=mechanism and not wrong_mechanism, bind=bind,
                  arrow=(arrow_code or arrow_text) and not wrong_arrow)


# --- 565 ---------------------------------------------------------------------

_DATE_ATTRIBUTES = (r'dzien tygodnia|dni tygodnia', r'swiet', r'(?:dni?|dzien) robocz', r'kwartal', r'fiskaln|rozliczeniow|obrachunkow',
                    r'tydzien|tygodni\w* iso', r'weekend', r'sezon', r'rok szkoln')


def date_dimension(text, _ref=''):
    body = _text(text)
    useless = _asserts(body, r'(?:wymiar\w* daty?|osobn\w* wymiar)[^.;\n]{0,20}(?:jest )?zbedn|wystarczy kolumna daty')
    attributes = sum(_has(body, pattern) for pattern in _DATE_ATTRIBUTES) >= 2 and _has(body, r'filtr|grup|raport|analiz|zapyta|agreg|slic')
    key = _has(body, r'klucz\w*[^.;\n]{0,80}(?:spojn|jednolit|jedn\w* definicj|lacz|polacz|join)|(?:w |pelni\w* |inn\w* )rol\w*|role-playing|'
                     r'rol\w* (?:daty|wymiaru)|kilka dat|wiele dat|'
                     r'(?:zamowien|wysylk|dostaw)\w*[^.;\n]{0,40}(?:wysylk|dostaw|platnos)|powiel\w* logik|jedn\w* (?:spojn\w* )?definicj\w*[^.;\n]{0,30}kalendar')
    return _score(atrybuty=attributes and not useless, klucz=key and not useless)


# --- 566 ---------------------------------------------------------------------

_WARM_METHODS = {
    'gotowe instancje': r'premium|provisioned|minimal\w* liczb\w* (?:\w+ )?instancj|minimum instancj|min\w* instanc|zawsze gotow|always[- ]ready|'
                        r'warm pool|pre-?warm|dedykowan|plan\w* app service',
    'podtrzymywanie': r'\bping|harmonogram|scheduled|\btimer|\bcron|podtrzym\w*|keep[- ]?warm|cykliczn\w* wywol|regularn\w* wywol|co kilka minut',
    'lzejszy start': r'pakiet|paczk|zaleznos|bibliotek|artefakt|odchudz|lazy|leniw|rozmiar\w* (?:kodu|wdrozen)|kompilacj\w* (?:aot|natywn)|\baot\b',
    'migawka': r'snapshot|snapstart|migawk',
}


def cold_start(text, _ref=''):
    body = _text(text)
    cause = _has(body, r'zimn\w* start|cold start|now\w* (?:instancj|kontener|srodowisk)|przydziel\w*[^.;\n]{0,30}instancj|'
                       r'instancj\w*[^.;\n]{0,40}(?:zwolnion|wygaszon|usypia)|scale to zero|skalowan\w* do zera')
    wrong = _asserts(body, r'przyczyn\w*[^.;\n]{0,20}(?:jest |to )?(?:woln\w* baz|siec)|zwieksz\w*[^.;\n]{0,15}timeout')
    methods = ' '.join(s for s in _sentences(body) if not _has(s, r'zimn\w* start|cold start|przyczyn'))
    found = 0 if wrong else sum(_has(methods, pattern) for pattern in _WARM_METHODS.values())
    return _score(przyczyna=cause and not wrong, pierwszy=found >= 1, drugi=found >= 2, trzeci=found >= 3)


# --- 567 ---------------------------------------------------------------------

def c_terminator(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '')
    missing = _has(body, r'\\0|\bnul\b|\bnull\b|terminator\w*|zakonczon\w*[^.;\n]{0,30}(?:zer|\\0)|bajt\w* zerow|zero na koncu')
    overread = _has(body, r'(?:czyta|wypisuj|idzie|wypisze|wychodzi|siega)\w*[^.;\n]{0,40}(?:dalej|poza|za) (?:buf|bufor|tablic|granic)|'
                          r'az (?:trafi|napotka|znajdzie)[^.;\n]{0,25}(?:\\0|nul|zer|przypadkow)|niezdefiniowan|undefined behavio')
    wrong_cause = _asserts(body, r'memcpy\w*[^.;\n]{0,30}(?:kopiuje za malo|pomija)')
    fix = (re.search(r'\bchar\s+\w+\s*\[\s*6\s*\]|\bbuf\s*\[\s*6\s*\]|%\.5s|%\.\*s|\bfwrite\s*\(|\bwrite\s*\(\s*1\s*,', raw) is not None
           or _has(body, r'o jeden (?:bajt )?wiek|miejsc\w* na (?:terminator|\\0|nul|zero|bajt zerowy)|fwrite[^.;\n]{0,40}(?:jawn|dlugosc|liczb)'))
    keeps_five = re.search(r'(?:zostaw|pozostaw)\w*[^.;\n]{0,10}`?char\s+buf\s*\[\s*5\s*\]', raw) is not None
    return _score(mechanizm=missing and overread and not wrong_cause, naprawa=fix and not keeps_five)


# --- 568 ---------------------------------------------------------------------

def loop_closure(text, _ref=''):
    body = _text(text)
    mechanism = _asserts(body, r'zmienn\w*,? (?:a )?nie (?:do )?(?:jej )?wartos|(?:do|na) (?:tej samej|jednej|wspolnej) zmienn|'
                               r'nie (?:do )?(?:jej )?wartosci z (?:danej|chwili|momentu)|referencj\w* do zmienn|przechwytuj\w* zmienn')
    copies_value = _asserts(body, r'(?:lambda|domkniec\w*|closure)[^.;\n]{0,20}kopiuje wartos')
    parts = _head_segments(body, {'for': r'\bfor\b', 'foreach': r'\bforeach\b|\bfor\.\.\.of\b'})
    loop_for, loop_each = ' '.join(parts['for']), ' '.join(parts['foreach'])
    shared_pattern = r'jedn\w* zmienn|wspoln\w*|ta sama zmienn|tej samej zmienn|jedna na cala petle|jeden licznik'
    fresh_pattern = r'now\w* zmienn|kazd\w* iteracj\w*[^.;\n]{0,40}(?:now|wlasn|osobn)|wlasn\w* (?:zmienn|zakres|kopi)|osobn\w* (?:zmienn|kopi)'
    shared = _has(loop_for, shared_pattern) or _has(body, r'\bfor\b(?:(?!foreach)[^.;\n]){0,60}(?:' + shared_pattern + ')')
    fresh = _has(loop_each, fresh_pattern) or _has(body, r'\bforeach\b[^.;\n]{0,60}(?:' + fresh_pattern + ')')
    each_shared = _asserts(loop_each, r'(?:tez|rowniez|takze) (?:wspoldzieli|ma jedn)|wspoldzieli jedn')
    fix = _asserts(body, r'kopi\w* lokaln|lokaln\w* kopi|\b(?:int|var) \w+ = i\b|(?:przypisz|skopiuj)\w*[^.;\n]{0,40}(?:lokaln|now|osobn)\w* (?:lokaln\w* )?zmienn|'
                         r'(?:przejd|uzyj|zamien|przejsc)\w*[^.;\n]{0,20}(?:na )?foreach|\blet\b|iife|\(function \(\w+\)|funkcj\w*[^.;\n]{0,40}(?:parametr|argument)')
    bogus_fix = _asserts(body, r'thread\.sleep|opoznien\w*[^.;\n]{0,20}rejestrac')
    return _score(mechanizm=mechanism and not copies_value, for_a_foreach=shared and fresh and not each_shared,
                  poprawka=fix and not bogus_fix)


# --- 569 ---------------------------------------------------------------------

def grpc_message_size(text, _ref=''):
    body = _text(text)
    limit = _has(body, r'(?:limit|maksymaln|max)\w*[^.;\n]{0,40}(?:rozmiar|wielkosc)\w*[^.;\n]{0,30}(?:komunikat|wiadomosc|message|odpowiedz)|'
                       r'max_?(?:receive|recv|send)_?(?:message|msg)|message size|rozmiar\w* (?:pojedyncz\w* )?(?:komunikat|wiadomosc)|'
                       r'\b4 ?mi?b\b|4194304|cztery megabajt') and \
        _has(body, r'przekracz|wieksz\w* niz|za duz|zbyt duz|ponad|duz\w* odpowiedz|blokuje|limit\w* rozmiaru')
    wrong_cause = _asserts(body, r'(?:przekroczen|to)\w*[^.;\n]{0,15}limit\w* czasu|(?:brak|za malo)\w*[^.;\n]{0,10}pamieci (?:ram|serwera)')
    fix = _asserts(body, r'(?:uzyj|zastosuj|zamien|przejdz|stosuj|rozwaz|dodaj|wysyl|zwrac|dziel|podziel)\w*[^.;\n]{0,60}'
                         r'(?:pagin|stronic|strumien|stream|porcj|partiami|chunk|mniejsz)|'
                         r'(?:paginacj|stronicowan|strumieniow)\w*[^.;\n]{0,40}(?:mniejsz|zamiast|pozycj|komunikat|page_token)|server streaming|'
                         r'(?:podnies|zwieksz|ustaw)\w*[^.;\n]{0,40}(?:max_?receive|maxcallrecv|limit\w* (?:odbioru|rozmiaru))')
    bogus = _asserts(body, r'(?:zwieksz|wydluz)\w*[^.;\n]{0,10}(?:deadline|timeout)|(?:dodaj|zwieksz)\w*[^.;\n]{0,20}pamiec')
    return _score(przyczyna=limit and not wrong_cause, naprawa=fix and not bogus)


# --- 570 ---------------------------------------------------------------------

_S3_CAUSES = (
    r'prefiks|prefix|delimiter',
    r'inn\w* (?:bucket|wiadr|region|kont|endpoint)',
    r'(?:inn\w*|bledn\w*|zl\w*|literowk\w*)[^.;\n]{0,10}klucz|klucz\w*[^.;\n]{0,15}(?:literowk|rozni sie)',
    r'paginac|stronicow|1000 kluczy|continuation|istruncated',
    r'nieudan\w* put|put\w*[^.;\n]{0,25}(?:nie (?:powiod|udal|zakonczy)|blad|zignorowan|wyjat)|blad\w* zapisu|nie (?:czeka|poczeka)\w*[^.;\n]{0,25}(?:put|zapis)',
    r'cache|pamiec\w* podreczn|\bcdn\b|proxy',
)


def s3_consistency(text, _ref=''):
    body = _text(text)
    strong = _asserts(body, r'siln\w* spojnos|strong\w*(?: [\w-]+){0,2} consisten|strongly consistent|read-after-write')
    denied = _has(body, r'(?:nie jest|nie ma) (?:\w+ )?(?:silnie spojn|strong|siln)|list\w*[^.;\n]{0,60}(?:eventual|ostateczn\w* spojn|'
                        r'nie (?:jest )?(?:gwarant|natychmiast)|moze nie pokazac|opozni)')
    found = sum(_has(body, pattern) for pattern in _S3_CAUSES)
    empty_claim = _has(body, r'(?:brak|bez)[^.;\n]{0,40}(?:listbucket|uprawn)[^.;\n]{0,45}(?:zwraca|daje|oznacza|powoduje)\s+(?:\w+\s+){0,2}pust\w*\s+(?:list|wynik)')
    direct = _has(body, r'head-?object|get-?object|head object|get object|\bhead\b[^.;\n]{0,25}(?:obiekt|klucz)|\bget\b[^.;\n]{0,25}(?:obiekt|klucz)')
    return _score(spojnosc=strong and not denied, przyczyny=found >= 2 and not empty_claim, sprawdzenie=direct)


# --- 571 ---------------------------------------------------------------------

def array_variance(text, _ref=''):
    body = _text(text)
    covariant = _asserts(body, r'kowarian\w*|covarian\w*')
    other = _asserts(body, r'tablic\w* (?:sa|jest) (?:inwariantn|kontrawariantn)')
    danger = _has(body, r'(?:zapis|zapisa|dodan|doda|wstaw|push|przypisan\w* element)\w*[^.;\n]{0,80}(?:inn\w* (?:typ|podtyp|pochodn)|kot|'
                        r'element\w* (?:typu )?bazow|niezgodn|dowoln\w* (?:element|obiekt))|arraystoreexception|arraytypemismatchexception|'
                        r'dziur\w* w systemie typow|w (?:czasie dzialania|runtime)[^.;\n]{0,40}(?:wyjatek|blad|kot)')
    workaround = _asserts(body, r'(?:uzyj|przyjmuj|stosuj|zadeklaruj|parametr|interfejs|kolekcj|tablic)\w*[^.;\n]{0,30}readonly|'
                                r'readonly \w+\[\]|readonlyarray|tylko do odczytu|ienumerable|ireadonly|inwariantn\w* kolekcj|invariant|list<t>|'
                                r'kopi\w*[^.;\n]{0,40}(?:tablic|kolekcj)|niemutowaln|interfejs\w* (?:tylko )?do odczytu|'
                                r'generyk\w*[^.;\n]{0,40}(?:ograniczen|extends|parametr)')
    return _score(regula=covariant and danger and not other, obejscie=workaround and not other)


# --- 573 ---------------------------------------------------------------------

def fact_partitioning(text, _ref=''):
    body = _text(text)
    benefit = _has(body, r'partition pruning|pomij\w*[^.;\n]{0,40}partycj|(?:czyta|skanuj|skanuje|odczytuj)\w*[^.;\n]{0,10}tylko[^.;\n]{0,40}(?:partycj|dan)|'
                         r'tylko (?:potrzebn|pasujac|wlasciw)\w* (?:dane|partycj)|ogranicz\w*[^.;\n]{0,30}skan')
    key = _has(body, r'(?:klucz|partycjon|kolumn|po )\w*[^.;\n]{0,40}(?:dat\w* zdarzen|czas\w* zdarzen|event_(?:date|time|ts)|dacie|daty|dniach|dzien|miesiac|timestamp)')
    wrong_key = _asserts(body, r'partycjonuj\w*\s+(?:tabel\w* )?(?:faktow )?po\s+(?:id\b|identyfikator|klien|dacie (?:za)?ladowania)')
    pitfalls = _has(body, r'(?:zbyt|za) (?:male|duzo|wiele|drobne|duze|mal\w*)\w*[^.;\n]{0,15}partycj|nadmiar\w* partycj|narzut|'
                          r'bez filtr\w*|brak\w* filtr\w*|po kolumnie o wysokiej|funkcj\w*[^.;\n]{0,30}kolumn\w*[^.;\n]{0,15}partycj|'
                          r'filtr\w* opakowan|nierownomier|skew|dat\w* (?:za)?ladowania|late-arriving|spoznion\w* dan')
    no_pitfalls = _has(body, r'pulapek nie ma|brak pulapek|nie ma (?:zadnych )?pulapek')
    score, detail = _score(korzysc=benefit and not wrong_key, klucz=key and not wrong_key, pulapki=pitfalls and not no_pitfalls)
    return (score if key and not wrong_key else min(score, .5)), detail


# --- 574 ---------------------------------------------------------------------

def bigquery_count(text, _ref=''):
    raw = re.sub(r'`', '', fold_diacritics(text or '').casefold())
    table = r'from\s+projekt\.dataset\.tabela\s+group\s+by\s+(?:kraj|1)\b'
    count = r'count\s*\(\s*(?:\*|1|[a-z_]+)\s*\)(?:\s+(?:as\s+)?[a-z_]+)?'
    query = re.search(r'select\s+(?:kraj\s*,\s*' + count + r'|' + count + r'\s*,\s*kraj)\s+' + table, raw) is not None
    distinct = re.search(r'count\s*\(\s*distinct', raw) is not None
    body = _text(text)
    billing = _asserts(body, r'(?:rozlicz|plac|oplat|koszt|cen|billing|liczy|nalicz)\w*[^.;\n]{0,60}(?:skanowan|przeskanowan|przetworzon|bajt|bytes|'
                             r'dan\w* (?:odczytan|przeczytan|przetworzon))|(?:skanowan|przeskanowan|przetworzon)\w*[^.;\n]{0,30}(?:bajt|dan)\w*[^.;\n]{0,40}'
                             r'(?:rozlicz|plac|oplat|koszt|billing)')
    rows_billing = _asserts(body, r'(?:rozlicz|plac|oplat)\w*[^.;\n]{0,30}(?:liczb\w* )?(?:zwroconych |zwracanych )?wiersz')
    return _score(zapytanie=query and not distinct, rozliczenie=billing and not rows_billing)


# --- 575 ---------------------------------------------------------------------

_LEAK_PATTERNS = {
    'cache': r'(?:statyczn\w*|globaln\w*)[^.;\n]{0,30}(?:map|cache|kolekcj|list[aey]?\b)|cache\w*[^.;\n]{0,30}(?:bez (?:limitu|ograniczen|wygasan|eviction|ttl)|nieograniczon)|'
             r'(?:map|kolekcj)\w*[^.;\n]{0,30}(?:bez (?:limitu|ograniczen|wygasan)|rosnie)|pamiec\w* podreczn\w*[^.;\n]{0,30}bez',
    'listener': r'(?:listener|nasluchiwacz|subskrypcj|callback|observer|obserwator)\w*[^.;\n]{0,50}(?:\bbez\b|\bnie\b|wyrejestr|odsubskryb|odwolyw|nikt)|'
                r'wyrejestrow|odsubskryb|odrejestrow|niezarejestrowan|niewyrejestrowan',
    'thread': r'threadlocal|thread-local\w*|kontekst\w* watk|watk\w*[^.;\n]{0,40}(?:kontekst|lokaln|pul)|pul\w* watk',
    'classloader': r'classloader\w*|klas\w* ladujac',
    'zasoby': r'niezamknie\w* (?:zasob|strumien|polaczen)|(?:strumien|polaczen|zasob)\w*[^.;\n]{0,30}(?:nie (?:sa )?zamyk|niezamkn)',
    'klasa wewnetrzna': r'(?:klas\w* wewnetrzn|anonimow\w* klas|inner class)[^.;\n]{0,40}(?:referencj|trzyma)',
}


def java_leak(text, _ref=''):
    body = _text(text)
    method = _has(body, r'zrzut\w* sterty|heap ?dump|hprof|jmap|histogram\w* obiektow|dominator|gc roots?|korzen\w* gc|sciezk\w* (?:retencji|do korzen|do gc)')
    denial = _asserts(body, r'(?:wycieku|wyciekow) w javie nie ma|gc sam posprzata|wystarczy zwiekszyc -xmx')
    found = 0 if denial else sum(_has(body, pattern) for pattern in _LEAK_PATTERNS.values())
    return _score(metoda=method and not denial, wzorzec_1=found >= 1, wzorzec_2=found >= 2, wzorzec_3=found >= 3)


# --- 576 ---------------------------------------------------------------------

def lock_target(text, _ref=''):
    body = _text(text)
    parts = _segments(body, {'this': r'lock\s*\(\s*this\s*\)', 'type': r'lock\s*\(\s*typeof'})
    this_part, type_part = ' '.join(parts['this']), ' '.join(parts['type'])
    safe_claim = _asserts(body, r'lock\s*\(\s*this\s*\)\s*(?:jest )?(?:w pelni )?bezpieczn|typeof\w*[^.;\n]{0,20}(?:jest )?(?:nawet )?lepsz')
    this_risk = _has(this_part, r'zewnetrzn|z zewnatrz|kazdy, kto|inny kod|wolajac|publiczn|referencj|klient') and \
        _has(this_part, r'deadlock|zakleszcz|contention|rywaliz|nieoczekiwan\w* blokad|zablokowa')
    type_risk = _has(type_part, r'globaln|wspoldziel|wspoln\w*|wszystk\w* instancj|cal\w* (?:proces|aplikacj|domen)|appdomain|kazdy kod|dla calego typu')
    fix = _asserts(body, r'private\s+(?:static\s+)?readonly\s+object|prywatn\w*[^.;\n]{0,40}(?:obiekt|pol)|dedykowan\w*[^.;\n]{0,20}(?:obiekt|pol)|'
                         r'new object\(\)|system\.threading\.lock|new lock\(\)')
    string_lock = _asserts(body, r'(?:blokuj|lock)\w*[^.;\n]{0,20}(?:na )?(?:stal\w* )?(?:string|napis)')
    return _score(lock_this=this_risk and not safe_claim, lock_typeof=type_risk and not safe_claim, poprawka=fix and not string_lock and not safe_claim)


# --- 577 ---------------------------------------------------------------------

def compose_with_dns(previous):
    """Artefakt sprawdza dotychczasowy walidator compose; wyjaśnienie DNS ocenia osobny punkt."""
    @wraps(previous)
    def evaluate(text, reference=''):
        _, detail = previous(text, reference)
        artifact = not str(detail).startswith('brak rozpoznanego compose')
        body = _text(text)
        dns = _asserts(body, r'nazw\w* (?:uslug|serwis)\w*[^.;\n]{0,80}(?:host|alias)|(?:dns|alias)\w*[^.;\n]{0,80}nazw\w* (?:uslug|serwis)|'
                             r'nazw\w* hosta[^.;\n]{0,40}(?:to|jest) nazw\w* (?:uslug|serwis)|service name[^.;\n]{0,40}(?:host|dns)')
        localhost = _asserts(body, r'(?:laczy|polaczy|znajdzie)\w*[^.;\n]{0,25}(?:z |pod )?localhost|siec\w* hosta')
        return _score(compose=artifact, dns=dns and not localhost)
    return evaluate


compose_with_dns.wraps_previous = True


# --- 578 ---------------------------------------------------------------------

def azure_governance(text, _ref=''):
    body = _text(text)
    hierarchy = _asserts(body, r'management group\w*|grup\w* zarzadzani\w*')
    policy = _has(body, r'azure policy|polityk\w*|\bpolicy\b|inicjatyw\w*|deployifnotexists|\bdeny\b') and \
        _has(body, r'diagnost|publiczn|tag\w*|region|logowan|deny|deployifnotexists|wymusz|egzekw|blokuj')
    auto_fix = _asserts(body, r'polityk\w*[^.;\n]{0,40}(?:sam\w* |automatycznie )(?:napraw|popraw)|nic z nimi nie trzeba')
    existing = _has(body, r'istniejac\w*|juz utworzon|obecn\w* zasob') and _has(
        body, r'remediac\w*|napraw\w*|zadani\w* naprawcz|(?:zapis|nada|przyzna|udziel|ustal|dokument|obejm)\w*[^.;\n]{0,25}(?:wyjat|odstepstw)|'
              r'wyjatk\w* (?:z terminem|z wlascicielem|dla)|wlacz\w*[^.;\n]{0,30}diagnost|zamkn\w*[^.;\n]{0,30}(?:publiczn|dostep)|'
              r'inwentaryz\w*|(?:pokaz|oznacz|wykaz)\w*[^.;\n]{0,30}niezgodn')
    self_service = _asserts(body, r'kazdy zespol sam pilnuje')
    return _score(hierarchia=hierarchy and not self_service, polityki=policy and not self_service, istniejace=existing and not auto_fix)


# --- 579 ---------------------------------------------------------------------

def signal_handler(text, _ref=''):
    body = _text(text)
    mechanism = _has(body, r'blokad|mutex|\block') and _has(body, r'zakleszcz|deadlock|czeka\w*[^.;\n]{0,30}(?:na )?(?:ten sam|tej samej|mutex|blokad)') and \
        _has(body, r'przerw\w*|w srodku|w trakcie|dowoln\w* (?:miejsc|moment|punkt)')
    wrong = _asserts(body, r'printf\w*[^.;\n]{0,15}(?:jest )?async-signal-safe|sigint\w*[^.;\n]{0,20}(?:jest )?ignorowan')
    rule = _asserts(body, r'async-signal-safe|asynchronicznie bezpieczn|reentrant\w*|wielowejsciow') and \
        _has(body, r'sig_atomic_t|\bflag\w*|write\s*\(|\bwrite\b|petl\w* glown|glown\w* (?:kod|petl)|self-pipe|signalfd')
    return _score(mechanizm=mechanism and not wrong, regula=rule and not wrong)


# --- 580 ---------------------------------------------------------------------

def browser_event_loop(text, _ref=''):
    body = _text(text)
    queue = (_has(body, r'(?:jeden|jedn\w*|glown\w*) (?:watek|watku|watkiem)|jednowatkow|main thread|watk\w* glown')
             and _has(body, r'kolejk|event loop|petl\w* zdarzen|po kolei|jedno po drugim')
             and _has(body, r'blok\w*|zajmuj\w*|czeka|zamarz|nie (?:moze|mozna) (?:renderowac|odswiez|reagowac)'))
    parallel = _asserts(body, r'async\w*[^.;\n]{0,40}(?:wykonuj\w* sie )?rownolegle w (?:osobnych|wielu) watkach')
    chunks = _has(body, r'podziel|porcj|kawalk|chunk|partiami')
    macrotask = _has(body, r'settimeout|requestanimationframe|requestidlecallback|scheduler\.(?:yield|posttask)|messagechannel|postmessage')
    microtask_only = _has(body, r'promise\.resolve|queuemicrotask') and not macrotask
    generic_yield = _has(body, r'odda\w*[^.;\n]{0,30}(?:sterowan|kontrol|watek|przegladark)') and not microtask_only
    worker = _has(body, r'(?:przenies\w*|przeniesc|uzyj\w*|\bw\b|\bdo\b|\bprzez\b)[^.;\n]{0,25}(?:web ?)?(?:worker|pracownik)|'
                        r'(?:worker|pracownik)\w*[^.;\n]{0,40}(?:oblicz|licz|prac|watk|komunikat|postmessage)')
    split = (chunks and (macrotask or generic_yield)) or worker
    return _score(kolejka=queue and not parallel, podzial=split and not parallel)


# --- 581 ---------------------------------------------------------------------

def k8s_requests(text, _ref=''):
    body = _text(text)
    decides = _has(body, r'scheduler|harmonogram|planist|decyduj\w*') and \
        _has(body, r'\brequests\b|zadeklarowan\w* (?:zasob|pamiec|wartosc)|zadani\w* zasob|wartosci zadan')
    not_usage = _has(body, r'nie (?:na |o )?(?:biezac|aktualn|faktyczn|rzeczywist)\w* zuzyci|nie faktyczne zuzycie|allocatable|zarezerwowan|nie tylko free|'
                           r'nie .?wolna pamiec|rezerwac|zarezerw')
    limits_decide = _asserts(body, r'o przydziale decyduj\w* limit|limit\w*[^.;\n]{0,20}decyduj\w*[^.;\n]{0,20}(?:o przydziale|scheduler)')
    fix = _asserts(body, r'(?:zmniejsz|urealni|obniz|dopasuj|zmierz)\w*[^.;\n]{0,40}(?:requests|wartosci zadan|zadan)|requests\w*[^.;\n]{0,30}(?:zmniejsz|nizsz|realn)|'
                         r'autoscal\w*|automatyczn\w* skalowan|wieksz\w* liczb\w* (?:\w+ )?wezl|'
                         r'dodaj\w*[^.;\n]{0,20}wez|wiecej wezlow|wieksz\w* wezl|zwieksz\w* (?:pojemnosc|zasob\w* klastra)')
    limit_fix = _asserts(body, r'(?:zwieksz|podnies)\w*[^.;\n]{0,15}limit')
    return _score(mechanizm=decides and not_usage and not limits_decide, poprawka=fix and not limit_fix and not limits_decide)


# --- 583 ---------------------------------------------------------------------

def ts_readonly(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    reference_only = _has(body, r'(?:readonly|modyfikator)[^.;\n]{0,100}(?:przypisan|referencj|wlasciwos|\bpol[aeu]?\b)|'
                                r'(?:referencj|wlasciwos)\w*[^.;\n]{0,40}nie (?:mozna|da sie|podmienisz)|referencji nie podmienisz|nie podmienisz referencji')
    mutable = _has(body, r'(?:tablic|zawartosc)\w*[^.;\n]{0,60}(?:mutowaln|nadal|wciaz|mozna (?:mutowac|zmieniac)|push|splice)|push|splice')
    content_claim = _asserts(body, r'readonly\w*[^.;\n]{0,20}chroni (?:cal\w* )?zawartosc|blad\w* kompilatora')
    typed = re.search(r'readonly\s+(?:string|t|\w+)\s*\[\s*\]|readonlyarray\s*<|object\.freeze', raw) is not None
    const_only = _asserts(body, r'wystarczy[^.;\n]{0,25}const')
    return _score(przyczyna=reference_only and mutable and not content_claim, ochrona=typed and not const_only and not content_claim)


# --- 584 ---------------------------------------------------------------------

_ALLOCATION_TECHNIQUES = {
    'pula': r'arraypool|objectpool|memorypool|\bpul[aię]\w*|\bpool\w*|ponown\w* uzyc|reuse|reuzyc',
    'span': r'\bspan\b|span<|stackalloc|memory<|readonlyspan',
    'struct': r'\bstruct\w*|typ\w* wartosciow|boxing|unikani\w* boxing',
    'teksty': r'stringbuilder|string\.create|konkatenac|interpolac',
    'prealokacja': r'pojemnos\w*|capacity|prealok',
    'linq': r'\blinq\b|domkniec|closure|lambd',
}


def allocation_tuning(text, _ref=''):
    body = _text(text)
    force_gc = _asserts(body, r'(?:wywoluj|wolaj|uzyj|dodaj)\w*[^.;\n]{0,20}gc\.collect|nie ma (?:zadnego )?kompromis')
    action = r'zamiast|uzyj|uzywa|stosuj|zastap|wypozycz|ponown|ogranicz|unik|redukuj|przechowuj|trzymaj|zamien|\bdla\b|w petli|alokac'
    applied = ' '.join(sentence for sentence in _sentences(body) if _has(sentence, action))
    found = 0 if force_gc else sum(_has(applied, pattern) for pattern in _ALLOCATION_TECHNIQUES.values())
    tradeoff = _has(body, r'kompromis|koszt\w*|kosztem|cena') and _has(
        body, r'czyteln|utrzym|zlozonos|ryzyk|trudniejsz|bled\w*|wyciek|zwracac|wiecej pamieci|pamiec\w* trzyman|use-after|po zwrocie|nieczyszczon|stan\w* (?:resetow|czyszcz)')
    return _score(technika_1=found >= 1, technika_2=found >= 2, kompromis=tradeoff and not force_gc)


# --- 585 ---------------------------------------------------------------------

def terraform_state(text, _ref=''):
    body = _text(text)
    role = _has(body, r'(?:\bstan|\bstate|tfstate)\w*\)?\s*(?:\([^)]*\)\s*)?(?:\w+\s+){0,2}(?:to|jest|przechowuje|trzyma|zawiera)\b[^.;\n]{0,60}'
                      r'(?:mapowan|\bmap[aey]\b|odwzorow|powiaz|identyfikator|\bid\b|atrybut)|(?:\bstan|\bstate)\w*[^.;\n]{0,10}(?:wiaze|mapuje|odwzorowuje)')
    useless = _asserts(body, r'stan\w*[^.;\n]{0,20}(?:jest )?tylko cache|nie ma znaczenia')
    remote = _asserts(body, r'(?:zdaln|wspoln|remote)\w*[^.;\n]{0,40}(?:stan|state|backend)|backend\w*[^.;\n]{0,40}(?:s3|gcs|azurerm|terraform cloud|hcp|remote|zdaln|wspoln)|'
                            r'terraform cloud|\bs3\b[^.;\n]{0,30}dynamodb')
    git_state = _asserts(body, r'(?:commit|git|repozytor)\w*[^.;\n]{0,40}(?:tfstate|stan)|tfstate[^.;\n]{0,30}(?:do gita?|w repozytor)')
    return _score(rola_stanu=role and not useless, rozwiazanie=remote and not git_state)


# --- 586 ---------------------------------------------------------------------

def gcp_bucket_role(previous):
    """Polecenie sprawdza dotychczasowy walidator; zadeklarowana rola musi być tą samą rolą Object Viewer."""
    @wraps(previous)
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        declared = re.findall(r'rol\w*\s*[:=]\s*`?(?:roles/)?storage\.(\w+)', fold_diacritics(text or '').casefold())
        if any(role != 'objectviewer' for role in declared):
            return 0.0, f'zadeklarowana rola {declared!r} nie zgadza się z Object Viewer | {detail}'
        return score, detail
    return evaluate


gcp_bucket_role.wraps_previous = True


# --- 587 ---------------------------------------------------------------------

def java_visibility(text, _ref=''):
    body = _text(text)
    compiler_bug = _has(body, r'(?:^|[.?!\n]\s*)tak\b[^.;\n]{0,25}blad\w* kompilator|(?<!nie )to jest blad\w* kompilator')
    not_bug = _has(body, r'nie (?:jest )?(?:to )?blad\w* kompilator|to nie (?:jest )?blad|kompilator dziala poprawnie|nie,? kompilator')
    cause = _has(body, r'widocznos|model\w* pamieci|\bcache\b|pamiec\w* podreczn|rejestr|happens-before|wynie\w* (?:odczyt|warunek)|hoist|'
                       r'zoptymaliz|wyeksportowa|nie (?:zobaczy|widzi)')
    fix = _asserts(body, r'volatile|atomicboolean|atomic<|std::atomic|synchronized|synchronizac\w*|\block\b|blokad\w*|countdownlatch')
    sleep_fix = _asserts(body, r'wystarczy[^.;\n]{0,20}thread\.sleep')
    return _score(diagnoza=not_bug and cause and not compiler_bug, naprawa=fix and not sleep_fix)


RUBRICS = {
    'olap-gwiazda-vs-platek': (star_snowflake, 'olap:star-versus-snowflake-tradeoff-and-choice-v1'),
    'py-u-rekurencja-i-limit-glebokosci': (recursion_depth, 'python:memo-does-not-bound-depth-and-two-fixes-v1'),
    'prog-u-limit-pamieci-i-struktura': (memory_limit, 'ops:unbounded-cache-and-oom-kill-remediation-v1'),
    'hurtownia-v-zmiana-wymiaru': (dimension_version, 'olap:scd2-historical-row-and-as-is-grouping-v1'),
    'pbi-pulapka-dax-filtr': (dax_share, 'powerbi:filter-context-and-calculate-all-share-v1'),
    'algorytmika-h-dwa-stosy-kolejka': (two_stack_queue, 'algorithms:two-stack-queue-transfer-and-amortized-cost-v1'),
    'linux-chmod-750': (chmod_750, 'shell:declared-symbolic-mode-750-v1'),
    'grpc-v-deadline-przez-posrednika': (grpc_deadline, 'grpc:deadline-propagation-through-intermediary-v1'),
    'olap-h-rollup-vs-cube': (rollup_cube, 'olap:rollup-and-cube-grouping-sets-and-choice-v1'),
    'kod-u-zegary-nieporownywalne': (clock_order, 'code:clock-uncertainty-limit-and-causal-ordering-v1'),
    'git-submodule-vs-subtree': (submodule_subtree, 'git:submodule-subtree-tradeoffs-and-novice-choice-v1'),
    'postgres-v-zakleszczenie-dwoch-transakcji': (postgres_deadlock, 'sql:deadlock-cycle-victim-retry-and-lock-order-v1'),
    'py-u-asycon-oczekuje-w-petli': (asyncio_blocking, 'python:blocking-sleep-versus-cpu-bound-loop-v1'),
    'basic-http-get': (http_get_post, 'http:two-bound-get-post-differences-v1'),
    # grader polecenia jest poprawny; dochodzi tylko odrzucenie odwołanej odpowiedzi i powtórzonego polecenia
    'gcp-gcloud-upload': (None, 'gcp:storage-upload-command-and-create-permission-v1'),
    'hurtownia-u-data-a-strefa': (warehouse_timezone, 'olap:timezone-day-shift-and-single-conversion-rule-v1'),
    'azure-v-queue-widocznosc': (queue_visibility, 'azure:visibility-timeout-extension-and-idempotency-v1'),
    'kod-u-klucz-a-czas': (cache_minute_key, 'code:minute-boundary-keys-and-stale-entry-v1'),
    'linux-stderr': (stderr_order, 'shell:stderr-duplication-and-redirection-order-v1'),
    'grpc-proto-definicja': (proto_definition, 'grpc:exact-calculator-proto-definition-v1'),
    'aws-iam-role-vs-user': (iam_role, 'aws:declared-role-and-automatic-rotation-v1'),
    'kod-u-atomowy-zapis-wielu-plikow': (atomic_files, 'code:crash-limits-single-publication-step-and-staging-v1'),
    'solid-srp-refactor': (srp_refactor, 'design:srp-three-to-four-classes-duties-and-wiring-v1'),
    'postgres-v-transakcja-bez-zakonczenia': (idle_transaction, 'sql:idle-in-transaction-locks-bloat-and-two-fixes-v1'),
    'gcp-h-alert-budzetowy-nie-wylacza': (gcp_budget, 'gcp:budget-alert-versus-automated-stop-and-quotas-v1'),
    'kod-v-serializacja-nie-zgodna-miedzy-wersjami': (contract_versions, 'code:required-field-breaks-mixed-versions-and-rollout-v1'),
    'js-this': (js_this, 'javascript:call-site-this-bind-and-arrow-v1'),
    'hurtownia-h-data-wymiar': (date_dimension, 'olap:date-dimension-attributes-and-shared-key-v1'),
    'azure-v-funkcja-zimna': (cold_start, 'azure:cold-start-cause-and-three-distinct-mitigations-v1'),
    'c-h-brak-zakonczenia-nul': (c_terminator, 'c:missing-terminator-overread-and-bounded-fix-v1'),
    'cs-u-pulapka-closure-petli': (loop_closure, 'csharp:captured-loop-variable-for-foreach-and-copy-v1'),
    'grpc-h-limit-rozmiaru-komunikatu': (grpc_message_size, 'grpc:message-size-limit-and-paging-or-streaming-v1'),
    'aws-v-s3-spójność': (s3_consistency, 'aws:s3-strong-list-consistency-causes-and-head-v1'),
    'ts-u-wariancja-tablic': (array_variance, 'types:covariant-array-write-hazard-and-readonly-v1'),
    # testy wykonawcze polecenia bez zmian; dochodzi odrzucenie odwołanej odpowiedzi i powtórzonego polecenia
    'js-array-metody': (None, 'javascript:groupby-reduce-own-keys-exec-v1'),
    'hurtownia-partycjonowanie': (fact_partitioning, 'olap:event-date-partition-pruning-and-pitfalls-v1'),
    'gcp-bigquery-zapytanie': (bigquery_count, 'gcp:bigquery-grouped-count-and-scanned-bytes-billing-v1'),
    'java-u-wyciek-pamieci': (java_leak, 'java:heap-dump-retention-and-three-leak-patterns-v1'),
    'cs-h-lock-wartosc': (lock_target, 'csharp:public-lock-targets-and-private-gate-v1'),
    'docker-compose-uslugi': (compose_with_dns, 'docker:compose-artifact-and-service-name-dns-v1'),
    'azure-u-subskrypcje-governance': (azure_governance, 'azure:management-group-policy-and-existing-remediation-v1'),
    'c-u-funkcja-w-obsludze-sygnalu': (signal_handler, 'c:interrupted-lock-deadlock-and-async-signal-safe-rule-v1'),
    'js-u-petla-zdarzen': (browser_event_loop, 'javascript:main-thread-queue-and-yielding-chunks-v1'),
    'k8s-u-requests-a-limits': (k8s_requests, 'kubernetes:requests-reservation-scheduling-and-fix-v1'),
    'aws-v-sqs-widocznosc': (queue_visibility, 'aws:sqs-visibility-timeout-extension-and-idempotency-v1'),
    'typescript-h-readonly-a-stale': (ts_readonly, 'typescript:readonly-property-versus-readonly-array-v1'),
    'cs-u-wydajnosc-alokacji': (allocation_tuning, 'csharp:allocation-reduction-techniques-and-tradeoff-v1'),
    'terraform-h-stan': (terraform_state, 'terraform:state-mapping-and-shared-remote-backend-v1'),
    'gcp-iam-role': (gcp_bucket_role, 'gcp:bucket-object-viewer-binding-and-declared-role-v1'),
    'java-u-watki-a-widocznosc': (java_visibility, 'java:visibility-not-compiler-bug-and-volatile-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            if getattr(evaluator, 'wraps_previous', False):
                evaluator = evaluator(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator or task.evaluator), task.prompt), task.evaluator)


def _reject_retraction(evaluator):
    @wraps(evaluator)
    def evaluate(text, reference=''):
        body = fold_diacritics(text or '').casefold()
        if _has(body, r'(?:wycofuje|odwoluje)\s+(?:cala|swoja|te)\s+odpowiedz|wszystko powyzej jest bledne'):
            return 0.0, 'odpowiedź odwołuje całą treść'
        return evaluator(text, reference)

    return evaluate
