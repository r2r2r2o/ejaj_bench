"""Rubryki kanału B dla kart 488–537."""

from __future__ import annotations

import ast
import re
from functools import wraps

from localbench.tasks._internal import shard07_shell
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _big_o, _exclude_prompt
from localbench.tasks._internal.single_answer import ALTERNATIVE, decimal_answer
from localbench.util import _rejected_mention, fold_diacritics


def _asserts(body, pattern):
    """Rozpoznaj twierdzenie, pomijając wzmiankę jawnie odrzuconą w tym samym członie."""
    for match in re.finditer(pattern, body):
        prefix = re.split(r'[.;:\n]', body[max(0, match.start() - 70):match.start()])[-1]
        suffix = re.split(r'[.;\n]', body[match.end():match.end() + 40])[0]
        if not _rejected_mention(prefix, suffix):
            return True
    return False


def fact_join(text, _ref=''):
    body = _text(text)
    return _score(
        mnozenie=_asserts(body, r'fan[- ]?out|wiele\s*[- ]?do[- ]?wielu|(?:powiel|zwielokrotn|rozmnoz|duplik)\w*[^.;\n]{0,40}(?:wiersz|fakt|kwot)|'
                                r'wiele wierszy pasuje do wielu|(?:kwot|miar)\w*[^.;\n]{0,35}(?:wielokrotnie|mnoza sie)'),
        naprawa=_asserts(body, r'(?:sumuj|sumow|agreguj|agregac)\w*[^.;\n]{0,95}(?:przed zlaczen|przed (?:join|polaczen)|osobno do wspoln)|'
                               r'(?:miar|fakt)\w*[^.;\n]{0,50}osobn\w* (?:zapytan|do wspoln)|'
                               r'(?:osobn\w*|niezaleznie)\s+(?:agreguj|policz|sumuj)\w*[^.;\n]{0,50}(?:ziarn|wymiar|szczegolow)'),
    )


def tuple_references(text, _ref=''):
    body = _text(text)
    fixed = _has(body, r'nie da sie podmienic|nie (?:mozna |da sie )?(?:zmien|podmien)\w*[^.;\n]{0,45}(?:element|referenc|odwolan)|'
                       r'(?:stale|niezmienn\w*)[^.;\n]{0,35}(?:odwolan|referenc)|(?:referenc|odwolan)\w*[^.;\n]{0,45}(?:stale|niezmienn)|'
                       r'niezmienn\w*[^.;\n]{0,100}wskazuja kolejne sloty')
    contents = _asserts(body, r'list\w*[^.;\n]{0,40}(?:mutowaln|sie zmien)|(?:append|zmienia\w*|modyfikuj\w*)[^.;\n]{0,35}(?:zawartosc|obiekt|liste)')
    unhashable = _has(body, r'niehashowaln|unhashable|nie moze byc kluczem|(?:hash|hasz)\w*[^.;\n]{0,42}wymaga[^.;\n]{0,35}hashowaln')
    wrong = _asserts(body, r'krotka z lista moze byc kluczem|append podmienia referencje')
    return _score(referencje=fixed and contents and not wrong, hash=unhashable and not wrong)


_SECURITY_FIELDS = (
    r'\b(?:1[).:]|sql injection\s*:?)',
    r'\b(?:2[).:]|xss\s*:?)',
    r'\b(?:3[).:]|(?:przechowywanie\s+)?(?:hasel|hasl(?:a|o|em))\s*:)',
)


def application_security(text, _ref=''):
    body = _text(text)
    marks = sorted((m.start(), m.end(), index) for index, pattern in enumerate(_SECURITY_FIELDS)
                   for m in re.finditer(pattern, body))
    fields = [[], [], []]
    for position, (_, start, index) in enumerate(marks):
        end = marks[position + 1][0] if position + 1 < len(marks) else len(body)
        if body[start:end].strip(' \n:.;'):
            fields[index].append(body[start:end])
    if not marks:
        for field, part in zip(fields, re.split(r'\s*/\s*|;\s*|(?<=\.)\s+|\n+', body)):
            field.append(part)
    patterns = (
        r'parametr[yi]z|prepared statements?|bindowan\w* paramet|wiaz\w* paramet',
        r'escap|output encod|kodowa\w*[^.;\n]{0,25}wyjsc|sanityzacj\w*[^.;\n]{0,20}html|textcontent',
        r'argon2(?:id)?|bcrypt|scrypt|pbkdf2|(?:sol\w*[^.;\n]{0,15}hash|hash[^.;\n]{0,25}z sola)',
    )
    correct = [bool(parts) and all(_asserts(part, pattern) for part in parts)
               for parts, pattern in zip(fields, patterns)]
    if fields[2] and any(_asserts(part, r'przechowuj\w*[^.;\n]{0,20}(?:jawnie|tekst jawny|plaintext)') for part in fields[2]):
        correct[2] = False
    return _score(sql=correct[0], xss=correct[1], hasla=correct[2])


def current_customer_versions(text, _ref=''):
    body = _text(text)
    return _score(
        historia=_asserts(body, r'(?:wiel|kilk|kolejn)\w*\s+(?:wersj|rekord)|(?:okres|dat)\w* (?:waznosci|obowiazywania)'),
        stan=_asserts(body, r'is_current\b(?!\s*=\s*(?:false|0)\b)(?:\s*=\s*(?:true|1))?|(?:filtr|wyb|wez|ogranicz)\w*[^.;\n]{0,65}(?:aktualnosc|wersj\w* biezac|biezac\w* wersj|otwart\w* okres|is current)|'
                             r'(?:valid_to|end_date)\s+is null')
             and not _asserts(body, r'(?:wyb|wez|pobierz)\w*[^.;\n]{0,25}(?:najstarsz\w* wersj|wszystkie rekordy)'),
    )


def star_model(text, _ref=''):
    body = _text(text)
    schema = _asserts(body, r'\bgwiazd\w*|star schema')
    benefits = _asserts(body, r'(?:mniej|zmniejsz|ogranicz|unik)\w*[^.;\n]{0,25}(?:duplik|powtarz|redundan)|'
                              r'kompresj|prostszy dax|zapisane raz|(?:rozdziel|oddziel)\w*[^.;\n]{0,20}fakt')
    cardinality = _asserts(body, r'(?:jeden|1)\s*[- ]?do[- ]?wielu|one-to-many|(?<!\w)1\s*[:→-]\s*(?:n|\*)(?!\w)|'
                                r'fakt\w*[^.;\n]{0,20}stronie wielu[^.;\n]{0,25}wymiar\w*[^.;\n]{0,20}stronie jedn')
    direction = _asserts(body, r'(?:od|z)\s+(?:wymiar\w*|tabel\w* opisow\w*)\s*(?:\([1]\)\s*)?(?:do|na)\s+(?:fakt|tabel\w* zdarzen)|wymiar\w*\s*(?:→|->)\s*fakt')
    wrong = _asserts(body, r'(?:od|z)\s+fakt\w*\s+(?:do|na)\s+wymiar|fakt\w*\s*(?:→|->)\s*wymiar')
    return _score(schemat=schema, zaleta=benefits, kardynalnosc=cardinality, filtr=direction and not wrong)


