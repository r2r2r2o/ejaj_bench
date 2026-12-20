"""Rubryki kanału B dla kart 688–737."""

from __future__ import annotations

import re

from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_538_587 import _reject_retraction, _segments
from localbench.util import fold_diacritics


def _families(body, families):
    """Nazwy rodzin, których wzorzec występuje w tekście jako niezaprzeczone twierdzenie."""
    return [name for name, pattern in families.items() if _asserts(body, pattern)]


def _plain(body, pattern):
    """Twierdzenie bez zastrzeżenia w obrębie dopasowania („…, ale nie …”)."""
    for match in re.finditer(pattern, body):
        if not re.search(r'\b(?:nie|ale|lecz|natomiast|jednak|tylko do)\b', match.group(0)):
            prefix = re.split(r'[.;:\n]', body[max(0, match.start() - 50):match.start()])[-1]
            if not re.search(r'\b(?:nie|mit|bledn\w*|falszyw\w*)\b', prefix):
                return True
    return False


# --- 688 ---------------------------------------------------------------------

_HOST_SIDE = r'(?:na hoscie|z hosta|z poziomu hosta|na maszynie hosta|z maszyny hosta|w terminalu hosta)'


def _commands_in_container(body, pattern):
    """Polecenie do celu innego niż pętla zwrotna, nie wykonywane na hoście."""
    for match in re.finditer(pattern, body):
        sentence = re.split(r'(?<=[.!?])\s|\n', body[max(0, match.start() - 120):match.start()])[-1]
        if re.search(_HOST_SIDE, sentence) and not re.search(r'\bexec\b|\brun\b', sentence):
            continue
        return True
    return False


def compose_name(text, _ref=''):
    body = _text(text).replace('`', '')
    network = _asserts(body, r'(?:wspoln\w*|tej samej|ta sama|tym samym|jednej|wspoldzielon\w*|domysln\w*|default)\s+'
                             r'(?:\w+\s+){0,2}(?:siec\w*|network\w*)|'
                             r'(?:oddzieln\w*|osobn\w*|rozn\w*|innych|inne)\s+(?:\w+\s+){0,1}(?:siec\w*|network\w*)')
    relation = _has(body, r'zalez|tylko|wylacznie|musz|\bgdy\b|jesli|kiedy|rejestr|widz|dostep|rozwiaz|zna |podlacz')
    dns = _has(body, r'\bdns\b|rozwiaz\w*[^.;\n]{0,20}nazw|nazw\w* uslug|nazw\w*[^.;\n]{0,30}(?:rozwiaz|rejestr)|alias\w*|resolver')
    wrong_cause = _asserts(body, r'(?:nie zalezy|niezalezn\w*)[^.;\n]{0,30}(?:od )?(?:wspoln\w* )?siec|'
                                 r'container_name[^.;\n]{0,60}(?:wymagan|musi|decyduj|zalezy|rejestr)|'
                                 r'(?:decyduje|zalezy)[^.;\n]{0,30}(?:kolejnosc\w* (?:startu|uruchom)|depends_on)|'
                                 r'(?:tylko|wylacznie|dopiero)[^.;\n]{0,40}(?:opublikowan|sekcj\w* ports|ports:)|'
                                 r'(?:trzeba|musi|musisz|musza|wymaga\w*)[^.;\n]{0,35}(?:opublikow|wystaw|mapow)\w*[^.;\n]{0,10}port')
    target = r'(?!localhost\b|127\.)[a-z][\w.-]*'
    client = r'(?:w kontenerze klienta|z kontenera klienta|z klienta|w kliencie)'
    lookup = _commands_in_container(body, r'\b(?:getent\s+a?hosts|nslookup|dig(?:\s+\+short)?|host|ping(?:\s+-c\s*\d+)?)\s+' + target + '|'
                                          r'\b(?:getent|nslookup|dig)\b[^.\n]{0,40}' + client + '|' + client + r'[^.\n]{0,40}\b(?:getent|nslookup|dig)\b')
    port = _commands_in_container(body, r'\b(?:nc|netcat|ncat|telnet)\s+(?:-\w+\s+)*' + target + r'\s+\d+|'
                                        r'\b(?:curl|wget)\s+(?:-\S+\s+)*(?:https?://)?' + target + r':\d+|'
                                        r'/dev/tcp/' + target + r'/\d+|'
                                        r'\b(?:nc|netcat|ncat|telnet|curl|wget)\b[^.\n]{0,30}por(?:t|c)\w*\s+(?:kontenera|uslugi|docelow\w*)')
    network_ok = network and relation and dns and not wrong_cause
    score = 0.5 * network_ok + 0.25 * lookup + 0.25 * port
    return score, f'sieć i nazwa={network_ok} | sprawdzenie nazwy={lookup} | sprawdzenie portu={port}'


# --- 689 ---------------------------------------------------------------------

def rotation_state(text, _ref=''):
    body = _text(text).replace('`', '')
    keep = _asserts(body, r'viewmodel|onsaveinstancestate|savedinstancestate|savedstatehandle|remembersaveable|'
                          r'onrestoreinstancestate|\bbundle\b|stan\w* instancji')
    storage = _has(body, r'baz\w* danych|\broom\b|sqlite|sharedpreferences|datastore|\bplik\w*|dysk\w*|preferencj')
    survives = _has(body, r'zamkni\w*|restart\w*|ponown\w* uruchom|wyjsci\w*|wylaczen\w*|po zabiciu|ubici\w*|'
                          r'przezyw\w*|przetrwa\w*|trwal\w*|na stale|miedzy sesjami|tymczasow\w*|zmian\w* konfiguracji')
    vm_forever = _plain(body, r'viewmodel\w*[^.\n]{0,80}(?:przetrwa|przezyje|przezywa|zachowa)\w*[^.\n]{0,40}'
                              r'(?:zamkniec|restart|zabici|ubici|smierc\w* procesu|wylaczen|odinstal)')
    saved_forever = _plain(body, r'(?:onsaveinstancestate|savedinstancestate|\bbundle\b|stan\w* instancji)[^.;\n)]{0,30}'
                                 r'(?:\bto\b|\bjest\b|=)\s*(?:\w+\s+){0,2}(?:zapis\w* trwal|trwal\w*|na dysku)|'
                                 r'(?:onsaveinstancestate|savedinstancestate|\bbundle\b|stan\w* instancji)[^.;\n)]{0,60}'
                                 r'(?:odinstal|to samo co (?:baza|zapis))|'
                                 r'(?:zapis\w* trwal\w*|trwal\w* zapis)[^.\n]{0,20}(?:to )?(?:to samo|tym samym)')
    return _score(zachowanie_stanu=keep, roznica_z_zapisem_trwalym=storage and survives and not vm_forever and not saved_forever)


# --- 690 ---------------------------------------------------------------------

_PARALLEL_RISKS = {
    'zasoby': r'(?:przeciaz|wyczerp|brak\w*|zabrak|zuzyci|\boom\b|swap)\w*[^.;\n]{0,30}(?:pamiec|\bram\b|i/?o\b|dysk|cpu|deskryptor|procesor)|'
              r'(?:pamiec|\bram\b|i/?o\b|dysk|deskryptor)\w*[^.;\n]{0,30}(?:przeciaz|wyczerp|zabrak|zapcha)',
    'wyjscie': r'przeplat|wymiesz\w*[^.;\n]{0,20}(?:wyjsc|log|wynik)|wspoln\w* plik|wyscig|race condition|interleav|kolejnosc\w* wynik',
    'bledy': r'kod\w* wyjscia|exit code|status\w* zakonczen|czesciow\w*[^.;\n]{0,20}(?:bled|niepowodz|awari)|retry|ponowi\w*|'
             r'(?:blad|bledy|awari|niepowodz)\w*[^.;\n]{0,40}(?:zadan|pojedyncz|czesc|jednego|ktoregos)',
    'zawieszenie': r'timeout|limit\w* czasu|zawies|deadlock|zakleszcz',
    'nazwy': r'spacj|print0|\s-0\b|znak\w* specjaln|nowej linii w nazw',
    'powtorzenia': r'idempoten|powtorn\w* przetwarz|duplikat',
}


def bounded_parallelism(text, _ref=''):
    body = _text(text).replace('`', '')
    pool = _asserts(body, r'xargs\b[^\n]{0,60}-p\s*["\'$(]*(?:\d+|nproc|\$)|parallel\b[^\n]{0,60}(?:-j\s*["\'$(]*(?:\d+|nproc|\$)|--jobs)|'
                          r'\bsem\b|wait -n|'
                          r'(?:pul\w*|pool\w*|worker\w*|semafor\w*|max_workers|max-procs|ogranicz\w*|limit\w*)[^.\n]{0,60}'
                          r'(?:rdzen\w*|\bcpu\b|nproc|cpu_count|wspolbiezn\w*|naraz|na raz|rownoczesn\w*|jednoczesn\w*|worker\w*|proces\w*|watk\w*|zadan)')
    all_at_once = _asserts(body, r'-p\s*500\b|-j\s*500\b|max_workers\s*=\s*500|'
                                 r'wszystkie\s+(?:500\s+)?(?:\w+\s+)?(?:naraz|na raz|jednoczesnie|rownoczesnie)|'
                                 r'(?:system|jadro|scheduler)[^.\n]{0,30}sam\w*[^.\n]{0,20}rozdzieli')
    risks = _families(body, _PARALLEL_RISKS)
    return _score(ograniczona_pula=pool and not all_at_once, dwa_ryzyka=len(risks) >= 2)


# --- 691 ---------------------------------------------------------------------

_SHARED_STATE_DIFFICULTIES = {
    'czas_zycia': r'wyciek|czas\w* zycia|cykl\w* zycia|odpin|odsubskryb|unsubscribe|zwalnian|slab\w* referencj|weak',
    'wspolbieznosc': r'rownoczesn|jednoczesn|wyscig|konflikt|kolejnosc|ostatni wygrywa|wersj\w* danych',
    'spojnosc': r'spojnos|walidac|posredni|transakc|atomow|nieaktualn|cache|offline',
    'watki': r'watk\w* (?:ui|interfejs|glown)|dispatcher|wielowatk',
    'wydajnosc': r'wydajnos|nadmiar\w*[^.;\n]{0,20}(?:powiadom|odswiez)|zbyt (?:wiele|czest)\w*[^.;\n]{0,20}(?:powiadom|odswiez)',
}


def shared_screen_state(text, _ref=''):
    body = _text(text)
    sentences = re.split(r'(?<=[.!?])\s+|\n', body)
    single = r'jedn\w* (?:zrodl\w*|miejsc\w*) prawdy|single source of truth|' \
             r'(?:wspoln\w*|wspoldzielon\w*|centraln\w*|jeden|jedna|jedno)\s+(?:\w+\s+)?(?:model\w*|stan\w*|store|serwis\w*|obiekt\w*|repozytori\w*|magazyn\w*|usług\w*|uslug\w*)|\bstore\b'
    notify = r'powiadam|powiadomien|obserw|subskryb|inotifypropertychanged|zdarzen|\bevent|strumien|observable|livedata|stateflow|messenger|reaktywn'
    model = any(_asserts(s, single) and _has(s, notify) for s in sentences) or \
        (_asserts(body, single) and _asserts(body, r'(?:ekran\w*|widok\w*|viewmodel\w*)[^.\n]{0,60}(?:' + notify + ')'))
    copies = _asserts(body, r'(?:kazdy|kazda)\s+(?:ekran|widok|viewmodel)[^.\n]{0,30}(?:trzyma|ma|mial|przechowuje|posiada)[^.\n]{0,15}'
                            r'(?:wlasn\w*|osobn\w*) kopi|odswieza\w*[^.\n]{0,30}co \d+ (?:sekund|minut)|polling')
    framed = _has(body, r'trudn|problem|wyzwan|ryzyk|klopot|pulapk|uwazac|wymaga')
    difficulties = _families(body, _SHARED_STATE_DIFFICULTIES)
    return _score(wspolny_obserwowany_stan=model and not copies, dwie_trudnosci=framed and len(difficulties) >= 2)


# --- 693 ---------------------------------------------------------------------

def _plain_claim(body, pattern):
    """Jak `_plain`, ale także „nigdy”, „poza”, „zamiast” w dopasowaniu unieważniają twierdzenie."""
    for match in re.finditer(pattern, body):
        if not re.search(r'\b(?:nie|nigdy|poza|zamiast|ale|lecz)\b', match.group(0)):
            prefix = re.split(r'[.;:\n]', body[max(0, match.start() - 50):match.start()])[-1]
            if not re.search(r'\b(?:nie|nigdy|mit|bledn\w*)\b', prefix):
                return True
    return False


