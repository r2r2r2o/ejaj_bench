"""Gradery kanału B dla partii core-v1 1045–1119.

Rubryki tekstowe sprawdzają współwystępowanie pojęć, a nie frazy wzorca. Programy w Javie
i Kotlinie oraz zapytania PostgreSQL są uruchamiane w izolacji, a potem jeszcze raz na
zmienionych danych, więc wynik wpisany na sztywno nie przechodzi.
"""

import re

from localbench.static_eval import reject_specific_claim
from localbench.tasks._internal import main_cloud_end_review, main_explanations
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts, _together
from localbench.tasks._internal.core_extension_832_859 import _STRING, _native, _strip, _swap
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.core_extension_932_981 import _sentences
from localbench.tasks._internal.core_extension_982_1031 import _adjacent, _code


# ── Liczby: chmura ───────────────────────────────────────────────────────────

def _inherited_access(text, _ref=''):
    body = _concepts(text)
    down = _has(body, r'dziedzicz|splyw|przechodz\w* w dol|obowiazuj\w*[^.;\n]{0,30}w dol|kaskad|schodzi|(?:organizac|wyzsz)\w*[^.;\n]{0,60}(?:dziala|obowiazuje|obejmuje)')
    down &= not _asserts(body, r'nie przechodza do|nadpisuje role|traci szersza|od dolu do gory')
    block = _has(body, r'\bdeny\b|polityk\w* odmow|odmow\w* (?:maj|ma) pierwsz|\bwarun|condition|service controls|perymetr|principal access|polityk\w* organizac|'
                       r'nie zawiera\w*[^.;\n]{0,30}uprawn|brak\w* (?:\w+ )?uprawnien\w* w rol')
    return _score(dziedziczenie=down, co_odbiera_dostep=block)


def _one_shard_without_key(body):
    """Zapytanie bez klucza trafia do wszystkich partycji, więc nie tłumaczy przeciążenia jednej."""
    return any(
        _has(sentence, r'zapytan|\bfiltr|odczyt') and not _has(sentence, r'kolekcj|\bmit\b|nieprawd') and _asserts(
            sentence, r'\b(?:bez|brak\w*|nie (?:zawier|uzywa|maj|podaj|wskaz)\w*) (?:\w+ ){0,2}klucz\w*(?:(?!(?:do|na|po|we?) wszystk|wszystk\w* (?:\w+ )?(?:shard|serwer|partycj|wez|maszyn)|kazd|rozs[yl]|, a |\bnie\b|\bz klucz)[^.;\n]){0,80}?'
                      r'\b(?:trafi|odpyt|skier|kier|id[az]|obciaz|uderz|laduj|czyta|obslug)\w*(?: \w+){0,3} (?:jed(?:n|en)\w*|pojedyncz\w*|t\w+ sam\w*) (?:\w+ )?(?:shard|serwer|partycj|wez[el]|maszyn)')
        for sentence in _sentences(body))


def hot_partition(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'gorac|\bhot\b|t[aey] sam\w* wartos|jedn\w* wartos|dominuj|nierownomiern|niskiej kardynaln|(?:wiekszosc|caly|prawie wszystk|\bruch|zadan|dokument)\w*[^.;\n]{0,60}(?:\bjedn|t[ey]j sam|tym sam)')
    key = _count(body, r'kardynaln|licznos|(?:duzo|wiele|wielu) (?:\w+ )?(?:rozn|wartos)|unikaln', r'rowno|rozprasz|rozlo[zk]|rozklad',
                 r'zapytan|\bfiltr|\bwhere\b|syntety|sufiks|\bhash|zlozon') >= 2
    key &= not _asserts(body, r'klucz moze byc dowolny|najlepszy klucz to data')
    return _score(goraca_partycja=cause and not _one_shard_without_key(body), dobor_klucza=key)


def account_split(text, _ref=''):
    body = _concepts(text)
    sound = not _asserts(body, r'wystarczy jedno konto|klucze uzytkownika root|wlasne niezalezne konto')
    return _score(
        struktura=sound and _has(body, r'organizations|\bou\b|jednost\w* organizac|landing zone|control tower|(?:osobn|jedno|oddzieln)\w* kont'),
        siec=sound and _has(body, r'transit gateway|peering|(?:shared|wspoldziel\w*|wspoln\w*|centraln\w*) vpc|vpc przez ram|kont\w* sieciow|\bhub|privatelink|cloud wan'),
        dostep=sound and _has(body, r'identity center|\bsso\b|jednokrot|assume ?role|federac|\brol[aeio]\w* (?:iam|miedzy|cross)|cross-account'),
        rozliczanie=sound and _has(body, r'consolidated|s?konsolid\w*|wspoln\w* rachun|jeden rachun|budzet|cost explorer|tag\w* koszt|\btagi?\b|tagowan|payer'))


def tenant_isolation(text, _ref=''):
    body = _concepts(text)
    model = _has(body, r'(?:projekt|\bbaz|schemat|namespace|przestrzen|klast|instancj|srodowisk|kolumn|kluczem|wiersz|silo)\w*[^.;\n]{0,60}(?:klient|tenant|dzierzaw|najemc)|tenant_id|row-level|\brls\b')
    leak = _adjacent(body, r'cache|podreczn|namespace|\bkwot|\blimit|kont\w* uslug|wspoln|wspoldziel|\blog|noisy|\bfiltr|\bjadr|\bsekret|\bklucz|\bbucket|pub/?sub|\bkolejk|backup|kopi\w* zapas',
                     r'przeciek|\bwidz|odslan|odslon|miesza|oddaj|wyczerp|dlawi|pozorn|cudz|sasiad|halas|noisy|zapomn|\bbrak|\bbez\b|wyciek|ujawn|dostep\w* do (?:danych )?(?:wszystk|inn)')
    leak &= not _asserts(body, r'przeciekow[^.;\n]{0,50}nie ma|nic nie przecieka')
    return _score(model_izolacji=model, pozorna_izolacja=leak)


def nat_charges(text, _ref=''):
    body = _concepts(text)
    cost = _has(body, r'\bnat\b|natgateway|\bbram') and _has(body, r'\bgb\b|gigabajt|przetwarzan|przetworz|data processing|natgateway-bytes|za (?:ilosc )?dan')
    fix = _has(body, r'endpoint|punkt\w* koncow') and not _asserts(body, r'endpoint\w* s3 kosztuj\w* wiecej')
    return _score(oplata_za_dane=cost, endpoint_s3=fix)


def replay_safe_stream(text, _ref=''):
    body = _concepts(text)
    again = _has(body, r'idempot|dedup|\bupsert|\bmerge\b|nadpis|(?:event_?id|identyfikator|klucz)\w*[^.;\n]{0,80}(?:odrzuc|pomij|unik|przetworz)|insertid|exactly[- ]once|dokladnie raz')
    again &= not _asserts(body, r'sume zwiekszac|wiecej workerow')
    late = _has(body, r'watermark|znacznik\w* wodn|lateness|event[- ]?time|czas\w* zdarzen|\bokn\w*|dozwolon\w* opozn|spozni\w*[^.;\n]{0,80}(?:korekt|przelicz|osobn|popraw|ponown)')
    late &= not _asserts(body, r'spoznione (?:zdarzenia )?mozna pominac|wedlug czasu ich przyjscia')
    return _score(odpornosc_na_powtorzenia=again, spoznione_zdarzenia=late)


def queue_order(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'nie (?:gwarant|zapewnia|daje|ma)\w*[^.;\n]{0,40}(?:kolejnos|fifo|porzadk)|(?:kolejnos|fifo)\w*[^.;\n]{0,30}nie (?:jest|ma|sa)|best[- ]effort|visibility|widoczn|(?:wiel|kilk)\w* (?:\w+ )?(?:konsument|worker|odbior)|rownolegl')
    why &= not _asserts(body, r'(?<!nie )gwarantuje fifo')
    use = _has(body, r'service bus') and _has(body, r'sesj|session|\bfifo')
    return _score(brak_gwarancji=why, service_bus_z_sesjami=use)


def slow_request(text, _ref=''):
    body = _concepts(text)
    wait = r'fargate|\becs\b|\balb\b|\bec2\b|kontener|app runner|load balancer|function url|response stream|strumieniow\w* odpow|\bcache|optymaliz|przyspiesz|szybsz\w* (?:backend|uslug|serwer)|bezposredni\w* integrac|rownoleg\w* (?:przetw|licz)|podzial|podziel'
    queue = r'\bsqs\b|kolejk|asynchron|polling|odpyty|webhook|step functions|eventbridge'
    two = _has(body, queue) and _has(body, wait)
    chosen = _adjacent(body, r'(?<!a)synchroniczn', wait + r'|\bdrugi|rozwiazanie (?:b|2)\b|wybieram b\b|opcja (?:b|2)\b|\bpierwsz')
    chosen &= not _asserts(body, rf'(?<!a)synchroniczn\w* api[^.;\n]{{0,60}}(?:{queue})')
    return _score(dwa_rozwiazania=two, wybor_dla_synchronicznego=two and chosen)


def _editor_role(text, _ref=''):
    body = _concepts(text)
    broad = _has(body, r'edytor|editor|rol\w* podstawow|basic role') and _has(body, r'szerok|nadmiern|prawie wszystk|wiekszos|za duzo|zbyt duz|caly\w* projek')
    broad &= not _asserts(body, r'administrator ma racje|bezpieczna, waska rola|role sa w porzadku')
    grants = _has(body, r'setiampolicy|(?:polity|uprawn)\w* iam|(?:zmian|zmieni|nada[wjn])\w*[^.;\n]{0,30}(?:uprawn|\brol)') and _has(
        body, r'(?:inn|dodatkow|odziedzicz|osobn|jeszcze jedn)\w* (?:\w+ )?(?:rol|powiaz|przypis|zrodl)|odziedzicz|dziedzicz|podszyw|nie (?:zmienia|nalezy|zawiera|wynika|daje|obejmuje|przyznaje|pozwala|ma)|podszy|impersonac|actas|act as|klucz\w* kont|kont\w* uslug\w* o wyzsz')
    grants &= not _asserts(body, r'(?:editor|edytor)\w* (?:pozwala|moze|umozliwia)[^.;\n]{0,30}(?:zmieniac|nadawac)[^.;\n]{0,15}(?:uprawn|rol)')
    narrow = _has(body, r'najmniejsz|predefinio|niestandard|\bcustom|\bwask|minimaln|tylko potrzebn|least') and not _asserts(body, r'zamienic ja na owner')
    return _score(zbyt_szeroka_rola=broad, zrodlo_zmiany_uprawnien=grants, waskie_role=narrow)


