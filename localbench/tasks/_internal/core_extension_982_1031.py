"""Gradery kanału B dla partii core-v1 982–1031.

Rubryki tekstowe sprawdzają współwystępowanie pojęć, a nie frazy wzorca. Polecenia
`find` i `rm` są czytane jako argumenty, bez uruchamiania. Wcześniej ustalone błędne
tezy (Power BI, REST, Git, blokady) nadal ograniczają ocenę do połowy.
"""

import re

from localbench.static_eval import reject_specific_claim
from localbench.tasks._internal import main_runtime_end_review, shard08_contradictions
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts, _together
from localbench.tasks._internal.core_extension_832_859 import _all_or_half, _native
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.core_extension_932_981 import _sentences
from localbench.tasks._internal.shard08_gh_pr import _commands


def _adjacent(body, *groups):
    """Wszystkie pojęcia w dwóch kolejnych zdaniach."""
    parts = _sentences(body)
    return any(all(_has(pair, group) for group in groups)
               for pair in (' '.join(parts[index:index + 2]) for index in range(len(parts))))


def _code(text):
    blocks = re.findall(r'```[a-zA-Z]*\s*\n(.*?)```', text or '', re.S)
    return '\n'.join(blocks) if blocks else text or ''


# ── Liczby: OLAP i Power BI ──────────────────────────────────────────────────

def semi_additive(text, _ref=''):
    body = _concepts(text)
    why = _together(body, r'\bsum|\bdod[ae]|zsum|zlicz|\w*licz(?:on|y)', r'chwil|(?:t[eay]|ten|tego|tych) sam\w*|wielokrot|\brazy\b|podwojn|kolejn\w* (?:stan|odczyt|dni)|migawk|zdjeci|'
                    r'(?:na|w) dan\w* (?:dzien|dniu|moment|chwil)|\b\d+ dni\b|nie jest stan|bez ?sens|nie ma sensu') and not _asserts(body, r'jest poprawnym stanem')
    name = _has(body, r'semi.?addyt|semi.?addit|pol-?addyt|czesciowo addyt') and _has(body, r'ostatni|last|max\s*\(|zamkniec') and _has(body, r'sredni|\bavg|usredn')
    sql = _has(body, r'row_number\s*\(|\brank\s*\(|max\s*\(\s*[\w.]*(?:dat|dzien|day|dt)|last_value|first_value|distinct on|arg_max|max_by')
    difference = _adjacent(body, r'(?<!pol)(?<!pol-)(?<!semi)(?<!semi-)(?<!nie)addytywn|fully additive', r'wszystkich|kazd\w* (?:\w+ )?wymiar|po czas|sprzedaz|przychod|wzdluz|w tym czas|lacznie z czas|dowoln')
    return _score(dlaczego_nie_suma=why, nazwa_i_agregacja=name, logika_sql=sql, roznica=difference)


def null_dimension(text, _ref=''):
    body = _concepts(text)
    false = _asserts(body, r'group by`? (?:\w+ )?(?:odrzuca|usuwa|pomija|gubi|ignoruje|wyrzuca)[^.;\n]{0,40}null|kazdy null tworzy osobn|null-?e? tworza osobne')
    grouped = _has(body, r'null|pust') and _has(body, r'(?:jed(?:en|n)|wspoln|pojedyncz|t[ae]j? sam|tej sam)\w* (?:\w+ ){0,2}(?:grup|wiersz|wartos|kubel|kategor)|sklej|zlew|w jeden\b|w jedna\b')
    source = _adjacent(body, r'\bjoin|zlacz|laczeni|filtr|\bwhere|warun|null\w* (?:samej )?miar|miar\w*[^.;\n]{0,25}null|\bcount|\bavg|ukryw|inn\w* ziarn|<>|!=|not in',
                       r'gubi|\bgin|wypad|odpad|znik|pomij|pomin|odrzuc|usuw|wyrzuc|odfiltr|filtrz|nie (?:spelni|znajd|pasuj|obejm|uwzgled|ma pary|dopas)|ukryw|rozbiezn|rozjazd|rozni')
    source &= not _asserts(body, r'jako zero|przez zaokraglen')
    return _score(jedna_grupa_null=grouped and not false, zrodlo_rozjazdu=source and not false)


def stale_report(text, _ref=''):
    body = _concepts(text)
    return _score(
        historia_odswiezen=_together(body, r'histori|refresh history|\bstatus|dziennik|\blog\w*|\blist\w* odswiez|ostatni\w* (?:\w+ )?odswiez', r'odswiez|refresh|\bprob|\bblad|\bbled'),
        poswiadczenia=_has(body, r'poswiadczen|\bhasl|\btoken|credential|uwierzyteln|dane logowan|danych logowan|\bkont\w* (?:uslug|serwis)|autoryzac'),
        brama=_has(body, r'\bbram|gateway'))


def model_upkeep(text, _ref=''):
    body = _concepts(text)
    registry = _count(body, r'nazewn|\bnazw|konwencj', r'slownik|katalog|rejestr|\bspis|dokumentac|inwentar', r'wlascic|odpowiedzialn', r'\bstatus|aktualn|oficjaln|certyfik|zatwierdz|oznacz', r'\bopis') >= 2
    change = _has(body, r'\btest|porown|regres|walidac|sprawdz|weryfik') and _has(body, r'wersj|repozyt|\bgit\b|przeglad|pull request|zatwierdz|pipeline|wdroz|wdraz|publik|\bci\b')
    change &= not _asserts(body, r'bez sprawdzania|publikowac od razu')
    clean = _has(body, r'usuw|usun|sprzat|archiwiz|wycof|nieuzyw|deprec|porzadk\w* (?:miar|model|tabel)|kasow') and not _asserts(body, r'stare miary najlepiej zostawic')
    return _score(rejestr_miar=registry, kontrola_zmian=change, usuwanie_starych=clean)


def incremental_cube(text, _ref=''):
    body = _concepts(text)
    incremental = _has(body, r'przyrost|partycj|inkrement|incremental|\bdelt|watermark')
    late = _has(body, r'spozni|\bopozn|korekt|wsteczn|poprawk|late|zmian\w* (?:\w+ )?(?:wymiar|histor|star)|(?:edycj|aktualizacj)\w* (?:\w+ )?(?:histor|star|wczesn)') and _has(
        body, r'przelicz|ponown|\bokn|odswiez|przetw|uniewazn')
    other = _has(body, r'atomow|podmi[ae]n|\bswap|przelacz|transakc|polow\w* danych|czesciow\w*|sum\w* kontroln|uzgodn|rekoncyl|porown|idempot|podwojn|duplikat|rozjazd|star\w* agreg|blue|migawk')
    broken = _asserts(body, r'jest wtedy zawsze zachowana|ryzyk nie ma')
    return _score(przyrost_na_partycjach=incremental, spoznione_dane=late and not broken, drugie_ryzyko=other and not broken)


def _many_to_many(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'(?:kilk|wiel|\bob[ua]|kazd|dwoch|dwoma|dwie)\w*[^.;\n]{0,60}(?:grup|wiersz|dopas|opiekun|kategor|rekord|stron|raz)|naklada|overlap|wielokrotn|powtarza|nieaddyt|zwielokrot|(?:dwa|kilka) razy')
    why &= not _asserts(body, r'bo relacja jest nieaktywna|blad zaokraglania')
    design = _has(body, r'posredni|\bmost|bridge|tabel\w* lacz|gwiazd|\bjed(?:en|n\w*)[- ]do[- ]wiel|\b1\s*:\s*(?:\*|n\b|wiel)|(?:unik|niepowtarz)\w*[^.;\n]{0,25}(?:klucz|wartos|wymiar)|(?:klucz|wymiar)\w*[^.;\n]{0,25}unik')
    design &= not _asserts(body, r'najlepiej zostawic model|dwukierunkowe na wszystkich')
    return _score(wielokrotne_liczenie=why, model=design)


