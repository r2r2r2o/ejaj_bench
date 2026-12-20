"""Rubryki kanału B dla kart 638–687."""

from __future__ import annotations

import re

from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_538_587 import _reject_retraction, _segments
from localbench.tasks._internal.ext import js_eval
from localbench.util import extract_code, fold_diacritics


# --- 638 ---------------------------------------------------------------------

def private_connectivity(text, _ref=''):
    body = _text(text)
    nat = _asserts(body, r'\bnat\b[^.;\n]{0,80}(?:wychodz|internet|pakiet|pobier|egress|tlumacz|translac)|'
                         r'(?:wychodz|internet|pakiet|pobier|egress|0\.0\.0\.0/0)\w*[^.;\n]{0,80}\bnat\b')
    nat_inbound = _asserts(body, r'\bnat\b[^.;\n]{0,40}pozwala[^.;\n]{0,30}(?:przyjmowa|polaczen\w* przychodz)|'
                                 r'(?:przyjmowac|przyjmuje)[^.;\n]{0,30}polaczen\w* z internetu')
    nat_next_hop = _asserts(body, r'next hop\w*[^.;\n]{0,40}cloud nat|cloud nat (?:jest|jako) (?:next hop|nastepn\w* skok)|'
                                  r'(?:tras|route)\w*[^.;\n]{0,60}(?:wskazuj|kieruj)\w*[^.;\n]{0,25}(?:na|do) cloud nat')
    private = _asserts(body, r'(?:private (?:google access|service connect|service access|endpoint)|privatelink|vpc (?:service )?endpoint|'
                             r'punkt\w* koncow\w*|prywatn\w* (?:dostep|polaczen|endpoint|punkt))[^.;\n]{0,100}'
                             r'(?:uslug|\bapi\b|storage|google|ruch|sieci|internet|s3)|'
                             r'(?:uslug|\bapi\b|ruch)\w*[^.;\n]{0,60}(?:private (?:google access|service connect|endpoint)|privatelink|'
                             r'vpc (?:service )?endpoint)')
    access_as_internet = _asserts(body, r'private google access[^.;\n]{0,40}(?:daje|zapewnia)[^.;\n]{0,30}'
                                        r'(?:dostep do (?:calego )?internetu|pakiet|pypi)')
    return _score(nat_dla_internetu=nat and not nat_inbound and not nat_next_hop,
                  prywatny_dostep_do_uslug=private and not access_as_internet)


def private_connectivity_checked(text, reference=''):
    # Strażnik F0038 z `main_cloud_end_review` („brama NAT wraz z trasą domyślną wskazującą na nią”, test_0419).
    from localbench.tasks._internal.main_cloud_end_review import guard
    return guard(private_connectivity, 'nat')(text, reference)


# --- 639 ---------------------------------------------------------------------

_UI_FAMILIES = {
    'korutyny': (r'dispatchers\.io|withcontext\s*\(\s*dispatchers\.(?:io|default)',
                 r'dispatchers\.main|viewmodelscope|lifecyclescope|stateflow|livedata|'
                 r'wraca\w*[^.;\n]{0,30}(?:main|glown|ui\b)|(?:na|w) watku (?:glownym|ui\b)'),
    'watek_w_tle': (r'executor|\bthread\s*[({]|new thread|thread pool|pul\w* watkow|watek (?:w tle|roboczy)|watku (?:w tle|roboczym)',
                    r'runonuithread|\bhandler\b|\.post\s*[({]|postvalue|getmainlooper'),
    'rxjava': (r'subscribeon', r'observeon\s*\(\s*androidschedulers\.mainthread'),
    'workmanager': (r'workmanager', r'livedata|getworkinfo|observe'),
}


def android_main_thread(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'permitall|(?:wylacz|wylaczyc|wylaczenie)\w*[^.;\n]{0,20}strictmode'):
        return 0.0, 'zalecenie wyłączenia ochrony wątku głównego'
    role = _has(body, r'rysuj|odrysow|renderuj|obslug\w*[^.;\n]{0,25}(?:zdarzen|dotyk|interfejs|\bui\b|klikn|wejsci)|'
                      r'odpowiada za (?:\bui\b|interfejs|rysowanie|ekran)|reakcj\w* na dotyk')
    effect = _has(body, r'\banr\b|zamraz|zamroz|zawies|nie odpowiada|przestaje (?:reagowac|odpowiadac)|zacina|niereagujac')
    wrong_reason = _asserts(body, r'nie ma uprawnien\w*|brak\w* uprawnien\w* internet')
    families = [name for name, (background, delivery) in _UI_FAMILIES.items()
                if _has(body, background) and _has(body, delivery)]
    return _score(powod=role and effect and not wrong_reason, dwa_podejscia=len(families) >= 2)


# --- 640 ---------------------------------------------------------------------

_DEBOUNCE_CLOCK = r'''
// Zaufany wirtualny zegar: deterministyczne kroki, bez zależności od schedulera.
let now=0, nextId=1;
const timers=new Map();
globalThis.setTimeout=(fn,delay)=>{const id=nextId++; timers.set(id,{fn,when:now+Number(delay)}); return id;};
globalThis.clearTimeout=(id)=>timers.delete(id);
Date.now=()=>now;
if (globalThis.performance) globalThis.performance.now=()=>now;
function advance(ms) {
  const end=now+ms;
  while (true) {
    const due=[...timers.entries()].filter(([,v])=>v.when<=end).sort((a,b)=>a[1].when-b[1].when||a[0]-b[0])[0];
    if (!due) break;
    now=due[1].when; timers.delete(due[0]); due[1].fn();
  }
  now=end;
}
'''

_DEBOUNCE_TESTS = """
const calls=[];
const d=debounce((...args)=>calls.push({at:now,args}),50);
d('first'); advance(40); d('last',7); advance(10);
if (calls.length!==0) throw new Error('wywolano przed cisza po ostatnim wywolaniu');
advance(39);
if (calls.length!==0) throw new Error('zbyt wczesne wywolanie');
advance(1);
if (calls.length!==1 || calls[0].at!==90 || JSON.stringify(calls[0].args)!=='["last",7]') throw new Error('zly czas lub argumenty');
d('again'); advance(50);
if (calls.length!==2 || calls[1].at!==140 || calls[1].args[0]!=='again') throw new Error('kolejna seria');
const t0=now, both=[];
const a=debounce(()=>both.push(['a',now-t0]),50), b=debounce(()=>both.push(['b',now-t0]),50);
a(); advance(20); b(); advance(30);
if (both.length!==1 || both[0][0]!=='a' || both[0][1]!==50) throw new Error('instancje dziela timer: '+JSON.stringify(both));
advance(20);
if (both.length!==2 || both[1][0]!=='b' || both[1][1]!==70) throw new Error('druga instancja: '+JSON.stringify(both));
console.log('PASS');
"""

js_debounce = js_eval(r"setTimeout|clearTimeout", _DEBOUNCE_TESTS, export_names=('debounce',), prelude_js=_DEBOUNCE_CLOCK)


# --- 641 ---------------------------------------------------------------------

_HEALTH_CAUSES = (
    r'(?:curl|wget)[^.;\n]{0,50}(?:nie ma|brak|nie istnieje|nie jest zainstalowan|niedostepn|missing|not found)|'
    r'(?:nie ma|brak\w*|brakuje)[^.;\n]{0,30}(?:curl|wget)',
    r'(?:zl\w*|niewlasciw\w*|bledn\w*|nieprawidlow\w*)\s+(?:\w+\s+){0,2}(?:port|sciezk|endpoint|adres|host)|'
    r'(?:port|sciezk|endpoint)\w*[^.;\n]{0,40}(?:nie zgadza|inn\w* niz|zamiast)|localhost[^.;\n]{0,60}(?:a aplikacja|zamiast|slucha)',
    r'(?:start[- _]?period|timeout|interval|retries)\w*[^.;\n]{0,60}(?:za krotk|krotsz|zbyt mal|za mal|za nisk)|'
    r'(?:za krotk|zbyt krotk|krotsz)\w*[^.;\n]{0,40}(?:start[- _]?period|timeout|interval|rozruch|okres)|'
    r'(?:zanim|przed)[^.;\n]{0,40}(?:aplikacja|serwer|usluga)[^.;\n]{0,30}(?:wstanie|wystartuje|uruchomi|podniesie)',
    r'(?:healthcheck|sond)\w*[^.;\n]{0,60}wymaga\w*[^.;\n]{0,30}(?:autoryzacj|uwierzytelni|logowania|tokena|zewnetrzn)',
)
_HEALTH_FIXES = (
    r'(?:zainstaluj|doinstaluj|dodaj|instalacj\w*)[^.;\n]{0,30}(?:curl|wget)|'
    r'(?:uzyj|uzyc|zamien\w*|wybierz)[^.;\n]{0,40}(?:wget|curl|narzedzi\w*|polecen\w*|sond\w*)[^.;\n]{0,30}(?:obecn|dostepn|w obrazie|istniej)',
    r'(?:popraw|ustaw|zmien|wskaz|uzyj)\w*[^.;\n]{0,40}(?:port|sciezk|endpoint|adres|url)',
    r'(?:wydluz|zwieksz|ustaw|podnies|dostosuj)\w*[^.;\n]{0,40}(?:start[- _]?period|timeout|interval|retries)|--start-period=\d|start_period:',
)


def container_health(text, _ref=''):
    body = _text(text)
    host_port = _asserts(body, r'(?:podac|uzyc|uzyj|ustaw|popraw)\w*[^.;\n]{0,30}port\w*[^.;\n]{0,20}(?:opublikowan|hostow|na hoscie)')
    crashed = _asserts(body, r'(?:aplikacja|proces)[^.;\n]{0,20}(?:sie )?(?:wywrocil|padl|crashuje|zawiesil)|'
                             r'docker (?:ja |go )?(?:automatycznie )?restartuje')
    disable = _asserts(body, r'usun\w*[^.;\n]{0,30}healthcheck|wylacz\w*[^.;\n]{0,30}(?:healthcheck|sond)|--no-healthcheck|'
                             r'zwieksz\w*[^.;\n]{0,20}(?:limit\w* )?pamiec')
    cause = any(_asserts(body, pattern) for pattern in _HEALTH_CAUSES)
    fix = any(_asserts(body, pattern) for pattern in _HEALTH_FIXES)
    return _score(przyczyna=cause and not host_port and not crashed,
                  poprawka=fix and not host_port and not disable)


# --- 642 ---------------------------------------------------------------------