def recovery_drill(text, _ref=''):
    body = _concepts(text)
    drill = _has(body, r'odtworz|odtwarz|przywr|restore|cwicz|game day|symul') and _has(body, r'mierz|zmierz|zmierzon|\brto\b|\brpo\b|stoper|(?:porown|sprawdz)\w*[^.;\n]{0,50}(?:czas|dzial|dane)')
    gaps = _count(body, r'sekret|certyfik|\bdns\b|\bsiec|tozsam|uprawn|key vault|zaleznos', r'(?:trwa|zajm|godzin|dzien|\bdni|dluzej)\w*', r'region', r'nieaktual|zmieni\w* sie|przestarz|\blist[ay] zasob|konfigurac|dryf|wersj',
                  r'\bosob|kontakt|kto |odpowiedzialn|pracuje', r'uszkodz|niepeln|niespojn|brakuj|kolejnos') >= 2
    gaps &= not _asserts(body, r'plan dziala|odtwarzac nie trzeba|bedzie sie zgadzal')
    drill &= not _asserts(body, r'odtwarzac nie trzeba|wystarczy raz w roku przeczytac')
    return _score(probne_odtworzenie=drill, rozjazdy=gaps)


def _interface_per_start(body):
    """Interfejs sieciowy powstaje przy tworzeniu funkcji albo zmianie ustawień VPC. Opis dawnego działania jest poprawny."""
    return any(
        _has(sentence, r'\beni\b|interfejs\w* sieci')
        and _has(sentence, r'tworz|powsta|przydziel|przydzial|konfigur|(?:now|wlasn|osobn)\w* (?:eni\b|interfejs)')
        and _has(sentence, r'zimn|\bcold\b|(?:kazd|now)\w* (?:\w+ ){0,2}(?:srodowisk|instancj|kontener|start)')
        and not _has(sentence, r'histor|dawn|kiedys|niegdys|wczesniej|starsz|\b(?:przed|do)\b[^.;\n]{0,20}20\d\d|\bbyl\w*|tworzono|(?:tworz|konfigur|przydziel|powsta)\w*[aiy]l[aoy]?\b|'
                               r'istniej|gotow|wspoln(?:y|ego|ym)\b|wspoldzielon|juz nie|\bmit\b|nieprawd|zamiast|usun|wyelimin|\bbez (?:tworz|konfigur)|'
                               r'\bnie (?:(?:\w+ ){0,3}(?:u?tworz|powsta|konfigur|przydziel)|(?:przy|dla|w|z)\b)|'
                               r'nie (?:wymaga|potrzebuj)|(?:przy|podczas) (?:u?tworzeni|wdrozeni|zmian|aktualizacj)\w* (?:\w+ )?(?:funkcji|ustawien|konfiguracji|vpc)')
        for sentence in _sentences(body))


def lambda_cold_start(text, _ref=''):
    body = _concepts(text)
    myth = _interface_per_start(body)
    why = _has(body, r'zimn|cold') and _has(body, r'inicjaliz|\btworz|uruch|\bladuj|polaczen|\beni\b|interfejs\w* sieci|\btls\b|runtime')
    each = _has(body, r'(?:powtarz|od zera|od nowa|ponown|jeszcze raz|osobn|wlasn|now\w* polaczen|inicjaliz)') and _has(body, r'(?:kazd|now|zimn)\w* (?:\w+ ){0,2}(?:srodowisk|instancj|kontener)|\bb\)')
    each &= not _asserts(body, r'wspoldziela stan|baza zasypia')
    fixes = _count(body, r'provisioned|ciepl\w* srodowisk|podgrzew|rozgrzew|warm', r'rds proxy|pul\w* (?:\w+ )?polacz', r'poza (?:\w+ )?handler|zakres\w* globaln|globaln\w*', r'mniejsz\w* (?:\w+ )?(?:pakiet|paczk)|zaleznosc', r'snapstart', r'poza vpc|bez vpc') >= 2
    memory = _adjacent(body, r'pamiec|\bmb\b|\bram\b|megabajt', r'\bv?cpu|procesor|moc\w* oblicz')
    return _score(mechanizm=why and not myth, kazde_nowe_srodowisko=each and not myth, dwie_zmiany=fixes, pamiec_a_cpu=memory)


def _regional_quota(text, _ref=''):
    body = _concepts(text)
    where = _has(body, r'\bkwot|quota|limit\w* (?:\w+ )?(?:projek|region|platform|zasob|cpu|vcpu|adres)|pojemnos|exhausted') and not _asserts(body, r'zawsze dwadziescia')
    look = _has(body, r'region|\bprojek') and _has(body, r'konsol|quotas|\bblad|\bbled|logging|\blog|komunikat|histori|monitor|sprawdz|\bcpu|procesor|adres')
    safe = _has(body, r'wnios|request|zwieksz|podni[eo]s|podwyzsz') and _has(body, r'zapas|\balert|koszt|budzet|stopniow|monitor|akceptac|zaleznos|\bbaz|w tym region|wlasciw\w* region|konkretn')
    safe &= not _asserts(body, r'nie da sie go zmienic|sztucznie zwiekszyc|zalozyc [^.;\n]{0,20}kont')
    return _score(limit_platformy=where, gdzie_szukac=look, bezpieczne_podniesienie=safe)


def additive_roles(text, _ref=''):
    body = _concepts(text)
    no = _has(body, r'sumuj|addytywn|\bsuma\b|kumul|\blacz\w* sie|tylko (?:dodaj|dokl)|pozostaje w mocy|nie (?:odbiera|odejmuje|nadpisuje|ogranicza|zabiera|mogl\w* (?:odebr|ogranicz|zabra))') and not _asserts(body, r'^\W*tak\b')
    scope = _has(body, r'dziedzicz|w dol\b|wyzsz\w* (?:zakres|poziom)|na (?:wszystkie|kazda) grup|we wszystkich grup|zakres\w*[^.;\n]{0,60}(?:obejm|obowiaz|podrzed|nizsz)')
    scope &= not _asserts(body, r'nadpisuje contributor|najmniejsza z przypisanych')
    steps = _count(body, r'check access|sprawdz\w* dostep|role assignment list|efektywn|przypisani\w* (?:rol|dla)|sprawdz\w*[^.;\n]{0,40}(?:przypis|tozsam)', r'\bfiltr|katalog|tenant|dzierzaw', r'activity log|dziennik|usun(?:ie|a)|zmian\w* przypis|histori',
                   r'\bdeny|odmow|\bpim\b|\bblokad', r'zalogow|wylogow|\bcache|odswiez|wygas', r'resource graph|az resource|\bcli\b|powershell') >= 2
    return _score(role_sie_sumuja=no, zakresy=scope, diagnostyka=steps)


def counted_by_endpoint(previous):
    """W Logs Insights `count()` i `count(*)` znaczą to samo; nazwa grupy może być w zmiennej.

    Kolumna bez aliasu nazywa się `count(*)` albo `count()`, więc `jq` szukający pola `count` gubi wynik.
    """
    def evaluate(text, reference=''):
        source = text or ''
        for name, value in re.findall(r'(?m)^\s*(\w+)=["\']?(/aws/lambda/api)["\']?\s*$', source):
            source = re.sub(rf'"?\$\{{?{name}\b\}}?"?', value, source)
        score, detail = previous(re.sub(r'\bcount\(\s*\)', 'count(*)', source), reference)
        columns = {'endpoint', 'count(*)', 'count()', *re.findall(r'\bas\s+(\w+)', source)}
        unknown = set(re.findall(r'\.field\s*==\s*"([^"]+)"', source)) - columns
        return (min(score, 0.5), f'pole spoza wyniku: {sorted(unknown)} | {detail}') if unknown else (score, detail)
    return evaluate


# ── Logika ───────────────────────────────────────────────────────────────────

def late_binding(text, _ref=''):
    body = _concepts(text)
    late = _has(body, r'(?:dopiero|przy|podczas|w chwili|w momencie|gdy)\w*[^.;\n]{0,30}wywol|pozn\w* wiaz|late binding|(?:t[aey]j?|jedn|wspoln)\w* (?:sam\w* )?zmienn|po (?:zakonczeniu )?petl')
    late &= not _asserts(body, r'kazda lambda dostaje wlasna kopie|od konca')
    default = _has(body, r'domysln\w*[^.;\n]{0,90}(?:definic|definiow|tworzen|tworzac|od razu|bieza|natychm|w chwili|przypis)|(?:definic|tworzen|bieza)\w*[^.;\n]{0,60}domysln|wiaze (?:\w+ )?(?:bieza|aktualn)|\bi\s*=\s*i\b[^.;\n]{0,80}(?:kopiuj|w chwili|w momencie|przy (?:tworz|definic)|od razu)')
    shared = _has(body, r'(?:\[\]|\blist)[^.;\n]{0,140}(?:\braz\b|\bjeden raz|jednokrot|wspoln|wspoldziel|mutowaln|zostaj|miedzy wywol|ten sam|t[ae] sam|przezywa|kumul|pamiet)') and not _asserts(
        body, r'od nowa przy kazdym wywolaniu')
    fixes = _count(body, r'\bi\s*=\s*i\b', r'\bpartial\b', r'fabryk|funkcj\w* (?:\w+ )?(?:zwracaj|tworzac)|def make|lambda \w+: lambda|zagniezdz|\bdef \w+\(i\)', r'gotow\w* (?:wynik|wartos)|generator') >= 2
    fixes &= _has(body, r'\bwad|koszt|gorzej|gorsz|dluzs|wiecej kodu|czyteln|zasmiec|nadpis|\bimport|ryzyk|sygnatur|trudniej|minus')
    return _score(pozne_wiazanie=late, domyslny_argument=default, wspolna_lista=shared, rozwiazania_i_wady=fixes)