def _date_table(text, _ref=''):
    body = _concepts(text)
    return _score(
        tabela_dat=_has(body, r'tabel\w* (?:\w+ )?dat\b|kalendarz|wymiar\w* (?:czas|dat)|date table|calendar'),
        ciaglosc=_has(body, r'ciagl|bez (?:luk|dziur|przerw)|kazdy dzien|wszystkie (?:\w+ )?(?:dni|daty)|nieprzerw|\bprzerw|\bluk|\bdziur|jed\w* wiersz\w* na (?:kazdy )?dzien') and not _asserts(body, r'zawierac tylko te dni'),
        powiazanie=_has(body, r'relacj|powiaz|polacz|oznacz|mark as'))


def _filter_context(text, _ref=''):
    body = _concepts(text)
    context = _has(body, r'filtr|filter|calculate|zawez') and _has(
        body, r'nadpis|zastep|zastap|zajmuje miejsce|overwrite|w kazdej komorc|zalez\w*[^.;\n]{0,80}(?:wizualiz|\bosi|filtr|kontekst|wiersz)|(?:inn|wlasn|rozn)\w* (?:\w+ )?(?:filtr|kontekst)|osobno dla kazdej')
    context &= not _asserts(body, r'zawsze daje te sama liczbe')
    robust = _has(body, r'keepfilters|removefilters|\ball\b|\ballselected|\ballexcept|isinscope|hasonevalue|jawnie (?:usu|zach|okresl|czysc)') and not _asserts(
        body, r'nie uzywac modyfikator|osobna miare dla kazdej')
    return _score(wplyw_kontekstu=context, jawna_kontrola=robust)


def shared_model(text, _ref=''):
    body = _concepts(text)
    architecture = _has(body, r'(?:\bjed(?:en|na|nego|nym|no)\b|wspoln|wspoldziel|central|certyfik|kanonicz|zlot|semantycz)\w*[^.;\n]{0,50}(?:model|zestaw|warstw|miar|definic|zrodl|dataset)') and _has(
        body, r'\bmiar|definic|slownik|metryk') and not _asserts(body, r'zachowac wlasny model')
    obstacle = _has(body, r'uzgodn|definic\w*[^.;\n]{0,60}(?:inn|rozn|znacz|spor)|znacz\w* co innego|elastyczn|obchodz|obejsc|kolejk|waskie gardl|dotyka|wplywa na|kompromis|wlascic|zatwierdz|zgodnos|spowaln|wydajnos|uprawn|odpowiedzialn|governance|kosztown|konflikt')
    obstacle &= not _asserts(body, r'nie sprawia zadnych trudnosci|nie ma w tym nic trudnego|trudny jest tylko')
    return _score(wspolny_model=architecture, trudnosci=obstacle)


def _calculated_column(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'kontek\w* wiersz|wiersz po wierszu|wiersz\w* po wiersz|biezac\w* wiersz|poziom\w* wiersz|row context|kazd\w* (?:rekord|wiersz)\w* (?:osobno|oddzielnie|z osobna)') and not _asserts(body, r'dynamicznie w kontekscie filtrow')
    how = _has(body, r'\brelated(?:table)?\b|lookupvalue') and not _asserts(body, r'nie ma sposobu')
    return _score(kontekst_wiersza=why, pobranie_wartosci=how)


def _row_security(text, _ref=''):
    body = _concepts(text)
    setup = _has(body, r'\brls\b|\brol[aeię]|\bregul|row-level') and _has(body, r'userprincipalname|username\s*\(|tozsam|mapow|mapuj|uprawnien|\blogin|viewer|dynamiczn|e-?mail')
    who = r'admin|czlonk|member|contributor|wspoltworc|wspolpracownik|wlasciciel|edytor|(?:praw|uprawnien)\w* (?:do )?edycj'
    gap = _has(body, rf'(?:{who})\w*[^.;\n]{{0,90}}(?:widz|omij|nie (?:dzial|dotyc|obow|podleg)|wszystk|pelny|ignor)|(?:nie (?:dziala|dotyczy|obowiazuje|stosuje)|omija|widz\w* wszystk)[^.;\n]{{0,90}}(?:{who})')
    gap |= _has(body, r'brak\w* relacj|bez relacji|nie (?:jest|sa|ma) (?:\w+ )?(?:polacz|powiaz|relacj)|odlaczon|kierun\w*[^.;\n]{0,25}relac|relac\w*[^.;\n]{0,50}kierun|dwukierunk|eksport|obejsc|osadz|service principal|z konta|wyswietl jako|view as|bidirec')
    gap &= not _asserts(body, r'bezwyjatkowo|nigdy nie zawodzi')
    return _score(role_i_tozsamosc=setup, gdzie_zawodzi=gap)


# ── Liczby: chmura ───────────────────────────────────────────────────────────

def impersonation_chain(text, _ref=''):
    body = _concepts(text)
    caller = _has(body, r'token ?creator|getaccesstoken') and _has(body, r'\btoken(?!creator| creator)|krotko|impersonate-service-account|impersonated')
    target = _has(body, r'(?:kont|samo|docelow|service account)\w*[^.\n]{0,140}(?:\brol|\bról|uprawn|roles/)[^.\n]{0,100}(?:zasob|bucket|bigquery|storage|danych|pub/?sub|projek)|(?:\brol|uprawn)\w*[^.\n]{0,60}(?:zasob|bucket|bigquery|storage|danych)[^.\n]{0,60}\bkon[tc]|objectviewer|objectadmin|dataviewer|data viewer')
    target &= not _asserts(body, r'nie potrzebuje zadnych uprawn|zadne role nie sa potrzebne')
    return _score(wywolujacy=caller, konto_docelowe=target)


def _region_failover(text, _ref=''):
    body = _concepts(text)
    disk = _has(body, r'\bdysk') and _has(body, r'\blrs\b|\bzrs\b|brak\w* (?:\w+ )?(?:geo|kopii)|nie (?:ma|jest|obsluguj\w*|maja|sa|replikuj\w*|przenosi\w*)[^.;\n]{0,70}(?:grs|geo|kopi|region|replik)|tylko w (?:obrebie|jednym|ramach)')
    disk &= not _asserts(body, r'dysk\w* zarzadzan\w* ma\w* replikacj\w* grs|sa replikowane synchronicznie')
    account = _has(body, r'asynchron|z opoznieniem|last ?sync|\brpo\b|ostatni\w* (?:zapis|synchron)') and not _asserts(body, r'(?<!a)synchronicznie')
    plan = _has(body, r'site recovery|\basr\b|backup|kopi\w* zapasow|migawk|snapshot') and _has(body, r'\btest|cwicz|odtw|odtwarz|przywr|porown|\brto\b|failover')
    plan &= not _asserts(body, r'niczego nie da sie')
    return _score(dysk=disk, konto_grs=account, plan=plan)


# ── Logika ───────────────────────────────────────────────────────────────────

def earliest_finish(text, _ref=''):
    body = _concepts(text)
    fails = r'zawodz|zawies|\bblok|zajm|kolid|zamiast|gorsz|\btrac|\bzle\b|\bzly|nie (?:dziala|daje|gwarant)|kontr|odrzuc|przeci|wyklucz|mniej|tylko jedno'
    chosen = _together(body, r'\bkoni?ec|\bkonc|zakoncz|\bfinish|\bend\b', r'sort|rosnac|najwczesn|kryter|najszybciej|earliest|wybier|porzadk|uporzadk|wedlug')
    chosen &= not _asserts(body, r'(?:^|\n|najlepiej |nalezy |trzeba |powinno sie )(?:po)?(?:sortowac|wybierac|brac)[^.;\n]{0,25}(?:najkrotsz|start|poczat|rozpocz)|konca zawodz')
    return _score(najwczesniejszy_koniec=chosen,
                  dlaczego_nie_start=_adjacent(body, r'\bstart|poczat|rozpocz|zaczyn', fails),
                  dlaczego_nie_dlugosc=_adjacent(body, r'krot|dlugosc|trwani', fails))


