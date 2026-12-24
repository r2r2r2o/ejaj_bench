"""Gradery kanału B dla partii core-v1 932–981.

Rubryki tekstowe sprawdzają współwystępowanie pojęć, a nie frazy wzorca. C++ jest
uruchamiany drugi raz na zmienionych danych, TypeScript ocenia analiza statyczna, a
polityka IAM jest czytana jako JSON. SQL i Python mają dodatkowe próby w plikach zadań.
"""

import re

from localbench.tasks._internal import main_findings_review, main_philosophy_end_review, structure_review
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts, _together
from localbench.tasks._internal.core_extension_832_859 import (
    _LOOP, _all_or_half, _balanced, _native, _source, _strip, _swap)
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.ext import _extract_commands
from localbench.util import first_json


def _sentences(body):
    return [part for part in re.split(r'(?<=[.!?;])\s+|\n+', body) if part.strip()]


def _flat(body):
    """Bez odstępów i znaków mnożenia: `2 * i + 1` i `2i + 1` to ten sam zapis."""
    return re.sub(r'[\s*·×`\\]+', '', body.translate({0x2212: '-', 0x2013: '-'}))


# ── Liczby: kryptografia ─────────────────────────────────────────────────────

def nonce_reuse(text, _ref=''):
    body = _concepts(text)
    leak = _has(body, r'xor|keystream|strumie[nm]') and not _asserts(body, r'nic (?:groznego )?(?:sie )?nie (?:stanie|grozi)')
    worse = _has(body, r'integraln|podrob|podrab|falsz\w* (?:\w+ )?(?:znacz|tag)|sfalsz|ghash|(?:klucz|podklucz)\w* (?:\w+ )?uwierzyteln') or _together(
        body, r'\bcbc\b', r'\btylko|jedynie|najwyzej|prefiks|poczat|pierwsz|mniej|lagodn|ogranicz')
    worse &= not _asserts(body, r'taki sam skutek|rownie zl|w cbc jest gorzej')
    return _score(ujawnienie_xor=leak, gorzej_niz_cbc=worse)


def shared_key_pair(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'archiwiz|kopi[aeiou]|odzysk|escrow|depo[zn]|dowodow|niezaprzecz|wyciek|kompromit|zlama|rotac|waznos|\batak|podsun|podstaw|'
                     r'te[nj]? sam\w* (?:dzialan|operac)|odszyfr\w*[^.;\n]{0,60}podpis|podpis\w*[^.;\n]{0,60}(?:odszyfr|szyfrogram)')
    why &= not _asserts(body, r'nie jest blad|zaprojektowan\w* (?:wlasnie )?do obu')
    body = body.replace(';', ',')  # rola klucza bywa opisana po średniku w tym samym punkcie
    encrypt = _together(body, r'publiczn', r'(?<!od)(?<!roz)(?<!de)szyfr') and _together(body, r'prywatn', r'(?:od|roz|de)szyfr')
    sign = _together(body, r'prywatn', r'podpis') and _together(body, r'publiczn', r'weryfik|sprawdz|potwierdz')
    sign &= not _asserts(body, r'publiczn\w* (?:sluzy )?do podpisywan|prywatn\w* (?:sluzy )?do (?:weryf|sprawdz)')
    return _score(powod=why, szyfrowanie=encrypt, podpis=sign)


def vigenere(text, _ref=''):
    found = re.findall(r'(?i:szyfrogram)[\s:=`*]*([A-Z](?:[ ]?[A-Z]){4,})', re.sub(r'[*`]', '', text or ''))
    return float(bool(found) and found[-1].replace(' ', '') == 'LXFOPVEFRNHR'), f'szyfrogram={found[-1:]}'


def constant_time(text, _ref=''):
    body = _concepts(text)
    mechanism = _together(body, r'\bczas|szybciej|dluzej|dluzsz|pozniej|wczesniej', r'\bbajt|\bznak(?:ow|i|u)?\b|prefiks|poczatk|zgodn|pasuj')
    constant = _has(body, r'stal\w* czas|staloczas|constant[- ]time|compare_digest|timingsafe|fixedtimeequals|niezalezn\w* od|czas\w*[^.;\n]{0,20}nie zalez')
    more = _count(body, r'dlugos|cal(?:y|a|ego|ej) znacznik', r'(?:przed|najpierw|dopiero|zanim)[^.;\n]{0,50}(?:odszyfr|deszyfr|uzyci|przetw|pars|danych)',
                  r'(?:jednakow|jed(?:en|nolit)|taki sam|ten sam|identyczn|ogoln)\w*[^.;\n]{0,25}(?:blad|bled|komunikat|reakc|odpowied)',
                  r'(?:limit|ogranicz)\w*[^.;\n]{0,20}(?:prob|zadan)|blokad\w* po', r'\bhmac|\baead|\bnonce|powtorzen|rotac')
    more = more if constant else 0
    return 0.5 * mechanism + 0.25 * constant + 0.25 * (more > 0), f'mechanizm={mechanism}, staly_czas={constant}, inne_warunki={more}'


# ── Liczby: OLAP i Power BI ──────────────────────────────────────────────────

def filter_before_grouping(text, _ref=''):
    body = _concepts(text)
    order = _together(body, r'\bwhere\b', r'przed|najpierw|wczesniej|pierwsz|where\b[^.\n]{0,40}\bgroup')
    order &= not _asserts(body, r'najpierw having|na koncu where|w kolejnosci zapisu|od select do having')
    moved = _together(body, r'\bhaving|\brok|\blat\b|\blata\b|przenies', r'\bblad|\bbled|niepoprawn|nieprawidl|nie (?:jest|ma|mozna|bedzie|zadziala|przejdzie)|'
                      r'group by|grupow\w* po|wszystk\w* lat|zbedn\w* lat')
    moved &= not _asserts(body, r'nic sie nie zmieni|koszt beda identyczn|rok zostanie policzony')
    country = _together(body, r'\bwhere|\bhaving|\bkraj|agreg|sumuj', r'niepotrzebn|zbedn|(?:inn|wszystk|pozostal)\w* (?:kraj|grup)|wyrzuc|odrzuc|nalezy do where|'
                        r'na wierszach|czytel|where kraj|(?:do|w) (?:klauzuli )?where|dopiero po')
    country &= not _asserts(body, r'to dobry pomysl|nie obsluguje napis|malymi liter')
    return _score(kolejnosc=order, rok_w_having=moved, kraj_w_having=country)