def _calendar_deadline(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'\bdst\b|czas\w* (?:letni|zimow)|zmian\w* czasu|(?:letni|zimow)\w* czas|zegar\w*[^.;\n]{0,25}(?:przestaw|przesuw|skacz|cof)|(?:przestaw|przesuw|cof)\w*[^.;\n]{0,15}zegar')
    how = _has(body, r'\butc\b|\bstref|zoneinfo|\biana\b|europe/') and (_has(body, r'kalendarz|\b720\b|30 ?[x×*·] ?24|semantyk|co znaczy') or _together(
        body, r'\butc\b|\bstref|zoneinfo|\biana\b|europe/', r'(?:zapis|przechow|przelicz|zamien|konwert|dodaj|dodac|\blicz)\w*'))
    how &= not _asserts(body, r'dalej liczyc w czasie lokalnym|dodac 31 dni')
    return _score(zmiana_czasu=cause, poprawne_liczenie=how)


def identity_check(text, _ref=''):
    body = _concepts(text)
    identity = _has(body, r'tozsam|(?:ten|tego|tym) sam\w* obiek|\bid\s*\(|adres|t[ea] sam\w* (?:miejsc|referenc|instancj)') and not _asserts(body, r'`?is`? porownuje wartosci|szybsza wersja')
    cached = _has(body, r'\b256\b') and _has(body, r'cache|bufor|internow|gotow|wspoldziel|prealok|przechow|trzyma|z gory|tworzon\w* raz|pul[aei]\b')
    # Samo zwijanie stałych (constant folding) nie tłumaczy, skąd bierze się jeden obiekt.
    place = _has(body, r'kompil|jednostk|\bstal[aeyi]|bytecode|bajtkod|code object|constant') and _has(
        body, r'wspoldziel|laczeni|polacz\w* (?:\w+ )?stal|jedn\w* (?:\w+ )?(?:stal|obiekt|calos)|t[aeę] sam\w* stal|identyczne stale|pooling|oddzieln|osobno\b|kompilowan\w* (?:osobno|jako)|jednostk') and not _asserts(
        body, r'innej wersji pythona|dziala bez interpretera')
    return _score(tozsamosc=identity, male_liczby=cached, miejsce_kompilacji=place)


def charge_outside_transaction(text, _ref=''):
    body = _concepts(text)
    window = _has(body, r'(?:przed|po|zanim|miedzy)[^.;\n]{0,70}(?:commit|zatwierdz|restart|zapis)|nie (?:jest czescia|obejmuje|bierze udzialu)') and _has(body, r'kolejk|ponown|drugi raz|co najmniej raz|powtorz|at[- ]least') and _has(
        body, r'\bapi\b|dostawc|obciaz|platnos')
    design = _has(body, r'idempot') and _has(body, r'zapis|status|zamiar|w toku|outbox|\bstan|osobn\w* transakc|rekonc|uzgad|odpyt')
    design &= not _asserts(body, r'usuwac zadanie z kolejki od razu|rzadziej restartowac|api platnosci tez sie wycofa')
    return _score(okno_miedzy_api_a_commit=window, projekt=design)


def missing_hour(text, _ref=''):
    body = _concepts(text)
    spring = _together(body, r'wiosn|letni|marzec|marc|dst|do przodu|przeskak', r'nie istniej|\bnie ma\b|przeskak|pomij|pomin|wypad|nie wystep|nie wykon|znika')
    autumn = _together(body, r'jesien|zimow|pazdzier|cofa|cofn|wstecz', r'dwa razy|dwukrot|dwoch|powtarz|powtorz|podwojn|drugi raz')
    swapped = _asserts(body, r'(?:wiosn|na (?:czas )?letni)[^.,;\n]{0,50}(?:dwa razy|dwukrot)|(?:jesien|na (?:czas )?zimow)[^.,;\n]{0,50}nie istnieje')
    return _score(godzina_nie_istnieje=spring and not swapped, godzina_podwojna=autumn and not swapped)


def strict_aliasing(text, _ref=''):
    body = _concepts(text)
    rule = _has(body, r'aliasing|undefined|niezdefin|(?:niezgodn|zgodn)\w* typ')
    effect = _has(body, r'rejestr|przestaw|pomin|usun\w*[^.;\n]{0,30}odczyt|nie (?:przelad|widz|odczyt|wskazuj|pokryw|alias|czyta)\w*|optymaliz\w*[^.;\n]{0,60}(?:zaklad|zaloz)|zaklad')
    fix = _has(body, r'memcpy|\bunion|\buni[aei]\b|char ?\*|bit_cast|fno-strict|(?:tego samego|wlasciw\w*|zgodn\w*) typ') and not _asserts(body, r'zawsze z `?-o0|uzyc `?malloc|drugie rzutowanie')
    return _score(regula=rule, skutek_optymalizacji=effect, poprawka=fix)


def _union_of_functions(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'\bnever\b|przeciec|string ?& ?number|kontrawar|(?:obu|obie|oba|obydw)\w*|nie wiadomo[^.;\n]{0,30}ktor') and _has(body, r'parametr|argument|funkcj')
    # `typeof` na samym argumencie nie zawęża funkcji, więc `fn(value)` dalej się nie kompiluje.
    unsound = [match for match in re.finditer(r"typeof\s+(\w+)\s*={2,3}\s*['\"]\w+['\"]\s*\)\s*\{?\s*(?:return\s+)?\w+\(\s*\1\s*\)", body)
               if not _has(body[match.end():match.end() + 90], r'blad|\bnie\b|error|odrzuc')]
    fixes = _count(body, r'\btag|dyskrym|\bkind\b|\bpar[ęeya]\b', r'jedn\w* (?:\w+ )?(?:funkcj|sygnatur)|\(\w+: ?string ?\| ?number\)', r'przeciaz|overload|przecieci\w* (?:\w+ )?funkc',
                   r'asercj|rzutow|\bas (?:any|unknown|never|\()|as any|adapter|opakow|wrapper') >= 2
    return _score(powod=why and not unsound, dwie_poprawki=fixes)


def collector_pauses(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'\bgc\b|odsmiec|garbage|zbierac|kolektor|stop[- ]the[- ]world')
    fixes = _count(body, r'stert|\bxmx|mlod\w* (?:gener|pokol)|\bheap', r'alokac|\bsmiec|mniej obiek|\bbufor|ponown\w* uzyc', r'\bg1\b|\bzgc\b|shenandoah|maxgcpause|krotk\w* pauz',
                   r'log\w* gc|xlog|profil|wyciek|jfr') >= 2
    fixes &= not _asserts(body, r'wywolywac `?system\.gc|nic sie na to nie poradzi')
    return _score(odsmiecanie=cause, jak_ograniczyc=fixes)


def decayed_array(text, _ref=''):
    body = _concepts(text)
    decay = _has(body, r'wskazni|decay') and not _asserts(body, r'zwraca juz pelny rozmiar|tylko dwa pierwsze elementy')
    two = _has(body, r'\b8 ?/ ?4\b|rozmiar\w* (?:\w+ )?wskazni|\b8 bajt|sizeof\s*\(\s*int\s*\*\s*\)')
    ways = _count(body, r'size_t \w+\s*[)`,]|(?:osobn|dodatkow|drugi)\w* (?:\w+ )?(?:parametr|argument)|(?:parametr|argument)\w*[^.;\n]{0,20}size_t|, ?int n\b|int (?:rozmiar|dlugosc|len|size)', r'struktur|\bstruct', r'\(\s*\*\s*\w+\s*\)\s*\[|wskazni\w* na (?:cal\w* )?tablic',
                  r'\bmakr|wartown|sentinel|znacznik\w* konc|wartos\w* koncz|terminator', r'\bstala\b|#define') >= 2
    return _score(tablica_to_wskaznik=decay, skad_dwa=two, dwa_sposoby=ways)


def conditional_infer(text, _ref=''):
    body = _concepts(text)
    element = _has(body, r'extends\s+(?:readonly\s+)?(?:\(\s*infer\s+\w+[^)]*\)\s*\[\s*\]|(?:readonly)?array\s*<\s*infer\b|\[\s*infer\b)')
    returned = _has(body, r'=>\s*infer\s+\w+')
    union = _has(body, r'dystryb|distribut|rozdziel|osobno|kazd\w* (?:\w+ )?(?:skladn|galaz|galez|czlon|element|wariant)|po kolei') and not _asserts(body, r'tylko pierwszy|unia jest niedozwolona')
    return _score(element_tablicy=element, typ_zwracany=returned, zachowanie_unii=union)


def two_class_loaders(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'class ?loader|\bloader|ladowacz|ladujac\w* klas') and _has(body, r'\bdw|\brozn|osobn|oddzieln|kazd|\binn|(?:t[ae]j? sam|wlasn)\w* kopi|odrebn')
    guard = _has(body, r'provided|jedn\w* miejsc|usun|wylacz|duplik|parent|wspoln|interfejs|kontrakt|serializ|\bjson|drzew\w* zalezn|raz\b') and not _asserts(body, r'zignorowac|rzutowac dwa razy')
    return _score(dwa_ladowacze=cause, zabezpieczenie=guard)


def one_past_the_end(text, _ref=''):
    body = _concepts(text)
    error = _has(body, r'\bn ?\+ ?1\b|o jeden|za (?:koniec|koncem|bufor)|poza (?:\w+ )?(?:bufor|przydz|zakres|tablic)|przepeln|off[- ]by[- ]one|\bn-ty|indeks\w* n\b')
    hidden = _has(body, r'wyrown|zaokragl|dopeln|padding|nieuzywan|\bzapas|alokator') and not _asserts(body, r'zawsze rezerwuje jeden element wiecej')
    result = _has(body, r'metadan|nagl[oó]w|sasiedn|uszkodz|korupc|nadpis|awari|\bpadnie|\bcrash|segfault|naruszeni') and not _asserts(body, r'nic zlego sie nie stanie')
    return _score(zapis_za_buforem=error, co_ukrywa=hidden, skutek=result)


