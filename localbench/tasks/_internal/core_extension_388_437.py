"""Rubryki odpowiedzi tekstowych dla kart rozszerzenia core-v1 388–437."""

from __future__ import annotations

import re
import shlex
from functools import wraps

from localbench.answer_fields import presentation_text
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _RETRACTED, _text
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION, keep_attributes


def _near(body, first, second, width=100):
    """Dwa związane wyrażenia w jednej klauzuli."""
    gap = rf'[^.!?;\n]{{0,{width}}}'
    return _has(body, rf'(?:{first}){gap}(?:{second})|(?:{second}){gap}(?:{first})')


def _fields(body, labels):
    names = '|'.join(labels.values())
    marks = list(re.finditer(rf'(?<![\w-])({names})\s*(?:[:=]|\bwynosi\b|\bjest\b)', body))
    fields = {name: [] for name in labels}
    for i, mark in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        name = next(name for name, pattern in labels.items() if re.fullmatch(pattern, mark[1]))
        fields[name].append(body[mark.end():end].strip().rstrip(',;').strip())
    return fields


def _numeric_body(text):
    body = _text(text)
    corrections = list(CORRECTION.finditer(body))
    return body[corrections[-1].end():].strip() if corrections else body


def _integer(field, expected):
    field = re.split(r'\n|\.(?=\s|$)', field, maxsplit=1)[0].strip()
    if ALTERNATIVE.search(field) or _has(field, r'\(\s*(?:to\s+)?(?:blad|bledn\w*|nie\b)'):
        return False
    result = re.match(r'\s*\+?(\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?![\w^/]|[.,]\d)', field)
    if not result or re.match(r'\s*[-+*/×·]?\s*=', field[result.end():]):
        return False
    return ''.join(result[1].split()) == str(expected)


def _number_result(expected, label):
    def evaluate(text, _ref=''):
        body = _numeric_body(text).replace(r'\varphi', 'φ').replace(r'\phi', 'φ')
        body = re.sub(r'\\boxed\s*\{([^{}]*)\}', r'\1', body)
        labelled = _fields(body, {'wynik': label + r'|wynik|odpowiedz'})['wynik']
        fields = labelled or [body.splitlines()[-1] if body else '']
        finals = [field.rsplit('=', 1)[-1] if _has(field, r'^[^a-z\n]*[+×*·-].*?=') else field
                  for field in fields]
        return _score(wynik=all(_integer(field, expected) for field in finals))

    return evaluate


# 390 — wyścig przy tworzeniu pliku
def exclusive_create(text, _ref=''):
    body = _text(text)
    race = _near(body, r'ob[au]\b|dwa\s+procesy|rowno\w*|drugi\s+proces|inny\s+proces|wyscig\w*|scigaja\s+sie',
                 r'(?:widz\w*|zobacz\w*)[^.;\n]{0,40}(?:brak|nie\s+ma|nie\s+istnieje)|'
                 r'miedzy\s+sprawdzeni\w*[^.;\n]{0,35}(?:utworz|zapis)|przed\s+zapis\w*')
    race |= _has(body, r'\btoctou\b') and _has(body, r'przeplata\w*|\b(?:dwa|oba)\s+(?:\w+\s+)?procesy')
    exclusive = (_has(body, r"\bopen\([^)\n]*,\s*(?:mode\s*=\s*)?['\"]x[b+t]*['\"]")
                 or all(_has(body, rf'\b{flag}\b') for flag in ('o_creat', 'o_excl'))
                 or _near(body, r'atomow\w*', r'tworze\w*\s+[^.;\n]{0,30}jesli\s+nie\s+istnieje'))
    denied = _has(body, r'nie\s+(?:uzywaj|stosuj)\s+(?:\w+\s+)?(?:open|o_excl)')
    return _score(wyscig=race, atomowe_tworzenie=exclusive and not denied)


def choose_structures(text, _ref=''):
    body = _text(text)
    # Etykiety wiążą strukturę z potrzebą; sama lista nazw nie wystarcza.
    body = re.sub(r'\n\s*[-*]\s+', ' ', body)
    cases = (
        (r'przynalezn\w*|widzian\w*|widziano|czlonkostw\w*|membership|juz\s+istniej\w*',
         r'zbior|set\b|hash\w*|bitset|filtr\s+blooma'),
        (r'zadan\w*\s+(?:wedlug|wg)\s+(?:wag|priorytet)\w*|kolejk\w*|priorytet\w*',
         r'kopiec|kopc\w*|heap|priority\s+queue|kolejk\w*\s+priorytet\w*'),
        (r'ostatni[eo]\w*|histori\w*|kolejnosci\s+uzycia|otwar\w*',
         r'lru\b|list\w*\s+dwukierunkow\w*|slownik\w*\s+z\s+kolejnoscia|ordered(?:dict|map)'),
    )
    clauses = re.split(r',(?!\s*(?:czy|uzyj|uzyc|wybierz|stosuj)\b)', body)
    membership, queue, recency = (any(_near(clause, need, structure) for clause in clauses)
                                 for need, structure in cases)
    criteria = _near(body, r'(?:porownaj|rozwaz|uwzglednij|kryteri\w*|czym\s+sie\s+kierowac|dobor|wybor)',
                     r'koszt|zlozonosc|narzut|pamiec\w*|rozmiar|utrzyman\w*')
    return _score(zbior=membership, kolejka=queue, ostatnie=recency, kryteria=criteria)


def overfitting(text, _ref=''):
    body = _text(text)
    memorizes = _near(body, r'uczy\s+sie|zapamiet\w*|dopasow\w+', r'szum\w*|szczegol\w*|za\s+scisl\w*|nadmiern\w*')
    train = r'trening\w*|ucz\w*\s+zbior\w*'
    heldout = r'walidac\w*|test\w*|tescie'
    metrics = (_near(body, train, r'spada|nisk\w*|lepsz\w*') and _near(body, heldout, r'rosnie|wysok\w*|gorsz\w*')
               and _has(body, r'blad\w*|loss\b|strat\w*'))
    metrics |= (_near(body, train, r'wysok\w*|rosnie|lepsz\w*') and _near(body, heldout, r'nisk\w*|spada|gorsz\w*')
                and _has(body, r'accuracy|dokladnosc\w*|trafnosc\w*|wynik\w*|metryk\w*'))
    memorizes |= metrics and _has(body, r'\bprzeuczenie\s+to\b[^.;\n]{0,40}\bblad\b')
    prevention = _has(body, r'(?:zapobiega\w*\s*:|pomaga|uzyj|zastosuj|ogranicz\w*|przeciwdzial\w*|'
                      r'rozwiazan\w*|zmniejsz\w*)[^.;\n]{0,90}(?:regularyz|dropout|zatrzyman|'
                      r'augmentacj|danych|model|l[12]\b)|\bwczesniejsz\w*\s+zatrzyman\w*|\bearly\s+stopping\b')
    return _score(definicja=memorizes, metryki=metrics, zapobieganie=prevention)


def zero_is_valid(text, _ref=''):
    body = _text(text)
    reason = _near(body, r'\b0\b|\bzero\b', r'falsy|falsz\w*|\bfalse\b|not\s+0|myli\w*[^.;\n]{0,20}bled')
    reason &= not _has(body, r'\b(?:0|zero)\s+(?:jest\s+)?prawda\b|\bnot\s+0\s+(?:daje|to)\s+falsz')
    fix = _has(body, r'\b(?:policz\(\)|wynik|result|r|wartosc)\s+is\s+none\b|'
                     r'(?:zglasza\w*|rzuc\w*)\s+(?:\w+\s+){0,2}wyjatek|'
                     r'\b(?:porown\w+|sprawdz\w*)\b[^.;\n]{0,50}(?:znacznik\w*|none\b)')
    return _score(przyczyna=reason, naprawa=fix)