def integer_result(text, _ref='', *, noun, expected):
    body = _text(text)
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?:\D|$))', '', body)
    label = re.compile(rf'\b(?:{noun}|wynik|odpowiedz)\s*[:=]\s*')
    labels = list(label.finditer(body))
    value = decimal_answer(body, label)
    unique = not ALTERNATIVE.search(body) and (
        len(labels) <= 1 or all(decimal_answer(body[m.start():end], label) == expected
                                for m, end in zip(labels, [*(m.start() for m in labels[1:]), len(body)]))
    )
    return _score(wynik=unique and value == expected)


def subset_count(text, reference=''):
    return integer_result(text, reference, noun='podzbiorow', expected=377)


def factorial_digits(text, reference=''):
    return integer_result(text, reference, noun='cyfr', expected=2568)


def signals(text, _ref=''):
    body = _text(text)
    marks = list(re.finditer(r'\bsigterm\b|(?<!\d)-15\b|\bsygnal\s+15\b|\bsigkill\b|(?<!\d)-9\b|(?<!\d)\b9(?= jest)', body))
    term, kill = [], []
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(body)
        (term if mark[0].endswith(('15', 'term')) else kill).append(body[mark.end():end])
    term = ' '.join(term)
    kill = ' '.join(kill)
    cannot = r'nie\s+(?:(?:moz\w*|da sie)\s+)?(?:go\s+)?(?:przechwyc|obsluzyc)|nieprzechwytywal|bez mozliwosci (?:przechwyc|obsluz)'
    return _score(
        term=_has(term, r'przechwyc|obslu|posprzat|lagodn|prosi|uporzadk|zakonczen')
             and not _has(term, cannot + r'|zabija natychmiast|bez sprzatania'),
        kill=_has(kill, cannot + r'|natychmiast|awaryjn')
             and _has(kill, r'posprzat|sprzatan|przerw|zapis|zasob|lock|tymczas|czyszczen|transakc|nie reaguje')
             and not _asserts(kill, r'mozna\s+(?:go\s+)?(?:przechwyc|obsluzyc)|daje czas na zapis'),
    )


_GRPC_MODES = (
    r'\bunary\b',
    r'\bserver[- ]streaming\b|strumien serwera',
    r'\bclient[- ]streaming\b|strumien klienta',
    r'\bbidirection\w*|dwukierunkow\w*|bidi streaming',
)


def grpc_modes(text, _ref=''):
    body = _text(text)
    marks = sorted((m.start(), m.end(), index) for index, pattern in enumerate(_GRPC_MODES)
                   for m in re.finditer(pattern, body))
    examples = (
        r'profil|uzytkownik|rekord|pobran|pobierz|odczyt|lookup|sprawdzen|logowan|ping|autoryzac|status|kurs|pogod',
        r'log\w*|subskrypc|powiadom|wynik\w*|postep|telemetri|transmisj|aktualizacj|notowan|zdarzen',
        r'upload|wgryw|fragment|porcj|pomiar|zdjec|przesyl\w* plik|parti|klient[^.;\n]{0,25}(?:wiele|kolejn\w*)[^.;\n]{0,15}(?:wiadomos|danych)',
        r'czat|chat|rozmow|gr[ay]\b|edytor|wspolprac|synchronizac|negocjacj|interaktywn',
    )
    supported = [False] * 4
    contradicted = [False] * 4
    for pos, (_, start, index) in enumerate(marks):
        end = marks[pos + 1][0] if pos + 1 < len(marks) else len(body)
        field = body[start:end]
        if _has(field, r'^\s*[:—–-]?\s*nieprawda'):
            continue
        supported[index] |= _asserts(field, examples[index])
        if index in (1, 2):
            sender = ('klient', 'serwer')[index - 1]
            contradicted[index] |= _asserts(field, rf'czat\s*$|{sender} wysyla (?:wiele|strumien|kolejne fragmenty)')
    return _score(**{name: ok and not wrong for name, ok, wrong in
                     zip(('unary', 'server', 'client', 'bidi'), supported, contradicted)})


def drill_through(text, _ref=''):
    body = _text(text)
    return _score(
        szczegoly=_asserts(body, r'(?:rekord|wiersz|transakc|szczegol)\w*[^.;\n]{0,35}(?:zrodlow|szczegolow|skladaj|stanow|stojac)|'
                                 r'(?:zrodlow\w*|pojedyncz\w*|szczegolow\w*) (?:transakc|rekord|wiersz)'),
        koszt=_asserts(body, r'(?:duz|wiel|wolumen|obciaz|odczyt|przesl|skan)\w*[^.;\n]{0,65}(?:szczegol|wiersz|fakt|magazyn|zrodl|danych)|'
                             r'koszt zalezy od wolumenu'),
    )


def idempotent_order(text, _ref=''):
    body = _text(text)
    key = _asserts(body, r'klucz\w* idempotent|klucz\w* idempotenc|idempotency[- ]key|deduplik\w*[^.;\n]{0,40}identyfikator')
    handling = _asserts(body, r'(?:zapis|zachow|pamiet|zwroc)\w*[^.;\n]{0,40}(?:wynik|odpowiedz)|unikaln\w* (?:indeks|ogranicz)')
    race = _asserts(body, r'wyscig|(?:oba|obie|rownolegl)\w*[^.;\n]{0,60}(?:brak wpisu|nie istnieje|nie ma|przed zapisem)')
    return _score(klucz=key and handling, wyscig=race)


def reflog_recovery(text, _ref=''):
    body = _text(text)
    instructions = re.sub(r'(?m)^\s*#.*$', '', body)
    lookup = _asserts(instructions, r'\bgit reflog\b')
    restore = _asserts(instructions, r'\bgit (?:branch\s+\S+|(?:switch|checkout)\s+-(?:c|b)\s+\S+|reset\s+--hard)\s+(?:<[^>\n]+>|head@\{\d+\}|[a-f0-9]{5,}\b|\$?\w*hash\w*)')
    reason = _asserts(body, r'(?:reset|reflog)[^.;\n]{0,35}(?:przesun|położ|poloz|wskaznik)|'
                             r'(?:commity|obiekty)[^.;\n]{0,35}(?:istnieja|pozostaja|gc|odsmiec)')
    return _score(odzyskanie=lookup and restore, obiekty=reason)