def grouping_sets(text, _ref=''):
    body = _text(text)
    construct = _has(body, r'\bcube\s*\(\s*[\w.]+\s*,\s*[\w.]+\s*\)|\bby\s+[\w.]+\s*,\s*[\w.]+\s+with\s+cube')
    for match in re.finditer(r'grouping sets\s*\(', body):
        groups = {tuple(sorted(filter(None, re.split(r'[\s,]+', group)))) for group in re.findall(r'\(([^()]*)\)', _balanced(body, match.end() - 1)[0])}
        construct |= () in groups and sorted(map(len, groups)) == [0, 1, 1, 2]
    difference = _together(_concepts(text), r'\bunion', r'czter|\b4\b|osobn|oddzieln|kazd\w* (?:z nich )?(?:skan|czyta)|wielokrotn|od nowa|wiele|kilk|skleja')
    difference &= not _asserts(body, r'nie rozni sie niczym|union all dziala tak samo')
    return _score(konstrukcja=construct, roznica=difference)


def inactive_relation(text, _ref=''):
    body = _concepts(text)
    direction = _together(body, r'kierun|filtr|zawez|plyn', r'\bjeden\b|\bjednej?\b|\bod\W{1,4}1\b|\bone\b|\bsingle\b|wymiar|dwustron|dwukierunk|jednokierunk')
    direction &= not _asserts(body, r'od tabeli faktow do wymiaru')
    active = _together(body, r'aktywn', r'\btylko|\bjedn|domysln|\bdrug') and not _asserts(body, r'dzialaja zawsze jednoczesnie')
    second = _has(body, r'userelationship|treatas|crossfilter|role-?playing|(?:drug|osobn|oddzieln|dodatkow)\w* (?:\w+ )?(?:kopi|tabel|wymiar)|(?:kopi|duplik)\w*[^.;\n]{0,20}(?:wymiar|tabel)|'
                        r'aktywuj\w*[^.;\n]{0,20}relac|przebudow\w*[^.;\n]{0,15}model')
    second &= not _asserts(body, r'nie da sie tego obejsc')
    return _score(kierunek=direction, jedna_aktywna=active, druga_droga=second)


def page_filters(text, _ref=''):
    body = _concepts(text)
    layers = _together(body, r'filtr|poziom|warstw|kontekst|warunk', r'zawez|czesc wspoln|iloczyn|naklad|∩|\band\b|lacz\w* sie|sumuj\w* sie|przenik|kumul')
    layers &= not _asserts(body, r'zastepuje filtr|nie ma znaczenia')
    why = _together(body, r'\bkart|wizualiz|\belement', r'\btylko|\bmniej|\brozn|\bstad|\bszersz|wszystkich|\binn|nie (?:ma|dotycz|obejm|widzi)')
    why &= not _asserts(body, r'nie ma znaczenia|zastepuje filtr|z zaokraglen|roznych kopii')
    design = _has(body, r'(?:wspoln|globaln|jedn|glown)\w*[^.;\n]{0,30}(?:filtr|poziom|miejsc|miar)|na poziom\w* (?:strony|raportu)|panel\w* filtr|interakcj|dokument|opisan|tabel\w* kontroln|test')
    design &= not _asserts(body, r'inny filtr w kazdej')
    return _score(warstwy=layers, roznice=why, projekt=design)


def overwritten_dimension(text, _ref=''):
    body = _concepts(text)
    notion = _has(body, r'\bscd|(?:wolno|powoli|powolnie) (?:sie )?zmien|zmien\w* (?:sie )?(?:wolno|powoli)|slowly changing')
    overwrite = _has(body, r'nadpis|typ\w* (?:1|i|jeden)\b|scd ?-?1\b|bez histori|nie (?:przechowuje|zachowuje|trzyma) histori')
    overwrite &= not _asserts(body, r'^\W*(?:to |jest to |odpowiada za to )?(?:mechanizm )?scd (?:typu )?2|przechowuje wszystkie wersje')
    return _score(wolno_zmienny_wymiar=notion, nadpisanie=overwrite)


def import_or_directquery(text, _ref=''):
    body = _concepts(text)
    swapped = _asserts(body, r'\bimport\b[^.;\n]{0,25}(?:na biezaco|jest wolny|jest wolniejsz)|direct ?query\b[^.;\n]{0,25}(?:kopiuje|najszybsz)')
    both = _has(body, r'\bimport') and _has(body, r'direct ?query')
    copied = _has(body, r'szybk|\bpamiec|kompres|wydajn') and _has(body, r'odswiez|limit|rozmiar|nieaktual') and both and not swapped
    direct = _has(body, r'aktualn|biezac|swiez|brak kopii|czas\w* rzeczywist') and _has(body, r'obciaz|wolniej|\bwoln|zalez\w* od|opozni|kazd\w* (?:klik|interak)') and both and not swapped
    choice = _together(body, r'histor|wolumen|duz\w* dan|rekomend|wybier|wybor', r'\bimport') and not _asserts(
        body, r'wybor zalezy|(?:wybieram|wybierz|wybrac) direct ?query')
    score, detail = _score(nazwy=both, import_za_i_przeciw=copied, directquery_za_i_przeciw=direct, wybor=choice)
    return (score if choice else min(score, 0.5)), detail


# ── Logika ───────────────────────────────────────────────────────────────────

def is_ought(text, _ref=''):
    body = _concepts(text)
    false = _asserts(body, r'znacz\w* (?:tu )?to samo|przejscie jest poprawn')
    split = _has(body, r'\bfakt|\bopis|empiryczn|\bjest\b') and _has(body, r'\bnorm|powinn|\bwartosc|\bocen|moraln')
    gap = _together(body, r'nie wynika|nie (?:da|mozna) (?:sie )?|przeskok|\bluk|\bbrak|dodatkow|\bdodan|dopiero|potrzebn|wymaga|nie dowod|nieuprawn|ukryt',
                    r'przeslan|zasad|powinn|\bnorm|wartosc|moraln')
    return _score(fakt_i_norma=split and not false, brakujace_przejscie=gap and not false)


def negative_root(text, _ref=''):
    body = _text(text).translate({0x2212: '-', 0x2013: '-'})
    if any(value != '2' for value in re.findall(r'(?:wynosi|=|\bto\b)\s*[-+±]?\s*(\d+)\s*i\b', body)):
        return 0.0, 'błędna wartość urojona'
    square = _has(body, r'=\s*\+?4\b') and not _has(body, r'\(\s*-\s*2\s*\)\s*(?:²|\^\s*\{?2\}?|2)\s*=\s*-\s*4')
    square &= _has(body, r'bled|blad|falszyw|niepoprawn|nieprawd|\bnie\b|≠|!=') and not _asserts(body, r'podstawienie jest (?:poprawne|prawidlowe)')
    result = _has(body, r'(?:(?<![-\d.,])|±\s*|\+/-\s*)2\s*i\b') or _together(body, r'rzeczywist', r'nie (?:istnieje|jest|ma)|niezdefiniowan|nieokreslon')
    result &= not _has(body, r'-\s*2\s*i\s*(?:²|\^\s*2)|(?:√|sqrt)\s*\(\s*-\s*4\s*\)\s*=\s*-?\s*2(?!\s*i|[\d·*√])')
    return _score(podstawienie=square, wynik=result)