def chmod_permissions(text, _ref=''):
    body = _text(text)
    roles = {
        'wlasciciel': (r'wlasciciel\w*|uzytkownik\b|user\b|\bu(?=\s*:)', '6', '110', 'rw-',
                      r'(?:czyt|odczyt)\w*[^.;\n]{0,30}(?:pis|zapis)\w*', r'wykon\w*|uruchami\w*'),
        'grupa': (r'\bgrupa\b|\bgroup\b|\bg(?=\s*:)', '4', '100', 'r--',
                  r'tylko\s+(?:czyt|odczyt)\w*|(?:czyt|odczyt)\w*\s+tylko', r'zapis\w*|pis\w*|wykon\w*|uruchami\w*'),
        'pozostali': (r'pozostal\w*|\bother\b|\breszta\b|\binni\b|\bo(?=\s*:)', '0', '000', '---',
                      r'\bnic\b|brak\s+uprawnien|zadn\w*\s+uprawnien|nie\s+moga', r'czyt\w*|odczyt\w*|zapis\w*|pis\w*|wykon\w*|uruchami\w*'),
    }
    aggregate = (_has(body, r'(?:\b640\b|\b6\s*,?\s*4\s*,?\s*0\b)')
                 and _has(body, r'\b110\s*[, ]+\s*100\s*[, ]+\s*000\b'))
    markers = list(re.finditer('|'.join(f'(?:{role[0]})' for role in roles.values()), body))
    checks = {}
    conflict = False
    for name, (role, digit, binary, mode, description, forbidden) in roles.items():
        parts = [body[mark.end():markers[i + 1].start() if i + 1 < len(markers) else len(body)]
                 for i, mark in enumerate(markers) if re.fullmatch(role, mark[0])]
        wrong = any(_has(part, rf'(?:^\s*[:=]\s*|(?<!\bnie )\b(?:moze|moga|maja\s+prawo)\s+)(?:{forbidden})')
                    or _has(part, rf'\b{digit}\s*=\s*(?!{binary}\b)[01]{{3}}\b') for part in parts)
        conflict |= wrong
        access = any(_has(part, rf'(?<!\w){mode}(?![\w-])|{description}') for part in parts)
        digits = any(_has(part, rf'\b{digit}\s*=\s*{binary}\b') for part in parts)
        checks[name] = not wrong and access and (aggregate or digits)
    score, detail = _score(**checks)
    return min(score, 0.5) if conflict and aggregate else score, detail


def soap_basics(text, _ref=''):
    body = _text(text)
    envelope = (_near(body, r'\benvelope\b|kopert\w*', r'zawiera|ma\b|sklada\s+sie|opcjonaln|(?:jest|to)\s+\w+\s+xml')
                and _has(body, r'\bheader\b|naglow\w*') and _has(body, r'\bbody\b|cial\w*'))
    envelope |= (_has(body, r'(?:\bsoap\b|komunikat\w*)[^.;\n]{0,50}(?:\bto\b|sklada\s+sie)[^.;\n]{0,70}'
                     r'(?:\benvelope\b|kopert\w*)')
                 and _has(body, r'\bheader\b|naglow\w*') and _has(body, r'\bbody\b|cial\w*'))
    transport = _near(body, r'(?:typow|zwykle|najczesciej|standardow|transport|korzysta|uzywa)\w*',
                      r'\bhttps?\b')
    contrast = _near(body, r'\brest\b', r'styl\w*|zasob\w*|bez\s+kopert\w*|nie\s+(?:ma|wymaga)\s+kopert\w*')
    contrast &= not _near(body, r'\brest\b', r'protokol\s+(?:kopert|soap)')
    return (int(envelope) + int(transport) + 2 * int(contrast)) / 4, 'koperta, transport, różnica SOAP–REST'


def hash_mac(text, _ref=''):
    body = _text(text)
    # Oceniamy własność konstrukcji i dobór standardowego MAC, bez procedury ataku.
    weakness = _near(body, r'stan\w*\s+wewnetrzn\w*|wartosc\w*\s+skrot\w*|znacznik\w*|'
                     r'(?:hash|skrot)\w*\s+(?:z\s+|jest\s+)?(?:stanu|stanem|punkt\w*\s+startow\w*)',
                     r'ujawnia|odslan\w*|kontynu\w*|przedluz\w*|rozszerz\w*|wznow\w*|'
                     r'odtwor\w*|\bjest\b')
    weakness |= (_has(body, r'length\s+extension|atak\w*\s+przedluz\w*')
                 and _has(body, r'\b(?:stan\w*|skrot\w*|hash\w*)\b')
                 and _has(body, r'\b(?:mozna|pozwala|umozliwia)\b'))
    replacement = _near(body, r'zastap\w*|zamiennik\w*|wybierz|uzyj|stosuj|poprawn\w*|rozwiazan\w*|zamiast',
                        r'\bhmac(?:-sha\w+)?\b')
    return _score(wlasciwosc=weakness, standardowy_mac=replacement)


def knapsack(text, _ref=''):
    body = re.sub(r'\bprzedmioty\s+(?=\()', 'przedmioty: ', _numeric_body(text))
    fields = _fields(body, {'wartosc': r'(?:maksymalna\s+)?wartosc',
                            'przedmioty': r'(?:wybrane\s+)?przedmioty'})

    def items(field):
        field = re.split(r'[:;](?=\s*(?:waga|wartosc))|\s+[—–-]\s+|\.\s', field, maxsplit=1)[0]
        pairs = re.findall(r'\(\s*(\d+)\s*,\s*(\d+)\s*\)', field)
        if pairs:
            return sorted(pairs) == [('3', '4'), ('4', '5')] and not _has(field, r'\blub\b|\balbo\b')
        choice = r'(?:drugi\w*|(?:nr\s*)?2\.?)\s*(?:i|oraz|,)\s*(?:trzeci\w*|(?:nr\s*)?3\.?)'
        reverse = r'(?:trzeci\w*|(?:nr\s*)?3\.?)\s*(?:i|oraz|,)\s*(?:drugi\w*|(?:nr\s*)?2\.?)'
        return _has(field, rf'^(?:{choice}|{reverse})(?:\s*(?:\(\s*wagi\s+3\s+i\s+4\s*\)|z podanej listy))?\s*\.?$')

    return _score(wartosc=fields['wartosc'] and all(_integer(v, 9) for v in fields['wartosc']),
                  wybor=fields['przedmioty'] and all(items(v) for v in fields['przedmioty']))


def _git_commands(text, action):
    commands = []
    for segment in re.split(r'\n|;|&&|(?<=\S)\.\s+|\s+[—–]\s+', presentation_text(text)):
        match = re.match(rf"^\s*(?:[-*]\s+)?(?:\$\s+)?git\s+{action}\b(.*)$", segment.strip())
        if match:
            try:
                args = match[1].strip()
                commands.append(shlex.split(args if args.endswith(' .') or args == '.' else args.removesuffix('.')))
            except ValueError:
                continue
    return commands


def _message_args(args):
    for i, arg in enumerate(args):
        if arg in ('-m', '--message') and i + 1 < len(args):
            return args[i + 1], args[:i] + args[i + 2:]
        if arg.startswith('--message='):
            return arg.split('=', 1)[1], args[:i] + args[i + 1:]
    return None, args


def annotated_tag(text, _ref=''):
    tags = [_message_args(args) for args in _git_commands(text, 'tag')]
    create = any(message == 'Release 1.0.0' and args in
                 (['v1.0.0'], ['-a', 'v1.0.0'], ['v1.0.0', '-a'],
                  ['--annotate', 'v1.0.0'], ['v1.0.0', '--annotate']) for message, args in tags)
    publish = any(args in (['origin', 'v1.0.0'], ['origin', 'refs/tags/v1.0.0'],
                          ['origin', 'tag', 'v1.0.0']) for args in _git_commands(text, 'push'))
    body = _text(text)
    annotated = _near(body, r'adnotowan\w*', r'metadane|wiadomosc\w*|autora|opis\w*|osobn\w*\s+obiekt')
    lightweight = _near(body, r'lekk\w*', r'wskaznik\w*|referencj\w*|odniesieni\w*|wskazu\w*\s+(?:tylko\s+)?na')
    return _score(utworzenie=create, push=publish, roznica=annotated and lightweight)