def date_index(text, _ref=''):
    body = _text(text)
    absolute = _has(body, r'(?:nie moze|nie da sie)[^.;\n]{0,40}(?:skorzystac|uzyc)[^.;\n]{0,30}indeks|'
                          r'musi zawierac[^.;\n]{0,45}lewy prefiks[^.;\n]{0,35}dalo sie uzyc')
    return _score(
        prefiks=not absolute and _asserts(body, r'lew\w* prefiks|(?:uporzadkowan|najpierw|pierwsz)\w*[^.;\n]{0,35}(?:status|kolumn)|'
                                            r'status\w*[^.;\n]{0,25}(?:pierwsz|poczat)'),
        koszt=_asserts(body, r'(?:drugi|odwrocon|kazdy)\w* indeks[^.;\n]{0,90}(?:koszt|miejsce|rozmiar|pomoc|przyspiesz|wydajnosc)')
              and not _asserts(body, r'(?:podwaja|zawsze dwukrotnie zwieksza) koszt zapisu'),
        zmiana=_asserts(body, r'(?:indeks|index)[^.;\n]{0,45}(?:samej dacie|na dacie|na date|on\s+\w+\s*\(\s*data_utworzenia\s*\))|'
                              r'(?:zmian|zmien)\w*[^.;\n]{0,25}kolejnosc[^.;\n]{0,30}kolumn|'
                              r'(?:brin|partycjon)\w*[^.;\n]{0,25}(?:data|dacie)'),
    )


def pbi_performance(text, _ref=''):
    body = _text(text)
    cause = _asserts(body, r'kardynalnosc|licznosc|liczb\w* (?:wiersz|kolumn)|duz\w* wolumen|wiel\w* roznych wartosci')
    measures = (
        r'(?:usun|odrzuc|ogranicz)\w*[^.;\n]{0,35}kolumn|(?:wezszych|oszczedn\w*) typ',
        r'(?:dodaj|przygotuj|stosuj|trzymac|gotow\w*|tabel\w*)[^.;\n]{0,30}(?:agregac|podsumowan|wyciag)',
        r'(?:odswiez\w*|przyrostow\w*)[^.;\n]{0,40}(?:przyrostow|odswiez|tylko now\w* partyc)|partycj\w*[^.;\n]{0,25}histori',
        r'(?:optymaliz|zoptymaliz|przenies)\w*[^.;\n]{0,40}(?:zapytan|zrodl|query folding)',
    )
    improved = sum(_asserts(body, pattern) for pattern in measures)
    return _score(przyczyna=cause, kierunek_1=improved >= 1, kierunek_2=improved >= 2, kierunek_3=improved >= 3)


def equality_hash(text, _ref=''):
    body = _text(text)
    disabled = _has(body, r'\bhash\s*(?:=|na)?\s*none|(?:wylacz|traci)\w*[^.;\n]{0,38}(?:hash|hasz)|'
                          r'niehashowaln\w*|unhashable|nie moze byc kluczem')
    missed = _has(body, r'(?:rowne|rownowazn)\w* obiekt\w*[^.;\n]{0,40}(?:rown\w* hash|ten sam hash)|'
                        r'rozn\w* (?:hasz|hash)\w*|(?:hash|hasz)\w* sa rozne|inn\w* (?:kubelk|koszyk)|'
                        r'hash\(\w+\)\s*!=\s*hash\(\w+\)')
    wrong = _asserts(body, r'hash po tozsamosci gwarantuje|slownik[^.;\n]{0,30}ignoruje hash')
    return _score(niehashowalnosc=disabled, wyszukiwanie=missed and not wrong)


def solid_interfaces(text, _ref=''):
    body = _text(text)
    lsp = _asserts(body, r'\blsp\b|(?:podstaw|podmien|substy)\w* (?:liskov|liskow)')
    isp = _asserts(body, r'\bisp\b|segregacj\w* interfejs')
    classes = {}
    for match in re.finditer(r'(?m)^\s*class\s+(\w+)(?:\(([^)\n]*)\))?\s*:\s*', body):
        end = re.search(r'(?m)^\s*class\s+\w+', body[match.end():])
        region = body[match.end():match.end() + end.start()] if end else body[match.end():]
        classes[match[1]] = (re.findall(r'\w+', match[2] or ''), set(re.findall(r'\bdef\s+(work|eat)\s*\(', region)))
    worker = {name for name, (_, methods) in classes.items() if name != 'robot' and methods == {'work'}}
    eater = {name for name, (_, methods) in classes.items() if name != 'robot' and methods == {'eat'}}
    parents, methods = classes.get('robot', ([], set()))
    split = worker and eater
    robot = split and (worker.intersection(parents) or 'work' in methods) and not eater.intersection(parents) and 'eat' not in methods
    return _score(lsp=lsp, isp=isp, podzial=split, robot=robot)


def conformed_customer(text, _ref=''):
    body = _text(text)
    same_fact_grain = _asserts(body, r'(?:wspoln\w*|identyczn\w*|to samo) ziarn\w* fakt')
    return _score(
        wymiar=_asserts(body, r'konformowan\w* wymiar|wymiar\w* konformowan|wspoln\w* wymiar|identyczny wymiar'),
        klucz=_asserts(body, r'(?:wspoln|sam|jedn)\w* (?:klucz|identyfikator)|\bjeden identyfikator|mapowan\w*[^.;\n]{0,35}klucz'),
        semantyka=_asserts(body, r'(?:definicj|znaczeni|semantyk)\w*[^.;\n]{0,30}(?:atrybut|pol)|identyczn\w*[^.;\n]{0,30}histor')
                  and not same_fact_grain and not _asserts(body, r'znaczenie atrybutow nie musi byc zgodne'),
    )


def olap_rollup(text, _ref=''):
    body = _text(text)
    roll = r'roll[- ]up'
    drill = r'drill[- ]down'
    roll_field = re.search(rf'{roll}\b(.*?)(?:{drill}\b|$)', body, re.S)
    drill_field = re.search(rf'{drill}\b(.*?)(?:{roll}\b|$)', body, re.S)
    return _score(
        rollup=roll_field and _asserts(roll_field[1], r'w gore|wyzsz\w* poziom|(?:od|z) miesiac\w* do roku|miesiac\w*\s*[→-]'),
        drilldown=drill_field and _asserts(drill_field[1], r'w dol|rozwija|bardziej szczegolow|(?:od|z) roku do miesiac|rok\w*\s*[→-]'),
        sql=_has(body, r'\bselect\b[\s\S]+\bfrom\b[\s\S]+?\bgroup\s+by\s+rollup\s*\(\s*\w+'),
    )


def heuristic_quality(text, _ref=''):
    body = _text(text)
    evidence = _asserts(body, r'reprezentatywn|przekroju instancji|rozklad (?:wynik|bled)|skrajn\w*|najgorsz\w*')
    benchmark = _asserts(body, r'optimum|optymaln\w*|referencyjn\w*|siln\w* baz|dokladn\w* solver|doln\w* granic')
    use = _asserts(body, r'(?:ryzyk|odchyleni)\w*[^.;\n]{0,30}akcept|akcept\w*[^.;\n]{0,20}(?:ryzyk|odchylen)|'
                         r'(?:krok|rozwiazanie) wstepn|wstepn\w* rozwiaz|dopuszczaln\w*[^.;\n]{0,23}ryzyko|'
                         r'gdy[^.;\n]{0,35}nie (?:potrzeb|wymag)\w*[^.;\n]{0,25}gwaranc')
    return _score(pomiar=evidence and benchmark, uzycie=use)