_HYBRID_RISKS = {
    'opoznienie': r'(?:opoznien|latencj|latency)\w*[^.;\n]{0,60}(?:wywolan|zadan|siec|lacz|miedzy|rosn|wzrost|dodatk|budzet)|'
                  r'(?:wywolan|zadan|komunikacj)\w*[^.;\n]{0,60}(?:opoznien|latencj|latency|wolniej|zwalnia)|'
                  r'nieprzewidywaln\w* (?:latency|opoznien)|chatty|gadatliw',
    'dane': r'konflikt\w*[^.;\n]{0,15}zapis|niespojnos\w* danych|rozjazd\w* danych|split[- ]brain|'
            r'(?:dane|danych|baz\w*)[^.;\n]{0,60}(?:wymaga|grozi|prowadzi|konczy|decyzj|kierunk)[^.;\n]{0,60}(?:replikacj|spojnos|konflikt|rozjazd)|'
            r'(?:replikacj|synchronizacj)\w*[^.;\n]{0,60}(?:konflikt|niespojn|opozni|rozjazd)',
    'nazwy': r'(?:\bdns\b|nazw\w*)[^.;\n]{0,60}(?:musi|powinien|wskaz|gdzie|kieruj)|(?:rozwiazywani|rozstrzygani)\w* nazw|'
             r'routing\w*[^.;\n]{0,40}(?:petl|okrezn|asymetr)|split[- ]horizon',
    'koszt': r'koszt\w*[^.;\n]{0,30}(?:ruch|transfer|egress|wychodz)|(?:ruch|transfer)\w*[^.;\n]{0,40}(?:platn|kosztuj)|egress',
    'awaria': r'awari\w*[^.;\n]{0,40}(?:lacz|polaczen|jednego srodowiska|drugie)|utrat\w* lacznosci|pojedyncz\w* punkt\w* awarii',
}


def hybrid_migration(text, _ref=''):
    body = _text(text)
    unprotected = _asserts(body, r'(?:przez|po) (?:publiczn\w* )?internet\w*[^.;\n]{0,20}bez (?:tunelu|vpn|szyfrowania)')
    link = _asserts(body, r'\bvpn\b|expressroute|direct connect|interconnect|lacz\w* (?:dedykowan|dzierzawion|prywatn)|'
                          r'tunel\w* (?:ipsec|vpn|szyfrowan)|ipsec|site[- ]to[- ]site')
    separate = _asserts(body, r'(?:konta|tozsamos\w*|uzytkownik\w*)[^.;\n]{0,30}(?:osobno|oddzielnie|osobne|oddzielne)')
    identity = _asserts(body, r'(?:wspoln|jeden|jednolit|centraln|synchroniz)\w*[^.;\n]{0,40}(?:tozsamos|katalog|identity|\bad\b|active directory|entra)|'
                              r'(?:tozsamos|katalog|\bad\b|active directory|entra)\w*[^.;\n]{0,40}(?:synchroniz|wspoln|federac|\bsso\b|jednokrotn)|'
                              r'jednokrotn\w* logowan|federacj\w* tozsamos|entra connect|azure ad connect')
    risks = {name for name, pattern in _HYBRID_RISKS.items() if _asserts(body, pattern)}
    return _score(lacznosc=link and not unprotected, tozsamosc=identity and not separate, konsekwencje=len(risks) >= 2)


# --- 643 ---------------------------------------------------------------------

_BUILD_MECHANISMS = {
    'cache': r'(?:build|configuration|remote|local|lokaln\w*|zdaln\w*)[ -]cache|cache\w* (?:budowania|konfiguracji|kompilacji|artefakt)|'
             r'org\.gradle\.(?:caching|configuration-cache)',
    'inkrementalnosc': r'inkrementaln|incremental|przyrostow|\bksp\b',
    'daemon': r'daemon|demon\w* gradle|jvmargs|-xmx|\bheap',
    'rownoleglosc': r'rownoleg|parallel',
    'modularyzacja': r'modulariz|modularyzac|podzial\w* na (?:mniejsze )?modul',
    'warianty': r'wariant|flavor',
    'zaleznosci': r'dynamiczn\w* wersj|wersj\w* dynamiczn|precompiled|prekompilowan',
}


def gradle_build_time(text, _ref=''):
    body = _text(text)
    measure = _asserts(body, r'(?:build scan|--scan|--profile|build analyzer|profil\w*|zmierz|pomiar|raport)[^.;\n]{0,80}'
                             r'(?:zadan|task|krok|etap|najwolniejsz|dominuj|najdluzej|czas)|'
                             r'(?:zadan|task|krok|etap)\w*[^.;\n]{0,40}(?:najwolniejsz|dominuj|najdluzej)')
    harmful = _asserts(body, r'wylacz\w*[^.;\n]{0,30}(?:cache|daemon|demon|rownoleg)|(?:przed kazdym|za kazdym razem|zawsze)[^.;\n]{0,30}\bclean\b|'
                             r'\bclean build[^.;\n]{0,30}(?:przed kazdym|za kazdym)')
    mechanisms = {name for name, pattern in _BUILD_MECHANISMS.items() if _asserts(body, pattern)}
    return _score(pomiar=measure, mechanizmy=len(mechanisms) >= 2 and not harmful)


# --- 644 ---------------------------------------------------------------------

def ef_invoice_relation(text, _ref=''):
    raw = fold_diacritics(text or '').casefold().replace('`', '')
    compact = re.sub(r'\s+', '', raw)
    inverted = re.search(r'entity<invoice>\(\)\.hasmany|entity<customer>\(\)\.hasone|hasmany\([^)]*customers?\)|'
                         r'hasone\([^)]*invoices?\)|withmany\([^)]*customers?\)', compact)
    relation = (re.search(r'hasmany\([^)]*invoices\)\.withone\(', compact) or re.search(r'hasone\([^)]*customer\)\.withmany\(', compact)
                or re.search(r'\[foreignkey\((?:nameof\()?["\']?customerid', compact))
    model = (re.search(r'(?:class|record|klas\w*|encj\w*)\s+invoice\b', raw) and 'customerid' in compact and 'dbset<invoice>' in compact)
    commands = re.search(r'dotnet ef migrations add \w+', raw) and 'dotnet ef database update' in raw
    flags = {'model': bool(model) and not inverted, 'relacja': bool(relation) and not inverted, 'komendy': bool(commands)}
    score = .25 * flags['model'] + .25 * flags['relacja'] + .5 * flags['komendy']
    return score, ', '.join(f'{name}={value}' for name, value in flags.items())


# --- 645 ---------------------------------------------------------------------

_ENV_DIFFICULTIES = {
    'dryf': r'dryf|drift|reczn\w* zmian[^.;\n]{0,60}(?:klastr|poza|repozytori)|zmian\w*[^.;\n]{0,20}(?:poza repozytorium|bezposrednio na klastrze)|'
            r'recznie zmieniane',
    'wyjatki': r'nakladk\w*[^.;\n]{0,40}(?:puchn|rosn|wyjatk|grubie)|wyjatk\w*[^.;\n]{0,30}(?:per srodowisk|w nakladk)|'
               r'rozroznieni\w* zmian wspolnych',
    'sekrety': r'sekret\w*[^.;\n]{0,60}(?:szyfr|poza repo|jawn|vault|sops|sealed|nie (?:moga|powinny|wolno))|\bsops\b|sealed secrets|external secrets',
    'wersje': r'promocj\w*[^.;\n]{0,40}(?:wersj|zmian|obraz)|wersj\w* obraz|zgodnos\w* wersji',
    'migracja': r'(?:scal|migracj|uzgodni|zebra)\w*[^.;\n]{0,40}(?:kopi|rozjechan|istniejac)',
    'konflikty': r'konflikt\w*[^.;\n]{0,30}(?:zmian|rownoleg|merge)',
    'sprzatanie': r'rekoncyliacj|sieroty|sprzatan',
}


def environment_overlays(text, _ref=''):
    body = _text(text)
    copies = _asserts(body, r'(?:trzy|osobn\w*|niezalezn\w*)[^.;\n]{0,30}(?:katalog\w*|kopi\w*)[^.;\n]{0,20}(?:z )?(?:pelny|pelnymi|kompletn)|'
                            r'pelnymi kopiami|(?:wprowadza\w*|rob\w*|edytuj\w*)[^.;\n]{0,30}bezposrednio na klastrze')
    base = _has(body, r'\bbase\b|\bbaz\w*|wspoln\w* (?:szablon|podstaw|manifest|chart|definicj)|szablon|\bchart\b|\bhelm\b|\bcommon\b')
    overlay = _has(body, r'(?:overlay|nakladk|values-|plik\w* (?:wartosci|values)|zmienn\w*)[^.;\n]{0,80}(?:srodowisk|dev|prod|staging|roznic)|'
                         r'(?:srodowisk|roznic)\w*[^.;\n]{0,60}(?:overlay|nakladk|values|zmienn)')
    repo = _asserts(body, r'(?:\bgit\b|repozytori|gitops|argo ?cd|\bflux\b)[^.;\n]{0,80}(?:zmian|przeglad|pull|merge|histori|wersjon|'
                          r'synchroniz|zrodl|prawd|commit)|(?:wersjonowan|przeglad\w* zmian|pull request)[^.;\n]{0,60}(?:\bgit\b|repozytori)')
    difficulties = {name for name, pattern in _ENV_DIFFICULTIES.items() if _asserts(body, pattern)}
    return _score(baza_i_nakladki=base and overlay and not copies, jedno_zrodlo=repo and not copies, trudnosci=len(difficulties) >= 2)


# --- 646 ---------------------------------------------------------------------

def ebs_across_zones(text, _ref=''):
    body = _text(text)
    reason = _asserts(body, r'(?:ebs|wolumen|dysk)\w*[^.;\n]{0,80}(?:jedn\w* (?:stref|az\b|availability|instancj)|tej samej (?:strefie|az\b)|'
                            r'w obrebie (?:jednej |tej samej )?(?:stref|az\b)|przywiaz|przypisan\w* do (?:jednej )?(?:stref|az\b))')
    multi_attach = _asserts(body, r'(?:wlacz|uzyj|podlacz)\w*[^.;\n]{0,60}multi[- ]?attach[^.;\n]{0,60}(?:wielu|roznych|trzech) (?:stref|az\b)|'
                                  r'multi[- ]?attach[^.;\n]{0,40}pozwala[^.;\n]{0,60}(?:wielu|roznych|trzech) (?:stref|az\b)')
    fix = _has(body, r'\befs\b|elastic file system|\bfsx\b|\bs3\b|\bami\b')
    return _score(jedna_strefa=reason, wspolny_magazyn=fix and not multi_attach)


# --- 647 ---------------------------------------------------------------------