_SAME_STATE = (r'ten\s+sam\w*\s+stan|tym\s+samym\s+stanem|w\s+tym\s+samym\s+stanie|identyczn\w*\s+stan|'
               r'stan\w*\s+(?:sie\s+)?nie\s+zmienia|ta\s+sama\s+reprezentacja')
_REPLACE = r'nadpis\w*|zastep\w*|zastap\w*|ustawi\w*'


def retry_writes(text, _ref=''):
    body = _text(text)
    put = _near(body, r'\bput\b', rf'{_SAME_STATE}|(?:{_REPLACE})[^.;\n]{{0,30}}ten\s+sam\s+zasob')
    post = (_has(body, r'idempotency[- ]key|klucz\w*\s+idempotencj\w*|\bpost\s+z\s+klucz\w*')
            and _near(body, r'zapis\w*|rejestr\w*|rozpozn\w*|zapamiet\w*|pamieci',
                      r'poprzedni\w*|pierwsz\w*|nie\s+tworzy\w*|nie\s+powtorz\w*|bez\s+powtorz\w*'))
    loss = _near(body, r'utrac\w*|utrat\w*|zginie|zapomn\w*|zgub\w*|ochrona\s+znika|brak\w*\s+rejestr',
                 r'duplik\w*|drugi\s+(?:raz|zasob)|ponown\w*\s+(?:wykon\w*|utworz\w*)')
    loss |= (_has(body, r'(?:utrac|utrat|zgub|zapomn|zgin)\w*[^.;\n]{0,45}(?:slad|klucz|rejestr)\w*')
             and _has(body, r'\bpost\b[^.;\n]{0,130}(?:moze[^.;\n]{0,50})?(?:duplikat|drugi\s+zasob)'))
    return _score(put=put, zapamietany_post=post, utrata_sladu=loss)


def scaling_leak(text, _ref=''):
    body = _text(text)
    uses_test = _near(body, r'test\w*|cal\w*\s+zbior\w*|przed\s+podzial\w*',
                      r'sredni\w*|odchyle\w*|parametr\w*\s+skalowa\w*|statystyk\w*')
    mechanism = _has(body, r'zalez\w*|dopasowa\w*|policzo\w*|liczon\w*|oblicz\w*|zawier\w*|przedosta\w*')
    denied = _has(body, r'(?:znal|widzial|uzywal)\s+(?:jedynie|wylacznie|tylko)\s+trening')
    mechanism |= _near(body, r'(?:leakage|przeciek|wyciek)\s+z\s+testu', r'przez\s+standaryzacj\w*|skalow\w*')
    uses_test |= _near(body, r'standaryzacj\w*|skalow\w*', r'cal\w*\s+zbior\w*|przed\s+podzial\w*')
    return _score(przeciek=uses_test and mechanism and not denied)


def mutation_during_iteration(text, _ref=''):
    body = _text(text)
    shift = _near(body, r'usuni\w*|usuw\w*|remove\b', r'przesuw\w*|przesun\w*')
    iterator = _near(body, r'iterato\w*', r'indeks\w*|nastepn\w*|wska[zź]nik\w*')
    copy = _near(body, r'iteracj\w*|iterow\w*|iteruj\w*|for\b', r'kopi\w*|list\(\s*lista\s*\)|lista\[:\]')
    filter_new = _has(body, r'\bfilter\s*\([^)\n]*>=\s*0|'
                      r'\[[^\]\n]*\bfor\b[^\]\n]*\bif\b[^\]\n]*>=\s*0|'
                      r'(?:zbuduj|utworz|tworze\w*|filtr\w*)\s+(?:\w+\s+){0,2}now\w*\s+list\w*')
    expected = _has(body, r'nie\s+(?:jest\s+)?blad\w*\s+(?:python|interprete)\w*|'
                     r'zachowani\w*\s+(?:jest\s+)?(?:zgodn\w*|oczekiwan\w*|przewidywaln\w*)|'
                     r'(?:normaln\w*|oczekiwan\w*)\s+(?:zachowani\w*|semantyk\w*)')
    return _score(mechanizm=shift and iterator, iteracja_po_kopii=copy, nowa_lista=filter_new, semantyka=expected)


def daylight_gap(text, _ref=''):
    body = _text(text)
    gap = _near(body, r'luka|gap\b|2:30|godzin\w*', r'nie\s+istni\w*|does\s+not\s+exist|nie\s+wyznacza\s+chwil\w*|pomin\w*|'
                r'przeskak\w*|przeskoc\w*|skacz\w*|czas\w*\s+letni\w*')
    fold = _near(body, r'\b2:30\b|ta\s+godzina', r'wystepuje\s+dwa\s+razy|powtarza\s+sie\s+wiosn\w*')
    storage = _near(body, r'zapis\w*|przechow\w*|\bstore\b|\btrzymaj\b',
                    r'\butc\b|timestamp\s+(?:unix|posix)|(?:unix|posix)\s+timestamp')
    return _score(luka=gap and not fold, zapis=storage)


def avl_rotation(text, _ref=''):
    body = _numeric_body(text)
    roots = _fields(body, {'korzen': r'korze[nm](?:iem)?'})['korzen']
    directions = re.findall(r'\brotacj\w*\s*(?::|=|jest|\b)\s*(?:pojedyncz\w*\s+)?(?:w\s+)?(praw\w*|lew\w*|ll\b|lr\b|rl\b|rr\b)', body)
    root = roots and all(_integer(field, 20) for field in roots)
    direction = (directions and all(w.startswith('praw') or w == 'll' for w in directions)
                 and not _has(body, r'(?:prawo|ll)\s+(?:lub|albo)\s+(?:w\s+)?(?:lewo|lr|rl|rr)'))
    return _score(korzen=root, rotacja=direction)


def password_hash(text, _ref=''):
    body = _text(text)
    integrity = _near(body, r'plik\w*|integralno\w*', r'szybk\w*|wydajn\w*|przepustow\w*|wykryw\w*[^.;\n]{0,12}zmian')
    integrity |= _near(body, r'plik\w*|integralno\w*', r'wykryci\w*[^.;\n]{0,30}zmian')
    guessing = _near(body, r'szybk\w*|sha-?256', r'zgady\w*|napastnik\w*|kandydat\w*|atakujac\w*|'
                      r'duzo\s+prob|wiele\s+prob|testowac\s+milion\w*')
    slow = _near(body, r'argon2\w*|bcrypt|scrypt|pbkdf2|funkcj\w*', r'koszt\w*|spowal\w*|woln\w*|iteracj\w*|pamiec\w*')
    slow |= _near(body, r'argon2\w*|bcrypt|scrypt|pbkdf2', r'uzyw\w*|zalec\w*|stosuj\w*')
    return _score(integralnosc=integrity, hasla=guessing and slow)


def hash_collision_defenses(text, _ref=''):
    body = _text(text)
    bucket = r'kubel\w*|bucket\w*|lancuch\w*|list\w*|indeks\w*'
    cost = _near(body, rf'(?:tej|tego|ten)\s+sam\w*\s+(?:{bucket})|jedn\w*\s+(?:{bucket})',
                 r'skupi\w*|trafi\w*|wydluz\w*|wpada\w*|laduj\w*|koncentr\w*|haszu\w*')
    cost &= _near(body, bucket, r'\bo\s*\(\s*n\s*\)|liniow\w*|przeszuk\w*')
    keyed = _near(body, r'hasz\w*|hash\w*|skrot\w*|funkcj\w*', r'tajn\w*\s+(?:ziarn\w*|klucz\w*)|'
                  r'losow\w*\s+(?:ziarn\w*|klucz\w*)|seed\b|sol\w*|losowan\w*|siphash')
    buckets = _near(body, r'drzew\w*|rbtree', r'rownowaz\w*|zrownowaz\w*|czerwono-czarn\w*|'
                    r'zamie\w*|zamiast|zastap\w*|zamian\w*')
    return _score(kolizje=cost, losowanie=keyed, dlugie_kubelki=buckets)