def ci_signing(text, _ref=''):
    body = _text(text).replace('`', '')
    store = _asserts(body, r'sekret|secret|vault|\bkms\b|\bhsm\b|menedzer\w* (?:sekret|hasel)|zmienn\w* srodowisk|bezpieczn\w* magazyn|'
                           r'uslug\w* (?:do )?podpis|signing service|play app signing|keychain|credential')
    in_repo = _plain_claim(body, r'(?:dodaj|commit|wrzu|umiesc|trzymaj|zapisz|wpisz)\w*[^.;\n]{0,50}(?:do |w )repozytori|'
                                 r'(?:hasl\w*|password)[^.;\n]{0,30}(?:w|do) (?:gradle\.properties|build\.gradle)')
    disable = _asserts(body, r'wylacz\w*[^.;\n]{0,20}podpis|bez podpisywania w (?:ci|chmurze)')
    consequence = _has(body, r'(?:bez (?:klucza|sekretu|dostepu do klucza)|nikt (?:bez|poza)|tylko (?:z|majac) (?:kluczem|dostepem)|'
                             r'(?:majac|mając)\w* tylko repozytori)[^.\n]{0,80}(?:odtworz|zbuduj|podpis|identyczn|odtwarzaln)|'
                             r'(?:podpisan\w*|podpis\w*)[^.\n]{0,80}(?:nie (?:jest|bedzie|bedą|sa)[^.\n]{0,20}(?:odtwarzaln|identyczn|w pelni)|'
                             r'nie odtworz|nie da sie odtworzyc)|'
                             r'(?:niepodpisan\w*|przed podpisaniem|bez podpisu)[^.\n]{0,80}(?:odtwarzaln|porown|identyczn|weryfik)|'
                             r'(?:odtwarzaln|porown|identyczn)\w*[^.\n]{0,80}(?:niepodpisan|przed podpisaniem|bez podpisu|z pominieciem podpisu)|'
                             r'(?:fork\w*|pull request\w*|lokaln\w*)[^.\n]{0,60}(?:bez (?:sekret|klucz|podpis)|niepodpisan|klucz\w* debug)|'
                             r'(?:utrat\w*|zgubien\w*|rotacj\w*|zmian\w*) (?:klucza|keystore|klucz\w* prywatn\w*)[^.\n]{0,80}'
                             r'(?:aktualizac|inny podpis|odcisk|fingerprint|weryfik|nie (?:da sie|mozna|bedzie)|uniemozliw)|'
                             r'(?:kopi\w* zapasow\w*|backup\w*)[^.\n]{0,40}(?:klucz|keystore)')
    denies = _asserts(body, r'nie ma (?:zadnego )?wplywu na odtwarzaln|identyczn\w*[^.\n]{0,40}(?:kto by|niezaleznie od tego,? kto|bez wzgledu na to,? kto)')
    return _score(bezpieczne_przechowanie=store and not in_repo and not disable, konsekwencja_podpisu=consequence and not denies)


def ci_signing_checked(text, reference=''):
    # Strażnik historycznej sprzeczności „utrata blokuje aktualizacje w sklepie na zawsze” (F0100, test_0427).
    from localbench.tasks._internal.main_runtime_end_review import guard
    return guard(ci_signing, 'signing')(text, reference)


# --- 694 ---------------------------------------------------------------------

def ps_quotes(text, _ref=''):
    # bez _text: obróbka TeX usuwa `$`, a tu `$env:PATH` jest treścią odpowiedzi
    body = fold_diacritics(text or '').casefold().replace('`', '').replace('*', '')
    double, single = '"$env:path"', "'$env:path'"
    literal = r'nie (?:zostanie |jest |sa )?(?:rozwin|interpol|podstaw)|doslown|literal|jako tekst|zwykl\w* tekst|tekst:? \$env|verbatim|bez (?:rozwin|interpol)'
    expands = r'rozwin|rozwij|interpol|wartos|zawartos|podstaw|expand|sciezk|katalog'
    verdict = {double: set(), single: set()}
    for line in re.split(r'(?<=[.!?])\s+|\n', body):
        forms = [form for form in (double, single) if form in line]
        if len(forms) == 1:
            if _has(line, literal):
                verdict[forms[0]].add('literal')
            elif _has(line, expands):
                verdict[forms[0]].add('expands')
    # Etykiety „Podwójne:” / „Pojedyncze cudzysłowy:” — pierwsze zdanie po nazwie rodzaju cudzysłowu.
    heads = _segments(body, {double: r'\bpodwojn\w*', single: r'\bpojedyncz\w*'})
    for form, parts in heads.items():
        for part in parts:
            clause = re.split(r'[.\n]', part, maxsplit=1)[0]
            if _has(clause, literal):
                verdict[form].add('literal')
            elif _has(clause, expands):
                verdict[form].add('expands')
    quote = r'(?:podwojn\w*|pojedyncz\w*) (?:cudzyslow\w*|apostrof\w*)|cudzyslow\w* (?:podwojn\w*|pojedyncz\w*)'
    reversed_rule = _asserts(body, r'pojedyncz\w* (?:cudzyslow\w*|apostrof\w*)[^.\n]{0,30}(?:interpoluj|rozwijaj|podstawiaj)|'
                                   r'podwojn\w* (?:cudzyslow\w*|apostrof\w*)[^.\n]{0,30}(?:sa literal|sa doslown|nie rozwijaj|nie interpoluj)|'
                                   r'oba zapisy[^.\n]{0,20}rozwin')
    wrong = 'literal' in verdict[double] or 'expands' in verdict[single] or reversed_rule
    which = ('expands' in verdict[double] or 'literal' in verdict[single]) and not wrong
    why = (_has(body, r'(?:' + quote + r')[^.\n]{0,80}(?:interpol|rozwij|podstaw|literal|doslown|verbatim|expand)|'
                       r'(?:interpol|rozwij|podstaw|literal|doslown|verbatim|expand)\w*[^.\n]{0,60}(?:' + quote + ')|'
                       r'expandable string|verbatim string') and not wrong)
    return _score(ktory_zapis=which, dlaczego=why)


# --- 695 ---------------------------------------------------------------------

def winforms_click(text, _ref=''):
    body = text or ''
    method_groups = re.findall(r'\b\w+\.Click\s*\+=\s*(?:new\s+(?:System\.)?EventHandler\s*\(\s*(?:this\.)?(\w+)\s*\)|(?:this\.)?(\w+))\s*;', body)
    lambdas = []
    for match in re.finditer(r'\b\w+\.Click\s*\+=\s*(?:\(\s*(?:object\??\s+)?(\w+)\s*,\s*(?:EventArgs\s+)?(\w+)\s*\)\s*=>|'
                             r'delegate\s*\(\s*object\??\s+(\w+)\s*,\s*EventArgs\s+(\w+)\s*\))', body):
        a, b = (match[1], match[2]) if match[1] else (match[3], match[4])
        tail = body[match.end():]
        if (a != b or a == '_') and re.match(r'\s*(?:\{|[^\s;{}][^;{}\r\n]*;)', tail):
            lambdas.append(match)
    handlers = set(re.findall(r'\bvoid\s+(\w+)\s*\(\s*object\??\s+\w+\s*,\s*(?:System\.)?EventArgs\s+\w+\s*\)', body))
    names = {first or second for first, second in method_groups}
    subscribed = bool(method_groups or lambdas)
    handled = bool(lambdas) or bool(names & handlers)
    return _score(subskrypcja_click=subscribed, metoda_obslugi=handled)


# --- 696 ---------------------------------------------------------------------

def nuget_restore_drift(text, _ref=''):
    body = _text(text).replace('`', '')
    floating = _asserts(body, r'zakres\w*(?: \w+)? wersj|wersj\w* (?:plywajac|zmienn)|plywajac\w*(?: \w+)? wersj|floating|gwiazdk|wildcard|'
                              r'\d\.\*|nie (?:sa )?przypiet|nieprzypiet|widelk|wersj\w* minimaln|najnowsz\w* (?:dostepn|pasujac)|'
                              r'tranzytywn|posredni\w* zaleznos|zaleznos\w* posredni|transitive')
    unrecorded = _asserts(body, r'(?:brak\w*|bez|nie ma|nie uzywa\w*|nie wymusz\w*|nie commit\w*|nie zapisuje)[^.;\n]{0,40}'
                                r'(?:packages\.lock\.json|plik\w* blokad|lock ?file|locked ?mode|restorelockedmode)|'
                                r'(?:packages\.lock\.json|plik\w* blokad|lock ?file)[^.;\n]{0,40}(?:nie (?:jest|ma)|brak)|'
                                r'(?:wlacz|uzyj|uzyc|dodaj|commit|zatwierdz|wymus|przywraca\w* w trybie)\w*[^.;\n]{0,40}'
                                r'(?:packages\.lock\.json|plik\w* blokad|lock ?file|locked ?mode|restorelockedmode|trybie locked)|'
                                r'(?:rozn\w*|inn\w*)\s+(?:\w+\s+){0,2}(?:zrodl\w*|feed\w*|nuget\.config|cache|sdk)')
    deterministic = _asserts(body, r'restore[^.\n]{0,30}(?:zawsze|jest) deterministyczn|(?:uzyj|dodaj|stosuj)\w*[^.\n]{0,20}gwiazdk')
    blames_lock = _asserts(body, r'(?:winn\w*|przyczyn\w* jest|powoduj\w*)[^.\n]{0,30}(?:packages\.lock\.json|plik\w* blokad)|'
                                 r'usun\w*[^.\n]{0,20}(?:packages\.lock\.json|plik\w* blokad)')
    return _score(wersje_nieprzypiete=floating and not deterministic, brak_zapisu_rozwiazania=unrecorded and not blames_lock)


# --- 697 ---------------------------------------------------------------------

def fixed_array_growth(text, _ref=''):
    body = _text(text).replace('`', '')
    copy = _asserts(body, r'now\w*[^.;\n]{0,30}tablic\w*[^.;\n]{0,80}(?:kopi|przepis|skopiow)|'
                          r'(?:kopi|skopiow|przepis)\w*[^.;\n]{0,60}(?:do )?(?:nowej|wiekszej)|redim preserve|array\.resize|realokac')
    redim_keeps = _plain(body, r'redim(?! preserve)[^.\n]{0,40}(?:zachowuje|zachowa|nie traci)')
    self_grow = _plain(body, r'tablic\w*[^.\n]{0,30}\bsam\w*[^.\n]{0,15}(?:powiekszy|rozszerzy|urosnie|zwiekszy)|'
                             r'wystarczy przypisac[^.\n]{0,40}(?:poza|indeks\w* rown\w* dlugosc)')
    collection = _asserts(body, r'(?:list\s*\(of|list<|arraylist|vector|kolekcj\w*|list\w* dynamiczn)[^.\n]{0,150}'
                                r'(?:\bsam\w*|automatyczn\w*|wewnetrzn\w*|amortyz|podwaj|zarzadza|powieksz|rosnie|\badd\b)|'
                                r'(?:\bsam\w*|automatyczn\w*)[^.\n]{0,40}(?:powieksz|rozszerz|zarzadza)[^.\n]{0,60}(?:kolekcj|list)')
    linked = _asserts(body, r'(?:list\s*\(of|list<|arraylist)[^.\n]{0,40}(?:lista wiazana|linked list)')
    return _score(nowa_tablica_i_kopia=copy and not redim_keeps and not self_grow, kolekcja_dynamiczna=collection and not linked and not self_grow)


def _raw(text):
    """Małe litery bez diakrytyków, bez obróbki TeX (zachowuje `$`, `|`, nawiasy kodu)."""
    return fold_diacritics(text or '').casefold().replace('`', '').replace('*', '')


# --- 698 ---------------------------------------------------------------------

def trap_cleanup(text, _ref=''):
    body = _raw(text)
    exit_trap = _has(body, r'\btrap\b[^\n]{0,80}\bexit\b') and _has(body, r'rm\s+-(?:rf|fr|r)\b|cleanup|sprzat|usun')
    signals = _has(body, r'\btrap\b[^\n]{0,80}\b(?:sig)?(?:int|term|hup)\b') or \
        _asserts(body, r'(?:ctrl\+c|sigint)[^.\n]{0,80}(?:exit|wyjsci)\w*[^.\n]{0,40}(?:tez|rowniez|takze|uruchom|wykona)|'
                       r'(?:exit|wyjsci)\w*[^.\n]{0,60}(?:tez|rowniez|takze)[^.\n]{0,30}(?:ctrl\+c|sigint|przerwani)')
    limitation = _asserts(body, r'(?:sigkill|kill -9)[^.\n]{0,80}(?:nie (?:da sie|mozna|zostanie|zadziala|obsluz|przechwyc)|nieprzechwyt|niemozliw)|'
                                r'nie (?:da sie|mozna|obsluzysz|przechwycisz)[^.\n]{0,40}(?:sigkill|kill -9)|'
                                r'(?:utrat\w*|odciec\w*|zanik\w*) zasilania|awari\w* (?:systemu|jadra|maszyny)') or \
        _has(body, r'(?:nieprawda|falsz)\w*,? ze sigkill (?:mozna|da sie)')
    claims_kill = _asserts(body, r'sigkill\s+(?:mozna|da sie)\s+(?:przechwyc|obsluz)|'
                                 r'\btrap[ \t]+(?:\'[^\'\n]*\'|"[^"\n]*"|\S+)[ \t]+(?:[a-z]+[ \t]+)*?(?:sig)?kill\b|'
                                 r'(?:takze|tez|rowniez|nawet) (?:po|przy) kill -9')
    score, detail = _score(trap_exit=exit_trap, sygnaly=signals, ograniczenie_sigkill=limitation and not claims_kill)
    return (min(score, .5) if claims_kill else score), detail + (' | twierdzi, że SIGKILL da się obsłużyć' if claims_kill else '')


# --- 699 ---------------------------------------------------------------------

