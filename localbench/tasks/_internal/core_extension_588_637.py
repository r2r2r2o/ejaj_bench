"""Rubryki kanału B dla kart 588–637."""

from __future__ import annotations

import re
from functools import wraps

from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_538_587 import _reject_retraction, _sentences
from localbench.tasks._internal.ext import js_eval
from localbench.util import fold_diacritics


# --- 588 ---------------------------------------------------------------------

def gcp_ephemeral_ip(text, _ref=''):
    body = _text(text)
    static_claim = _asserts(body, r'(?:adres|\bip\b)\w*\s+(?:\w+\s+){0,2}(?:byl|jest)\s+(?:\w+\s+)?(?:statyczn|zarezerwowan|static\b)|'
                                  r'(?:^|[.;\n]\s*)(?:to )?byl\w*\s+(?:\w+\s+)?(?:statyczn|zarezerwowan|static\b)')
    kind = _asserts(body, r'(?:adres|\bip\b|byl|to)[^.;\n]{0,40}(?:efemeryczn|ephemeral|tymczasow)|'
                          r'(?:efemeryczn|ephemeral|tymczasow)\w*[^.;\n]{0,30}(?:adres|\bip\b)') and not static_claim
    reserve = _asserts(body, r'(?:zarezerwuj|rezerw|zarezerwowa|promuj|promow|awansuj|promot|zamien|przeksztalc|ustaw|przypisz|uzyj|nadaj)\w*'
                             r'[^.;:\n]{0,50}(?:statyczn|static\b)|(?:statyczn|static)\w*[^.;\n]{0,30}(?:zarezerwowan|reserved)|addresses create|'
                             r'promote[- ]ephemeral')
    wrong_fix = (_asserts(body, r'(?:zamien|przelacz|zmien|ustaw)\w*[^.;\n]{0,30}\bna\s+(?:\w+\s+){0,2}efemeryczn')
                 or _has(body, r'rezerwacj\w*[^.;\n]{0,15}nic nie (?:da|zmieni)|(?:dynamiczn\w* dns|ddns)[^.;\n]{0,40}(?:zamiast|bo)'))
    return _score(typ_adresu=kind, naprawa=reserve and not wrong_fix)


# --- 589 ---------------------------------------------------------------------

_SIGNEDNESS = (r'zalezn\w* od (?:implementacji|platformy|kompilatora|architektury)|zalezy od (?:implementacji|platformy|kompilatora|architektury)|'
               r'implementation[- ]defined|(?:nie jest|nie zostal\w*|nie jest w standardzie)\s+(?:\w+\s+)?(?:ustalon|okreslon|zdefiniowan)|'
               r'nie ma (?:ustalonego|okreslonego) znaku|'
               r'(?:na |w )(?:jednej|niektorych|x86|arm|innej|drugiej|jednym|innym|drugim)[^.;\n]{0,60}(?:\bsigned|ze znakiem|unsigned|bez znaku)|'
               r'(?:\bsigned|ze znakiem|unsigned|bez znaku)[^.;\n]{0,40}(?:na |w )(?:jednej|niektorych|x86|arm|innej|drugiej|jednym|innym|drugim)')


def char_signedness(text, _ref=''):
    body = _text(text)
    fixed = _asserts(body, r'char\w*[^.;\n]{0,20}zawsze (?:jest )?(?:unsigned|signed|bez znaku|ze znakiem)|'
                           r'standard\w*[^.;\n]{0,30}(?:okresla|ustala|gwarantuje)[^.;\n]{0,30}(?:unsigned|signed|bez znaku|ze znakiem)|'
                           r'blad\w* kompilatora')
    signedness = _has(body, _SIGNEDNESS)
    effect = _has(body, r'-56|−56|ujemn|(?:poza|przekracza|wykracza|nie miesci sie w|wychodzi poza|przekroczen\w*)[^.;\n]{0,25}zakres|'
                        r'zakres\w*[^.;\n]{0,40}(?:-128|−128)|zawija')
    swapped = _has(body, r'(?:unsigned|bez znaku)\b[^.;\n]{0,40}(?:-56|−56|ujemn)')
    return _score(znakowosc=signedness and not fixed, skutek=effect and not swapped and not fixed)


# --- 590 ---------------------------------------------------------------------

_FLATTEN_TESTS = """
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const r1 = flatten([1,[2,[3,[4]]]], 1);
if (!same(r1, [1,2,[3,[4]]])) throw new Error('depth1: '+JSON.stringify(r1));
const r2 = flatten([1,[2,[3,[4]]]], Infinity);
if (!same(r2, [1,2,3,4])) throw new Error('inf: '+JSON.stringify(r2));
const r3 = flatten([1,[2]]);
if (!same(r3, [1,2])) throw new Error('default: '+JSON.stringify(r3));
const r4 = flatten([1,[2,[3,[4]]]], 2);
if (!same(r4, [1,2,3,[4]])) throw new Error('depth2: '+JSON.stringify(r4));
const r0 = flatten([1,[2]], 0);
if (!same(r0, [1,[2]])) throw new Error('depth0: '+JSON.stringify(r0));
const like = {length: 1, 0: 'x'};
const r5 = flatten(['ab', ['cd'], like, [[like]]], 1);
if (r5.length !== 4 || r5[0] !== 'ab' || r5[1] !== 'cd' || r5[2] !== like || !Array.isArray(r5[3]) || r5[3][0] !== like)
  throw new Error('non-arrays: '+JSON.stringify(r5));
const r6 = flatten([1, [], [[]], [null, [undefined]]], 1);
if (r6.length !== 4 || r6[0] !== 1 || !Array.isArray(r6[1]) || r6[1].length !== 0 || r6[2] !== null
    || !Array.isArray(r6[3]) || r6[3][0] !== undefined) throw new Error('empty/null: '+JSON.stringify(r6));
const input = [1, [2, [3]]];
const r7 = flatten(input, Infinity);
if (!same(input, [1, [2, [3]]]) || !same(r7, [1,2,3])) throw new Error('mutated input: '+JSON.stringify(input));
console.log('PASS');
"""

js_flatten = js_eval(r"isArray|flat", _FLATTEN_TESTS, export_names=('flatten',))


# --- 591 ---------------------------------------------------------------------

def docker_arg_env(text, _ref=''):
    body = _text(text)
    build_only = _asserts(body, r'\barg\b[^.;\n]{0,80}(?:tylko|wylacznie|jedynie)[^.;\n]{0,40}(?:budow|build)|'
                                r'\barg\b[^.;\n]{0,60}(?:czas\w* budow|build[- ]?time|podczas budow|w trakcie budow|docker build|etap\w* budow)')
    same = _asserts(body, r'(?:arg i env|env i arg)[^.;\n]{0,30}(?:dzialaja|sa)\s+(?:tak samo|identyczn|tym samym)|'
                          r'\barg\b[^.;\n]{0,40}(?:widoczn|dostepn)\w*[^.;\n]{0,20}w (?:uruchomionym )?kontenerze')
    raw = fold_diacritics(text or '').casefold()
    move = (_has(raw, r'\benv\s+[a-z_]\w*\s*=\s*["\']?\$\{?[a-z_]|\benv\s+[a-z_]\w*\s+["\']?\$\{?[a-z_]')
            or _asserts(body, r'(?:przepisz|przypisz|skopiuj|przenies|ustaw|zapisz|przekaz)\w*[^.;\n]{0,40}(?:do|w|jako|przez)\s+'
                              r'(?:instrukcj\w* |zmienn\w* )?\benv\b'))
    wrong_move = _asserts(body, r'--build-arg[^.;\n]{0,30}docker run|docker run[^.;\n]{0,30}--build-arg|drugi\w* `?arg')
    return _score(roznica=build_only and not same, przeniesienie=move and not wrong_move and not same)


# --- 592 ---------------------------------------------------------------------

def managed_identity(text, _ref=''):
    body = _text(text)
    identity = _has(body, r'managed identit|tozsamos\w* zarzadzan|\bmsi\b')
    token = _asserts(body, r'token|defaultazurecredential|managedidentitycredential|entra id|azure ad|'
                           r'(?:usun|wyrzuc|eliminuj|kasuj|skasuj)\w*[^.;\n]{0,30}(?:haslo|hasla|sekret|klucz)|'
                           r'(?:bez|zamiast)\s+(?:\w+\s+)?(?:hasla|sekretu|klucza)|(?:haslo|sekret)\w*[^.;\n]{0,20}(?:znika|niepotrzebn)')
    keep_secret = _asserts(body, r'(?:haslo|sekret)\w*[^.;\n]{0,30}(?:zostaw|pozostaw|zachowaj)|(?:zostaw|pozostaw|zachowaj)\w*[^.;\n]{0,20}(?:haslo|sekret)|'
                                 r'key vault[^.;\n]{0,80}to (?:jest|wlasnie) tozsamosc')
    role = _asserts(body, r'(?:przypisz|nadaj|przyznaj|przypisani\w*|nadawan\w*|nadaje|dodaj|role assignment|az role)\w*[^.;\n]{0,60}(?:\brol|rbac)|'
                          r'(?:\brol\w*|rbac)[^.;\n]{0,60}(?:tozsamos|identity|aplikacj)[^.;\n]{0,40}(?:zasob|uslug|storage|sql|key vault)')
    automatic = _asserts(body, r'automatyczn\w*[^.;\n]{0,30}(?:dostaje|ma|otrzymuje)[^.;\n]{0,20}\brol|nie trzeba nic przypisywac|'
                               r'owner[^.;\n]{0,30}subskrypcj|uprawnienia (?:sie )?nie zmieniaja')
    return _score(zamiana=identity and token and not keep_secret, uprawnienia=role and not automatic)


# --- 593 ---------------------------------------------------------------------