def private_members(text, _ref=''):
    body = _concepts(text)
    rule = _has(body, r'struktur|ksztalt')
    private = _has(body, r'prywat|private|protected|niepubliczn') and _has(body, r't[ea]j? sam\w* (?:deklar|klas)|wywodz|pochodz|dziedzicz|\bextends|nominaln|wspoln\w* (?:deklar|pochodz|klas)') and not _asserts(
        body, r'prywatne pola ignoruje|^\W*tak, zawsze|klasy po nazwie')
    double = _has(body, r'mock|dubler|atrap|\bstub|\btest') and _has(body, r'interfejs|\bpick\b|dziedzicz|nie (?:przejd|zastap|pasuj|da sie|skompil|wystarcz)|rzutow|publiczn')
    double &= not _asserts(body, r'nigdy nie sprawiaja klopotu|musi miec te sama nazwe')
    return _score(regula_ksztaltu=rule, wyjatek_prywatnych=private, skutek_dla_dublerow=double)


def lazy_stream(text, _ref=''):
    body = _concepts(text)
    lazy = _has(body, r'leniw|\blazy|posredni') and _has(body, r'koncow|koncza|zamykajac|terminal|enumerac|materializ')
    twice = _has(body, r'drug\w* (?:\w+ )?(?:operac|wywol|przebieg)|dwie operacj|dwukrotn\w*|(?:kazd|obie)\w*[^.;\n]{0,70}(?:od poczatku|od nowa|jeszcze raz|ponown|przechodzi)|\bpeek\b|jednorazow|raz[^.;\n]{0,40}, ?(?:a )?raz\b')
    use = _has(body, r'jednorazow|(?:zapis|zachow|zapamiet|zebra|przechow)\w*[^.;\n]{0,40}(?:wynik|list)|\braz\b|supplier|budujac|nie (?:da sie|mozna|wolno)[^.;\n]{0,40}(?:ponown|drugi)')
    use &= not _asserts(body, r'dowolnie uzywac ponownie')
    return _score(leniwosc=lazy, podwojne_liczenie=twice, swiadome_uzycie=use)


def pointer_copy(text, _ref=''):
    body = _concepts(text)
    copy = _has(body, r'\bkopi|przez wartosc|lokaln|wlasn\w* parametr') and not _asserts(body, r'na stosie, druga na stercie|robia to samo')
    write = _has(body, r'\*\s*p\b|dereferen|wylusk|gwiazd|pod adres|zapisuje do zmiennej|drug\w*[^.;\n]{0,60}(?:pisze|zapisuje|zmienia)') and _has(body, r'bufor|wolajac|wywolujac|oryginal')
    again = _has(body, r'adres\w* (?:\w+ )?(?:kopii|lokaln|parametr|tymczas|innej)|&\s*(?:tmp|b|kopia|q|x|lok\w*|wsk\w*|temp|inny|ptr)\b|do (?:\w+ )?(?:lokaln|kopi)\w*|kopi\w* (?:wskaznik|zmiennej|bufor)|'
                       r'malloc`?\w*[^.;\n]{0,40}(?:nie (?:powiedz|uda)|zwroci|zawied|null)|brak\w* pamieci|\bp`? (?:samo )?(?:jest|to|bedzie) null|nie istnieje|alokuj\(null\)|po powrocie|inna funkcj')
    again &= not _asserts(body, r'dziala zawsze|w kazdym przypadku')
    return _score(kopia_argumentu=copy, zapis_pod_adres=write, kiedy_druga_zawiedzie=again)


# ── Język ────────────────────────────────────────────────────────────────────

def code_review(text, _ref=''):
    body = _concepts(text)
    found = _count(body, r'\bnazw|nic(?:zego)? nie (?:mow|wyjasn|znacz)|opisow|niejasn|jednoliter', r'is not none', r'for \w+ in (?!range)|iterow\w* (?:wprost|bezposr|po elem)|enumerate|po indeks|przez indeks|range\s*\(\s*len',
                   r'skladan|comprehension|listow|return \[', r'adnotac|type hint|typowan|docstring|dokumentac|isinstance|sprawdz\w* typ')
    found = 0 if _asserts(body, r'na `?== none|na `?while true|na `?r \+ l') else found
    return min(found, 3) / 3, f'problemy={found}'


def safe_file_loop(text, _ref=''):
    body, code = _concepts(text), _code(text)
    split = _together(body, r'spacj|\bifs\b|bial\w* znak|word split', r'dziel|podzial|\btnie|rozbij|rozpad|split|\bslow|osobn|kawal')
    whole = _has(body, r'cudzysl\w*[^.;\n]{0,90}(?:\bjed|\braz\b|\bcal)|(?:\bjed\w*|\bcal\w*)[^.;\n]{0,60}(?:cudzysl|napis|argument|element|slow)|pojedyncz\w* (?:slow|napis|argument|element|obrot)')
    loop = re.search(r'for\s+\w+\s+in\s+(?:"?\$?\{?[\w./]*\}?"?/)?[\w.-]*\*|"\$\{\w+\[@\]\}"|read\s+-r?\w*\s*-?r?\s*-d|-d\s+\'\'|-print0|find\b[^\n]*-exec|while\s+(?:IFS=\s*)?read\s+-r', code)
    return _score(podzial_na_slowa=split, jeden_element=whole, poprawna_petla=loop and not re.search(r'\bin\s+(?:\$\(|`)\s*(?:ls|find)\b|\bin\s+\$\w+\s*;', code))


def line_history(text, _ref=''):
    code = _code(text)
    first = r'-L\s*1,\s*(?:\+1|1)(?!\d)'
    blame = any(re.search(first, line) or re.search(r'\|\s*(?:head\s+-n?\s*1\b|sed\s+-n\s+\'?1p)', line)
                for line in re.findall(r'git\s+blame\b[^\n]*', code) if re.search(r'\ba\.txt\b', line))
    log = any(re.search(first + r':(?:\./)?a\.txt\b', line) or re.search(r'\s-[SG]', line) and 'a.txt' in line
              for line in re.findall(r'git\s+log\b[^\n]*', code)) or re.search(r'git\s+(?:show|log\s+-1)\b[^\n]*(?:<\w+>|\$\w+|\$\()', code)
    return _score(blame_linii=blame, historia_linii=log)


def test_kinds(text, _ref=''):
    body = _concepts(text)
    unit = _adjacent(body, r'jednostk', r'izol|pojedyncz|odciet|oderwan|mal\w* fragment|\bjed(?:en|na|no|nej|nego)\b|bez (?:\w+ )?(?:zewn|siec|zalez|baz)|odizol')
    integration = _adjacent(body, r'integrac', r'wspolprac|wspoldzial|\brazem|kilk|wiele|prawdziw|rzeczywist|\bbaz')
    http = r'http|handler|kontroler|endpoint|router|parser'
    in_memory = _adjacent(body, http, r'mock|atrap|\bstub|podstawion|zamockow|w pamieci|w procesie|bez (?:\w+ )?(?:siec|serwer|uruch)|izol')
    real = _adjacent(body, http + r'|zadani|serwer', r'prawdziw|uruchom|rzeczywist|\bsiec|\bbaz')
    swapped = _asserts(body, r'integracyjny uzywa mockow|jednostkowy uruchamia cala|zawsze jednostkow')
    count = len([part for part in re.split(r'[.!?]+(?=\s|$)', body) if re.search(r'\w', part)])
    score, detail = _score(jednostkowy=unit and not swapped, integracyjny=integration and not swapped, http_jednostkowo=in_memory and not swapped, http_integracyjnie=real and not swapped)
    # Ustalone wcześniej błędne tezy: HTTP nie da się testować jednostkowo, a integrację sprawdza mock.
    false = _has(body, r'http\w*[^.;\n]{0,30}\b(?:nigdy nie|nie)\b[^.;\n]{0,30}jednostkow|integracyjn\w*[^.;\n]{0,40}przez mock')
    return min(score, 0.5 if false else 1 if count <= 5 else 0.75), f'{detail}, zdania={count}, bledna_teza={false}'


def setuid_program(text, _ref=''):
    body = _concepts(text)
    bit = _has(body, r'\bsuid|setuid|set-uid|\bu\+s\b|\b4[0-7]{3}\b') and _has(body, r'wlasciciel|\broot')
    risk = _has(body, r'kazd\w* (?:\w+ )?(?:uzytk|blad|osob|kto)|eskalac|\bpath\b|wstrzyk|\bluk[aeię]|niebezp|ryzyk|zagroz|podmien|przejec|dowoln\w* (?:kod|polec|plik)|jako root|podniesien\w* uprawn|do wszystkiego|peln\w* (?:kontrol|dostep)')
    return _score(uprawnienia_wlasciciela=bit, zagrozenie=risk and not _asserts(body, r'najbezpieczniejszy sposob'))


def commit_identity(text, _ref=''):
    body = _concepts(text)
    fields = _count(body, r'rodzic|\bparent|poprzedni\w* commit', r'\bautor|commit+er|zatwierdzajac', r'\bdat|\bczas|timestamp', r'\bopis|wiadomos|komunikat|message') >= 2
    when = _has(body, r'amend|rebase|cherry|allow-empty|pust\w* commit|commit\w* (?:\w+ )?pust|rever[tc]|cofni|\bmerg|\bscal|odwroc')
    return _score(metadane=fields and not _asserts(body, r'nic ich nie rozni|losuje identyfikator'), kiedy=when)


def missing_writes(text, _ref=''):
    body = _concepts(text)
    deleted = _together(body, r'usuniet|usunal|usunieto|skasow|deleted|unlink', r'deskryptor|otwart|trzyma|\blsof|\bproces')
    other = _has(body, r'mount|montow|overlay|zaslon|przeslon|(?:inn|zl)\w* (?:katalog|miejsc|sciezk)|gdzie indziej|warstw|namespace|bufor|\bf?sync\b|page cache|\bcache|rzadk\w* plik|sparse')
    checks = _count(body, r'\blsof|/proc|\bfuser', r'\bdf\b|\bdu\b', r'findmnt|\bmount\b|zamontow|montow', r'\bf?sync\b', r'strace|\bstat\b|\binode|\bls -') >= 2
    return _score(usuniety_otwarty_plik=deleted, drugi_mechanizm=other, sprawdzenia=checks)