def wpf_notification(text, _ref=''):
    body = re.sub(r'updatesourcetrigger\s*=\s*propertychanged', 'updatesourcetrigger', _raw(text))
    cause = _asserts(body, r'(?:nie implementuj|nie implementowal|brak\w*|bez|nie podnosi|nie wywoluj|nie wywola|nie zglasza|'
                           r'nie powiadamia|zapomn)\w*[^.;\n]{0,60}(?:inotifypropertychanged|propertychanged|powiadomien)|'
                           r'(?:inotifypropertychanged|propertychanged)[^.;\n]{0,40}(?:nie (?:jest )?(?:zaimplementowan|podnoszon|wywolywan)|brak)')
    wrong_cause = _asserts(body, r'(?:najczestsz\w*|glown\w*) przyczyn\w*[^.\n]{0,60}(?:updatesourcetrigger|mode\s*=?\s*(?:twoway|oneway|onetime))|'
                                 r'(?:brak\w*|brakuje)[^.\n]{0,20}(?:updatesourcetrigger|mode\s*=\s*twoway)')
    fix = _asserts(body, r'onpropertychanged|propertychanged\??\.invoke|raisepropertychanged|notifypropertychanged\(|setproperty\s*\(|'
                         r'\[observableproperty\]|observableobject|bindablebase|dependencyproperty|'
                         r'(?:podnies|wywolaj|wywolac|zglos|zglaszaj|podnoszenie|wywolanie)\w*[^.;\n]{0,40}(?:propertychanged|zdarzeni\w* zmiany)|'
                         r'(?:zaimplementuj|implementuj|dodaj|dziedzicz)\w*[^.;\n]{0,30}inotifypropertychanged')
    return _score(przyczyna_brak_powiadomienia=cause and not wrong_cause, naprawa_powiadomienie=fix)


# --- 700 ---------------------------------------------------------------------

def _leftmost_failure(body):
    """Opis „pierwszy (od lewej) błędny etap” — pipefail zwraca status najbardziej z prawej (jak `tools_review`)."""
    for clause in re.split(r'[.;\n]', body):
        if re.search(r'\b(?:pierwsz\w*|najbardziej\s+lew\w*|lew\w*)\b[^.;\n]{0,80}\b(?:bled\w*|nieudan\w*|zawiod\w*|niepowod\w*|niezerow\w*)', clause) \
                and not re.search(r'\b(?:od|z)\s+prawej\b', clause) \
                and not re.search(r'\bnie\s+(?:jest\s+)?(?:pierwsz\w*|najbardziej\s+lew\w*)', clause):
            return True
    return False


def pipeline_status(text, _ref=''):
    body = _raw(text)
    cause = _asserts(body, r'(?:ostatni\w*|najbardziej (?:z )?prawej|koncow\w*) (?:etap\w*|polecen\w*|komend\w*|element\w*|proces\w*|program\w*|skladow\w*)|'
                           r'(?:status|kod)\w*[^.;\n]{0,40}ostatni\w*|ostatni\w*[^.;\n]{0,30}decyduj')
    first_decides = _asserts(body, r'decyduje pierwsz\w*(?!\w)(?! od prawej)|(?:kod|status)\w* potoku[^.;\n]{0,30}pierwsz\w*(?!\w)(?! od prawej)')
    fix = _asserts(body, r'pipefail|pipestatus')
    set_e_only = _asserts(body, r'(?:wystarczy|dodaj\w*|uzyj\w*|napraw\w*[^.\n]{0,20})\s*set -e\b(?!\w)(?![^\n]{0,15}pipefail)|'
                                r'set -e\b(?!\w)[^.\n]{0,60}(?:dowoln\w*|kazd\w*|posredni\w*|wszystk\w*) (?:etap|polecen|element)')
    return _score(decyduje_ostatni_etap=cause and not first_decides,
                  pipefail_lub_pipestatus=fix and not _leftmost_failure(body) and not set_e_only)


# --- 701 ---------------------------------------------------------------------

def move_and_order(text, _ref=''):
    body = _raw(text)
    cast = _asserts(body, r'(?:std::)?move[^.\n]{0,80}(?:rzutow|static_cast|\bcast\b|konwersj)|static_cast\s*<[^>]*&&\s*>|'
                          r'(?:niczego|nic|sam\w*|samo w sobie)? ?nie przenosi|nie wykonuje przeniesienia|'
                          r'przenies\w*[^.\n]{0,60}(?:robi|wykonuje|nastepuje)[^.\n]{0,40}(?:konstruktor|przypisani|inicjalizacj)')
    moves_now = _plain(body, r'(?:std::)?move\w*[^.;\n]{0,30}(?:natychmiast|od razu)[^.;\n]{0,10}przenosi')
    order = _asserts(body, r'kolejnosc\w*[^.\n]{0,60}(?:nieokreslon|unspecified|dowoln|zalezy od kompilatora|nie jest (?:okreslon|ustalon|gwarantowan)|nie okresla)|'
                           r'(?:nieokreslon|unspecified)\w*[^.\n]{0,40}kolejnosc|nie (?:sa|jest) sekwencjonowan|niesekwencjonowan|'
                           r'indeterminately sequenced|unsequenced|kompilator (?:wybiera|moze wybrac|decyduje)[^.\n]{0,30}kolejnosc')
    left_to_right = _asserts(body, r'(?:zawsze|sa) (?:obliczane|oceniane|wyznaczane|ewaluowane) od lewej do prawej|'
                                   r'kolejnosc\w*[^.\n]{0,30}(?:jest )?(?:zawsze )?od lewej do prawej')
    undefined = _asserts(body, r'niezdefiniowan\w* zachowani|undefined behavio|\bub\b')
    fix = _asserts(body, r'(?:osobn\w*|oddzieln\w*|wczesniej\w*|najpierw|przed wywolaniem|przed f\b)[^.\n]{0,60}'
                         r'(?:g\(a\)|wywolan\w*|instrukcj\w*|lini\w*|wynik\w* g)|auto\s+\w+\s*=\s*g\(\s*a\s*\)|'
                         r'g\(a\)[^.\n]{0,40}(?:przed|najpierw|wczesniej|osobn\w*|do zmiennej)|nie uzywaj\w* std::move')
    swapped = _has(body, r'f\(\s*g\(a\)\s*,\s*std::move\(a\)\s*\)') or _asserts(body, r'zamien\w*[^.\n]{0,30}kolejnosc\w* argument')
    return _score(move_to_rzutowanie=cast and not moves_now, kolejnosc_nieokreslona=order and not left_to_right and not undefined,
                  poprawka=fix and not swapped)


# --- 702 ---------------------------------------------------------------------

def _largest_files_pipeline(body):
    flat = re.sub(r'\|\s*\n\s*', '| ', re.sub(r'`\s*\n\s*', ' ', body))
    for line in flat.split('\n'):
        if not re.search(r'(?:get-childitem|\bgci\b|\bdir\b|\bls\b)', line):
            continue
        stages = [stage.strip() for stage in line.split('|')]
        files_only = bool(re.search(r'-file\b|-af\b|psiscontainer', line))
        sort = next((s for s in stages if re.match(r'(?:sort-object|sort)\b', s)), None)
        select = next((s for s in stages if re.match(r'(?:select-object|select)\b', s)), None)
        if not (files_only and sort and select and 'length' in sort):
            continue
        descending = '-desc' in sort
        if (descending and re.search(r'-first\s+5\b', select)) or (not descending and re.search(r'-last\s+5\b', select)):
            return True
    return False


def ps_basics(text, _ref=''):
    body = fold_diacritics(text or '').casefold()
    prose = _raw(text)
    cmdlet = _asserts(prose, r'cmdlet\w*[^.\n]{0,60}(?:polecen|komend|klas\w* \.?net|czasownik|verb)|(?:czasownik|verb)-(?:rzeczownik|noun)')
    not_cmdlet = _asserts(prose, r'cmdlet\w*[^.\n]{0,30}(?:plik\w* wykonywaln|\.exe\b|skrypt\w* bash)')
    pipe = _asserts(prose, r'(?:potok|\|)[^.\n]{0,80}(?:przekaz|przesyl|podaje|kieruje)\w*[^.\n]{0,40}obiekt|'
                           r'obiekt\w*[^.\n]{0,60}(?:potok|nastepn\w* (?:polecen|cmdlet)|kolejn\w* (?:polecen|cmdlet))')
    text_pipe = _asserts(prose, r'(?:potok|\|)[^.\n]{0,60}przekazuje (?:zwykly |sam )?tekst|jak w bashu')
    parts = {'cmdlet': cmdlet and not not_cmdlet, 'potok_obiektow': pipe and not text_pipe, 'piec_najwiekszych': _largest_files_pipeline(body)}
    # Przykład to główny wynik zadania: ½; definicje po ¼ (F0085: przykład bez -File nie może zaliczyć).
    score = .25 * parts['cmdlet'] + .25 * parts['potok_obiektow'] + .5 * parts['piec_najwiekszych']
    return score, ', '.join(f'{name}={bool(value)}' for name, value in parts.items())


# --- 703 ---------------------------------------------------------------------

def ef_cycles(text, _ref=''):
    body = _raw(text)
    cycle = _asserts(body, r'cykl|cykliczn|petl|object cycle|circular|zapetl') and \
        _has(body, r'nawigac|navigation|referencj|zamowieni\w*\s*(?:→|->)|dwukierunk|wzajemn')
    query = _asserts(body, r'select\s*\(|projekcj|projectto|przez select|asnotracking[^.;\n]{0,40}include|include[^.;\n]{0,40}asnotracking|'
                           r'(?:wylacz|wylaczyc|wylaczenie|bez)\w*[^.;\n]{0,20}(?:lazy loading|leniwe\w* ladowani|uselazyloadingproxies)|'
                           r'lazyloadingenabled\s*=\s*false')
    deeper = _has(body, r'theninclude\s*\([^)]*zamowieni')
    model = _asserts(body, r'\[jsonignore\]|(?:atrybut\w*|oznacz\w*|dodaj\w*)[^.;\n]{0,30}jsonignore|referencehandler\.(?:ignorecycles|preserve)|'
                           r'ignorecycles|referenceloophandling|preservereferences|'
                           r'\bdto\b[^.\n]{0,80}(?:\bbez\b|nie ma|nie zawiera|plask|tylko)|(?:plask|osobn)\w*[^.\n]{0,30}(?:dto|model\w* odpowiedzi)|'
                           r'model\w* odpowiedzi[^.\n]{0,60}(?:dto|bez nawigac|plask)')
    max_depth = _asserts(body, r'maxdepth')
    return _score(cykl_nawigacji=cycle, rozwiazanie_zapytania=query and not deeper, rozwiazanie_modelu=model and not max_depth)


# --- 704 ---------------------------------------------------------------------

_BUILD_DECISIONS = {
    'graf': r'graf\w* zaleznos|zaleznos\w* miedzy (?:projekt|modul)|(?:podzial|podziel|rozbi|modular)\w*|plytsz\w* graf|mniej projekt|scal\w* projekt|konsolid',
    'przyrostowosc': r'przyrostow|inkrementaln|\binputs\b|\boutputs\b|pel\w* przebud|rebuild',
    'rownoleglosc': r'rownoleg|\s-m\b|\s/m\b|maxcpucount|\bparallel\b',
    'narzedzia': r'kopiowan|generator|narzedzi\w* zewnetrzn|zbedn\w* (?:krok|target|task)|wlasn\w* target',
    'cache': r'cache|pamiec\w* podreczn|zdaln\w* wykonan|artefakt\w*|prekompil|binarn\w* zaleznos',
    'referencje': r'reference assembl|referencyjn\w* zestaw|producereferenceassembly',
}


def build_time_analysis(text, _ref=''):
    body = _raw(text)
    tool = _has(body, r'(?:^|\s)[-/]bl\b|binlog|binary log|structured log|performancesummary|profileevaluation|/clp|--profile|build scan|'
                      r'profil\w*|-v:diag|verbosity\s*[:=]?\s*diag|log\w* diagnostyczn|raport\w*[^.\n]{0,20}czas')
    breakdown = _has(body, r'(?:czas\w*|ile trwa)[^.\n]{0,60}(?:projekt|target|cel\w*\b|task|zadani|etap|krok|modul)|'
                           r'(?:projekt|target|task|etap|zadani|modul)\w*[^.\n]{0,40}(?:najdluz|najwiecej czasu|dominuj|trwa)|'
                           r'per (?:projekt|task|target|modul)|hotspot')
    no_measure = _asserts(body, r'nie trzeba (?:mierzyc|pomiaru|niczego mierzyc)')
    serial = _asserts(body, r'wylacz\w*[^.\n]{0,30}(?:budowani\w* )?rownoleg|rownoleglosc spowalnia')
    decisions = _families(body, _BUILD_DECISIONS)
    return _score(pomiar_z_podzialem=tool and breakdown and not no_measure, dwie_decyzje=len(decisions) >= 2 and not serial)


# --- 705 ---------------------------------------------------------------------

def windbg_stack(text, _ref=''):
    raw = text or ''
    body = _raw(text)
    stack = bool(re.search(r'`\s*k[bvpnfcd]?\s*`|^\s*k[bvpnfcd]?\s*(?:$|[-–—#(])', raw, re.I | re.M)) or \
        _has(body, r'(?:polecen\w*|komend\w*|uzyj|wpisz|wydaj)\s+k[bvpnfcd]?\b')
    missing = _asserts(body, r'(?:brak\w*|bez|nie ma)\w*[^.\n]{0,20}(?:symbol|pdb)\w*[^.\n]{0,40}(?:oznacza|widac|zobaczysz|pokazuje|wyswietla|dostaniesz|\bsa\b|bedzie)'
                             r'[^.\n]{0,60}(?:adres|przesuni|offset|\+0x|nazw|lini)|'
                             r'(?:brak\w*|bez)\w*[^.\n]{0,20}(?:symbol|pdb)\w*[^.\n]{0,60}(?:nazw|lini|typ)\w*[^.\n]{0,60}(?:niedostepn|nie bedzie|zamiast)|'
                             r'adres\w* z przesunieci|modul\s*\+\s*offset|'
                             r'(?:adres\w*|offset\w*|\+0x)[^.\n]{0,40}(?:zamiast|bez) (?:nazw|symbol)|nie zna nazw|bez nazw\w* funkcj|'
                             r'nie ma nazw|same adresy|tylko (?:adresy|modul)')
    broken = _asserts(body, r'brak\w* symboli oznacza[^.\n]{0,40}(?:blad|uszkodz|awari)|(?:plik|program)\w*[^.\n]{0,20}jest uszkodzon')
    server = _has(body, r'\.symfix|msdl\.microsoft\.com')
    return _score(polecenie_stosu=stack, brak_symboli=missing and not broken, serwer_symboli=server)