def rare_failure(text, _ref=''):
    body = _concepts(text)
    record = _has(body, r'\blog|\bslad|trace|telemetr|rejestr|zapisuj|zapisz|zapisyw|nagryw|zrzut|monitor') and _has(
        body, r'identyfikator|kontekst|wejsci|wersj|korelac|trace|paramet|\bid\b|srodowis|instanc|szczegol|stan')
    causes = _has(body, r'wyscig|\brace|wspolbiez|\bwatk|kolejnos|\bcache|wspoldziel|instanc|niezainicj|timeout|przypad\w* brzeg|brzegow|\bwzor[ce]|wspoln\w* cech')
    provoke = _has(body, r'obciaz|stress|w petli|\brazy\b|odtw|replay|ziarn|\bseed|fuzz|chaos|wstrzyk|sztuczn|izol|bisect|wylacza|canary|symul|powiel|nagran|sanitizer|(?:puszcz|uruch|wykon)\w*[^.;\n]{0,30}(?:ponown|wielokrot)')
    return _score(zapis_kontekstu=record, hipotezy=causes, wywolanie_czestsze=provoke)


def short_stall(text, _ref=''):
    body = _concepts(text)
    causes = _count(body, r'\bgc\b|garbage|odsmiec', r'deadlock|zaklesz|contention|rywaliz|\bblokad|\block', r'\bpul[aeiy]|starvation|wyczerp|wszystkie watki', r'\bbaz|\bsql|zapytan',
                    r'\bsiec|\bdns|zewnetrzn|timeout|zaleznosc', r'\bswap|\bdysk|i/o', r'\bcpu|procesor|skok\w* ruch|przeciaz')
    checks = _count(body, r'zrzut|dump|jstack|\bstos', r'profil|sampl|\bperf\b|strace|flame', r'\blog\w* (?:\w+ )?gc|gc[- ]?log|xlog|logowanie gc', r'metry|wykres|monitor|prometheus|grafana|licznik',
                    r'slow query|\btrace|sledzeni|\bapm|explain|pg_stat|tracing', r'test\w* (?:\w+ )?obciaz|reproduk|vmstat|iostat|\btop\b|\bsar\b')
    checks = 0 if _asserts(body, r'nie da sie tego potwierdz') else checks
    return _score(dwie_hipotezy=causes >= 2, dwa_potwierdzenia=checks >= 2)


def lcs_two_rows(text, _ref=''):
    body = _concepts(text)
    rows = _has(body, r'(?:\bdw(?:a|och|oma|ie|u)|\b2|poprzedni\w*|biezac\w*|\bjed\w*)[^.;\n]{0,30}(?:wiersz|rzad|rzed|kolumn)|min\s*\(\s*n\s*,\s*m|min\s*\(\s*m\s*,\s*n|dlugosci krotsz')
    lost = _has(body, r'nie (?:da sie|mozna|odtworz\w*|bedzie mozna|wiemy|wiadomo|znamy|odzysk\w*|mamy)[^.;\n]{0,70}(?:podciag|\bznak|sciezk|tresc|sekwenc|rozwiaz|decyzj)|'
                      r'(?:podciag|sciezk|histori)\w*[^.;\n]{0,60}(?:nie (?:da sie|mozna|odtworz|jest)|utrac|nadpisan|przepad|strac)|\btrac\w*[^.;\n]{0,50}(?:podciag|sciezk|mozliwos)')
    lost &= not _asserts(body, r'nic (?:sie )?(?:przez to )?(?:sie )?nie trac|niczego sie nie traci|nadal mozna odtworzyc|nie odtworzymy (?:wtedy )?dlugosci')
    return _score(dwa_wiersze=rows, brak_odtworzenia=lost)


def mutated_argument(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'(?:t[aey]j?|ten|tego) sam\w* (?:list|obiek|referenc|miejsc)|referenc|odwolani|\balias|wskazni') and _has(body, r'zmieni|mutuj|mutac|modyf|append|w miejscu')
    search = _has(body, r'\bid\s*\(|operator\w* is\b|\ba is b\b|breakpoint|punkt\w* przerw|pulapk|debug|krotk|\btuple|porown|przed (?:wywol|i po)|\bassert|przejrz|wyszuk|\bgrep|traceback|sledz|profil|\blogow|print')
    prevent = _has(body, r'\bkopi|\bcopy|deepcopy|\blist\(|now\w* (?:list|kolekcj)|niemut|niezmien|immutab|\[:\]') and not _asserts(body, r'przekazuje listy przez kopie|ani temu zapobiec')
    search &= not _asserts(body, r'nie da sie ustalic')
    return _score(ta_sama_lista=mechanism, szukanie=search, zapobieganie=prevent)


def last_comparison_count(previous):
    """Gdy odpowiedź używa etykiety z polecenia, liczy się jej ostatnia wartość."""
    def evaluate(text, reference=''):
        found = re.findall(r'porownan\w*\s*[:=]\s*(\d+)\b', re.sub(r'[*`]', '', _text(text)))
        return (float(found[-1] == '10'), f'porownania={found[-1]}') if found else previous(text, reference)
    return evaluate


def hash_table_overhead(text, _ref=''):
    body = _concepts(text)
    where = _count(body, r'wskazni|pointer|referenc', r'naglow|metadan|\bobiekt|opakow|boxing|boxed|\bwezl', r'\bpust|zapas|woln\w* (?:slot|miejsc|kubel)|wspolczynnik|load ?factor|wypeln|obloz|zapeln',
                   r'wyrown|padding|alokator|fragmentac') >= 2
    cut = _has(body, r'(?:otwart\w*|open)[ -]?(?:adres|addr)|adresowani\w* otwart|typ\w* prost|prymityw|(?:wyzsz|wieksz|podn|zwieksz|blizej)\w*[^.;\n]{0,50}(?:wypeln|wspolczyn|\bload|obloz|zapeln)|'
                     r'(?:wypeln|wspolczyn|load ?factor|obloz|zapeln)\w*[^.;\n]{0,40}(?:0[.,][789]|wyzsz|podn|zwieksz)|pojemnos\w*[^.;\n]{0,20}z gory|reserve|swiss|robin hood|fastutil|zarezerw\w* rozmiar|w jednej (?:\w+ )?tablic|plask\w* tablic|sondowa|probing|zwart|cuckoo|kukulcz')
    cut &= not _asserts(body, r'nie da sie go zmniejszyc|na posortowana liste')
    return _score(gdzie_ginie=where, jak_zmniejszyc=cut)


def quicksort_stack(text, _ref=''):
    body = _concepts(text)
    when = _has(body, r'posortowan|uporzadkowan|\bsorted|\bskraj|element\w* dzielac|pivot|niezbalans|nierown\w* podzial|skrajn|rown\w* (?:wartosc|element)') and _has(
        body, r'n\s*[-−–]\s*1|o\s*\(\s*n\s*\)|liniow|milion\w* razy|\bn poziom|glebokos\w*[^.;\n]{0,20}\bn\b|10 mln|(?:o|tylko) jeden element|tyle,? ile|depth\s*[~=≈]\s*n|0\s*/\s*n')
    fix = _has(body, r'(?:rekur|wywol)\w*[^.;\n]{0,70}(?:mniejsz|krotsz)|(?:mniejsz|krotsz)\w*[^.;\n]{0,90}(?:rekur|petl|iterac|najpierw)|losow\w* (?:\w+ )?(?:wybor|pivot|element)|losuj|\blosow|median|ogonow')
    fix &= not _asserts(body, r'rekurencyjnie sortowac wieksza|dokupic pamieci')
    return _score(kiedy_liniowa=when, poprawka=fix)