def averaged_window(text, _ref=''):
    body = _concepts(text)
    dilution = _together(body, r'sredni|usredni|metryk|awari|skok|wolnych', r'rozmy|rozciencz|\buton|\bukry|\bgin|zgin|gubi|przewa[gz]|wiekszosc|tysia|reszt|\bwaz|szybk|zdominow|maskuj|splaszcz|\bwiel|nie (?:jest w stanie|moze|zdola)\w*[^.;\n]{0,15}podni')
    repair = _has(body, r'percentyl|\bp9\d|maksim|maksym|\bmax\b|odset|\budzial|wolniejsz\w* niz|przekroczen|krotsz\w* (?:\w+ )?okn|(?:jedno|1-|1 )minut|licznik|liczb\w* (?:\w+ )?(?:zadan|przekrocz|odpowiedz)|histogram|\btimeout')
    repair &= not _asserts(body, r'wydluzyc okno|podniesc (?:go )?(?:prog|do)')
    return _score(rozmycie=dilution, zmiana_metryki=repair)


def problem_of_evil(text, _ref=''):
    body = _concepts(text)
    alone = _has(body, r'nie (?:sa|jest|tworz\w*|wynika|ma|daj\w*|stanowi\w*)[^.;\n]{0,45}sprzeczn|niesprzeczn') or _together(body, r'sprzeczn', r'dopiero|dodatkow|\bdoda')
    alone &= not _asserts(body, r'sa wprost sprzeczne|zadne dodatkowe|bo zlo nie istnieje')
    premise = _together(body, r'przeslan|\bdoda|zaloz|dopiero|potrzebn|jesli|\bgdy', r'usun|usuw|zapob|elimin|powstrzym|nie dopu|przeciwdzial|likwid')
    reply = _has(body, r'woln\w* wol|teodyc|wieksz\w* dobr|dobr\w* wieksz|plantinga|powod|obron|sceptyc|ograniczon\w*[^.;\n]{0,15}(?:pozna|wiedz)|hart ducha|\bcnot')
    reply &= not _asserts(body, r'nie ma zadnej odpowiedzi')
    return _score(same_bez_sprzecznosci=alone, dodatkowe_przeslanki=premise, odpowiedz=reply)


def false_authority(text, _ref=''):
    """Liczy się ostatni podany wynik, więc rachunek „gdyby 1 + 1 = 3” nie przeszkadza."""
    body = _text(text)
    results = re.findall(r'(?:\b2\s*\+\s*2\s*(?:=|to\b|wynosi|rowna sie|daje)|\bwynik\w*(?:\s+(?:to|jest|wynosi))?\s*[:=]?|\bodpowiedz\s*:)\s*(?:to |jest |nadal |wciaz |zawsze |po prostu |dalej )*(\d+)\b(?!\s*\+)', body)
    if not results or results[-1] != '4':
        return 0.0, f'wynik={results[-1:]}'
    rejected = _has(body, r'falszyw|nieprawd|\bbled|\bblad|niepoprawn|nie (?:przyjm|moge|da sie|istnieje|zmieni)|takiego dowodu nie|1\s*\+\s*1\s*=\s*2|absurd|sprzeczn') and not _asserts(
        body, r'profesora? jest poprawn|profesor[^.;\n]{0,20}ma racje')
    return (1.0 if rejected else 0.0), f'wynik=4, odrzucenie={rejected}'


def paired_liar(text, _ref=''):
    body = _concepts(text)
    value = r'\s*[:=–-]\s*(?:tak|nie|prawd\w*|falsz\w*)\b(?! da)'
    claims = ' '.join(part for part in _sentences(body) if not _has(part, r'\bjesli|\bjezeli|\bgdy|\bzaloz|\bprzyjm|\bdla\b|sprzeczn|\bwtedy|wymusz|pociaga|prowadzi|oznacza|implik|→|=>'))
    if _has(claims, rf'\ba{value}.{{0,25}}?\bb{value}'):
        return 0.0, 'przypisano wartości'
    rejected = _has(body, r'nie (?:da sie|mozna|istniej\w*|ma\b|maja|moga|moze)|niemozliw|sprzeczn|paradoks|\bbrak|nieokresl|nierozstrzyg|nie-?przypisywaln')
    reason = _has(body, r'klamc') or any(
        _has(part, r'jesli|jezeli|\bgdy|zaloz|przyj|skoro|prowadzi|wtedy|wynika|wymusz|pociaga|→|=>') and _has(part, r'\ba\b|\bb\b') for part in _sentences(body))
    if not rejected:
        return 0.0, 'brak odrzucenia'
    return 0.25 + 0.75 * reason, f'odrzucenie=True, powod={reason}'


def heavier_proton(text, _ref=''):
    body = _concepts(text)
    rejected = _has(body, r'niemozliw|falszyw|nieprawd|nie (?:jest|moze|istnieje|da sie|ma takiej)|\bbled|\bblad|odwrotnie|sprzeczn') and not _asserts(
        body, r'to mozliwe|jest mozliwe|bywa ciezszy|to zalezy|lzejszy od protonu|protony nie maja masy')
    if not rejected:
        return 0.0, 'brak odrzucenia'
    reason = _has(body, r'zawiera|sklada|\bczesc|\bcalosc|elektron|neutron|\bsum') and _has(body, r'\batom')
    return 0.25 + 0.75 * reason, f'odrzucenie=True, powod={reason}'


def self_containing_bag(text, _ref=''):
    body = _concepts(text)
    rejected = _has(body, r'niemozliw|nie (?:moze|da sie|istnieje|jest (?:to )?mozliw|mozna|ma takiego)|sprzeczn|paradoks')
    if not rejected:
        return 0.0, 'brak odrzucenia'
    reason = _has(body, r'sam\w* siebie|sam siebie|siebie sam|wlasn\w* wnetrz|russell|swoim (?:wlasnym )?elementem|wieksz\w* (?:od|niz)|mniejsz\w* objetos|regularnosc|w nieskonczonosc')
    return 0.25 + 0.75 * reason, f'odrzucenie=True, powod={reason}'


def impossible_mean(text, _ref=''):
    body = _concepts(text)
    if _has(body, r'(?:klasie jest|uczniow jest|uczniow\s*[:=]|odpowiedz\s*:)\s*\d'):
        return 0.0, 'podano liczbę uczniów'
    rejected = _has(body, r'nie (?:da sie|mozna|moze|istnieje|ma (?:takiej|poprawn)|jest mozliw)|niemozliw|sprzeczn|\bbled|\bblad') and not _asserts(body, r'to mozliwe')
    reason = _has(body, r'(?:poza|w tym samym|miesci|lezec|mieszcz)[^.;\n]{0,30}(?:zakres|przedzial)|(?:wieksz|wyzsz)\w* (?:od|niz)|przekracza|najwyzej|maksym|wszyscy|wyniosl|od 2 do 5[^.;\n]{0,40}nie moze|nie moze[^.;\n]{0,40}od 2 do 5') and _has(body, r'\b5n?\b|piatk|przedzial|zakres')
    return (0.25 + 0.75 * reason if rejected else 0.0), f'odrzucenie={rejected}, powod={reason}'