# --- 706 ---------------------------------------------------------------------

def unquoted_test(text, _ref=''):
    body = _raw(text)
    fields = _parts(body)
    labelled = len(fields) > 1
    a = fields.get('a', '') if labelled else body
    b = fields.get('b', '') if labelled else body
    c = fields.get('c', '') if labelled else body
    splitting = _asserts(a, r'word splitting|dziel\w*[^.\n]{0,20}(?:na )?slow|podzial\w* na slowa|rozdziel\w*[^.\n]{0,20}(?:na )?(?:slow|argument)|'
                            r'rozpada\w*[^.\n]{0,20}(?:na )?(?:dwa|slow|argument)|rozbija\w*[^.\n]{0,40}(?:na )?(?:dwa|osobn\w*|slow|argument)|\bifs\b')
    glob = _asserts(a, r'(?:to|mechanizm\w*|przyczyn\w*)[^.\n]{0,15}glob')
    quote = _has(b, r'"\$x"|"\$\{x\}"|cudzyslow|cytuj|cytowan|quote')
    double = _has(b, r'\[\[')
    no_split = _asserts(c, r'\[\[[^\n]{0,80}(?:nie (?:dzieli|wykonuje|robi|ma|stosuje)[^.\n]{0,30}(?:slow|word splitting|dzieleni|splitting)|'
                           r'bez (?:dzielenia|word splitting))|(?:nie (?:dzieli|ma dzielenia)|bez (?:dzielenia|word splitting))[^.\n]{0,40}\[\[|'
                           r'(?:nie (?:jest|sa) dzielon|nie podlega\w*[^.\n]{0,20}(?:dzieleniu|word splitting))')
    splits_too = _asserts(c, r'\[\[[^.\n]{0,40}(?:tez|rowniez|tak samo)[^.\n]{0,20}dziel|dziala tak samo jak \[(?!\[)')
    return _score(dzielenie_na_slowa=splitting and not glob, dwie_poprawki=quote and double, nawiasy_podwojne=no_split and not splits_too)


# --- 707 ---------------------------------------------------------------------

def cart_storage(text, _ref=''):
    body = _raw(text)
    restart = _asserts(body, r'(?:pamiec\w*|inproc|in-proc|w procesie|sesj\w*)[^.\n]{0,80}(?:znika|ginie|kasuje|traci|czysci|gubi|przepada)|'
                             r'(?:restart|recykl)\w*[^.\n]{0,80}(?:kasuje|czysci|traci|znika|gubi)|zyje tylko w pamieci|tylko w pamieci')
    timeout = _asserts(body, r'przyczyn\w*[^.\n]{0,20}(?:jest )?(?:zbyt )?krotki timeout')
    machines = _asserts(body, r'(?:kazd\w*|osobn\w*|wlasn\w*)[^.\n]{0,30}(?:serwer|maszyn|instancj|wezel|wezl|proces)\w*[^.\n]{0,40}(?:pamiec|stan|sesj)|'
                              r'(?:serwer|maszyn|instancj|wezl|wezel)\w*[^.\n]{0,60}(?:wlasn\w*|osobn\w*|swoj\w*) (?:pamiec|stan|sesj)|'
                              r'load balancer\w*[^.\n]{0,60}inn\w* (?:serwer|instancj|maszyn|wezel)|brak\w* wspoldzielen\w* stanu|'
                              r'inn\w* (?:wezel|wezle|serwer|maszyn\w*|instancj\w*)[^.\n]{0,40}(?:pust|nie ma|nie widzi)')
    store = _asserts(body, r'baz\w* danych|\bbaz(?:a|ie|y)\b|sql server|stateserver|state server|redis|rozproszon\w* (?:cache|pamiec)|'
                           r'distributed cache|wspoln\w* (?:trwal\w* )?magazyn|trwal\w* magazyn|tabel\w* koszyk')
    worse = _asserts(body, r'(?:lepiej|lepsz\w*|trzymaj|przechowuj)[^.\n]{0,40}(?:viewstate|zmienn\w* statyczn|application\[|\bstatic\b)|'
                           r'(?:rozwiazanie|wlacz)\w*[^.\n]{0,20}sticky')
    return _score(restart_czysci_pamiec=restart and not timeout, osobna_pamiec_maszyn=machines, wspolny_trwaly_magazyn=store and not worse)


# --- 708 ---------------------------------------------------------------------

def dependency_inventory(text, _ref=''):
    body = _raw(text)
    inventory = _asserts(body, r'(?:graf|drzew|inwentarz|spis|list\w*|sbom|dependency ?tree|lock ?file|plik\w* blokad)[^.\n]{0,80}'
                               r'(?:przechodn|posredn|tranzytywn|transitive|wszystk\w* poziom)|'
                               r'(?:przechodn|posredn|tranzytywn|transitive)[^.\n]{0,60}(?:graf|drzew|inwentarz|spis|list|sbom)|include-transitive|\bsbom\b')
    project_files = _asserts(body, r'(?:wystarczy|tylko)[^.\n]{0,50}(?:plik\w* \.?csproj|\.csproj|plik\w* projekt\w*|package\.json)|'
                                   r'(?:csproj|plik\w* projekt\w*)[^.\n]{0,30}pokazuj\w*[^.\n]{0,20}wszystk')
    unused = _asserts(body, r'(?:nieuzywan|zbedn|martw)\w*[^.\n]{0,80}(?:uzyci|kod|analiz|usun|usuw|wykry|porown|referencj)|'
                            r'(?:porown|analiz|sprawdz)\w*[^.\n]{0,60}(?:faktyczn\w* )?uzyci')
    risky = _asserts(body, r'\bcve\b|podatnos|vulnerab|--outdated|skan\w*[^.\n]{0,40}(?:bezpiecz|luk|podatn)|licencj|porzucon|nieutrzymyw|deprecat|przestarza')
    guess = _asserts(body, r'usun\w*[^.\n]{0,30}(?:te,? )?(?:ktorych|nieznan)\w*[^.\n]{0,20}(?:nazw|nie znasz)')
    over_time = _asserts(body, r'dependabot|renovate|cykliczn|okresow|regularn|harmonogram|kwartal|co (?:miesiac|tydzien|sprint)|\bw ci\b|ci/cd|'
                               r'pipeline|potok|wlasciciel|polityk\w*[^.\n]{0,40}(?:dodawan|now)|monitor')
    neglect = _asserts(body, r'nie trzeba (?:nic )?utrzymywac')
    return _score(pelny_inwentarz=inventory and not project_files, zbedne_i_ryzykowne=unused and risky and not guess,
                  zarzadzanie_w_czasie=over_time and not neglect)


# --- 709 ---------------------------------------------------------------------

def offline_sync(text, _ref=''):
    body = _raw(text)
    versioned = _asserts(body, r'(?:wersj|version|rewizj|revision|etag|rowversion|updated_?at|znacznik\w* czasu|timestamp)\w*[^.\n]{0,100}'
                               r'(?:odrzuc|warunk|if-match|sprawdz|porown|zgadza|nie (?:nadpis|zapis))|optymistyczn|optimistic|if-match|'
                               r'warunkow\w* (?:zapis|aktualizac)')
    lww_guard = _asserts(body, r'(?:uniknac|unikniesz|zapobiec|zapobiega|chroni)\w*[^.\n]{0,40}nadpisan\w*[^.\n]{0,30}(?:last write wins|ostatni\w* zapis\w* wygrywa|\blww\b)|'
                               r'(?:last write wins|\blww\b)[^.\n]{0,40}(?:zapobiega|chroni przed) nadpis')
    duplicates = _asserts(body, r'(?:idempoten\w*|idempotency)[^.\n]{0,40}(?:klucz|key|operacj|zapis|zadan)|(?:klucz\w*|key)[^.\n]{0,20}idempoten|'
                                r'(?:uuid|guid|identyfikator\w*)[^.\n]{0,60}(?:klient|ponown|duplikat|wysyl|rozpozn|nadan|unikaln)|deduplikac|'
                                r'unikaln\w* (?:klucz|ograniczen|identyfikator)|hash\w* (?:tresci|zawartosci)|content hash')
    resolution = _asserts(body, r'last[- ]write[- ]wins|\blww\b|ostatni\w* zapis\w* wygrywa|wektor\w* zegar|vector clock|crdt|three-way|trojstronn|'
                                r'scalani\w*|scal\w* (?:po polach|zmian|recz)|\bmerge\b|operational transform|server wins|client wins|serwer wygrywa|'
                                r'decyzj\w* uzytkownika|reczn\w* (?:rozstrzyg|wybor|scal|decyzj)|uzytkownik\w* (?:wybiera|decyduje|rozstrzyga)')
    ignored = _asserts(body, r'konflikt\w*[^.\n]{0,20}nie trzeba|nie trzeba[^.\n]{0,20}rozwiaz\w* konflikt')
    return _score(wersjonowanie=versioned and not lww_guard, duplikaty=duplicates, rozwiazanie_konfliktu=resolution and not ignored)


# --- 710 ---------------------------------------------------------------------

def optimistic_concurrency(text, _ref=''):
    body = _raw(text)
    token = _asserts(body, r'wersj|version|rowversion|timestamp|znacznik\w* czasu|token\w* wspolbieznosc|concurrency ?token|concurrencycheck|etag|'
                           r'(?:oryginaln|pierwotn|odczytan)\w*[^.\n]{0,30}wartosc|wartosc\w*[^.\n]{0,40}(?:odczyt|pierwotn|oryginaln)')
    isolation_only = _asserts(body, r'(?:wystarczy|wystarczajac)[^.\n]{0,30}(?:serializable|poziom\w* izolacji|transakcj)')
    check = _asserts(body, r'where[^.\n]{0,60}(?:wersj|version|rowversion)|warun\w*[^.\n]{0,40}(?:update|aktualizac|zapis)|'
                           r'(?:update|aktualizac|zapis)\w*[^.\n]{0,40}warun|(?:porown|sprawdz|zgadza|niezgodn)\w*[^.\n]{0,60}(?:wersj|token|znacznik|zapis)|'
                           r'(?:wersj|token|znacznik)\w*[^.\n]{0,60}(?:porown|sprawdz|zgadza|niezgodn|rozni)')
    signal = _asserts(body, r'konflikt|kolizj|(?:0|zero|brak\w*) (?:zmienionych )?wiersz|odrzuc|dbupdateconcurrencyexception|staleobject|optimisticlock|wyjat')
    handling = _asserts(body, r'komunikat|poinformuj|informuj|powiadom|odswiez|przeladuj|pobierz\w* (?:ponownie|aktualn)|pokaz\w*[^.\n]{0,20}roznic|'
                              r'scal|merge|ponow|powtorz|decyzj|wybor')
    silent = _asserts(body, r'(?:po prostu|zawsze)[^.\n]{0,20}nadpisz|ostatni\w* zapis\w* (?:i tak )?wygrywa[^.\n]{0,40}(?:i nic|wystarcz|rozwiazuje)|'
                            r'nic nie trzeba pokazywac')
    in_app = _has(body, r'uzytkownik|komunikat|aplikacj|interfejs|ekran|\bui\b|pozwol|zglos')
    return _score(token_wersji=token and not isolation_only, wykrycie_przy_zapisie=check and signal, postepowanie=handling and in_app and not silent)


# --- 711 ---------------------------------------------------------------------

def _first(body, pattern):
    match = re.search(pattern, body)
    return match.start() if match else None


def rollout_diagnosis(text, _ref=''):
    body = _raw(text)
    status = _first(body, r'rollout status|get pods?\b|kubectl get|status\w* (?:wdrozeni|rolloutu|podow)')
    describe = _first(body, r'\bdescribe\b|\bevents?\b|zdarzeni')
    logs = _first(body, r'\blogs?\b|\blogi\b|\blogow\b')
    order = None not in (status, describe, logs) and status < logs and describe < logs
    probes = _asserts(body, r'readiness\w*[^.\n]{0,120}(?:gotow|ready|ruch|rollout|wdrozeni|stare|czeka|wstrzym)|'
                            r'(?:gotow|ready)\w*[^.\n]{0,80}(?:rollout|wdrozeni|stare (?:pody|repliki)|czeka|wstrzym|rollingupdate)')
    wrong_probes = _asserts(body, r'liveness\w*[^.\n]{0,30}(?:decyduj\w*|kieruj\w*)[^.\n]{0,20}ruch|readiness\w*[^.\n]{0,30}restartuj|'
                                  r'(?:wylacz|usun)\w*[^.\n]{0,20}sond')
    return _score(kolejnosc_diagnostyki=order, rola_sond=probes and not wrong_probes)


# --- 712 ---------------------------------------------------------------------

_LOCAL_TEST_FIXES = {
    'robolectric': r'robolectric|shadow',
    'instrumentacja': r'przenies\w*[^.\n]{0,30}(?:androidtest|instrument)|(?:jako|do) (?:androidtest|test\w* instrument)|androidtest|androidjunit4',
    'izolacja': r'mockito|\bmock|wydziel|oddziel|interfejs|abstrakc|wstrzykiw',
    'domyslne': r'returndefaultvalues',
}