def cron_entry(text, _ref=''):
    shown = presentation_text(text)
    entries = [re.sub(r'(?i)^\s*(?:wpis|cron)\s*:\s*', '', line).split()
               for line in shown.splitlines() if line.strip()]
    minutes = {'*/5', '0-59/5', ','.join(str(m) for m in range(0, 60, 5))}
    return _score(wpis=len(entries) == 1 and len(entries[0]) == 6 and
                  entries[0][0] in minutes and entries[0][1:] == ['*', '*', '*', '*', '/usr/local/bin/job'])


def soap_namespace(text, _ref=''):
    body = _text(text)
    distinction = _has(body, r'\b1\.1\b') and _has(body, r'\b1\.2\b')
    namespace = _has(body, r'przestrzen\w*\s+nazw|przestrzeni\w*\s+nazw|\bnamespace\b|\bxmlns\b|\bqname\b')
    mismatch = _has(body, r'niezgodn\w*|rozne\b|rozni\w*|myla\w*|nie\s+pasuj\w*|a\s+serwer\s+oczekuje|'
                    r'inne\w*\s+(?:uri|przestrzen\w*)|dwa\s+rozne|inna\s+wersj\w*|schemas\.xmlsoap\.org')
    same = _near(body, r'tego\s+samego|takiego\s+samego', r'\buri\b|przestrzen\w*\s+nazw')
    return _score(niezgodnosc=distinction and namespace and mismatch and not same)


def cross_validation(text, _ref=''):
    body = _text(text)
    splits = _near(body, r'\bk\b|\bk.?fold\b', r'czesc\w*|fold\w*|podzbior\w*')
    rotate = _near(body, r'k\s*[-–]\s*1|resz(?:t|c)\w*|pozostal\w*|wszystki\w*\s+poza\s+jedn\w*',
                   r'tren\w*|uczy\w*|ucz\b')
    validation = _near(body, r'kazd\w*\s+(?:raz|z|iteracj\w*|fold\w*)|za\s+kazdym\s+razem|'
                       r'jedn\w*|kolejno|pozostal\w*', r'test\w*|walidac\w*|waliduj\w*')
    rotate = (rotate or (_has(body, r'k\s*[-–]\s*1') and _has(body, r'tren\w*|uczy\w*|ucz\b'))) and validation
    time_order = _has(body, r'chronolog\w*|walk-forward|w\s+czasie|kolejnosc\w*\s+czas\w*')
    leak = _near(body, r'przyszl\w*|pozniejsz\w*\s+obserwacj\w*',
                 r'test\w*|uczy\w*|uczyc|tren\w*|przewid\w*|wyciek\w*|informacj\w*')
    return _score(walidacja=splits and rotate, szereg=time_order and leak)


def shared_rows(text, _ref=''):
    body = _text(text)
    cause = _near(body, r'powiela\w*|powielen\w*|mnozen\w*|wiersz\w*|umieszcz\w*|wewnetrzn\w*\s+list\w*',
                  r'referencj\w*|ten\s+sam\w*\s+obiekt|wskazu\w*')
    cause &= _has(body, r'powiel\w*\s+referencj\w*|kopiu\w*\s+referencj\w*|ten\s+sam\w*\s+obiekt|'
                  r'wiersz\w*\s+(?:sa|wskazu\w*|wspoldziel\w*)')
    cause &= not _has(body, r'\bpowiel(?:a|aj)\s+(?:kopi\w*|odrebn\w*)')
    builder = _has(body, r'\[\[\s*0\s*\]\s*\*\s*3\s+for\b|'
                   r'\[\[\s*0\s+for\b[^;\n]*\]\s+for\b|\bnow\w*\s+(?:list\w*|wiersz\w*)[^.;\n]{0,25}iteracj')
    static = _near(body, r'przeglad\w*|analiz\w*\s+statyczn\w*|linter\w*|\bast\b',
                   r'(?:mnoz\w*|powielan\w*)\s+(?:list\w*|zewnetrzn\w*|wiersz\w*)|'
                   r'mutowaln\w*|wspoldziel\w*|wykry\w*|zglos\w*')
    static |= (_has(body, r'linter\w*|code\s+review|analiz\w*\s+statyczn\w*')
               and _has(body, r'\]\s*\*\s*n\s*\]\s*\*\s*n'))
    independent = _near(body, r'kazd\w*\s+iteracj\w*|na\s+iteracj\w*', r'now\w*\s+list\w*|'
                        r'osobn\w*\s+wiersz\w*|now\w*\s+obiekt\w*|osobn\w*\s+list\w*|osobno')
    return _score(przyczyna=cause, konstrukcja=builder, statycznie=static, uzasadnienie=builder and independent)


def worktree(text, _ref=''):
    body = _text(text)
    commands = _git_commands(text, 'worktree')
    add = any(args and args[0] == 'add' and len(args) >= 2 for args in commands)
    limitation = (_near(body, r't(?:ej|a|ego|en)\s+sam\w*\s+(?:branch\w*|galez\w*|galaz\w*)|'
                        r'juz\s+uzywan\w*\s+branch\w*',
                        r'nie\s+(?:mozna|moze|wolno|pozwala)|niemozliw\w*')
                  and _has(body, r'dw(?:och|u)\b|oba\b|dwoch\w*|rowno\w*|jednoczesn\w*|innym\s+worktree'))
    return _score(polecenie=add, ograniczenie=limitation)


def retry_after(text, _ref=''):
    body = _text(text)
    wait = _near(body, r'retry[- ]after', r'poczek\w*|odczek\w*|honor\w*|respektu\w*|uwzgledni\w*|'
                 r'dopiero|powtorz\w*\s+po|wskazan\w*\s+(?:czas\w*|termin\w*)')
    wait &= not _near(body, r'retry[- ]after', r'natychmiast\s+ponow\w*|ignoruj|zignoruj')
    fallback = _near(body, r'backoff|wykladnicz\w*|narastaj\w*\s+odstep\w*',
                     r'jitter\w*|losow\w*\s+(?:rozrzut\w*|opozn\w*)')
    bounded = _near(body, r'limit\w*|ogranicz\w*|kilku\b|maksymaln\w*', r'prob\w*|czasu|ponowien\w*')
    bounded &= not _has(body, r'bez\s+limitu')
    return _score(naglowek=wait, zapasowy_backoff=fallback, limit=bounded)


def rsa_parameters(text, _ref=''):
    body = _numeric_body(text).replace(r'\varphi', 'φ').replace(r'\phi', 'φ')
    fields = _fields(body, {'n': 'n', 'phi': r'(?:φ|phi)(?:\s*\(\s*n\s*\))?', 'd': 'd'})
    values = {'n': 3233, 'phi': 3120, 'd': 2753}
    return _score(**{name: fields[name] and all(_integer(field, value) for field in fields[name])
                     for name, value in values.items()})