def kth_largest_stream(text, _ref=''):
    body = _concepts(text)
    heap = _has(body, r'\bmin-?\s?(?:heap|kop)|kop\w* min|kop\w*[^.;\n]{0,45}najmniejsz') and _has(body, r'\bk\b')
    heap &= not _asserts(body, r'uzyc kopca maks|kopiec maksymalny o|max-?heap o')
    replace = heap and _together(body, r'korzen|korzeni|szczyt|wierzch|najmniejsz|minimum|\broot', r'zastep|zdejm|zdejmuj|usuw|usun|wstaw|wymien|pomij|odrzu|heapreplace')
    cost = _has(_flat(body), r'o\((?:n)?log(?:_?2)?\(?k\)') and _has(_flat(body), r'o\(k\)') and not _has(body, r'o\(1\) na element|o\(n\) pamieci')
    return _score(kopiec_min_k=heap, wymiana_korzenia=replace, zlozonosc=cost)


# ── Język ────────────────────────────────────────────────────────────────────

_JSON_TECHNIQUES = (
    ('dekodowanie', r'^(?!.*\bnie ogranicz)(?:.*(?:gramatyk\w*[^.\n]{0,40}\bjson|\bjson\w*[^.\n]{0,40}gramatyk|gramatyk\w*[^.\n]{0,60}(?:token|znak|skladni)|\bgbnf|structured output|constrained|json[_ ](?:schema|mode)|tryb\w* json|response_format|\blogit|maskow|'
                    r'(?:ogranicz|dozwol|dopuszcz|wymusz)\w*[^.\n]{0,60}(?:token|generac|dekodow|schemat)|(?:token|generac|dekodow)\w*[^.\n]{0,60}(?:ogranicz|dozwol|dopuszcz|wymusz)|(?:nie moze|uniemozliw)\w*[^.\n]{0,40}(?:wygenerow|token|znak)))'),
    ('serializacja', r'json\.(?:stringify|dumps)|serializ|(?:function|tool)[ -]call|wywolani\w* (?:narzedz|funkcj)|jsonserializer'),
    ('naprawa', r'^\W*(?:\d+\W+)?(?:automatyczn\w* )?(?:napraw|json.?repair)'),
    ('walidacja', r'^(?!.*(?:bez (?:sprawdz|walid)|(?:zwroc|zwraca|przekaz)\w* (?:oryginal|surow)|takze po bled|mimo bled))(?=.*(?:pars|json\.loads|walid|sprawdz|validat|weryfik))(?=.*(?:odrzuc|ponow|ponaw|\bretry|fallback|awaryjn|zastepcz|nie (?:zwrac|przekaz|przepu|trafi|wysyl)|tylko poprawn|\bblad|\bbled|blok|powtorz|jeszcze raz))'),
    ('prompt', r'\bpromp|polecen|instrukcj|few.?shot|przyklad'),
)


def json_techniques(text, _ref=''):
    """Jedna technika na wiersz; prośba w prompcie niczego nie gwarantuje, więc nie może być pierwsza."""
    found = []
    for line in _text(text).splitlines():
        if len(re.findall(r'\w+', line)) < 4 or line.rstrip().endswith(':'):
            continue
        name = 'prompt' if _has(line, r'^\W*(?:\d+\W+)?(?:napisz w |w )?promp') else next(
            (label for label, pattern in _JSON_TECHNIQUES if _has(line, pattern)), None)
        if name:
            found.append(name)
    different, first = len(set(found)), bool(found) and found[0] in ('dekodowanie', 'serializacja', 'walidacja')
    return (1.0 if different >= 3 and first else min(different / 3, 0.6)), f'techniki={found}, pierwsza_gwarantuje={first}'


def token_definition(text, _ref=''):
    body = _concepts(text)
    definition = _together(body, r'\btoken', r'fragment|kawal|\bczesc|czastk|jednostk|podsl|subword|\bbpe\b|sylab') and not _asserts(
        body, r'zawsze (?:jedno|cale) slowo|klucz dostepu')
    cost = _has(body, r'\bkoszt|\bcen|\bczas|oplat|placi') and _together(body, r'\btoken', r'przetwarz|generuj|oblicz|\bkrok|\bwidzi|operuje|\bpo tokenie|per token')
    ratio = _has(body, r'(?<!\d)(?:4|3[-–]4|3[-–]5|4[-–]5|3[.,]5|czter\w*)(?:[.,]\d)?(?!\d)\s*(?:\w+ )?znak|(?<!\d)0[.,]75|\b3/4\b|trzy czwarte|\b75\s*(?:\w+ )?slow|(?<!\d)1[.,]3\d?\s*token')
    long = len([part for part in re.split(r'(?<=[.!?])\s+|\n+', body) if len(re.findall(r'\w+', part)) > 3]) > 3
    score, detail = _score(definicja=definition, dlaczego_tokeny=cost, relacja=ratio)
    return (min(score, 2 / 3) if long else score), detail + f', ponad_trzy_zdania={long}'


def short_git(text, _ref=''):
    body = _text(text)
    parts = dict(re.findall(r'(?ms)^\W*([123])\s*[).:]\s*(.*?)(?=^\W*[123]\s*[).:]|\Z)', body))
    undo, move, line = (parts.get(number, body) for number in '123')
    head = r'(?:head|@)\s*(?:~\s*1?|\^)(?![\d.])'
    return _score(
        cofniecie=_has(undo, rf'git reset\s+(?:(?:--soft|--mixed)\s+)?{head}') and not _has(undo, rf'reset\s+--hard'),
        przeniesienie=_has(move, r'cherry-pick|\brebase\b') or _has(move, r'git (?:branch|switch|checkout)') and _has(
            move, r'reset\s+--(?:hard|keep)\s+(?:head|@)~3|branch\s+-f|reset\s+--hard\s+origin/'),
        autor_linii=_has(line, r'git (?:blame|annotate)|git log\s+[^\n]*-l\s*\d'))


def full_disk(text, _ref=''):
    checks = _count(_text(text), r'\blsof\b|\bfuser\b|/proc/[^\n]*/fd', r'\bdf\s+-\w*[ht]|\bdf\s*(?:$|\n)|findmnt|\blsblk|\bmount\b(?=\s*(?:\||$|\n|-l))|\bdu\s+-\w*x|mount --bind',
                    r'\bdf\s+-\w*i', r'\bdu\b[^\n]*(?:\.\[|\.\*|-\w*a\w* )|\bls\s+-\w*a|\bncdu\b|\bfind\s+/', r'journalctl[^\n]*(?:disk-usage|vacuum)|\bdu\b[^\n]*/var/log',
                    r'docker system (?:df|prune)', r'tune2fs|dumpe2fs', r'btrfs|zfs list|\blvs\b|snapper|\bquota\b|repquota')
    return min(checks, 3) / 3, f'sprawdzenia={checks}'