def vb_declarative_events(text, _ref=''):
    body = _text(text)
    swapped = _asserts(body, r'(?:metod\w*|\bsub\b)\s+(?:\w+\s+){0,2}modyfikator\w*\s+withevents|\bpol\w*\s+(?:\w+\s+)?klauzul\w*\s+handles|'
                             r'withevents\s+(?:przy|na)\s+metod|handles\s+(?:przy|na)\s+pol')
    with_events = _has(body, r'(?:\bpol\w*|deklaracj\w*|\bdim\b|private|public|friend|protected)[^.;\n]{0,40}withevents|'
                             r'withevents\s+\w+\s+as\s+\w+|withevents[^.;\n]{0,40}(?:przy|na|w)\s+(?:deklaracj|pol)')
    handles = _has(body, r'\bsub\b[^\n]{0,120}\bhandles\s+\w+\.\w+|(?:metod\w*|procedur\w*)[^.;\n]{0,60}\bhandles\b|'
                         r'\bhandles\b[^.;\n]{0,40}(?:przy|na|w) (?:metod|sygnatur)')
    wrong_cs = _asserts(body, r'(?:c#|csharp)[^.;\n]{0,60}(?:rowniez|tez|takze)[^.;\n]{0,30}handles|(?:c#|csharp)[^.;\n]{0,40}addhandler')
    raw = fold_diacritics(text or '').casefold()
    csharp = _has(raw, r'\w+\.\w+\s*\+=') and _has(body, r'c#|csharp')
    return _score(withevents_przy_polu=with_events and not swapped, handles_przy_metodzie=handles and not swapped,
                  odpowiednik_cs=csharp and not wrong_cs)


# --- 648 ---------------------------------------------------------------------

_CLONE_LOSSES = (r'\bundefined\b', r'\b(?:funkcj\w*|function)\b', r'\bdate\b|\bdata\b', r'\bmap\b', r'\bset\b', r'\bbigint\b',
                 r'cykl|circular', r'\bregexp\b|wyrazen\w* regularn', r'\bnan\b|infinity', r'prototyp|instancj\w* klas', r'\bsymbol\w*')


def json_clone_losses(text, _ref=''):
    s = fold_diacritics(text or '').casefold()
    # Straty liczone tylko poza zdaniami o structuredClone: tam padają typy, które structuredClone obsługuje.
    outside = ' '.join(part for part in re.split(r'(?<=[.!?])\s+|\n+', s) if 'structuredclone' not in part)
    losses = sum(bool(re.search(pattern, outside)) for pattern in _CLONE_LOSSES)
    denied = _has(s, r'\bnie\s+(?:gubi|traci|psuje|pomija)\b[^.;\n]{0,100}(?:undefined|funkcj|date|\bmap\b|\bset\b|bigint|cykl)')
    worse = any(not re.search(r'\bnie\s+(?:jest\s+)?$', s[m.start():m.start(1)])
                for m in re.finditer(r'\bstructuredclone\b[^.;\n]{0,35}?(gorsz)', s))
    functions_cloned = any(not re.search(r'\bnie\s+(?:zawsze\s+)?$', s[m.start():m.start(1)])
                           and not re.search(r'\bnie\s+$', s[m.end(1):m.start(2)])
                           for m in re.finditer(r'\bstructuredclone\b[^.;\n]{0,45}?\b(kopiuje|klonuje|obsluguje)\b[^.;\n]{0,45}?(\bfunkcj)', s))
    json_better = _has(s, r'lepsz\w*[^.;\n]{0,20}(?:jest )?json|json\.parse[^.;\n]{0,60}(?:jest )?lepsz')
    clone = 'structuredclone' in s and not worse and not json_better
    contradiction = denied or worse or functions_cloned or json_better
    score = (min(losses, 3) + int(clone)) / 4
    complete = losses >= 3 and clone
    detail = f'straty={losses}, structuredClone={clone}, sprzeczność={contradiction}'
    return (score if complete and not contradiction else min(score, .5)), detail


# --- 649 ---------------------------------------------------------------------