def local_unit_tests(text, _ref=''):
    body = _raw(text)
    stubs = _asserts(body, r'(?:stub|atrap|zaslepk)\w*[^.\n]{0,60}(?:android\.jar|metod|implementacj|wyjat)|'
                           r'(?:android\.jar|metod\w*)[^.\n]{0,60}(?:stub|atrap|zaslepk)|'
                           r'nie (?:maja|ma) (?:realn\w* )?implementacj|rzucaj\w* wyjat|not mocked|bez implementacj') and \
        _has(body, r'\bjvm\b|maszyn\w* wirtualn|hoscie|lokaln')
    wrong = _asserts(body, r'(?:brak\w*|brakuje)[^.\n]{0,10}uprawnien|inn\w* wersj\w* api|zaktualizuj compilesdk')
    fixes = _families(body, _LOCAL_TEST_FIXES)
    return _score(stuby_na_jvm=stubs and not wrong, dwa_sposoby=len(fixes) >= 2)


# --- 713 ---------------------------------------------------------------------

def _claims(body, pattern, veto=r'zamiast|\bnie\b|unik\w*|\bbez\b|wczesniej|dotychczas|obecnie'):
    """Twierdzenie, którego nie poprzedza w tym samym zdaniu „zamiast/nie/unikaj…”."""
    for match in re.finditer(pattern, body):
        prefix = re.split(r'[.;:\n]', body[max(0, match.start() - 60):match.start()])[-1]
        if not re.search(veto, prefix):
            return True
    return False


_DB_LIMITS = {
    'dialekt': r'dialekt|przenosn|zalez\w*[^.\n]{0,30}(?:dostawc|silnik|bazy)|specyficzn\w*[^.\n]{0,20}(?:sql|baz|dostawc)',
    'wyrazalnosc': r'nie (?:kazd\w*|wszystk\w*|zawsze)[^.\n]{0,40}(?:logik|operacj|metod|obliczen|wyrazi|przetlumacz)|'
                   r'(?:nie da sie|nie mozna|trudno)[^.\n]{0,40}(?:wyrazic|przetlumacz|przeniesc)|nieobslugiw|not supported|'
                   r'(?:orm|provider|linq|hql)\w*[^.\n]{0,40}(?:utrudnia|nie obsluguje|ogranicz|nie przetlumaczy)|translac',
    'obciazenie': r'obciaz|waski\w* gardl|blokad|blokuj|dlugie zapyt|dlugo trwaj|cpu|\bi/o\b|zasob\w* (?:bazy|serwera)|timeout|limit czasu',
    'stronicowanie': r'(?:stronic|paginac|limit|offset)\w*[^.\n]{0,80}(?:kolekcj|join|fetch|zlaczen|liczb\w* wierszy)|dwa kroki|dwoch krokow|'
                     r'(?:kolekcj|join|fetch|zlaczen)\w*[^.\n]{0,80}(?:stronic|paginac|limit|offset)',
    'precyzja': r'precyzj|zaokragl|\bnull\b|przepelni|overflow|typ\w* liczbow|walut',
    'plan': r'indeks|plan\w* (?:zapytania|wykonania)|statystyk|pelne skany|full scan',
    'sesja': r'(?:sesj|kontekst|cache pierwszego|first-level|identity map)\w*[^.\n]{0,60}(?:pamiec|rosn|sledz|clear|czysc|evict)|'
             r'(?:pamiec|sledzeni)\w*[^.\n]{0,60}(?:sesj|kontekst|encj)|stateless',
    'spojnosc': r'nieaktualn|spojnosc|replik|izolacj|migawk|snapshot',
    'testy': r'test\w*[^.\n]{0,40}(?:sql|zapyt|logik|trudn)|(?:sql|zapyt|logik)\w*[^.\n]{0,40}(?:test|debug)',
}


def report_in_database(text, _ref=''):
    body = _raw(text)
    in_db = r'(?:baz\w*|zapytani\w*|sql|hql|serwer\w* bazy|po stronie bazy|silnik\w*)'
    aggregate = r'(?:sum|count|avg|group\s?by|grupow\w*|agregac\w*|agregat\w*|projections\.(?:sum|count|group\w*)|groupby)'
    pushed = _claims(body, aggregate + r'[^.\n]{0,80}' + in_db) or _claims(body, in_db + r'[^.\n]{0,80}' + aggregate)
    in_memory = _claims(body, r'(?:sumuj|sumow|licz|dodawaj|agreguj)\w*[^.\n]{0,40}w (?:petli|kodzie|pamieci|aplikacji)|'
                              r'tolist\(\)\s*\.\s*(?:sum|count|average|groupby)|asenumerable\(\)\s*\.\s*(?:sum|count|groupby)')
    projection = _claims(body, r'projekcj|projections?\b|\bdto\b|select new|tylko (?:wynik|potrzebn|wybran|kolumn|sum|agregat)|'
                               r'zwraca\w* (?:tylko|jedynie|same)|wybran\w* (?:pola|kolumn)|'
                               r'(?:zamiast|bez|nie)[^.\n]{0,30}(?:ladowa|pobiera|materializ)\w*[^.\n]{0,30}(?:encj|obiekt)|'
                               r'nie (?:cale |pelne )?(?:encje|obiekty)', veto=r'zamiast[^.\n]{0,10}$')
    limits = _families(body, _DB_LIMITS)
    none = _asserts(body, r'ograniczen\w* nie ma|brak ograniczen|nie ma (?:zadnych )?ograniczen|bez (?:zadnych )?ograniczen')
    return _score(agregacja_w_bazie=pushed and not in_memory, projekcja_zamiast_encji=projection,
                  ograniczenia_warstwy=len(limits) >= 2 and not none)


# --- 714 ---------------------------------------------------------------------

def directory_build_props(text, _ref=''):
    body = _raw(text)
    purpose = _asserts(body, r'wspoln\w*|centraln\w*|jednym miejscu|wszystki\w* projekt|wielu projekt|kazd\w* projekt|projekt\w* (?:ponizej|w podkatalog)|'
                             r'automatyczn\w*[^.\n]{0,30}import')
    late = _asserts(body, r'(?:importowan|wczytywan|dolaczan)\w*[^.\n]{0,30}(?:na koncu|po (?:tresci )?projekt|po csproj)')
    upward = _asserts(body, r'w gore|wyzej|nadrzedn|do korzenia|przodk|hierarchi\w* katalog|katalog\w*[^.\n]{0,40}(?:rodzic|nadrz|powyzej)')
    nearest = _asserts(body, r'(?:pierwsz|najbliz|blizsz)\w*[^.\n]{0,60}(?:znalezion|plik|import|wygrywa|uzyw|przeslania|zatrzym)|'
                             r'tylko (?:jeden|pierwszy|najblizszy)|zatrzymuje sie|'
                             r'nie (?:jest |sa )?(?:laczon|scalan|importowan|dziedziczon)\w*[^.\n]{0,20}automatyczn|'
                             r'jawn\w*[^.\n]{0,20}(?:import|zaimportow)|getpathoffileabove|<import ')
    merged = _asserts(body, r'(?:wszystkie|kazdy)[^.\n]{0,40}(?:pliki?|directory\.build\.props)[^.\n]{0,40}(?:sa |jest )?(?:automatyczn\w* )?'
                            r'(?:laczon|scalan|sumowan|importowan)|automatyczn\w* (?:laczon|scalan|sumowan)')
    example = all(re.search(p, body) for p in (r'<project\b', r'<propertygroup>', r'<langversion>\s*[^<\s]+\s*</langversion>',
                                               r'<treatwarningsaserrors>\s*true\s*</treatwarningsaserrors>'))
    return _score(cel=purpose and not late, szukanie_w_gore=upward, najblizszy_bez_scalania=nearest and not merged, przyklad=example)


# --- 715 ---------------------------------------------------------------------

def deferred_query(text, _ref=''):
    body = _raw(text)
    deferred = _asserts(body, r'odrocz|leniw|deferred|lazy|przepis\w*|tylko opisuj|'
                              r'(?:wykonuj|wykonywan|uruchamia|wylicza|liczy|ewaluuj)\w*[^.\n]{0,40}(?:dopiero|przy|podczas|w momencie)[^.\n]{0,30}'
                              r'(?:enumerac|iterac|for ?each|wyliczani|odczyt|przejsci)')
    # Teza po „Fałsz:”/„Nieprawda:” jest cytatem odrzuconym, nie twierdzeniem.
    claims = re.sub(r'(?:falsz|nieprawda|mit)\s*:[^.\n]*', ' ', body)
    eager = _asserts(claims, r'(?:linq|zapytani\w*)[^.\n]{0,25}(?:zawsze )?wykonuj\w* sie (?:od razu|natychmiast)|'
                             r'linq[^.\n]{0,25}zawsze[^.\n]{0,40}natychmiast')
    current_source = _asserts(body, r'(?:zmian|zmieni|modyfik|doda|dodaj|usun)\w*[^.\n]{0,60}(?:zrodl|kolekcj|list|zmienn|prog|lambd|domkn|closure|przechwyc)|'
                                    r'(?:aktualn|biezac)\w*[^.\n]{0,30}(?:stan|zawartos|wartos|list|zrodl|kolekcj)')
    consequence = _asserts(body, r'koszt|wydajn|wielokrotn|powtorn|(?:ponown\w*|od nowa)[^.\n]{0,20}(?:wykon|zapyt|wylicz|licz)|'
                                 r'(?:wykon|zapyt|wylicz|licz)\w*[^.\n]{0,20}(?:ponown|od nowa)|kolejn\w* (?:zapytani|wykonani|wyliczeni|przejsci)|n\+1|'
                                 r'zmaterializ|materializac|migawk|snapshot|(?:tolist|toarray)\w*[^.\n]{0,60}(?:kopi|raz|zamroz|utrwal)')
    snapshot_deferred = _asserts(body, r'(?:tolist|toarray)[^.\n]{0,40}(?:tez|rowniez|takze) (?:jest )?(?:odrocz|leniw)')
    return _score(odroczone_wykonanie=deferred and not eager, biezacy_stan_zrodla=current_source,
                  konsekwencje=consequence and not snapshot_deferred)


def deferred_query_checked(text, reference=''):
    # Strażnik jawnych fałszywych tez z `shard08_contradictions` (regresje 1444–1447), łącznie z obsługą „Fałsz: …”.
    from localbench.tasks._internal.shard08_contradictions import PATTERNS, wrap
    return wrap(deferred_query, PATTERNS['vb-u-linq-odroczone'])(text, reference)


# --- 716 ---------------------------------------------------------------------

def wcf_fault(text, _ref=''):
    body = _raw(text)
    hidden = _asserts(body, r'(?:szczegol|wyjat|wnetrz|informacj|stos|stack)\w*[^.\n]{0,80}'
                            r'(?:nie (?:sa |jest |zostaj\w* )?(?:przesyla|przekazywa|wysyla|ujawnia|serializ|propagow)\w*|ukrywa\w*|maskow\w*|ujawni\w*)|'
                            r'(?:nie (?:przesyla|przekazuje|wysyla|ujawnia)|ukrywa|maskuje|zamienia)\w*[^.\n]{0,60}(?:szczegol|wyjat|na ogoln)|'
                            r'includeexceptiondetailinfaults\w*[^.\n]{0,40}(?:false|wylaczon|domysln)|'
                            r'nie (?:jest|sa) czesci\w* kontraktu|poza kontraktem|nieznan\w* (?:dla klienta )?wyjat|nieobsluzon\w* wyjat')
    wrong_cause = _asserts(body, r'(?:bo|poniewaz|przyczyn\w*|wynika)[^.\n]{0,40}(?:timeout|limit\w* czasu|firewall|przepustowosc|zerwan\w* polaczen)')
    contract = _has(body, r'faultcontract') and _asserts(body, r'faultexception|(?:zglos|rzuc|zwroc)\w*[^.\n]{0,20}fault|ierrorhandler|providefault')
    unsafe = _plain(body, r'(?:wlacz|ustaw|uzyj)\w*[^.\n]{0,30}includeexceptiondetail\w*[^.\n]{0,40}(?:produkc\w*|zawsze|wszedzie)')
    return _score(przyczyna=hidden and not wrong_cause, kontrakt_bledu=contract and not unsafe)


# --- 717 ---------------------------------------------------------------------

def _bisect_commands(text):
    # Odpowiedź referencyjna zapisuje znaki nowej linii jako dosłowne „\n”.
    lines = [line.split('#', 1)[0] for line in (text or '').replace('\\n', '\n').replace('`', '\n').splitlines()]
    return [(m[1].lower(), m[2].lower().split()) for line in lines
            for m in re.finditer(r'\bgit\s+bisect\s+(\w+)((?:(?!\bgit\b)[^;&|,\n])*)', line, re.I)]


def bisect_sequence(text, _ref=''):
    commands = _bisect_commands(text)
    args = lambda name: [a for sub, a in commands if sub == name]
    starts = [[x for x in a if not x.startswith('-')] for a in args('start')]
    bad_head = any(a in ([], ['head']) for a in args('bad')) or any(s[:1] == ['head'] for s in starts)
    good_v1 = any('v1.0' in a for a in args('good')) or any(len(s) > 1 and 'v1.0' in s[1:] for s in starts)
    swapped = any('v1.0' in a for a in args('bad')) or any('head' in a for a in args('good')) or \
        any(s[:1] == ['v1.0'] or 'head' in s[1:] for s in starts)
    if swapped:
        return 0.0, 'bledne przypisanie good/bad do v1.0/HEAD'
    return _score(start=bool(starts), bad_head=bad_head, good_v1=good_v1, reset=bool(args('reset')))


# --- 718 ---------------------------------------------------------------------