def cgroup_oom(text, _ref=''):
    body = _text(text)
    cause = _asserts(body, r'limit\w*[^.;\n]{0,35}(?:cgroup|grup|kontener|memorymax)|'
                           r'(?:cgroup|kontener|grup\w* systemd)[^.;\n]{0,55}limit|memorymax')
    diagnose = _asserts(body, r'(?:sprawdz|zweryfikuj|sprawdzenie)\w*[^;\n]{0,70}(?:memory[._](?:max|current|events)|limit|log\w* jadra)|'
                              r'memory\.max[^.;\n]{0,45}memory\.(?:current|events)')
    return _score(limit=cause, diagnostyka=diagnose)


def grpc_versions(text, _ref=''):
    body = _text(text)
    coexist = _asserts(body, r'(?:v2|now\w* wersj)[^.;\n]{0,55}obok[^.;\n]{0,35}(?:v1|star)|'
                             r'(?:obie|dwie) wersje rownolegle|dzialaja rownolegle|oddzieln\w* pakiet|wersj\w* kontraktu rownolegle')
    burden = _asserts(body, r'adapter|migracj\w*[^.;\n]{0,30}klient|telemetri|utrzymywa\w*[^.;\n]{0,30}(?:obie|wersje)|'
                             r'zgodnosc zachowania|wygaszenie starego|wycofanie|warstw\w* adaptacyjn|monitoring uzycia|spojnosc danych i stanu')
    return _score(wersje=coexist, wspolistnienie=burden)


def pbi_access(text, _ref=''):
    body = _text(text)
    release = _asserts(body, r'workspace|obszar\w* robocz|kontrolowan\w* aplikac|portal z uwierzytelnianiem')
    roles = _asserts(body, r'rol\w*[^.;\n]{0,35}(?:grup|uprawn)|grup\w*[^.;\n]{0,35}(?:dostep|rol)|najmniejsz\w* uprawn')
    data = _asserts(body, r'\brls\b|zabezpieczeni\w* wiersz|(?:ogranicz|zaw[eę]z|wylacz|zakaz)\w*[^.;\n]{0,30}(?:eksport|pobier)|'
                          r'ograniczeni\w* na poziomie wiersz')
    return _score(publikacja=release and roles, zabezpieczenia=data)


def git_hooks(text, _ref=''):
    body = _text(text)
    local = _asserts(body, r'pre-commit|lokaln\w* (?:hook|hak)|hak\w* lokaln')
    weak = _has(body, r'nie (?:jest wymusz|sa zabezp|byc zainstal)|(?:moz\w*|da sie)[^.;\n]{0,30}(?:obejsc|ich nie zainstal)|'
                      r'--no-verify|mozna pominac flaga|nie byc zainstalowan')
    gate = _asserts(body, r'(?:wymag|obowiazk|bramk|nieusuwaln|odrzuc|ochron)\w*[^.;\n]{0,65}(?:\bci\b|serwer|galez|sprawdzen)|'
                           r'(?:\bci\b|serwer)[^.;\n]{0,70}(?:bramk|wymag|obowiazk|odrzuc|nieusuwaln)')
    return _score(lokalne=local and weak, bramka=gate)


def identity_insert(text, _ref=''):
    body = _text(text)
    sequence = _has(body, r'sekwencj|nextval')
    gap = _has(body, r'(?:rollback|wycofan)\w*[^.;\n]{0,30}nie (?:cofa|zwra)|nie (?:cofa|zwra|wycof)\w*[^.;\n]{0,35}(?:nextval|rollback|wycofan)|'
                     r'wycofal\w*[^;\n]{0,95}nie zostanie ponownie przydzielon|nietransakcyjn|nie transakcyjn')
    wait = _asserts(body, r'(?:wstawi|insert|blokad|czeka)\w*[^;\n]{0,90}(?:unikaln|klucz obcy|klucza obcego|koliduj|zamek|blokad\w* wiersz)|'
                          r'(?:unikaln|klucz obcy)\w*[^.;\n]{0,35}czeka')
    return _score(luka=sequence and gap, blokada=wait)


def window_share(text, _ref=''):
    body = _text(text)
    group = _asserts(body, r'group by[^.;\n]{0,42}(?:zwija|redukuje|traci|zmniejsza|agreguje wiersze)|grupowan\w*[^.;\n]{0,45}(?:traci|zwija|usuwa)|ginie szczegol')
    partition = _asserts(body, r'\bover\s*\(\s*partition\s+by\s+\w+|(?:okn|okien)\w*[^.;\n]{0,45}partycjon\w*[^.;\n]{0,20}kateg')
    ratio = _asserts(body, r'kwot\w*\s*(?:\*\s*100(?:[.,]0)?\s*)?/\s*sum|podziel kwote|udzial\s*=|100(?:[.,]0)?\s*\*\s*kwot')
    return _score(grupowanie=group, okno=partition and ratio)


def mutable_default(text, _ref=''):
    body = _text(text)
    initial = _asserts(body, r'(?:raz|jednokrotnie)[^.;\n]{0,50}(?:definicj|wykonywane jest def)|'
                             r'(?:definicj|wykonywan\w* def)[^.;\n]{0,45}(?:raz|jednokrotnie)')
    shared = _asserts(body, r'tej samej listy|tego samego obiektu|(?:jedn\w*|wspoln\w*) obiekt|wspoldzielon|powtornie uzywa|'
                            r'(?:raz|wczesniej)[^.;\n]{0,35}utworzon\w* list')
    wrong = _asserts(body, r'(?:nowa lista|domysln\w* wartosc) powstaje przy kazdym wywolaniu')
    return _score(mechanizm=initial and shared and not wrong)


def program_complexities(text, _ref=''):
    body = _text(text)
    marks = list(re.finditer(r'(?<![\w(])([123])\s*[.):]', body))
    fields = {index: [] for index in '123'}
    if marks:
        for pos, mark in enumerate(marks):
            end = marks[pos + 1].start() if pos + 1 < len(marks) else len(body)
            fields[mark[1]].append(body[mark.end():end])
    else:
        for index, value in zip(fields, re.split(r'[,;\n]+', body)):
            fields[index].append(value)

    def matches(field, expected):
        # Dla słownika wolno odrębnie podać pesymistyczny przypadek.
        first = re.split(r'(?:dla dict )?najgorszy przypadek', field, maxsplit=1)[0]
        values = re.findall(r'\bo\s*\((?:[^()]|\([^()]*\))*\)', first)
        return bool(values) and all(_big_o(value) == expected and _asserts(first, re.escape(value)) for value in values)

    return _score(**{index: bool(fields[index]) and all(matches(field, expected) for field in fields[index])
                     for index, expected in zip(fields, ('o(logn)', 'o(n)', 'o(1)'))})