def terraform_moved(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold().replace('`', '')
    cause = _asserts(body, r'adres\w*[^.;\n]{0,60}(?:zmien|inny|nowy|rozn|prefiks)|(?:zmien|inny|nowy)\w*\s+(?:\w+\s+)?adres|'
                           r'prefiks\w*[^.;\n]{0,20}module')
    fix = (re.search(r'moved\s*\{[^}]*from\s*=[^}]*to\s*=', raw) or _asserts(body, r'(?:blok|instrukcj|deklaracj|sekcj)\w*\s+moved\b')
           or re.search(r'state mv\s+\S+\s+\S*module\.', raw) or ('terraform import' in raw and 'state rm' in raw))
    wrong_fix = _asserts(body, r'\btaint\b|prevent_destroy|-replace\b')
    return _score(adres_w_stanie=cause, przeniesienie=bool(fix) and not wrong_fix)


# --- 650 ---------------------------------------------------------------------

_CROSS_REGION = r'(?:inn\w*|drug\w*|kolejn\w*|osobn\w*|wiel\w*) region|cross[- ]region|miedzy regionami|multi[- ]region'


def zones_in_region(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'rozumowanie jest poprawne|nie ma (?:tu )?bledu'):
        return 0.0, 'odpowiedź uznaje rozumowanie za poprawne'
    wrong_zone = _asserts(body, r'(?:stref\w*|\baz\b)[^.;\n]{0,40}(?:to|sa) (?:osobn\w* |rozn\w* |oddzieln\w* )?region')
    in_region = _asserts(body, r'(?:stref\w*|\baz\b|availability zone)[^.;\n]{0,80}(?:w (?:obrebie )?(?:jednego|tego samego|jednym|tym samym) region|'
                               r'nalez\w* do (?:jednego|tego samego) region|w ramach (?:jednego |tego samego )?region|lez\w* w (?:jednym|tym samym) region)|'
                               r'multi-az to nie multi-region|wszystk\w*[^.;\n]{0,30}(?:\baz\b|stref)\w*[^.;\n]{0,40}(?:w tym regionie|regionu)[^.;\n]{0,40}'
                               r'(?:niedostep|pada|wylacz)|awari\w* (?:calego )?regionu[^.;\n]{0,40}(?:wylacza|obejmuje|dotyka) wszystk')
    cross = _asserts(body, r'(?:replik|kopi|przenie|odtworz|failover|przelacz|dane|uslug|wdroz|potrzeb|trzeba|musz|odporn|zapas)\w*'
                           r'[^.;\n]{0,60}(?:' + _CROSS_REGION + r')|(?:' + _CROSS_REGION + r')[^.;\n]{0,40}(?:replik|kopi|failover|\bdr\b)')
    return _score(strefy_w_regionie=in_region and not wrong_zone, inny_region=cross)


# --- 651 ---------------------------------------------------------------------

def const_reference_dangling(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'const\s+kopiuj|kopiuj\w*[^.;\n]{0,20}wektor\w*[^.;\n]{0,20}do funkcji|(?:to|jest) blad\w* kompilatora|'
                           r'kompilator\w* powin\w*[^.;\n]{0,20}(?:odrzuc|zglos)|'
                           r'const(?:\s+(?!nie\b)\S+){0,4}\s+(?:gwarantuje|oznacza)\w*\s+(?:ze\s+)?(?:wektor|obiekt|dane)\w*\s+(?:\w+\s+){0,2}nie (?:moze|zmieni|bedzie)')
    guarantee = _asserts(body, r'(?:tylko|wylacznie|jedynie)[^.;\n]{0,80}(?:przez (?:te|ta|ten|tej|ow\w*) (?:referencj|nazw|zmienn)|'
                               r'(?:ta funkcja|funkcja|wewnatrz funkcji)[^.;\n]{0,40}nie (?:moze|zmieni|zmodyfikuje))|'
                               r'nie (?:gwarantuje|znaczy|oznacza)[^.;\n]{0,60}(?:niezmienn|ze (?:obiekt|wektor)[^.;\n]{0,30}nie zmieni|innymi)|'
                               r'(?:wywolujac|ktos inny|inny kod)\w*[^.;\n]{0,60}(?:moze|ma)[^.;\n]{0,30}(?:zmieni|modyfik|niestal|zwykl)|'
                               r'dotyczy (?:tylko )?(?:tej )?referencji')
    realloc = _has(body, r'realok|przenosi\w*[^.;\n]{0,60}now\w* (?:pamiec|bufor|obszar|miejsc|blok)|now\w* (?:bufor|blok pamieci|obszar pamieci)|'
                         r'(?:przekrocz|zwieksz)\w*[^.;\n]{0,20}pojemnosc|\bcapacity\b')
    invalid = _has(body, r'niewazn|uniewazn|wiszac|dangling|nieaktualn\w* pamiec|zwolnion\w* (?:pamiec|bufor)|stary bufor|'
                         r'niezdefiniowan\w* zachowan|smieci')
    return _score(co_gwarantuje_const=guarantee and not wrong, realokacja=realloc and invalid and not wrong)


# --- 652 ---------------------------------------------------------------------

_LET_PRELUDE = """globalThis.__lb_saved_log = console.log;
globalThis.__lb_output = []; globalThis.__lb_timers = [];
console.log = (...args) => globalThis.__lb_output.push(args);
globalThis.setTimeout = (fn, delay, ...args) => { globalThis.__lb_timers.push(() => fn(...args)); return 1; };
"""
_LET_TEST = """
if (globalThis.__lb_timers.length !== 3 || globalThis.__lb_output.length !== 0) throw Error('oczekiwane trzy odroczone wywołania');
for (const fn of globalThis.__lb_timers) fn();
console.log = globalThis.__lb_saved_log;
if (JSON.stringify(globalThis.__lb_output) !== JSON.stringify([[0],[1],[2]])) throw Error('niepoprawny wynik let');
console.log('PASS');
"""
_THREE_THREES = r'\b3\s*[,;\s]\s*3\s*[,;\s]\s*3\b|trzy ?razy (?:liczb\w* |wartos\w* )?3\b|trzykrotnie (?:liczb\w* )?3\b'


def closure_loop(text, _ref=''):
    from localbench.tasks._internal.shard07_review import _without_js_comments
    from localbench.tasks._internal.fence_strip import _bez_ogrodzenia
    text = _bez_ogrodzenia(text or '')
    s = fold_diacritics(text).casefold()
    prose = re.sub(r'(?s)```(?:js|javascript|mjs|node)\b.*?```', ' ', s).replace('`', '')
    output = bool(re.search(_THREE_THREES, prose))
    shared = bool(re.search(r'\bvar\b', s)) and bool(re.search(r'wspoln|ten sam|te sama|jedn\w*\s+zmienn|funkcyjn', prose))
    for clause in re.split(r'[.;\n]', prose):
        if re.search(r'\b(?:to samo|jedno wspolne)\s+wiazanie\b', clause) and re.search(
                r'\b(?:odczyt\w*|czyta\w*|widz\w*|przechwyt\w*|po\s+(?:zakonczeniu\s+)?petli)\b', clause):
            shared = True
    let_still_three = any(re.search(r'\blet\b', clause) and re.search(r'\b(?:tez|rowniez|nadal|takze)\b', clause)
                          and re.search(_THREE_THREES, clause) for clause in re.split(r'[.;\n]', prose))
    code = _without_js_comments(extract_code(text, ('js', 'javascript', 'mjs', 'node')) or '')
    fixed, detail = False, 'brak kodu z let'
    if re.search(r'\bfor\s*\(\s*let\s+\w+\s*=\s*0', code):
        runtime, detail = js_eval('', _LET_TEST)('```js\n' + _LET_PRELUDE + code + '\n```', '')
        fixed = bool(runtime) and not let_still_three
    score, flags = _score(wynik_3_3_3=output, wspolna_zmienna=shared, poprawka_let=fixed)
    # Jak w dotychczasowym graderze (regresje 1381/1382): niepełna odpowiedź nie przekracza progu zaliczenia.
    return (score if score == 1 else min(score, .5)), f'{flags} | {detail}'


closure_loop.requires_exec = True


# --- 653 ---------------------------------------------------------------------

_ARCH_PARTS = {
    'a': (r'(?:arm64|aarch64|\barm\b)[^\n]{0,80}(?:x86|amd64)|(?:x86|amd64)[^\n]{0,80}(?:arm64|aarch64|\barm\b)|'
          r'architektur\w*[^.;\n]{0,40}(?:nie (?:pasuj|zgadz)|niezgodn|inn)|niezgodn\w* architektur',
          r'chmod|uprawnien\w* do wykonania|shebang'),
    'b': (r'emulac|qemu|binfmt|rosetta', r'wiekszy|wolniej sie pobiera'),
    'c': (r'--platform[= ]\S*(?:amd64\S*arm64|arm64\S*amd64)|manifest (?:create|list)|imagetools create|'
          r'multi[- ]?(?:arch|platform)\w*[^.;\n]{0,40}(?:manifest|jeden tag)',
          r'wybier\w*[^.;\n]{0,20}(?:tag|obraz)\w* recznie|recznie[^.;\n]{0,20}wybier'),
    'd': (r'manifest inspect|imagetools inspect|image inspect|docker inspect|skopeo inspect|crane (?:config|manifest)',
          r'docker run[^\n]{0,60}uname'),
}


def multiarch_image(text, _ref=''):
    raw = fold_diacritics(text or '').casefold()
    fields = _parts(raw)
    labelled = len(fields) > 1
    flags = {}
    for name, (good, bad) in _ARCH_PARTS.items():
        field = fields.get(name, '') if labelled else raw
        flags[name] = _has(field, good) and not _has(field, bad)
    return _score(**flags)


# --- 654 ---------------------------------------------------------------------

def umask_assignment(text, _ref=''):
    body = (text or '').casefold()
    pairs = re.findall(r'\bplik\s*:\s*0?(\d{3})\s*[,;]\s*katalog\s*:\s*0?(\d{3})\b', body)
    if not pairs:
        return 0.0, 'brak wymaganego formatu plik: X, katalog: Y'
    if any(pair != ('644', '755') for pair in pairs):
        return 0.0, f'przypisania {pairs}; oczekiwane wyłącznie plik 644, katalog 755'
    return 1.0, 'plik 644, katalog 755'


# --- 655 ---------------------------------------------------------------------

def symbol_split(text, _ref=''):
    body = _text(text)
    public_out = _asserts(body, r'(?:publiczn|okrojon|stripped)\w*[^.;\n]{0,40}(?:symbol|pdb)[^.;\n]{0,80}(?:na zewnatrz|zewnetrzn|dostawc|'
                                r'serwer\w* symboli|udostepni|trafiaj)|(?:na zewnatrz|zewnetrzn\w*|udostepni\w*|wystaw\w*|serwer\w*)[^.;\n]{0,60}'
                                r'(?:publiczn|okrojon|stripped)|(?:publiczn|okrojon)\w* (?:symbol|pdb)\w* na zewnatrz')
    private_in = _asserts(body, r'(?:prywatn|peln)\w*[^.;\n]{0,40}(?:symbol|pdb)?[^.;\n]{0,80}(?:wewnatrz|w firmie|u siebie|wewnetrzn|zostaj|'
                                r'nie wychodz)|(?:wewnatrz|w firmie|wewnetrzn\w*)[^.;\n]{0,60}(?:prywatn|peln)\w* (?:symbol|pdb)')
    leak = _asserts(body, r'(?:udostepnij|daj|dawaj|wyslij)\w*[^.;\n]{0,30}(?:peln|prywatn)\w*(?: (?:symbol|pdb))?|'
                          r'symbol\w*[^.;\n]{0,20}nie zdradzaj')
    swapped = _asserts(body, r'publiczn\w* (?:symbol|pdb)\w*[^.;\n]{0,40}(?:zawieraj|maj)\w*[^.;\n]{0,20}(?:typ|zmienn\w* lokaln|numer\w* lini)')
    lost = _asserts(body, r'(?:bez|brak\w*|nie (?:ma|zobacz\w*|widzi|zawiera\w*|pokaz\w*)|traci)[^.;\n]{0,60}(?:\btyp|zmienn\w* lokaln|'
                          r'pol\w* struktur|struktur|numer\w* lini|lini\w* kodu|zrodl)')
    return _score(rozdzial_symboli=public_out and private_in and not leak and not swapped, strata=lost and not swapped and not leak)


# --- 656 ---------------------------------------------------------------------

def js_default_named(text, _ref=''):
    body = _text(text).replace('`', '')
    raw = fold_diacritics(text or '').casefold().replace('`', '')
    wrong = _asserts(body, r'default[^.;\n]{0,40}(?:wymaga|w klamrach|pod dokladn)|(?:export const|nazwan\w*)[^.;\n]{0,40}(?:pod dowoln|dowoln\w* nazw)|'
                           r'default[^.;\n]{0,30}ulatwia')
    default = _has(body, r'default[^.;\n]{0,80}(?:dowoln\w* nazw|dowolnie nazw|\bjed(?:en|na|nej)\b|domysln|bez klamer|wybierana)')
    named = _has(body, r'(?:\bconst\b|nazwan|named)[^.;\n]{0,80}(?:nazw\w*[^.;\n]{0,20}(?:musi|zgadza|ta sama|tej samej|dokladn|identyczn)|'
                       r'w klamrach|\bwiele\b)|eksport\w* nazwan|named export')
    examples = (_has(raw, r'import\s+[a-z_$][\w$]*\s+from\s') and _has(raw, r'import\s*\{\s*[\w$]+[^}]*\}'))
    refactor = any(_has(part, r'utrudn|trudniejsz|rozjezdzaj|nie powiaz|nie znajdzie|nie przenosi|nie aktualiz')
                   and _has(part, r'dowoln|inaczej|nie musi odpowiadac|rozn\w* nazw')
                   for part in re.split(r'(?<=[.!?])\s+|\n+', body))
    return _score(roznica=default and named and not wrong, przyklady_importu=examples and not wrong, refaktor=refactor and not wrong)


# --- 657 ---------------------------------------------------------------------

def service_types(text, _ref=''):
    body = _text(text)
    segments = _segments(body, {'clusterip': r'clusterip', 'nodeport': r'nodeport', 'loadbalancer': r'loadbalancer|load balancer',
                                'ingress': r'\bingress'})
    def described(name, pattern, forbidden=None):
        return any(_has(part, pattern) and not (forbidden and _has(part, forbidden)) for part in segments[name])
    types = (described('clusterip', r'wewnatrz|wewnetrzn|tylko w klastrze|wylacznie w klastrze|w obrebie klastra', r'kazd\w* wez|zewnetrzn')
             and described('nodeport', r'kazd\w* wez|na wezl|ip wezla|wezla')
             and described('loadbalancer', r'zewnetrzn|chmur|publiczn|balanser|load balancer'))
    ingress = ' '.join(segments['ingress'])
    routing = (_has(ingress, r'host|domen|sciezk|\bpath|\burl') and _has(ingress, r'kieruj|rout|przekierow|regul|rozdziel')
               and _has(ingress, r'http'))
    shared = _has(ingress, r'(?:jeden|jedno|jednym|wspoln|pojedyncz)\w*[^.;\n]{0,60}(?:balanser|load ?balancer|wejsci|adres|kontroler)'
                           r'[^.;\n]{0,80}(?:wiele|wielu|kazd|wszystk)|mniej\w*[^.;\n]{0,30}(?:adres|balanser|koszt)')
    return _score(trzy_typy=types, ingress_routing=routing, wspolne_wejscie=shared)


# --- 658 ---------------------------------------------------------------------

_COPY_VALUE = r'(?:preservenewest|always)'


def msbuild_copy(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    cause = _asserts(body, r'(?:nie (?:jest |zostaje )?kopiowan|nie trafia|brak\w* pliku)[^.;\n]{0,60}(?:wyjsc|publi|output|bin|obok)|'
                           r'(?:katalog\w* robocz\w*|working directory)[^.;\n]{0,60}(?:projekt|zrodl)')
    wrong_cause = _asserts(body, r'publikuj\w*[^.;\n]{0,30}(?:w konfiguracji )?debug|-c debug|blad\w* release')
    copy = bool(re.search(r'copyto(?:output|publish)directory\s*=\s*"' + _COPY_VALUE + r'"|<copyto(?:output|publish)directory>\s*' + _COPY_VALUE, raw))
    families = {'kopiowanie'} if copy else set()
    if copy and re.search(r'<content\b', raw) and re.search(r'<none\b', raw):
        families.add('drugi_element')
    if re.search(r'<embeddedresource\b', raw):
        families.add('zasob_osadzony')
    return _score(przyczyna=cause and not wrong_cause, rozwiazanie_1=bool(families), rozwiazanie_2=len(families) >= 2)


# --- 659 ---------------------------------------------------------------------

def coroutine_blocking(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'kazd\w* korutyn\w*[^.;\n]{0,20}(?:ma|dostaje) (?:wlasn|osobn)\w* watek|'
                           r'suspend(?:\s+(?!nie\b)\S+){0,4}\s+automatyczn\w*\s+(?:\S+\s+){0,3}(?:w tle|do tla|na inny watek)|'
                           r'(?:to |jest )bezpieczn')
    blocking = _asserts(body, r'(?:blokuj|zablokuj|zajmuj|wstrzymuj)\w*[^.;\n]{0,30}(?:watek|watku)|(?:watek|watku)[^.;\n]{0,40}'
                              r'(?:stoi|zablokowan|blokowan|nie moze)|zamiast (?:ja )?zawies|nie zawiesza')
    others = _asserts(body, r'(?:inn\w*|pozostal\w*|wszystk\w*|wiel\w*|setki)\s+(?:\w+\s+){0,2}korutyn\w*[^.;\n]{0,80}(?:nie mog|czeka|stoj|stoi|'
                            r'przestaj|nie wykon|zablok)|korutyn\w*[^.;\n]{0,40}(?:dziel|wspoldziel)\w*[^.;\n]{0,20}watk|'
                            r'(?:\bui\b|interfejs|main)[^.;\n]{0,40}(?:zamarz|przestaje (?:reagowac|odpowiadac)|nie reaguje|\banr\b)|'
                            r'wyczerpan\w* (?:puli|watkow)|zakleszcz|deadlock')
    return _score(blokada_watku=blocking and not wrong, skutek_dla_innych=others and not wrong)


# --- 660 ---------------------------------------------------------------------

def sourced_script(text, _ref=''):
    body = _text(text)
    wrong_reason = _asserts(body, r'source\W*(?:\S+\s+){0,3}(?:uruchamia|wykonuje)\s+(?:skrypt\s+)?w (?:podpowlo|osobn\w* proces|subshell)')
    reason = _asserts(body, r'(?:biezac|aktualn|tej samej|twojej|obecn)\w* (?:powlo|sesj|shell)|'
                            r'(?:bez|nie (?:tworzy|powstaje|uruchamia)\w*) (?:\w+ )?(?:podpowlok|osobn\w* proces|subshell)')
    fix = _asserts(body, r'(?:uruchom|wywolaj|uzyj|zamknij|opakuj|zrob)\w*[^.;\n]{0,50}(?:bash \S+|\./\S+|\bsh \S+|osobn\w* proces|podpowlo|'
                         r'\(|funkcj|pushd)|(?:rozwiazanie|naprawa|poprawka)\w*:?\s*(?:bash \S+|\./\S+|\bsh \S+)|pushd|popd|'
                         r'\blocal\s+[a-z_]\w*\s*=|jako local|zmienn\w* local|\(\s*(?:source|\.|cd)\s')
    exit_fix = _asserts(body, r'(?:dodaj|wstaw|uzyj)\w*[^.;\n]{0,20}exit')
    return _score(biezaca_powloka=reason and not wrong_reason, naprawa=fix and not exit_fix)


# --- 661 ---------------------------------------------------------------------

def compose_hostname(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold().replace('`', '')
    host_claim = _asserts(body, r'localhost[^.;\n]{0,40}(?:wskazuje|oznacza|to)\s+(?:na )?host')
    reason = _asserts(body, r'localhost[^.;\n]{0,80}(?:ten sam|tego samego|sam kontener|samego siebie|wlasn|kontener aplikacji|wewnatrz kontenera)|'
                            r'(?:wlasn|osobn)\w* (?:stos\w* sieciow|network namespace|przestrzen\w* sieciow)')
    address = (re.search(r'db_host\s*[:=]\s*(?!localhost|127)[a-z][\w-]*', raw)
               or _asserts(body, r'(?:po |przez |uzyj\w* )nazw\w* uslug|nazw\w* uslug\w*[^.;\n]{0,40}(?:jako|zamiast|w db_host|rozwiaz|dns)'))
    return _score(localhost_to_kontener=reason and not host_claim, nazwa_uslugi=bool(address) and not host_claim)


# --- 662 ---------------------------------------------------------------------

def nuget_pack(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    command = _asserts(body, r'dotnet pack|nuget(?:\.exe)? pack') and not _asserts(body, r'dotnet build[^.;\n]{0,40}(?:pakiet|automatycznie)')
    place = _has(raw, r'<(?:version|authors|packageid)>') or _asserts(body, r'(?:w|do) (?:pliku )?\.?(?:csproj|nuspec)|plik\w* (?:projektu|\.?csproj|\.?nuspec)')
    wrong_place = _asserts(body, r'assemblyinfo|appsettings|packages\.config')
    fields = _has(raw, r'version|wersj|author|autor|packageid')
    return _score(polecenie=command, metadane=place and fields and not wrong_place)


# --- 663 ---------------------------------------------------------------------

def activity_lifecycle(text, _ref=''):
    body = fold_diacritics(text or '').casefold()
    starts = [re.search(r'\b' + name + r'\b', body) for name in ('oncreate', 'onstart', 'onresume')]
    order = all(starts) and starts[0].start() < starts[1].start() < starts[2].start()
    if not order:
        return 0.0, 'wymagana kolejność onCreate → onStart → onResume'
    restore = _has(body, r'oncreate\s*\(\s*(?:bundle\s+)?savedinstancestate|oncreate[^.;\n]{0,60}(?:savedinstancestate|bundle)|'
                         r'onrestoreinstancestate|viewmodel')
    wrong = _asserts(_text(text), r'(?:odtworz|odczytaj|przywroc)\w*[^.;\n]{0,40}w (?:ondestroy|onpause|onresume|onstop)')
    return _score(kolejnosc=order, odtworzenie_stanu=restore and not wrong)


# --- 664 ---------------------------------------------------------------------

_MODULE_SAFETY = {
    'wersje': r'wersjonow|semver|semantyczn\w* wersj|requiredversion|minimumversion|przypi\w*[^.;\n]{0,20}wersj|pinowan',
    'podpis': r'podpis|certyfikat|allsigned|authenticode',
    'testy': r'\btest|pester|\bci\b|potok|pipeline|przeglad|pull request|codeowners|\blint',
}
_MODULE_RISKS = {
    'zgodnosc': r'(?:psuje|lamie|zlama|rozbij)\w*[^.;\n]{0,60}(?:wszystk|zespol|skrypt|zgodnos)|zmian\w*[^.;\n]{0,30}(?:niezgodn|lamiac)|breaking',
    'waskie_gardlo': r'waski\w* gardl|bottleneck|czeka\w*[^.;\n]{0,30}(?:akceptac|zmian|przeglad)',
    'wersje': r'rozn\w* wersj|konflikt\w* (?:wersji|zaleznosci)|star\w* wersj|cicho dostaj',
    'lancuch_dostaw': r'podmienion|niezaufan|supply|zlosliw',
    'wlasciciel': r'brak\w* wlasciciel',
    'migracja': r'nadal kopiuj|migracj\w*[^.;\n]{0,30}bolesn',
}


def shared_module(text, _ref=''):
    body = _text(text)
    copies = _asserts(body, r'skopiowa\w*[^.;\n]{0,30}(?:do kazdego|funkcj)|recznie synchroniz|nic nie moze pojsc')
    module = _asserts(body, r'(?:modul|pakiet|bibliotek|paczk)\w*[^.;\n]{0,80}(?:repozytori|galeri|rejestr|\bfeed|publik|import)|'
                            r'(?:publik|wydaj|wydaw)\w*[^.;\n]{0,40}(?:rejestr|repozytori|galeri|\bfeed)|(?:\brepo\b|repozytori)\w*[^.;\n]{0,40}(?:modul|bibliotek|pakiet)|'
                            r'import-module|publish-module|install-module|\.psm1|\.psd1')
    safety = {name for name, pattern in _MODULE_SAFETY.items() if _asserts(body, pattern)}
    risks = {name for name, pattern in _MODULE_RISKS.items() if _asserts(body, pattern)}
    return _score(wspolny_modul=module and not copies, bezpieczne_uzycie=len(safety) >= 2 and not copies,
                  zagrozenia=len(risks) >= 2 and not copies)


# --- 665 ---------------------------------------------------------------------

def dependent_property(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'(?:zapisz|zapisac|przechowuj)\w*[^.;\n]{0,30}sum\w*[^.;\n]{0,30}(?:raz|w konstruktorze|osobn\w* pol)|'
                           r'powiadomieni\w* nie (?:sa )?potrzebn|widok sam wykryje')
    computed = _asserts(body, r'(?:wyliczan|oblicz|pochodn|getter|computed|liczon)\w*[^.;\n]{0,60}(?:\bz\b|na podstawie|skladnik|pol|zrodl|=>|\+)')
    notify = _asserts(body, r'(?:brak\w*|nie (?:jest|ma|zglasza|wywoluje)|nikt nie|musi|trzeba|powinn\w*)[^.;\n]{0,60}'
                            r'(?:powiadom|propertychanged|notyfik|zdarzen|reaktywn|mechanizm\w* (?:aktualiz|odswiez))')
    return _score(wartosc_wyliczana=computed and not wrong, powiadomienie=notify and not wrong)


# --- 666 ---------------------------------------------------------------------

_TAR_PITFALLS = {
    'kolejnosc': r'(?:peln|bazow)\w*[^.;\n]{0,60}(?:przyrost|kolejn)[^.;\n]{0,40}(?:kolejnosc|po kolei|kolejno)|w (?:odpowiedniej |wlasciwej )?kolejnosci|po kolei',
    'usuwanie': r'(?:usun|skasow|znikn)\w*[^.;\n]{0,80}(?:odtwarz|przywrac|ekstrak|katalog\w* docelow)|(?:odtwarz|przywrac|restore)\w*[^.;\n]{0,80}(?:usuwa|usunie|usuniec|kasuje)',
    'snapshot': r'(?:snapshot|plik\w* stanu|\.snar|\.snap)\w*[^.;\n]{0,80}(?:nadpis|kopi|zgubi|utrat|zachowa|poza|niespojn)|(?:zgubien|utrat|usuniec)\w*[^.;\n]{0,30}(?:snapshot|pliku stanu)',
    'urzadzenie': r'inode|i-wez|urzadzeni|zamontow|\bnfs\b|--no-check-device',
    'czasy': r'\bctime\b|\bmtime\b|\btouch\b|chmod',
    'metadane': r'(?:spojn|stal|te same)\w* (?:sciezk|uprawnien)|wlascicie|--numeric-owner|\bacl|xattr',
    'przerwanie': r'przerwan\w*[^.;\n]{0,40}(?:backup|kopi|archiw)',
}


def tar_incremental(text, _ref=''):
    body = _text(text)
    state = _has(body, r'snapshot|plik\w* (?:stanu|snapshot|metadanych)|\.snar|\.snap|-g\b|listed-incremental=\S+')
    full = _has(body, r'pierwsz\w*[^.;\n]{0,60}(?:peln|poziom 0|level 0)|(?:brak\w*|nie istnieje|bez)[^.;\n]{0,40}(?:pliku|snapshot)[^.;\n]{0,60}peln|'
                      r'(?:peln|bazow)\w*[^.;\n]{0,10}(?:kopi|archiw)|poziom\w* 0')
    changes = _has(body, r'tylko[^.;\n]{0,40}(?:zmian|nowe|zmienion|roznic)|(?:zmian|roznic)\w*[^.;\n]{0,30}od')
    wrong = _asserts(body, r'\bmd5\b|sum\w* kontroln|nie potrzebuje[^.;\n]{0,20}(?:zadnego )?(?:pliku stanu|snapshot)|nie ma (?:tu )?pulapek')
    pitfalls = {name for name, pattern in _TAR_PITFALLS.items() if _asserts(body, pattern)}
    return _score(mechanizm=state and full and changes and not wrong, pulapki=len(pitfalls) >= 2 and not wrong)


# --- 667 ---------------------------------------------------------------------

def toolchain_update(text, _ref=''):
    body = _text(text)
    diagnose = _asserts(body, r'(?:porownaj|sprawdz|ustal|odczytaj|przeczytaj|zapisz|zweryfikuj)\w*[^.;\n]{0,60}(?:wersj|co sie zmienil|log|zgodnos|kompatybil|changelog|release notes)|'
                              r'\bbisect')
    latest = _asserts(body, r'zawsze[^.;\n]{0,30}(?:najnowsz|latest)|latest[^.;\n]{0,20}\b(?:zeby|aby)\b')
    secure = _asserts(body, r'przypi|\bpin|zamroz|zablokowan\w* wersj|wrapper\w* w repozytorium|lockfile|\block\b|konkretn\w* (?:wersj|dystrybucj)|'
                            r'bez `?\+|stal\w* wersj|wersj\w*[^.;\n]{0,30}(?:w repozytorium|zamrozon)')
    return _score(diagnoza=diagnose, zabezpieczenie=secure and not latest)


# --- 668 ---------------------------------------------------------------------

def pwsh_old_logs(previous):
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        code = re.sub(r'#[^\n]*', '', fold_diacritics(text or '').casefold())
        reversed_age = (re.search(r'lastwritetime\s*-(?:gt|ge)\s*\(\s*get-date\s*\)', code)
                        or re.search(r'\(\s*get-date\s*\)\.adddays\(\s*-30\s*\)\s*-(?:lt|le)\s*\$_\.lastwritetime', code))
        if reversed_age:
            return 0.0, 'odwrócony warunek wieku (nowsze niż 30 dni) | ' + detail
        size = re.search(r'(?:select-object|format-table|format-list|\bft\b|\bselect\b)[^\n|]*\blength\b|\$_\.length|@\{[^}]*length', code)
        if not size:
            return min(score, .5), 'brak rozmiaru w wyniku | ' + detail
        return score, detail
    return evaluate


pwsh_old_logs.wraps_previous = True


# --- 669 ---------------------------------------------------------------------

def flicker_levels(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'(?:zbyt|za) rzadk\w* odswiez|refresh\(\)[^.;\n]{0,30}(?:w petli|co \d)|doevents')
    cause = _has(body, r'(?:czysc|czyszcz|kasow|wymaz|erase)\w*[^.;\n]{0,40}(?:tl|tlo)|(?:tlo|tla)[^.;\n]{0,40}(?:czysc|czyszcz|kasow)|'
                       r'posredni|etapami|w kilku krokach|bezposrednio na ekran')
    levels = [_has(body, r'doublebuffer|podwojn\w* buforow|double buffer'),
              _has(body, r'bitmap|bufferedgraphics|offscreen|poza ekranem|wlasn\w* bufor|reczn\w* bufor|bufor\w* w pamieci'),
              _has(body, r'invalidate\s*\(\s*(?:rect|rectangle|new rectangle|obszar|region)|(?:tylko|jedynie)[^.;\n]{0,30}(?:zmienion|brudn)\w*[^.;\n]{0,20}'
                         r'(?:obszar|prostokat|fragment)|mniejsz\w* obszar\w* odswiez|brudn\w* prostokat|poza onpaint|ogranicz\w* obszar')]
    if wrong:
        return 0.0, 'zalecenie częstszego odświeżania lub DoEvents'
    return (int(cause) + sum(levels)) / 4, f'przyczyna={cause}, poziomy={levels}'


# --- 671 ---------------------------------------------------------------------

def ui_thread_marshal(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'checkforillegalcrossthreadcalls\s*=\s*false'):
        return 0.0, 'wyłączenie kontroli wywołań międzywątkowych'
    raw = fold_diacritics(text or '').casefold()
    marshal = (_asserts(body, r'(?:przez|uzyj\w*|wywol\w*|przekaz\w*|aktualizuj\w*|wykonaj\w*|wykonuj\w*)[^.;\n]{0,50}'
                              r'(?:begininvoke|\binvoke\b|dispatcher|synchronizationcontext|progress)')
               or _has(raw, r'\.(?:begin)?invoke\s*\(|dispatcher\.(?:begin)?invoke'))
    check = _asserts(body, r'invokerequired[^.;\n]{0,80}(?:false|falsz)[^.;\n]{0,80}(?:uchwyt|handle)|(?:uchwyt|handle)[^.;\n]{0,60}(?:nie (?:zostal|istnieje|utworz)|'
                           r'jeszcze nie|zniszcz)|\bwyscig|race condition|(?:zamkni|usuni|dispose|zutylizow)\w*[^.;\n]{0,60}(?:miedzy|zanim|przed)|miedzy sprawdzeniem a')
    return _score(przekazanie_do_watku_ui=marshal, dlaczego_sprawdzenie_nie_wystarcza=check)


def _with_vb_contradictions(evaluate):
    # Strażnik jawnych fałszywych tez z `shard08_contradictions` (regresje 1444–1447), łącznie z obsługą odrzucenia.
    from localbench.tasks._internal.shard08_contradictions import PATTERNS, wrap
    return wrap(evaluate, PATTERNS['vb-u-watki-a-forma'])


def _with_tar_guard(evaluate):
    # Strażnik tezy o nieusuwanych plikach z `tools_review` (regresje 0460, 0461, 0566).
    from localbench.tasks._internal.tools_review import wrap
    return wrap(evaluate, 'tar')


# --- 672 ---------------------------------------------------------------------

def pipeline_shape(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    wrong = _asserts(body, r'zawsze (?:jest )?tablic|\bx\s*\[0\]\s+(?:juz\s+)?(?:sie\s+)?nie (?:uda|zadziala|dziala)|'
                           r'\.count[^.;\n]{0,40}(?:\$null|nie (?:dziala|istnieje))')
    shape = (_has(body, r'(?:zero|\b0\b|brak)\w*[^.;\n]{0,40}\$?null')
             and _has(body, r'(?:jeden|\b1\b|jednego)\w*[^.;\n]{0,40}(?:pojedyncz|skalar|sam obiekt|obiekt\b|nie tablic)')
             and _has(body, r'(?:wiele|wielu|wiecej|kilka)[^.;\n]{0,40}(?:tablic|object\[\]|array)'))
    array = _has(raw, r'@\(\s*get-process|\[array\]\s*\$x|\$x\s*=\s*@\(|@\([^)]*\)')
    return _score(ksztalt=shape and not wrong, wymuszenie_tablicy=array and not _asserts(body, r'zawsze (?:jest )?tablic'))


# --- 673 ---------------------------------------------------------------------

def wpf_resources(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'skopiuj\w*[^.;\n]{0,30}(?:do )?(?:zasobow )?kazdego widoku|lokaln\w*[^.;\n]{0,20}(?:sa )?ignorowan|'
                           r'zawsze bierze pierwsz\w* zasob')
    shared = _asserts(body, r'(?:resourcedictionary|slownik\w* zasob|app\.xaml|application\.resources|mergeddictionaries|theme\.xaml)|'
                            r'(?:wspoln|globaln|jedn\w* miejsc)\w*[^.;\n]{0,40}(?:zasob|styl|slownik)')
    lookup = _asserts(body, r'(?:najblizsz|blizej|najpierw)[^.;\n]{0,80}(?:element|kontrolk|rodzic|drzew|zasob)|(?:rodzic|drzew\w* (?:logiczn|elementow)|'
                            r'w gore drzewa)[^.;\n]{0,80}(?:application|aplikacj|okn|system)|przeslania|zakres\w*[^.;\n]{0,60}(?:blizej|wygrywa|pierwszenstw)')
    key = _has(body, r'x:key|klucz|targettype|bez klucza|domysln\w* styl|styl\w* domysln|jawn\w*[^.;\n]{0,30}(?:wskazan|przypisan|klucz)')
    return _score(wspolny_slownik=shared and not wrong, wybor_zasobu=lookup and key and not wrong)


# --- 674 ---------------------------------------------------------------------

def semver_dependencies(text, _ref=''):
    body = _text(text)
    meaning = (_has(body, r'(?:major|glown)\w*[^.;\n]{0,60}(?:niezgodn|niekompatybil|lam|zlam|breaking)')
               and _has(body, r'(?:patch|latk)\w*[^.;\n]{0,60}(?:poprawk|napraw|bug|bled)'))
    star = _asserts(body, r'(?:zawsze|deklaruj)[^.;\n]{0,30}`?\*`?[^.;\n]{0,30}(?:najnowsz|bezpieczn)|najnowsz\w* wersj\w* (?:jest )?najbezpieczn')
    declare = _asserts(body, r'zakres\w*[^.;\n]{0,60}(?:gorn|do (?:kolejnej|nastepnej) (?:glown|major)|\[\d|\(|<\s*\d|\^|~)|\[\d[\d.]*\s*,\s*\d[\d.]*\)|'
                             r'plik\w* blokad|lock ?file|packages\.lock\.json|restorepackageswithlockfile|lockfile|'
                             r'przypi\w*[^.;\n]{0,30}(?:dokladn|wersj)|dokladn\w* wersj|pinowan')
    return _score(znaczenie_numerow=meaning and not star, deklarowanie_zaleznosci=declare and not star)


# --- 675 ---------------------------------------------------------------------

def virtual_destructor(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'(?:destruktor|on)\w*[^.;\n]{0,30}(?:jest )?automatycznie wirtualn|wywolaj\w* sie oba destruktor|nic zlego sie nie dzieje'):
        return 0.0, 'teza, że destruktor staje się wirtualny automatycznie'
    ub = _has(body, r'niezdefiniowan\w* zachowan|zachowan\w* niezdefiniowan|undefined behavio|\bub\b')
    effect = _has(body, r'(?:destruktor|~)\w*[^.;\n]{0,40}(?:pochodn|derived)[^.;\n]{0,60}(?:nie (?:zostanie|wykona|wywola|uruchomi)|sie nie)|'
                        r'nie (?:zostanie|wykona sie|wywola sie|uruchomi sie)[^.;\n]{0,40}(?:~derived|destruktor\w* (?:klasy )?pochodn)|'
                        r'tylko destruktor\w* baz|wyciek\w*[^.;\n]{0,40}(?:zasob|pamiec|pochodn)|zasob\w*[^.;\n]{0,40}wyciek')
    fix = _has(body, r'virtual\s+~\w+|wirtualn\w* destruktor\w*[^.;\n]{0,40}(?:w baz|klasy baz|bazow)|destruktor\w*[^.;\n]{0,20}(?:musi|powinien) byc wirtualn|'
                     r'chronion\w* (?:nie-?wirtualn|destruktor)|'
                     r'bazow\w*[^.;\n]{0,30}(?:potrzebuj|musi miec|powinn\w* miec|wymaga)\w*[^.;\n]{0,15}wirtualn\w* destruktor')
    return _score(zachowanie_niezdefiniowane=ub, typowy_skutek=effect, poprawka=fix)


# --- 676 ---------------------------------------------------------------------

def find_exec_batches(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    all_at_once = _asserts(body, r'\+[^.;\n]{0,40}(?:zawsze )?(?:wszystkie|cala list)[^.;\n]{0,40}(?:jedn\w* (?:proces|wywolan)|naraz)[^.;\n]{0,60}'
                                 r'(?:przekracza|arg_max)|przekracza\w* (?:limit|arg_max)[^.;\n]{0,40}(?:z|przy) \+')
    # `_text` usuwa `\;` (odstęp LaTeX-a), więc wariant ze średnikiem sprawdzamy w surowym tekście.
    per_file = (_has(raw, r'\;[^\n]{0,80}(?:osobno|kazd\w* (?:plik|sciezk)|dla kazde|jedno wywolanie na plik)')
                or _has(body, r'osobno dla kazde\w* (?:pliku|sciezki)|jedno wywolanie na plik|dla kazdej sciezki osobno|(?:kazd\w* (?:plik|sciezk))\w*[^.;\n]{0,40}osobn'))
    batch = _has(body, r'\+[^\n]{0,60}(?:parti|grup|wiele (?:plikow|sciezek|argumentow)|jedno wywolanie na parti)|(?:parti|grupami)[^.;\n]{0,60}(?:argument|plik|sciezk)')
    safe = (_has(raw, r'-exec\s+[\w./]+(?:\s+-\S+)*\s+(?:--\s+)?\{\}\s*\+|\s-delete\b')
            or _has(raw, r'-print0[^\n]*\|\s*xargs\s+(?:-\w+\s+)*-0'))
    unsafe = _has(raw, r'find[^\n|]*\|\s*xargs\s+(?!.*-0)') and not _has(raw, r'-print0')
    return _score(roznica=per_file and batch and not all_at_once, bezpieczne_uzycie=safe and not (unsafe and not _has(raw, r'-delete|\{\}\s*\+')))


def find_exec_checked(text, reference=''):
    # Strażnik jawnych fałszywych tez z `shard08_contradictions` (regresje 1444, 1445), łącznie z obsługą odrzucenia.
    from localbench.tasks._internal.shard08_contradictions import PATTERNS, wrap
    return wrap(find_exec_batches, PATTERNS['bash-v-cytowanie-w-find-exec'])(text, reference)


# --- 677 ---------------------------------------------------------------------

def singleton_dbcontext(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'singleton\w*[^.;\n]{0,30}(?:jest )?najwydajniejsz|(?:dodaj|uzyj)\w* `?lock`?[^.;\n]{0,30}(?:wokol|kazdego)'):
        return 0.0, 'utrzymanie singletonu (lock, „najwydajniejszy”)'
    concurrency = _has(body, r'(?:nie jest|nie sa) (?:bezpieczn\w* watkowo|thread-safe|thread safe)|thread-unsafe|(?:rownoczesn|rownoleg|jednoczesn|wspolbiezn)\w*[^.;\n]{0,60}(?:ten sam kontekst|tym samym kontekscie|jeden kontekst)')
    stale = _has(body, r'(?:change ?tracker|identity map|sledzen\w*|tracking)[^.;\n]{0,100}(?:zwraca|trzyma|wczytan|zapamietan|z pamieci|stare|nieaktualn|niewidoczn)|'
                       r'(?:stare|nieaktualn)\w* (?:encj|dane|instancj)[^.;\n]{0,60}(?:sledz|tracker|cache|pamiec)') or (
        _has(body, r'sledzen|tracker|identity map|\bcache\b')
        and _has(body, r'(?:widz\w*|zwraca\w*|dostaj\w*)\s+(?:\w+\s+){0,2}(?:stare|nieaktualn)\w* (?:encj|dane|obiekt|instancj)'))
    memory = _has(body, r'(?:sledzon|encj|tracker|changetracker)\w*[^.;\n]{0,80}(?:gromadz|rosn|rosnie|narasta|nie (?:sa |jest )?(?:nigdy )?zwalnian|nigdy nie)|'
                        r'(?:nigdy nie jest|nie jest nigdy) (?:usuwany|zwalniany)')
    lifetime = _has(body, r'\bscoped\b|na (?:jedno )?zadanie|per[- ]request|jeden (?:kontekst|dbcontext|egzemplarz) na zadanie|adddbcontext')
    return (sum([concurrency, stale, memory, lifetime]) / 4,
            f'wspolbieznosc={concurrency}, stare_dane={stale}, pamiec={memory}, cykl_zycia={lifetime}')


# --- 678 ---------------------------------------------------------------------

def kubectl_pod_prefix(previous):
    def evaluate(text, reference=''):
        normalized = '\n'.join(re.sub(r'(?<=\s)(?:pods?|po)/(?=[a-z0-9])', '', line) if 'kubectl' in line else line
                               for line in (text or '').splitlines())
        return previous(normalized, reference)
    return evaluate


kubectl_pod_prefix.wraps_previous = True


# --- 679 ---------------------------------------------------------------------

def heap_growth_evidence(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'jesli rozmiar rosnie,? to wyciek|(?:przejrzyj|przejrzec)[^.;\n]{0,20}kod[^.;\n]{0,40}(?:dodaj|brakujac)'):
        return 0.0, 'wzrost uznany za wyciek albo szukanie w kodzie na oko'
    compare = _has(body, r'(?:snapshot|zrzut|statystyk|!heap|pomiar)\w*[^.;\n]{0,80}(?:porown|kilku|przed i po|roznic|momentach|fazach)|'
                         r'porown\w*[^.;\n]{0,60}(?:snapshot|zrzut|statystyk|sterty|pamieci)')
    attribute = _has(body, r'stos\w* wywolan|stack|umdh|\+ust|sledzen\w* alokacj|profiler\w* alokacj|retained|dominator|kto (?:je )?trzyma|'
                           r'wlasnos|miejsc\w* w kodzie')
    caution = _has(body, r'(?:wzrost|rosnac\w*|rosnie)[^.;\n]{0,60}(?:trop|nie (?:jest )?(?:dowod|przesadza|oznacza)|nie musi)|'
                         r'(?:cache|fragmentac|alokator|pul\w* alokator|zywe obiekty|nie musi oddac|nie zwraca\w* pamieci)')
    return _score(porownanie_pomiarow=compare, przypisanie_do_alokacji=attribute, ostroznosc_wniosku=caution)


# --- 680 ---------------------------------------------------------------------

def ps_terminating(text, _ref=''):
    body = _text(text)
    same = _asserts(body, r'nie ma roznicy|oba zatrzymuj')
    try_only = _asserts(body, r'(?:wystarczy|blok\w*|sam)\s+`?try[^.;\n]{0,60}(?:zamienia|wymusza|zatrzym)|zatrzyman\w*\s+wymusz\w*[^.;\n]{0,130}(?:\balbo|/)\s+blok\w*\s+`?try')
    terminating = _has(body, r'(?<!non-)(?<!non )terminating[^.;\n]{0,60}(?:przerywa|zatrzymuj|konczy|zatrzymujac)')
    non_terminating = _has(body, r'non-?terminating[^.;\n]{0,100}(?:dalej|kontynu|nie przerywa|leci dalej|idzie dalej|trwa dalej|niezatrzymuj)')
    stop = _has(body, r'erroractionpreference\s*=\s*\W?stop|-erroraction\s+stop|-ea\s+stop')
    return _score(roznica=terminating and non_terminating and not same, wymuszenie=stop and not try_only)


# --- 681 ---------------------------------------------------------------------

def viewstate(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'(?:przechowywan\w*|trzyman\w*) w sesji|zawsze (?:silnie )?szyfrowan|bezpiecznie trzymac (?:tam )?has|nigdy nie warto go wylacz')
    what = _has(body, r'stan\w*[^.;\n]{0,40}(?:kontrol|strony|pol)|(?:kontrol|pol)\w*[^.;\n]{0,40}stan')
    transport = _has(body, r'__viewstate|ukryt\w* pol|hidden') and _has(body, r'base64|serializ|postback|odsylan|wraca|z powrotem')
    disable = _has(body, r'(?:wylacz\w*|enableviewstate\s*=\s*"?false)[^.;]{0,40}(?:gdy|dla|przy|jesli|kiedy)[^.;]{0,120}'
                         r'(?:duz|rozmiar|ciezk|grid|list|nie potrzebuj|niepotrzebn|wiazan|nie wymaga)')
    security = _has(body, r'base64[^.;\n]{0,40}(?:to )?nie (?:jest )?szyfrowan|(?:da sie|mozna|kazdy moze)[^.;\n]{0,20}(?:odkodowa|odczyta)|'
                          r'nie (?:trzymaj|przechowuj|umieszczaj)[^.;\n]{0,40}(?:wrazliw|sekret|has)|\bmac\b|enableviewstatemac|machinekey|'
                          r'viewstateencryptionmode|tampering|manipulac|(?:podpis|szyfrowan)\w*[^.;\n]{0,60}(?:chroni|zapobieg|przed|integral|weryfik|wlacz)')
    return (0.0, 'błędne twierdzenie o przechowywaniu lub szyfrowaniu') if wrong else (
        (int(what) + int(transport) + int(disable) + int(security)) / 4,
        f'co={what}, przenoszenie={transport}, wylaczenie={disable}, bezpieczenstwo={security}')


# --- 682 ---------------------------------------------------------------------

def minimal_csproj(text, _ref=''):
    import xml.etree.ElementTree as ET
    source = extract_code(text or '', ('xml', 'csproj', 'msbuild')) or (text or '')
    try:
        root = ET.fromstring(source.strip())
    except ET.ParseError:
        return 0.0, 'brak poprawnego XML'
    if root.tag != 'Project' or 'microsoft.net.sdk' not in (root.get('Sdk') or '').casefold():
        return 0.0, 'brak <Project Sdk="Microsoft.NET.Sdk">'
    props = {child.tag.casefold(): (child.text or '').strip().casefold() for group in root.iter('PropertyGroup') for child in group}
    flags = {'net9': props.get('targetframework') == 'net9.0', 'nullable': props.get('nullable') == 'enable',
             'implicit_usings': props.get('implicitusings') == 'enable'}
    score, detail = _score(**flags)
    if props.get('outputtype') in ('exe', 'winexe'):
        return min(score, .5), detail + ', OutputType=Exe (to nie biblioteka)'
    return score, detail


# --- 683 ---------------------------------------------------------------------

def recycler_roles(text, _ref=''):
    body = _text(text)
    segments = _segments(body, {'adapter': r'\badapter\b', 'viewholder': r'view ?holder', 'layoutmanager': r'layout ?manager'})
    def role(name, pattern, forbidden):
        return any(_has(part, pattern) and not _has(part[:80], forbidden) for part in segments[name])
    roles = (role('adapter', r'dan\w*|dostawc|oncreateviewholder|onbindviewholder|wiaz|tworzy', r'decyduje o ukladzie|rozmieszcz')
             and role('viewholder', r'wiersz|element\w* list|referencj|findviewbyid|opakow|pojedyncz', r'cala list')
             and role('layoutmanager', r'uklad|rozmieszcz|linear|grid|siatk|pozycj', r'dostarcza dane'))
    why = _has(body, r'recykl\w*[^.;\n]{0,40}widok|ponown\w* uzy\w*[^.;\n]{0,30}widok|(?:zastapil|zamiast|wzgledem|w por[oó]wnaniu)[^.;\n]{0,40}listview[^.;\n]{0,120}(?:wymusza|recykl|ponown|viewholder|uklad|animac|elastyczn|wydajn)|'
                     r'listview[^.;\n]{0,120}(?:wymusza|recykl|ponowne uzy|viewholder|animac|elastyczn)')
    notify = _has(body, r'notifyitemchanged[^.;\n]{0,120}(?:tylko|jeden|jednego|pojedyncz|wskazan|ten element|pozycj)') and not _has(
        body, r'notifyitemchanged[^.;\n]{0,40}(?:przeladowuje|odswieza) cal')
    return _score(role_klas=roles, dlaczego_zastapil=why, notify_item_changed=notify)


# --- 684 ---------------------------------------------------------------------

_WHILE_FIXES = {
    'przekierowanie': r'done\s*<\s*(?!<)\S|przekierow\w*[^.;\n]{0,40}(?:plik|wejsc)|bez potoku',
    'process_substitution': r'<\s*<\(|process substitution|podstawieni\w* procesu',
    'lastpipe': r'lastpipe',
    'grupowanie': r'\|\s*\{[^}]*done[^}]*echo',
}


def while_read_subshell(text, _ref=''):
    body = _text(text)
    raw = fold_diacritics(text or '').casefold()
    wrong = _asserts(body, r'read\w*[^.;\n]{0,30}resetuje|export\w* licznik')
    cause = _asserts(body, r'(?:potok|\brur|pipe|\|)[^\n]{0,120}(?:podpowlo|subshell|osobn\w* proces)|(?:podpowlo|subshell)\w*[^\n]{0,120}(?:potok|\brur|pipe)')
    fixes = {name for name, pattern in _WHILE_FIXES.items() if _has(raw, pattern) or _has(body, pattern)}
    return _score(przyczyna=cause and not wrong, dwie_naprawy=len(fixes) >= 2 and not wrong)


# --- 685 ---------------------------------------------------------------------

_N1_FIXES = {
    'eager': r'eager|include\s*\(|\.include|join fetch|\bjoin\b|preload|fetch join|wczytaj\w* razem',
    'batch': r'\bin\s*\(|where id in|zbiorcz|batch',
    'projekcja': r'projekcj|\bdto\b|select new',
}


def n_plus_one(text, _ref=''):
    body = _text(text)
    if _asserts(body, r'deadlock|zakleszcz'):
        return 0.0, 'pomylenie N+1 z zakleszczeniem'
    name = _has(body, r'\bn\s*\+\s*1\b')
    logs = _has(body, r'(?:log|profil|sql)\w*[^.;\n]{0,80}(?:powtarzaln|podobn|identyczn|seri|100|wiele|po jednym|rozniac\w* sie tylko)|'
                      r'(?:powtarzaln|podobn|identyczn)\w*[^.;\n]{0,40}zapyta')
    fixes = {name for name, pattern in _N1_FIXES.items() if _has(body, pattern)}
    return _score(nazwa=name, rozpoznanie_w_logach=logs, dwie_naprawy=len(fixes) >= 2)


# --- 686 ---------------------------------------------------------------------

def restore_vs_build(text, _ref=''):
    body = _text(text)
    wrong = _asserts(body, r'restore[^.;\n]{0,40}(?:kopii zapasowej|backup)|build[^.;\n]{0,40}nie kompiluje')
    restore = _has(body, r'restore[^.;\n]{0,80}(?:pobiera|przywraca|sciaga|instaluje)[^.;\n]{0,40}(?:pakiet|zaleznos|nuget)|'
                         r'restore\s*=\s*(?:przywrocenie|pobranie)[^.;\n]{0,30}(?:zaleznos|pakiet)')
    compiles = _has(body, r'build[^.;\n]{0,60}(?:kompiluj|kompilacj|buduje kod)')
    implicit = _has(body, r'(?:build|kompilacj)[^.;\n]{0,80}(?:sam|domysln|niejawn|automatyczn)\w*[^.;\n]{0,40}(?:restore|przywraca)|'
                          r'(?:wykonuje|zawiera|uruchamia)[^.;\n]{0,30}(?:niejawny |tez )?restore|--no-restore')
    return _score(restore=restore and not wrong, build_kompiluje=compiles and not wrong, niejawny_restore=implicit and not wrong)


RUBRICS = {
    'gcp-v-prywatne-polaczenie': (private_connectivity_checked, 'networking:egress-nat-and-private-service-access-v2'),
    'android-pulapka-ui-watku': (android_main_thread, 'android:ui-thread-anr-reason-and-two-background-mechanisms-v1'),
    'js-debounce': (js_debounce, 'javascript:debounce-trailing-args-independent-instances-exec-v1'),
    'docker-h-zdrowie-kontenera': (container_health, 'docker:failing-healthcheck-command-cause-and-fix-v1'),
    'azure-u-migracja-hybrydowa': (hybrid_migration, 'cloud:hybrid-link-shared-identity-and-two-risks-v1'),
    'androidsdk-h-build-wolny': (gradle_build_time, 'build:measure-first-and-two-gradle-speedups-v1'),
    'asp-ef-migration': (ef_invoice_relation, 'csharp:ef-one-to-many-either-side-and-full-dotnet-ef-commands-v1'),
    'k8s-u-wielosrodowiskowa-konfiguracja': (environment_overlays, 'kubernetes:base-overlays-single-repo-and-two-difficulties-v1'),
    'aws-h-s3-vs-ebs': (ebs_across_zones, 'aws:ebs-single-az-and-shared-storage-v1'),
    'vb-procedury-zdarzenia': (vb_declarative_events, 'vbnet:withevents-field-handles-method-and-csharp-plus-equals-v1'),
    'js-json-clone': (json_clone_losses, 'javascript:json-clone-losses-outside-structuredclone-claims-v1'),
    'terraform-u-modul-a-stan': (terraform_moved, 'terraform:address-change-and-moved-or-state-mv-v1'),
    'aws-h-region-vs-az': (zones_in_region, 'aws:zones-inside-region-and-cross-region-replication-v1'),
    'cpp-v-const-i-wskaznik-do-elementu': (const_reference_dangling, 'cpp:const-view-only-and-reallocation-dangling-v1'),
    'js-closure': (closure_loop, 'javascript:three-threes-shared-binding-and-let-exec-v1'),
    'docker-u-multiarch': (multiarch_image, 'docker:arch-mismatch-emulation-manifest-list-and-inspect-v1'),
    'tool-umask': (umask_assignment, 'shell:umask-644-755-every-assignment-v1'),
    'windbg-v-symbole-prywatne': (symbol_split, 'debugging:public-symbols-outside-private-inside-and-lost-detail-v1'),
    'js-moduly': (js_default_named, 'javascript:default-vs-named-imports-and-rename-hazard-v1'),
    'k8s-svc-typ-clusterip': (service_types, 'kubernetes:service-types-ingress-routing-and-shared-entry-v1'),
    'msbuild-pulapka-copy': (msbuild_copy, 'msbuild:not-copied-output-and-two-distinct-xml-fixes-v1'),
    'kt-u-synchronized-a-korutyny': (coroutine_blocking, 'kotlin:blocked-thread-stalls-other-coroutines-v1'),
    'bash-v-pulapka-cd-w-skrypcie': (sourced_script, 'shell:source-runs-in-current-shell-and-isolating-fix-v1'),
    'docker-v-siec-kontenerow': (compose_hostname, 'docker:localhost-is-container-and-service-name-v1'),
    'nuget-pakowanie': (nuget_pack, 'nuget:pack-command-and-project-metadata-location-v1'),
    'android-cykl-zycia': (activity_lifecycle, 'android:start-callback-order-and-restore-location-v1'),
    'ps-u-moduly-wspoldzielone': (shared_module, 'powershell:shared-module-safeguards-and-two-risks-v1'),
    'mvvm-h-wlasciwosc-wyliczana': (dependent_property, 'mvvm:computed-dependent-value-and-missing-notification-v1'),
    'tool-u-tar-przyrostowy': (_with_tar_guard(tar_incremental), 'shell:tar-snapshot-full-then-changes-and-two-pitfalls-v1'),
    'androidsdk-u-aktualizacja-sdk': (toolchain_update, 'build:version-diff-diagnosis-and-pinned-toolchain-v1'),
    'pwsh-pliki': (pwsh_old_logs, 'powershell:old-log-files-age-direction-and-size-column-v1'),
    'winforms-u-doublebuffer': (flicker_levels, 'winforms:erase-flicker-cause-and-three-buffering-levels-v1'),
    # grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia
    'msbuild-config': (None, 'msbuild:conditional-config-properties-and-retraction-guard-v1'),
    'vb-u-watki-a-forma': (_with_vb_contradictions(ui_thread_marshal), 'winforms:marshal-to-ui-thread-and-handle-lifecycle-race-v1'),
    'powershell-h-pipeline-a-zmienna': (pipeline_shape, 'powershell:null-scalar-array-shape-and-array-subexpression-v1'),
    'wpf-v-styl-i-zasoby': (wpf_resources, 'wpf:shared-resource-dictionary-and-lookup-scope-with-keys-v1'),
    'nuget-v-wersjonowanie-semantyczne': (semver_dependencies, 'nuget:semver-meaning-and-bounded-or-locked-dependencies-v1'),
    'cpp-h-wirtualny-destruktor': (virtual_destructor, 'cpp:delete-via-base-ub-derived-dtor-skipped-and-virtual-fix-v2'),
    'bash-v-cytowanie-w-find-exec': (find_exec_checked, 'shell:find-exec-per-file-vs-batches-and-safe-delete-v2'),
    'ef-u-dlugo-zyjacy-kontekst': (singleton_dbcontext, 'efcore:singleton-context-three-symptoms-and-scoped-lifetime-v1'),
    'tool-kubectl': (kubectl_pod_prefix, 'kubernetes:kubectl-three-commands-accepting-pod-prefix-v1'),
    'windbg-u-heap-nie-usunieta': (heap_growth_evidence, 'debugging:compare-heap-snapshots-attribute-allocations-growth-not-proof-v1'),
    'ps-blad-terminating': (ps_terminating, 'powershell:terminating-vs-non-terminating-and-erroraction-stop-v1'),
    'webforms-viewstate': (viewstate, 'webforms:viewstate-hidden-base64-disable-and-security-v1'),
    'msbuild-csproj': (minimal_csproj, 'msbuild:parsed-sdk-project-net9-nullable-implicit-usings-v1'),
    'android-recyclerview': (recycler_roles, 'android:recyclerview-class-roles-listview-and-notify-item-v1'),
    'bash-u-while-read-podpowloka': (while_read_subshell, 'shell:pipeline-subshell-counter-and-two-fixes-v1'),
    'orm-n-plus-one': (n_plus_one, 'orm:n-plus-one-log-pattern-and-two-fixes-v1'),
    'nuget-restore': (restore_vs_build, 'dotnet:restore-packages-build-compiles-with-implicit-restore-v1'),
    # grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia
    'androidsdk-struktura': (None, 'android:sdk-directories-and-three-api-levels-retraction-guard-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            if getattr(evaluator, 'wraps_previous', False):
                evaluator = evaluator(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator or task.evaluator), task.prompt), task.evaluator)