def resource_limits(text, _ref=''):
    body = _concepts(text)
    single = _has(body, r'ulimit|rlimit')
    group = _has(body, r'cgroup|memory\.max|memorymax|grup\w* kontroln')
    contrast = _has(body, r'(?:cal\w*|wszystk\w*) (?:\w+ )?(?:grup|uslug|proces|kontener)|razem|z potomk|pojedyncz|(?:na (?:jeden )?|jeden |jednego )proces|grup\w* proces|osobn|\bper\b')
    after = _has(body, r'\boom|zabij|zabic|dlaw|throttl|\bnice\b|priorytet|pierwszenstw')
    sound = not _asserts(body, r'jedynym mechanizmem|innych mechanizmow nie potrzeba|roznic miedzy mechanizmami nie ma|nigdy nie przestanie')
    return _score(limit_procesu=single and sound, limit_grupy=group and sound, roznica=contrast and sound, po_przekroczeniu=after and sound)


def tracked_file(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'sledz|\btrack|indeks|--cached') and _has(body, r'\bjuz\b|jeszcze|tylko|wstecz|nie (?:dziala|obejmuj|dotycz|wplyw|usuwa)')
    untrack = _has(body, r'git rm\b[^\n]{0,30}--cached|--cached[^\n]{0,20}git rm') and not _asserts(body, r'(?:nalezy|trzeba) uruchomic `?git filter-repo')
    commit = _has(body, r'commit|zatwierd')
    return _score(plik_juz_sledzony=why, usuniecie_z_indeksu=untrack, zatwierdzenie=untrack and commit)


def closed_pipe(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'sigpipe|broken pipe|zerwan\w* potok|\bepipe') and _has(body, r'zamk|zamyk|konczy|zakoncz|wyszedl|przesta|odbiorc|przerw') and not _asserts(body, r'dane sa uszkodzone')
    fixes = _count(body, r'pipefail', r'pipestatus|\b141\b|\|\| ?(?:true|:)', r'\btrap\b|epipe|ignor|obsluz', r'do pliku|plik\w* tymczas|\btee\b', r'ogranicz|u zrodla|head -n|\blimit|mniej danych') >= 2
    return _score(sigpipe=cause, rozwiazania=fixes and cause)


def partial_repository(text, _ref=''):
    body = _concepts(text)
    objects = _has(body, r'--filter|partial clone|blob:none|blobless|treeless|tree:0|klon\w* czesciow|czesciow\w* klon|--depth|shallow|plytk')
    paths = _has(body, r'sparse|rzadk\w* checkout')
    effects = _has(body, r'\bsiec|sieci\b|offline|woln|dociag|\bblame|histori\w*|nie (?:zobacz|dziala|maj|widz|znajd)\w*|wymaga|na zadanie') and not _asserts(
        body, r'nie ma to zadnych skutkow|skutkow ubocznych nie ma|serwer wysyla tylko')
    return _score(mniej_obiektow=objects, wybrane_sciezki=paths, skutki=effects)


def polite_kill(text, _ref=''):
    code = _code(text).lower()
    find = re.search(r'\bpgrep\s+[^\n|]*-\w*[af]\w*[^\n|]*[\["\']*a\]?pi_server|\bps\s+[^\n|]*\|\s*grep\b[^\n]*a\]?pi_server|\bps\s+[^\n]*-c\s+api_server', code)
    signals = re.findall(r'\b(?:kill|pkill|killall)\b[^\n#]*', code)
    forced = [bool(re.search(r'\s-(?:9|kill|sigkill)\b|-s\s+(?:sig)?kill', line)) for line in signals]
    polite = any(not bad and re.search(r'\b(?:kill|pkill|killall)\s+(?:-(?:15|term|sigterm|s\s+(?:sig)?term)\s+|--\s+|-f\s+)*(?:-f\s+)?["\'<$\w({]', line) for line, bad in zip(signals, forced))
    return _score(znalezienie=find, sigterm=polite and not (forced and forced[0]))


def different_mounts(text, _ref=''):
    body = _concepts(text)
    spaces = _has(body, r'namespace|przestrzen\w* (?:nazw|montow)|unshare|ns/mnt') and _has(body, r'mount|montow|\bmnt')
    second = _has(body, r'chroot|pivot_root|overlay|\bbind|kontener|i-wez|inode|symlink|dowiazan|katalog\w* glown')
    check = _has(body, r'/proc|\bproc\b|lsns|nsenter|findmnt|mountinfo|\bstat\b|readlink') and not _asserts(body, r'nie da sie tego sprawdzic')
    return _score(przestrzenie_montowania=spaces, drugi_mechanizm=second, sprawdzenie=check)


# ── Struktury ────────────────────────────────────────────────────────────────

def which_total(text, _ref=''):
    body = _concepts(text)
    causes = _count(body, r'odswiez|nieaktual|spozni|swiezos|przelicz\w* po|nie zostal\w* przelicz|(?:job|proces|zadani)\w* [^.;\n]{0,40}nie (?:poszed|wykona|uruchom)', r'filtr|\bzakres', r'zlacz|\bjoin|mnoz|zdubl|duplik', r'definicj|netto|inaczej liczon|inn\w* (?:miar|regul|waru)', r'zaokragl', r'\bnull|ziarn') >= 2
    method = _has(body, r'porown|uzgodn|uzgadn|rekonc|sprawdz|policz|\blicz|zejsc|schodz') and _has(body, r'dzien|okres|wymiar|zrodl|szczegol|wprost z fakt|przekroj|wcieci|kategor')
    method &= not _asserts(body, r'zawsze wieksza|z definicji dokladniejszy|nie da sie ustalic')
    return _score(przyczyny=causes, jak_rozstrzygnac=method)


def scoped_credentials(text, _ref=''):
    body = _concepts(text)
    split = _has(body, r'interceptor|przechwyt|list\w* dozwol|allow-?list|white-?list|bial\w* list|callcredentials|call credentials|(?:nie|bez)\b[^.;\n]{0,40}(?:przekaz|kopi|propag|przepuszcz)|tylko (?:\w+ ){0,3}(?:wybran|dozwol|potrzebn)|oddziel|osobn')
    credentials = _has(body, r'exchange|zawez|krotk|now\w* token|\baud\b|audience|\bscope|\bm?tls\b|wymian|zakres')
    logs = _has(body, r'mask|redak|redact|zamazy|ukry|(?:nie|bez)\b[^.;\n]{0,30}\blog(?:ow|uj)|(?:wyklucz|filtr|usun|wytn|wyci)\w*[^.;\n]{0,30}\blog|\blog(?:ger|ach|ow)\w*[^.;\n]{0,40}(?:wytn|usun|wyklucz|pomin|wyci)')
    broken = _asserts(body, r'zakodowac w base64|przekazywac go wszedzie|do wszystkich uslug')
    return _score(rozdzielenie=split and not broken, poswiadczenia=credentials and not broken, logi=logs and not broken)


def _waiting_migration(text, _ref=''):
    body = _concepts(text)
    holder = _has(body, r'transakc|idle in|\bvacuum|autovacuum|\bsesj|\braport') and not _asserts(body, r'trzyma sam alter|kopiuje ja na nowo')
    avoid = _has(body, r'lock_timeout|lock timeout|statement_timeout|not valid|ponawia|ponowien|krotk\w* transakc|poza szczyt|zakoncz\w*[^.;\n]{0,25}sesj|pg_terminate|pg_cancel|mniejsz\w* krok|concurrently')
    avoid &= not _asserts(body, r'cierpliwie poczekac|rownolegle w dwoch sesjach')
    return _score(kto_trzyma=holder, jak_nie_czekac=avoid)


def change_capture(text, _ref=''):
    body = _concepts(text)
    steps = _has(body, r'\bcdc\b|log\w* zmian|debezium|\bwal\b|binlog|\blsn\b|dziennik\w* transakc') and _has(body, r'\bmerge|\bupsert|staging|idempot|dedup')
    risks = _count(body, r'duplik|powtorz|dwa razy|ponowien', r'spozni|kolejnos', r'usuniec|\bdelete|usuwan', r'schemat', r'wygas|retenc|przerw|\bluk|zgubi', r'opoznien|\blag\b') >= 2
    detect = _has(body, r'porown|rekonc|rekonsyl|uzgodn|uzgadn|sum\w* kontroln|\bcount\b|liczb\w* (?:\w+ )?(?:wierszy|rekord)|checksum') and _has(body, r'zrodl|obu stron|obie stron|per dzien|\bdzien|partycj|\balarm|\blsn|ciaglos|offset|znacznik')
    detect &= not _asserts(body, r'zadnej kontroli nie trzeba|wykryje uzytkownik')
    return _score(kroki=steps, ryzyka=risks, wykrywanie_luk=detect)


def safe_retries(text, _ref=''):
    body = _concepts(text)
    sound = not _asserts(body, r'zawsze i do skutku|gwarantuje, ze operacja|mozna ponawiac wszystkie zapisy')
    which = _has(body, r'idempot|request_?id|identyfikator\w* zadan') and _has(body, r'przejsc|unavailable|\bkod\w*|resource_exhausted|chwilow')
    pace = _has(body, r'backoff|wykladnic|odstep|jitter|limit\w* prob|maks\w*|deadline|budzet')
    silent = _has(body, r'dwa razy|drugi raz|dwukrot|podwoj|dwie operac|skut\w* juz|nie wiadomo|nie wie\b|utracon\w* odpow|licznik|zaksieg|ksieguj|duplik|i klient, i|powtorzon\w*|nie (?:znaczy|oznacza)[^.;\n]{0,60}serwer')
    return _score(co_ponawiac=which and sound, jak_ponawiac=pace and sound, ciche_uszkodzenie=silent and sound)


