"""Rubryki tekstowe partii 438–487; polecenia wykonawcze zachowują izolowane testy."""

from __future__ import annotations

import re
import shlex
from functools import wraps

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.review_semantic_guard import guard as index_claim_guard
from localbench.tasks._internal.single_answer import decimal_answer
from localbench.tasks._internal.structure_review import wrap as tree_claim_guard
from localbench.util import _rejected_mention, extract_code, fold_diacritics


_EXPLICIT_CORRECTION = re.compile(r'\b(?:poprawka|korekta|errata|sprostowanie)\s*:')


def _final(body):
    marks = list(_EXPLICIT_CORRECTION.finditer(body))
    return body[marks[-1].end():].lstrip() if marks else body


def _mapping(text, labels, expected, parse, sep=r'[:=)]'):
    body = _final(_text(text))
    fields = {label: [] for label in labels}
    alternatives = '|'.join(map(re.escape, labels))
    notes = tuple(re.finditer(r'\([^()\n]{2,}\)', body))
    marks = [mark for mark in re.finditer(rf'(?<![\w-])({alternatives})\s*{sep}\s*', body)
             if not any(note.start() < mark.start() < note.end() for note in notes)]
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(body)
        value = body[mark.end():end].strip().rstrip(',;').strip()
        value = re.split(r'\n|\.(?!\d)', value, maxsplit=1)[0].strip()
        negated = _rejected_mention(body[max(0, mark.start() - 24):mark.start()], '')
        fields[mark[1]].append(None if negated else parse(value))
    return _score(**{label: bool(fields[label]) and all(x == wanted for x in fields[label])
                     for label, wanted in zip(labels, expected)})


def _without_note(value):
    value = value.strip()
    value, *explanation = re.split(r'\s+[—–]\s+', value, maxsplit=1)
    if explanation and _rejected_mention('', ' ' + explanation[0]):
        return ''
    note = re.search(r'\s+\(', value)
    if note:
        if _has(value[note.start():], r'\(\s*(?:to\s+)?(?:blad|bledn\w*|nie\b|lub\b|albo\b)'):
            return ''
        value = value[:note.start()]
    return value.strip()


def _number(value):
    return scalar(_without_note(value))


def crypto_choices(text, _ref=''):
    return _mapping(text, '123', ('aes-gcm', 'bcrypt', 'base64'), _without_note)


def dijkstra_distances(text, _ref=''):
    return _mapping(text, 'abcde', (0, 3, 1, 4, 7), _number)


def _big_o(value):
    value = re.split(r'\s+[—–]\s+', value, maxsplit=1)[0]
    value = re.sub(r'\\(?:left|right|cdot|times|log)\b',
                   lambda m: {'cdot': '·', 'times': '×', 'log': 'log'}.get(m[0][1:], ''), value)
    value = re.sub(r'[\s·×*{}]', '', value.lower()).replace('²', '^2').replace('₂', '2')
    return re.sub(r'log(?:_?2)?\(([a-z])\)|log_?2([a-z])',
                  lambda m: 'log' + (m[1] or m[2]), value)


def structure_complexities(text, _ref=''):
    return _mapping(text, 'abc', ('o(1)', 'o(logn)', 'o(n)'), _big_o,
                    r'(?:\s*\([^()\n]+\))?\s*[:=)]')


def algorithm_complexities(text, _ref=''):
    return _mapping(text, 'abc', ('o(n^2)', 'o(nlogn)', 'o(n)'), _big_o,
                    r'(?:\s*\([^()\n]+\))?\s*[:=)]')


def crt(text, _ref=''):
    label = re.compile(r'\b(?:x|wynik|odpowiedz)\s*[:=]\s*')
    return _score(x=decimal_answer(text, label) == 23)


def lis(text, _ref=''):
    label = re.compile(r'\b(?:dlugosc(?:\s+lis)?|wynik|odpowiedz)\s*[:=]\s*')
    body = re.sub(r'\s+[—–]\s+(?:np\.|na\s+przykład)\s*([^\n]+)',
                  lambda m: f' (na przykład {m[1].rstrip(".")})', text)
    return _score(dlugosc=decimal_answer(body, label) == 4)


def reverse_polish(text, _ref=''):
    return _mapping(text, '12', (35, 6), _number)


def patterns(text, _ref=''):
    return _mapping(text, '123', ('c', 'b', 'a'), _without_note, r'[-–:=)]')


def preorder(base):
    @wraps(base)
    def evaluate(text, ref=''):
        body = _final(_text(text))
        return base(body, ref)

    return evaluate


def _cmds(text):
    """Proste polecenia: zachowaj argumenty cytowane i pomiń komentarze."""
    code = extract_code(text, ('bash', 'sh', 'shell')) or text.replace('`', '')
    lexer = shlex.shlex(code, posix=True, punctuation_chars=';&|\n')
    lexer.whitespace = ' \t\r'
    lexer.whitespace_split = True
    cmds, current = [], []
    try:
        for token in lexer:
            if token and all(char in ';&|\n' for char in token):
                if current:
                    cmds.append(current)
                    current = []
            else:
                current.append(token)
    except ValueError:
        return []
    return cmds + ([current] if current else [])


def _ordered(commands, *predicates):
    remaining = iter(commands)
    return all(any(predicate(command) for command in remaining) for predicate in predicates)


def stash(text, _ref=''):
    cmds = _cmds(text)
    store = lambda cmd: cmd[:2] == ['git', 'stash'] and set(cmd[2:]) & {
        '-u', '--include-untracked', '-a', '--all'
    } and (cmd[2] == 'push' or cmd[2].startswith('-'))
    switch = lambda cmd: len(cmd) >= 3 and cmd[0] == 'git' and cmd[1] in ('checkout', 'switch') and cmd[2] == 'hotfix'
    back = lambda cmd: len(cmd) == 3 and cmd[0] == 'git' and cmd[1] in ('checkout', 'switch') and (
        cmd[2] == '-' or not cmd[2].startswith('-') and cmd[2] != 'hotfix')
    restore = lambda cmd: cmd[:3] in (['git', 'stash', 'apply'], ['git', 'stash', 'pop'])
    wrong = any(cmd[:3] in (['git', 'stash', 'drop'], ['git', 'stash', 'clear']) for cmd in cmds)
    return _score(schowanie=_ordered(cmds, store, switch) and not wrong,
                  powrot=_ordered(cmds, switch, back, restore) and not wrong)