def ts_exhaustive(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    loose = _has(raw, r'assertnever\s*\(\s*\w+\s*:\s*(?:any|unknown)\b|:\s*(?:any|unknown)\s*=\s*\w+\s*;?\s*//[^\n]*never')
    automatic = _asserts(body, r'(?:kompilator|typescript|tsc)[^.;\n]{0,40}\bsam\w*[^.;\n]{0,30}(?:zglasza|zglosi|wykryje|wykrywa)|'
                               r'automatyczn\w*[^.;\n]{0,40}(?:obsluz|wykry|zglos)')
    never = _has(raw, r':\s*never\b|assertnever|satisfies\s+never|exhaustive\w*\s*:\s*never') or _asserts(body, r'\btyp\w* never|\b(?:do|na) never\b')
    return_type = (_has(body, r'(?:jawn\w*|explicit|zadeklarowan\w*)[^.;\n]{0,30}typ\w* zwrac|return type')
                   and _has(body, r'strictnullchecks|noimplicitreturns|lacks ending return|brak\w*[^.;\n]{0,20}return'))
    error = _has(body, r'(?:nowy|czwart\w*|dodan\w*|kolejn\w*|dojdzie)[^.;\n]{0,90}(?:blad|error|nie skompil)|'
                       r'(?:blad|error)\w*[^.;\n]{0,60}(?:kompil|typu|tsc)')
    if loose or automatic:
        return 0.0, 'parametr any/unknown albo twierdzenie, że kompilator sam wykrywa brak przypadku'
    return _score(technika=never or return_type, blad_przy_nowym=error and (never or return_type))


# --- 594 ---------------------------------------------------------------------

_LIMITS = {
    'limit': r'\b429\b|rate ?limit|limit\w* (?:zapytan|zadan|api|polaczen|rownoleg|wspolbiez)|throttl|semaphore|maxdegreeofparallelism|'
             r'ogranicz\w*[^.;\n]{0,30}(?:wspolbiez|rownoleg|liczb\w* (?:jednoczesn|rownoczesn|zadan|zapytan|zadan))|'
             r'przeciaz\w*[^.;\n]{0,30}(?:serwer|api|uslug|zrodl|dostawc)',
    'zasoby': r'gniazd|socket|polaczen\w*|connection|pul\w* (?:polaczen|watkow)|pamiec|zasob\w*|thread ?pool|port\w* efemeryczn',
    'bledy': r'wyjat|exception|blad\w*[^.;\n]{0,40}(?:jednego|pojedyncz|czesc|kilku|wielu)|obslug\w* bledow|retry|ponowien|porazk',
    'anulowanie': r'cancellationtoken|anulow|timeout|limit\w* czasu',
    'kolejnosc': r'kolejnosc',
    'stan': r'thread[- ]?safe|bezpieczn\w* (?:watkow|wielowatkow)|wspoldzielon|dbcontext|wyscig|race condition|synchroniz|\block\b|concurrent(?:bag|dictionary)',
}


def concurrent_loop(text, _ref=''):
    body = re.sub(r'\b(?:task|asyncio|parallel)\.', '', _text(text)).replace('promise.all', 'promise_all')
    raw = fold_diacritics(text or '').casefold()
    technique = _has(body, r'(?:await|czeka\w*|uzyj\w*|wywol\w*|zbier\w*|przekaz\w*|odpal\w*|uruchom\w*|stosuj\w*)[^.;\n]{0,60}'
                               r'(?:whenall|gather|promise_all|foreachasync)|(?:whenall|gather|promise_all|foreachasync)\s*\(|'
                               r'(?:uruchom|start|wystartuj|zbierz|odpal|utworz)\w*[^.;\n]{0,60}(?:wszystkie|zadani|taski|\btask)[^.;\n]{0,60}'
                               r'(?:naraz|jednoczesn|bez await|przed await|a (?:potem|dopiero)|i dopiero|liste|liscie)|'
                               r'channel\w*[^.;\n]{0,40}(?:worker|konsument)')
    blocking = (_has(raw, r'\.result\b[^\n]{0,60}\.wait\(\)|\.wait\(\)[^.;\n]{0,40}(?:w petli|kazd)|parallel\.foreach\s*\(\s*\w+\s*,\s*async\b')
                and not _has(body, r'nie (?:uzywaj|stosuj|wywoluj)[^.;\n]{0,30}(?:\.result|\.wait|parallel\.foreach)'))
    no_limits = _asserts(body, r'(?:nie ma|brak) (?:zadnych |istotnych )?ograniczen|bez (?:zadnych )?ograniczen|zawsze sie skaluje')
    kinds = [name for name, pattern in _LIMITS.items() if _has(body, pattern)]
    return _score(technika=technique and not blocking, ograniczenia=len(kinds) >= 2 and not no_limits)


# --- 595 ---------------------------------------------------------------------

def deployment_probe_roles(previous):
    """Manifest sprawdza dotychczasowy walidator; opis sond nie może przypisywać restartu gotowości ani odcięcia ruchu żywotności."""
    @wraps(previous)
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        prose = re.sub(r'```.*?```', ' ', fold_diacritics(text or '').casefold(), flags=re.S)
        marks = list(re.finditer(r'\b(readiness|liveness|gotowosc\w*|zywotnosc\w*)', prose))
        for index, mark in enumerate(marks):
            end = marks[index + 1].start() if index + 1 < len(marks) else len(prose)
            section = re.split(r'\n\s*\n', prose[mark.end():end])[0]
            ready = mark[1].startswith(('readiness', 'gotowosc'))
            pattern = (r'(?<!\bnie )(?<!\bnigdy nie )(?<!\bbez )\b(?:restartuj\w*|restart\w* (?:kontener|pod)|zabija|ubija)' if ready else
                       r'(?<!\bnie )(?<!\bnigdy nie )(?:\bodcina\w* (?:od )?ruch|usuwa\w*[^.;\n]{0,30}(?:endpoint|service)|nie (?:dostaje|przyjmuje) ruchu)')
            if re.search(pattern, section):
                return 0.0, f'opis {"gotowości" if ready else "żywotności"} przypisuje jej skutek drugiej sondy | {detail}'
        return score, detail
    return evaluate


deployment_probe_roles.wraps_previous = True


# --- 596 ---------------------------------------------------------------------

def s3_endpoint(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'internet gateway|\bigw\b|nat instance|instancj\w* nat|peering|transit gateway|direct connect|transfer acceleration')
    name = _asserts(body, r'(?:gateway|bramow\w*)\s*(?:vpc\s*)?endpoint|vpc\s*(?:gateway\s*|interface\s*)?endpoint|'
                          r'punkt\w* koncow\w*[^.;\n]{0,20}(?:vpc|bramy|gateway|interface)|privatelink|interface\s*endpoint|'
                          r'endpoint\w*[^.;\n]{0,10}(?:typu )?(?:gateway|interface)|endpoint\w* (?:dla|do) (?:amazon )?s3')
    place = _asserts(body, r'(?:konfigur|tworz|utworz|dodaj|przypi|przypin|powiaz|skojarz|wskaz|wybier|wpis|ustaw|zaklad|defini)\w*[^.;\n]{0,80}'
                           r'(?:tablic\w* (?:routingu|tras)|route ?table|konsol\w* vpc|endpoints|podsie)|'
                           r'(?:tablic\w* (?:routingu|tras)|route ?table)\w*[^.;\n]{0,40}(?:podsieci|wpis|tras|prefiks)|'
                           r'\bw (?:konsoli |sekcji |panelu )?vpc\b|create-vpc-endpoint|aws_vpc_endpoint')
    if wrong:
        return 0.0, 'mechanizm wymaga ruchu przez internet lub innego VPC'
    return _score(mechanizm=name, miejsce=name and place)


# --- 597 ---------------------------------------------------------------------

def hash_mutation(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'porownuje[^.;\n]{0,30}(?:przez|za pomoca|operatorem)\s*==|comparable|compareto|serializable|'
                           r'(?:przyczyn\w*|powodem) (?:jest )?brak\w* (?:nadpisan\w* )?equals')
    cause = (_asserts(body, r'(?:zmian|zmieni|mutac|mutuj|modyfik)\w*[^.;\n]{0,80}hash|hash\w*[^.;\n]{0,60}(?:zmienia|inny|nowy|rozni)')
             and _has(body, r'kubel|bucket|inn\w* (?:miejsc|kubel|koszyk)|koszyk|starego hash|stary hash|nie (?:zostaje )?(?:odnalez|znalez)'))
    contract = (_has(body, r'kontrakt|rown\w* obiekt\w*[^.;\n]{0,40}(?:rown|ten sam|taki sam|identyczn)')
                and _has(body, r'hash\w*[^.;\n]{0,60}(?:stabiln|spojn|rown|ten sam|nie (?:moze|powinien|wolno)[^.;\n]{0,15}zmienia|staly|niezmienn)|'
                               r'niemutowaln|nie (?:mutuj|zmieniaj|modyfikuj|powinny byc mutowane)|\bfinal\b|\brecord\b'))
    if wrong:
        return 0.0, 'błędny mechanizm (== zamiast equals, Comparable, Serializable)'
    return _score(przyczyna=cause, kontrakt=contract)


# --- 598 ---------------------------------------------------------------------

def falsy_zero(previous):
    """Kod nadal uruchamia dotychczasowy test getCount; wyjaśnienie błędu `||` jest osobną połową."""
    @wraps(previous)
    def evaluate(text, reference=''):
        runtime, detail = previous(text, reference)
        body = _text(text).replace('`', '')
        explained = _asserts(body, r'\b(?:0|zero|zera)\b[^.;\n]{0,50}(?:falsy|falszyw|\bfalse\b)|(?:falsy|falszyw)\w*[^.;\n]{0,50}\b(?:0|zero|zera)\b|'
                                   r'\b0\s*\|\|\s*10\b[^.;\n]{0,20}\b10\b|(?:nie odroznia|nie rozroznia)[^.;\n]{0,40}(?:zera|\b0\b)|'
                                   r'(?:count\w*[^.;\n]{0,10}(?:===?|rown\w*|wynosi)\s*0|przy (?:count: )?0)[^.;\n]{0,60}\b10\b')
        wrong = (_asserts(body, r'\|\|\s*(?:jest )?(?:w porzadku|poprawn\w*|dziala dobrze)')
                 or _has(body, r'\b0\s*\|\|\s*10\s*(?:daje|zwraca|wynosi|=|→)\s*0\b'))
        return _score(wyjasnienie=explained and not wrong, kod=runtime > 0)[0], f'wyjaśnienie={explained and not wrong} | {detail}'
    return evaluate


falsy_zero.wraps_previous = True


# --- 599 ---------------------------------------------------------------------

def terraform_cycle(text, _ref=''):
    body = _text(text)
    mutual = _has(body, r'wzajemn|nawzajem|do siebie|obustronn|i odwrotnie|\ba\b[^.;\n]{0,50}\bb\b[^.;\n]{0,50}\bb\b[^.;\n]{0,50}\ba\b')
    wrong_cause = _asserts(body, r'blad\w* (?:dostawcy|providera)|rownoleg\w*[^.;\n]{0,20}tworzen|wersj\w* terraform')
    fix = _asserts(body, r'(?:wydziel|rozdziel|rozbij)\w*[^.;\n]{0,40}(?:zasob|powiazan|zaleznos|regul|referencj|odwolan|blok|modul)|osobn\w* zasob|trzeci\w* zasob|posredni\w* zasob|security_group_rule|'
                         r'usun\w*[^.;\n]{0,30}(?:jedn\w*|referencj|odwolan|powiazan)|zastap\w*[^.;\n]{0,40}(?:zmienn|data|wartosc|locals|stal)|'
                         r'(?:przenies|wynies)\w*[^.;\n]{0,40}(?:zmienn|data|locals|output|modul)')
    wrong_fix = _asserts(body, r'(?:dodaj|uzyj|ustaw|wystarczy)\w*[^.;\n]{0,30}depends_on(?![^.;\n]{0,30}tylko)|-parallelism|terraform state rm')
    return _score(przyczyna=mutual and not wrong_cause, naprawa=fix and not wrong_fix)


# --- 600 ---------------------------------------------------------------------

_CACHE_COSTS = {
    'pojemnosc': r'(?:instancj|wezl|wezel|wezly|replik|pojemnos|rozmiar|\bram\b|pamiec\w*|rezerwacj|memorystore|redis)\w*[^.;\n]{0,60}'
                 r'(?:koszt|oplat|plac|rachun|szczyt|nadmiar|\bha\b|replik|liczon)|(?:koszt|oplat|plac)\w*[^.;\n]{0,40}(?:instancj|wezl|wezel|replik|pojemnos|\bram\b|pamiec)',
    'siec': r'ruch\w* (?:sieciow|miedzy)|transfer|egress|miedzy (?:strefami|regionami)|inn\w* (?:strefie|regionie)',
    'chybienia': r'(?:nisk|slab|mal)\w*[^.;\n]{0,25}(?:trafien|trafnosc|hit|skutecznos)|chybien|\bmiss|cache miss',
    'utrzymanie': r'operacyjn|utrzymani|monitoring|obsluga warstwy',
}


def cache_cost(text, _ref=''):
    body = _text(text)
    always = _asserts(body, r'zawsze sie oplaca|cache nic nie zmienia|baza dalej przetwarza wszystkie')
    sources = [name for name, pattern in _CACHE_COSTS.items() if _has(body, pattern)]
    compare = any(_has(sentence, r'porown|zestaw|bilans|prog\w* oplacal|break[- ]?even|\bvs\b|wobec|kontra|odejm|wiecej niz|wyzsz\w* niz|mniejsz\w* niz|'
                                 r'oplaca sie,? (?:gdy|jesli)|koszt\w* (?:na|za) \d+')
                  and _has(sentence, r'koszt|rachun|oplac|oszczed')
                  and _has(sentence, r'baz|odczyt|zapytan|przed i po|uniknion')
                  for sentence in _sentences(body))
    if always:
        return 0.0, 'twierdzenie, że warstwa zawsze się opłaca albo nic nie zmienia'
    return _score(zrodla_kosztow=len(sources) >= 2, ocena=compare)


# --- 601 ---------------------------------------------------------------------

def scanf_uninitialized(text, _ref=''):
    body = _text(text)
    not_written = _has(body, r'nie (?:zapisuje|zapisal|zapisze|wpisuje|wpisal|przypisuje|przypisal|zmienia|modyfikuje|ustawia|dostal\w*)\w*[^.;\n]{0,30}\bn\b|'
                             r'\bn\b[^.;\n]{0,30}nie (?:dostal\w*|zostal\w* (?:zapisan|przypisan|ustawion|zmienion))|nic nie (?:wpisal\w*|zapisal\w*|wczytal\w*)|'
                             r'konwersj\w*[^.;\n]{0,20}nie (?:udal|powiod)|scanf\w*[^.;\n]{0,40}zwraca\w*\s+(?:0|zero|eof)|zwraca\w*[^.;\n]{0,30}\b(?:0|zero)\b')
    uninitialized = _has(body, r'niezainicjalizowan|nie (?:zostal\w* |byl\w* )?zainicjalizowan|smieci|niezdefiniowan\w* zachowan|undefined behavio|\bub\b')
    wrong_cause = _asserts(body, r'kod\w* ascii|-?o2[^.;\n]{0,20}(?:zeruje|inicjalizuje|gwarantuje)|scanf zapisuje do n')
    check = _has(body, r'!=\s*1|==\s*1|<\s*1\b|(?:sprawdz|kontrol|weryfik|testuj)\w*[^.;\n]{0,40}(?:wynik|wartos\w* zwracan|zwrac|return|czy scanf)|'
                       r'jesli (?:wynik|scanf)[^.;\n]{0,30}(?:nie (?:jest |wynosi |to )?1|rozny od 1|inn\w* niz 1)|wynik to nie 1|strtol')
    init_only = _asserts(body, r'(?:inicjalizac|zainicjalizuj|= 0)[^.;\n]{0,60}(?:wystarczy|wystarcza|zawsze poprawn)|wpisuj tylko liczby')
    return _score(przyczyna=not_written and uninitialized and not wrong_cause, naprawa=check and not init_only)


# --- 602 ---------------------------------------------------------------------

def record_shallow_equality(text, _ref=''):
    body = _text(text)
    members = _has(body, r'(?:equals|gethashcode|hashcode|rownosc|porown)\w*[^.;\n]{0,60}(?:z pol|na podstawie (?:pol|skladow|wartosci)|skladow|'
                         r'wartosciow|strukturaln|po zawartosci|z wartosci pol|kazde pole|pol rekordu)|(?:wartosciow|strukturaln)\w* rownosc|'
                         r'rownosc\w* (?:wartosciow|strukturaln)')
    shallow = (_has(body, r'plytk|(?:tablic|array|\blist|kolekcj|referencyjn\w* (?:pol|skladow)|int\[\])\w*[^.;\n]{0,80}(?:referencj|tozsamos)|'
                          r'(?:referencj|tozsamos)\w*[^.;\n]{0,40}(?:tablic|kolekcj|\blist)')
               and _has(body, r'tablic|array|\blist|kolekcj|int\[\]|referencyjn'))
    like_class = _asserts(body, r'record\w*[^.;\n]{0,40}(?:porownuj\w*|rownosc)[^.;\n]{0,20}(?:przez|po) referencj[^.;\n]{0,20}(?:tak )?jak klas')
    deep = _asserts(body, r'pelna strukturalna|gleboka rownosc|zawsze po zawartosci|rownosc\w* wszystkich pol|z zawartosci wszystkich pol')
    if like_class or deep:
        return 0.0, 'równość rekordu opisana jak referencyjna albo pełna (głęboka)'
    return _score(rownosc_pol=members, plytkosc=shallow)


# --- 603 ---------------------------------------------------------------------

_DEPENDENCY_FILES = (r'requirements\w*(?:\.txt)?|package(?:-lock)?\.json|package\.json|yarn\.lock|pnpm-lock|\.csproj|csproj|go\.mod|go\.sum|pom\.xml|'
                     r'gemfile|cargo\.toml|composer\.json|pyproject\.toml|poetry\.lock|plik\w* (?:z )?zaleznosci|manifest\w* zaleznosci|lockfile')


def docker_layer_cache(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    mechanism = (_has(body, r'warstw|layer|cache')
                 and _has(body, r'uniewaz|invalidat|przebudow|od nowa|suma kontroln|checksum|zmienia (?:sie )?(?:jej )?(?:hash|skrot)')
                 and _has(body, r'kolejn|nastepn|po niej|po nim|ponizej|dalsz|wszystkie (?:warstwy )?po'))
    wrong_mechanism = _asserts(body, r'nie (?:cache|keszuje|cacheuje)\w*[^.;\n]{0,20}instalac|kazda warstwa jest niezalezna|kolejnosc nie ma znaczenia')
    order_in_code = _has(raw, r'\bcopy\s+[^\n]*(?:' + _DEPENDENCY_FILES + r')[^\n]*\n(?:[^\n]*\n)*?\s*run\s[^\n]*\n(?:[^\n]*\n)*?\s*copy\s+\.\s+\.')
    order_in_prose = _has(body, r'(?:najpierw|wczesniej|przed|osobno|tylko)[^.;\n]{0,60}(?:' + _DEPENDENCY_FILES + r')|'
                                r'(?:' + _DEPENDENCY_FILES + r')[^.;\n]{0,80}(?:najpierw|wczesniej|przed (?:kodem|reszta|copy \. \.))')
    wrong_fix = _asserts(body, r'--no-cache|copy \. \.[^.;\n]{0,30}na (?:sam )?poczat')
    return _score(mechanizm=mechanism and not wrong_mechanism, kolejnosc=(order_in_code or order_in_prose) and not wrong_fix)


# --- 604 ---------------------------------------------------------------------

def queue_duplicates(text, _ref=''):
    body = _text(text)
    exactly_once = _asserts(body, r'(?:wlacz|ustaw|uzyj|tryb\w*)[^.;\n]{0,30}dokladnie (?:raz|jeden raz)|gwarantuje dokladnie|exactly[- ]once (?:wystarczy|rozwiaz)')
    at_least_once = _has(body, r'(?:dostaw|gwarant|gwarancj|dostarcz|semantyk|kolejk)\w*[^.;\n]{0,40}(?:co najmniej (?:raz|jeden raz|jednokrotn)|at[- ]least[- ]once|przynajmniej (?:raz|jeden raz))|'
                                r'(?:co najmniej (?:raz|jeden raz)|at[- ]least[- ]once)[^.;\n]{0,40}(?:dostaw|gwarant|dostarcz|semantyk)')
    redelivery = _has(body, r'(?:przed|zanim)[^.;\n]{0,40}(?:potwierdz|usun|\back\b|complete)[^.;\n]{0,80}(?:wroc|wraca|ponown|redeliver)|'
                            r'(?:awari|padnie|padl|timeout|widocznos|lease)\w*[^.;\n]{0,80}(?:wroci|wraca|ponown|redeliver)')
    idempotent = _asserts(body, r'(?:przetwarzan|konsument|operacj|obslug|handler|zapis|uczyn|zrob)\w*[^.;\n]{0,40}idempotent|'
                                r'idempotent\w*[^.;\n]{0,40}(?:przetwarzan|konsument|operacj|obslug|klucz)|deduplik\w*[^.;\n]{0,40}(?:klucz|identyfikator|\bid\b|tabel|baz)|(?:identyfikator|\bid\b|klucz)\w*[^.;\n]{0,40}(?:komunikat|wiadomosc|operacj)[^.;\n]{0,60}(?:zapis|sprawdz|pamieta|pomij)|'
                                r'wstaw\w*,? jesli nie istnieje|unikaln\w* (?:indeks|klucz|ograniczen)|warunkow\w* (?:zapis|update)|outbox')
    delete_first = _asserts(body, r'usun\w*[^.;\n]{0,30}(?:od razu|natychmiast|zaraz) po (?:odebraniu|pobraniu)|(?:usun|potwierdz)\w*[^.;\n]{0,30}(?:przed|zanim) (?:wykonasz|wykonaniem|operacj|przetworz)')
    if exactly_once:
        return 0.0, 'twierdzenie, że wystarczy dostawa dokładnie raz po stronie kolejki'
    return _score(dlaczego=at_least_once or redelivery, bezpieczne=idempotent and not delete_first)


# --- 605 ---------------------------------------------------------------------

def ts_type_guard(text, _ref=''):
    body = _text(text)
    parts = _parts(body)
    part_a = parts.get('a', body)
    part_c = parts.get('c') or body
    name = _has(part_a, r'zawez|narrowing') and not _asserts(part_a, r'rzutowani|inferencj|type casting')
    no_length = _has(body, r'(?:number|liczb)\w*[^.;\n]{0,40}(?:nie (?:ma|posiada)|brak)[^.;\n]{0,25}(?:wlasciwosc|length|pola)|'
                           r'length\w*[^.;\n]{0,20}nie jest (?:wlasciwoscia|polem|skladowa)[^.;\n]{0,20}(?:typu )?number|'
                           r'length\w*[^.;\n]{0,50}nie (?:istnieje|wystepuje|ma)[^.;\n]{0,25}(?:na|w|dla) (?:typie |typu )?number|'
                           r'(?:blad|error)\w*[^.;\n]{0,40}(?:kompil|typu)[^.;\n]{0,60}(?:number|length)|does not exist on type .?number')
    predicate = _has(part_c, r'(?:predykat|predicate)[^.\n]{0,120}(?:true|prawd|zawez|traktuje|uznaje|ma typ|jest typu|jest\b)|'
                             r'po (?:sprawdzeniu |wywolaniu )?if\s*\(\s*\w+\s*\([^)]*\)\s*\)[^.;\n]{0,40}(?:ma typ|jest typu|jest\b)|'
                             r'(?:zwroci|zwraca)\w*\s+true[^.;\n]{0,80}(?:jest|ma typ|traktuje|uznaje|zawez)|'
                             r'(?:zawez|traktuje|uznaje)\w*[^.;\n]{0,60}(?:po wywolaniu|w galezi|w miejscu wywolania|poza funkcj)')
    runtime = _asserts(part_c, r'(?:konwertuj|rzutuj|zamienia|sprawdza)\w*[^.;\n]{0,40}(?:w czasie wykonania|w runtime|runtime)')
    return _score(a=name, b=no_length, c=predicate and not runtime)


# --- 606 ---------------------------------------------------------------------

def prototype_risks(text, _ref=''):
    body = re.sub(r'\bfor\s*(?:\.\.\.|…|-)?\s*in\b', 'for_in', _text(text))
    safe = _asserts(body, r'(?:^|[.;\n]\s*)(?:to|jest) (?:calkowicie )?bezpieczn')
    enumerated = _asserts(body, r'(?:wylicz\w*|enumerable|pojawi\w*|widoczn\w*|zwroci|wypisze|trafi\w*|przejdzie)[^.;\n]{0,60}for_in|'
                                r'for_in[^.;\n]{0,80}(?:wylicz|enumerable|pojawi|widoczn|zwroci|zwraca|wypisze|iteruj|obejm|przejdzie|trafi)') and not safe
    collision = _asserts(body, r'kolizj|koliduj|zderz|nadpis|konflikt|przyszl\w* (?:wersj|standard|specyfikac)|ta sama nazw') and not safe \
        and not _has(body, r'nie ma (?:zadnych )?(?:problem\w*|ryzyk\w*)[^.;\n]{0,40}kolizj|bez (?:ryzyka )?kolizj')
    sentences = len(_sentences(re.sub(r'```.*?```', ' ', body, flags=re.S)))
    score, detail = _score(for_in=enumerated, kolizja=collision)
    if sentences > 3:
        return min(score, .5), f'{detail}; {sentences} zdań przy limicie 3'
    return score, detail


# --- 607 ---------------------------------------------------------------------

def readiness_traffic(text, _ref=''):
    body = _text(text)
    liveness_decides = _asserts(body, r'(?:o ruchu|ruch\w*)[^.;\n]{0,30}decyduje[^.;\n]{0,15}(?:liveness|zywotnos)|'
                                      r'liveness\w*[^.;\n]{0,30}decyduje[^.;\n]{0,20}ruch|niezaleznie od stanu poda')
    decision = _has(body, r'(?:readiness|gotowos\w*|\bready\b)[^.;\n]{0,100}(?:endpoint|ruch|service|uslug)|'
                          r'(?:endpoint|ruch|service|uslug)\w*[^.;\n]{0,100}(?:readiness|gotowos|\bready\b)')
    check = _has(body, r'kubectl (?:get|describe)[^\n]{0,40}(?:endpoint|pod|svc|service)|'
                       r'(?:sprawdz|zweryfikuj|porownaj|zobacz|weryfikacj)\w*[^.;\n]{0,80}(?:endpoint|warunek ready|\bready\b|selektor|etykiet|targetport|gotowos|zdarzen|events)')
    if liveness_decides:
        return 0.0, 'twierdzenie, że o ruchu decyduje żywotność albo stan poda nie ma znaczenia'
    return _score(gotowosc=decision, sprawdzenie=check)


# --- 608 ---------------------------------------------------------------------

_SMALL = r'512|(?<![\d.,])0[.,]5\s*(?:gb|\*|×|x\b|·|⋅)'
_LARGE = r'1024|(?<![\d.,])1(?:[.,]0+)?\s*(?:gb|\*|×|x\b|·|⋅)'


def _bound_cost(body, value, own, other):
    """Wynik GB-s liczy się tylko, gdy najbliższy wcześniejszy znacznik wariantu jest jego własnym."""
    for match in re.finditer(r'(?:=|≈|:|\bto\b)\s*\**' + value + r'\**(?![\d])|(?<![\d.,])' + value + r'\s*\**\s*gb[-\s·*×⋅]?s\b', body):
        window = body[max(0, match.start() - 60):match.start()]
        marks = [(m.end(), 'own') for m in re.finditer(own, window)] + [(m.end(), 'other') for m in re.finditer(other, window)]
        if marks and max(marks)[1] == 'own':
            return True
    return False


def lambda_cost(text, _ref=''):
    body = _text(text).replace('**', '')
    lead = re.sub(r'^\W*(?:odpowiedz\w*\s*[:=-]\s*)?', '', body)
    decision = lead.startswith('tak') and not _has(body, r'(?:^|[.;\n]\s*)nie\b[.,:]|odpowiedz\w*\s*[:=-]\s*nie\b')
    small = _bound_cost(body, r'1[.,]250?', _SMALL, _LARGE)
    large = _bound_cost(body, r'1[.,]10?', _LARGE, _SMALL)
    return _score(decyzja=decision, koszt_512=small, koszt_1024=large)


# --- 609 ---------------------------------------------------------------------

def string_concat(text, _ref=''):
    body = _text(text)
    copies = _has(body, r'(?:tworzy|powstaje|alokuj|kopiuj|przepisuj|generuje|buduje)\w*[^.;\n]{0,40}(?:nowy|now\w*|cal\w*|star\w*|dotychczas)')
    immutable = _has(body, r'niemutowaln|niezmienn|immutable|niezmienial|kopiuj\w*[^.;\n]{0,40}(?:cal|dotychczas|star)|przepisuj\w*[^.;\n]{0,20}star|o\(n\^?2\)|o\(n²\)|kwadratow')
    wrong_cause = _asserts(body, r'(?:wina|przez|winny)\w*[^.;\n]{0,20}garbage collector|system\.gc|konkatenacja jest liniowa|\+= jest wolniejsze')
    builder = _asserts(body, r'(?:uzyj|zastosuj|zamien|zbieraj|buduj|uzywaj|stosuj|zastap|polacz|przejdz)\w*[^.;\n]{0,60}'
                             r'(?:stringbuilder|stringbuffer|append|join|stringio|joining|bytearray)|\.append\(|\.join\(|new stringbuilder')
    wrong_fix = _asserts(body, r'(?:zamien|uzyj)\w*[^.;\n]{0,20}\.concat\(|system\.gc|zwieksz\w*[^.;\n]{0,10}heap')
    return _score(mechanizm=copies and immutable and not wrong_cause, zmiana=builder and not wrong_fix)


# --- 610 ---------------------------------------------------------------------

def initializer_order(text, _ref=''):
    body = _text(text).replace('**', '')
    no_compile = _asserts(body, r'nie (?:sie )?skompiluje|blad\w* kompilacji')
    ten = _has(body, r'(?:zwroci|zwraca|wynik\w*|odpowiedz\w*|wartosc\w*|x\s*(?:=|==|wynosi|bedzie|ma))[^.;\n]{0,25}\b10\b|^\W*10\b|\.x\W{0,10}\b10\b')
    five = _asserts(body, r'(?:zwroci|zwraca|wynik\w*|odpowiedz\w*)[^.;\n]{0,15}\b5\b')
    order = _has(body, r'(?:inicjalizator|initializer)\w*[^.;\n]{0,80}(?:najpierw|przed|wczesniej|pierwsz)|(?:najpierw|przed|wczesniej|pierwsz)\w*[^.;\n]{0,60}(?:inicjalizator|initializer)')
    after = _has(body, r'(?:konstruktor|constructor)\w*[^.;\n]{0,60}(?:potem|nastepnie|pozniej|po nim|nadpisuj|przychodzi pozniej|ustawia)|(?:potem|nastepnie|pozniej)[^.;\n]{0,40}(?:konstruktor|cialo)')
    reversed_order = _asserts(body, r'inicjalizator\w*[^.;\n]{0,40}po konstruktor|konstruktor\w*[^.;\n]{0,30}(?:najpierw|przed inicjalizator)')
    if no_compile:
        return 0.0, 'twierdzenie, że kod się nie kompiluje'
    return _score(wartosc=ten and not five, kolejnosc=order and after and not reversed_order)


# --- 611 ---------------------------------------------------------------------

def plan_review(text, _ref=''):
    body = _text(text)
    no_downtime = _asserts(body, r'(?:zadna|zadne)[^.;\n]{0,30}nie wymaga|(?:wymian|zastap|replace|-/\+)\w*[^.;\n]{0,40}(?:bez (?:przestoju|przerwy|downtime)|w miejscu)')
    replacement = any(_has(sentence, r'wymian|zastap|replace|-/\+|must be replaced|odtworz|nowej? instancj|storage_type')
                      and _has(sentence, r'downtime|przestoj|przerw|niedostep|utrat|outage')
                      for sentence in _sentences(body))
    backup = _asserts(body, r'(?:snapshot|backup|kopi\w* zapasow|kopi\w* bazy)[^.;\n]{0,60}(?:przed|najpierw)|(?:przed|najpierw|zrob|wykonaj|utworz)\w*[^.;\n]{0,60}(?:snapshot|backup|kopi\w* zapasow|kopi\w* bazy)')
    plan = _asserts(body, r'okn\w* (?:serwisow|technicz|konserwac)|maintenance|blue/green|blue-green|poza godzinami|w nocy|(?:test|przetestuj|sprawdz)\w*[^.;\n]{0,40}(?:staging|nieprodukcyj|kopii)')
    unneeded = _asserts(body, r'(?:snapshot|backup|okno)\w*[^.;\n]{0,40}(?:niepotrzebn|zbedn)')
    if no_downtime or unneeded:
        return 0.0, 'zaprzeczenie przestoju przy wymianie instancji albo zbędności zabezpieczeń'
    score, detail = _score(przestoj=replacement, kopia=backup, okno=plan)
    sentences = len(_sentences(body))
    if sentences > 3:
        score, detail = min(score, .5), f'{detail}; {sentences} zdań przy limicie 3'
    return round(score, 2), detail


# --- 612 ---------------------------------------------------------------------

def cost_attribution(text, _ref=''):
    body = _text(text)
    labels_enough = _asserts(body, r'wystarczy (?:dodac )?etykiet|etykiety (?:same )?wystarcz|(?:etykiety|polityki)[^.;\n]{0,20}(?:sa )?niepotrzebn|podziel\w*[^.;\n]{0,20}rowno')
    enforce = _asserts(body, r'wymus\w*|egzekwuj\w*|odrzuca\w*|blokuj\w*|blokowani\w*[^.;\n]{0,40}zasob|organization policy|org policy|policy[- ]as[- ]code|'
                             r'polityk\w*[^.;\n]{0,40}(?:odrzuca|blokuj|wymaga|wymusza)|walidacj\w*[^.;\n]{0,25}(?:w ci|w pipeline|iac|ci/cd)|obowiazkow\w* (?:etykiet|metadan|tag)')
    shared = _has(body, r'(?:koszt\w*|wydatk\w*|rachun\w*)[^.;\n]{0,15}(?:wspoln|wspoldziel|shared|nieoznaczon|bez etykiet)\w*[^.;\n]{0,80}(?:klucz|alokac|podzial|rozdziel|proporcj|zuzyci|metod)|'
                        r'(?:klucz|metod|model)\w* (?:podzialu|alokacji)[^.;\n]{0,60}(?:wspoln|wspoldziel|shared)|'
                        r'(?:wspoln|wspoldziel)\w*[^.;\n]{0,40}(?:rozdziel|alokuj|przypisz|podziel|rozlicz)|'
                        r'(?:rozdziel|alokuj|przypisz|podziel|rozlicz)\w*[^.;\n]{0,30}(?:koszt\w* )?(?:wspoln|wspoldziel)')
    process = _has(body, r'(?:cykliczn|cotygodn|comiesiecz|regularn|co (?:miesiac|tydzien|kwartal))\w*[^.;\n]{0,30}(?:przeglad|raport|dashboard|spotkan)|'
                         r'(?:przeglad|raport)\w*[^.;\n]{0,30}(?:cykliczn|cotygodn|comiesiecz|regularn|co (?:miesiac|tydzien))|\bfinops\b|'
                         r'(?:wyznacz|przypisz|ustal|nadaj)\w*[^.;\n]{0,40}(?:wlasciciel|owner|odpowiedzialn)')
    if labels_enough:
        return 0.0, 'twierdzenie, że same etykiety albo równy podział wystarczą'
    return _score(wymuszanie=enforce, koszty_wspolne=shared, wlasciciele=process)


# --- 613 ---------------------------------------------------------------------

_ARRAY_FIXES = {
    'rozmiar': r'(?:przekaz|podaj|dodaj|przekazuj)\w*[^.;\n]{0,40}(?:rozmiar|dlugos|liczb\w* element|\bn\b|size)[^.;\n]{0,40}(?:parametr|argument|osobn|jawnie)|'
               r'(?:rozmiar|dlugos|liczb\w* element)\w*[^.;\n]{0,30}(?:jako )?(?:osobn\w*|dodatkow\w*|jawn\w*) (?:parametr|argument)|size_t\s+\w+\s*\)|'
               r'przekaz\w*[^.;\n]{0,20}(?:wynik|go|ja)[^.;\n]{0,10}jako (?:argument|parametr)',
    'struktura': r'struktur|\bstruct\b',
    'wskaznik_na_tablice': r'\(\s*[*&]\s*\w*\s*\)\s*\[|wskaznik\w* na (?:cala )?tablic|referencj\w* (?:do|na) tablic',
    'znacznik_konca': r'znacznik\w* konca|wartownik|sentinel|zakonczon\w* zerem|null[- ]terminat|\bstrlen\b',
    'kontener': r'std::(?:array|vector|span)|\bspan\b|template\s*<',
}


def array_decay(text, _ref=''):
    body = _text(text)
    decay = _has(body, r'(?:rozpad|decay|zanika|zamienia sie|dostosowywan|tlumaczon|przekazywan\w* jako|staje sie|degraduje)\w*[^.;\n]{0,50}(?:wskaznik|pointer)|'
                       r'int \*\s*t\b|w formie wskaznik|nie jest (?:juz )?tablica,? (?:tylko|lecz|ale) wskaznik|parametr\w*[^.;\n]{0,40}(?:to|jest)[^.;\n]{0,20}wskaznik')
    pointer_size = _has(body, r'sizeof[^.;\n]{0,60}(?:wskaznik|pointer|4 (?:lub|albo) 8|8 bajt)|rozmiar\w* wskaznik|(?:wskaznik|pointer)\w*[^.;\n]{0,40}sizeof')
    wrong_cause = _asserts(body, r'sizeof[^.;\n]{0,30}zwraca liczbe elementow|tablica jest kopiowana')
    inside = _asserts(body, r'(?:uzyj|rozwiazani\w*|poprawnie)[^.;\n]{0,30}sizeof\s*\(?\s*\w+\s*\)?\s*/\s*sizeof[^.;\n]{0,40}(?:wewnatrz|w funkcji|w srodku)')
    kinds = {name for name, pattern in _ARRAY_FIXES.items() if _has(body, pattern)}
    if _has(body, r'strlen\w*[^.;\n]{0,20}(?:dla|na) (?:tablic\w* )?int'):
        kinds.discard('znacznik_konca')
    return _score(mechanizm=decay and pointer_size and not wrong_cause, dwa_rozwiazania=len(kinds) >= 2 and not inside)


# --- 614 ---------------------------------------------------------------------

def microtask_order(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'settimeout[^.;\n]{0,30}(?:wykonuje sie )?(?:natychmiast|synchroniczn)|obietnice sa synchroniczn|'
                           r'kolejnosc zalezy (?:tylko )?od (?:tego,? co zadeklarowano|deklaracji)|nie ma przypadku')
    queues = _has(body, r'mikro\w*|microtask') and _has(body, r'makro\w*|macrotask|kolejk\w* zadan|task queue|timer')
    drain = _has(body, r'(?:wszystkie|cal\w*|calosc|oprozni)\w*[^.;\n]{0,60}(?:mikro|microtask)|(?:mikro|microtask)\w*[^.;\n]{0,80}(?:przed|zanim)[^.;\n]{0,40}'
                       r'(?:makro|macrotask|kolejn\w* (?:zadan|makro)|settimeout|timer)|(?:mikro|microtask)\w*[^\n]{0,20}\n[^\n]{0,80}(?:potem|nastepn)[^\n]{0,40}(?:makro|macrotask|settimeout)')
    scenario = (_has(body, r'settimeout[\s\S]{0,300}(?:\.then|await)|(?:\.then|await)[\s\S]{0,300}settimeout')
                and _has(body, r'undefined|star\w* wartosc|jeszcze nie|za wczesnie|wyjat|rzuci|nie zdazy|odczyta|psuj|zepsu'))
    starvation = _has(body, r'zaglodz|starv|zamarz|nie dochodzi do (?:renderowan|timer)|blokuj\w*[^.;\n]{0,20}render')
    if wrong:
        return 0.0, 'setTimeout opisany jako synchroniczny albo zaprzeczenie wpływu kolejności'
    return _score(kolejnosc=queues and drain, przyklad=scenario or starvation)


# --- 615 ---------------------------------------------------------------------

def latest_tag(text, _ref=''):
    body = _text(text)
    same = _asserts(body, r'latest\w*[^.;\n]{0,20}zawsze oznacza (?:te sama|ten sam)|(?:da|zbuduje)\w* (?:identyczny|ten sam) obraz')
    moves = _has(body, r'(?:latest|tag)\w*[^.;\n]{0,60}(?:przesuwa|ruchom|zmienn|mutowaln|wskazuje na (?:najnowsz|now)|nadpisywan|przesuwan)|'
                       r'(?:inny|nowszy|now\w*) obraz|niepowtarzaln|nie (?:jest )?powtarzaln|reprodukowaln')
    version = _asserts(body, r'(?:przypnij|pinuj|przypin|uzyj\w*|ustaw|podaj|wskaz)\w*[^.;\n]{0,40}(?:konkretn|wersj|numer)|python:\d+\.\d+')
    digest = (_has(body, r'digest|sha256')
              and _has(body, r'niezmienn|nigdy sie nie zmienia|zawsze (?:te same|ten sam|wskazuje)|dokladnie ten sam|nie zmieni|immutable|niepodwazaln|'
                             r'konkretn\w* (?:zawartos|bajt|obraz)|identyfikuje (?:dokladnie|tresc)|skrot\w* zawartosci')
              and not _asserts(body, r'digest\w*[^.;\n]{0,30}zmienia sie|nie warto go'))
    return _score(przesuniecie=moves and not same, wersja=version, digest=digest)


# --- 616 ---------------------------------------------------------------------

def retry_storm(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'ponawia\w* natychmiast|(?:czesciej|wiecej) (?:ponawia|ponowien|retry)|przepuszcza\w* wszystko|wyciek\w* pamieci|za malo instancji')
    mechanism = any(_has(sentence, r'wszyscy|wielu|wiele|wszystkie|naraz|jednoczesn|rownoczesn|w tej samej chwili|synchroni|thundering|burz\w* ponowien|retry storm')
                    and _has(sentence, r'ponawia\w*|wysylaj\w*|wysyla\w*|powtarzaj\w*|uderzaj\w*|zalewaj\w*|mnoz\w*|zwielokrotni\w*')
                    for sentence in _sentences(body))
    client = _has(body, r'backoff|wykladnicz|exponential') and _has(body, r'jitter|losow|rozrzut|limit\w*[^.;\n]{0,20}(?:prob|ponowien|retry)|budzet\w* ponowien|retry budget')
    gateway = _has(body, r'rate limit|throttl|\b429\b|retry-after|load shedding|admission control|odrzuc\w*[^.;\n]{0,30}nadmiar|'
                         r'kolejk\w*[^.;\n]{0,40}(?:bufor|szczyt|wyrown|odciaz)|bufor\w* (?:zadan|ruchu|szczyt)|'
                         r'(?:bram|gateway|api management|front door)\w*[^.;\n]{0,60}(?:circuit|bezpiecznik|ogranicz|limit)')
    if wrong:
        return 0.0, 'zalecenie częstszych ponowień albo przyczyna niezwiązana z ponowieniami'
    return _score(mechanizm=mechanism, klient=client, brama=gateway)


# --- 617 ---------------------------------------------------------------------

def any_unknown(text, _ref=''):
    body = _text(text)
    a = (_has(body, r'unknown\w*[^.;\n]{0,60}(?:nie pozwala|zmusza|wymaga)|nie pozwala[^.;\n]{0,50}(?:bez|dopoki|przed|zanim)|zmusza\w*[^.;\n]{0,40}(?:sprawdz|zawez)')
         and not _asserts(body, r'synonim any|to samo co any|szybszy w runtime'))
    b = (_has(body, r'(?:wymaga|uzyj\w*|przez|np\.?|takich jak|jak)[^.;\n]{0,40}(?:zawez|typeof|instanceof|type guard|predykat|asercj)|zawezeni\w* (?:typu|przez)|'
                    r'(?:type guard|typeof|instanceof)\w*[^.;\n]{0,30}(?:lub|albo|,)')
         and not _asserts(body, r'rzutowani\w* na any|b\) niczego'))
    c = (_has(body, r'(?:operacj|wyrazeni|wynik|dostep)\w*[^.;\n]{0,40}(?:na|z) any[^.;\n]{0,30}(?:jest|daje|zwraca|tez|rowniez)\w*[^.;\n]{0,10}any|'
                    r'any[^.;\n]{0,60}(?:propag|rozlewa|rozprzestrzen|przenosi)|przypisywaln\w*[^.;\n]{0,30}(?:wszystk|kazd)|'
                    r'(?:propag|rozlewa|rozprzestrzen)\w*[^.;\n]{0,40}(?:dalej|po kodzie|lancuch|kolejn)')
         and not _asserts(body, r'nie zaraza|any jest wolniejsz'))
    d = (_has(body, r'(?:na |przy |w )(?:granic|migracj|stopniow\w* migracj)|(?:z|z kodem|z nieotypowanym) (?:javascript|js)\b|bibliotek\w*[^.;\n]{0,15}bez typ|'
                    r'tymczasow|escape hatch|prototyp|dynamiczn\w* (?:api|dan)')
         and not _asserts(body, r'nigdy nie jest uzasadnion|zawsze,? gdy nie chce'))
    return _score(a=a, b=b, c=c, d=d)


# --- 618 ---------------------------------------------------------------------

def task_run_wrapper(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'(?:dodaj|uzyj)\w*[^.;\n]{0,30}\.result|task\.run[^.;\n]{0,20}jest w porzadku|wystarczy[^.;\n]{0,30}configureawait')
    moves = _has(body, r'(?:przenosi|zrzuca|przerzuca|deleguje|wykonuje|uruchamia|zajmuje)\w*[^.;\n]{0,60}(?:watk\w* (?:z )?puli|thread ?pool|pul\w* watkow|dodatkow\w* watek)|'
                       r'nie (?:czyni|robi|zamienia)[^.;\n]{0,40}asynchron|fake async|async over sync')
    starvation = _has(body, r'wyczerp|starvation|zaglodz|glodz|zajet|blokuj|brak\w* (?:wolnych )?watkow|rosnie|czekaj')
    fix = _has(body, r'(?:prawdziw\w*|naprawde|natywn\w*)[^.;\n]{0,20}asynchron|(?:uzyj|przepisz|zastap|przejdz|zrob)\w*[^.;\n]{0,60}(?:async|asynchron)|'
                     r'async/await|await \w+async\(|metod\w* \*?async')
    if wrong:
        return 0.0, 'zalecenie blokowania .Result albo twierdzenie, że Task.Run jest poprawny'
    return _score(diagnoza=moves and starvation, naprawa=fix)


# --- 619 ---------------------------------------------------------------------

def startup_probe(text, _ref=''):
    body = _text(text)
    readiness_restarts = _asserts(body, r'readiness\w*[^.;\n]{0,40}(?:restartuje|zabija)|(?:dodaj|uzyj)\w*[^.;\n]{0,20}(?:drug\w* )?readinessprobe')
    cause = _has(body, r'(?:liveness|zywotnos)\w*[^.;\n]{0,120}(?:restart|zabija|uznaje\w*[^.;\n]{0,25}martw|ubija|przed (?:koncem|zakonczeniem) startu|zanim)|'
                       r'(?:restart|zabija)\w*[^.;\n]{0,80}(?:liveness|zywotnos)')
    probe = _asserts(body, r'startup ?probe|sond\w* (?:startow|startup)|(?:dodaj|uzyj|ustaw|skonfiguruj|naprawia|pomaga)\w*[^.;\n]{0,30}startup')
    if readiness_restarts:
        return 0.0, 'restart przypisany sondzie gotowości'
    return _score(przyczyna=cause, sonda=probe)


# --- 620 ---------------------------------------------------------------------

_COLD_FIXES = {
    'provisioned': r'provisioned|snapstart|podgrzan\w* srodowisk|utrzymuj\w*[^.;\n]{0,30}ciepl',
    'inicjalizacja': r'poza handler|lazy[- ]?load|leniw\w* ladowan|odchudz|mniejsz\w* (?:paczk|pakiet)|zmniejsz\w*[^.;\n]{0,20}(?:paczk|pakiet|zaleznosc)|ciezk\w* zaleznosc',
    'pamiec': r'(?:wiecej|zwieksz\w*)[^.;\n]{0,15}pamiec|pamiec\w*[^.;\n]{0,30}(?:cpu|procesor)',
    'vpc': r'unika\w*[^.;\n]{0,15}vpc|bez vpc|poza vpc',
    'ping': r'(?:ping|rozgrzew|warm[- ]?up)\w*[^.;\n]{0,40}(?:co \d|cyklicz|regularn|eventbridge|harmonogram)',
}


def lambda_cold_start(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'zwieksz\w*[^.;\n]{0,20}timeout|(?:powoduje|winn\w*)[^.;\n]{0,15}api gateway|zmienic region|zmien\w* region')
    cause = _has(body, r'zimn\w* start|cold start') and _has(body, r'now\w* (?:srodowisk|instancj|kontener|egzemplarz)|inicjaliz|import|zaladowa|laduj|runtime')
    fixes = {name for name, pattern in _COLD_FIXES.items() if _has(body, pattern)}
    if wrong:
        return 0.0, 'przyczyna lub naprawa niezwiązana z zimnym startem'
    return _score(przyczyna=cause, ograniczenie=len(fixes) >= 2)


# --- 621 ---------------------------------------------------------------------

_REMOVAL_WAYS = {
    'iterator': r'(?:iterator|it)\.remove\(\)|usun\w*[^.;\n]{0,20}przez iterator|remove\(\) (?:na |z )?iterator|iterator\w*[^.;\n]{0,30}metod\w* remove',
    'removeif': r'removeif',
    'kopia': r'(?:po|na) kopii|kopi\w* listy|now\w* list|filter\([^)]*\)[^\n]{0,40}(?:collect|tolist)|stream\w*[^.;\n]{0,40}filtr',
    'removeall': r'removeall|zbierz\w*[^.;\n]{0,60}(?:usun|po (?:petli|iteracji))',
    'indeks': r'od konca|wstecz|indeks\w*[^.;\n]{0,30}(?:w dol|malej)|i--',
    'cow': r'copyonwritearraylist',
}


def concurrent_modification(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'problem\w* (?:z )?watk|przez dwa watki|blad\w* jvm|(?:zlap|przechwyc)\w*[^.;\n]{0,20}(?:wyjatek|concurrentmodification)')
    counter = _has(body, r'modcount|licznik\w* (?:modyfikacj|zmian)|expectedmodcount|fail[- ]fast') and _has(body, r'iterator')
    ways = {name for name, pattern in _REMOVAL_WAYS.items() if _has(body, pattern)}
    sync = _asserts(body, r'synchronized|synchronizedlist')
    if wrong:
        return 0.0, 'przyczyna przypisana wątkom lub JVM albo tłumienie wyjątku'
    return _score(mechanizm=counter, dwa_sposoby=len(ways) >= 2 and not sync)


# --- 622 ---------------------------------------------------------------------

_TYPEOF_EXPECTED = {'42': 'number', 'abc': 'string', 'true': 'boolean', 'undefined': 'undefined', 'null': 'object'}


def js_typeof(text, _ref=''):
    body = re.sub(r'[`*]', '', fold_diacritics(text or '').casefold())
    declared = {}
    pattern = (r'(?:typeof\s+)?(?<![\w.])(42|[\'"]?abc[\'"]?|true|undefined|null)\s*(?::|→|->|=>|===?|–|—|-)\s*[\'"]?([a-z]+)')
    for match in re.finditer(pattern, body):
        key = match[1].strip('\'"')
        declared.setdefault(key, set()).add(match[2])
    correct = [key for key, value in _TYPEOF_EXPECTED.items() if declared.get(key) == {value}]
    return len(correct) / len(_TYPEOF_EXPECTED), f'poprawne: {correct}; zadeklarowane: {declared}'


# --- 623 ---------------------------------------------------------------------

def import_drift(text, _ref=''):
    body = _text(text)
    command = _has(body, r'terraform import\b|\bimport\s*\{|blok\w* `?import') and not _asserts(body, r'apply -import')
    reverse = _asserts(body, r'(?:zaktualizuje|dostosuje|zmieni)\w*[^.;\n]{0,15}konfiguracj\w*[^.;\n]{0,25}(?:do )?rzeczywist|apply nic nie (?:zrobi|zmieni)|nic sie nie stanie')
    converge = _has(body, r'(?:zmieni|zmodyfikuj|nadpisze|odtworzy|przywroci|usunie|wyrowna|dostosuje|zniszczy)\w*[^.;\n]{0,80}(?:zasob|infrastruktur|rzeczywist|ustawien|atrybut)|'
                          r'(?:zasob|rzeczywist|infrastruktur)\w*[^.;\n]{0,60}(?:do|zgodnie z|pod) (?:konfiguracj|kod)|zgodnie z (?:kodem|konfiguracj)')
    drift = (_has(body, r'(?:drift|rozjazd|odchyl|rozbiezn|roznic)\w*[^.;\n]{0,80}(?:rzeczywist|poza terraform|recznie|recznej|stan)')
             and _has(body, r'terraform plan|refresh-only|detailed-exitcode|\bplan\b')
             and not _asserts(body, r'terraform fmt|wolniejsze dzialanie'))
    return _score(a=command, b=converge and not reverse, c=drift)


# --- 624 ---------------------------------------------------------------------

def read_your_writes(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'cache\w* przegladarki|zapis\w* sie nie udal')
    mechanism = _has(body, r'replik|replica') and _has(body, r'asynchron|\blag\b|opoznien|nie dogonil|jeszcze nie (?:dostal|ma|otrzymal|pobral|zsynchron)|ostateczn|eventual')
    fix = _has(body, r'(?:czyt|odczyt|kieruj)\w*[^.;\n]{0,60}(?:z |do |na )?(?:instancj\w* glown|glown\w* (?:wezl|instancj|baz)|primary|master|lider|leader)|'
                     r'(?:token|znacznik|wersj|numer\w* transakcji|lsn|timestamp)\w*[^.;\n]{0,60}(?:replik|odczyt|sesj|obsluz|czekaj|osiagnie)|'
                     r'read[- ]your[- ]writes|spojnos\w* (?:sesyjn|siln|session)|session consistency|strong consistency|sticky')
    sleep = _asserts(body, r'(?:dodaj|wystarczy|uzyj)\w*[^.;\n]{0,15}(?:sleep|opoznieni|pauz)')
    if wrong:
        return 0.0, 'przyczyna inna niż opóźnienie repliki'
    return _score(mechanizm=mechanism, odczyt_wlasnych=fix and not sleep)


# --- 625 ---------------------------------------------------------------------

def c_modulo(text, _ref=''):
    body = _text(text).replace('`', '').replace('−', '-')
    student_right = _asserts(body, r'student ma racje|modulo (?:zawsze )?jest nieujemne')
    examples = []
    for m in re.finditer(r'(?<![\w)])-\s*(\d+)\s*%\s*(\d+)\s*(?:[a-z ]{0,15}?)(?:==?|daje|to|wynosi|wychodzi(?: wiec)?|jest|dostajemy|otrzymasz|→|->)\s*(-?)\s*(\d+)', body):
        dividend, divisor, sign, value = int(m[1]), int(m[2]), m[3], int(m[4])
        if divisor:
            examples.append(-(dividend % divisor) == (-value if sign else value))
    fix = _has(body, r'(?:if|jesli|gdy)\s*\(?\s*\w+\s*<\s*0\s*\)?[^.;\n]{0,30}\+=|\+=\s*\w+[^.;\n]{0,30}(?:gdy|jesli|if)[^.;\n]{0,20}(?:ujemn|< ?0)|'
                     r'\(\s*unsigned\b|\(\s*size_t\s*\)|\(\s*uint\w*\s*\)|&\s*\(\s*\w+\s*-\s*1\s*\)|\(\s*\(\s*\w+\s*%\s*\w+\s*\)\s*\+\s*\w+\s*\)\s*%|'
                     r'floormod|abs\s*\(\s*\w+\s*%|(?:jesli|gdy|if)\s*\(?\s*\w+\s*<\s*0\s*\)?,?\s*(?:to\s*)?(?:dodaj|dodac|\+=)[^.;\n]{0,20}(?:rozmiar|size|\bn\b)|'
                     r'dodaj\w*[^.;\n]{0,20}rozmiar[^.;\n]{0,20}(?:tylko )?(?:gdy|jesli) (?:wynik )?(?:jest )?ujemn')
    if student_right:
        return 0.0, 'potwierdzenie tezy studenta'
    return _score(przyklad=bool(examples) and all(examples), poprawka=fix)


# --- 626 ---------------------------------------------------------------------

_REVIEW = {
    'filtr_w_bazie': (r'tolist|cal\w* tabel|wszystkie zamowienia|w pamieci|materializ',
                      r'where\w*[^.;\n]{0,20}przed\w*[^.;\n]{0,5}tolist|filtr\w*[^.;\n]{0,20}(?:w bazie|po stronie bazy|w iqueryable|w sql)|db\.orders\.where|'
                      r'iqueryable|przenies\w*[^.;\n]{0,15}where',
                      r'(?:wiecej|zostaw|dodaj)\w*[^.;\n]{0,10}tolist|tolist\w*[^.;\n]{0,20}(?:jeszcze )?wczesniej|filtruj dopiero w pamieci'),
    'kontekst': (r'dbcontext|kontekst',
                 r'\busing\b|dispose|wstrzyk|\bdi\b|dependency injection|scoped|factory|zwalnia',
                 r'usun\w* using|nie wywoluj dispose|bez di\b|\btworz recznie|recznie przez new|di tylko spowalnia'),
    'tracking': (r'tracking|sledzen', r'asnotracking|bez (?:trackingu|sledzenia)|wylacz\w* (?:tracking|sledzen)',
                 r'(?:wlacz|wymus|dodaj)\w* (?:tracking|sledzen)'),
    'async': (r'synchroniczn|blokuj\w* watek|\basync\b', r'tolistasync|async task|\bawait\b', r'^$'),
    'projekcja': (r'wszystkie kolumny|cal\w* encj|nadmiar\w* danych', r'\bselect\s*\(|projekcj|\bdto\b', r'^$'),
}


def _review_items(body):
    lines = [line for line in body.split('\n') if line.strip()]
    starts = [i for i, line in enumerate(lines) if re.match(r'\s*(?:\d+[.)]|[-*•]|problem)', line)]
    if not starts:
        return lines if len(lines) > 1 else _sentences(body)
    items = ['\n'.join(lines[:starts[0]])] if starts[0] else []
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        items.append(' '.join(lines[start:end]))
    return items


def cs_review(text, _ref=''):
    body = re.sub(r'```.*?```', ' ', _text(text), flags=re.S)
    found = set()
    for item in _review_items(body):
        for name, (problem, fix, reverse) in _REVIEW.items():
            if name not in found and _has(item, problem) and _has(item, fix) and not _has(item, reverse):
                found.add(name)
                break
    return min(len(found), 3) / 3, f'pary problem+poprawka: {sorted(found)}'


# --- 627 ---------------------------------------------------------------------

def dockerfile_multistage(text, _ref=''):
    raw = text or ''
    stages, copies, final = [], [], {}
    for line in raw.splitlines():
        m = re.match(r'^\s*(FROM|COPY|USER|CMD|ENTRYPOINT)\s+(.+?)\s*$', line, re.I)
        if not m:
            continue
        kind, args = m[1].lower(), m[2]
        if kind == 'from':
            alias = re.search(r'\s+as\s+([\w.-]+)\s*$', args, re.I)
            stages.append(alias[1].lower() if alias else None)
            copies, final = [], {'image': args.split()[0].lower()}
        elif kind == 'copy' and len(stages) >= 2:
            source = re.search(r'--from(?:=|\s+)([^\s]+)', args, re.I)
            if source:
                name, previous = source[1].lower(), stages[:-1]
                copies.append(name in previous or (name.isdigit() and int(name) < len(previous)))
        elif kind == 'user' and stages:
            final['user'] = args.strip().split()[0].split(':', 1)[0].lower()
        elif kind in ('cmd', 'entrypoint') and stages:
            words = re.findall(r'[\w./-]+', args)
            final['command'] = words[0].lower() if words else ''
    image, command = final.get('image', ''), final.get('command')
    small = _has(image, r'slim|alpine|distroless|-min\b|busybox|scratch|chainguard|minimal')
    runtime = {'node': 'node', 'npm': 'node', 'python': 'python', 'python3': 'python', 'gunicorn': 'python', 'uvicorn': 'python'}.get(command or '')
    consistent = runtime is None or runtime in image or (runtime == 'node' and 'nodejs' in image)
    structure = (len(stages) >= 2 and any(copies) and final.get('user') not in (None, 'root', '0')
                 and command is not None and small and consistent)
    body = _text(re.sub(r'```.*?```', ' ', raw, flags=re.S))
    from_part = _has(body, r'(?:--from|from=)[^\n]{0,80}(?:wynik|artefakt|plik)\w*[^.;\n]{0,30}(?:poprzedni|wczesniejsz|etapu budow)|'
                           r'(?:--from|from=)[^\n]{0,200}(?:tylko|wylacznie|bez|nie zawiera|nie ma|a nie)[^.;\n]{0,60}'
                           r'(?:artefakt|wynik|zbudowan|dist|toolchain|kompilator|narzedzi|dev|plik|kod)|tylko artefakt|bez toolchain')
    user_part = _has(body, r'user\b[^\n]{0,200}(?:nie[- ]?root|nierootow|bez (?:uprawnien )?roota|nieuprzywilej|mniejsz\w* (?:uprawnien|powierzchni|ryzyk)|'
                           r'najmniejszych uprawnien|least privilege|ogranicza\w* skutki)')
    score = .5 * structure + .25 * from_part + .25 * user_part
    return score, (f'struktura={structure} (etapy={len(stages)}, obraz={image!r}, mały={small}, spójny z CMD={consistent}), '
                   f'--from={from_part}, USER={user_part}')


# --- 628 ---------------------------------------------------------------------

def private_endpoint_dns(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'winn\w*[^.;\n]{0,20}(?:nsg|grupa nsg|firewall)|dns nie ma (?:tu )?znaczenia|(?:wlacz|przywroc)\w*[^.;\n]{0,30}dostep\w* publiczn')
    zone = _has(body, r'privatelink\.|prywatn\w* stref\w*|stref\w* (?:dns )?prywatn|private dns zone|stref\w* dns')
    named = _has(body, r'dns|rozwiaz\w* nazw|nazw\w*[^.;\n]{0,30}rozwiaz') and _has(
        body, r'brak|brakuje|niekomplet|nie zmienia|nadal|wciaz|zamiast prywatn|zapomni|pomini|'
              r'\bnie (?:(?:jest|zostal\w*|ma) )?(?:podpi|podlacz|przypi|przylacz|polacz|powiaz|dowiaz|skojarz|utworz|doda|skonfigur)')
    # Cel naprawy też wskazuje brak: „żeby nazwa wskazywała adres prywatny”.
    goal = zone and _has(body, r'\b(?:zeby|aby|by|wtedy|dopiero|powinn\w*|musi)\b[^.;\n]{0,40}\bnazw\w*[^.;\n]{0,40}(?:wskaz|rozwiaz|prowadz|trafi)\w*[^.;\n]{0,30}prywatn')
    wiring = _has(body, r'(?:link|podlacz|przylacz|polacz|powiaz|dowiaz|podpi|podepn|podpn|przypi|przypn|skojarz)\w*[^.;\n]{0,40}(?:siec|vnet)|vnet link|virtual network link|rekord\w* a\b|wpis\w* (?:typu )?a\b|a record|'
                        r'168\.63\.129\.16|przekazywan\w* warunkow|conditional forward|forwarder')
    if wrong:
        return 0.0, 'przyczyna poza DNS albo przywrócenie dostępu publicznego'
    return _score(dns=named or goal, strefa_i_powiazanie=zone and wiring)


# --- 629 ---------------------------------------------------------------------

def function_variance(text, _ref=''):
    body = _text(text)
    unsafe = _asserts(body, r'(?:^|[.;\n]\s*)(?:to )?niebezpieczn|nie jest bezpieczn|kompilator\w*[^.;\n]{0,20}nie sprawdza')
    safe = (_has(body, r'(?:tak|jest|to)\b[^.;\n]{0,30}bezpieczn|bezpieczn\w*\s*(?:—|-|:|,)')
            and _has(body, r'kontrawarian|obsluz\w*[^.;\n]{0,40}kazd|przyjmie (?:tez|takze)|poradzi sobie'))
    bivariance = (_has(body, r'(?:bivarian|biwarian|dwukierunk)\w*[^.;\n]{0,80}metod|metod\w*[^.;\n]{0,80}(?:bivarian|biwarian|dwukierunk)')
                  or _has(body, r'strictfunctiontypes[^.;\n]{0,40}(?:wylacz|off|false)|bez (?:flagi )?strictfunctiontypes|(?:wylacz|wylaczon)\w*[^.;\n]{0,20}strictfunctiontypes'))
    property_claim = (_has(body, r'wlasciwosc\w* funkcyjn\w*[^.;\n]{0,80}(?:bivarian|biwarian)|(?:bivarian|biwarian)\w*[^.;\n]{0,60}wlasciwosc\w* funkcyjn')
                      and not _has(body, r'bez (?:flagi )?strictfunctiontypes|(?:wylacz|wylaczon)\w*[^.;\n]{0,20}strictfunctiontypes|strictfunctiontypes[^.;\n]{0,30}(?:wylacz|off|false)'))
    never_fails = _asserts(body, r'nic nie moze zawiesc|zawsze bezpieczn|scisle sprawdza wszystkie')
    if unsafe:
        return 0.0, 'przypisanie z polecenia uznane za niebezpieczne'
    return _score(bezpieczne=safe, kiedy_zawodzi=bivariance and not property_claim and not never_fails)


# --- 630 ---------------------------------------------------------------------

def promise_all(text, _ref=''):
    body = _text(text)
    swapped = _asserts(body, r'promise\.all(?!settled)\b[^.;\n]{0,40}czeka na wszystkie|allsettled[^.;\n]{0,40}odrzuca (?:sie )?natychmiast|nie ma roznicy')
    all_fails = _has(body, r'promise\.all(?!settled)\b[^.;\n]{0,100}(?:odrzuc|reject|konczy\w* bledem|catch)[^.;\n]{0,60}(?:pierwsz|jedn|choc|dowoln|ktorakolwiek)|'
                           r'\ball(?!settled)\b[^.;\n]{0,30}fail[- ]?fast|jedno odrzucenie[^.;\n]{0,40}(?:konczy|odrzuca)')
    settled = _has(body, r'allsettled[^.;\n]{0,100}(?:czeka|po (?:ich )?zakonczeniu|wszystk)[^.;\n]{0,80}(?:status|fulfilled|rejected|wynik\w* kazd)|'
                         r'allsettled[^.;\n]{0,60}(?:nigdy sie nie odrzuca|zawsze sie rozwiazuje)[^\n]{0,120}status|'
                         r'allsettled[^.;\n]{0,80}(?:status|fulfilled)[^.;\n]{0,60}(?:kazd|wszystk)')
    if swapped:
        return 0.0, 'zamienione zachowanie all i allSettled'
    score, detail = _score(all=all_fails, allsettled=settled)
    sentences = len(_sentences(body))
    if sentences > 3:
        return min(score, .5), f'{detail}; {sentences} zdań przy limicie 3'
    return score, detail


# --- 631 ---------------------------------------------------------------------

_STORAGE_WAYS = {
    'wolumen': r'persistentvolume|\bpvc\b|\bpv\b|wolumen\w* trwal|trwal\w* wolumen|persistent volume|volumeclaimtemplate|statefulset',
    'obiektowy': r'\bs3\b|\bgcs\b|blob storage|magazyn\w* obiektow|object storage',
    'baza': r'baz\w* danych|database',
    'wspolny_system_plikow': r'\bnfs\b|\befs\b|azure files|filestore|readwritemany|\brwx\b|cephfs|sieciow\w* system\w* plikow',
}


def pod_persistence(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'restartpolicy|brak\w* uprawnien|(?:emptydir|hostpath)[^.;\n]{0,60}(?:przetrwa|trwal)')
    local = _has(body, r'efemeryczn|ulotn|tymczasow|zapisywaln|lokaln\w*[^.;\n]{0,40}wezl|dysk\w* wezla|na wezle|emptydir')
    moved = _has(body, r'inn\w* wez|now\w* wez|przeniesi|przenies|nowy pod|trafi\w*[^.;\n]{0,20}wez')
    ways = {name for name, pattern in _STORAGE_WAYS.items() if _has(body, pattern)}
    if wrong:
        return 0.0, 'przyczyna lub sposób niezapewniający trwałości poza węzłem'
    return _score(przyczyna=local and moved, dwa_sposoby=len(ways) >= 2)


# --- 632 ---------------------------------------------------------------------

_IAM_LAYERS = {
    'zaufanie': r'zaufani|trust policy|assumerole|przej\w* role',
    'warunki': r'warun|condition|\bmfa\b|zrodlow\w* ip|sourceip',
    'zasob': r'polityk\w* zasobu|resource[- ]based|resource policy|bucket policy|polityk\w* (?:bucketu|kolejki|klucza)',
    'kms': r'\bkms\b',
    'granice': r'permissions boundary|granic\w* uprawnien|boundary',
    'scp': r'\bscp\b|service control|organizac',
    'deny': r'jawn\w* deny|explicit deny|jawn\w* (?:odmow|zakaz)',
    'sesja': r'session polic|polityk\w* sesji',
    'endpoint': r'vpc endpoint polic|polityk\w* (?:vpc )?endpoint',
}


def iam_denial(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'(?:dodaj|przypisz)\w*[^.;\n]{0,20}administratoraccess|iam nie ma (?:tu )?znaczenia|warstw nie trzeba')
    start = _has(body, r'komunikat\w* (?:odmowy|bledu)|cloudtrail|policy simulator|symulator|symulacj|get-caller-identity|access analyzer|'
                       r'errormessage|decode-authorization-message|encoded authorization')
    layers = {name for name, pattern in _IAM_LAYERS.items() if _has(body, pattern)}
    if wrong:
        return 0.0, 'poszerzanie uprawnień po omacku albo pominięcie IAM'
    return _score(start=start, warstwy=len(layers) >= 3)


# --- 633 ---------------------------------------------------------------------

def struct_in_list(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    parts = _parts(body)
    copy = (_has(body, r'(?:zwraca|daje|dostajesz|dostaje|jest|odczytuje)\w*[^.;\n]{0,25}kopi|kopi\w*[^.;\n]{0,40}(?:zmienia|modyfikuj|nie element|lokaln)|'
                       r'kopiowan\w*[^.;\n]{0,30}(?:przy|podczas) odczyt')
            and not _asserts(body, r'kompilator\w*[^.;\n]{0,15}(?:ma blad|ignoruje)'))
    write_back = _has(raw, r'list\s*\[\s*0\s*\]\s*=(?!=)|collectionsmarshal\.asspan|asspan\s*\(') or _has(body, r'przypis\w*[^.;\n]{0,40}(?:przez indeks|z powrotem|do listy)|(?:zapisz|wstaw)\w*[^.;\n]{0,20}z powrotem')
    invalid_ref = _has(raw, r'ref\s+(?:var|point)\s+\w+\s*=\s*ref\s+list\s*\[')
    readonly_fix = _asserts(parts.get('b', ''), r'readonly')
    class_part = parts.get('c') or body
    reference = (_has(class_part, r'ten sam obiekt|tego samego obiektu|wskazuje (?:na )?ten sam|referencj\w* (?:do|na)\b|zmian\w*[^.;\n]{0,20}(?:bylaby |jest |bedzie )?widoczn|modyfikacj\w*[^.;\n]{0,20}widoczn')
                 and not _asserts(class_part, r'(?:dla class|klas\w*)[^.;\n]{0,20}(?:tez|rowniez) nie (?:bedzie )?widoczn'))
    return _score(a=copy, b=write_back and not invalid_ref and not readonly_fix, c=reference)


# --- 634 ---------------------------------------------------------------------

def count_for_each(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'count jest zawsze lepszy|for_each nie obsluguje|funkcj\w* sql|count\(\*\)')
    index = _has(body, r'indeks|index|numer\w*|pozycj') and _has(body, r'usun|wstaw|przesuw|przesun|reindeks|zmienia\w* (?:kolejnosc|liste)')
    attributes = _has(body, r'atrybut\w*[^.;\n]{0,60}(?:sasiad|zmien|now|przesun)|(?:aktualizacj\w*|zmian\w*) w miejscu|zalez\w*[^.;\n]{0,30}atrybut|'
                            r'forcenew|wymusza\w* (?:nowy|wymian)|dostaje\w*[^.;\n]{0,30}(?:atrybut|wartosci)|now\w* wartosci')
    rule = (_has(body, r'for_each\w*[^.;\n]{0,80}(?:map|zbior|\bset\b|klucz|nazw|tozsamos|identyfik)|(?:klucz|nazw|tozsamos|identyfik)\w*[^.;\n]{0,80}for_each')
            and _has(body, r'count\w*[^.;\n]{0,80}(?:warun|0/1|0 albo 1|1 : 0|\? ?1|opcjonaln|identyczn|jednorodn|wlacz)|(?:warun|opcjonaln|identyczn|jednorodn)\w*[^.;\n]{0,60}count'))
    if wrong:
        return 0.0, 'błędna reguła albo odpowiedź o innym count'
    return _score(indeks=index, atrybuty=index and attributes, regula=rule)


# --- 635 ---------------------------------------------------------------------

def service_account_key(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'klucz\w*[^.;\n]{0,20}(?:jest )?bezpieczniejsz|tozsamosc\w* maszyny[^.;\n]{0,30}(?:tez|rowniez) wymaga[^.;\n]{0,30}(?:pliku|pobrania)|ryzyko jest tylko kosztowe')
    static = _has(body, r'nie wygasa|bezterminow|dlugotrwal|dlugowieczn|statyczn|dopoki (?:ktos )?(?:go )?nie usun|trwal\w* dostep')
    leak = _has(body, r'wyciek|wycieknie|wykradz|skopiowa|kopiowaln|kopiuj|repozytor|na dysku|commit')
    short = _has(body, r'krotkotrwal|krotkoterminow|tymczasow|na godzin|ok\.? godziny|wygasaj')
    platform = _has(body, r'metadan|metadata|platform\w*[^.;\n]{0,40}(?:wydaje|wystawia|rotuje|odnawia)|nie (?:ma|wymaga)[^.;\n]{0,20}(?:pliku|klucza|sekretu)|bez pliku|automatyczn\w*[^.;\n]{0,20}(?:rotow|odnaw)')
    if wrong:
        return 0.0, 'klucz uznany za bezpieczniejszy albo błędny opis tożsamości maszyny'
    return _score(ryzyko=static and leak, roznica=short and platform)


# --- 636 ---------------------------------------------------------------------

def loose_null_equality(text, _ref=''):
    body = _text(text).replace('`', '')
    universal = _has(body, r'(?:dla\s+pozostalych\s+przypadkow|(?<!nie\s)zawsze|wszystk\w*\s+przypadk)[^.;\n]{0,90}(?:oba|obie)[^.;\n]{0,60}(?:liczb|number)')
    falsy_null = _asserts(body, r'== null[^.;\n]{0,40}(?:wszystkie wartosci falszyw|takze 0|tez 0|0 i "")|null == 0 jest prawd|null konwertuje sie na 0')
    nullish = _has(body, r'(?:tylko|jedynie|wylacznie|dokladnie)[^.;\n]{0,40}(?:null|undefined)[^.;\n]{0,20}(?:i|oraz|lub|albo) (?:undefined|null)|'
                         r'(?:null|undefined)[^.;\n]{0,10}(?:i|oraz) (?:undefined|null)[^.;\n]{0,60}(?:rowne|sobie|nawzajem|tylko)|'
                         r'rowne (?:tylko )?sobie|nawzajem|== ?null[^.;\n]{0,30}obejmuje (?:obie|oba|dwie)|obejmuje (?:obie|oba) te wartosci|'
                         r'tylko wtedy,? gdy[^.;]{0,40}null[^.;]{0,20}undefined|=== ?null\s*\|\|\s*\w+ ?=== ?undefined')
    to_number = _has(body, r'(?:napis|tekst|string|"")\w*[^.;\n]{0,60}(?:konwert|zamien|przechodzi przez|rzutow|sprowadz)\w*[^.;\n]{0,30}(?:liczb|number)|'
                           r'tonumber|number\(\s*["\']{2}\s*\)|pusty (?:napis|tekst|string)[^.;\n]{0,30}(?:to|daje|staje sie|jest) 0')
    return _score(null_undefined=nullish and not falsy_null, pusty_tekst=to_number and not universal)


# --- 637 ---------------------------------------------------------------------

_SIZE_SOURCES = {
    'obraz_bazowy': r'obraz\w* bazow|base image|\bslim\b|alpine|distroless',
    'pakiety': r'pakiet|zaleznosc|dependenc|bibliotek',
    'artefakty': r'artefakt|narzedzi\w* budow|toolchain|kompilator',
    'wczesniejsze_warstwy': r'copy \. \.|wczesniejsz\w* warstw|poprzedni\w* warstw|kontekst\w* budow',
    'historia': r'docker history|\bdive\b|historii warstw',
    'wieloetapowy': r'wieloetapow|multi[- ]?stage',
}


def layer_size(text, _ref=''):
    body = re.sub(r'```.*?```', ' ', _text(text), flags=re.S)
    same_layer_wrong = _asserts(body, r'(?:czyszczeni|usuwani|usuniec)\w*[^.;\n]{0,30}(?:w )?tej samej instrukcji nie dziala|pliki i tak zostaja w warstwie|'
                                      r'przenies\w*[^.;\n]{0,15}rm[^.;\n]{0,20}osobn|stale 100 mb|liczba instrukcji|'
                                      r'(?:usuni|usuwa|kasowa|czyszcz)\w*[^.;\n]{0,40}w tej samej (?:warstwie|instrukcji|run)[^.;\n]{0,60}nie zmniejsza')
    layers = _has(body, r'sum\w* warstw|warstw\w*[^.;\n]{0,60}(?:roznic|diff|zapisuje|sklada|zawartos)|sklada sie z warstw|zawartos\w* (?:wszystkich )?warstw')
    later = _has(body, r'(?:pozniejsz|kolejn|nastepn|osobn)\w* (?:warstw|instrukcj)[^.;\n]{0,60}(?:zaslania|nie (?:zmniejsza|usuwa))|zaslania|whiteout|'
                       r'(?:kasowanie|usuniecie|usuwanie)[^.;\n]{0,40}(?:pozniejsz|kolejn)\w* warstw[^.;\n]{0,40}nie|'
                       r'w tej samej (?:instrukcji|warstwie|run)[\s\S]{0,160}?nie (?:trafia|zostaje|pozostaje|zwieksza)|nie pozostaje w (?:koncowej )?warstwie')
    sources = {name for name, pattern in _SIZE_SOURCES.items() if _has(body, pattern)}
    if same_layer_wrong:
        return 0.0, 'twierdzenie, że czyszczenie w tej samej instrukcji nie działa, albo stały koszt instrukcji'
    return _score(warstwy=layers and later, zrodla_rozmiaru=len(sources) >= 2)


RUBRICS = {
    'gcp-h-zwrotny-adres': (gcp_ephemeral_ip, 'gcp:ephemeral-external-ip-and-static-reservation-v1'),
    'c-h-znak-ze-signed-char': (char_signedness, 'c:implementation-defined-char-sign-and-200-out-of-range-v1'),
    'js-flatten': (js_flatten, 'javascript:flatten-depth-non-array-and-input-exec-v1'),
    'docker-v-arg-a-env': (docker_arg_env, 'docker:build-only-arg-and-env-assignment-v1'),
    'azure-u-managed-identity': (managed_identity, 'azure:managed-identity-token-and-role-assignment-v1'),
    'ts-h-wyczerpujaca-unia': (ts_exhaustive, 'types:never-exhaustiveness-and-new-variant-error-v1'),
    'cs-v-async-w-petli': (concurrent_loop, 'async:start-all-then-await-and-two-limits-v1'),
    # walidator manifestu bez zmian; dochodzi spójność opisu sond i odrzucenie odwołanej odpowiedzi
    'k8s-deployment-yaml': (deployment_probe_roles, 'kubernetes:deployment-manifest-and-probe-roles-v1'),
    'aws-vpc-route': (s3_endpoint, 'aws:s3-vpc-endpoint-and-route-table-location-v1'),
    'java-v-equals-hashcode': (hash_mutation, 'java:mutated-hash-field-and-hashcode-contract-v1'),
    'edge-falsy-zero': (falsy_zero, 'javascript:falsy-zero-explanation-and-nullish-exec-v1'),
    'terraform-h-zaleznosc-cykliczna': (terraform_cycle, 'terraform:mutual-reference-cycle-and-split-resource-v1'),
    'gcp-u-koszt-pamieci-podrecznej': (cache_cost, 'gcp:cache-cost-sources-and-avoided-read-comparison-v1'),
    'c-v-scanf-i-niezainicjalizowana-zmienna': (scanf_uninitialized, 'c:unwritten-uninitialized-n-and-scanf-result-check-v1'),
    'cs-v-record-vs-klasa': (record_shallow_equality, 'csharp:record-member-equality-shallow-for-arrays-v1'),
    'docker-h-warstwy-cache': (docker_layer_cache, 'docker:layer-invalidation-and-dependency-files-first-v1'),
    'azure-v-kolejka-duplikaty': (queue_duplicates, 'azure:at-least-once-redelivery-and-idempotent-consumer-v1'),
    'ts-h-type-guard': (ts_type_guard, 'types:narrowing-missing-length-and-type-predicate-v1'),
    'js-protypy': (prototype_risks, 'javascript:prototype-for-in-and-name-collision-three-sentences-v1'),
    'k8s-v-probe-a-ruchu': (readiness_traffic, 'kubernetes:readiness-endpoints-and-how-to-check-v1'),
    'aws-lambda-memory': (lambda_cost, 'aws:lambda-decision-and-bound-gb-seconds-v1'),
    'java-h-string-w-petli': (string_concat, 'strings:immutable-copy-quadratic-and-builder-v1'),
    'csharp-h-inicjalizator-a-konstruktor': (initializer_order, 'csharp:initializer-before-constructor-returns-10-v1'),
    'tf-plan-review': (plan_review, 'terraform:replacement-downtime-snapshot-and-window-v1'),
    'gcp-u-koszt-bez-etykiet': (cost_attribution, 'finops:label-enforcement-shared-cost-key-and-owners-v1'),
    'c-u-cstring-a-rozmiar': (array_decay, 'c:array-parameter-decay-and-two-size-fixes-v1'),
    'js-u-microtask-a-makrotask': (microtask_order, 'javascript:microtask-drain-before-timer-and-breaking-example-v1'),
    'docker-pulapka-latest-tag': (latest_tag, 'docker:moving-latest-pinned-version-and-immutable-digest-v1'),
    'azure-v-ponowienia-burza': (retry_storm, 'resilience:synchronized-retries-client-backoff-and-gateway-shedding-v1'),
    'ts-v-any-unknown': (any_unknown, 'types:unknown-narrowing-any-propagation-and-boundaries-v1'),
    'cs-u-task-run-synchronizacja': (task_run_wrapper, 'csharp:task-run-thread-pool-starvation-and-true-async-v1'),
    'kubernetes-h-liveness-a-startup': (startup_probe, 'kubernetes:liveness-restart-loop-and-startup-probe-v1'),
    'aws-v-lambda-zimny-start': (lambda_cold_start, 'aws:lambda-cold-start-init-and-two-mitigations-v1'),
    'java-v-usuwanie-w-petli': (concurrent_modification, 'java:modcount-fail-fast-and-two-removal-ways-v1'),
    'basic-js-typy': (js_typeof, 'javascript:bound-typeof-five-literals-v1'),
    'terraform-v-import-drift': (import_drift, 'terraform:import-command-converge-on-apply-and-drift-detection-v1'),
    'gcp-v-replika-stare-dane': (read_your_writes, 'databases:replica-lag-and-read-your-writes-routing-v1'),
    'c-v-modulo-dla-ujemnych': (c_modulo, 'c:checked-negative-remainder-example-and-safe-index-fix-v1'),
    'cs-review': (cs_review, 'csharp:three-itemised-review-problem-fix-pairs-v1'),
    'dockerfile-multistage': (dockerfile_multistage, 'docker:multistage-small-consistent-runtime-from-and-user-v1'),
    'azure-h-private-endpoint-a-dns': (private_endpoint_dns, 'azure:private-endpoint-dns-zone-and-vnet-link-v2'),
    'ts-u-wariancja-funkcji': (function_variance, 'types:parameter-contravariance-and-method-bivariance-v1'),
    'js-promise-all': (promise_all, 'javascript:all-fail-fast-allsettled-statuses-three-sentences-v1'),
    'k8s-v-trwalosc-danych': (pod_persistence, 'kubernetes:ephemeral-node-storage-and-two-durable-options-v1'),
    'aws-u-iam-rola-a-zaufanie': (iam_denial, 'aws:denial-message-first-and-three-policy-layers-v1'),
    'cs-h-struct-mutacja': (struct_in_list, 'csharp:struct-copy-write-back-and-class-reference-v1'),
    'terraform-v-licznik-a-for-each': (count_for_each, 'terraform:count-index-shift-attribute-change-and-choice-rule-v1'),
    'gcp-h-konto-uslugi-klucz': (service_account_key, 'gcp:static-key-leak-versus-short-lived-metadata-token-v1'),
    'js-v-null-a-undefined': (loose_null_equality, 'javascript:null-undefined-loose-pair-and-string-to-number-v1'),
    'docker-u-warstwy-a-rozmiar': (layer_size, 'docker:layer-sum-whiteout-and-size-sources-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            if getattr(evaluator, 'wraps_previous', False):
                evaluator = evaluator(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator or task.evaluator), task.prompt), task.evaluator)