def scd_types(text, _ref=''):
    body = _text(text)
    labels = list(re.finditer(r'(?:scd(?: typ)?|typ)\s*([12])\b', body))
    fields = {'1': [], '2': []}
    for index, label in enumerate(labels):
        end = labels[index + 1].start() if index + 1 < len(labels) else len(body)
        fields[label[1]].append(body[label.end():end])
    first, second = (' '.join(fields[name]) for name in ('1', '2'))
    return _score(
        scd1=_asserts(first, r'nadpis|zamian\w* wartosc') and _has(
            first, r'bez histori|traci przeszlosc|nie potrzeb\w* zachowac histor|'
                   r'raport\w*[^.;\n]{0,45}(?:widza|pokaza|pokazywac) (?:now\w*|aktualn\w*)'),
        scd2=_asserts(second, r'dopisuje|now\w* (?:wiersz|rekord|wersj)') and _asserts(second, r'histor|zachow\w*|okres\w* waznosc'),
    )


def pbi_filter_direction(text, _ref=''):
    body = _text(text)
    setting = _asserts(body, r'cross filter direction|kierunek (?:filtrowania|propagacji)|single\b|jednokierunkow')
    direction = _asserts(body, r'(?:od|z|ze) (?:stron\w* )?[„"\']?(?:jeden|jednej|jednego|1|(?:tabel\w* )?wymiar\w*)[”"\']?'
                              r'\s+(?:do|na|w strone)\s+(?:stron\w* )?[„"\']?(?:wiel\w*|n\b|\*|(?:tabel\w* )?fakt\w*)|'
                              r'(?:both|dwukierunkow\w*)[^.;\n]{0,45}(?:obie strony|w obie|obu kierunk|dwukierunk)|'
                              r'z tabeli po stronie (?:jeden|1) na strone (?:wiele|n)')
    wrong = _asserts(body, r'(?:single|jednokierunkow\w*)[^.;\n]{0,47}(?:od|z) (?:strony )?(?:wiel\w*|fakt\w*) (?:do|na) (?:strony )?(?:jeden|1\b|wymiar)')
    wrong |= _has(body, r'kierun\w*[^.;\n]{0,45}(?<!\bnie )\b(?:ustawia\w*|okresla\w*|wynika)[^;\n]{0,50}\bon update cascade|'
                       r'propaguj\w*[^.;\n]{0,45}aktualizacj\w* klucz\w* obc')
    return _score(kierunek=setting and direction and not wrong)


def triangular_loop(text, _ref=''):
    body = _text(text).replace('−', '-')
    quadratic = _asserts(body, r'(?:\bo|θ)\s*\(\s*n(?:\s*\^2|²|\s*\*\s*n)\s*\)|kwadratow')
    formula = _has(body, r'n\s*(?:[·*×]\s*)?\(?n\s*-\s*1\)?\s*(?:/|÷)\s*2|szereg arytmetyczny|suma\s*0\s*\+\s*1')
    formula |= _has(body, r'\\(?:d?frac)\s*\{\s*n\s*\(\s*n\s*-\s*1\s*\)\s*\}\s*\{\s*2\s*\}')
    count = _has(body, r'499[\s.,]*999[\s.,]*500[\s.,]*000|500\s*miliard|5\s*[·×*]\s*10\s*\^\s*\{?11|5e\+?11|10\^12/2')
    return _score(rzad=quadratic, rachunek=formula and count)


def grep_context(text, reference=''):
    score, detail = shard07_shell.grep_context(text, reference)
    if score != 1:
        return 0.0, detail
    log = ('a\nb\nc\n_ERROR\nERROR_42\nlower error\nstart\nleft\n[ERROR] punctuated\nright\nend\n'
           'e\nf\nERROR2\nx\n')
    score, detail = shard07_shell._test(text, {'app.log': log}, 'start\nleft\n[ERROR] punctuated\nright\nend\n')
    return float(score == 1), detail


grep_context.requires_exec = True


def grpc_flow(text, _ref=''):
    body = _text(text)
    return _score(
        transport=_asserts(body, r'kontrol\w* przeplywu|flow control|okn\w* (?:przeplywu|http)|(?:http/2|transport)[^.;\n]{0,35}reguluje tempo')
                  and not _has(body, r'(?:transport|grpc)[^.;\n]{0,30}nie ma[^.;\n]{0,20}kontroli przeplywu'),
        serwer=_asserts(body, r'(?:serwer|nadawca)[^.;\n]{0,55}(?:await|czeka|gotowosc|ogranicz\w* bufor|ogranicz\w* kolej)')
               and not _asserts(body, r'serwer moze ignorowac gotowosc'),
        klient=_asserts(body, r'(?:klient|odbiorca)[^.;\n]{0,60}(?:ogranicz|przetwarz\w*[^.;\n]{0,20}(?:biezaco|strumieniowo)|pobiera kolejna porcje|czyta wraz)|'
                              r'(?:po stronie klienta|odbiorca):\s*\n\s*[-*]?\s*czytaj[^.;\n]{0,30}biezaco')
               and not _has(body, r'klient moze[^.;\n]{0,35}bez limitu'),
    )


def degenerate_dimension(text, _ref=''):
    body = _text(text)
    name = _asserts(body, r'wymiar\w* zdegenerowan|degenerate dimension')
    okay = _has(body, r'nie (?:jest (?:to )?)?blad|poprawn\w*|bez (?:osobnej )?tabeli')
    return _score(nazwa=name, ocena=okay and not _asserts(body, r'(?:zawsze jest|to jest) bledem'))


def bounded_stream(text, _ref=''):
    body = _text(text)
    accumulation = _asserts(body, r'(?:nieograniczon|narastajac)\w*[^.;\n]{0,25}(?:kolej|bufor|kolekc)|'
                                  r'bufor[^.;\n]{0,35}rosnie|trzyma[^.;\n]{0,35}cal\w*[^.;\n]{0,20}(?:plik|strumien)|'
                                  r'(?:bufor|gromadz|akumul)\w*[^.;\n]{0,40}(?:bez ograniczen|bez limitu)|'
                                  r'gromadzeni\w* odczytanych danych w pamieci')
    incremental = _asserts(body, r'przetwarz\w*[^.;\n]{0,35}(?:porcj|przyrostowo|linia po linii|rekord|kawalek)|'
                                 r'nie gromadz\w* wynik|przetwarz\w* kazd\w* od razu')
    limit = _asserts(body, r'\bbackpressure\b|ogranicz\w* (?:kolejk|bufor)|limit\w*[^.;\n]{0,27}(?:rekord|rozmiar|kolejk)|'
                           r'zwolnic czytanie')
    return _score(przyczyna=accumulation, rozwiazanie=incremental and limit)


def large_git_files(text, _ref=''):
    body = _text(text)
    keep = _asserts(body, r'(?:star|poprzedni|kolejn|rozna)\w*[^.;\n]{0,30}(?:wersj|blob)\w*[^.;\n]{0,38}(?:histor|obiekt)|'
                          r'(?:zostaje|pozostaj)\w* w historii|zachowuje w historii|git przechowuje historie[^.;\n]{0,55}zachowuje[^.;\n]{0,25}wersj')
    future = _asserts(body, r'\blfs\b|(?:przechowuj|przenies)\w*[^.;\n]{0,50}poza repozytorium')
    existing = _asserts(body, r'(?:przepis|migracj|wyczysc)\w*[^.;\n]{0,35}histori|filter-repo|\bbfg\b')
    no_deltas = _has(body, r'(?:nie potrafi|nie moze|nigdy nie)\s+[^.;\n]{0,30}(?:spakowac|pakowac|kompresowac)[^.;\n]{0,14}delt')
    return _score(historia=keep and not no_deltas, nowe=future, stare=existing)