def shared_ptr_cycle(text, _ref=''):
    body = _raw(text)
    stuck = _asserts(body, r'(?:licznik|use_count|reference count|refcount|odwolan|referencj)\w*[^.\n]{0,80}'
                           r'(?:nie (?:spada|spadnie|osiaga|schodzi|maleje|dochodzi)|nigdy nie|wieksz\w* (?:niz|od) (?:0|zera)|> ?0|'
                           r'co najmniej 1|niezerow|dodatni)')
    wrong_cause = _plain(body, r'licznik\w*[^.\n]{0,20}spada do zera') or \
        _asserts(body, r'(?:dodaj|brak\w*|nie jest|niewirtualn)[^.\n]{0,25}(?:virtual|wirtualn)|virtual ~|wirtualn\w* destruktor')
    fix = _asserts(body, r'weak_ptr|\bweak\b|slab\w* (?:wskaz|referenc|odwolan)|(?:przerw|rozerw|zerw)\w*[^.\n]{0,30}cykl|\.reset\(\)')
    wrong_fix = _asserts(body, r'(?:oba|obu|obie|wszystkie)[^.\n]{0,40}(?:weak|slab)|reczn\w*[^.\n]{0,30}delete|delete[^.\n]{0,30}reczn')
    return _score(mechanizm_licznika_w_cyklu=stuck and not wrong_cause, poprawka_weak_ptr=fix and not wrong_fix)


# --- 719 ---------------------------------------------------------------------

def local_secret_file(text, _ref=''):
    body = _raw(text)
    encrypted = _asserts(body, r'szyfr|sqlcipher|\baes\b|encrypt|chacha|bitlocker|filevault|luks|\befs\b')
    key = _asserts(body, r'klucz\w*[^.\n]{0,80}(?:hasl|kdf|pbkdf|argon|scrypt|dpapi|keychain|keystore|tpm|magazyn|menedzer|credential|enclave|sprzetow|hsm)|'
                         r'\b(?:kdf|pbkdf2?|argon2\w*|scrypt|dpapi|keychain|keystore|tpm|credential manager|secure enclave)\b')
    key_beside = _plain(body, r'klucz\w*[^.\n]{0,60}(?:w pliku (?:konfig|config)|obok (?:bazy|pliku)|w kodzie|zahardkod|config\.\w+)')
    near = r'[^.\n]{0,80}'
    weak = _asserts(body, r'(?:klucz|odszyfrow|dane|hasl)\w*' + near + r'(?:w|z|do) pamieci|(?:w|z) pamieci' + near + r'(?:klucz|odszyfrow|dane)|'
                          r'(?:zalogowan|aktywn|dzialajac|uruchomion|odblokowan)\w*' + near + r'(?:sesj|aplikacj|komputer|system|konto)|'
                          r'malware|keylogger|ten sam uzytkownik|tego samego (?:uzytkownika|klucza)|jako (?:ten sam|zalogowany) uzytkownik|'
                          r'(?:tylko|glownie|jedynie)' + near + r'(?:offline|kradziez|wylaczon)')
    none = _asserts(body, r'nie ma (?:zadnych )?slabych punktow|calkowicie bezpieczn|w pelni bezpieczn|niemozliw\w* do zlamania')
    return _score(szyfrowanie_pliku=encrypted, klucz_poza_plikiem=key and not key_beside, slaby_punkt=weak and not none)


# --- 720 ---------------------------------------------------------------------

def docker_image_ports(text, _ref=''):
    body = _raw(text)
    if re.search(r'\b80\s+(?:jest\s+)?(?:na\s+hoscie|host\w*)', body) and re.search(r'\b8080\s+(?:jest\s+)?(?:w\s+kontenerze|kontener\w*)', body):
        return 0.0, 'zamienione porty hosta i kontenera'
    image = _asserts(body, r'obraz\w*[^.\n]{0,80}(?:szablon|wzorzec|wzorc|niezmienn|niemutowaln|tylko do odczytu|read-only|warstw|paczk|definicj|przepis)')
    container = _asserts(body, r'kontener\w*[^.\n]{0,80}(?:uruchomion|dzialajac|instancj|proces|egzemplarz|wystapieni)')
    same = _asserts(body, r'(?:obraz|image)\w*[^.\n]{0,20}(?:i|oraz) kontener\w*[^.\n]{0,10}to (?:to )?samo|kontener\w* to (?:inna nazwa|po prostu) obraz')
    host = re.search(r'\b8080\b[^.\n]{0,40}hos[tc]|hos[tc]\w*\s*(?:to|:|=|-|—)?\s*8080\b', body)
    inner = re.search(r'(?<![\d:])\b80\b(?!:)[^.\n]{0,50}kontener|kontener\w*\s*(?:to|:|=|-|—)?\s*80\b', body)
    return _score(obraz_a_kontener=image and container and not same, porty=bool(host and inner))


# --- 721 ---------------------------------------------------------------------

_WINDBG_TERMS = {
    '!analyze -v': r'analiz|raport|bugcheck|exception|wyjat|przyczyn|crash|awari|diagnoz',
    'k': r'stos|stack|ramk',
    'lm': r'modul|\bdll\b|\bexe\b|bibliotek|modules',
}


def windbg_three(text, _ref=''):
    body = fold_diacritics(text or '').lower()
    matches = list(re.finditer(r'!analyze\s*-v\b|(?<![\w!-])(?:k|lm)(?![\w-])', body))
    segments = {}
    for i, m in enumerate(matches):
        command = '!analyze -v' if m.group().startswith('!') else m.group()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        segments.setdefault(command, []).append(body[m.end():end])

    def described(command):
        parts = segments.get(command, [])
        own = _WINDBG_TERMS[command]
        others = [p for c, p in _WINDBG_TERMS.items() if c != command]
        # Opis innej komendy przy tej nazwie (bez jej własnych pojęć) to zamiana.
        swapped = any(not re.search(own, s) and any(re.search(o, s) for o in others) for s in parts)
        return any(re.search(own, s) for s in parts) and not swapped

    return _score(analiza=described('!analyze -v'), stos=described('k'), moduly=described('lm'))


# --- 722 ---------------------------------------------------------------------

def viewmodel_tests(text, _ref=''):
    body = _raw(text)
    abstraction = _has(body, r'interfejs|abstrakc|kontrakt|\bi[a-z]+(?:service|provider)\b|uslug|serwis|\bport|adapter|wydziel|oddziel')
    services = all(_has(body, p) for p in (r'nawigac|navigat', r'dialog|messagebox|komunikat|okn\w* (?:potwierdz|modaln)',
                                           r'czas|zegar|clock|timeprovider|datetime|timer'))
    doubles = _asserts(body, r'atrap|mock|fake|stub|zaslepk|podstaw|test double|dubl')
    static = _claims(body, r'statyczn\w*|\.instance\b|datetime\.now|thread\.sleep|task\.delay', veto=r'zamiast|\bnie\b|unik\w*|\bbez\b|zamien')
    checks = _asserts(body, r'(?:asercj|sprawdz|weryfik|assert|verify|oczekiw)\w*[^.\n]{0,80}'
                            r'(?:stan|wlasciwos|zachowan|wywol|komend|canexecute|nawigac|dialog|wynik|property)|'
                            r'czy (?:nawigac|komunikat|dialog|okn)\w*[^.\n]{0,30}(?:wywol|pojawi|pokaz|otwar)|'
                            r'(?:stan|zachowan)\w*[^.\n]{0,40}po (?:akcji|komendzie|wywolaniu|kliknieciu)')
    ui_driven = _claims(body, r'ui automation|automatyzacj\w* (?:ui|interfejs)|uruchom\w* aplikacj|klikaj|selenium|appium|winappdriver',
                        veto=r'zamiast|\bnie\b|unik\w*|\bbez\b|osobno|integracyjn')
    return _score(abstrakcje_trzech_zaleznosci=abstraction and services, atrapy_przez_wstrzykiwanie=doubles and not static,
                  testy_stanu_i_wywolan=checks and not ui_driven)


# --- 723 ---------------------------------------------------------------------

def rsync_trailing_slash(text, _ref=''):
    body = _raw(text)
    cause = _asserts(body, r'(?:brak\w*|bez|brakowal\w*|pominiet\w*|zabraklo)[^.\n]{0,30}(?:koncow\w* )?(?:ukosnik|slash|/)|trailing slash|'
                           r'(?:koncow\w* )?ukosnik\w*[^.\n]{0,60}zawartos|\w/\s+(?:kopiuje|oznacza|znaczy)[^.\n]{0,25}(?:tylko )?zawartos|'
                           r'cp -r[^.\n]{0,80}istniej')
    reversed_ = _asserts(body, r'(?:z |koncow\w* |dodan\w* )ukosnik\w*[^.\n]{0,15}(?:oznacza|znaczy|tworzy|kopiuje)\s+(?:sam\w* |cal\w* )?(?:katalog|podkatalog)|'
                               r'\w/\s+(?:oznacza|znaczy|tworzy)\s+(?:sam\w* )?katalog\w* (?:razem|z nazwa)|'
                               r'bez ukosnika\s+(?:kopiuje|oznacza|znaczy)\s+(?:sama |tylko )?zawartos|usun\w*[^.\n]{0,10}(?:koncow\w* )?ukosnik')
    check = _asserts(body, r'dry-run|dry run|probn\w* (?:przebieg|uruchom)|symulac|tryb\w* (?:testow|probn)|rsync\b[^\n]{0,40}\s-[a-z]*n[a-z]*\b')
    skipped = _asserts(body, r'dry-run[^.\n]{0,20}nie jest potrzebn|bez (?:proby|dry-run)')
    return _score(przyczyna_ukosnik=cause and not reversed_, proba_przed_synchronizacja=check and not skipped)


# --- 724 ---------------------------------------------------------------------

def android_intents(text, _ref=''):
    body = _raw(text)
    names = _has(body, r'(?<!nie)jawn|explicit') and _has(body, r'niejawn|implicit')
    explicit = _asserts(body, r'(?:(?<!nie)jawn\w*|explicit)(?:[^.\n]|\.(?=\w)){0,80}(?:konkretn|klas|\w+activity|::class|komponent|componentname|wskazuj)')
    implicit = _asserts(body, r'(?:niejawn\w*|implicit)(?:[^.\n]|\.(?=\w)){0,80}(?:akcj|czynnos|action|system\w* (?:sam )?(?:dobiera|wybiera|szuka|dopasow)|opisuj)')
    swapped = _asserts(body, r'(?:niejawn\w*|implicit)\w*\s+(?:\w+\s+){0,2}(?:wskazuje|uruchamia|podaje) (?:konkretn\w* )?(?:klas|komponent)|'
                             r'(?<!nie)jawn\w*\s+(?:\w+\s+){0,2}opisuje (?:tylko )?(?:akcj|czynnos)')
    explicit_example = re.search(r'intent\s*\(\s*[\w.@]+\s*,\s*[\w.]+(?:::class(?:\.java)?|\.class)|setclass\w*\s*\(|setcomponent\s*\(|componentname\s*\(|'
                                 r'klas\w* \w*activity|\b[a-z]\w*activity\b', body)
    implicit_example = re.search(r'intent\s*\(\s*(?:intent\.)?action_\w+|\baction_[a-z]+\b|setaction\s*\(', body)
    manifest = _asserts(body, r'(?:intent-filter|filtr\w*)[^.\n]{0,120}(?:dopasow|obslug|przyjm|odbier|trafi|deklaruj|informuj|kierow|reaguj)|'
                              r'(?:bez|brak)\w*[^.\n]{0,40}(?:filtr|intent-filter)[^.\n]{0,80}(?:nie trafi|nie zostanie|nie dostanie|nie dotrze)')
    wrong_manifest = _asserts(body, r'(?:intent-filter|filtr\w*)[^.\n]{0,60}(?:uprawnien|permission)')
    return _score(nazwy_i_roznica=names and explicit and implicit and not swapped,
                  przyklady_obu=bool(explicit_example and implicit_example), filtr_w_manifescie=manifest and not wrong_manifest)


# --- 725 ---------------------------------------------------------------------

def bindinglist_refresh(text, _ref=''):
    body = _raw(text)
    cause = _asserts(body, r'list<t>[^.\n]{0,80}(?:nie (?:zglasza|powiadamia|informuje|wysyla|emituje|implementuje|ma)|brak)|'
                           r'(?:brak\w*|bez)[^.\n]{0,20}powiadomien[^.\n]{0,60}list|listchanged')
    small = _asserts(body, r'resetbindings|currencymanager\w*\.refresh|bindingsource\w*\.add\b|datasource\s*=\s*null|'
                           r'ponown\w* (?:przypis|podpi|ustaw)\w*[^.\n]{0,30}datasource')
    repaint = _plain(body, r'(?:datagridview|dgv|grid|siatk)\w*\.(?:refresh|invalidate|update)\(\)(?:[^.\n]{0,60}(?:wystarcz|odswiez|rozwiaz|naprawi|pokaz)|\s*po zmianie)|'
                           r'(?:poprawk|rozwiazan|napraw|wywolaj|uzyj)\w*[^.\n]{0,40}(?:datagridview|dgv|grid)\w*\.(?:refresh|invalidate)\(\)')
    large = _asserts(body, r'\bi?bindinglist\b')
    observable = _plain(body, r'observablecollection[^.\n]{0,80}(?:wystarcz|rozwiaz|odswiez|zadziala|powiadomi|datasource|podlacz)|'
                              r'(?:zamien|uzyj)\w*[^.\n]{0,30}observablecollection')
    return _score(przyczyna_brak_powiadomien=cause, rozwiazanie_male=small and not repaint, rozwiazanie_bindinglist=large and not observable)