def stable_sort(text, _ref=''):
    body = _concepts(text)
    reason = _has(body, r'stabiln') and _has(body, r'\brown|jednakow|tak\w* sam|t[ey]m? sam|tych samych|identyczn|kolejnos')
    name = _has(body, r'merge ?sort|scalani|timsort|insertion|wstawiani|counting|zliczani|bubble|babelkow|radix|pozycyjn')
    name &= not _asserts(body, r'uzyc (?:quicksort|heapsort)|(?:quicksort|heapsort)\w*,? (?:ktory )?jest stabiln')
    return _score(stabilnosc=reason, algorytm=name)


def mutated_key(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'\b_*hash|\bhasz|skrot') and _has(body, r'zmieni|\binn|mutac|\bnow') and _has(body, r'kubel|kubl|miejsc|bucket|\bslot|pozycj|szuk|adres|komork|przegrod|przy wstawiani')
    mechanism &= not _asserts(body, r'porownuje obiekty po adresie')
    ways = _count(body, r'frozen|niemut|niezmienn|krotk|\btuple|immutab|namedtuple', r'(?:kluczem|klucz\w*|slownik\w*)[^.;\n]{0,50}(?:identyfikator|\bid\b)|\bobj\.id|identyfikator|uuid',
                  r'\bpop\s*\(|usun\w*[^.;\n]{0,70}(?:wstaw|\bdoda|ponown)|ponown\w* (?:wstaw|doda)|wyjm\w*[^.;\n]{0,60}(?:wloz|wstaw|z powrotem)|\bdel\b', r'pol\w*,? ktore (?:sie |nigdy )*nie|(?:stal|niezmien)\w* pol|z pol niezmien|\bpol\w*[^.;\n]{0,40}(?:niezmien|\bstal[eay])')
    return 0.5 * mechanism + 0.25 * min(ways, 2), f'mechanizm={mechanism}, strategie={ways}'


def length_hash(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'(?:sam|jednakow|rown|identyczn)\w* dlugosc|dlugosc\w*[^.;\n]{0,70}(?:koliz|ten sam|jed(?:en|nym)|tych samych|powtarz|niewiel|malo)|(?:kilka|kilkanascie|kilkadziesiat|niewiele) (?:\w+ )?(?:wartos|kubel)|nie rozprasza|koliduj') and _has(
        body, r'kubel|kubl|lancuch|liniow|po kolei|\blist|przeglad|przeszuk')
    mechanism &= not _asserts(body, r'funkcja mieszajaca jest dobra')
    return _score(skupienie_kluczy=mechanism, srednia_103=_has(body, r'(?<![\d.,])103(?:[.,]\d+)?(?!\d)'))


def redelivered_message(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'(?:co najmniej|przynajmniej) (?:jeden )?raz|at[- ]least[- ]once|(?:brak|\bbez|nie dotr|przed|nie (?:zdazyl|otrzyma|dosta))\w*[^.;\n]{0,40}(?:potwierdz|\back)|(?:potwierdz\w*|\back)\b[^.;\n]{0,50}(?:nie dotr|\bbrak|zgin|nie dosz|gubi|przepad)|(?:broker|kolejk)\w* nie wie|(?:odda|dostarcz|wysyl|dorecz)\w*[^.;\n]{0,30}(?:drugi raz|ponown|jeszcze raz)')
    fix = _has(body, r'idempot|dedup|(?:identyfikator|klucz|\bid\b|message_?id|znacznik)\w*[^.;\n]{0,90}(?:zapis|sprawdz|przetworz|obsluz|unik|unique)|(?:zapis|sprawdz)\w*[^.;\n]{0,70}(?:identyfikator|klucz|\bid\b)')
    fix = fix and _has(body, r'konsum|odbiorc|po stronie|worker|handler|w bazie|\btabel|outbox|dostawc|przed wysyl')
    fix &= not _asserts(body, r'zwiekszyc liczbe prob')
    return _score(co_najmniej_raz=why, idempotentny_odbiorca=fix)


# ── Język ────────────────────────────────────────────────────────────────────

def find_and_delete(text, _ref=''):
    """Czyta argumenty `find`; kolejność ma znaczenie, bo `-delete` przed testami usuwa wszystko."""
    code = _code(text)
    commands = _commands(code)
    best = (0.0, 'brak polecenia find')
    for index, (raw, separator) in enumerate(commands):
        tokens = raw[1:] if raw[:1] == ['sudo'] else raw
        if tokens[:1] != ['find']:
            continue
        paths = [token for token in tokens[1:next((i for i, token in enumerate(tokens) if token.startswith('-') and i), len(tokens))]]

        def at(option, values):
            return next((i for i, token in enumerate(tokens[:-1]) if token == option and tokens[i + 1] in values), None)

        name = at('-name', {'*.log'}) or at('-iname', {'*.log'})
        kind = at('-type', {'f'})
        # Starsze niż 7 pełnych dób: +7 (co najmniej 8 dób) albo +6 (co najmniej 7 dób).
        age = at('-mtime', {'+7', '+6'}) or at('-mmin', {'+10080'}) or at('-newermt', {'7 days ago', '-7 days'})
        action = next((i for i, token in enumerate(tokens) if token == '-delete'), None)
        if action is None and (run := next((i for i, token in enumerate(tokens) if token in ('-exec', '-execdir', '-ok')), None)):
            command = tokens[run + 1:]
            action = run if command[:1] in (['rm'], ['/bin/rm'], ['/usr/bin/rm']) and '{}' in command else None
        following = commands[index + 1][0] if separator == '|' and index + 1 < len(commands) else []
        if action is None and '-print0' in tokens:
            options = ' '.join(following)
            if following[:1] == ['xargs'] and re.search(r'(?:^| )(?:-\w*0\w*|--null)(?: |$)', options) and re.search(r'\brm\b', options) and (
                    re.search(r'(?:^| )(?:-\w*r\w*|--no-run-if-empty)(?= .*\brm\b)', options) or re.search(r'\brm\b.* -\w*f', options)):
                action = tokens.index('-print0')
            elif 'read' in following and '-d' in following and re.search(r'\brm\b', code):
                action = tokens.index('-print0')
        tests = [position for position in (name, kind, age) if position is not None]
        result = _all_or_half(
            katalog=paths in (['/var/log'], ['/var/log/']), nazwa=name is not None and re.search(r'''-i?name\s+(?:'\*\.log'|"\*\.log"|\\\*\.log)''', code),
            tylko_pliki=kind is not None, wiek=age is not None, usuniecie_po_testach=action is not None and all(position < action for position in tests),
            bez_alternatywy='-o' not in tokens and '-or' not in tokens)
        best = max(best, result, key=lambda item: item[0])
    return best


def empty_variable_glob(text, _ref=''):
    body, code = _concepts(text), _code(text)
    reason = _together(body, r'\bpust|nieustaw|niezdefin|nie (?:jest|zostal\w*|bedzie) (?:ustaw|zdefin)|nie ma wartos|\bbrak\w* (?:wartosc|zmienn)|zmienn\w* brak|nie istnieje', r'glown|korzen|\broot|/\s?\*\.log|katalog\w* /|innym katalog|inny katalog|niewlasciw')
    reason |= _together(body, r'spacj|bialy\w* znak', r'rozpad|rozbi|\bdziel|podziel|kilka|osobn|rozdziel|wiele')
    guard = re.search(r'\$\{\w+:\?|(?:-n|-d)\s+"\$\{?\w+\}?"|\bfind\s+(?:--\s+)?"\$\{?\w+[^"]*"|\bcd\s+(?:--\s+)?"\$\{?\w+[^"]*"\s*&&|\bset\s+-\w*u', code)
    return _score(powod=reason, bezpieczne_polecenie=guard and not re.search(r'\brm\s+(?:-\S+\s+)*\$', code))