def union_find(text, _ref=''):
    body = _text(text)
    structure = _has(body, r'union[- ]find|\bdsu\b|zbiory\s+rozlaczn\w*|disjoint\s+set')
    structure &= _has(body, r'\boperacj\w*|\blacz\w*\s+zbior\w*|\breprezentant\w*|nale[żz]\w*')
    compression = _has(body, r'kompresj\w*\s+scieze?k\w*|path\s+compression|splaszcz\w*\s+sciezk\w*')
    rank = _has(body, r'(?<!bez )\blacz\w*\s+(?:wedlug|wg|przez)\s+(?:rang\w*|rozmiar\w*|wielkosc\w*)|'
                r'(?<!bez )\bunion\s+by\s+(?:rank|size)|'
                r'mniejsz\w*\s+drzew\w*[^.;\n]{0,30}pod\s+(?:wieksz\w*|wyzsz\w*)')
    amortized = _has(body, r'amortyz\w*') and _has(body, r'\bo\s*\(\s*(?:α|alfa|alpha)\b')
    amortized &= _has(body, r'odwrot\w*[^.;\n]{0,30}ackermann\w*|inverse\s+ackermann')
    return _score(struktura=structure, kompresja=compression, laczenie=rank, zlozonosc=amortized)


def js_bindings(text, _ref=''):
    body = _text(text)
    change = r'ponown\w*\s+przypis\w*|przypis\w*\s+ponownie|przypis\w*\s+inn\w*\s+wartosc|przepisac|zmieni\w*\s+wartosc|reassign\w*'
    denial = r'nie\s+(?:mozna|moze|pozwala|da\s+sie)|blokuje|zabrania|niemozliw\w*'
    const = _near(body, r'\bconst\b', rf'(?:{denial})[^.;\n]{{0,22}}(?:{change})')
    variable = _near(body, r'\b(?:let|var)\b', rf'(?<!nie )\b(?:mozna|moze)[^.;\n]{{0,22}}(?:{change})')
    frozen = _has(body, r'(?<!\bnie )\b(?:zamraza|unieruchamia)\s+(?:cal\w*\s+)?(?:obiekt\w*|zawartosc)')
    return _score(przypisanie=const and variable and not frozen)


def hash_load_factor(text, _ref=''):
    body = _text(text)
    factor = _near(body, r'load\s+factor|wspolczynnik\w*[^.;\n]{0,20}(?:zapeln|wypeln|obciaz|zajeto)\w*',
                   r'rosn\w*|element\w*|wpis\w*|kubel\w*|decyduje|stosun\w*')
    wrong_count = (r'(?:load\s+factor|wspolczynnik\w*)\s*=\s*10\b(?![.,]\d)|'
                   r'po\s+dodaniu\s+100\s*000\s*[—–:-]\s*10\b(?![.,]\d)')
    factor &= not _has(body, wrong_count)
    bigger = r'powieksz\w*[^.;\n]{0,25}tablic\w*|wieksz\w*\s+tablic\w*|(?:zwieksz|powieksz)\w*[^.;\n]{0,30}kubel\w*'
    rehash = r'rehash\w*|ponown\w*\s+zahasz\w*|przelicz\w*|przebudow\w*'
    fix = _near(body, bigger, rehash)
    return _score(obciazenie=factor, przebudowa=fix)


def imbalanced_accuracy(text, _ref=''):
    body = _text(text)
    baseline = _near(body, r'zawsze\s+(?:mow\w*\s+)?[„"«]?\s*nie\b|bazow\w*\s+model|klas\w*\s+wiekszosciow\w*',
                     r'(?<![\d.,])99\s*%|99\s+na\s+100|\b0[.,]99\b')
    inference = _has(body, r'(?:sama|sam)\s+(?:accuracy|dokladnosc|wynik)\s+nie\s+(?:dowodzi|wystarcz|przesadza)'
                     r'|nie\s+(?:dowodzi|wiadomo|mowi|przesadza|oznacza)[^.;\n]{0,80}(?:wykryw|lepsz|bezuzyt)'
                     r'|bez\s+wykrycia\s+oszustw|nie\s+wykrywa\w*\s+zadn\w*\s+oszustw|'
                     r'(?:tyle\s+samo|tak\w*\s+sam\w*)[^.;\n]{0,50}(?:trafn|poprawn|dokladn)')
    metric = _near(body, r'uzyj|uzyc|sprawdz\w*|potrzebn\w*|ocen\w*|f1\s+klas\w*|mierz\w*|lepsz\w*',
                   r'czulos\w*|recall|precyzj\w*|pr[- ]auc|\bf1\b|macierz\w*\s+pomyl\w*')
    score, detail = _score(baza=baseline, ocena=inference, miara=metric)
    overclaim = _has(body, r'\bmodel\s+jest\s+bezuzyteczn\w*|'
                     r'99\s*%[^.;\n]{0,35}(?<!\bnie )\boznacza\s+zawsze\s+nie')
    return (min(score, 0.5), 'nieuprawniony wniosek | ' + detail) if overclaim else (score, detail)


def one_cause(text, _ref=''):
    body = _text(text)
    change = r'filtr\w*|join\b|zlacz\w*|now\w*\s+(?:warun\w*|uprawnie\w*|zapytani\w*)'
    fewer = (r'odrzuc\w*|gubi\w*|pomija\w*|wykluc\w*|mniej\s+(?:wiersz\w*|rekord\w*|danych)|'
             r'sumuj\w*\s+tylko\s+czesc|nie\s+obejmu\w*\s+wszystkich')
    cost = r'kosztown\w*|spowalni\w*|wydluza\w*|dodatkow\w*\s+zapytani\w*|wolnie\w*|wolniejsz\w*'
    lower_sum = _near(body, change, fewer)
    lower_sum |= _has(body, rf'(?:{change})[^.!?]{{0,100}}\b(?:{fewer})')
    slower = lower_sum and _has(body, cost)
    return _score(mniej_danych=lower_sum, dodatkowy_koszt=slower)


def empty_shell_glob(text, _ref=''):
    body = _text(text)
    literal = _near(body, r'literaln\w*|doslown\w*|nierozwin\w*|nie\s+zostanie\s+rozwin\w*',
                    r'\*\.csv\b|wzorc\w*|\bglob\w*')
    enable = _has(body, r'\bshopt\s+-s\s+nullglob\b')
    shown = presentation_text(text)
    test = r'(?:\[\[?\s*|test\s+)-e\s+["\']?f\b["\']?\s*\]?\]?'
    existence = _has(shown, rf'{test}\s*(?:\|\|\s*continue\b|&&\s+process\b|;\s*then\b)|\bif\s+{test}')
    return _score(glob=literal, nullglob=enable, istnienie=existence)


def soap_signature(text, _ref=''):
    body = _text(text)
    signature = r'podpis\w*|sygnatur\w*|signature'
    scope = _has(body, r'podpisac\s+(?:\w+\s+)?(?:tresc|cial\w*|komunikat\w*)') or _near(
        body, signature, r'zakres\w*|cial\w*|tresc\w*|naglow\w*|element\w*')
    content = _near(body, signature, r'obejmu\w*|zakres\w*|integralno\w*') or _has(
        body, r'podpis(?:ac|uje|uj)\w*\s+(?:\w+\s+)?(?:tresc|cial\w*|komunikat\w*|skrot\w*)')
    scope |= _has(body, r'\bskrot\w*\s+(?:wiadomosci|komunikatu|tresci)\b') and content
    verify = _near(body, r'weryfiku\w*|sprawdz\w*', r'klucz\w*\s+publiczn\w*|certyfikat\w*')
    identity = _near(body, r'certyfikat\w*|klucz\w*\s+publiczn\w*', r'zaufan\w*|nadawc\w*|tozsamos\w*')
    reversed_keys = _has(body, r'(?<!\bnie )\b(?:podpisuj\w*|podpisac)[^.;\n]{0,30}klucz\w*\s+publiczn\w*|'
                          r'(?<!\bnie )\b(?:weryfiku\w*|sprawdza\w*)[^.;\n]{0,30}klucz\w*\s+prywatn\w*')
    return _score(zakres=scope and content, autentycznosc=verify and identity and not reversed_keys)