def bindinglist_checked(text, reference=''):
    # Strażnik sprzecznych stwierdzeń z `forms_review` (regresje 0002, 0566).
    from localbench.tasks._internal.forms_review import wrap
    return wrap(bindinglist_refresh, 'bindinglist')(text, reference)


# --- 726 ---------------------------------------------------------------------

def curl_post_json(text, reference=''):
    from localbench.tasks._internal.command_bindings import curl_evaluate
    joined = re.sub(r'\\[ \t]*\r?\n[ \t]*', ' ', text or '')
    commands = []
    for line in joined.splitlines():
        line = re.sub(r'^\$\s+', '', line.strip().strip('`').strip())
        if re.match(r'curl\b', line):
            commands.append(line)
    if not commands:
        commands = [m.strip() for m in re.findall(r'`(curl\b[^`\n]*)`', joined)]
    if len(dict.fromkeys(commands)) != 1:
        return 0.0, f'oczekiwano jednego polecenia curl (znaleziono {len(commands)})'
    return curl_evaluate(commands[0], reference)


# --- 727 ---------------------------------------------------------------------

_ADB = {
    'devices': r'\badb\s+devices\b',
    'install': r'\badb\s+install\b(?:\s+-\S+)*\s+\S+\.apk\b',
    'start': r'\badb\s+shell\s+am\s+start\b',
    'logcat': r'\badb\s+(?:shell\s+)?logcat\b',
    'screencap': r'\badb\s+(?:exec-out|shell)\s+screencap\b',
}


def adb_commands(text, _ref=''):
    body = _raw(text)
    found = [name for name, pattern in _ADB.items() if re.search(pattern, body)]
    toward_host = (re.search(r'(?:urzadzeni\w*|telefon\w*|device|emulator\w*).{0,100}(?:na host|wskazuje host|do host|do komputer|na komputer|na hosta)', body, re.S)
                   or re.search(r'(?:urzadzeni\w*|telefon\w*|device|emulator\w*).{0,100}(?:dostep|laczy|laczyc|polacz).{0,80}(?:host|komputer)', body, re.S)
                   or re.search(r'(?:host|komputer).{0,80}(?:udostepnia|dostepn\w*).{0,80}(?:urzadzeni|telefon)', body, re.S))
    forward = _asserts(body, r'serwer\w* dzialajac\w* na (?:telefonie|urzadzeniu|emulatorze)[^.\n]{0,60}(?:komputer|host)|'
                             r'przekierowuje port\w* (?:komputera|hosta) (?:do|na) (?:urzadzen|telefon)|'
                             r'(?:host|komputer)\w* (?:laczy|polaczy)\w* sie z (?:serwer\w* )?(?:dzialajac\w* )?(?:na )?(?:urzadzen|telefon)|'
                             r'(?:urzadzeni|telefon)\w*[^.\n]{0,20}udostepnia[^.\n]{0,30}(?:host|komputer)')
    reverse = bool(re.search(r'\badb\s+reverse\b', body) and toward_host) and not forward
    return len(found) / 10 + (.5 if reverse else 0), f'polecenia={len(found)}/5 ({", ".join(found)}), kierunek_reverse={reverse}'


# --- 728 ---------------------------------------------------------------------

def observable_collection(text, _ref=''):
    body = _raw(text)
    cause = _asserts(body, r'(?:kolekcj|list)\w*[^.\n]{0,80}(?:nie (?:zglasza|powiadamia|informuje|wysyla|implementuje|emituje)|brak\w* powiadomien)|'
                           r'(?:nie (?:zglasza|wysyla|ma|implementuje)|bez)[^.\n]{0,30}(?:inotifycollectionchanged|collectionchanged|powiadomien)|'
                           r'(?:nasluchuje|reaguje|czeka)\w*[^.\n]{0,40}(?:collectionchanged|powiadomien|zdarzen)')
    item_props = _plain(body, r'(?:bo|poniewaz|przyczyn\w*)[^.\n]{0,40}(?:element\w*|klas\w*)[^.\n]{0,30}inotifypropertychanged|'
                              r'inotifypropertychanged[^.\n]{0,60}(?:w|do) (?:klas\w* )?element\w*[^.\n]{0,40}(?:odswiezy|wystarcz|naprawi)')
    fix = _asserts(body, r'observablecollection|kolekcj\w* obserwowaln|(?:zglas|wywol|podnie|emit)\w*[^.\n]{0,30}collectionchanged|'
                         r'inotifycollectionchanged[^.\n]{0,40}(?:implement|wlasn)|(?:implement|wlasn)\w*[^.\n]{0,40}inotifycollectionchanged')
    redraw = _plain(body, r'(?:invalidatevisual|updatelayout|invalidatemeasure)[^.\n]{0,60}(?:wystarcz|odswiez|naprawi|rozwiaz)')
    return _score(brak_powiadomien_kolekcji=cause and not item_props, kolekcja_zglaszajaca_zmiany=fix and not redraw)


# --- 729 ---------------------------------------------------------------------

def culture_parsing(text, _ref=''):
    body = _raw(text)
    # Kultura, separator i związek przyczynowy w jednym zdaniu (lista słów nie wystarcza).
    sentences = re.split(r'(?<!\d)\.(?!\d)|\n', body)
    culture = any(re.search(r'kultur|culture|ustawien\w* regionaln|regionaln\w* ustawien|locale|lokalizac', x)
                  and re.search(r'zalez|uzywa|korzyst|rozni|inn\w|bierze|domysln|biezac|current|decyduj|wedlug|zgodnie', x) for x in sentences)
    separator = _has(body, r'(?:separator|przecin|kropk)[^\n]{0,120}(?:inn\w|rozni|zalez|testera|zamiast|kultur|regionaln)|'
                           r'(?:inn\w|rozni|zalez|kultur|regionaln)[^\n]{0,60}(?:separator|przecin|kropk)')
    cause = culture and separator
    explicit = _asserts(body, r'invariantculture|invariant|cultureinfo\s*\(\s*"|cultureinfo\.getcultureinfo|numberformatinfo|'
                              r'(?:podaj|przekaz|okresl|jawn)\w*[^.\n]{0,40}(?:kultur|culture|iformatprovider)')
    workaround = _asserts(body, r'zmien\w*[^.\n]{0,40}ustawien\w* regionaln|ustawien\w* regionaln\w*[^.\n]{0,30}(?:zmien|takie jak)|'
                                r'\.replace\(\s*"?,"?\s*,\s*"?\."?\s*\)')
    return _score(kultura_i_separator=cause, jawna_kultura_przy_parsowaniu=explicit and not workaround)


# --- 730 ---------------------------------------------------------------------

def no_tracking_update(text, _ref=''):
    body = _raw(text)
    untracked = _asserts(body, r'(?:nie ?sledz|bez sledzen|nie jest sledz|nie sa sledz|untracked|poza change ?tracker|spoza change ?tracker|detached|odlaczon)|'
                               r'change ?tracker\w*[^.\n]{0,60}(?:nie (?:widzi|wykry|wie|zna)|nic nie)|change ?tracker\w*[^.\n]{0,20}(?:wykryje|wykrywa|zobaczy) zmian|(?:nie (?:widzi|wykry|wie))[^.\n]{0,40}(?:zmian|change ?tracker)')
    wrong_cause = _asserts(body, r'asnotracking[^.\n]{0,30}(?:blokuj|zabrania|tylko do odczytu bazy|rzuca)|tryb\w* tylko do odczytu')
    fix = _asserts(body, r'\.update\(|\battach\(|entitystate\.modified|state\s*=\s*entitystate|executeupdate|'
                         r'(?:bez|usun\w*|pomin\w*)[^.\n]{0,20}asnotracking|(?:sledzon|zwykl\w*|tracking)\w*[^.\n]{0,30}(?:zapytan|pobier|query)|'
                         r'pobierz\w*[^.\n]{0,40}(?:ze sledzeniem|sledzon|ponownie|z kontekstu)')
    wrong_fix = _asserts(body, r'acceptallchanges|savechanges\w*[^.\n]{0,20}dwa razy|dwukrotn\w*[^.\n]{0,20}savechanges|\.detach')
    return _score(encje_niesledzone=untracked and not wrong_cause, aktualizacja=fix and not wrong_fix)


# --- 731 ---------------------------------------------------------------------

def destructor_exception(text, _ref=''):
    body = _raw(text)
    terminate = _has(body, r'terminate|abort')
    trigger = _has(body, r'odwracan|odwijan|unwinding|rozwijan\w* stosu|dwa (?:aktywne )?wyjatki|dwoch[^.\n]{0,40}wyjatk|drugi\w* wyjat|kolejn\w* wyjat|noexcept')
    wrong_cause = _asserts(body, r'(?:wywolywan|wywolan)\w* dwa razy|podwojn\w* zwolnieni|double free|wyciek|stack overflow|przepelnien\w* stosu')
    fix = _asserts(body, r'(?:nie (?:moze|wolno|powinien)|nigdy nie|zakaz)\w*[^.\n]{0,30}(?:rzuca|wypuszcza|propagowa)|nie rzucaj|'
                         r'try\s*\{|catch\s*\(|(?:zlap|lap|przechwy|polk)\w*[^.\n]{0,40}(?:wyjat|w destruktorze)|'
                         r'(?:jawn\w*|osobn\w*)[^.\n]{0,20}(?:metod|close|commit)|close\(\)|commit\(\)|flush\(\)|try\s*/\s*catch|try-catch|polkni\w*|polyk')
    rethrow = _plain(body, r'noexcept\s*\(\s*false\s*\)[^.\n]{0,60}(?:przejdzie|rozwiaz|naprawi|wystarcz|normalnie|poprawk)|'
                           r'(?:poprawk|rozwiazan|oznacz)\w*[^.\n]{0,30}noexcept\s*\(\s*false')
    return _score(mechanizm_terminate=terminate and trigger and not wrong_cause, destruktor_bez_wyjatkow=fix and not rethrow)


# --- 732 ---------------------------------------------------------------------

def server_validation(text, _ref=''):
    body = _raw(text)
    server = _asserts(body, r'po stronie serwera|na serwerze|w backendzie|w (?:kontrolerze|api|usludze|code-behind|warstwie serwer\w*)|server-side|'
                            r'serwerow\w* walidac|walidac\w* (?:serwerow|na serwerze)|page\.isvalid|customvalidator')
    client_only = _asserts(body, r'(?:powtorz|sprawdz)\w*[^.\n]{0,40}w javascript|onsubmit') and not _has(body, r'stronie serwera|backend|kontroler|\bapi\b')
    bypass = _asserts(body, r'(?:mozna|da sie|moze|mozesz|latwo|wystarczy)[^.\n]{0,40}(?:obej|omin|wylacz|pomin|zmien|zmodyfik|wysla|wysle|podmien)|'
                            r'z pominieciem|wylacz\w*[^.\n]{0,20}(?:javascript|js|skrypt|walidacj)|recznie|bezposrednio|curl|postman|'
                            r'narzedzi\w* deweloper|devtools|zmodyfik|zmien\w*[^.\n]{0,20}(?:formularz|html|zadani)|niezaufan|nie ufa|nie jest (?:zrodlem )?zaufan|'
                            r'dowoln\w* (?:post|zadani)|spreparowan|wlasn\w* zadani')
    enough = _plain(body, r'(?:przegladar\w*|kliencie|html5|javascript)[^.\n]{0,60}(?:w zupelnosci |calkowicie )?wystarcz')
    return _score(walidacja_na_serwerze=server and not client_only, przegladarke_mozna_obejsc=bypass and not enough)


# --- 733 ---------------------------------------------------------------------

def context_leak(text, _ref=''):
    body = _raw(text)
    outlives = _asserts(body, r'(?:singleton|obiekt\w*)[^.\n]{0,80}(?:zyje|istnieje|trwa|przezywa|dluzej|tyle co proces|caly czas)|'
                              r'(?:dluzsz\w*|dlugi\w*) cykl\w* zycia|przezywa\w* (?:activity|aktywnosc)')
    retained = _asserts(body, r'(?:nie (?:moze|mozna)[^.\n]{0,30}(?:zwolni|zebra|usun)|nie (?:jest|sa|zostaje|zostana) (?:zwolnion|zbieran|usuwan)|'
                              r'zostaje w pamieci|zostaj\w*[^.\n]{0,30}w pamieci|wyciek|leak|kolejn\w* instancj|gc[^.\n]{0,40}nie)')
    wrong_mech = _asserts(body, r'(?:obrot|rotacj)\w*[^.\n]{0,40}tworzy[^.\n]{0,20}now\w* singleton')
    app_context = _asserts(body, r'applicationcontext|getapplicationcontext|kontekst\w* aplikacji|application context')
    activity_ok = _plain(body, r'(?:poprawn\w*|uzyj|uzywaj)[^.\n]{0,30}kontekst\w* (?:activity|aktywnosci)|kontekst activity \(this\)')
    return _score(mechanizm_wycieku=outlives and retained and not wrong_mech, kontekst_aplikacji=app_context and not activity_ok)


# --- 734 ---------------------------------------------------------------------

_REPORT_FIXES = {
    'sql': r'(?:recz|surow|natywn|native|raw)\w* (?:sql|zapytan)|\bsql\b[^.\n]{0,30}(?:raport|agregac|recz)|widok|view|procedur',
    'projekcja': r'projekcj|\bdto\b|tylko potrzebn|wybran\w* kolumn|read model|model\w* odczyt',
    'pomiar': r'plan\w* (?:zapytania|wykonania)|indeks|profil|pomiar|zmierz|mierz|n\+1',
    'denormalizacja': r'denormaliz|tabel\w* raportow|materializ|preagreg|hurtowni|etl',
    'cache': r'\bcache|pamiec\w* podreczn|buforow',
}