def _swallowed_update(text, _ref=''):
    body = _concepts(text)
    cause = _adjacent(body, r'blokad|\block|sekcj|\bsemafor', r'nie obejmuj|\bpoza\b|przed (?:sekcj|blokad|wejsc|zajec)|(?:rozn|osobn|wlasn|inn|now)\w* (?:\w+ ){0,2}`?(?:blokad|\block|asyncio)|tylko zapis|dopiero zapis|nie (?:ta|te) sam|'
                      r'odczyt\w*[^.;\n]{0,70}(?:await|poza|przed)|czyta\w*[^.;\n]{0,60}await|threading\.lock|zbyt wczesnie|za wczesnie|po zwolnieni|zwolnion|tylko (?:wokol|na czas)|(?:za|zbyt) (?:wask|krotk)|pod blokada jest (?:juz )?(?:tylko|samo)')
    rule = _has(body, r'(?:\bcal|w jedn)\w*[^.;\n]{0,50}(?:odczyt|sekcj|operac|read-modify|cykl|sekwencj)|odczyt\w*[^.;\n]{0,60}zapis\w*[^.;\n]{0,80}(?:blokad|\block|sekcj|niepodziel)|\bt[aeyą] sam\w* (?:\w+ ){0,2}(?:blokad|\block)|'
                      r'(?:wspoln|jedn)\w* (?:\w+ )?(?:blokad|\block)|atomow')
    return _score(przyczyna=cause, regula=rule)


def reset_modes(text, _ref=''):
    body = _concepts(text)
    areas = _has(body, r'robocz|working (?:tree|dir)|plik\w* na dysku') and _has(body, r'indeks|staging|poczekaln|\bindex') and _has(body, r'\bhead\b|commit|repozytor')
    parts = {name: [] for name in ('soft', 'mixed', 'hard')}
    for match in re.finditer(r'\b(soft|mixed|hard)\b(.*?)(?=\b(?:soft|mixed|hard)\b|\n\s*\n|\Z)', body, re.S):
        parts[match[1]].append(match[2])
    kept = r'zostaj|zostaw|bez zmian|nie (?:zmieni|rusz|dotyk|narusz|tyka)|zachow|pozosta|nietkn|nienarusz'
    soft = any(_has(part, kept + r'|tylko (?:\w+ )?(?:head|wskazni|commit)') and not _has(part, r'kasuj|usuwa|czysc|nadpis') for part in parts['soft'])
    mixed = any(_has(part, r'indeks|staging|czysc|unstag|\bindex|poczekaln|oprozn|przenos\w*[^.;\n]{0,40}robocz') and _has(part, r'plik|robocz|working|dysk|' + kept) and not _has(part, r'niczego nie zmieni|(?:zmienia|przestawia) tylko head')
                for part in parts['mixed'])
    hard = any(_has(part, r'wszystk|nadpis|kasuj|usuw|utra[ct]|\btrac|przepad|skasow|nieodwrac|odrzuc|czysc|\bgin') and not _has(part, r'tylko indeks|bez zmian') for part in parts['hard'])
    if not any(parts.values()):  # te same trzy miejsca można też cofać osobnymi poleceniami
        soft, mixed, hard = (_has(body, pattern) for pattern in (r'git (?:revert|reset)', r'restore --staged|reset head', r'git (?:restore|checkout) (?!--staged)'))
    return _score(trzy_miejsca=areas, soft=soft, mixed=mixed, hard=hard)


def lost_commits(text, _ref=''):
    body = _concepts(text)
    return _score(
        reflog=_has(body, r'reflog|log -g\b'),
        dalsze_miejsca=_has(body, r'\bfsck|lost-found|dangling|wiszac|nieosiagaln|orig_head|zdaln\w* (?:galez|repoz)|\bklon'),
        ocena=_has(body, r'\bgc\b|prune|posprzat|wygas|garbage|\b(?:14|30|60|90)\b[^.;\n]{0,8}dni|dw(?:a|och) tygod|cat-file|git show') and not _asserts(
            body, r'nigdy nie sa usuwane|przywroci usuniete|znikaja natychmiast'))


def descriptor_limit(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'(?:przy|w chwili|w momencie|podczas|od) (?:\w+ )?(?:start|uruchom)|dziedzicz|wystartowal|uruchomion\w* (?:wczesniej|przed)|(?:dzialajac|uruchomion|istniejac)\w* (?:juz )?(?:proces|serwer|uslug)|'
                     r'nowych (?:sesji|proces|logow)|systemd[^.;\n]{0,60}(?:nie|ignor|wlasn)|limits\.conf[^.;\n]{0,80}(?:\bpam|sesj|logow|nie )|\btward|\bhard|\bmiekk|\bsoft|fs\.file-max|nr_open')
    repair = _has(body, r'restart|uruchom\w* (?:\w+ )?ponown|ponown\w* uruchom|zrestart|prlimit') and _has(body, r'limitnofile|ulimit|limits\.conf|prlimit|\blimit')
    repair &= not _asserts(body, r'wystarczy poczekac')
    return _score(dlaczego=why, co_zrobic=repair)


def _forced_push(text, _ref=''):
    body = _concepts(text)
    new = r'\bsha\b|skrot|\bhasz|\bhash|identyfikator'
    happened = _has(body, rf'now\w* (?:\w+ )?(?:commit|{new})|(?:inn|zmien)\w*[^.;\n]{{0,25}}(?:{new})|(?:{new})\w*[^.;\n]{{0,25}}(?:zmien|\binn|\bnow)|przepis') and _has(body, r'nadpis|zastap|zastep|podmien|usunal|usunel|(?:ustawi|przestaw)\w*[^.;\n]{0,30}(?:zdaln|galaz)')
    plain = _together(body, r'\bforce(?!-)\b|(?<=\s)-f\b', r'zawsze|bezwarunk|\bbez\b[^.;\n]{0,15}(?:kontrol|sprawdz|pyta|wzgled)|nadpis|niezaleznie|slepo|nie sprawdz') and not _asserts(
        body, r'force`? jest bezpieczn|dzialaja identycznie')
    lease = _together(body, r'\blease', r'sprawdz|tylko (?:jesli|gdy|wtedy)|odmaw|odmow|oczekiw|odrzuc|nie zmieni|przerw|chroni') and not _asserts(body, r'lease`? nadpisuje ja bez|dzialaja identycznie')
    return _score(co_sie_stalo=happened, force=plain, force_with_lease=lease)


def without_shebang(previous):
    """Piaskownica odrzuca `/bin/bash` jako ścieżkę absolutną, a pierwszy wiersz skryptu jest tu tylko komentarzem."""
    def evaluate(text, reference=''):
        return previous(re.sub(r'(?m)^[ \t]*#![^\n]*\n', '', text or ''), reference)

    evaluate.requires_exec = previous.requires_exec
    return evaluate


def unchanged(previous):
    """Dotychczasowa ocena bez zmian; `attach` dodaje tylko odrzucenie przepisanego polecenia."""
    return previous


def numbered_blocks(previous):
    """Punkty 1 i 2 mogą być w osobnych blokach; poza taką numeracją nadal działa tylko pierwszy blok."""
    def evaluate(text, reference=''):
        blocks = list(re.finditer(r'```(?:bash|sh|shell)[ \t]*\n(.*?)```', text or '', re.S))[:2]
        if len(blocks) == 2:
            leads = text[:blocks[0].start()], text[blocks[0].end():blocks[1].start()]
            if all(re.search(rf'(?:^|\n)[\s*_#(]*{number}[.)][^\n]*\n\s*$', lead) for number, lead in enumerate(leads, 1)):
                script = blocks[0][1] + blocks[1][1]
                text = f'{leads[0]}```bash\n{script}```{text[blocks[1].end():]}'
        return previous(text, reference)

    evaluate.requires_exec = previous.requires_exec
    return evaluate