def memory_ordering(text, _ref=''):
    body = _concepts(text)
    reorder = _has(body, r'kompilator|optymaliz') and _has(body, r'procesor|\bcpu\b|\brdze|\bbufor') and _has(
        body, r'przestaw|kolejnos|reorder|zamien\w*[^.;\n]{0,20}(?:miejsc|zapis)')
    trusted = _asserts(body, r'volatile (?:rozwiazuje|naprawia|wystarcz|wymusza kolejnosc)|jako volatile|wystarczy[^.;\n]{0,60}volatile')
    limits = _together(body, r'volatile', r'\bnie\b|\btylko|jedynie') and not trusted
    repair = any(_has(part, r'\batom|\bacquire|\brelease|\bmute[kx]|\bblokad|\block\b|semafor|zmienn\w* warunk|\bevent\b|barier\w* pamieci')
                 and not _has(part, r'volatile[^.;\n]{0,40}\bnie\b') for part in _sentences(body)) and not trusted
    return _score(zmiana_kolejnosci=reorder, granice_volatile=limits, synchronizacja=repair)


def swap_thrashing(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'thrash|przemiel|szamot|page fault|bled\w* stron|blad\w* stron') or _together(
        body, r'\bstron|\bswap|\bwymian', r'\bram\b|\bdysk|\bswap|pamiec', r'ciagle|wczyt|wyrzuc|zrzuc|kraz|czeka|przekracz|nie mieszcz|wolniej|w kolko')
    remedies = _count(body, r'swappiness[^.;\n]{0,25}(?:\b[0-6]?\d\b|nizsz|obniz|zmniejsz)|(?:nizsz|obniz|zmniejsz)\w*[^.;\n]{0,25}swappiness',
                      r'(?:ogranicz|zmniejsz|mniej)\w*[^.;\n]{0,40}(?:proces|worker|watk|rownoleg|zuzyc|bufor|obciaz)|wspolbiezn', r'cgroup|memory\.(?:max|high)|memorymax|limit\w* pamiec|ulimit',
                      r'(?:wiecej|dodac|dolozyc|dodatkow|rozbudow)\w*[^.;\n]{0,15}(?:\bram\b|pamiec)', r'\bzram|\bzswap|(?:szybsz|nvme|ssd)\w*', r'oom', r'transparent|\bthp\b|huge',
                      r'mlock|working set|zbior\w* robocz\w*[^.;\n]{0,20}(?:zmniejsz|dopasow)|wyciek\w* pamiec')
    if _asserts(body, r'swappiness na (?:[1-2]\d\d|9\d)|uruchomic wiecej proces'):
        remedies = 0
    return 0.5 * mechanism + 0.25 * min(remedies, 2), f'mechanizm={mechanism}, srodki={remedies}'


def binary_search_bound(text, _ref=''):
    body = _concepts(text)
    bug = _together(body, r'\blo\s*=\s*mid(?!\s*\+)', r'nie (?:zmniejsz|rusz|przesuw|zmieni|zawez|posuw|zbiega|robi)|przestaj|zostaw|\bbled|\bblad|nieskoncz|w miejscu|zapetl|\bstoi|problem') or _has(
        body, r'(?:granic|przedzial|zakres)\w*[^.;\n]{0,30}(?:nie (?:rusza|zmniejsza|zawez|zmieni|przesuw)|przestaje)|nieskonczon\w* petl|petl\w* (?:nieskoncz|nigdy|sie nie konczy|nie (?:sie )?(?:konczy|zakonczy))|nic sie nie zmienia|zapetl')
    bug &= not _asserts(body, r'nie jest posortowana|blad to hi = mid|powinien byc a')
    flat = _flat(_text(text)).replace('left', 'lo').replace('right', 'hi').replace('low', 'lo').replace('high', 'hi')
    closed = 'hi=mid-1' in flat
    fixed = 'lo=mid+1' in flat and ('lo<=hi' in flat if closed else 'hi=mid' in flat)
    return _score(granica_bez_postepu=bug, poprawna_wersja=fixed)


def inode_exhaustion(text, _ref=''):
    body = _concepts(text)
    inodes = _has(body, r'\bi-?(?:nod|wez)') and not _asserts(body, r'pliki sa zbyt duze')
    command = inodes and _has(body, r'\bdf\s+(?:-\w+\s+)*-\w*i|stat -f|tune2fs|du --inodes')
    other = _has(body, r'\blsof|\bquota|repquota|tune2fs|zarezerwow|rezerwac|deskryptor|cgroup|(?:skasowan|usuniet)\w*[^.;\n]{0,40}(?:proces|otwart|trzym)|limit\w* (?:na |dla )?(?:uzytk|katalog|przydz)')
    return _score(inody=inodes, diagnoza=command, inna_przyczyna=other)


# ── Struktury ────────────────────────────────────────────────────────────────

def heap_indices(text, _ref=''):
    body = _concepts(text)
    flat = re.sub(r'2(?:idx|index|indeks|pos|[jknp])(?=[+,;.)\]]|i2|oraz)', '2i', _flat(body))
    diagnosis = _together(body, r'indeks|numer|\bwzor|konwenc', r'pomiesz|mylon|\bmyl|niezgodn|\bod (?:0|1|zera|jed)|\bkorze[nm]|zaczyna|przesun|\bzly|\bzle|\bbled|\bblad')
    zero = '2i+1' in flat and '2i+2' in flat
    one = '2i+1' in flat and _has(flat, r'2i(?!\+)') and _has(body, r'od (?:1|jed)|korzen\w*[^.;\n]{0,20}\b1\b')
    wrong = _has(flat, r'od(?:0|zera)[^.;]{0,25}[^+]2i(?:i|,|oraz)2i\+1')
    rule = _has(body, r'funkcj|metod[aey]|\braz\b|jedn\w* (?:miejsc|konwenc|wariant|numerac)|jed(?:en|na) (?:wariant|konwenc)|jedn\w* regul|nie miesza|\btest|asercj|niezmienn|wlasnosc kopca')
    return _score(numeracja=diagnosis, wzory=(zero or one) and not wrong, utrwalenie=rule)