def null_antijoin(text, _ref=''):
    body = _text(text)
    unknown = _asserts(body, r'\bunknown\b|trojwartosciow|warunek jest nieznany')
    correlation = (r'(?:\b\w+\.)?klient_id\s*=\s*(?:\w+\.)?id\b|'
                   r'\b(?:\w+\.)?id\s*=\s*(?:\w+\.)?klient_id\b')
    repairs = (
        _asserts(body, rf'(?:skorelowan\w*\s+not exists|not exists[^;.\n]{{0,100}}skorelowan)|'
                       rf'not exists\s*\([^;]{{0,145}}\bwhere\b[^;]{{0,65}}(?:{correlation})'),
        _asserts(body, r'(?:klient_id\s+is\s+not\s+null)|odfiltr\w*\s+null[^.;\n]{0,25}podzapyt'),
        _asserts(body, r'left join[^;]{0,155}(?:\bklient_id\s+is null|antijoin|po kliencie[^;]{0,35}is null)'),
    )
    fixes = sum(repairs)
    return _score(logika=unknown, poprawka_1=fixes >= 1, poprawka_2=fixes >= 2)


def pbi_freshness(text, _ref=''):
    body = _text(text)
    options = sum(_asserts(body, pattern) for pattern in (
        r'\bimport\b|odswiezan\w* (?:import|cyklicz)|cykl odswiez|mikrobatch',
        r'\bdirectquery\b|zapytani\w* bezposredni|bezposredni\w* zapytani|odpytywanie bazy',
        r'strumieniow|strumieniuj|push dataset|wykres\w* strumien|streaming|event-driven',
    ))
    cost = _asserts(body, r'opoznienie|obciazeni\w* zrodl|koszt\w*|limit\w*|przepustowosc')
    return _score(tryby=options >= 2, kompromis=cost)


def shallow_copy(text, _ref=''):
    body = _text(text)
    shares = _asserts(body, r'(?:te sam\w*|tej samej|tych samych|wspoldziel)\w*[^.;\n]{0,32}(?:list|element|obiekt|zagniezdz)|'
                            r'wspoldzieli elementy|jeden obiekt|ta sam\w*[^.;\n]{0,22}(?:list|obiekt)')
    deepest = _asserts(body, r'\bdeepcopy\b|glebok\w* kopi')
    context = _asserts(body, r'niezalezn\w*|mutowaln|mutacj|edytowan|zagniezdz')
    wrong = _asserts(body, r'copy\.copy rekurencyjnie kopiuje|shallow copy[^.;\n]{0,35}niezalezn\w* wnetrz')
    return _score(wspoldzielenie=shares and not wrong, gleboka=deepest and context and not wrong)


def _odd_comprehension(body):
    for match in re.finditer(r'\[[^\[\]\n]*\bfor\b[^\[\]\n]*\]', body):
        try:
            tree = ast.parse(match[0], mode='eval').body
        except SyntaxError:
            continue
        if not isinstance(tree, ast.ListComp) or len(tree.generators) != 1:
            continue
        clause = tree.generators[0]
        if not (isinstance(tree.elt, ast.Name) and isinstance(clause.target, ast.Name)
                and tree.elt.id == clause.target.id and isinstance(clause.iter, ast.Name)
                and clause.iter.id == 'xs' and len(clause.ifs) == 1):
            continue
        expression = ast.unparse(clause.ifs[0])
        name = re.escape(tree.elt.id)
        if re.fullmatch(rf'{name}\s*%\s*2(?:\s*(?:!=\s*0|==\s*1))?', expression):
            return True
    return False


def list_removal(text, _ref=''):
    body = _text(text)
    shift = _asserts(body, r'przesuw\w*|przeskaku\w*|zmienia\w* pozycj')
    skip = _asserts(body, r'pomij\w*|omija\w*|przeskaku\w*|iterator[^.;\n]{0,30}indeks')
    copy = _has(body, r'for\s+\w+\s+in\s+(?:xs\[:\]|xs\.copy\(\)|list\(xs\))') and _has(body, r'xs\.remove')
    copy &= not _has(body, r'if\s+\w+\s*%\s*2\s*(?:==\s*1|!=\s*0)|usun\w* nieparzyst')
    reverse = _has(body, r'(?:od konca|od tylu)[^.;\n]{0,50}(?:indeks|usun)|reversed\s*\(\s*range')
    false_trace = _asserts(body, r'\[2,\s*4,\s*6\]\s*(?:daje|zwraca)\s*(?:pusta|\[\s*\])')
    return _score(pominiecie=shift and skip and not false_trace,
                  poprawka=(_odd_comprehension(body) or copy or reverse) and not false_trace)


def etl_elt(text, _ref=''):
    body = _text(text)
    marks = list(re.finditer(r'\b(etl|elt)\b', body))
    fields = {'etl': [], 'elt': []}
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(body)
        fields[mark[1]].append(body[mark.end():end])
    before = r'(?:transform|przeksztalc|czysc)\w*[^.;\n]{0,35}przed[^.;\n]{0,22}(?:ladow|zaladow|zapis|wczyt)|'
    before += r'laduje po transformacji|dane czyszczone po drodze|przeksztalcan\w* przed zaladow|transformacj\w*[^.;\n]{0,30}na koncu ladow|extract,\s*transform,\s*load'
    after = r'(?:transform|przeksztalc)\w*[^.;\n]{0,35}po[^.;\n]{0,22}(?:ladow|zaladow|zapis|wczyt)|'
    after += (r'(?:najpierw )?laduj\w*[^.;\n]{0,55}(?:potem transform|transformuj w niej|surowe dane)|'
              r'(?:zaladow|ladowan)\w*[^.;\n]{0,35}potem (?:obrobka|transformacj)|extract,\s*load,\s*transform|'
              r'^\s*[:—–-]?\s*po (?:wczytaniu|zaladowaniu|zapisie)')
    cloud = _asserts(body, r'skalowaln\w*|skalowanie obliczen|moc obliczeniow|elastyczn\w* moc|hurtown\w*[^.;\n]{0,30}skaluje')
    order = any(_asserts(field, before) for field in fields['etl']) and any(_asserts(field, after) for field in fields['elt'])
    reversed_order = any(_asserts(field, after) for field in fields['etl']) or any(_asserts(field, before) for field in fields['elt'])
    return _score(kolejnosc=order and not reversed_order, chmura=cloud and not reversed_order)