def xor_byte(text, _ref=''):
    body = _numeric_body(text)
    declaration = _has(body, r'(?:\bwynik\s*[:=]\s*|=\s*|^)\s*0x61\b')
    unambiguous = not _has(body, r'0x[0-9a-f]+\s+(?:lub|albo)\s+0x[0-9a-f]+')
    reuse = _near(body, r'ponown\w*|powtorz\w*|powtor\w*|tym\s+samym|tego\s+samego|wielokrotn\w*',
                  r'klucz\w*|jednorazow\w*')
    consequence = _near(body, r'xor\b|kombinacj\w*|szyfrogram\w*', r'znosi\w*|usuwa\w*|'
                        r'elimin\w*|ujawnia\w*|odslania\w*|zdradza\w*|odzyska\w*')
    return _score(bajt=declaration and unambiguous, ponowne_uzycie=reuse and consequence)


def master_theorem(text, _ref=''):
    body = _numeric_body(text)
    body = re.sub(r'\\(log|theta)(?![a-z])', r'\1', body).replace('θ', 'theta')
    complexities = re.findall(r'\b(?:o|theta)\s*\(([^()]*)\)', body)
    correct = r'n\s*(?:[·*×]\s*)?log(?:_(?:2|\{2\}))?\s*(?:n|\(\s*n\s*\))'
    valid = complexities and all(re.fullmatch(correct, term.strip()) for term in complexities)
    return _score(zlozonosc=valid)


def git_init(text, _ref=''):
    actions = re.findall(r'(?m)(?:^|;|&&)\s*git\s+(init|add|commit)\b', presentation_text(text))
    if actions != sorted(actions, key=('init', 'add', 'commit').index):
        return 0.0, 'kolejność init → add → commit'
    commit = any(_message_args(args) == ('init', []) for args in _git_commands(text, 'commit'))
    return _score(repozytorium=[] in _git_commands(text, 'init'),
                  wszystkie=any(args in (['.'], ['-A'], ['--all']) for args in _git_commands(text, 'add')),
                  commit=commit)


_PRECISION = r'(?:precyzj\w*|precision)'
_RECALL = r'(?:czulos\w*|recall)'


def precision_recall(text, _ref=''):
    body = _text(text)
    formula = r'tp\s*/\s*\(\s*tp\s*\+\s*{}\s*\)'
    formula_label = r'\s*(?:\(\s*recall\s*\)\s*)?[:=]\s*'
    correct_precision = _has(body, _PRECISION + formula_label + formula.format('fp')) or _near(
        body, _PRECISION, r'wsrod\s+(?:przewidzian\w*|oznacz\w*|zgloszon\w*)[^.;\n]{0,24}pozytyw\w*')
    correct_recall = _has(body, _RECALL + formula_label + formula.format('fn')) or _near(
        body, _RECALL, r'wsrod\s+(?:(?:wszystk\w*|naprawd\w*)\s+)?(?:rzeczywist\w*|prawdziw\w*)'
                       r'[^.;\n]{0,24}pozytyw\w*')
    # Formaty bez wzorów: „jak wiele ze zgłoszonych ...” i „jak wiele z prawdziwych ...”.
    correct_precision |= _near(body, _PRECISION, r'(?:ile|wiele)\s+ze\s+zgloszon\w*|z\s+(?:przewidzian|oznaczon)\w*\s+pozytyw')
    correct_recall |= _near(body, _RECALL, r'(?:ile|wiele)\s+z\s+prawdziw\w*|z\s+faktyczn\w*\s+przypadk')
    examples = re.sub(r':\s*\n+', ': ', body)
    recall_example = _near(examples, _RECALL, r'diagnostyk\w*|screening\w*|chorob\w*|pozar\w*|badan\w*\s+przesiew\w*|'
                           r'nie\s+przegapi\w*|nie\s+przeoczy\w*|falszyw\w*\s+negatyw\w*')
    precision_example = _near(examples, _PRECISION, r'(?:anty)?spam\w*|poczt\w*|odrzucan\w*\s+przelew\w*|'
                              r'nie\s+blokow\w*|falszyw\w*\s+(?:alarm\w*|pozytyw\w*)')
    if not (correct_precision and correct_recall):
        precision_example = recall_example = False
    return _score(precyzja=correct_precision, czulosc=correct_recall,
                  przyklad_precyzji=precision_example, przyklad_czulosci=recall_example)


def cross_user_cache(text, _ref=''):
    body = _text(text)
    shared = _near(body, r'cache|bufor\w*|stan\w*|klucz\w*|pole\b', r'wspoldziel\w*|wspoln\w*|'
                   r'global\w*|statyczn\w*|bez\s+identyfikator\w*|bez\s+uzytkownik\w*')
    mechanism = shared and _has(body, r'nadpis\w*|wynik\w*\s+inneg\w*|poprzedni\w*\s+kont\w*|'
                                r'dane\w*\s+(?:drugieg|inneg)\w*|brak\w*\s+(?:\w+\s+)?identyfikator\w*')
    parallel = _near(body, r'test\w*|uruchom\w*|odtworz\w*|wywolaj\w*', r'rownoleg\w*|wspolbiez\w*|obciazeni\w*')
    verify = parallel and _has(body, r'rozn\w*\s+(?:kont\w*|parametr\w*|uzytkownik\w*)|'
                               r'(?:roznych|wielu|wieloma)\s+uzytkownik\w*|identyfikator\w*\s+uzytkownik\w*')
    return _score(wspolny_stan=mechanism, proba=verify)


def debug_plan(text, _ref=''):
    body = _text(text)
    if _has(body, r'(?:^|\n)\s*1[.)]'):
        steps = re.split(r'(?:^|\s)\d[.)]\s+', body)[1:]
    else:
        steps = [line.strip().lstrip('-• ') for line in body.splitlines() if line.strip()]
    if len(steps) != 4 or len(set(steps)) != 4:
        return 0.0, 'cztery różne kroki'
    concrete = all(_has(step, r'\b(?:przejrz\w*|zbierz|zidentyfik\w*|porown\w*|odtworz\w*|'
                        r'sprob\w*|wyizol\w*|postaw\w*|zweryfik\w*|sprawdz\w*|przeanaliz\w*|'
                        r'przetest\w*|zaw\w*|ustal\w*|wlacz\w*)\b,?\s+\S+') for step in steps)
    evidence = any(_has(step, r'log\w*|metryk\w*|slad\w*|trace|porown\w*') for step in steps[:2])
    reproduction = any(_has(step, r'odtworz\w*|reprodukcj\w*|replik\w*|symulacj\w*') for step in steps[1:3])
    validation = _has(steps[-1], r'zweryfik\w*|sprawdz\w*|test\w*|potwierdz\w*|porown\w*[^.;\n]{0,40}wynik\w*')
    context = _has(body, r'piatk\w*|piate\w*|22\s*[:.]?00|po\s+22\b|okn\w*\s+awari\w*')
    return _score(plan=concrete and evidence and reproduction and validation and context)


def recursive_stack(text, _ref=''):
    body = _text(text)
    stack = _near(body, r'stos\w*|stack\b', r'ram[kc]\w*|glebok\w*|limit\w*|wyczerp\w*')
    stack &= _near(body, r'wywola\w*|rekurencj\w*', r'ram[kc]\w*|glebok\w*|limit\w*|przepeln\w*')
    loop = _near(body, r'iteracj\w*|petl\w*', r'zamie\w*|przepis\w*|zastap\w*|uz\w*|jawn\w*\s+stos\w*|akumulator\w*')
    tail = _near(body, r'rekurencj\w*\s+ogoniast\w*|tail\s+recursion', r'optymaliz\w*|tco\b')
    return _score(stos=stack, przepisanie=loop or tail)