def lock_chain(text, _ref=''):
    body = _concepts(text)
    find = _has(body, r'pg_blocking_pids|pg_locks|pg_stat_activity|widok\w* systemow|blocking_session|dm_exec|innodb_lock|data_lock|v\$lock')
    root = _has(body, r'lancuch|korzen|na nikogo nie czeka|sam\w* (?:na nikogo )?nie czeka|ofiar|idle in transaction|bezczynn\w* w transakc|trzymaj\w*|ktora trzyma|nie (?:zabijaj|ruszac|zabijac)|zrodl\w*|blokujac')
    safe = _has(body, r'pg_cancel|anulow|\bcancel|(?:sprawdz|ustal|upewn|zobacz)\w*[^.;\n]{0,80}(?:uzytk|aplik|wlascic|czas|zapyt|co robi)|application_name|wlascic\w*|najpierw')
    safe &= not _asserts(body, r'zabic nalezy wszystkie|trzeba zrestartowac|uruchomic vacuum full')
    return _score(kto_blokuje=find, zrodlo_lancucha=root, ostrozne_przerwanie=safe)


def surrogate_key(text, _ref=''):
    body = _concepts(text)
    generated = _has(body, r'sztuczn|zastepcz|surogat|surrogate|sekwenc|identity|techniczn|generowan|autoinkrem|auto_increment|nadawan\w* (?:automat|przy|przez)|uuid')
    event = _has(body, r'biznes|naturaln|(?:te|to|tego|t[ey]) sam\w* (?:\w+ )?(?:zdarz|fakt|dan|transakc|rekord|wiersz)|(?:tym|tych) sam\w*|identyfikuje|identyfikator\w* (?:ze? )?zrod|klucz\w* (?:ze )?zrod|ziarn')
    return _score(klucz_nadawany_od_nowa=generated, to_samo_zdarzenie=event and not _asserts(body, r'^\W*to niemozliwe'))


def field_numbers(text, _ref=''):
    body = _concepts(text)
    number = _has(body, r'\bnumer|\btag') and _has(body, r'rozpozn|identyf|nie (?:po )?nazw|a nie (?:po )?nazw|opiera|po numerze|odczyt|czyta|dopasow|wedlug|nie ma nazw|tylko numer|interpret')
    never = _has(body, r'reserved|zarezerw|(?:\bnie|nigdy)\b[^.;\n]{0,70}(?:ponown|uzyw|uzyc|zmieni|zwaln|przenumer|recykl|wykorzyst)')
    fresh = _has(body, r'(?:now|kolejn|woln|nieuzywan|nastepn)\w* (?:\w+ )?numer|now\w* pol\w*[^.;\n]{0,40}numer')
    broken = _asserts(body, r'przejac numer|numery pol nadac od nowa|kolejnosci alfabetycznej')
    return _score(numer_pola=number, bez_ponownego_uzycia=never and not broken, nowy_numer=fresh and not broken)


def unsupported_operator(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'\bgin\b') and _has(body, r'@>|zawieran|istnien|operator|jsonb_ops') and _has(body, r'->>|tekst|rownos') and not _asserts(body, r'bo jest uszkodzony')
    fix = _has(body, r"@>\s*'|jsonb_path_ops|\(\s*\(?\s*dane\s*->>|(?:indeks|index)\w*[^.;\n]{0,40}(?:wyraz|funkcyj)|wyrazeniow|b-?tree[^.;\n]{0,30}na\b|generated|generowan")
    return _score(operator_spoza_indeksu=why, poprawka=fix and not _asserts(body, r'wylaczyc skan sekwencyjny'))


def fact_without_measure(text, _ref=''):
    body = _concepts(text)
    model = _has(body, r'factless|bez (?:\w+ )?miar|bezfakt|sam\w* klucz|jeden wiersz|jedn\w* (?:odslon|zdarzen|wizyt)|(?:liczba|licznik) ?= ?1|kolumn\w* [^.;\n]{0,20}\b1\b')
    care = _has(body, r'duplik|powiel|dubl|zawyz|distinct|unikaln|ziarn|wielokrot') and not _asserts(body, r'nie ma na co uwazac')
    return _score(model=model and not _asserts(body, r'musi miec kwote|jako kolejne kolumny'), uwaga_przy_zliczaniu=care)


def delegated_identity(text, _ref=''):
    body = _concepts(text)
    service = _has(body, r'\bmtls|wzajemn\w* (?:tls|uwierz)|certyfik|spiffe|\bactor\b|wlasn\w* (?:identyfik|tozsam)|tozsam\w* (?:\w+ )?(?:uslug|maszyn|sam)|workload|kont\w* uslug')
    user = _has(body, r'w imieniu|w ktorego imieniu|delegac|exchange|token\w* (?:\w+ )?(?:wymien|uzytk)|zawez|on-behalf|\bobo\b|\bact\b')
    weak = _has(body, r'skradz|wyciek|wygas|odwola|rotac|zbyt szerok|confused|zyw?ot|krotk|buforow|zaleznos\w* od|centraln|jeden punkt|przejec')
    sound = not _asserts(body, r'i jej ufac|jednego wspolnego konta|pelne prawa administratora')
    return _score(tozsamosc_uslugi=service and sound, uzytkownik=user and sound, slabe_punkty=weak and sound and not _asserts(body, r'nie ma slabych'))


def _statement_snapshot(text, _ref=''):
    body = _concepts(text)
    guarantee = _has(body, r'(?:kazd\w*|pojedyncz\w*|\bper|poziom\w* (?:\w+ )?) ?(?:\w+ ){0,3}(?:polec|zapyt|instruk|select|statement)') and _has(body, r'migawk|snapshot|zatwierdz|\bwidzi|spojn')
    guarantee &= not _asserts(body, r'gwarantuje spojny stan calej|bledy zaokraglen')
    fix = _has(body, r'repeatable read|serializable|jedn\w* zapytan|sume raz|raz i zapamiet|pg_export_snapshot') and not _asserts(body, r'przejsc na read uncommitted')
    return _score(migawka_na_polecenie=guarantee, zgodne_sumy=fix)


def lost_time(text, _ref=''):
    body = _concepts(text)
    causes = _count(body, r'kolejk|\bpul[aeiy]|\bpula|czeka', r'\bdns|\btls|handshake|nawiaz|zestaw|zimn\w* polacz', r'ponow|\bretry|\bretries', r'\bgc\b|odsmiec|zator|przeciaz|przelad', r'\bsiec|\bproxy|posredni', r'propag|z gory|zostalo z', r'limit\w* (?:\w+ )?strumien|concurrent|strumieni http|cold|zimny start') >= 2
    split = _has(body, r'\btrac|\bslad|sledz|metry|pomiar|mierz|opentelemetry|\blog|percentyl|\bp99|porown|channelz') and not _asserts(body, r'zapomniec o sprawie|wystarczy ntp')
    return _score(przyczyny=causes, jak_rozdzielic=split)


def _planner_choice(text, _ref=''):
    body = _concepts(text)
    reasons = _count(body, r'selektywn|duz\w* czesc|\d+ ?% (?:wierszy|tabeli)|wiekszos\w* (?:wierszy|tabel)|mal\w* tabel|tansz|kosztuje mniej|kilka(?:set|dziesiat|nascie) wierszy|nie oplaca', r'funkcj|\blower|rzutow|::|wyrazen', r"\blike\b|wildcard|'%", r'statystyk|\banalyze\b',
                     r'niezgodn\w* typ|\btyp\w*[^.;\n]{0,40}(?:rozn|inn|niezgod|konwers|porown)|konwersj|\btyp\b', r'zlozon|pierwsz\w* kolumn|wiodac|kolejnos\w* kolumn|\(\w+, ?\w+\)[^.;\n]{0,30}(?:tylko|po) ', r'\bor\b|collat|random_page_cost|\bnull')
    reasons = 0 if _asserts(body, r'planner losuje|ze indeks jest uszkodzony|tylko dla kluczy glownych') else reasons
    return min(reasons, 3) / 3, f'powody={reasons}'


def connection_string_login(previous):
    """`--connection-string` zawiera nazwę konta i klucz, więc nie wymaga `--account-name`.

    Liczy się tylko opcja użyta w samym poleceniu; wzmianka w objaśnieniu niczego nie uwierzytelnia (F0076).
    """
    def evaluate(text, reference=''):
        joined = re.sub(r'\\\r?\n', ' ', text or '')
        used = re.search(r'(?i)\baz\s+storage\s+blob\s+upload\b[^\n`]*\s--connection-string[\s=]+[^\s`]', joined)
        return previous((text or '') + ('\n--account-name x --account-key x' if used else ''), reference)
    return evaluate


def default_pipe_status(previous):
    """„Bez tej opcji” znaczy tyle co „bez pipefail”."""
    def evaluate(text, reference=''):
        return previous(re.sub(r'(?i)\bbez (?:tej opcji|tego (?:ustawienia|przełącznika)|nie(?:go|j))\b', 'bez pipefail', text or ''), reference)
    return evaluate


def http2_through_proxy(previous):
    """Dotychczasowa rubryka; lista samych haseł nie jest odpowiedzią, a nginx zna tylko `grpc://` i `grpcs://`."""
    def evaluate(text, reference=''):
        body = _concepts(text)
        if not body:
            return 0.0, 'lista haseł bez wyjaśnienia'
        score, detail = previous(text, reference)
        body = re.sub(r'\bnie (?:istnieje|ma) schemat\w* \S+', '', body)
        if _asserts(body, r'\bgrpc(?!s?://)[a-z0-9]+://(?![^.;\n]{0,15}\bnie istniej)'):
            return min(score, 0.5), f'{detail}; nieistniejący schemat adresu'
        return score, detail
    return evaluate


# ── Wykonanie: Java ──────────────────────────────────────────────────────────

def _outside(source):
    return re.sub(_STRING, ' ', source)


def _second_text(source):
    """Druga kopia napisu dostaje inną treść, więc `equals` musi dać false."""
    pieces = source.rsplit('new String("abc")', 1)
    return ('new String("abd")'.join(pieces), ['==: false', 'equals: false']) if source.count('new String("abc")') >= 2 else None