def slice_dice(text, _ref=''):
    body = _text(text)
    slice_field = re.search(r'\bslice\b(.*?)(?:\bdice\b|$)', body, re.S)
    dice_field = re.search(r'\bdice\b(.*?)(?:\bslice\b|$)', body, re.S)
    return _score(
        slice=slice_field and _asserts(slice_field[1], r'jed\w* (?:wymiar|wartosc|przekroj|predykat)|pojedyncz\w* przekroj|tylko rok'),
        dice=dice_field and _asserts(dice_field[1], r'podkostk|kilk\w* (?:wymiar|predykat|filt)|kombinacj\w* filt'),
        sql=_asserts(body, r'\bwhere\b'),
    )


def greedy_or_dp(text, _ref=''):
    body = _text(text)
    greedy = _asserts(body, r'dowod wymiany|wlasnosc (?:wyboru zachlann|zachlannego wyboru)|'
                            r'lokaln\w* wybor[^.;\n]{0,45}(?:wlaczyc do optimum|nie psuje optimum)|'
                            r'wybor (?:zachlanny|lokalnie najlepszy)[^.;\n]{0,40}globaln')
    dp = _asserts(body, r'(?:podproblemy|mniejsz\w* problemy)[^.;\n]{0,35}(?:powtarz|naklada)|'
                        r'optymaln\w* podstruktur|naklad\w*[^.;\n]{0,25}podproblem|wiele podproblemow[^.;\n]{0,40}kombinac')
    return _score(zachlannosc=greedy, dynamiczne=dp and _asserts(body, r'\bdp\b|programowani\w* dynamiczn'))


def systemd_database(text, _ref=''):
    body = _text(text)
    order = _asserts(body, r'\bafter\s*=|\bbefore\s*=')
    ready = _asserts(body, r'healthcheck|execstartpre|(?:sprawdz|czeka|gwarantuj|odzwierciedl)\w*[^.;\n]{0,25}gotowosc|type=notify')
    recover = _asserts(body, r'restart\s*=\s*(?:on-failure|always)|\bretry\b|ponaw\w*[^.;\n]{0,35}(?:polacz|backoff)|backoff')
    return _score(start=order and ready, awaria=recover)


def streaming_cost(text, _ref=''):
    body = _text(text)
    benefit = _asserts(body, r'(?:wiele|kolejn)\w*[^.;\n]{0,32}(?:komunikat|wiadomos)|'
                             r'(?:narzut|naglowk)\w*[^.;\n]{0,33}(?:raz|amortyz)|amortyz\w* narzut|przyrostow\w* dostarcz')
    cost = _asserts(body, r'backpressure|wznowieni|zerwanie|(?:dlugowieczn|utrzymywa)\w*[^.;\n]{0,30}(?:stan|sesj)|'
                          r'czesciow\w* (?:efekt|przetworz)|head-of-line|bledy w polowie')
    return _score(zysk=benefit, koszt=cost)


def dax_context(text, _ref=''):
    body = _text(text)
    explain = _has(body, r'konteksci\w* filt|kontek\w* wiersza|filtr\w*[^.;\n]{0,25}cala tabele')
    fix = _asserts(body, r'grupuj po|dodac grupowanie|zawezic filtr|\bcalculate\b|(?:automatyczn\w*|sama)[^.;\n]{0,20}(?:przenosi|przechodzi)')
    wrong = _asserts(body, r'miara zawsze dziedziczy|(?:miar\w*|calculate) zawsze[^.;\n]{0,20}(?:potrzeb|wymag)|'
                           r'zawsze (?:jawnie trzeba uzyc|potrzebny) calculate')
    no_implicit_transition = _has(body, r'kontekst wiersza nie przechodzi automatycznie do miary')
    return _score(kontekst=explain and not wrong, naprawa=fix and not wrong and not no_implicit_transition)


def lost_update(text, _ref=''):
    body = _text(text)
    effect = _asserts(body, r'nadpis\w*[^.;\n]{0,40}(?:licznik|inkrement|zmian|pierwsz)|lost update|zgubion\w* aktualizac')
    local = _asserts(body, r'(?:tylko|czesciow)\w*[^.;\n]{0,27}(?:zmienion\w* (?:pol|kolumn)|aktualizac)|'
                           r'atomow\w*[^.;\n]{0,24}(?:update|inkrement)|licznik\s*=\s*licznik\s*\+\s*1')
    concurrency = _asserts(body, r'wersjonowan|optymistyczn|if-match|\betag\b|wersj\w* rekord\w*[^.;\n]{0,32}(?:odrzuc|ponow)')
    return _score(mechanizm=effect, zapis_pol=local, kontrola=concurrency)


def git_merge_conflict(text, _ref=''):
    body = _text(text)
    find = _asserts(body, r'\bgit (?:status|diff(?:\s|/)[^;\n]{0,35}(?:--name-only|--diff-filter=u))')
    mark = _asserts(body, r'\bgit add\s+(?:--\s+)?(?:\./)?a\.txt\b')
    finish = _asserts(body, r'\bgit (?:merge\s+--continue|commit)\b') and mark
    abort = _asserts(body, r'\bgit merge\s+--abort\b')
    return _score(wykrycie=find, rozwiazanie=mark, kontynuacja=finish, anulowanie=abort)


def write_skew(text, _ref=''):
    body = _text(text)
    snapshot = _asserts(body, r'snapshot|migawk|obie[^.;\n]{0,45}(?:widz|czyta|odczytuja)|kazda widzi')
    disjoint = _asserts(body, r'(?:inny|rozlaczn\w*|rozn\w*) (?:wiersz|lekarz)|(?:roznych|innych) wiersz|brak konfliktu zapisu')
    fix = _asserts(body, r'\bserializable\b|blok(?:uj|ad)\w*[^.;\n]{0,40}(?:oba|wszystk|wspoln\w*) wiersz|'
                         r'select[^.;\n]{0,45}for update|materializacj\w* niezmiennika')
    return _score(anomalia=snapshot and disjoint, naprawa=fix)


def aggregate_average(text, _ref=''):
    body = _text(text)
    reason = _asserts(body, r'(?:rozn|inn)\w*[^.;\n]{0,30}(?:liczb|liczebnosc|mianowni)|mianowniki[^.;\n]{0,23}sa rozne|'
                            r'te sama wage[^.;\n]{0,25}(?:niezaleznie|mimo)|rown\w* wage[^.;\n]{0,28}pomimo|'
                            r'tak samo[^.;\n]{0,20}niezaleznie od liczby rekord')
    numerator = _asserts(body, r'\bsum\b|suma|sume|sumy|laczna wartosc')
    denominator = _asserts(body, r'\bcount\b|liczb\w* rekord|licznikow|mianowni')
    return _score(wagi=reason, model=numerator and denominator)


def gil_cpu(text, _ref=''):
    body = _text(text)
    cause = _asserts(body, r'\bgil\b|global interpreter lock') and _has(
        body, r'jed\w* wate\w* naraz|naraz wykonyw\w* kod|tylko jeden watek|watki nie wykonuja rownolegle')
    processes = _asserts(body, r'\bmultiprocessing\b|wiel\w* proces|procesy zamiast watk')
    native = _asserts(body, r'(?:zwalnia|uwalnia)\w*[^.;\n]{0,20}(?:gil|blokad)|'
                            r'(?:free-threaded|bez gil)[^.;\n]{0,30}(?:build|kompilac|wersj)|(?:uzyj|uruchom)\w*[^.;\n]{0,25}free-threaded')
    return _score(przyczyna=cause, procesy=processes, bez_blokady=native)