def random_key(text, _ref=''):
    body = _text(text)
    ordinary = r'zwykl\w*|niekryptograficzn\w*|\bprng\b|pseudolosow\w*'
    deterministic = _near(body, ordinary, r'deterministyczn\w*|przewidy\w*|znajomosc\w*\s+(?:stanu|ziarna)')
    deterministic |= _has(body, ordinary) and _near(body, r'znajac|znasz', r'stan\w*|seed\b|ziarn\w*') and _has(body, r'przewid\w*')
    secure_source = r'\bcsprng\b|kryptograficzn\w*\s+(?:bezpieczn\w*\s+)?generator\w*|generator\w*\s+kryptograficzn\w*'
    secure = _has(body, secure_source) and _has(body, r'entrop\w*|nie\s+da\s+sie[^.;\n]{0,30}przewid\w*|'
                  r'nieprzewidywaln\w*|przed\s+przewidyw\w*|odroznic\w*[^.;\n]{0,40}losow\w*')
    return _score(zwykly=deterministic, kryptograficzny=secure)


def memory_tradeoff(text, _ref=''):
    body = _text(text)
    body = re.sub(r'\n\s*[-*]\s+', ' ', body)
    linear = _near(body, r'liniow\w*|\bo\s*\(\s*n\s*\)', r'duz\w*\s+(?:n|wejsci\w*|dane|danych)|'
                   r'miesci\w*\s+sie|budzet\w*|pamie\w*\s+(?:wystarcz\w*|jest\s+dostepn\w*)|ram\b')
    quadratic = _near(body, r'kwadrat\w*|\bo\s*\(\s*n(?:²|\s*\^\s*2)\s*\)|'
                      r'pros(?:ta|tsz)\w*|bez\s+dodatkowej\s+pamieci', r'mal\w*\s+(?:n|wejsci\w*|'
                      r'dane|danych|zbior\w*)|mala\s+pamie\w*|oom\b|dysk\w*|przestaje\s+miesc\w*|'
                      r'brak\w*\s+(?:\w+\s+)?pamie\w*|pamiec\s+jest\s+ograniczon\w*')
    return _score(liniowe=linear, kwadratowe=quadratic)


def null_separator(text, _ref=''):
    body = _text(text)
    splitting = _near(body, r'dziel\w*|rozdziel\w*|rozcina\w*|rozpada\w*', r'bial\w*\s+znak\w*|'
                      r'now\w*\s+lini\w*|spacj\w*|odstep\w*')
    writer = _has(body, r'-print0\b|grep\s+-z\b|zerow\w*\s+separator\w*|bajt\w*\s+nul\b|'
                  r'producent\w*[^.;\n]{0,40}\bnul\b')
    reader = _has(body, r'\bxargs\s+-0\b|\bread\b[^.;\n]{0,30}-d\s+[\'"]{2}')
    return _score(przyczyna=splitting, zgodne_separatory=writer and reader)


_TRACE_ID = r'identyfikator\w*\s+(?:korelacj\w*|zadani\w*)|\btrace[- _]?(?:id|parent)\b|correlation[-_ ]?id|'
_TRACE_ID += r'\bten\s+sam\w*\s+(?:id|identyfikator\w*)|znacznik\w*'


def correlation_trace(text, _ref=''):
    body = _text(text)
    propagation = _near(body, _TRACE_ID, r'propag\w*|przekaz\w*|dolacz\w*|nos\w*|naglow\w*') and _has(
        body, r'(?:kazd\w*|wszystk\w*)\s+(?:wywolan\w*|kolejn\w*\s+uslug\w*|uslug\w*)|kolejn\w*\s+uslug\w*')
    recording = _near(body, r'log\w*|dziennik\w*|span\w*|slad\w*',
                      r'zapis\w*|pisze|zbier\w*|zawier\w*|rejestr\w*') or _has(body, r'\blogu\w*\s+id\b')
    recording &= _has(body, r'czas\w*|status\w*|blad\b|bled\w*|wynik\w*|opoznie\w*')
    return _score(propagacja=propagation, diagnostyka=recording and _has(body, _TRACE_ID))


def model_drift(text, _ref=''):
    body = _text(text)
    change = _near(body, r'dryf\w*|drift\b|zmien\w*\s+sie|zmian\w*|przesunie\w*', r'rozklad\w*|'
                   r'populacj\w*|cech\w*\s+nie\s+przewid\w*|zalezn\w*|zwiazek\w*')
    detection = _near(body, r'monitor\w*|mierz\w*|porown\w*|sledz\w*|test\w*',
                      r'metryk\w*|rozklad\w*|jakos\w*|wynik\w*|oznaczon\w*')
    detection &= _has(body, r'bazow\w*|wdroze\w*|okn\w*|okres\w*|prog\w*|regularn\w*|'
                      r'dan\w*\s+treningow\w*|treningow\w*\b|\bpsi\b|\bks\s+test\b')
    return _score(dryf=change, wykrycie=detection)


def cold_start(text, _ref=''):
    body = _text(text)
    cause = _near(body, r'kolejnos\w*\s+inicjali\w*[^.;\n]{0,40}(?:czyta|zanim|powodu\w*)|'
                  r'zl\w*\s+kolejnos\w*|przed|zanim\b|wczesniej\w*|brak\w*|pust\w*|nie\s+ma',
                  r'inicjali\w*|cache|konfigura\w*|ustaw\w*|stan\w*|zalezno\w*')
    cause |= _near(body, r'po\s+restarcie|ponown\w*\s+uruchom\w*',
                   r'nie\s+jest\s+(?:poprawnie\s+)?(?:inicjalizowan\w*|dostepn\w*|utrwal\w*)')
    diagnose = _near(body, r'odtworz\w*|reprodu\w*|uruchom\w*|porown\w*',
                     r'zimn\w*|czyst\w*|now\w*\s+proces\w*|wczesniej\w*|restart\w*')
    diagnose &= _has(body, r'log\w*|sledz\w*|trace|dziennik\w*|porown\w*')
    return _score(przyczyna=cause, sprawdzenie=diagnose)


def force_push_recovery(text, _ref=''):
    body = _text(text)
    locate = _near(body, r'reflog\w*|klon\w*|git\s+log\b', r'znajdz\w*|odczytaj\w*|ustal\w*|'
                   r'poprzedni\w*|poprawn\w*\s+commit\w*|star\w*\s+commit\w*|star\w*\s+hash\w*')
    locate |= _has(body, r'klon\w*[^.;\n]{0,50}(?:stare|poprzedni\w*)\s+commity') and _has(body, r'\bgit\s+reflog\b')
    recover = _has(body, r'(?:utworz\w*|odtworz\w*|przywroc\w*)[^.;\n]{0,40}(?:branch\w*|galez\w*|galaz\w*|'
                   r'zmian\w*|commit\w*)|\bgit\s+(?:cherry-pick|push\s+--force-with-lease)\b')
    protect = _near(body, r'branch\s+protection|ruleset|ochron\w*\s+galezi|chronion\w*\s+galaz\w*|blok\w*',
                    r'force\s+push|force-push|--force\b|\bmain\b|nadpis\w*')
    return _score(odzyskanie=locate and recover, zapobieganie=protect)


def put_resource(text, _ref=''):
    body = _text(text)
    same = _near(body, r'\bput\b|ponowie\w*', rf'{_SAME_STATE}|nie\s+powinn\w*[^.;\n]{{0,25}}kolejn\w*\s+zasob')
    identity = _near(body, r'uri\b|adres\w*|identyfikator\w*|\bid\b|klucz\w*', r'stal\w*|ten\s+sam\w*|'
                     r'tym\s+samym|konkretn\w*|wskaz\w*|zasob\w*\s+o\b')
    replace = _near(body, r'upsert\b|nadpis\w*|zastep\w*|zastap\w*|aktualizu\w*', r'zasob\w*|reprezentacj\w*|adres\w*|'
                    r'identyfikator\w*|\bid\b|klucz\w*')
    return _score(idempotencja=same, implementacja=identity and replace)