def list_files(text, _ref=''):
    cmds = _cmds(text)
    def lists_sizes(cmd):
        return cmd[0] == 'ls' and any(flag in ('--long', '-l') or re.fullmatch(r'-[a-zA-Z]*l[a-zA-Z]*', flag)
                                        for flag in cmd[1:])
    return _score(rozmiary=any(map(lists_sizes, cmds)), katalog=any(cmd in (['cd', '..'], ['cd', '../']) for cmd in cmds),
                  zawartosc=any(cmd in (['cat', 'log.txt'], ['cat', '--', 'log.txt'], ['cat', './log.txt']) for cmd in cmds))


def _tar_operation(command, short, long):
    if command[0] != 'tar':
        return None
    args = command[1:]
    has_short = any(re.fullmatch(r'-?[ctxzvf]+', arg) and short in arg for arg in args[:1])
    has_long = f'--{long}' in args
    if not (has_short or has_long):
        return None
    if '--file=proj.tar.gz' in args:
        return [arg for arg in args if arg != '--file=proj.tar.gz']
    if 'proj.tar.gz' not in args:
        return None
    index = args.index('proj.tar.gz')
    options = args[:index]
    if options and (options[-1] in ('--file', '-f') or re.fullmatch(r'-?[ctxzvf]*f', options[0])):
        return args[index + 1:] + options
    return None


def tar_archive(text, _ref=''):
    commands = _cmds(text)
    create = [_tar_operation(cmd, 'c', 'create') for cmd in commands]
    inspect = [_tar_operation(cmd, 't', 'list') for cmd in commands]
    unpack = [_tar_operation(cmd, 'x', 'extract') for cmd in commands]
    return _score(archiwum=any(args and ('proj' in args or 'proj/' in args)
                             and ('--gzip' in args or any('z' in f for f in args if re.fullmatch(r'-?[czvf]+', f)))
                             for args in create),
                  lista=any(args is not None for args in inspect),
                  rozpakowanie=any(args and ('--directory=out' in args
                                  or any(a in ('-C', '--directory') and b in ('out', 'out/')
                                         for a, b in zip(args, args[1:]))) for args in unpack))


def sed_backup(text, _ref=''):
    body = _text(text)
    # Stary wzorzec oddziela polecenie od opisu pauzą wewnątrz ogrodzenia.
    code = re.split(r'\s+[—–]\s+', extract_code(text, ('bash', 'sh', 'shell')) or text, maxsplit=1)[0]
    commands = _cmds(code)
    expression = re.compile(r's(?P<delimiter>[^a-zA-Z0-9\s])localhost(?P=delimiter)0\.0\.0\.0(?P=delimiter)g')
    changed = False
    for cmd in commands:
        if cmd[:1] == ['sed'] and cmd[-1] in ('conf.ini', './conf.ini'):
            backup = '-i.bak' in cmd or '--in-place=.bak' in cmd or any(
                a == '-i' and b == '.bak' for a, b in zip(cmd, cmd[1:]))
            changed |= backup and any(expression.fullmatch(arg) for arg in cmd[1:-1])
    explanation = _has(body, r'(?:modyfik\w*|edyt\w*|zapis\w*|zmien\w*)[^.;\n]{0,65}'
                             r'(?:w\s+miejscu|bezposrednio)|\bin-place\b')
    return _score(zamiana=changed, opis=explanation)


def _inline_commands(text):
    code = re.findall(r'`([^`\n]+)`', text)
    return _cmds(text) + [cmd for fragment in code for cmd in _cmds(fragment)]


def remote_fetch(text, _ref=''):
    cmds = _inline_commands(text)
    fetched = any(cmd[:2] == ['git', 'fetch'] and (len(cmd) == 2 or 'origin' in cmd[2:]) for cmd in cmds)
    listing = any(cmd[:2] == ['git', 'log'] and any(re.fullmatch(r'(?:HEAD|main)\.\.origin/main', arg)
                                                   for arg in cmd[2:]) for cmd in cmds)
    body = _text(text)
    distinction = _has(body, r'(?:git\s+)?pull\b[^.;\n]{0,65}(?:\bmerge\b|\brebase\b|scal|integr)')
    distinction &= not _has(body, r'\bfetch\b\s+(?:tez\s+|takze\s+)?scala\b')
    return _score(podglad=fetched and listing, rozroznienie=distinction)


def awk_program(base):
    @wraps(base)
    def evaluate(text, ref=''):
        score, detail = base(text, ref)
        uses_awk = any(cmd[0] == 'awk' for cmd in _cmds(text))
        return (1.0 if score == 1 and uses_awk else 0.0), detail

    return evaluate


def systemd_unit(base):
    @wraps(base)
    def evaluate(text, ref=''):
        # Starszy wzorzec podaje prawidłowy INI w bloku oznaczonym bash.
        body = extract_code(text, ('ini', 'systemd', 'bash')) or text
        return base(body, ref)

    return evaluate


def _links(body, left, right, width=95):
    """Rozpoznaj związek w obrębie jednej klauzuli."""
    gap = rf'[^.!?;\n]{{0,{width}}}'
    return _has(body, rf'(?:{left}){gap}(?:{right})|(?:{right}){gap}(?:{left})')


def float_sum(text, _ref=''):
    body = _text(text)
    rounding = r'zaokragl\w*|ograniczon\w*\s+precyzj\w*|skonczon\w*\s+mantys\w*'
    order = r'nieasocjac\w*|nie\s+jest\s+laczne|grupowan\w*|kolejnos\w*|' \
            r'(?:gin|gub|utrac|utrat)\w*[^.;\n]{0,30}(?:mal\w*|skladni\w*)'
    solution = r'kahan\w*|neumaier\w*|fsum\b|sumowan\w*\s+(?:parami|kompensacyjn\w*)|' \
               r'sumuj\w*\s+parami|sumowan\w*\s+w\s+drzew\w*|sortowan\w*\s+od\s+najmniejsz\w*|' \
               r'(?:wieksz\w*|wyzsz\w*)\s+precyzj\w*|arytmetyk\w*\s+dokladn\w*'
    correct = _has(body, rounding) and _has(body, order)
    return _score(przyczyna=correct, sumowanie=_has(body, solution))