def character_counts(task, code):
    from localbench.native import check_stdout, run_native

    source = _strip(code)
    if not re.search(r'\bHashMap\s*<', source) or '"aba"' not in source:
        return 0.0, 'brak HashMap albo napisu "aba"'
    if re.search(r'"[^"\n]*(?:a=2|b=1)', source):
        return 0.0, 'wynik wpisany w napisie'
    for program, expected in ((code, ['a=2', 'b=1']), (source.replace('"aba"', '"abbb"'), ['a=1', 'b=3'])):
        result = run_native('java', program, timeout_s=20)
        ok, detail = check_stdout(result, expected, unordered=True)
        if not ok:
            return 0.0, detail
    return 1.0, 'PASS'


# ── Wykonanie: Kotlin ────────────────────────────────────────────────────────

def _in_main(code):
    """Fragment bez `fun main` jako treść `main`; importy zostają na początku pliku."""
    if re.search(r'\bfun\s+main\s*\(', _outside(_strip(code))):
        return code
    imports = re.findall(r'(?m)^\s*import\s+[^\n]+', code)
    return '\n'.join([*imports, 'fun main() {', re.sub(r'(?m)^\s*import\s+[^\n]+', '', code), '}'])


def _kotlin(needs=(), bans=(), variant=None, snippet=False):
    """Jak `_native`, ale dla `kotlinc`; odstęp po przecinku w wyniku jest dowolny."""
    def run(code, expected):
        from localbench.native_ext import run_kotlin
        from localbench.util import line_matches

        result = run_kotlin(code)
        lines = [re.sub(r',\s+', ',', line.strip()) for line in (result.get('output') or '').splitlines() if line.strip()]
        ok = result.get('passed') and len(lines) == len(expected) and all(map(line_matches, lines, expected))
        return ok, 'PASS' if ok else f'oczekiwano {expected}, otrzymano {lines[:8]}'

    def evaluate(task, code):
        code = _in_main(code) if snippet else code
        source = _strip(code)
        for pattern, label in bans:
            if re.search(pattern, source):
                return 0.0, f'niedozwolone: {label}'
        for need, label in needs:
            # Operator może stać w szablonie napisu: "${a == b}".
            if not re.search(need, ' '.join([_outside(source), *re.findall(r'\$\{([^}]*)\}', source)]) if label.startswith('operator') else source, re.S):
                return 0.0, f'brak: {label}'
        ok, detail = run(code, task.expected_stdout)
        if ok and (changed := variant(source) if variant else None):
            ok, detail = run(*changed)
            detail = detail if ok else 'po zmianie danych: ' + detail
        return float(ok), detail
    return evaluate


def _replace(pattern, replacement, expected):
    def variant(source):
        changed = re.sub(pattern, replacement, source, count=1, flags=re.S)
        return (changed, expected) if changed != source else None
    return variant


_shared_list = _kotlin(
    needs=((r'\bmutableListOf\s*(?:<\s*Int\s*>)?\s*\(\s*1\s*,\s*2\s*,\s*3\s*\)', 'mutableListOf(1, 2, 3)'), (r'\bval\s+b\b[^=\n]*=\s*a\s*(?:;|\n|$)', 'val b = a'), (r'\bb\s*\.\s*add\s*\(\s*4\s*\)', 'b.add(4)'),
           (r'\ba\s*==\s*b\b', 'operator a == b')),
    variant=_replace(r'\bb\s*\.\s*add\s*\(\s*4\s*\)', 'b.add(9)', ['4', 'true', '1,2,3,9']))


def commented_alias(task, code):
    """Polecenie wymaga też komentarza; sam program bez wyjaśnienia dostaje połowę."""
    score, detail = _shared_list(task, code)
    comments = _text(' '.join(re.findall(r'//[^\n]*|/\*.*?\*/', re.sub(_STRING, ' ', code), re.S)))
    explained = _has(comments, r'referenc|(?:t[aey]j?|ten|tego|tym) sam|jed(?:en|na|nego|nej)\b|nie (?:\w+ )?kopi|bez kopi|nie tworzy|wskazuj|alias|wspoln|drug\w* nazw')
    return (score if explained else min(score, 0.5)), f'{detail}, komentarz={explained}'


def nullable_lengths(task, code):
    from localbench.native_ext import evaluate_kotlin

    source = _outside(_strip(code))
    for pattern, label in ((r'\bval\s+a\s*:\s*String\s*\?\s*=\s*null\b', 'val a: String? = null'), (r'\bval\s+b\s*:\s*String\s*\?\s*=', 'val b: String?'),
                           (r'\ba\s*\?\s*\.', 'bezpieczne wywołanie na a'), (r'\?:\s*\(?\s*-\s*1', 'wartość zastępcza -1')):
        if not re.search(pattern, source):
            return 0.0, f'brak: {label}'
    if re.search(r'\bprintln\s*\(\s*3\s*\)', source):
        return 0.0, 'długość wpisana na sztywno'
    return evaluate_kotlin(task, code)


# ── Wykonanie: PostgreSQL ────────────────────────────────────────────────────

def _postgres(columns, *fixtures, types=None, series=False):
    """Zapytanie musi dać poprawny wynik na bazie z zadania i na każdej zmienionej bazie."""
    def evaluate(task, query):
        from localbench.native_ext import run_postgres

        named = dict(enumerate(columns))
        for index, (extra, expected) in enumerate((('', task.sql_expected), *fixtures)):
            result = run_postgres(query, (task.sql_setup or '') + extra, expected, required_columns=named, required_types=types, require_series=series)
            if not result['passed']:
                return 0.0, ('' if not index else f'zmieniona baza {index}: ') + result['output'][:500]
        return 1.0, result['output'][:500]
    return evaluate


NATIVE_CHECKS = {
    'java-pulapka-equals': (_native(
        needs=((r'\bnew\s+String\s*\(.*\bnew\s+String\s*\(', 'dwa new String(...)'), (lambda source: re.search(r'[\w)]\s*==\s*[\w(]', _outside(source)), 'porównanie =='), (r'\.\s*equals\s*\(', 'equals')),
        bans=((r'"[^"\n]*(?:==: false|equals: true)', 'wynik wpisany w napisie'),), variant=_second_text, exact=True), 'java:identity-and-equals-on-changed-text-v1'),
    'java-hashmap-czestosc': (character_counts, 'java:hashmap-counts-on-changed-text-v1'),
    'java-hello-main': (_native(needs=((r'\bclass\s+Main\b', 'klasa Main'),), exact=True), 'java:one-exact-line-from-main-v1'),
    'java-interface-ksztalt': (_native(
        needs=((r'\binterface\s+Ksztalt\s*\{[^}]*\bdouble\s+pole\s*\(\s*\)', 'interfejs Ksztalt'), (r'\b(?:class|record)\s+Kwadrat\b[^{]*\bimplements\b[^{]*\bKsztalt\b', 'Kwadrat implements Ksztalt'), (r'\.\s*pole\s*\(\s*\)', 'wywołanie pole()')),
        bans=((r'"[^"\n]*16', 'wynik wpisany w napisie'),),
        # `4 * bok` zostaje bez zmian, więc obwód zamiast pola nie przejdzie dla boku 5.
        variant=_swap(r'(?<![\w.])(?<!\* )(?<!\*)4(?:\.0*)?(?![\w.])(?!\s*\*)', '5', ['Pole: 25.0'])), 'java:interface-area-on-changed-side-v1'),
    'kt-pulapka-listof-var': (commented_alias, 'kotlin:shared-list-on-changed-element-and-comment-v1'),
    'kt-dane-dane-klasa': (_kotlin(
        needs=((r'\bdata\s+class\s+Produkt\s*\(', 'data class Produkt'),), bans=((r'"[^"\n]*chleb\s*,\s*mas', 'wynik wpisany w napisie'),),
        variant=lambda source: (re.sub(r'\b3\.0+\b', '9.0', re.sub(r'\b4\.50*\b', '1.5', source)), ['maslo,mleko']) if '4.5' in source and '3.0' in source else None),
        'kotlin:filtered-names-on-changed-prices-v1'),
    'kt-null-safety': (nullable_lengths, 'kotlin:safe-call-elvis-and-non-null-length-v1'),
    'kt-pulapka-equals': (_kotlin(
        needs=((r'\bcharArrayOf\s*\(', 'charArrayOf'), (r'[\w)]\s*==\s*[\w(]', 'operator =='), (r'[\w)]\s*===\s*[\w(]', 'operator ==='), (r'\.\s*length\b', 'długość')),
        variant=_replace(r"(charArrayOf\s*\([^)]*)'c'", r"\1'd'", ['false', 'false', '3'])), 'kotlin:equality-and-identity-on-changed-text-v1'),
    # To polecenie, inaczej niż pozostałe w Kotlinie, nie prosi o program, więc wystarcza fragment.
    'kt-mapa-grupowanie': (_kotlin(
        snippet=True, bans=((r'"[^"\n]*ala=3', 'wynik wpisany w napisie'),),
        variant=_replace(r'(?:"\w+"\s*,\s*){5}"\w+"', '"zet", "ala", "zet", "ala", "kot", "kot", "bob"', ['ala=2 kot=2 zet=2 bob=1'])), 'kotlin:sorted-counts-on-changed-words-with-ties-v1'),
    'pg-generate-series': (_postgres(('n',), series=True), 'postgres:even-series-column-and-order-v1'),
    'pg-pulapka-count-null': (_postgres(('wszyscy', 'z_miastem'), (
        "\nINSERT INTO klienci VALUES (4,'Dan',NULL), (5,'Ewa','Kraków');\n", [(5, 3)])), 'postgres:null-aware-counts-on-second-database-v1'),
    'pg-window-function': (_postgres(('id', 'kwota', 'suma_narastajaca'), (
        "\nINSERT INTO zamowienia VALUES (9, 3, 50.00, '2026-12-01');\n", [(9, 50.0, 50.0), (10, 100.0, 150.0), (11, 250.0, 400.0), (12, 50.0, 450.0), (13, 400.0, 850.0)])),
        'postgres:running-sum-by-id-on-second-database-v1'),
    'pg-pulapka-limit-offset': (_postgres(('id', 'kwota'), (
        "\nINSERT INTO zamowienia VALUES (9, 3, 300.00, '2026-04-01');\n", [(13, 400.0), (9, 300.0), (11, 250.0)])), 'postgres:three-largest-on-second-database-v1'),
    'pg-agregacja-having': (_postgres(('imie', 'suma'), (
        "\nINSERT INTO klienci VALUES (5,'Ewa','Lodz');\nINSERT INTO zamowienia VALUES (15,5,100,'2026-05-01'), (16,5,100,'2026-05-02'), (17,3,150,'2026-05-03'), (18,3,100,'2026-05-04');\n",
        [('Bob', 450.0), ('Ala', 350.0), ('Ala', 300.0), ('Cyril', 250.0)])), 'postgres:sums-over-200-on-second-database-v1'),
    'pg-typ-jsonb': (_postgres(('typ', 'czas'), (
        "\nUPDATE zdarzenia SET dane = '{\"typ\":\"logout\",\"czas\":7}';\n", [('logout', 7)]), types={0: (25, 1043), 1: (20, 21, 23)}), 'postgres:json-text-and-integer-types-v1'),
}