def index_lock(text, _ref=''):
    body = _concepts(text)
    check = _has(body, r'\bps\b|pgrep|\bproces|tasklist|\blsof|\bfuser|menedzer') and not _asserts(body, r'bez sprawdzania')
    remove = check and _has(body, r'\.lock\b|plik\w* (?:\w+ )?blokady|\bblokad') and _has(body, r'\brm\b|\busun|\bskasuj|\bdel\b|remove-item|usuwa') and _has(
        body, r'\bjesli|\bjezeli|dopiero|\bgdy|upewni|pewnos|\btylko|najpierw|zanim|nie (?:zyje|dziala|istnieje)')
    return _score(czy_cos_dziala=check, usuniecie_po_sprawdzeniu=remove)


# ── Struktury ────────────────────────────────────────────────────────────────

def table_resize(text, _ref=''):
    body = _concepts(text)
    cause = _adjacent(body, r'indeks|pozycj|miejsc|kubel|kubl|modulo|\bmod\b|%|adres|szuflad|przegrod|\bnumer|\breszt', r'rozmiar|pojemnos|powieksz|resize|rozszerz|przebudow|rozbudow|dlugosc\w* tablic|podwoj|capacity',
                      r'\bstar|dawn|poprzedn|nie (?:przelicz|przenies|przehasz)|zostaj|zostaw|skopiow|przepisan|jeden do jed|zmieni|te same')
    repair = _has(body, r'\brehash|przelicz|na nowo|od nowa|od zera|przehasz|ponown\w* (?:\w+ )?(?:wstaw|hasz|hash|policz|oblicz|umies|rozmie)|(?:wstaw|przenie)\w*[^.;\n]{0,50}\bnow|\bnow\w* (?:indeks|pozycj|miejsc|kubel|szuflad|przegrod|numer|adres)')
    repair &= not _asserts(body, r'nigdy nie powieksz|posortowac dane|zwiekszyc pamiec procesu')
    return _score(stare_pozycje=cause, ponowne_wstawienie=repair)


def service_contract(text, _ref=''):
    body = _concepts(text)
    contract = _has(body, r'kontrakt|\bumow|publiczn\w* (?:interfejs|api)|interfejs\w* publiczn') and _has(body, r'wersj|zgodnos|\blami|kompatybil|niezgodn|breaking|wstecz')
    contract &= not _asserts(body, r'to tylko dokumentacja|sie nie przejmowac')
    isolate = _has(body, r'adapter|fasad|\bwarstw|wrapper|opakow|(?:wlasn|nasz)\w* (?:\w+ )?(?:interfejs|model|typ|klas|dto)|mapowa|\bmapuj|izol|anti-corruption|odseparow|oddziel|posrednic|tlumacz|domenow|osobn\w* (?:modul|projek|bibliot)|\bgateway|przypnij|przypiet|przypiac|etapami')
    isolate &= not _asserts(body, r'recznie zmienic nazwy|w calym projekcie zamienic')
    return _score(kontrakt_wersjonowany=contract, izolacja_kodu=isolate)


def cache_headers(text, _ref=''):
    body = _concepts(text)
    fresh = _has(body, r'cache-control') and _has(body, r'max-age|\bexpires')
    validate = _has(body, r'\be-?tag|last-modified') and _has(body, r'\b304\b|if-none-match|if-modified|warunk|walid|sprawdz')
    stale = _adjacent(body, r'nieaktual|(?:po|mimo) zmian|\bstar[aey]|przestarz|\bstale|aktualn', r'max-age|\be-?tag|no-cache|\bvary|\bttl|\bcdn|uniewazn|immutable|walid|wygas|\bexpires|\bdlug|s-maxage')
    stale &= not _asserts(body, r'beda zawsze aktualne|to wina przegladarki')
    return _score(swiezosc=fresh, walidacja=validate, blad=stale)


def _small_requests(text, _ref=''):
    body = _concepts(text)
    mechanisms = _count(body, r'keep-?alive|persistent|(?:utrzym|trzym|ponown|wielokrot)\w*[^.;\n]{0,30}polacz|polacz\w*[^.;\n]{0,30}(?:utrzym|ponown)|pul\w* polacz|connection pool', r'http/?2|multipleks', r'hpack|qpack|kompres',
                        r'\bbatch|\bpaczk|grupow|\bbulk|(?:lacz|scal)\w*[^.;\n]{0,25}(?:zadan|operac)', r'http/?3|\bquic', r'\bgrpc|protobuf|binarn|websocket|strumieniow', r'0-rtt|wznawiani|resumption|tcp_nodelay|nagle') >= 2
    care = _count(body, r'head-of-line|blokow|wstrzym|zgubion|utrat\w* pakiet', r'\blimit|timeout|bezczynn', r'idempot|ponawian|ponowien|backoff', r'opoznieni|(?:duz|wielk)\w* paczk|rozmiar\w* paczk',
                  r'czesciow|wynik\w* kazd|pojedyncz\w* bled', r'wyciek|wyczerp|\bzasob|\bpamiec|deskryptor|przeciaz', r'bezpiecz|\btls') >= 2
    care &= not _asserts(body, r'nie ma czego pilnowac|niczego nie trzeba pilnowac')
    score, detail = _score(dwa_mechanizmy=mechanisms, na_co_uwazac=care)
    # Multipleksowanie nie usuwa blokowania na poziomie TCP; bez tego zastrzeżenia teza jest błędna.
    wrong = _has(body, r'nie blokuja|nie blokuje innych|bez kolejkowania|eliminuje blokowanie|usuwa head-of-line|koniec z head-of-line') and not _has(body, r'pakiet|poziom\w* tcp|warstw\w* tcp')
    return (min(score, 0.5) if wrong else score), f'{detail}, bledna_teza_hol={wrong}'


def problem_document(text, _ref=''):
    body = _concepts(text)
    shape = _count(body, r'\btype\b', r'\btitle\b', r'\bstatus\b', r'\bdetails?\b', r'\binstance\b', r'\bmessage\b|\bkomunikat', r'\bcode\b|\bkod\w* bled') >= 3
    fields = _has(body, r'\berrors?\b|invalid.?params|violations|\btablic|\blist') and _has(body, r'pointer|\bfield|\bpol[aeu]\b|nazw\w* pol|\bpath\b|"name"') and not _asserts(body, r'pola nie podajemy')
    codes = len(set(re.findall(r'(?<![\d.])4\d\d(?![\d.])', body))) >= 2
    return _score(staly_ksztalt=shape, bledy_pol=fields, dobor_kodow=codes)


def header_fan_out(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'powtarza|powtorz|powiel|zwielokrot|rozmnaz|\bmnoz|tyle razy|fan-?out|wielokrot|(?:kilka|trzy|kazdej) (?:razy|(?:jego )?pozycj)|\bdubl|duplik') and _has(body, r'pozycj')
    detect = _has(body, r'count\s*\(\s*distinct|porown\w*[^.;\n]{0,100}(?:\bsum|liczb|count|wart)|sum\s*\(\s*(?:\w\.)?kwota_dok\w*\s*\)[^.;\n]{0,40}from|having count|(?:\bsum|liczb)\w*[^.;\n]{0,60}(?:rozni|wieksz|wielokrotn)')
    detect &= not _asserts(body, r'nie da sie tego wykryc')
    right = _has(body, r'(?:\bsum\w*|agreg\w*)[^.;\n]{0,50}pozycj|kwot\w* pozycj|wartosc\w* pozycj|osobn|najpierw|przed (?:zlacz|laczen|dolacz|join)|row_number|pod-?zapytan|\bcte\b|with \w+ as|jeden raz|raz na dokument')
    right &= not _asserts(body, r'zawsze (?:dodawac|uzywac) `?sum\s*\(\s*distinct')
    return _score(mechanizm=why, wykrycie=detect, poprawny_raport=right)