def data_leakage(text, _ref=''):
    body = _text(text)
    leak = _links(body, r'wyciek\w*|przecie\w*|trafi\w*|dopasowan\w*\s+przed\s+podzialem|kopi\w*',
                  r'walidac\w*|przyszlos\w*|etykiet\w*|cech\w*|test\w*|trening\w*|skal\w*')
    shift = _links(body, r'przesunie\w*|zmian\w*|rozn\w*|inn\w*|drift|dryf\w*|niereprezentatywn\w*',
                   r'rozklad\w*|populacj\w*|reprezentatywn\w*|dan\w*\s+produkcyjn\w*')
    return _score(wyciek=leak, przesuniecie=shift)


def interval_condition(text, _ref=''):
    body = _text(text)
    cause = _has(body, r'tautologi\w*|zawsze\s+prawdziw\w*|kazd\w+\s+(?:\w+\s+)?liczb\w*[^.;\n]{0,50}'
                      r'speln\w*[^.;\n]{0,50}(?:jedn\w*|ktoras)')
    inclusive = _has(body, r'0\s*<=\s*x\s*<=\s*10|x\s*>=\s*0\s*(?:and|&&)\s*x\s*<=\s*10|'
                           r'x\s*<=\s*10\s*(?:and|&&)\s*x\s*>=\s*0')
    inclusive |= _links(body, r'koniunkcj\w*|\band\b', r'obustron\w*|obie\s+nierownos\w*|ob[au]\s+warun\w*')
    return _score(tautologia=cause, przedzial=inclusive)


def redirect_order(text, _ref=''):
    body = _text(text)
    commands = list(re.finditer(r'2>&1\s+>(?![>&])\s*\S+|(?<!\d)>(?![>&])\s*[^\s`),]+[ \t]+2>&1', body))
    together, apart = [], []
    for i, match in enumerate(commands):
        end = commands[i + 1].start() if i + 1 < len(commands) else len(body)
        clause = body[match.end():end].strip('`): \n')
        if match[0].startswith('2>&1'):
            apart.append(_has(clause, r'terminal|ekran|dotychczasow\w*|pierwotn\w*|'
                                     r'tylko\s+stdout|1\s+jeszcze\s+celowal'))
        else:
            together.append(_has(clause, r'ob[au]\b|obydwa|stdout\s+i\s+stderr|stderr\s+i\s+stdout|'
                                         r'zwykl\w*\s+komunikat\w*\s+i\s+bled\w*|tego\s+samego\s+pliku') and
                            _has(clause, r'plik\w*|wspoln\w*\s+cel\w*'))
    swapped = _has(body, r'cel\w*\s+deskryptora\s+2\s+na\s+miejsce\s+deskryptora\s+1')
    return _score(wspolny=bool(together) and all(together) and not swapped,
                  rozdzielony=bool(apart) and all(apart) and not swapped)


def wsdl_mismatch(text, _ref=''):
    body = _text(text)
    contract = r'wsdl|xsd|schemat\w*|binding\w*|kontrakt\w*'
    fields = r'namespace|przestrzen\w*\s+nazw|soapaction|typ\w*\s+(?:pol|danych|element\w*)|kolejnosc\w*\s+(?:pol|element\w*)|'
    fields += r'wersj\w*\s+(?:wsdl|soap)|nazw\w*\s+operacj\w*'
    mismatch = _has(body, fields) and _has(body, r'star\w*|nieaktualn\w*|niezgodn\w*|nie\s+zgadza\w*|'
                                                      r'porown\w*|sprawdz\w*|nie\s+pasu\w*|rozbiezn\w*')
    diagnosis = _links(body, contract, r'zwalid\w*|walid\w*|porown\w*|zweryfik\w*|sprawdz\w*[^.;\n]{0,40}zadani\w*')
    return _score(niezgodnosc=mismatch, sprawdzenie=diagnosis)


def knapsack_types(text, _ref=''):
    body = _text(text)
    divisible = r'ulamkow\w*|\bpodzieln\w*|dzielic\s+przedmiot\w*|wolno\s+dzielic'
    indivisible = r'\b0\s*[-/–]\s*1\b|niepodzieln\w*|w\s+calosci\s+albo\s+wcale'
    fraction = re.search(divisible, body)
    integral_start = re.search(indivisible, body[fraction.end():]) if fraction else None
    end = fraction.end() + integral_start.start() if integral_start else len(body)
    fractional_part = body[:end]
    ratio = r'gestos\w*|wartosc\w*(?:\s+na\s+jednostk\w*)?\s*(?:/|do)?\s*wag\w*'
    fractional = bool(fraction) and _has(fractional_part, ratio) and _has(fractional_part, r'\bn\s*[·×*]?\s*log\s*n\b')
    integral_part = body[end:] if integral_start else body
    integral = (_has(integral_part, indivisible) and
                _has(integral_part, r'\bdp\b|programowan\w*\s+dynamiczn\w*') and
                _has(integral_part, r'\bn\s*[·×*]?\s*w\b|\bnw\b|\bn\s*[·×*]\s*pojemnos\w*') and
                _links(body.replace('min.', 'minimum'), r'decyzyjn\w*|decyzj\w*', r'np[- –]?zupeln\w*', 145))
    return _score(ulamkowy=fractional, zero_jeden=integral)


def trie(text, _ref=''):
    body = _text(text)
    complexity = _has(body, r'\bo\s*\(\s*d\s*\)') and not _has(body, r'\bo\s*\(\s*d\s*\)\s*(?:lub|albo)\b')
    use = _has(body, r'autouzupe\w*|podpowi\w*|prefiks\w*[^.;\n]{0,40}slow\w*|'
                     r'slownik\w*|wyszuk\w*[^.;\n]{0,45}prefiks\w*')
    return _score(zlozonosc=complexity, zastosowanie=use)