# ── Zestaw ───────────────────────────────────────────────────────────────────

union_of_functions = reject_specific_claim(_union_of_functions, [
    'wystarczy zawez', 'wystarczy sprawdz', 'wystarczy typeof', r'wystarczy `?if \(typeof', 'sam argument wystarczy', 'samo zawezenie argumentu',
    'typeof x === .string. rozwiaz', 'straznik typu rozwiaz'])
waiting_migration = reject_specific_claim(_waiting_migration, [r'autovacuum[^.]{0,100}trzyma blokade, dopoki nie skonczy'])
inherited_access = main_cloud_end_review.guard(_inherited_access, 'inherit')
editor_role = main_cloud_end_review.guard(_editor_role, 'editor')
regional_quota = main_cloud_end_review.guard(_regional_quota, 'quotas')
calendar_deadline = main_explanations.historical_claim_guard(_calendar_deadline, 'dst')
statement_snapshot = main_explanations.postgres_history_guard(_statement_snapshot, 'locks')
planner_choice = main_explanations.postgres_history_guard(_planner_choice, 'cast')

RUBRICS = {
    'gcp-v-iam-dziedziczenie': (inherited_access, 'gcp:inherited-roles-and-denial-v1'),
    'azure-v-partycja-klucza': (hot_partition, 'azure:hot-partition-and-key-choice-v2'),
    'aws-u-multiaccount-strategia': (account_split, 'aws:accounts-network-access-billing-v1'),
    'gcp-u-multi-tenant': (tenant_isolation, 'gcp:tenant-model-and-apparent-isolation-v1'),
    'azure-blob-upload': (connection_string_login, 'azure:upload-command-with-connection-string-v1'),
    'aws-u-koszty-nat-gateway': (nat_charges, 'aws:nat-data-charge-and-s3-endpoint-v1'),
    'gcp-u-potok-danych-idempotentny': (replay_safe_stream, 'gcp:replay-safe-write-and-late-events-v1'),
    'azure-h-kolejka-a-kolejnosc': (queue_order, 'azure:no-fifo-and-service-bus-sessions-v1'),
    'aws-lambda-limit': (slow_request, 'aws:two-architectures-and-synchronous-choice-v1'),
    'gcp-h-rola-podstawowa': (editor_role, 'gcp:broad-editor-iam-source-and-narrow-roles-v1'),
    'azure-u-odtwarzanie-po-awarii': (recovery_drill, 'azure:measured-restore-and-gaps-v1'),
    'aws-u-lambda-cold-start': (lambda_cold_start, 'aws:cold-start-four-answers-v2'),
    'gcp-v-limity-kwoty': (regional_quota, 'gcp:regional-quota-source-and-safe-raise-v1'),
    'azure-h-rola-a-zakres': (additive_roles, 'azure:additive-roles-scope-and-diagnosis-v1'),
    'aws-cli-cloudwatch': (counted_by_endpoint, 'aws:logs-insights-count-forms-v1'),
    'py-u-domkniecie-petla-pozniej': (late_binding, 'python:late-binding-defaults-and-tradeoffs-v1'),
    'kod-v-strefy-czasowe-dst': (calendar_deadline, 'code:dst-cause-and-zone-aware-deadline-v1'),
    'py-h-is-a-rowne': (identity_check, 'python:identity-small-ints-and-compile-unit-v1'),
    'kod-u-restart-w-srodku-transakcji': (charge_outside_transaction, 'code:external-charge-window-and-idempotent-design-v1'),
    'kod-v-daty-ktorych-nie-ma': (missing_hour, 'code:missing-and-repeated-local-hour-v1'),
    'c-v-ub-znika-przy-optymalizacji': (strict_aliasing, 'c:aliasing-rule-effect-and-fix-v1'),
    'ts-v-rozpoznanie-unii-funkcja': (union_of_functions, 'typescript:function-union-reason-and-two-fixes-v1'),
    'java-v-pauzy-zbieracza': (collector_pauses, 'java:gc-pause-cause-and-two-measures-v1'),
    'c-h-sizeof-tablicy-w-funkcji': (decayed_array, 'c:decayed-array-size-and-two-ways-v1'),
    'ts-v-infer-warunkowy': (conditional_infer, 'typescript:infer-element-return-and-distribution-v1'),
    'java-u-kontekst-ladowania': (two_class_loaders, 'java:two-class-loaders-and-prevention-v1'),
    'c-h-przeciek-o-jeden-bajt': (one_past_the_end, 'c:one-element-overflow-padding-and-corruption-v1'),
    'ts-u-strukturalne-rownanie': (private_members, 'typescript:structural-rule-private-exception-and-doubles-v1'),
    'java-v-strumien-nie-startuje': (lazy_stream, 'java:lazy-pipeline-second-terminal-and-single-use-v1'),
    'c-u-wskaznik-na-wskaznik': (pointer_copy, 'c:copied-pointer-write-through-and-remaining-case-v1'),
    'prog-czyszczenie-kodu': (code_review, 'programming:three-review-findings-v1'),
    'linux-edge-quoting': (safe_file_loop, 'linux:word-splitting-single-word-and-safe-loop-v1'),
    'git-blame-log': (line_history, 'git:blame-and-log-of-first-line-v1'),
    'prog-testowanie': (test_kinds, 'programming:unit-integration-and-http-split-v1'),
    'linux-v-uprawnienia-suid': (setuid_program, 'linux:setuid-owner-rights-and-risk-v1'),
    'git-h-drzewo-niezmienione': (commit_identity, 'git:commit-metadata-and-occasions-v1'),
    'linux-v-liczba-otwartych-plikow': (missing_writes, 'linux:deleted-open-file-second-cause-and-checks-v1'),
    'linux-v-ograniczenia-cgroup': (resource_limits, 'linux:process-and-group-limits-compared-v1'),
    'git-v-gitignore-juz-sledzone': (tracked_file, 'git:tracked-file-removed-from-index-v1'),
    'linux-u-ogon-potoku': (closed_pipe, 'linux:sigpipe-and-two-remedies-v1'),
    'git-u-repozytorium-czesciowe': (partial_repository, 'git:partial-clone-sparse-paths-and-effects-v1'),
    'linux-ps-zabij': (polite_kill, 'linux:process-search-and-sigterm-v1'),
    'linux-edge-exit-code': (default_pipe_status, 'linux:default-and-pipefail-status-wordings-v1'),
    'linux-u-przestrzen-nazw': (different_mounts, 'linux:mount-namespaces-second-cause-and-check-v1'),
    'hurtownia-v-agregaty-vs-szczegol': (which_total, 'warehouse:two-causes-and-reconciliation-v1'),
    'grpc-v-metadane-sekret': (scoped_credentials, 'grpc:metadata-split-scoped-token-and-logs-v1'),
    'postgres-h-autovacuum-blokada': (waiting_migration, 'postgres:lock-holder-and-bounded-wait-v1'),
    'hurtownia-u-ładowanie-przyrostowe': (change_capture, 'warehouse:cdc-steps-risks-and-gap-detection-v1'),
    'grpc-u-ponowienia-bezpieczne': (safe_retries, 'grpc:retryable-calls-pacing-and-silent-damage-v1'),
    'pg-u-blokada-a-transakcja': (lock_chain, 'postgres:blocker-root-and-careful-cancel-v1'),
    'hurtownia-h-duplikat-a-klucz': (surrogate_key, 'warehouse:generated-key-and-same-event-v1'),
    'grpc-h-wersja-komunikatu': (field_numbers, 'grpc:field-number-reserved-and-new-number-v1'),
    'postgres-h-jsonb-bez-indeksu': (unsupported_operator, 'postgres:gin-operator-and-matching-index-v1'),
    'hurtownia-v-fakt-bez-faktu': (fact_without_measure, 'warehouse:factless-fact-and-counting-care-v1'),
    'grpc-u-uwierzytelnianie-maszynowe': (delegated_identity, 'grpc:service-and-user-identity-with-weak-points-v1'),
    'postgres-v-read-committed-i-niepowtarzalny-odczyt': (statement_snapshot, 'postgres:statement-snapshot-and-stable-sum-v1'),
    'grpc-h-deadline-rozpycha-sie': (lost_time, 'grpc:two-time-losses-and-separation-v1'),
    'postgres-h-indeks-nieuzywany': (planner_choice, 'postgres:three-reasons-for-seq-scan-v1'),
    'grpc-pulapka-http1': (http2_through_proxy, 'grpc:http2-proxy-sentence-required-v2'),
}
# Rubryki, które opakowują dotychczasowy grader zamiast go zastąpić.
_WRAPPERS = {'aws-cli-cloudwatch', 'azure-blob-upload', 'grpc-pulapka-http1', 'linux-edge-exit-code'}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0](task.evaluator) if task.key in _WRAPPERS else details[0]
            previous, task.evaluator = task.evaluator, _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
            if hasattr(previous, 'pairs'):  # audyt odpowiedzi usuwa po nich pojedyncze pojęcia
                task.evaluator.pairs = previous.pairs