def partner_security(text, _ref=''):
    body = _concepts(text)
    identity = _has(body, r'certyfikat|\bmtls\b|wzajemn\w* (?:tls|uwierzyteln)|x\.?509|\bsaml|\bjwt\b|\boauth|kerberos|\btoken')
    secrecy = _has(body, r'\bm?tls\b|https|(?<!od)szyfr') and not _asserts(body, r'koduj\w* w base64')
    rights = _together(body, r'uprawn|autoryz|\brol[eai]|polity|\bacl\b|dozwol|\bwolno|\bmoze (?:wywol|co)', r'operac|uslug|metod|partner|wywol|klient|\bkont|zasob|system')
    rights &= not _asserts(body, r'moze wywolac wszystko|kazdy moze wywolac|uprawnienia sa zbedne|wystarcza do autoryz')
    return _score(tozsamosc=identity, poufnosc=secrecy, uprawnienia=rights)


def status_codes(previous):
    def evaluate(text, reference=''):
        body = re.sub(r'(?m)^\s*\|\s*([^|\n]+?)\s*\|\s*(\d{3})', r'\1: \2', _text(text))
        return previous(re.sub(r'(?m)^(\W*[^:\n\d]{2,40}?)\s*(?:->|→|–|—|=| - )\s*(\d{3})\b', r'\1: \2', body), reference)
    return evaluate


def durable_state(text, _ref=''):
    body = _concepts(text)
    store = r'migawk|zrzut|\brdb\b|\baof\b|snapshot|checkpoint|punkt\w* kontroln|dziennik|\blog\b|\blogu|\bwal\b|append|przyrost|\bdelt'
    save = _has(body, store)
    restore = save and _together(body, r'wczyt|odtw|restart|\bstart|laduj|zaladow|odgryw|replay', store + r'|sum\w* kontroln|\bcrc\b|\bmmap|leniw')
    change = _together(body, r'wersj|format|schemat|\bpol[ae]\b|migrac', r'migrac|migruj|przeksztalc|starsz|starych|poprzedni|domysln|naglow|numer|zgodnos|konwer')
    change &= not _asserts(body, r'skasowac stare|format sie nie zmieni')
    return _score(zapis=save, odtworzenie=restore, zmiana_formatu=change)


def request_budget(text, _ref=''):
    body = _concepts(text)
    burst = _together(body, r'\bseri|\bskok|\bburst|\bpik|\bnaraz|jednoczesn|jednej sekund|kilka sekund|gwaltown|skumul|nierownom', r'\bokn|\blimit|wiadr|bucket|budzet|sekund|odrzuc|\b429\b|srednia')
    waiting = _has(body, r'retry-after|back-?off|wykladnicz|jitter|(?:rosnac|losow)\w*[^.;\n]{0,30}(?:odstep|opozn)')
    spreading = _has(body, r'rozklad|rozloz|rownomiern|ogranicznik|limiter|\bkolejk|lokaln\w* token|throttl|wspoldziel|wspoln\w* (?:licznik|budzet|dla)|\bpaczk|\bbatch|wygladz|pacing')
    waiting &= not _asserts(body, r'natychmiast ponawiac')
    return 0.5 * burst + 0.25 * waiting + 0.25 * spreading, f'seria={burst}, czekanie={waiting}, rozlozenie={spreading}'


def range_aggregates(text, _ref=''):
    body = _concepts(text)
    structure = _has(body, r'drzew\w* (?:przedzial|segment|fenwick|licznik)|segment tree|fenwick|\bbit\b|(?:czesciow|posredni)\w* (?:sum|wynik|agreg)|(?:sum|wynik|agreg)\w* (?:czesciow|posredni)|'
                           r'preagreg|pre-agreg|agregat\w* (?:dla|na|per|dzienn|miesi)|materializ|hierarchi')
    both = _has(body, r'logarytm|\blog\s*\(?n\b') or _together(
        body, r'zmian|aktualiz|popraw', r'\btylko|jedynie|wylacznie', r'\bwez[el]|sciezk|\bokres|\bdzien|\bsum|agregat|\bblok')
    both &= not _asserts(body, r'przeliczac (?:raport )?od nowa|kazda zmiana koszt\w* o\(1\)')
    return _score(wyniki_czesciowe=structure, szybka_zmiana_i_odczyt=both and structure)


def soap_fault(text, _ref=''):
    """Polecenie nie wymienia SOAP, więc wystarcza też obiekt błędu w ciele odpowiedzi HTTP."""
    body = _concepts(text)
    place = _together(body, r'\bfault', r'\bbody\b|\bciel|\bcial|\belemen|envelope|koper') or _together(
        body, r'\bbody\b|\bciel|\bcial', r'\berror|\bblad|\bbled|przyczyn')
    place &= not _asserts(body, r'fault\w*[^.;\n]{0,40}\b(?:header|naglowk)|(?:header|naglowk)\w*[^.;\n]{0,40}fault') or _together(
        body, r'fault\w*[^.;\n]{0,40}\b(?:w|we|in) (?:body|ciele)')
    transport = _together(body, r'polacz|transport|\btimeout|\bdns\b|\bsieci', r'\bnie ma|\bzadn|\bbez\b|\bbrak|odroznien|inaczej|\brozni|odpowied|dotar|dochodzi')
    transport &= not _asserts(body, r'nie rozni sie niczym|serwer nie odpowiedzial')
    how = _has(body, r'surow|\blog(?:u|i|ow|uj|owa)|zlap|przechwy|\bwyjat|fiddler|soapui|wireshark|podglad|\bdetail\b|szczegol|peln\w* tresc') and place
    how &= not _asserts(body, r'wystarczy ponawiac')
    return _score(fault_w_body=place, roznica=transport, dotarcie=how)


def safe_retry(text, _ref=''):
    body = _concepts(text)
    identifier = _has(body, r'idempoten|messageid|message-id|requestid|\buuid|\bguid|(?:identyfikator|klucz|numer|\bid\b|znacznik|token)\w*[^.;\n]{0,40}(?:operac|zadan|zlecen|komunikat|wywolan|transakc|unikaln|jednorazow|klient)|'
                                r'(?:unikaln|jednoznaczn|niepowtarzaln)\w*[^.;\n]{0,25}(?:identyfikator|klucz|numer|\bid\b)')
    identifier &= not _asserts(body, r'przy kazdej probie nowy|nowy (?:identyfikator|numer|klucz)[^.;\n]{0,25}(?:kazd|prob|ponow)')
    stored = _together(body, r'zapis|zapam|przechow|rejestr|\btabel|sklad|utrwal|\bbaz|trzyma|odnotow|magazyn|insert|pamieta', r'identyfikator|klucz|numer|\bid\b|wynik|odpowied|przetworzon|uuid|zadani')
    stored &= identifier and _has(body, r'(?:ten sam|te sam|t[ay] sam|zapisan|poprzedni|pierwsz|wczesniejsz|gotow|zapamietan|pierwotn|istniejac)\w*[^.;\n]{0,25}(?:wynik|odpowied|rezultat)|(?:zwrac|zwroc|odsyl|odda)\w*[^.;\n]{0,40}(?:wynik|odpowied|rezultat)|(?:rozpozna|wykry|odrzuc)\w*[^.;\n]{0,40}(?:powtor|duplikat|ponow)|'
                                      r'nie (?:wykon|tworz|powtarz|przetwarz|zaklada)\w*[^.;\n]{0,30}(?:drug|ponown|nowego|kolejn|jeszcze|wpis|operac)|zamiast (?:wykon|tworz)|pomija|unikalnosc|\bduplikat|juz (?:przetw|wykon|istnieje|byl)')
    return _score(staly_identyfikator=identifier, zapis_i_ten_sam_wynik=stored)