def production_debug(text, _ref=''):
    body = _text(text)
    categories = (
        r'konfigurac\w*|zmienn\w*\s+srodowiskow\w*',
        r'wersj\w*|zaleznos\w*|obraz\w*\s+wdroze\w*',
        r'dan[ey]\w*|obciazen\w*|skal\w*',
        r'uprawnieni\w*|\bsiec\w*|firewall',
        r'locale\b|utc\b|stref\w*\s+czas\w*',
    )
    systematic = _has(body, r'porown\w*|sprawdz\w*|zbada\w*|zweryfik\w*|zacznij|odtworz\w*|kolejnosc\s*:')
    coverage = sum(_has(body, item) for item in categories) >= 3
    order = _has(body, r'najpierw|nastepnie|potem|na\s+koncu|kolejnosc\s*:|(?:^|\s)1[.)]\s')
    return _score(klasy=systematic and coverage, kolejnosc=systematic and order)


def lock_and_io(text, _ref=''):
    body = _text(text)
    duration = _links(body, r'\bawait\b|i/o|siec\w*|sieciow\w*', r'trzym\w*|zajet\w*|obejmu\w*|pod\s+blokad\w*|czeka\w*')
    duration &= not _has(body, r'\bawait\s+(?:sam\w*\s+|automatycznie\s+)?zwalnia\s+(?:mutex|blokad\w*)')
    move = _links(body, r'i/o|siec\w*|sieciow\w*|zadani\w*|\bawait\b',
                  r'poza\s+(?:blokad\w*|sekcj\w*)|zwolni\w*\s+(?:ja|blokad\w*)\s+przed|zwolnij\s+(?:ja|blokad\w*)\s+przed')
    narrow = _links(body, r'odczyt\w*|zapis\w*|aktualizac\w*|kopiu\w*', r'stan\w*|dan\w*|wynik\w*')
    return _score(przyczyna=duration, skrocenie=move and narrow)


def suid(text, _ref=''):
    body = _text(text)
    effect = _links(body, r'wlasciciel\w*\s+(?:plik\w*|program\w*)', r'euid\b|uid\b|uprawnieni\w*')
    risk = _links(body, r'\bblad\b|bled\w*|wadliw\w*|luk\w*|podatn\w*', r'eskalac\w*|podwyzsz\w*|wyzsz\w*|przywilej\w*|root')
    example = _has(body, r'\b(?:passwd|chsh|chfn|sudo)\b') and not _has(
        body, r'\bnie\s+(?:np\.\s*)?(?:passwd|chsh|chfn|sudo)\b')
    return _score(efekt=effect, ryzyko=risk, przyklad=example)


def bst_degenerate(text, _ref=''):
    body = _text(text)
    sorted_keys = _has(body, r'rosnac\w*|uporzadkow\w*|posortow\w*|kolejn\w*\s+klucz\w*|po\s+kolei')
    shape = _has(body, r'lancuch\w*|list[aey]\b|list\w*\s+jedno|praw\w*\s+dziec\w*|dzieci\w*\s+po\s+jednej|'
                       r'wysokosc\w*\s+(?:n\b|rowna\s+liczbie)')
    fix = _has(body, r'\bavl\b|czerwono[- ]czarn\w*|samobalans\w*|samorownowaz\w*|'
                     r'(?:losowan\w*|losuj\w*|przetasu\w*)\s+(?:\w+\s+)?kolejnosc|zbalansowan\w*\s+drzew\w*')
    return _score(degeneracja=sorted_keys and shape, naprawa=fix)


def string_search(text, _ref=''):
    body = _text(text)
    named = _has(body, r'\bkmp\b|knuth[- –—]morris[- –—]pratt') and not _has(
        body, r'\bkmp\b[^.;\n]{0,60}(?:zawsze|za\s+kazdym\s+razem)\s+zaczyna\s+od\s+poczatku')
    prefix = _links(body, r'prefiks\w*', r'sufiks\w*') and _has(body, r'naj\w*\s+|najdluzsz\w*')
    linear = _has(body, r'\bo\s*\(\s*(?:n\s*\+\s*m|m\s*\+\s*n)\s*\)')
    return _score(metoda=named, przesuniecia=prefix, czas=linear)


def index_types(text, _ref=''):
    body = _text(text)
    btree = r'b[-+ ]*(?:drzew\w*|tree\b)|drzew\w*\s+b\b'
    hashed = r'\bhash\w*|\bhasz\w*|mieszaj\w*|mieszani\w*'
    clauses = re.split(r'[.;\n]|,\s*(?:a|natomiast)\s+', body)
    ordered = any(_has(clause, btree) and _has(clause, r'zakres\w*|przedzial\w*|\bbetween\b') and
                  _has(clause, r'sortow\w*|order\s+by|kolejnosc\w*') and
                  not _has(clause, r'nie\s+(?:obslu\w*|pomaga\w*|wspiera\w*)\s+(?:zakres\w*|sortow\w*)')
                  for clause in clauses)
    equality = any(_has(clause, hashed) and _has(clause, r'rownos\w*|\bexact\b|(?:tylko|wylacznie)\s*=') and
                   _has(clause, r'tylko|wylacznie|bez\s+(?:kolejnosc\w*|zakres\w*)|nie\s+(?:odpowie|obslu\w*)')
                   for clause in clauses)
    return _score(uporzadkowany=ordered, hasz=equality)


def negative_edges(text, _ref=''):
    body = _text(text)
    names = _has(body, r'dijkstr\w*') and _has(body, r'bellman\w*[- –—]+ford\w*')
    settled = _has(body, r'ustal\w*|ostateczn\w*|zamkniet\w*|zatwierdz\w*|zdjet\w*|zdejm\w*')
    improves = _links(body, r'ujemn\w*', r'popraw\w*|lepsz\w*|krotsz\w*|skroc\w*|zmniejsz\w*')
    swapped = _has(body, r'poprawn\w*\s+(?:jest\s+)?dijkstr\w*|uzyj\s+dijkstr\w*|'
                         r'bellman\w*[- –—]+ford\w*\s+wymaga\s+nieujemn\w*')
    return _score(algorytmy=names and not swapped, przyczyna=settled and improves)