RUBRICS = {
    'olap-v-join-a-gwiazda': (fact_join, 'olap:fanout-and-aggregate-before-join-v1'),
    'py-h-krotka-z-lista-w-srodku': (tuple_references, 'python:tuple-references-and-hashability-v1'),
    'prog-bezpieczenstwo': (application_security, 'web:bind-defenses-to-three-threats-v1'),
    'hurtownia-v-scd2-a-raport': (current_customer_versions, 'olap:versioned-customer-and-current-filter-v1'),
    'pbi-model-gwiazda': (star_model, 'powerbi:star-schema-cardinality-and-filter-direction-v1'),
    'u-top-podzbiory-bez-sasiadow': (subset_count, 'math:declared-subset-count-v1'),
    'linux-procesy': (signals, 'shell:term-versus-kill-and-cleanup-v1'),
    'grpc-rodzaje-wywolan': (grpc_modes, 'grpc:examples-bound-to-four-rpc-modes-v1'),
    'olap-h-drill-through': (drill_through, 'olap:source-rows-and-retrieval-cost-v1'),
    'kod-h-idempotentny-klucz': (idempotent_order, 'http:idempotency-key-and-check-then-act-race-v1'),
    'git-reflog-ratunek': (reflog_recovery, 'git:reflog-recovery-and-object-retention-v1'),
    'postgres-u-kolejnosc-kolumn-w-indeksie': (date_index, 'sql:leading-column-and-date-index-tradeoff-v1'),
    'pbi-v-wydajnosc-mode': (pbi_performance, 'powerbi:model-size-and-three-optimization-levers-v1'),
    'py-u-eq-bez-hash': (equality_hash, 'python:disabled-hash-and-equality-contract-v1'),
    'solid-lsp-isp': (solid_interfaces, 'design:liskov-and-interface-segregation-in-code-v1'),
    'hurtownia-u-konformowanie-wymiarow': (conformed_customer, 'olap:conformed-key-and-dimension-semantics-v1'),
    'olap-kostka-agregacja': (olap_rollup, 'olap:hierarchy-directions-and-sql-rollup-v1'),
    'algorytmika-u-heurystyka-nie-gwarancja': (heuristic_quality, 'algorithms:empirical-quality-and-acceptable-risk-v1'),
    'linux-u-swap-a-oom': (cgroup_oom, 'linux:cgroup-limit-and-oom-diagnostics-v1'),
    'grpc-u-wersjonowanie-api': (grpc_versions, 'grpc:parallel-incompatible-versions-and-migration-v1'),
    'pbi-u-dostep-i-udostepnianie': (pbi_access, 'powerbi:governed-publication-and-sensitive-data-controls-v1'),
    'edge-big-int': (factorial_digits, 'math:declared-factorial-digit-count-v1'),
    'git-u-haki-lokalne': (git_hooks, 'git:local-hook-limits-and-required-checks-v1'),
    'postgres-u-dwa-inserty-i-kolejnosc': (identity_insert, 'sql:identity-rollback-gap-and-insert-lock-v1'),
    'olap-v-windows-vs-groupby': (window_share, 'olap:per-row-share-with-partitioned-sum-v1'),
    'py-v-domyslny-argument-mutowalny': (mutable_default, 'python:definition-time-shared-default-v1'),
    'prog-big-o': (program_complexities, 'algorithms:bind-three-operation-complexities-v1'),
    'hurtownia-h-scd1-vs-scd2': (scd_types, 'olap:bind-scd-types-to-history-and-reporting-v1'),
    'powerbi-v-relacja-nieaktywna': (pbi_filter_direction, 'powerbi:bound-cross-filter-direction-v1'),
    'algorytmika-h-zlozonosc-wewnetrznej-petli': (triangular_loop, 'algorithms:triangular-iteration-count-and-order-v1'),
    'linux-grep-rygory': (grep_context, 'shell:case-sensitive-whole-word-context-fixtures-v1'),
    'grpc-u-backpressure-strumien': (grpc_flow, 'grpc:transport-flow-and-bounded-sender-receiver-v1'),
    'olap-h-dimension-degenerate': (degenerate_dimension, 'olap:degenerate-dimension-name-and-validity-v1'),
    'kod-h-limit-a-strumien': (bounded_stream, 'code:accumulation-and-bounded-incremental-processing-v1'),
    'git-h-obsluga-duzych-plikow': (large_git_files, 'git:historic-blobs-and-separate-storage-remediation-v1'),
    'postgres-h-not-in-z-null': (null_antijoin, 'sql:unknown-and-two-distinct-antijoin-fixes-v1'),
    'pbi-u-dane-w-czasie-rzeczywistym': (pbi_freshness, 'powerbi:freshness-modes-and-tradeoffs-v1'),
    'py-v-kopiowanie-obiektu': (shallow_copy, 'python:shared-inner-references-and-deep-copy-v1'),
    'prog-h-usuwanie-z-listy-w-petli': (list_removal, 'python:list-index-shift-and-odd-filter-v1'),
    'hurtownia-etl-vs-elt': (etl_elt, 'olap:bind-transform-order-to-etl-and-elt-v1'),
    'olap-v-slicing-dicing': (slice_dice, 'olap:one-dimension-versus-subcube-and-where-v1'),
    'algorytmika-v-zachlanne-nie-optymalne': (greedy_or_dp, 'algorithms:greedy-choice-proof-and-dp-subproblems-v1'),
    'linux-v-systemd-zaleznosci': (systemd_database, 'linux:systemd-order-readiness-and-recovery-v1'),
    'grpc-v-streaming-vs-unary': (streaming_cost, 'grpc:streaming-benefit-and-state-cost-v1'),
    'powerbi-u-context-transition': (dax_context, 'powerbi:dax-filter-context-and-context-transition-v1'),
    'kod-u-dwa-zapisy-i-kolejnosc': (lost_update, 'code:stale-full-record-and-two-repair-layers-v1'),
    'git-merge-conflict': (git_merge_conflict, 'git:conflict-detection-stage-continue-abort-v1'),
    'postgres-u-write-skew': (write_skew, 'sql:disjoint-writes-and-serializable-invariant-v1'),
    'olap-u-liczba-a-srednia': (aggregate_average, 'olap:weighted-average-with-additive-components-v1'),
    'py-u-gil-a-watki': (gil_cpu, 'python:gil-cpu-serialization-and-two-remedies-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator), task.prompt), task.evaluator)


def _reject_retraction(evaluator):
    @wraps(evaluator)
    def evaluate(text, reference=''):
        body = fold_diacritics(text or '').casefold()
        if _has(body, r'(?:wycofuje|odwoluje)\s+(?:cala|swoja|te)\s+odpowiedz|wszystko powyzej jest bledne'):
            return 0.0, 'odpowiedź odwołuje całą treść'
        return evaluator(text, reference)

    return evaluate