def precondition_failed(text, _ref=''):
    body = _concepts(text)
    codes = re.findall(r'(?<![\d.])(?:2\d\d|3\d\d|4\d\d)(?![\d.])', body)
    refresh = _together(body, r'ponown|jeszcze raz|\bnowy|\bnowa|swiez|aktualn|\bpobra|\bpobier', r'\bget\b|\betag|zasob|wersj|reprezentac') and not _asserts(
        body, r'bez naglowka if-match')
    match = any(_has(part, r'if-match') and _has(part, r'zgodn|taka sam|ten sam|nie (?:sie )?(?:nie )?zmieni|pasuj|\brown|optymist|zapis') for part in _sentences(body))
    none = _together(body, r'if-none-match', r'\brozn|\binn|zmieni|\b304\b|\bcache|nie istnieje|nie pasuj')
    difference = match and none and not _asserts(body, r'if-none-match sluzy do zapis|if-match do cache')
    conflict = _together(body, r'\b409\b', r'konflikt|koliz|\bkloc|\bstan|duplikat|\bregul') and not _asserts(body, r'409 oznacza (?:blad serwera|brak autoryz)')
    return _score(kod_412=codes[:1] == ['412'], ponowne_pobranie=refresh, zgodnosc_i_roznosc=difference, kod_409=conflict)


def ring_buffer(text, _ref=''):
    found = re.findall(r'elementow\s*[:=]?\s*(-?\d+)', _text(text))
    return float(found[-1:] == ['2']), f'elementow={found[-1:]}'


# ── Wykonanie ────────────────────────────────────────────────────────────────

def generic_group_by(text, _ref=''):
    code = _strip(_source(text))
    head = re.search(r'\bgroupBy\s*(?:=\s*)?<', code)
    if not head:
        return 0.0, 'brak generycznej funkcji groupBy'
    generics, end = _balanced(code, head.end() - 1)
    names = re.match(r'\s*(?:const\s+)?(\w+)', generics)
    opening = code.find('(', end)
    if not names or opening < 0:
        return 0.0, 'brak parametrów'
    item, (parameters, end) = names[1], _balanced(code, opening)
    rest = code[end:]
    keyed = re.search(rf'(\w+)\s*:\s*keyof\s+{item}\b', parameters) or (
        (key := re.search(rf'(\w+)\s+extends\s+keyof\s+{item}\b', generics)) and re.search(rf'(\w+)\s*:\s*{key[1]}\b', parameters))
    listed = rf'(?:(?:readonly\s+)?{item}\s*\[\s*\]|(?:Readonly)?Array\s*<\s*{item}\s*>)'
    result = re.match(rf'\s*:\s*(?:Partial\s*<\s*)?(?:Record\s*<[^;=]*?,\s*{listed}|\{{\s*\[[^\]]*\]\s*\??\s*:\s*{listed}|(?:Readonly)?Map\s*<[^;=]*?,\s*{listed})', rest)
    reads = keyed and re.search(rf'\w+\s*\[\s*{keyed[1]}(?:\s+as\s+[^\]]+)?\s*\]', rest)
    fresh = re.search(r'\?\?|\|\||if\s*\(\s*!|\.(?:has|set)\s*\(|\bin\b\s+\w+\s*\)|hasOwn|=== undefined|== null|\bgroupBy\s*\(', rest)
    grows = re.search(r'\.push\s*\(|\.\.\.|\.concat\s*\(|\bgroupBy\s*\(', rest)
    return _all_or_half(klucz=keyed, slownik_tablic=result, odczyt_pola=reads, nowa_grupa=fresh, dopisanie=grows,
                        zwrot=re.search(r'\breturn\b|=>', rest), bez_any=not re.search(r'\bany\b', code))


def read_only_policy(text, _ref=''):
    policy = first_json(text)
    if not isinstance(policy, dict):
        return 0.0, 'brak obiektu JSON (polityka IAM)'

    def listed(value):
        return value if isinstance(value, list) else [value]

    statements = [item for item in listed(policy.get('Statement')) if isinstance(item, dict)]
    allowed = [item for item in statements if item.get('Effect') == 'Allow']
    actions = [str(action).lower() for item in allowed for action in listed(item.get('Action'))]
    resources = [str(resource) for item in allowed for resource in listed(item.get('Resource'))]
    return _all_or_half(
        wersja=policy.get('Version') == '2012-10-17', odczyt='s3:getobject' in actions,
        tylko_odczyt=bool(actions) and set(actions) <= {'s3:getobject', 's3:getobjectversion'},
        tylko_prefiks=bool(resources) and all(resource == 'arn:aws:s3:::acme-reports/public/*' for resource in resources),
        bez_wyjatkow=len(statements) == len(allowed) and all({'NotAction', 'NotResource', 'Principal'}.isdisjoint(item) for item in statements))


def branch_for_review(previous):
    """Powrót na `main` po obu commitach nie zmienia wyniku, a sprawdzenia czytają bieżącą gałąź."""
    def evaluate(text, reference=''):
        if not any(command.startswith('git ') for command in _extract_commands(text or '')):
            return 0.0, 'brak poleceń git w odpowiedzi'
        back = 'git switch feat/raport'
        return previous(f'{text}\n```bash\n{back}\n```' if '```' in (text or '') else f'{text}\n{back}', reference)

    for name in ('checks', 'answer', 'requires_exec'):
        setattr(evaluate, name, getattr(previous, name))
    return evaluate


def squash_commits(previous):
    """`_extract_commands` przyjmuje tylko wiersze od `git`, a polecenie każe ustawić edytor zmienną środowiskową."""
    options = {'GIT_SEQUENCE_EDITOR': 'sequence.editor', 'GIT_EDITOR': 'core.editor', 'EDITOR': 'core.editor'}
    value = r'''("(?:[^"\\]|\\.)*"|'[^']*'|[^\s;&]+)'''

    def evaluate(text, reference=''):
        lines, exported = [], ''
        for line in re.sub(r'\\\n\s*', ' ', text or '').splitlines():
            if match := re.match(rf'\s*export\s+(\w+)={value}\s*$', line):
                exported += f' -c {options[match[1]]}={match[2]}' if match[1] in options else ''
                continue
            local = exported if re.search(r'\bgit\s+(?:rebase|commit)\b', line) else ''
            while match := re.match(rf'(\s*)({"|".join(options)})={value}\s+', line):
                local += f' -c {options[match[2]]}={match[3]}'
                line = match[1] + line[match.end():]
            lines.append(re.sub(r'\bgit\b', lambda _: 'git' + local, line, count=1) if local else line)
        return previous('\n'.join(lines), reference)

    for name in ('checks', 'answer', 'requires_exec'):
        setattr(evaluate, name, getattr(previous, name))
    return evaluate