def rest_task_endpoints(text, _ref=''):
    body = _text(text)
    declarations = list(re.finditer(
        r'\b(get|post|patch|put|delete)\s+(?:[-*]\s+sciezka\s*:\s*)?(/[^\s,;:]+)', body))
    records = {action: [] for action in ('lista', 'utworzenie', 'status')}
    for i, match in enumerate(declarations):
        end = declarations[i + 1].start() if i + 1 < len(declarations) else len(body)
        method, path = match[1], match[2].rstrip(').')
        response = set(re.findall(r'\b[1-5]\d\d\b', body[match.end():end]))
        if method == 'get' and 'status' in path:
            records['lista'].append('200' in response)
        elif method == 'post' and not _has(path, r'[?{}]'):
            records['utworzenie'].append('201' in response)
        elif method in ('patch', 'put') and path.count('/') >= 2:
            records['status'].append(bool({'200', '204'} & response))
    return _score(**{name: items and all(items) for name, items in records.items()})


def stack_and_queue(text, _ref=''):
    body = re.sub(r'\bnp\.(?=\s)', 'na przyklad', _text(text))
    stack = r'\bstos(?:u|em|ie)?\b|\bstack\b'
    queue = r'\bkolejk\w*\b|\bqueue\b'
    parts = re.split(r'[.;\n]|,\s*(?=(?:a\s+)?(?:stos|kolejk))', body)
    lifo = r'\blifo\b|ostatni\w*\s+wchodzi[^.;\n]{0,20}pierwsz\w*\s+wychodzi'
    fifo = r'\bfifo\b|pierwsz\w*\s+wchodzi[^.;\n]{0,20}pierwsz\w*\s+wychodzi'
    return _score(stos=any(_has(part, stack) and _has(part, lifo) and
                           _has(part, r'undo\b|cofa\w*|rekurencj\w*|wywola\w*|\bdfs\b|nawias\w*') for part in parts),
                  kolejka=any(_has(part, queue) and _has(part, fifo) and
                              _has(part, r'\bbfs\b|druk\w*|bufor\w*|kolejk\w*\s+do\s+okienk\w*|'
                                         r'obslu(?:g|dz)\w*\s+(?:zadani\w*|zgloszen\w*|klient\w*)') for part in parts))


def parameterized(text, _ref=''):
    body = _text(text)
    size = _links(body, r'parametr\w*', r'rozmiar\w*|\bwejscia\b|\bobok\s+n\b|\bn\s+i\s+parametr\w*|zlozonosc\w*') \
        or _has(body, r'parametr\w*\s+k\b[^.;\n]{0,70}\bn\b|\bn\b[^.;\n]{0,70}parametr\w*\s+k\b|'
                      r'wejscia\s+n\s+(?:i|oraz)\s+k\b')
    examples = sum(_has(body, pattern) for pattern in (
        r'treewidth|szerokosc\w*\s+drzew\w*', r'vertex\s+cover|pokryci\w*\s+wierzcholk\w*',
        r'liczb\w*\s+(?:usun\w*|usuw\w*|bled\w*|kolor\w*)', r'rozmiar\w*\s+klik\w*|liczb\w*\s+cykl\w*',
    )) >= 2
    flat = re.sub(r'\s|[{}·×*]', '', body)
    fpt = _has(flat, r'fpt[^.;\n]{0,65}[a-z]\(k\)n\^(?:c|\(?o\(1\)\)?)') or _links(
        body, r'\bfpt\b', r'wykladnik\w*[^.;\n]{0,30}(?:stal\w*|niezalezn\w*)')
    xp = _has(flat, r'xp[^.;\n]{0,65}n\^\(?(?:[a-z]\(k\)|k\b)') or _links(
        body, r'\bxp\b', r'wykladnik\w*[^.;\n]{0,30}(?:zale\w*|od\s+k\b)')
    return _score(parametry=size and examples, zlozonosc=fpt and xp)


def shell_operators(text, _ref=''):
    body = fold_diacritics(text.replace('`', '')).lower()
    pattern = r'(?m)(?:^|;)\s*(?:[-*]\s*)?(2>&1|2>|>>|>|\$\?)\s*:\s*([^\n;]*)'
    records = {}
    for operator, value in re.findall(pattern, body):
        records.setdefault(operator, []).append(value)
    def declared(operator, good, wrong=None):
        return operator in records and all(_has(value, good) and not (wrong and _has(value, wrong))
                                           for value in records[operator])
    overwrite, append = r'nadpis|obcin|truncate', r'dopis|append'
    stderr, stdout = r'stderr|bled\w*|standardow\w*\s+blad', r'stdout|standardow\w*\s+wyjsc\w*'
    direction = declared('2>&1', rf'(?:{stderr}).*(?:{stdout})|kopiu\w*[^.;\n]*(?:{stdout}).*do\s+(?:{stderr})',
                         rf'(?<!cel )(?<!celu )(?:{stdout})\s+(?:kier\w*\s+)?(?:na|do)\s+(?:{stderr})')
    score, detail = _score(nadpisanie=declared('>', overwrite, append), dopisanie=declared('>>', append, overwrite),
                           bledy=declared('2>', stderr, stdout), duplikacja=direction,
                           status=declared('$?', r'(?:kod|status).*(?:ostatni\w*|poprzedni\w*)'))
    return (score if direction and all(len(values) == 1 for values in records.values()) else min(score, .5)), detail


def solid(text, _ref=''):
    checks = (
        r'jed(?:en|n\w*)\s+(?:odpowiedzialn\w*|powod\w*\s+do\s+zmian\w*)',
        r'otwart[aeoy]\w*\s+na\s+rozszerz\w*|rozszerz\w*[^.;\n]{0,35}bez\s+modyfik\w*',
        r'(?:podtyp\w*|podklas\w*)[^.;\n]{0,45}(?:zastep\w*|podstaw\w*|bez\s+lamania\s+kontrakt\w*)',
        r'(?:interfejs\w*\s+wask\w*|(?:male|wask\w*)[^.;\n]{0,30}interfejs\w*|'
        r'klient\w*[^.;\n]{0,60}nie[^.;\n]{0,42}zalez\w*[^.;\n]{0,35}(?:metod\w*|interfejs\w*))',
        r'odwroc\w*\s+zalez\w*|zalez\w*[^.;\n]{0,65}abstrakcj\w*',
    )
    fields = re.findall(r'(?m)(?:^|(?<=\.))\s*(?:[-*]\s*)?([solid])\s*:\s*([^\n.]+(?:\.(?!\s+[solid]\s*:)[^\n.]*)?)',
                        _text(text))
    return _score(**{letter: bool(values := [value for label, value in fields if label == letter])
                     and all(_has(value, pattern) for value in values)
                     for letter, pattern in zip('solid', checks)})