def status_and_details(text, _ref=''):
    body = _concepts(text)
    content = _has(body, r'kod\w* (?:\w+ )?(?:status|bled|grpc)|\bstatus|kanoniczn') and _has(body, r'message|komunikat|\bopis|details|szczegol|errorinfo|\btekst|metadan')
    split = _has(body, r'unavailable|niedostepn|przejsciow|deadline_exceeded') and _has(body, r'invalid_argument|not_found|\btrwal|failed_precondition|permission|unauthenticated|already_exists|nieprawidlow\w* argument') and _has(
        body, r'ponow|ponaw|\bretry|powtorz|powtarz')
    split &= not _asserts(body, r'kazdy blad tak samo|zawsze kod internal|zawsze zwracac ok|w nieskonczonosc')
    return _score(kod_i_szczegoly=content, trwale_a_przejsciowe=split)


def owner_policy(previous):
    """Dopisuje do dotychczasowej kontroli składni równoważne formy tej samej polityki."""
    owner = r'\(\s*(?:"?wlasciciel"?\s*=\s*current_user|current_user\s*=\s*"?wlasciciel"?)\s*\)'

    def evaluate(text, reference=''):
        answer = re.sub(r'(?i)\bsession_user\b', 'current_user', text or '')
        answer = re.sub(r'(?i)\bcurrent_user\s*::\s*(?:text|name)\b|\(\s*select\s+current_user\s*\)', 'current_user', answer)
        answer = re.sub(rf'(?i)({owner})\s*WITH\s+CHECK\s*{owner}', r'\1', answer)
        body = _text(answer)
        denied = _has(body, r'(?:zadn\w* polityk|polityk\w*)[^.\n]{0,70}(?:nikt|nie (?:widz|zobacz|zwroc)|zero wierszy|zadnych? wiersz|pust\w* wynik|odmow|zablok)|'
                            r'(?:nikt|nie (?:widz|zobacz)\w*|zero wierszy|zadnych? wiersz|odmow|zablok)[^.\n]{0,70}(?:bez|dopoki|poki)[^.\n]{0,25}polityk|deny by default|default-deny')
        if denied and not _asserts(body, r'(?:kazdy|wszyscy)[^.\n]{0,20}widz\w* wszystk|widoczne (?:sa )?wszystkie'):
            answer += '\n-- Bez polityki nikt nie widzi wierszy.'
        return previous(answer, reference)
    return evaluate


def bridge_table(text, _ref=''):
    body = _concepts(text)
    bridge = _has(body, r'\bmost|bridge|posrednicz|asocjac|tabel\w* lacz')
    history = bridge and _has(body, r'\bod\b[^.;\n]{0,20}\bdo\b|data_od|valid|obowiazyw|waznos|\bokres|histori|dat\w* (?:pocz|rozp|start)') and not _asserts(body, r'historia nie jest potrzebna')
    allocation = _has(body, r'\bwag[aiey]|\bwag\b|\bweight|\bprocent|alokac|wspolczynnik|\budzial|1/n|distinct|pomi\w*[^.;\n]{0,20}most|glown\w* opiekun|nie (?:wolno|mozna|nalezy) (?:\w+ )?(?:sumow|dodaw)|nieaddyt|tylko raz')
    allocation &= not _asserts(body, r'bez zadnych dodatkowych')
    return _score(most=bridge, historia=history, bez_dublowania=allocation)


def long_lived_channel(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'polacz|\bkanal|connection') and _has(body, r'\bjedn|\bdlug|trwal|utrzym|multipleks|http/?2') and _has(
        body, r'warstw\w* (?:4|transport|czwart)|\bl4\b|\btcp\b|tylko (?:przy )?(?:otwar|polacz|nawiaz)|polaczeni\w*,? a nie|rozdziela (?:\w+ )?polacz|balansowane sa polacz|nie widzi|na poziomie polacz|raz wybran')
    change = _has(body, r'\bl7\b|warstw\w* (?:7|aplik|siodm)|poziom\w* (?:aplik|zadan|wywol|l7)|envoy|linkerd|istio|service mesh|round.?robin|po stronie klienta|client-side|headless|max_connection_age|\bxds\b|(?:wiele|kilka|pul\w*) (?:\w+ )?(?:polacz|kanal)')
    change &= not _asserts(body, r'zwiekszyc procesor|algorytm balansera tcp')
    return _score(jedno_polaczenie=why, rozdzielanie_wywolan=change)


def dead_rows(text, _ref=''):
    body = _concepts(text)
    dead = _has(body, r'martw|dead tuple|\bbloat|\bmvcc|fizycznie (?:\w+ )?(?:zosta|pozosta|istniej)|oznacz\w*[^.;\n]{0,40}(?:usuniet|niewidoczn|wolne)')
    auto = _has(body, r'autovacuum|\bvacuum') and _has(body, r'ponown\w* (?:uzy|wykorzyst|zapis|wstaw)|odzysk|czysc|sprzat|nie (?:nadaz|zmniejsz|zwrac|oddaj|kurczy)|statystyk|zwalnia')
    auto &= not _asserts(body, r'usuwa rekordy starsze')
    repair = _has(body, r'vacuum\s*\(?\s*full|pg_repack|pg_squeeze|\bcluster\b') and not _asserts(body, r'nic nie trzeba robic|wylaczyc na stale')
    return _score(martwe_wiersze=dead, rola_autovacuum=auto, naprawa=repair)


def late_fact(text, _ref=''):
    body = _concepts(text)
    effect = _together(body, r'agreg|kostk|\bsum|raport|podsumow', r'nieaktual|zanizon|niepeln|nie (?:zawiera|uwzgled|zmieni|obejm|widzi|pokaz)|bez (?:tego|niego|nowego)|\bmniej niz|\brozni|\brozne|rozjazd|niezgodn|przestaj|\bstar[aey]|\bbledn|przelicz|odswiez')
    effect &= not _asserts(body, r'nic sie nie dzieje|sama sie poprawi')
    design = _count(body, r'przelicz|ponown\w* (?:\w+ )?(?:przetw|odswiez|zalad|licz)|reprocess|przetworz\w* ponown', r'dat\w* (?:\w+ )?zdarzen|event ?time|wlasciw\w* (?:okres|dn|dat|partycj)|okres\w* zdarz|dat\w* zalad|dat\w* biznes',
                    r'korekt|\bflag|oznacz|wstepn|adnotac|\bstatus|komunikat|informacj', r'\bokn|watermark|idempot|partycj') >= 2
    design &= not _asserts(body, r'zapisac z dzisiejsza data|odrzucac bez sladu|nikomu o tym nie mowic')
    return _score(skutek=effect, projekt=design)


# ── Zestaw ───────────────────────────────────────────────────────────────────

many_to_many = reject_specific_claim(_many_to_many, [
    'wiersze sa mnozone', r'mnozeni\w+ wierszy', 'join mnozy', 'zlaczenie mnozy', 'fizyczne wiersze sie mnoza'])
date_table = reject_specific_claim(_date_table, ['zawsze wymaga oznaczenia', 'zawsze trzeba oznaczyc', 'wiersze mnozone', 'mnozenie wierszy'])
filter_context = reject_specific_claim(_filter_context, [
    'zawsze naklada', 'zawsze doklada', 'zawsze sie naklada', 'nigdy nie nadpisuje', 'nigdy nie zastepuje'])