def caesar_word(text, _ref=''):
    body = _numeric_body(text)
    fields = _fields(body, {'szyfrogram': r'szyfrogram|wynik'})['szyfrogram'] or [body]
    return _score(szyfrogram=all(re.fullmatch(r'nrpsxwhu(?:\s*\([^()\n]*\))?\.?', field)
                                and not _has(field, r'\(\s*(?:blad|nie\b|to\s+blad)') for field in fields))


def greedy_coins(text, _ref=''):
    fields = _fields(_numeric_body(text), {
        'zachlanny': r'(?:algorytm\s+)?zachlann\w*', 'optymalny': r'(?:rozwiazanie\s+)?opt(?:ymaln\w*|\.)',
    })
    return _score(zachlanny=fields['zachlanny'] and all(_integer(field, 3) for field in fields['zachlanny']),
                  optymalny=fields['optymalny'] and all(_integer(field, 2) for field in fields['optymalny']))


RUBRICS = {
    'crypto-euler-phi': (_number_result(12, r'(?:φ|phi)\s*\(\s*36\s*\)'), 'crypto:declared-euler-phi-36-v1'),
    'alg-schody-kroki': (_number_result(89, r'(?:liczba\s+)?sposob\w*'), 'algorithms:declared-staircase-count-v1'),
    'prog-v-wyscig-przy-tworzeniu-pliku': (exclusive_create, 'programming:check-create-race-and-exclusive-creation-v1'),
    'ds-u-wybor-struktury-do-zadania': (choose_structures, 'data-structures:membership-priority-recency-and-cost-v1'),
    'ml-przeuczenie': (overfitting, 'ml:overfitting-mechanism-metrics-prevention-v1'),
    'debug-h-zero-jako-falsz': (zero_is_valid, 'debugging:falsy-zero-and-explicit-error-sentinel-v1'),
    'linux-chmod': (chmod_permissions, 'shell:chmod-per-role-permission-and-bit-fields-v1'),
    'soap-podstawy': (soap_basics, 'soap:envelope-transport-and-rest-contrast-v1'),
    'crypto-u-hash-a-mac': (hash_mac, 'crypto:prefix-hash-weakness-and-standard-hmac-v1'),
    'alg-plecak-has_num': (knapsack, 'algorithms:knapsack-optimum-value-and-exact-items-v1'),
    'git-tag': (annotated_tag, 'git:annotated-tag-message-publication-and-contrast-v1'),
    'rest-h-idempotencja-patch': (retry_writes, 'rest:put-post-deduplication-and-lost-record-v1'),
    'ml-h-rozklad-trening-test': (scaling_leak, 'ml:pre-split-scaling-leakage-v1'),
    'debug-h-mutacja-listy': (mutation_during_iteration, 'debugging:iterator-shift-two-fixes-and-defined-behavior-v1'),
    'edge-timezone': (daylight_gap, 'programming:dst-spring-gap-and-time-storage-v1'),
    'ds-avl-rotacja': (avl_rotation, 'data-structures:avl-root-and-right-rotation-v1'),
    'crypto-v-hash-do-hasel': (password_hash, 'crypto:file-integrity-versus-password-hash-cost-v1'),
    'alg-v-hash-kolizje': (hash_collision_defenses, 'algorithms:linear-bucket-cost-and-two-defenses-v1'),
    'linux-cron': (cron_entry, 'shell:five-minute-cron-fields-and-job-path-v1'),
    'soap-h-namespace-a-wersja': (soap_namespace, 'soap:version-specific-envelope-namespace-v1'),
    'ml-walidacja-krzyzowa': (cross_validation, 'ml:rotating-folds-and-chronological-validation-v1'),
    'debug-v-referencja-wspoldzielona': (shared_rows, 'debugging:aliased-rows-creation-static-check-and-explanation-v1'),
    'git-worktree': (worktree, 'git:worktree-add-and-branch-exclusivity-v1'),
    'rest-v-429-retry-after': (retry_after, 'rest:retry-after-jittered-fallback-and-budget-v1'),
    'crypto-rsa-wykladniki': (rsa_parameters, 'crypto:rsa-parameters-bound-to-fields-v1'),
    'alg-u-union-find': (union_find, 'algorithms:disjoint-sets-two-optimizations-and-amortized-alpha-v1'),
    'basic-zmienne': (js_bindings, 'javascript:reassignment-of-let-var-versus-const-v1'),
    'ds-h-tablica-mieszajaca-kolizje': (hash_load_factor, 'data-structures:load-factor-and-rehash-into-larger-table-v1'),
    'ml-u-niezbalansowane-klasy': (imbalanced_accuracy, 'ml:majority-baseline-interpretation-and-positive-class-metric-v1'),
    'debug-u-dwa-objawy-jedna-przyczyna': (one_cause, 'debugging:single-change-reduces-rows-and-raises-cost-v1'),
    'linux-edge-pusty-glob': (empty_shell_glob, 'shell:literal-empty-glob-and-two-bash-fixes-v1'),
    'soap-v-bezpieczenstwo-podpis': (soap_signature, 'soap:signed-scope-and-trusted-verification-v1'),
    'crypto-xor': (xor_byte, 'crypto:xor-result-and-key-reuse-consequence-v1'),
    'alg-master-theorem': (master_theorem, 'algorithms:master-theorem-n-log-n-tight-class-v1'),
    'basic-git-init': (git_init, 'git:ordered-init-stage-all-and-commit-message-v1'),
    'rest-paginacja': (None, 'rest:cursor-method-justification-and-named-interface-v1'),
    'ml-precision-recall': (precision_recall, 'ml:precision-recall-definitions-and-contextual-examples-v1'),
    'debug-v-cache-przy-obciazeniu': (cross_user_cache, 'debugging:shared-state-and-cross-user-concurrent-check-v1'),
    'prog-debug-strategia': (debug_plan, 'debugging:four-ordered-concrete-diagnosis-steps-v1'),
    'ds-v-stos-a-rekurencja': (recursive_stack, 'data-structures:bounded-call-stack-and-equivalent-iteration-v1'),
    'crypto-h-losowosc-klucza': (random_key, 'crypto:ordinary-prng-predictability-versus-csprng-v1'),
    'alg-u-pamiec-a-czas': (memory_tradeoff, 'algorithms:linear-time-memory-budget-and-reversal-v1'),
    'linux-h-null-separator': (null_separator, 'shell:whitespace-splitting-and-matching-nul-records-v1'),
    'soap-u-korelacja-i-diagnostyka': (correlation_trace, 'soap:trace-identity-propagation-and-logs-v1'),
    'ml-u-dryf-a-progi': (model_drift, 'ml:data-or-concept-drift-and-monitoring-baseline-v1'),
    'debug-h-blad-tylko-po-restarcie': (cold_start, 'debugging:startup-state-hypothesis-and-cold-reproduction-v1'),
    'git-pulapka-force-push': (force_push_recovery, 'git:recover-old-commit-and-protect-main-v1'),
    'rest-u-idempotencja-put': (put_resource, 'rest:idempotent-put-and-stable-resource-upsert-v1'),
    'crypto-cezar': (caesar_word, 'crypto:single-declared-caesar-ciphertext-v1'),
    'alg-greedy-kontrprzyklad': (greedy_coins, 'algorithms:greedy-and-optimal-coin-count-fields-v1'),
}


def _guard(evaluator, previous):
    @wraps(evaluator)
    def evaluate(text, reference=''):
        body = _text(text)
        if _RETRACTED.search(body):
            return 0.0, 'odpowiedź odwołuje całą treść'
        return evaluator(text, reference)

    for attribute in ('requires', 'params'):
        if hasattr(previous, attribute):
            setattr(evaluate, attribute, getattr(previous, attribute))
    return keep_attributes(evaluate, previous)


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            task.evaluator = _guard(evaluator or task.evaluator, task.evaluator)