def disk_usage(text, _ref=''):
    body = _text(text)
    clauses = re.split(r'[.;\n]|,\s*(?:a|natomiast)\s+', body)
    df = any(_has(part, r'\bdf\b') and _has(part, r'system\w*\s+plik\w*|partycj\w*|wolumin\w*|zamontowan\w*') for part in clauses)
    du = any(_has(part, r'\bdu\b') and _has(part, r'katalog\w*|sciez\w*|rozmiar\w*\s+plik\w*') for part in clauses)
    return _score(system=df, katalogi=du)


def database_transactions(text, _ref=''):
    body = _text(text)
    repeated = _has(body, r'osobno\s+dla\s+kazd\w*|dodatkow\w*\s+zapytani\w*|po\s+jednym|'
                          r'osobn\w*\s+zapytani\w*|\bn\s+odczyt\w*')
    batch = _has(body, r'\bjoin\b|eager\s+loading|zbiorcz\w*\s+pobier\w*|pobierz\w*\s+zbiorcz\w*')
    isolation = _links(body, r'izolac\w*', r'anomali\w*|widocznosc\w*|wspolbiez\w*')
    read_committed = _links(body, r'read\s+committed', r'zatwierdz\w*|fantom\w*|niepowtarzaln\w*')
    anomaly = _has(body, r'fantom\w*|niepowtarzaln\w*|phantom\s+read\w*|non[- ]repeatable\s+read\w*|'
                         r'nastepn\w*\s+odczyt\w*[^.;\n]{0,50}now\w*\s+commit')
    dirty = _has(body, r'(?<!\bnie )\bdopuszcza\s+brudn\w*\s+odczyt\w*')
    if _has(body, r'nieprawda\s*,?\s+ze\s+read\s+committed\s+dopuszcza\s+brudn\w*\s+odczyt\w*'):
        dirty = False
    return _score(zapytania=repeated and batch, izolacja=isolation and read_committed and anomaly and not dirty)


def parallel_push(text, _ref=''):
    body = _text(text)
    rejection = _has(body, r'non[- ]fast[- ]forward|drug\w*\s+push\w*[^.;\n]{0,60}odrzucon\w*') and \
        _has(body, r'rozbiez\w*|niezalezn\w*|t\w*\s+sam\w*\s+(?:galaz|branch)\w*|wspoln\w*\s+galezi|nie\s+zawiera')
    resolve = _has(body, r'\bfetch\b|pobierz\w*|\bpull\b') and \
        _has(body, r'\bmerge\b|\brebase\b|scal\w*') and _has(body, r'ponow\w*|wypchnij|rozwiaz\w*[^.;\n]{0,35}konflikt\w*')
    prevent = _has(body, r'osobn\w*\s+(?:branch\w*|galezi\w*)|komunikac\w*|czest\w*\s+(?:synchron\w*|mal\w*\s+zmian\w*)')
    force = _has(body, r'nadpisz\w*[^.;\n]{0,60}--force|konflikt\s+jest\s+zawsze|'
                       r'push\s+zawsze\s+powoduje\s+konflikt')
    return _score(push=rejection and not force, rozwiazanie=resolve and not force, zapobieganie=prevent)


def thread_counter(text, _ref=''):
    body = _text(text)
    lost = _has(body, r'odczyt\w*|czyta\w*') and _has(body, r'zapis\w*|nadpis\w*') and \
        _has(body, r'gin\w*|gub\w*|zgub\w*|utracon\w*|ten\s+sam\w*|nieatomow\w*|nie\s+jest\s+(?:operacja\s+)?atomow\w*')
    mutex = _has(body, r'(?<!\bbez )\bmutex\w*|uzyj\s+blokad\w*|blokada\b|blokad\w*\s+chron\w*')
    atomic = _has(body, r'fetch_add|interlocked\.increment|atomic\.add\w*|\batomow\w*\s+(?:inkrementac\w*|operacj\w*)')
    local = _links(body, r'lokaln\w*', r'licznik\w*|sumuj\w*|sumow\w*')
    fixes = sum((mutex, atomic, local))
    return _score(przeplot=lost, pierwsza_naprawa=fixes >= 1, druga_naprawa=fixes >= 2)


def revert_reset(text, _ref=''):
    body = _text(text)
    clauses = re.split(r'[.;\n]|,\s+natomiast\s+', body)
    revert = any(_has(clause, r'\brevert\b') and _has(clause, r'(?:dopis\w*|tworz\w*|now\w*)[^.;\n]{0,35}commit\w*')
                 and _has(clause, r'odwro\w*|odwrac\w*|cofaj\w*') for clause in clauses)
    reset = any(_has(clause, r'\breset\s+--hard\b') and _has(clause, r'przesuwa\w*|wskaznik\w*|ustawi\w*|cofa\w*') and
                _has(clause, r'indeks\w*|robocz\w*|sledzon\w*') for clause in clauses)
    shared = _links(body, r'wspoln\w*\s+branch\w*|wspoldzielon\w*\s+galezi\w*|wspoldziel\w*\s+branch\w*',
                    r'bezpiecz\w*|wybierz\w*') and _has(body, r'zachow\w*|histori\w*|odwrac\w*')
    shared &= not _links(body, r'bezpiecz\w*\s+jest|wybierz\s+', r'\breset\b', 10)
    return _score(odwrocenie=revert, reset=reset, wspolna_galaz=shared)


def float_compare(text, _ref=''):
    body = _text(text)
    binary = _has(body, r'binarn\w*|podstaw\w*\s+2|binary32') and \
        _has(body, r'zaokragl\w*|przyblizon\w*|nie\s+(?:sa|maja|mozna)[^.;\n]{0,35}(?:dokladn\w*|skonczon\w*)')
    compare = _has(body, r'isclose|tolerancj\w*|epsilon\w*[^.;\n]{0,35}(?:wzgledn\w*|absolutn\w*|skali)')
    compare &= not _has(body, r'pomij\w*\s+(?:eps|toleranc)|uzywaj\s+zawsze\s+==')
    return _score(reprezentacja=binary, porownanie=compare)