def report_boundary(text, _ref=''):
    body = _raw(text)
    boundary = _asserts(body, r'(?:oddziel|rozdziel|osobn|odrebn|granic|cqrs|read model|model\w* odczyt|sciezk\w* odczyt)[^.\n]{0,100}'
                              r'(?:raport|odczyt|zapytan|zapis|regul|domen|crud|biznes)|'
                              r'(?:orm|model\w* (?:obiektow|domenow))[^.\n]{0,60}(?:do|dla) (?:zapis|regul|logiki|operacji|crud)')
    bend = _plain(body, r'(?:przebuduj|dostosuj|dopasuj|zmien)\w*[^.\n]{0,20}model\w* (?:domenow|obiektow|dziedzin)\w*[^.\n]{0,20}pod raport')
    fixes = _families(body, _REPORT_FIXES)
    return _score(granica_zapis_odczyt=boundary and not bend, rozwiazania=len(fixes) >= 2)


# --- 735 ---------------------------------------------------------------------

_MAPPING_TRADEOFFS = {
    'spojnosc': r'spojnosc\w* ostateczn|eventual|opozni|nieaktualn|(?:ryzyk|utrat)\w*[^.\n]{0,20}(?:niespojnosc|spojnosc)|niespojnosc',
    'duplikacja': r'duplik|denormaliz\w*[^.\n]{0,60}(?:zapis|spojnosc|koszt|kosztem)|redundan|koszt\w*[^.\n]{0,20}zapis',
    'zlozonosc': r'zlozonosc|zloz\w* mapowan|wiecej kodu|utrzymani|synchroniz|trudniejsz\w* zapytan',
    'zlaczenia': r'zlaczen|\bjoin|normaliz\w*[^.\n]{0,80}(?:wolni|spowaln|zlaczen)',
    'wydajnosc': r'wydajnosc\w*[^.\n]{0,30}(?:czystos|kosztem)|czystos\w*[^.\n]{0,30}wydajnos|(?:szybk|wydajn)\w*[^.\n]{0,30}(?:brzydk|kosztem)',
}


def mapping_tradeoffs(text, _ref=''):
    body = _raw(text)
    bridge = _asserts(body, r'(?:mapowan|mapuj|odwzorow|konfiguracj|osobn|oddziel|rozdziel|warstw|projekcj|widok|etl|cqrs|read model)\w*'
                            r'[^.\n]{0,80}(?:model|schemat|tabel|raport|dziedzin|odczyt|baz)')
    adapt = _plain(body, r'(?:dopasuj|dostosuj|podporzadkuj)\w*[^.\n]{0,20}model\w* (?:dziedziny|domenow)\w*[^.\n]{0,20}(?:do|pod) (?:tabel|raport|schemat)|'
                         r'encj\w* 1:1 z tabel\w* raport')
    tradeoffs = _families(body, _MAPPING_TRADEOFFS)
    none = _asserts(body, r'nie ma (?:tu )?(?:zadnych )?kompromis|bez (?:zadnych )?kompromis')
    return _score(pogodzenie=bridge and not adapt, kompromisy=len(tradeoffs) >= 2 and not none)


# --- 736 ---------------------------------------------------------------------

def wcf_contract(text, _ref=''):
    raw = fold_diacritics(text or '').lower().replace('`', '')
    code = (re.search(r'\[servicecontract[^\]]*\]\s*(?:public\s+|internal\s+)?interface\s+\w+', raw)
            and re.search(r'\[operationcontract[^\]]*\]\s*[\w<>\[\],.? ]+?\s+\w+\s*\(', raw))
    service_role = _asserts(raw, r'servicecontract\]?(?:[^.\n]|\n(?=[ \t]*\S)){0,80}(?:interfejs|uslug|serwis|kontrakt\w* uslugi|service)')
    operation_role = _asserts(raw, r'operationcontract\]?(?:[^.\n]|\n(?=[ \t]*\S)){0,80}(?:metod|operacj|wywol|klient|wystaw)')
    swapped = _asserts(raw, r'servicecontract\]?\s+(?:na |oznacza |dla )?metod|operationcontract\]?\s+(?:na |oznacza |dla )?interfejs|'
                            r'\[operationcontract[^\]]*\]\s*(?:public\s+)?interface')
    optional = _asserts(raw, r'(?:servicecontract|operationcontract|atrybut\w*)[^.\n]{0,40}(?:sa |jest )?opcjonaln')
    return _score(kod_interfejsu=bool(code) and not swapped, rola_atrybutow=service_role and operation_role and not swapped and not optional)


# --- 737 ---------------------------------------------------------------------

_SQLITE_FIXES = {
    'wal': r'\bwal\b|write-ahead',
    'timeout': r'busy_?timeout|busy timeout|limit\w* oczekiwania|czas\w* oczekiwania|ponawia|retry',
    'kolejka': r'kolejk|jedn\w* (?:watk|polaczen)\w*[^.\n]{0,20}(?:zapis|pisz)|(?:watek|watku) (?:zapisu|pisz)|serializ',
    'transakcje': r'krotk\w* transakc|grup\w*[^.\n]{0,30}(?:zapis|transakc)|jedn\w* transakcj|begin immediate',
}


def sqlite_single_writer(text, _ref=''):
    body = _raw(text)
    one_writer = _asserts(body, r'(?:tylko |jeden |jednego |jednemu |pojedyncz\w* )(?:pisarz|writer|zapis\w*)[^.\n]{0,40}(?:naraz|na raz|jednoczesn|w danej chwili|w tym samym czasie)|'
                                r'(?:czytel|reader|odczyt)\w*[^.\n]{0,80}(?:tylko |jeden |jednego |jednemu )(?:pisarz|writer)|single writer|'
                                r'(?:blokad\w*|lock)[^.\n]{0,40}(?:wyłączn|wylaczn|exclusive|cal\w* baz|cal\w* plik|pliku bazy|na plik)|blokuje (?:plik|cala baze)')
    rows = _plain(body, r'(?:blokuje|blokad\w*)[^.\n]{0,20}(?:pojedyncz\w* )?wiersz|row-level')
    many_writers = _plain(body, r'wal[^.\n]{0,40}(?:wielu|kilku|wiele) (?:pisarz|writer|zapis)')
    fixes = _families(body, _SQLITE_FIXES)
    unsafe = _asserts(body, r'locking_mode\s*=\s*none|wylacz\w*[^.\n]{0,20}blokad')
    return _score(jeden_pisarz=one_writer and not rows, poprawki=len(fixes) >= 2 and not many_writers and not unsafe)


RUBRICS = {
    'tool-v-kompozycja-uslug': (compose_name, 'docker:compose-shared-network-dns-and-separate-lookup-port-checks-v1'),
    'android-u-obrot-a-stan': (rotation_state, 'android:saved-state-or-viewmodel-vs-persistent-storage-v1'),
    'bash-u-rownoleglosc-bezpieczna': (bounded_parallelism, 'concurrency:bounded-worker-pool-and-two-risks-v1'),
    'mvvm-u-stan-wielu-ekranow': (shared_screen_state, 'mvvm:single-observable-shared-state-and-two-difficulties-v1'),
    # grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia
    'msbuild-target': (None, 'msbuild:aftertargets-build-high-message-retraction-guard-v1'),
    'androidsdk-u-cicd-podpis': (ci_signing_checked, 'build:signing-key-outside-repo-and-signed-artifact-reproducibility-v2'),
    'ps-pulapka-pojedyncze-cudzyslowy': (ps_quotes, 'powershell:double-quotes-expand-single-literal-v1'),
    'winforms-zdarzenie-click': (winforms_click, 'winforms:click-subscription-and-matching-handler-signature-v1'),
    'nuget-u-lock-file': (nuget_restore_drift, 'nuget:unpinned-versions-and-unrecorded-resolution-v1'),
    'vb-h-tablica-dynamiczna': (fixed_array_growth, 'arrays:new-array-copy-vs-self-growing-collection-v1'),
    'bash-v-pulapka-trap': (trap_cleanup, 'shell:exit-trap-signals-and-sigkill-limit-v1'),
    'wpf-pulapka-mvvm-brak-powiadomien': (wpf_notification, 'wpf:missing-propertychanged-cause-and-raise-fix-v1'),
    'tool-u-pipefail-kod-wyjscia': (pipeline_status, 'shell:last-stage-status-and-pipefail-or-pipestatus-v1'),
    'cpp-u-move-i-kolejnosc-oceny': (move_and_order, 'cpp:move-is-cast-unspecified-argument-order-and-separate-call-v1'),
    'ps-podstawy': (ps_basics, 'powershell:cmdlet-object-pipeline-and-top5-files-pipeline-v2'),
    'ef-pulapka-lazy-loading': (ef_cycles, 'efcore:navigation-cycle-query-projection-and-response-model-fix-v1'),
    'msbuild-u-analiza-czasu-budowania': (build_time_analysis, 'build:per-step-measurement-and-two-architecture-decisions-v1'),
    'windbg-callstack': (windbg_stack, 'debugging:k-stack-missing-symbols-addresses-and-symfix-v1'),
    'bash-h-ifsciezka': (unquoted_test, 'shell:word-splitting-quote-or-double-brackets-no-split-v1'),
    'webforms-h-sesja-a-sklep': (cart_storage, 'web:inproc-state-restart-per-server-memory-and-shared-store-v1'),
    'nuget-u-analiza-zuzycia': (dependency_inventory, 'dependencies:transitive-inventory-unused-and-risky-and-ongoing-process-v1'),
    'android-u-baza-offline-sync': (offline_sync, 'sync:version-check-idempotency-key-and-named-conflict-strategy-v1'),
    'orm-u-wspolbieznosc-optymistyczna': (optimistic_concurrency, 'orm:version-token-checked-on-write-and-conflict-handling-v1'),
    'tool-h-kubectl-rollout': (rollout_diagnosis, 'kubernetes:status-events-before-logs-and-readiness-gates-rollout-v1'),
    'androidsdk-h-test-instrumentalny': (local_unit_tests, 'android:jvm-stub-android-jar-and-two-fixes-v1'),
    'nh-u-wydajnosc-zbioru': (report_in_database, 'orm:aggregate-in-query-projection-and-two-layer-limits-v1'),
    'msbuild-directory-build': (directory_build_props, 'msbuild:props-purpose-upward-nearest-only-and-xml-example-v1'),
    'vb-u-linq-odroczone': (deferred_query_checked, 'linq:deferred-execution-current-source-and-repeat-cost-or-snapshot-v1'),
    'wcf-u-wyjatek-a-fault': (wcf_fault, 'wcf:hidden-exception-details-and-faultcontract-faultexception-v1'),
    'tool-git-bisect': (bisect_sequence, 'git:bisect-start-head-bad-v1-good-and-reset-v1'),
    'cpp-u-shared-ptr-cycle': (shared_ptr_cycle, 'cpp:cycle-keeps-use-count-above-zero-and-weak-ptr-fix-v1'),
    'sqlite-u-szyfrowanie-danych': (local_secret_file, 'security:encrypt-file-key-outside-and-live-session-weakness-v1'),
    'tool-docker-podstawy': (docker_image_ports, 'docker:image-template-container-instance-and-host-container-ports-v1'),
    'windbg-komendy': (windbg_three, 'debugging:windbg-analyze-k-lm-each-bound-to-its-own-meaning-v1'),
    'mvvm-u-testowanie-modelu': (viewmodel_tests, 'mvvm:abstract-navigation-dialog-clock-inject-doubles-assert-state-v1'),
    'tool-v-rsync-ukosnik': (rsync_trailing_slash, 'shell:rsync-missing-source-trailing-slash-and-dry-run-v1'),
    'android-intent': (android_intents, 'android:explicit-class-implicit-action-examples-and-intent-filter-v1'),
    'winforms-v-bindinglist': (bindinglist_checked, 'winforms:list-no-change-notification-reset-and-bindinglist-v1'),
    'tool-curl-json': (curl_post_json, 'http:curl-post-json-single-command-inline-or-continued-v1'),
    'androidsdk-adb': (adb_commands, 'android:adb-five-bound-commands-and-reverse-device-to-host-v1'),
    'wpf-h-kolekcja-bez-odswiezania': (observable_collection, 'wpf:collection-without-change-notification-and-observable-fix-v1'),
    'vb-u-kultura-liczb': (culture_parsing, 'dotnet:current-culture-decimal-separator-and-explicit-culture-parse-v1'),
    'ef-pulapka-tracking-zapis': (no_tracking_update, 'efcore:asnotracking-untracked-and-tracked-or-update-path-v1'),
    'cpp-u-wyjatek-w-destruktorze': (destructor_exception, 'cpp:destructor-throw-terminate-and-non-throwing-destructor-v1'),
    'webforms-v-walidacja-klient-serwer': (server_validation, 'web:server-side-revalidation-and-client-bypass-v1'),
    'android-v-pulapka-kontekst': (context_leak, 'android:singleton-outlives-activity-leak-and-application-context-v1'),
    'orm-u-model-a-wydajnosc': (report_boundary, 'orm:write-model-read-path-boundary-and-two-report-fixes-v1'),
    'nh-u-mapowanie-a-model': (mapping_tradeoffs, 'orm:mapping-or-read-layer-and-two-named-tradeoffs-v1'),
    'wcf-kontrakt': (wcf_contract, 'wcf:servicecontract-interface-operationcontract-method-code-and-roles-v1'),
    'sqlite-v-jeden-pisarz': (sqlite_single_writer, 'sqlite:single-writer-lock-and-two-concurrency-fixes-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            if getattr(evaluator, 'wraps_previous', False):
                evaluator = evaluator(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator or task.evaluator), task.prompt), task.evaluator)