calculated_column = reject_specific_claim(_calculated_column, [
    'related wymaga', 'related potrzebuje kierunku', 'related dziala tylko w kierunku', 'tylko w kierunku zgodnym z relacja'])
row_security = reject_specific_claim(_row_security, [
    'kazda tabela musi miec', 'wszystkie tabele musza', 'reguly musza pokrywac wszystkie', 'mapowanie jest obowiazkowe'])
forced_push = reject_specific_claim(_forced_push, [r'(?<!nie )\btraci je przy kolejnym pobraniu'])
swallowed_update = shard08_contradictions.wrap(_swallowed_update, [
    *shard08_contradictions.PATTERNS['prog-h-lock-po-await'], r'await`?\s+(?:automatycznie\s+)?zwalnia\s+(?:kazda\s+)?blokad'])
region_failover = main_runtime_end_review.guard(_region_failover, 'managed_disk')

NATIVE_CHECKS = {
    'c-hello-args': (_native(needs=((r'\bprintf\s*\(', 'printf'),), exact=True), 'c:two-exact-lines-with-printf-v1'),
}

RUBRICS = {
    'olap-u-semi-additive': (semi_additive, 'olap:stock-sum-name-last-day-and-difference-v1'),
    'olap-v-grupowanie-po-null': (null_dimension, 'olap:one-null-group-and-source-of-difference-v1'),
    'olap-u-kostka-przyrostowa': (incremental_cube, 'olap:partitions-late-data-and-second-risk-v1'),
    'pbi-h-odswiezanie-danych': (stale_report, 'powerbi:refresh-history-credentials-gateway-v1'),
    'pbi-u-model-pod-rozwoj': (model_upkeep, 'powerbi:measure-register-change-control-cleanup-v1'),
    'pbi-v-relacja-wiele-do-wielu': (many_to_many, 'powerbi:overlapping-totals-and-bridge-model-v1'),
    'pbi-h-tabela-kalendarza': (date_table, 'powerbi:continuous-related-date-table-v1'),
    'pbi-u-model-dla-wielu-odbiorcow': (shared_model, 'powerbi:shared-model-and-difficulties-v1'),
    'pbi-v-kontekst-filtru': (filter_context, 'powerbi:filter-context-and-explicit-control-v1'),
    'pbi-h-kolumna-obliczana': (calculated_column, 'powerbi:row-context-and-related-v1'),
    'pbi-v-bezpieczenstwo-wierszy': (row_security, 'powerbi:rls-identity-and-gaps-v1'),
    'gcp-u-sa-impersonacja': (impersonation_chain, 'gcp:token-creator-and-target-roles-v1'),
    'azure-h-replikacja-a-odczyt-po-przelaczeniu': (region_failover, 'azure:regional-disk-async-grs-and-recovery-v1'),
    'alg-v-planowanie-przerwania': (earliest_finish, 'algorithms:earliest-finish-and-two-counterexamples-v1'),
    'debug-u-blad-niedeterministyczny': (rare_failure, 'debug:recorded-context-hypotheses-and-provocation-v1'),
    'alg-binary-search-porownania': (last_comparison_count, 'algorithms:last-labelled-comparison-count-v1'),
    'debug-v-blokada-zakleszczenie': (short_stall, 'debug:two-stall-causes-and-two-checks-v1'),
    'alg-v-lcs-pamiec': (lcs_two_rows, 'algorithms:lcs-two-rows-and-lost-path-v1'),
    'debug-v-stan-wspoldzielony': (mutated_argument, 'debug:aliased-argument-search-and-prevention-v1'),
    'alg-h-tablica-mieszajaca-pamiec': (hash_table_overhead, 'algorithms:hash-table-overhead-and-reduction-v1'),
    'alg-h-pamiec-quicksort': (quicksort_stack, 'algorithms:linear-depth-and-smaller-part-recursion-v1'),
    'alg-h-sortowanie-stabilne': (stable_sort, 'algorithms:stability-and-stable-algorithm-v1'),
    'py-v-obiekt-mutowalny-w-kluczu': (mutated_key, 'python:changed-hash-and-two-strategies-v1'),
    'algorytmika-h-zla-funkcja-hashujaca': (length_hash, 'algorithms:length-hash-clustering-and-mean-103-v1'),
    'kod-v-kolejka-i-ponowienia': (redelivered_message, 'code:at-least-once-and-idempotent-consumer-v1'),
    'linux-find': (find_and_delete, 'linux:find-tests-before-safe-delete-v1'),
    'git-v-trzy-drzewa': (reset_modes, 'git:three-areas-and-reset-effects-v1'),
    'prog-h-lock-po-await': (swallowed_update, 'programming:lock-scope-and-single-lock-rule-v1'),
    'linux-glob-ryzyko': (empty_variable_glob, 'linux:empty-variable-and-guarded-command-v1'),
    'gh-znajdz-konfiguracje': (numbered_blocks, 'github:contents-toml-numbered-blocks-v1'),
    'gh-znajdz-mechanizm-retry': (unchanged, 'github:retry-location-and-attempts-prompt-excluded-v1'),
    'git-u-odzyskiwanie-usunietych': (lost_commits, 'git:reflog-other-places-and-expiry-v1'),
    'linux-u-ulimit-proces': (descriptor_limit, 'linux:limit-fixed-at-start-and-restart-v1'),
    'git-u-rebase-push-force': (forced_push, 'git:rewritten-history-force-and-lease-v1'),
    'linux-bash-real-sum': (without_shebang, 'linux:csv-sum-shebang-ignored-v1'),
    'git-h-blokada-indeksu': (index_lock, 'git:process-check-before-lock-removal-v1'),
    'ds-h-hash-przebudowa': (table_resize, 'structures:stale-positions-and-rehash-v1'),
    'soap-h-wersja-kontraktu': (service_contract, 'soap:versioned-contract-and-isolated-client-v1'),
    'rest-h-cache-control': (cache_headers, 'rest:freshness-validation-and-stale-mistake-v1'),
    'rest-u-narzut-transportu': (_small_requests, 'rest:two-mechanisms-and-two-cautions-v1'),
    'rest-v-problem-details': (problem_document, 'rest:uniform-shape-field-errors-and-codes-v1'),
    'hurtownia-u-ziarno-faktu': (header_fan_out, 'warehouse:header-fan-out-detection-and-report-v1'),
    'grpc-h-blad-bez-tresci': (status_and_details, 'grpc:status-details-and-retry-split-v1'),
    'pg-rls-statycznie': (owner_policy, 'postgres:rls-equivalent-owner-policy-forms-v1'),
    'hurtownia-h-mostek-tabela': (bridge_table, 'warehouse:bridge-history-and-allocation-v1'),
    'grpc-v-rownowazenie-polaczen': (long_lived_channel, 'grpc:long-lived-channel-and-per-call-balancing-v1'),
    'pg-v-autovacuum-blokada': (dead_rows, 'postgres:dead-rows-autovacuum-and-rewrite-v1'),
    'hurtownia-v-late-arriving': (late_fact, 'warehouse:stale-aggregate-and-reprocessing-v1'),
}
# Rubryki, które opakowują dotychczasowy grader zamiast go zastąpić.
_WRAPPERS = {'alg-binary-search-porownania', 'gh-znajdz-konfiguracje', 'gh-znajdz-mechanizm-retry', 'linux-bash-real-sum', 'pg-rls-statycznie'}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0](task.evaluator) if task.key in _WRAPPERS else details[0]
            previous, task.evaluator = task.evaluator, _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
            if hasattr(previous, 'pairs'):  # audyt odpowiedzi usuwa po nich pojedyncze pojęcia
                task.evaluator.pairs = previous.pairs