def merge_or_rebase(text, _ref=''):
    body = _text(text)
    merge_changes = r'commit\w*\s+scalaj\w*|dwo\w*\s+rodzic\w*|zachow\w*[^.;\n]{0,36}(?:histori\w*|ciag\w*\s+commit\w*)'
    rebase_changes = r'przepis\w*|zmienion\w*\s+(?:hash\w*|skrot\w*|identyfikator\w*)'
    public = r'publiczn\w*|wspoln\w*|wspoldzielon\w*'
    private = r'lokaln\w*|prywatn\w*|przed\s+wypchnie\w*'
    clauses = re.split(r'\.(?!\d)|;|\n(?=\s*#{2,}\s|\s*$)', body)
    merge = _links(body, r'\bmerge\b|scalani\w*', merge_changes) or _has(body, r'(?m)^#+\s+merge\b[\s\S]+(?:' + merge_changes + ')')
    rebase = any(_links(part, r'\brebase\b|now\w*\s+podstaw\w*', rebase_changes) and
                 not _has(part, r'\brebase\s+zachow\w*\s+hash\w*') for part in clauses)
    rebase |= _has(body, r'(?m)^#+\s+rebase\b[\s\S]+(?:' + rebase_changes + ')')
    choose = (_has(body, public) and _has(body, private) and
              (_has(body, r'\bmerge\b') and _has(body, r'\brebase\b')))
    return _score(merge=merge, rebase=rebase, wybor=choose)


def lock_order(text, _ref=''):
    body = _text(text)
    cycle = _has(body, r'cykl\w*\s+oczekiw\w*|wzajemnie\s+czeka\w*|czeka\w*\s+na\s+drug\w*[^.;\n]{0,60}trzyma\w*\s+drug\w*|'
                       r'(?:czeka\w*\s+na\s+b\b)[^.!?\n]{0,100}(?:czeka\w*\s+na\s+a\b)')
    timing = _has(body, r'przeplot\w*|krytyczn\w*\s+okn\w*|rowno(?:czes|leg)\w*|jednoczesn\w*|splot\w*\s+zdarzen\w*')
    prevention = _has(body, r'(?:ten\s+sam\w*|tym\s+samym|globaln\w*|ustalon\w*|jednolici\w*)\s+'
                           r'(?:kolejnosc\w*|porzad\w*)|jedn\w*\s+blokad\w*\s+na\s+cal\w*|'
                           r'unikaj\s+trzymania\s+wielu\s+blokad')
    return _score(cykl=cycle, przeplot=timing, zapobieganie=prevention)


def clean_code(text, _ref=''):
    body = _text(text)
    changes = (
        r'(?:nazw\w*|zmien\w*)[^.\n]{0,80}(?:calculate\w*|records|total|items|opisow\w*\s+nazw\w*)|'
        r'opisow\w*\s+nazw\w*[^.\n]{0,55}(?:funkcj\w*|zmienn\w*)',
        r'(?:usun\w*|zastap\w*)[^.\n]{0,55}komentar\w*',
        r'(?:wyodrebn\w*|wydziel\w*|wynies\w*)[^\n]{0,75}(?:stalej|warun\w*|funkcj\w*|metod\w*)',
    )
    return _score(**{name: _has(body, pattern) for name, pattern in zip(('nazwy', 'komentarz', 'podzial'), changes)})


def git_status_log(text, _ref=''):
    body = _text(text)
    clauses = re.split(r'[.;\n]|,\s*a\s+', body)
    status = any(_has(clause, r'\bgit\s+status\b|\bstatus\b') and
                 _has(clause, r'katalog\w*\s+robocz\w*|indeks\w*|staging|przed\s+commitem|zmian\w*\s+robocz\w*|'
                              r'niezacommit\w*|niesledzon\w*') for clause in clauses)
    log = any(_has(clause, r'\bgit\s+log\b|\blog\b') and _has(clause, r'commi\w*') and
              _has(clause, r'histori\w*|jedn\w*\s+wiersz\w*|krotk\w*|skrocon\w*') for clause in clauses)
    return _score(stan=status, historia=log)


def generated_artifacts(text, _ref=''):
    body = _text(text)
    track = _has(body, r'\.gitignore|nie\s+sledz\w*|wylucz\w*|wyklucz\w*|usun\w*[^.;\n]{0,40}z\s+indeksu|'
                       r'\.gitattributes|sterownik\w*\s+scalani\w*')
    regenerate = _has(body, r'przegener\w*|(?:z)?regener\w*|odtworz\w*\s+artefakt\w*|ponown\w*\s+generowan\w*')
    regenerate &= not _has(body, r'zrezygn\w*[^.;\n]{0,35}generowan\w*')
    return _score(zasady_sledzenia=track, odtworzenie=regenerate)


def exact_command_result(base):
    @wraps(base)
    def evaluate(text, ref=''):
        score, detail = base(text, ref)
        return (1.0 if score == 1 else 0.0), detail

    return evaluate


def cherry_pick_result(base):
    evaluate_exact = exact_command_result(base)

    @wraps(base)
    def evaluate(text, ref=''):
        # Polecenie nie udostępnia identyfikatora. W fixture „feature”
        # wskazuje commit „fix: literówka”.
        text = re.sub(r'(?m)^([ \t]*git[ \t]+cherry-pick[ \t]+)<hash>(?=[ \t]*(?:#|$))',
                      r'\1feature', text)
        return evaluate_exact(text, ref)

    return evaluate


# Te fabryki rozszerzają aktywny grader zamiast zastępować jego wykonanie.
WRAPPERS = {
    'ds-bst-przejscie': preorder,
    'git-commit-amend': exact_command_result,
    'git-real-merge-branch': exact_command_result,
    'git-cherry-pick': cherry_pick_result,
    'linux-awk-sum': awk_program,
    'linux-systemd': systemd_unit,
    'linux-potok': exact_command_result,
}