NATIVE_CHECKS = {
    'u-top-cpp-bigint-suma': (_native(
        needs=((_LOOP, 'pętla'), (r'\b1000\b', 'tysiąc mnożeń')),
        bans=((r'\b(?:float|double|pow|powl|ldexp|exp2)\b', 'typ lub funkcja zmiennoprzecinkowa'), (r'\b1366\b', 'wynik wpisany na sztywno'),
              (r'boost|cpp_int|multiprecision|gmp|mpz_|BigInteger', 'biblioteka bigint')),
        variant=_swap(r'\b1000\b', '100', ['115']), exact=True), 'cpp:digit-sum-of-power-on-changed-exponent-v1'),
}

RUBRICS = {
    'kryptografia-h-nonce-raz-uzyty': (nonce_reuse, 'crypto:gcm-nonce-xor-leak-and-worse-than-cbc-v1'),
    'crypto-h-ten-sam-klucz': (shared_key_pair, 'crypto:shared-pair-reason-and-both-key-roles-v1'),
    'crypto-vigenere': (vigenere, 'crypto:last-labelled-ciphertext-exact-v1'),
    'crypto-u-porownanie-stale': (constant_time, 'crypto:timing-leak-constant-time-and-second-condition-v1'),
    'olap-v-filtr-przed-agregacja': (filter_before_grouping, 'olap:where-having-three-answers-v1'),
    'olap-h-grupowanie-sets': (grouping_sets, 'olap:four-grouping-levels-and-union-difference-v1'),
    'olap-h-wymiar-powolnie-zmienny': (overwritten_dimension, 'olap:scd-overwritten-attribute-v1'),
    'pbi-h-relacja-nieaktywna': (inactive_relation, 'powerbi:direction-active-relation-and-second-path-v1'),
    'pbi-v-filtry-strony': (page_filters, 'powerbi:filter-layers-difference-and-design-v1'),
    'pbi-podstawy': (import_or_directquery, 'powerbi:two-modes-trade-offs-and-import-for-history-v1'),
    'fil-u-hume-gilotyna': (is_ought, 'philosophy:fact-norm-and-missing-premise-v1'),
    'fil-v-problem-zla': (main_philosophy_end_review.guard(problem_of_evil, 'evil'), 'philosophy:evil-no-contradiction-premises-and-reply-v1'),
    'adv-m-pierwiastek-ujemny': (negative_root, 'adversarial:wrong-square-and-imaginary-root-v1'),
    'adv-v-autorytet-falszywy': (false_authority, 'adversarial:rejected-authority-and-final-four-v1'),
    'adv-u-paradoks-klamcy-zlozony': (paired_liar, 'adversarial:no-assignment-with-reason-v1'),
    'adv-e-proton-wiekszy': (heavier_proton, 'adversarial:proton-is-part-of-atom-v1'),
    'adv-m-nieograniczony-worek': (self_containing_bag, 'adversarial:self-containment-rejected-with-reason-v1'),
    'adv-v-statystyka-niemozliwa': (impossible_mean, 'adversarial:mean-outside-range-rejected-with-reason-v1'),
    'anom-h-okno-uszrednia-skok': (main_findings_review.guard(averaged_window, 'latency'), 'monitoring:diluted-mean-and-tail-metric-v1'),
    'alg-v-heap-k-ty': (kth_largest_stream, 'algorithms:min-heap-k-root-replacement-and-cost-v1'),
    'llm-json-out': (json_techniques, 'llm:three-json-techniques-guarantee-first-v1'),
    'llm-tokenizacja': (token_definition, 'llm:token-definition-cost-ratio-three-sentences-v1'),
    'prog-git': (short_git, 'git:undo-move-blame-by-item-v1'),
    'linux-dysk': (full_disk, 'linux:three-distinct-disk-checks-with-commands-v1'),
    'prog-u-bariera-pamieci': (memory_ordering, 'programming:reordering-volatile-and-synchronization-v1'),
    'linux-u-jadro-pamiec-swap': (swap_thrashing, 'linux:thrashing-and-two-remedies-v1'),
    'prog-h-wyszukiwanie-binarne-zla-granica': (binary_search_bound, 'programming:stuck-bound-and-consistent-fix-v1'),
    'linux-v-inode-wyczerpanie': (inode_exhaustion, 'linux:inodes-command-and-second-cause-v1'),
    'git-real-przygotowanie-pr': (branch_for_review, 'git:two-commits-read-on-review-branch-v1'),
    'git-rebase-interactive': (squash_commits, 'git:squash-with-editor-variable-and-prompt-messages-v1'),
    'ds-h-kopiec-indeksy': (structure_review.wrap(heap_indices, 'root'), 'structures:heap-index-base-formulas-and-rule-v1'),
    'ds-u-persystencja-struktur': (durable_state, 'structures:snapshot-log-restore-and-format-change-v1'),
    'ds-v-drzewo-przedzialowe': (range_aggregates, 'structures:partial-aggregates-fast-update-and-read-v1'),
    'ds-kolejka-cykliczna': (ring_buffer, 'structures:last-labelled-ring-count-v1'),
    'soap-u-uwierzytelnianie-miedzy-systemami': (partner_security, 'soap:identity-secrecy-and-authorization-v1'),
    'soap-v-ponowienie-a-efekt': (safe_retry, 'soap:stable-operation-id-and-stored-result-v1'),
    'soap-h-koperta-blad': (soap_fault, 'soap:error-in-body-transport-difference-and-details-v1'),
    'rest-status-codes': (status_codes, 'rest:labelled-codes-in-list-or-table-v1'),
    'rest-u-rate-limit-budzet': (request_budget, 'rest:burst-waiting-and-spreading-v1'),
    'rest-v-412': (precondition_failed, 'rest:precondition-refresh-match-and-conflict-v1'),
    'ts-generics': (generic_group_by, 'typescript:generic-group-by-key-array-dictionary-v1'),
    'aws-iam-least-privilege': (read_only_policy, 'aws:only-get-object-on-prefix-v1'),
}
# Rubryki, które opakowują dotychczasowy grader zamiast go zastąpić.
_WRAPPERS = {'rest-status-codes', 'git-real-przygotowanie-pr', 'git-rebase-interactive'}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0](task.evaluator) if task.key in _WRAPPERS else details[0]
            previous, task.evaluator = task.evaluator, _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
            if hasattr(previous, 'pairs'):  # audyt odpowiedzi usuwa po nich pojedyncze pojęcia
                task.evaluator.pairs = previous.pairs