RUBRICS = {
    'crypto-pulapka-szyfrowanie': (crypto_choices, 'crypto:bound-encryption-password-hash-and-encoding-v1'),
    'alg-dijkstra-wynik': (dijkstra_distances, 'algorithms:per-vertex-shortest-distance-v1'),
    'prog-v-akumulacja-bledu-zmiennoprzecinkowego': (float_sum, 'programming:rounding-order-and-stable-summation-v1'),
    'ds-zlozonosc-operacji': (structure_complexities, 'data-structures:bound-hash-heap-and-bst-complexities-v1'),
    'ml-pulapka-wyciek-danych': (data_leakage, 'ml:validation-leakage-and-production-shift-v1'),
    'debug-h-blad-w-warunku': (interval_condition, 'debugging:tautology-and-inclusive-bounds-v1'),
    'linux-h-priorytet-przekierowan': (redirect_order, 'shell:bound-file-descriptor-redirection-order-v1'),
    'soap-v-wsdl-niezgodny': (wsdl_mismatch, 'soap:wire-contract-mismatch-and-diagnosis-v1'),
    'crypto-crt': (crt, 'crypto:declared-least-nonnegative-crt-solution-v1'),
    'alg-u-plecak-ulamkowy-calkowity': (knapsack_types, 'algorithms:fractional-greedy-and-integral-dp-costs-v1'),
    'git-commit-amend': (None, 'git:exact-amend-message-tree-and-history-v1'),
    'ds-trie': (trie, 'data-structures:word-length-and-prefix-use-v1'),
    'debug-v-blad-tylko-na-produkcji': (production_debug, 'debugging:ordered-production-hypotheses-v1'),
    'prog-u-lock-a-await': (lock_and_io, 'programming:network-wait-inside-lock-and-short-critical-section-v1'),
    'ds-bst-przejscie': (None, 'data-structures:preorder-with-markup-and-correction-v1'),
    'alg-notacja-o': (algorithm_complexities, 'algorithms:bound-average-sort-and-search-complexities-v1'),
    'linux-suid': (suid, 'shell:effective-owner-id-risk-and-legitimate-use-v1'),
    'ds-h-bst-degeneracja': (tree_claim_guard(bst_degenerate, 'degenerate'),
                            'data-structures:sorted-insertion-chain-and-balancing-v1'),
    'alg-u-znajdowanie-wzorcow': (string_search, 'algorithms:kmp-border-table-and-worst-case-time-v1'),
    'git-real-merge-branch': (None, 'git:verify-feature-branch-and-both-merge-modes-v1'),
    'ds-u-indeks-a-zapytania': (index_claim_guard(index_types, 'index'),
                               'data-structures:ordered-versus-hash-index-v1'),
    'alg-v-dijkstra-ujemne': (negative_edges, 'algorithms:negative-edge-invalidates-settled-distance-v1'),
    'prog-api-design': (rest_task_endpoints, 'rest:task-filter-create-and-status-contracts-v1'),
    'ds-stos-kolejka': (stack_and_queue, 'data-structures:bound-lifo-fifo-and-examples-v1'),
    'alg-u-sparametryzowany': (parameterized, 'algorithms:two-parameters-and-fpt-xp-exponents-v1'),
    'linux-ps-stdout': (shell_operators, 'shell:per-operator-stream-direction-and-status-v1'),
    'alg-lis-dlugosc': (lis, 'algorithms:single-declared-lis-length-v1'),
    'git-cherry-pick': (None, 'git:cherry-pick-only-target-commit-from-feature-v1'),
    'alg-onp': (reverse_polish, 'algorithms:exact-onp-results-bound-to-expressions-v1'),
    'prog-solid': (solid, 'programming:five-labelled-solid-principles-v1'),
    'linux-df-du': (disk_usage, 'shell:filesystem-usage-versus-path-space-v1'),
    'git-stash': (stash, 'git:ordered-switch-return-and-restore-untracked-work-v1'),
    'prog-baza-danych': (database_transactions, 'database:nplusone-and-read-committed-anomalies-v1'),
    'linux-awk-sum': (None, 'shell:awk-and-exact-sum-across-fixtures-v1'),
    'git-v-praca-rownolegla': (parallel_push, 'git:non-fast-forward-recovery-and-prevention-v1'),
    'prog-u-wspoldzielony-licznik-watki': (thread_counter, 'programming:lost-update-and-two-distinct-fixes-v1'),
    'linux-systemd': (None, 'shell:service-unit-configuration-and-restart-v1'),
    'git-revert-reset': (revert_reset, 'git:inverse-commit-hard-reset-and-shared-history-v1'),
    'prog-h-porownanie-float': (float_compare, 'programming:binary-representation-and-float-tolerance-v1'),
    'linux-potok': (None, 'shell:exact-top-ip-pipeline-across-fixtures-v1'),
    'git-v-rebase-czy-merge': (merge_or_rebase, 'git:merge-rebase-history-and-public-private-choice-v1'),
    'prog-v-kolejnosc-blokad': (lock_order, 'programming:lock-cycle-interleaving-and-global-order-v1'),
    'linux-sed': (sed_backup, 'shell:sed-global-in-place-with-backup-v1'),
    'git-remote-fetch': (remote_fetch, 'git:fetch-versus-pull-and-forward-commit-range-v1'),
    'clean-naming': (clean_code, 'programming:three-concrete-cleanup-changes-v1'),
    'basic-ls-find': (list_files, 'shell:long-list-parent-directory-and-complete-file-v1'),
    'basic-git-status': (git_status_log, 'git:working-tree-versus-short-history-v1'),
    'prog-wzorce': (patterns, 'programming:three-bound-design-pattern-choices-v1'),
    'linux-tar': (tar_archive, 'shell:create-list-and-extract-gzip-tar-v1'),
    'git-u-strategia-scalania': (generated_artifacts, 'git:generated-artifact-source-of-truth-and-regeneration-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key not in RUBRICS:
            continue
        previous = task.evaluator
        evaluator, _ = RUBRICS[task.key]
        if task.key in WRAPPERS:
            evaluator = WRAPPERS[task.key](previous)
        task.evaluator = _guard(_exclude_prompt(evaluator, task.prompt), previous)


def _exclude_prompt(evaluator, prompt):
    normalized_prompt = _text(prompt)

    @wraps(evaluator)
    def evaluate(text, reference=''):
        body = re.sub(r'^\[jezyk:[^\]\n]*\]\s*', '', _text(text))
        if body == normalized_prompt:
            return 0.0, 'odpowiedź powtarza polecenie'
        return evaluator(text, reference)

    return evaluate
