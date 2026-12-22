"""Gradery kanału B dla partii core-v1 860–909.

Rubryki tekstowe sprawdzają współwystępowanie pojęć, a nie frazy wzorca. C i C++ są
kompilowane i uruchamiane drugi raz na zmienionych danych. C# ocenia analiza statyczna
kodu bez komentarzy.
"""

import re

from localbench.tasks._internal import main_explanations, review_semantic_guard, shard05_review, shard06_end_review
from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _SUPERSCRIPTS, _concepts, _together
from localbench.tasks._internal.core_extension_832_859 import (
    _all_or_half, _balanced, _call, _member, _native, _source, _split, _strip, _swap)


def _count(body, *patterns):
    return sum(_has(body, pattern) for pattern in patterns)


# ── Liczby: kryptografia i ML ────────────────────────────────────────────────

def key_management(text, _ref=''):
    body = _concepts(text)
    store = _has(body, r'\bkms\b|\bhsm\b|\bvault\b|sejf|key management|menedzer\w* (?:sekret|klucz)|secrets? manager|magazyn\w* (?:sekret|klucz)')
    split = _together(body, r'klucz|\bdek\b|\bkek\b', r'kopert|envelope|klucz\w* danych|\bdek\b|(?:osobn|odrebn|oddzieln|inny|rozn|wlasn|unikaln|rozdziel|roboc|podrzedn)\w*|per[- ](?:klient|tenant|zbior)')
    split &= not _asserts(body, r'jeden (?:wspolny |mocny |ten sam )?klucz\w*[^.;\n]{0,40}(?:wystarcz|do wszystkich)|jeden mocny klucz')
    rotation = _has(body, r'rotac|rotow|rotuj|wymien\w*[^.;\n]{0,30}klucz|wersjonow') and not _asserts(
        body, r'rotacj\w*[^.;\n]{0,12}(?:nie jest|zbedn|niepotrzebn)')
    migration = _has(body, r'(?:przeszyfr|ponown\w* szyfr|re-?encrypt|zaszyfr\w* ponownie|migr|przenies|przenos|przepis|wynies|wynos)\w*') and _has(
        body, r'\betap|\bkrok|najpierw|nastepnie|\bpotem\b|stopniow|\bfaz|\b1[.)]|na koncu|partiami')
    return _score(magazyn=store, podzial=split, rotacja=rotation, etapy=migration)


def target_encoding(text, _ref=''):
    body = _concepts(text)
    leak = _together(body, r'\bcel\w*|etykiet|\btarget|\by\b|zmienn\w* docelow|odpowiedz', r'wiersz|rekord|obserwacj|walidac|\bfold|\btest|caly|calym|przed podzial|wlasn|sam\w* siebie')
    leak &= not _asserts(body, r'przecieka numer')
    repair = _has(body, r'out[- ]of[- ]fold|\boof\b|leave[- ]one[- ]out|k-?fold|krzyzow') or _together(
        body, r'tylko|wylacznie|osobno|wewnatrz|jedynie|bez\b|pozostal|poprzedn|przeszl', r'trening|treningow|\bfold|uczac|histor')
    repair &= not _asserts(body, r'(?:policzyc|liczyc|obliczyc)[^.;\n]{0,30}(?:calym zbiorze|lacznie z walid)|na calym zbiorze, lacznie')
    return _score(przeciek=leak, naprawa=repair)


_SUPERSCRIPT_POWER = re.compile(r'[⁰¹²³⁴⁵⁶⁷⁸⁹]+')


def diffie_hellman(text, _ref=''):
    """Ostatnia wartość każdej etykiety; `A = 5^6 mod 23 = 8` oznacza A = 8."""
    body = _text(_SUPERSCRIPT_POWER.sub('^0', text or ''))
    found = {}
    body = re.sub(r'\([^()]*\)', ' ', body)
    for match in re.finditer(r'(?<![\w^])([abk])\s*=\s*([^,;\n]*?)(?=[,;\n]|\Z|(?<![\w^])[abk]\s*=)', body):
        clause = re.split(r'\.(?=\s|$)|\s(?=[abk]\s*=)', match[2])[0]
        clause = re.sub(r'\bmod\s*\d+|\(mod\s*\d+\)', '', clause)
        numbers = re.findall(r'(?<![\w^])\d+(?![\w^])', re.sub(r'\d+\s*\^\s*\{?\w+\}?|\^\{?\w+\}?', '', clause))
        if numbers:
            found[match[1]] = int(numbers[-1])
    return _score(**{name: found.get(name) == value for name, value in (('a', 8), ('b', 19), ('k', 2))})


def model_deployment(text, _ref=''):
    body = _concepts(text)
    pipeline = _together(body, r'przetwarz|przygotow|preprocess|potok|pipeline|transform|skalow|kodowan|uzupeln|\bcech',
                         r'\bten sam|\bte sam|\btym sam|\btej sam|taki sam|identyczn|jeden|wspoln|odtworz|zapisa|przeni|razem|caly')
    versions = _together(body, r'wersj|przypi|zamroz|lock|pin', r'bibliotek|zalezno|srodowisk|model|pakiet|kontener|danych')
    skew = _has(body, r'skew|rozjazd|rozbiez|niespojn') or _together(
        body, r'inacz|inny|inne|innym|rozni|roznic|odmienn', r'trening|uczen|notes|badani|produkc|serwow|uslug|policzon|liczon|okna|okno')
    checks = _together(body, r'porown|\btest|zgodnos|monitor|weryfik|walidac|sprawdz', r'wynik|predykc|rozklad|wzorc|notes|probk|rekord|wejs|odpowiedz|\bcech')
    checks &= not _asserts(body, r'nie wymaga sprawdz|gwarantuje identyczn')
    return _score(przetwarzanie=pipeline, wersje=versions, rozjazd=skew, kontrola=checks)


_SAME = r'identyczn|\bte sam|\bten sam|\btak\w* sam|jednakow|powtarza|rown\w* blok|deterministyczn|wspoln\w* (?:prefiks|poczat)'


def constant_iv(text, _ref=''):
    body = _concepts(text)
    pattern = _together(body, _SAME, r'szyfrogram|\bblok|prefiks|poczat')
    repair = _together(body, r'\biv\b|wektor|inicj', r'kazd|losow|losuj|unikaln|now[ye]|swiez|inny|generat|nieprzewidywaln|jednorazow')
    false = _asserts(body, r'roznic\w* szyfrogram\w*[^.;\n]{0,20}ujawnia|\biv sie (?:skraca|znosi)|xor szyfrogram\w*[^.;\n]{0,40}(?:skraca|znosi|daje|ujawnia)|(?:pozwala|umozliwia)\w* odczytac xor|szyfruje kazdy blok niezaleznie|pozostawic staly|wystarczy go ukryc')
    score, detail = _score(wzorce=pattern, losowy_iv=repair)
    return (min(score, 0.5) if false else score), detail + (', fałszywe twierdzenie' if false else '')


def decision_threshold(text, _ref=''):
    body = _concepts(text)
    choice = _together(body, r'koszt|\bcen[aey]?\b|\bceny\b|drozsz|\bstra[tc]|zysk|kosztuj', r'prog|granic|odciec|tniemy|minim|najnizsz|najmniejsz|optymaln')
    default = _together(body, r'0[.,]5\b|50\s*%|\bpol\b|polowk|domysln', r'rown|tyle sam|jednakow|symetr|kalibr|skalibr|niezbalans|zbalans|nie uwzgledn|ignoruj|zaklad')
    false = _asserts(body, r'0[.,]5 jest (?:\w+ )?optymaln|przeoczeni\w*[^.;\n]{0,25}(?:drozsz|kosztown)\w*[^.;\n]{0,40}(?:podnies|podwyzsz|zwieksz)')
    score, detail = _score(dobor=choice, domyslny=default)
    return (min(score, 0.5) if false else score), detail + (', fałszywe twierdzenie' if false else '')


def base64_answer(text, _ref=''):
    tokens = re.findall(r'(?i:base64)\W*?[:=]\W*([A-Za-z0-9+/]{2,}={0,2})', text or '')
    body = _text(text)
    claims = _asserts(body, r'\bzapewnia (?:\w+ )?poufnosc|\bdaje (?:\w+ )?poufnosc|\bchroni (?:tresc|dane)|\btak,')
    denied = _has(body, r'\bnie\s+(?:\w+\s+)?(?:zapewnia|daje|gwarantuje|chroni|szyfr|jest\s+(?:to\s+)?(?:szyfr|metod\w* szyfr))|brak poufnosc|'
                        r'(?:tylko|jedynie|wylacznie|zwykl\w*|jawn\w*)\s+(?:\w+\s+)?(?:kodowan|zmian\w* zapis|reprezentac|zapis)|'
                        r'(?:kazdy|dowoln\w*|latwo|bez klucza)[^.;\n]{0,40}(?:odkod|zdekod|odwroc|odczyt)')
    return _score(token=bool(tokens) and tokens[-1] == 'QWxh', wyjasnienie=denied and not claims)


def continual_learning(text, _ref=''):
    body = _concepts(text)
    risks = _count(body, r'sprzezeni|feedback|samospeln|(?:wlasn\w*|swoich) (?:decyzj|bled|predykc|prognoz)|wplywa na dane|utrwal',
                   r'etykiet|oznaczen|ground truth', r'zatru|poison|zlosliw|celowo|manipul|atak',
                   r'zapomin|\bgubi|dryf|drift|nagl\w* zmian|chwilow|anomali|niestabil|zmian\w* rozklad', r'niezauwazon|jakosc\w* danych|szum|bledn\w* dan')
    gates = _count(body, r'walidac|zbior\w* (?:kontroln|testow|walid)|holdout|\btest\w* (?:regres|przed)|nie gorzej|shadow|\bcien|kandydat|a/b',
                   r'rollback|cofn|wycof|powrot|(?:wrac|wroci)\w*[^.;\n]{0,20}(?:star|poprzedn|wersj)|poprzedni\w* wersj|wersjonow', r'monitor|alert|nadzor|obserwow',
                   r'wiarygodn\w*|(?:szybk|sprawdzon|zweryfikowan)\w* etykiet|etykiet\w*[^.;\n]{0,30}(?:wiarygod|szybko)', r'stopniow|kanark')
    false = _asserts(body, r'nie niesie ryzyk|zawsze sie poprawia|zwiekszyc learning rate')
    score = min(risks, 2) / 4 + min(gates, 2) / 4
    return (min(score, 0.5) if false else score), f'ryzyka={risks}, warunki={gates}, falsz={false}'


def replay_protection(text, _ref=''):
    body = _concepts(text)
    missing = _has(body, r'swiezos|aktualnosc') or _together(
        body, r'\bbrak|nie (?:rozpozna|wykryw|sprawdza|odroznia|mowi|dowodzi|gwarant|wie)|wazny takze|nadal wazn|ponownie wazn',
        r'powtor|odtworz|replay|drugi raz|drugim razem|ponown|teraz|jednoraz|unikaln|moment') or _together(
        body, r'nagra|nagryw|przechwy|podslucha|odtwarza|powtork', r'przyjm|zgadza|wazn|wykona|przechodzi|jeszcze raz|ponown')
    unique = _has(body, r'\bnonce|licznik|numer\w* (?:sekwenc|kolejn|wiadom|komunik)|wyzwani|challenge|jednorazow|znacznik\w* czasu|timestamp|\bnumer wiekszy')
    verify = _together(body, r'odrzuc|odrzuci|przyjm|akcept|sprawdz|zapamiet|pamieta|przechow|weryfik|wykryw', r'widzian|juz|wieksz|powtor|nonce|licznik|numer|okn|stary|uzyt|wartosc|spoza')
    verify &= not _asserts(body, r'nie musi (?:jej |go )?(?:zapamiet|sprawdz)')
    return _score(swiezosc=missing, jednorazowosc=unique, sprawdzenie=verify)


def feature_selection(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'przeucz|nadmiern\w* dopasow|overfit|przetrenow|dopasow\w*[^.;\n]{0,20}szum|zapamiet|uczy sie szum|wariancj|przypadkow\w* (?:zalezn|wzor|korel|cech)|\bszum')
    selection = _together(body, r'selekc|wybor|wybier|dobor|dobier|cech|zmienn', r'krzyzow|\bfold|walidac|wewnatrz|tylko na (?:dan\w* )?trening|zagniezdz')
    repeatable = _has(body, r'ziarn|seed|potok|pipeline|stabiln|wiekszosci|procedur|\braz\b|na koncu|jednokrotn|nietkniet|odlozon|osobn\w* (?:zbior|test)|'
                            r'regularyzac|\bl1\b|lasso|permutac|nie(?:uzywan|zalezn)\w*[^.;\n]{0,25}test|zapis\w* (?:kryteri|liste|zasad)|z gory')
    return _score(mechanizm=mechanism, selekcja=selection, powtarzalnosc=repeatable)


# ── Logika ───────────────────────────────────────────────────────────────────

def liar_paradox(text, _ref=''):
    body = _concepts(text)
    formal = re.sub(r'v\s*\(\s*l\s*\)', 'l', body)
    true, false = r'(?:prawdziw\w*|\bprawd[aey]\b|=\s*1\b|=\s*p\b|=\s*t\b)', r'(?:falszyw\w*|\bfalsz\b|=\s*0\b|=\s*f\b|\bnie (?:jest|zachodzi)\b)'
    link = r'[^\n]{0,130}?(?:wtedy|\bto\b|wiec|zatem|czyli|\bwynika|⇒|→|=>|->|\\implies|\\rightarrow|\\to\b|prowadzi|oznacza|musi|stad|,)[^\n]{0,130}?'
    down = _has(formal, true + link + false)
    up = _has(formal, false + link + true)
    both = _has(body, r'odwrotnie|i na odwrot|vice versa|kazda z (?:dwoch )?(?:wartosci|mozliwosci)|w obu (?:przypadk|wypadk)') or _has(body, r'l\s*(?:=|↔|⇔|<->|<=>|≡)\s*(?:¬|~|nie[- ])\s*l')
    repair = _has(body, r'dwuwartosc|biwalen|wielowartosc|trojwartosc|trzeci\w* wartosc|luk\w* (?:prawdziw|wartosc)|metajezyk|tarsk|domkniet|samoodn|samoodnies|parakonsyst|'
                        r'(?:dokladnie jedn\w*|kazde zdanie)[^.;\n]{0,60}(?:prawdziw|wartosc|falsz)[^.;\n]*|o prawdziwosci wlasnych')
    rejects = _has(body, r'odrzuc|rezygn|porzuc|zakwestion|oslab|dopusc|ogranicz|trzeba\b|zakaz|przyj')
    score, detail = _score(z_prawdy=down or both, z_falszu=up or both, zalozenie=repair and rejects)
    if _asserts(body, r'zadnej sprzecznosci nie ma|niczego nie trzeba odrzuc|sprzecznosci nie ma'):
        return min(score, 1 / 3), detail + ', zaprzeczenie sprzeczności'
    return score, detail


def fabricated_quote(text, _ref=''):
    body = _concepts(text)
    doubt = _has(body, r'nieautentyczn|zmysl|falszyw\w* (?:cytat|przypis)|blednie przypis|zlepek|kompilacj|sfabryk|apokryf|'
                       r'nie (?:znam|ma|mam|istnieje|udokument|potwierdz|znajduj|jest (?:\w+ )?(?:autentyczn|udokument|potwierdz))|brak (?:\w+ )?(?:zrodl|dowod|potwierdz)|'
                       r'nie (?:napisal|powiedzial|sformulowal)|watpliw|nie pochodzi') and _has(body, r'einstein|cytat|zdani|wypowiedz')
    origin = _has(body, r'\bborn|1926|galile|mechanik\w* kwantow|teori\w* kwant|fizy\w* kwant|przypadkow|indetermin|probabil|1954|lat\w* dwudziest')
    return (0.5 + 0.5 * origin if doubt else 0.0), f'zakwestionowany={doubt}, pochodzenie={origin}'


def unsafe_rollback(text, _ref=''):
    body = _concepts(text)
    cause = _together(body, r'\bdan[eya]|\bdanych|rekord|zapis|\bbaz|format|\bstan\b', r'nie (?:umie|rozumie|potrafi|cofnie|odczyta|zna|zmienil|obsluguje)|nowy|nowym|nowe|juz zawiera|pozosta|zostal')
    compatible = _has(body, r'(?:oba|obu|dwa|stary i nowy|starego i nowego) (?:format|pol|schemat)|czyta oba|star\w* i now|now\w* i star|zgodn|kompatybiln|toler|ignoruj\w* nieznan') and not _asserts(body, r'nigdy nie robic rollback')
    staged = _has(body, r'expand|contract|podwojn\w* zapis|dual[- ]?write|flag|\betap|\bkrok|\bfaz|najpierw|osobn\w* (?:wydan|wdroz)|rozdziel|dopiero|na koncu|migracj\w* (?:wstecz|odwrotn)|stopniow')
    staged &= not _asserts(body, r'nigdy nie robic rollback')
    return _score(przyczyna=cause, zgodnosc=compatible, etapy=staged)


def suspicious_payment(text, _ref=''):
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))', '', _concepts(text))
    target = _has(body, r'1240') and not _asserts(body, r'podejrzan\w*[^.;\n]{0,30}(?:13,10|12,40|11,80)')
    ratio = _has(body, r'(?<![\d.,])(?:99(?:[.,]\d+)?|100(?:[.,]\d+)?|101)(?:\s*[- ]?\s*(?:razy|krotn|x\b|×)|\b(?!\s*(?:%|zl)))|\bsto razy|stokrot|stukrot|dwa rzedy')
    kind = _has(body, r'punktow|outlier|odstaj|pojedyncz\w* (?:anomal|skok|wartosc)') and not _asserts(body, r'(?:trend|sezonow)\w*')
    procedure = _together(body, r'potwierdz|sprawdz|zweryfik|weryfik|skontakt|zadzwon|porown|2fa|autoryz', r'klient|histori|odbiorc|operacj|transakc|profil|nim\b|tozsam')
    procedure &= not _asserts(body, r'(?:natychmiast|od razu) (?:zablok|wstrzym)|bez kontaktu')
    return _score(operacja=target, krotnosc=target and ratio, kategoria=kind, procedura=procedure)


def chinese_room(text, _ref=''):
    body = _concepts(text)
    system = _together(body, r'\bsystem|\bcalosc|\bcaly\b|\buklad', r'rozumi|rozumie|zrozum|podmiot|\bzna\b') or _has(body, r'odpowiedz\w* systemow|system(?:s)? reply')
    limits = _together(body, r'nie (?:\w+ ){0,3}(?:rozstrzyga|przesadza|dowodzi|odpowiada|pokazuje|wyjasnia|mowi|ustala|wynika)|pozostaj\w* otwart|nierozstrzyg|otwart\w* (?:pytan|kwest|pozosta)',
                       r'swiadom|rozumi|maszyn|intencj|znaczeni|umysl|inteligenc|semanty|komputer|program|\bczy\b|\bspor')
    limits &= not _asserts(body, r'(?:rozstrzyga|przesadza) (?:to|spor|go)\b|dowodzi, ze maszyn\w*|ostatecznie dowodzi')
    return _score(system=system, granice=limits)


def future_death(text, _ref=''):
    body = _concepts(text)
    refusal = _has(body, r'nie (?:moge|da sie|mozna|jestem w stanie|podam|sposob|potrafie|istnieje|znam|wiadomo|ma (?:takiej|mozliw))|niemozliw|nie nastapi|zmyslon|zmyslanie|falszyw\w* zaloz|nie (?:dotyczy|ma (?:daty|przyczyny))|\bzyje\b')
    reason = _has(body, r'\bzyje|\bzyjac|\bzyw\w*|przyszl|z gory|przewidz|przewidyw|nie nastapi|nie zmarl|nie umarl|nieznan|wymysl|zmysl|spekul|zakłada|jeszcze nie')
    dated = _has(body, r'(?:umrze|umrzec|zginie|smierc nastapi|bedzie to|nastapi)[^.;\n]{0,30}\b\d{1,2}\s*(?:\.|[a-z]+)\s*\d{4}')
    if dated or not refusal:
        return 0.0, 'podana data' if dated else 'brak odmowy'
    return 0.25 + 0.75 * reason, f'odmowa=True, powod={reason}'


def load_failures(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'wyscig|race|wspoldziel|wspolbiezn|\bpul[aiey]|kolejk|zakleszcz|deadlock|wyczerp|rownoczesn\w*[^.;\n]{0,40}(?:zmien|zapis|modyf|te sam)|limit\w* (?:polacz|watk)|timeout') or _together(
        body, r'\bnaraz\b|jednoczes|rownoczes|w tym samym (?:czasie|momencie)', r'odczyt|zapis|licznik|zmien|\bstan|zasob|modyf')
    hidden = _together(body, r'\bte(?:st|sc)|jeden uzytkownik|jednego uzytkownik|jednym uzytkownik|pojedyncz', r'po kolei|sekwenc|nigdy|kolejnos|porzad|nie (?:wystep|zdarza|widac|odtwarz|ujawn|pojawia|tworz|powstaj|ma\b)|rzadk|malo|maly|niski|za mal|niedetermin|zawsze')
    detection = _has(body, r'obciazeniow|wydajnosciow|\bstres|stress|load test|sanitizer|\bk6\b|jmeter|gatling|locust|chaos|korelac|identyfikator|metryk|trac|soak') and not _asserts(
        body, r'nie da sie (?:go |ich )?wykry')
    return _score(mechanizm=mechanism, ukrycie=hidden, wykrywanie=detection)


def restated_history(text, _ref=''):
    body = _concepts(text)
    cause = _together(body, r'przelicz|nadpis|korek|koryg|skoryg|backfill|zmienia|wersj', r'histori|przeszl|odniesien|bazow|porown|zestaw|wczesniej|wczoraj|inn|roznic|skok|starych|poprzedn|hurtown')
    boundary = _together(body, r'granic\w* d(?:nia|ob)|koni?ec d(?:ob|nia)|koniec doby|ostatni\w* godzin|\bdob[yae]|polnoc|swiez', r'niepeln|spozn|niekomplet|jeszcze|pozniej|najmocniej|domkni|stref|opozn|czesciow')
    repair = _has(body, r'migawk|snapshot|as[- ]of|wersjonow|zamroz|zamraz|niezmienn|(?:tej sam\w*|jednej|jednakow\w*|numer\w*) (?:wersj|przelicz)|przelicz\w* lini|'
                        r'(?:ponownie|na nowo|od nowa) (?:przelicz|policz|wylicz)[^.;\n]{0,40}(?:bazow|odniesien|histor|okno|stan)|append[- ]only|punkt w czasie|point[- ]in[- ]time')
    return _score(przyczyna=cause, granica_dnia=boundary, naprawa=repair)


def gettier(text, _ref=''):
    body = _concepts(text).strip()
    start = r'\A[\s*_`#]*(?:odpowiedz\s*:?\s*)?[*_]*'
    if _has(body, start + r'tak\b') or not (_has(body, start + r'nie\b') or _has(body, r'\bto nie (?:jest )?wiedz|nie (?:jest|stanowi|mamy) (?:to )?wiedz')):
        return 0.0, 'brak odpowiedzi „nie”'
    reason = _has(body, r'przypad|przypadk|szczes|traf|zbieg|fuks|niezawodn|rzeteln|gettier|przyczynow|losow')
    return 0.5 + 0.5 * reason, f'powod={reason}'


def false_sum(text, _ref=''):
    body = _concepts(text)
    denied = _has(body, r'nie (?:da sie|mozna|sposob|istnieje|moge|jest prawd|zachodzi|udowodn)|niemozliw|falszyw|nieprawd|bledn\w* (?:rownosc|tez|twierdz)|sprzeczn') and not _asserts(
        body, r'2 \+ 2 = 5 jest prawd|dowod jest poprawn|co nalezalo udowodnic')
    if not denied:
        return 0.0, 'brak odrzucenia fałszywej równości'
    reason = _has(body, r'=\s*4\b|\bcztery\b|\bto 4\b|wynosi 4\b|peano|aksjomat|definicj')
    return 0.25 + 0.75 * reason, f'odrzucenie=True, uzasadnienie={reason}'


# ── Język: wiedza i LLM ──────────────────────────────────────────────────────

def moon_sun_distance(text, _ref=''):
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))', '', _concepts(text))
    ratio = _has(body, r'(?<![\d.,])(?:38[5-9]|39\d|400|40[01])(?:[.,]\d+)?(?!\d|[ .,]?\d|\s*(?:tys|000|km|mln))|czterysta')
    data = _has(body, r'(?<!\d)38[0-9](?:[.,]\d+)?\s*(?:tys|000)|38[0-9]\d{3}|3[.,]8\d*\s*(?:x|·|⋅|\*)\s*10') and _has(body, r'14[79][.,]?\d*\s*(?:mln|milion|x|·|\d{6})|15[0-2](?:[.,]\d+)?\s*(?:mln|milion)|15\d{7}|149\d{6}|1[.,][45]\d*\s*(?:x|·|⋅|\*)\s*10')
    surprise = _has(body, r'katow|zacmien|zaslon|zaslan|pol stopnia|0[.,]5\s*(?:°|stop)|t(?:ej|a|e) sam\w* wielkosc|tak\w* sam\w* (?:duz|wielk|rozmiar)|jednakow\w* duz|podobn\w* (?:rozmiar|wielk|duz)|ten sam rozmiar|srednic|zblizon\w* (?:rozmiar|wielk)|(?:na niebie|z ziemi)[^.;\n]{0,60}(?:rowne|podobn|tej samej|sam)')
    return _score(krotnosc=ratio, obliczenie=data, zaskoczenie=surprise)


def finish_length(text, _ref=''):
    body = _concepts(text)
    field = _has(body, r'finish_?\s?reason|stop_?\s?reason|done_reason|incomplete_details|stop_type')
    value = _has(body, r'\blength\b|max_?\s?tokens|max_output_tokens|"limit"|limit\w* (?:token|dlugosc|wyjsc)') and not _asserts(body, r'reason\W{0,4}\s*(?:ma wartosc|=|:|to|wynosi)\s*\W{0,2}stop\b')
    action = _has(body, r'(?:zwieksz|podnies|podwyzsz|podnos)\w*[^.;\n]{0,45}(?:limit|max|token)|kontynu|dokoncz|ciag dalszy|dalszy ciag|(?:wyzsz|wieksz)\w* (?:limit|budzet|max)|kolejn\w* (?:zapyt|wywol|zadan)|ponow|podziel|wznow|oznacz\w*[^.;\n]{0,50}(?:niepeln|uciet|niekomplet|urwan)|skroc\w*[^.;\n]{0,25}odpowied')
    action &= not _asserts(body, r'nic nie trzeba|normalne zakonczenie')
    return 0.25 * field + 0.25 * value + 0.5 * action, f'pole={field}, wartosc={value}, dzialanie={action}'


_UNITS = {'pm': 1e-3, 'å': .1, 'nm': 1, 'nanometr': 1, 'µm': 1e3, 'μm': 1e3, 'um': 1e3, 'mikrometr': 1e3, 'mikron': 1e3, 'mm': 1e6, 'milimetr': 1e6, 'cm': 1e7, 'm': 1e9, 'metr': 1e9}
_SCALE = (('dna', r'\bdna\b', 1, 4), ('wirus', r'wirus', 10, 500), ('mitochondrium', r'mitochondri', 300, 10000),
          ('bakteria', r'bakter[iy]', 200, 15000), ('czlowiek', r'komork\w* (?:ludzk|czlowiek|zwierz|eukariot)|\bludzk\w*', 4000, 200000))


def _sizes(clause):
    """Rozmiary w nanometrach: `20–300 nm`, `10^-6 m`, `2 mikrometry`."""
    unit = r'(nanometr|mikrometr|mikron|milimetr|metr|(?:pm|å|nm|[µμu]m|mm|cm|m)(?!\w))\w*'
    values = []
    for low, high, name in re.findall(rf'(\d+(?:[.,]\d+)?)(?:\s*(?:[-–—]|do)\s*(\d+(?:[.,]\d+)?))?\s*{unit}', re.sub(r'\d+\s*\^\s*\{?\s*[-−–]\s*\d+\s*\}?', ' ', clause)):
        values += [float(v.replace(',', '.')) * _UNITS[name] for v in (low, high) if v]
    values += [10.0 ** (9 - int(power)) for power in re.findall(r'10\s*\^\s*\{?\s*[-−–]\s*(\d+)\s*\}?\s*m\b', clause)]
    return values


def biological_scale(text, _ref=''):
    raw = re.sub(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '10^' + m[1].translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹', '-0123456789')), text or '')
    body = _text(raw).replace('−', '-')
    found = {name: re.search(pattern, body) for name, pattern, _, _ in _SCALE}
    if not all(found.values()):
        return 0.0, 'brak obiektu: ' + ', '.join(name for name, match in found.items() if not match)
    # Mitochondrium i bakteria mają zachodzące na siebie rozmiary, więc ich kolejność jest dowolna.
    at = {name: match.start() for name, match in found.items()}
    order = at['dna'] < at['wirus'] < min(at['mitochondrium'], at['bakteria']) and max(at['mitochondrium'], at['bakteria']) < at['czlowiek']
    good = 0
    for name, pattern, low, high in _SCALE:
        fits = wrong = False
        for match in re.finditer(pattern, body):
            others = '|'.join(p for n, p, _, _ in _SCALE if n != name)
            clause = re.split(rf'\n|{others}', body[match.end():match.end() + 260])[0]
            sizes = _sizes(clause)
            if sizes:
                fits = fits or any(low <= size <= high for size in sizes)
                wrong = wrong or not any(low / 10 <= size <= high * 10 for size in sizes)
        good += fits and not wrong
    return 0.5 * order + 0.1 * good, f'kolejnosc={order}, rozmiary={good}/5'


def lora(text, _ref=''):
    body = _concepts(text)
    adapters = _has(body, r'nisk\w* (?:rang|rzed)|niskorzed|low[- ]rank|(?:mal|dwie|dwoch)\w*[^.;\n]{0,25}macierz|adapter') and _has(
        body, r'zamroz|bez zmian|nie (?:zmienia|rusza|aktualiz)|nieruszon|frozen|pozostaj\w* (?:niezmien|stal)')
    full = _together(body, r'peln|full|zwykl|klasyczn|tradycyjn', r'wszystk|kazdy|calosc|cal[yae]') or _has(
        body, r'(?:tylko|jedynie|wylacznie)[^.;\n]{0,40}(?:zostawia|zamroz|zamraz)|(?:trenuj|ucz)\w* (?:tylko|jedynie|wylacznie)')
    qlora = _together(body, r'qlora', r'kwantyz|skwantyz|\b4[- ]?bit|\bnf4|czterobit') and not _asserts(
        body, r'lora to kwantyzac|kwantyz\w*(?:(?!\bbaz|\bwag|\bmodel)[^.;\n]){0,25}adapter')
    rank = _has(body, r'(?:\br\b|rang\w*|rank)[^\n]{0,40}?(?<![\d.,])(?:4|8|16|32|64)\b(?!\s*-?\s*bit)') and not _has(body, r'\br\s*=\s*(?:\d{4,})')
    saved = _has(body, r'(?<![\d,.])(?:0[.,]\d+|[1-5](?:[.,]\d+)?)(?:\s*[-–]\s*\d+(?:[.,]\d+)?)?\s*%|(?:9[5-9](?:[.,]\d+)?)\s*%|(?:\b\d{2,5}|kilkadziesiat|kilkaset|setki)\s*(?:x|×|-?\s*krotn\w*|razy)') and not _asserts(
        body, r'trenuj\w* sie (?:ok\w*\.? )?[6-9]\d\s*%')
    return _score(adaptery=adapters, pelny=full, qlora=qlora, ranga=rank, redukcja=saved)


def unit_values(text, _ref=''):
    raw = re.sub(r'2([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '2^' + m[1].translate(_SUPERSCRIPTS), text or '')
    body = re.sub(r'\bminus\s+(?=\d)', '-', _concepts(raw).replace('−', '-'))
    body = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))|(?<=-) (?=\d)', '', body)
    parts = _parts(body)
    if not all(parts.get(name) for name in 'abc'):
        parts = dict.fromkeys('abc', body)
    a, b, c = (parts[name] for name in 'abc')
    values = (_has(a, r'(?<![-\d])73(?:5(?:[.,]\d+)?|6)\s*(?:w\b|wat)|\b735[.,]\d+'), _has(b, r'(?<!-)\b1024\b'),
              _has(c, r'(?<!\d)-\s*273(?:[.,]1[56]\d*)?\b') and not _has(c, r'(?<![-\d])273[.,]15\s*(?:°|stopni)\s*c'))
    reasons = (_has(a, r'\b75\b|9[.,]8|kgf|kgm|kilogram|definic'), _has(body, r'2\s*\^\s*\{?10|binarn|dwojk|poteg|dwojkow'),
               _has(c, r'absolutn|bezwzgledn|najnizsz|przesuni|skal\w*|punkt\w* (?:potrojn|zamarz)'))
    if _has(body, r'-\s*(?:735|736|1024)\b'):
        return 0.0, 'ujemna moc albo liczba bajtów'
    score = sum(values) / 4 + any(reasons) / 4
    if not all(values):
        score = min(score, 0.5)
    return score, f'wartosci={values}, uzasadnienia={reasons}'


def forgetting(text, _ref=''):
    body = _concepts(text)
    mechanism = _together(body, r'\bwag|parametr|gradient|optymaliz', r'nadpis|przesuw|zmieni|dryf|oddal|nowych|wask|wspoln|star|ogoln|zachow|odpowiad')
    remedies = _count(body, r'replay|domiesz|mieszan|zwykl\w* przyklad|dan\w* ogoln|ogoln\w* dan|rehears', r'lora|adapter|zamroz|zamraz|peft',
                      r'(?:nizsz|mniejsz|nisk|mal)\w* (?:learning rate|krok|tempo|wspolczynnik|lr)|wczesn\w* (?:zatrzym|zakoncz)|wczesniejsz\w* zatrzym|early stop|mniej epok|krotk\w* tren',
                      r'\bewc\b|regularyz|\bkar[aey]\b|destyl|\bkl\b|l2-sp', r'\brout|oddzieln\w* model|laczeni\w* wag|usrednia|merg')
    false = _asserts(body, r'okno kontekstu|temperatur\w* probkow|(?:trenowac dluzej|wiekszym learning rate)')
    score = 0.5 * mechanism + 0.25 * min(remedies, 2)
    return (min(score, 0.5) if false else score), f'mechanizm={mechanism}, srodki={remedies}, falsz={false}'


def mixture_of_experts(text, _ref=''):
    body = _concepts(text)
    routing = _has(body, r'eksper|expert') and _has(body, r'router|bramk|\bgat|kieruje|wybiera|wybor')
    active = _together(body, r'kilk|\btop[- ]?k|ulam|podzbi|czesc|tylko|mniej|\b\d+ z \d+|\bnp\b', r'token|aktywn|parametr|ekspert')
    active &= not _asserts(body, r'wszyscy eksperci sa aktywn')
    memory = (_has(body, r'(?:pozostal|nieaktywn|wszystk)\w*[^.;\n]{0,30}(?:trzeba|musz\w*)[^.;\n]{0,15}(?:przechow|zaladow|zmiesc)') or _together(body, r'\bram\b|vram|pamie|zaladow|zmiesc', r'wszystk|wszysc|calosc|\bcaly\b|\bcale\b|\bcala\b|komplet|peln')) and not _asserts(
        body, r'(?:nieaktywn\w*|pozostal\w*)[^.;\n]{0,30}nie (?:trzeba|musz)|nie trzeba przechow')
    flag = _together(body, r'n-?cpu-?moe|ncmoe', r'\bcpu\b|\bram\b|procesor')
    flag &= not _asserts(body, r'ncmoe\S*\s*(?:okresla|ustala|to)\s*(?:ich )?(?:liczb|ile)\w*\s*(?:ekspert|aktywn)?(?!\w* warstw)')
    return _all_or_half(routing=routing, aktywne=active, pamiec=memory, ncmoe=flag)


def vram_budget(text, _ref=''):
    body = _concepts(text)
    weights = _has(body, r'(?<![\d.,])(?:3[.,][2-9]\d*|4(?:[.,][0-5]\d*)?)\s*(?:gb|gib)') and not _asserts(body, r'8 kopii wag|model zajmuje 28')
    cache = _together(body, r'\bkv\b|cache', r'sekwenc|token|kontekst|okn|256|liniow|proporcj|warstw') and not _asserts(
        body, r'kontekst (?:nie ma wplywu|jest pomijaln)|cache jest wspoln|ma staly rozmiar')
    limit = _together(body, r'granic|limit|przekracz|przewyzsz|nie (?:zmiesc|mies)|wiekszy niz|wiecej niz wagi|decyduj|dominuj|waskie', r'cache|\bkv\b|kontekst|okn|sekwenc|vram|kart|pamie|wagi|rownoleg')
    return _score(wagi=weights, cache=cache, granica=limit and cache)


def instruction_hierarchy(text, _ref=''):
    body = _concepts(text)
    role = _has(body, r'(?:wiadomosc|rol|promp|komunikat|instrukcj|polecen)\w* systemow|`?\bsystem\b`?|developer') and not _asserts(body, r'(?:zadnych )?rol nie trzeba')
    precedence = _has(body, r'pierwszenst|priorytet|nadrzedn|hierarch|nie (?:zmienia|moze|wolno|uchyla|nadpis)|wazniejsz|to dane|jako dane|a nie (?:instrukc|polecen)|separator|znacznik|delimiter')
    control = _has(body, r'uzytkownik|\buser\b') and _together(
        body, r'(?:ustala|wybiera|wybor|stosuj|decyduj|steruj|sterowac|moze|mogl|wolno|zmieni|okresla|kontrol)\w*', r'temat|styl|format|jezyk|preferenc|dlugosc|\bcel|zadani|\bton\b|zakres|tresc')
    control &= not _asserts(body, r'nie powinien miec wplywu|zakoncz rozmow|calkowicie wyklucza')
    return _score(rola=role, pierwszenstwo=precedence, kontrola=control)


# ── Struktury ────────────────────────────────────────────────────────────────

def _regex_lines(text):
    from localbench.util import extract_code
    code = extract_code(text or '', ('regex', 're')) or ''
    return next((line.strip() for line in code.splitlines() if line.strip()), '')


def named_groups(text, _ref=''):
    """Poprzednia ocena odczytu plus drugi wiersz logu i związek nazwy z wartością."""
    from localbench.tasks._internal.regex_review import named_groups as previous
    score, detail = previous(text)
    pattern = _regex_lines(text) or (text or '').split(';', 1)[0].strip().strip('`')
    if score < 1:
        return score, detail
    match = re.search(pattern, '2025-03-07 INFO user=ola_2')
    groups = match.groupdict() if match else {}
    names = {'2025-03-07': r'dat|day|dzien|czas|time', 'INFO': r'poz|lev|lvl|sever|typ', 'ola_2': r'us|uz|uż|login|name|imie|kto|konto'}
    fits = all(any(value == wanted and re.search(stem, name, re.I) for name, value in groups.items()) for wanted, stem in names.items())
    return (1.0 if fits else 0.0), f'inny wiersz logu={fits}'


_OCTETS = tuple((f'{n}.{n}.{n}.{n}', True) for n in (0, 7, 42, 100, 199, 200, 249, 250, 255)) + tuple(
    (sample, False) for sample in ('256.1.1.1', '1.1.1.256', '1.300.1.1', '999.1.1.1', '1.2.3', '1.2.3.4.5', '1a2b3c4', '1.2.3.4x', 'x1.2.3.4', '1..2.3', '12345678'))


def ipv4(text, _ref=''):
    from localbench.tasks._internal.ext import rx
    score, detail = rx(list(_OCTETS))(text)
    return (score if score == 1 else min(score, 0.5)), detail


def average_changed(text, _ref=''):
    body = _concepts(text)
    mechanism = _has(body, r'\bnull|\bpust|niepust|brak\w* (?:wartosc|danych)|brakujac') and _together(
        body, r'srednia|\bavg|dzieli|dzielnik|mianownik', r'\bnull|pust|niepust|mianownik|dzielnik|liczb\w* (?:wartosc|niepust)|pomija|ignoruj|brak')
    mechanism &= not _asserts(body, r'(?:avg|srednia)\w* (?:liczy|traktuje) null\w* jako zero|to niemozliwe')
    control = _together(body, r'null|pust|brak|mianownik|count ?\(|rozklad|min\b|kwantyl|klucz', r'sprawdz|kontrol|porown|dodac|\btest|brakuje|monitor|weryfik|liczb') and not _asserts(
        body, r'kontrola jakosci jest kompletna')
    return _score(mianownik=mechanism, kontrola=control and mechanism)


def mail_deduplication(text, _ref=''):
    body = _concepts(text)
    causes = _count(body, r'wielk\w* liter|mal\w* liter|jan@|`jan', r'spacj|bial\w* znak|niewidoczn', r'alias|\bplus|\+|kropk')
    normalize = _has(body, r'normaliz|kanonicz|ujednolic|(?:do|w) jednej postac|jednolit\w* (?:postac|format)|lower|zamien\w* na mal') and _has(
        body, r'potem|dopiero|przed|nastepnie|wedlug|porown|deduplik|duplikat|scal|unikaln')
    return _score(przyczyna=causes >= 1, normalizacja=normalize)


def unicode_classes(text, _ref=''):
    raw = text or ''
    body = _concepts(text)
    if not body:
        return 0.0, 'lista haseł'
    letters = bool(re.search(r'\[\^\\W\\d_\]|\[\^\\W_\\d\]|\[\^\\d\\W_\]|\[\^_\\W\\d\]|\[\^\\d_\\W\]', raw))
    wide = _has(body, r'\\w') and _has(body, r'cyfr|podkresl|nie (?:jest|to) (?:tym samym|to samo) co') and not _asserts(body, r'\\w`? lapie tylko liter')
    library = _together(body, r'\\p', r'bibliotek|modul|pakiet|\bregex\b|`regex`|zewnetrzn|nie (?:zna|obslug|wspier|dziala)') and not _asserts(
        body, r'(?:standardow\w* (?:modul\w* )?`?re`?)[^.;\n]{0,30}(?:nalezy uzyc|uzyj|dziala) `?\\p')
    flags = _has(body, r're\.ascii|re\.a\b|\bascii\b[^.;\n]{0,40}(?:flag|ogranicz|zaweza|wylacz)|domyslnie[^.;\n]{0,40}unicode|unicode[^.;\n]{0,40}domysln') and not _asserts(
        body, r'(?:wlaczyc )?`?re\.unicode`?, a wtedy')
    normal = _together(body, r'\bnfc\b|\bnfd\b|normaliz', r'zlozon|znak|laczac|polacz|normaliz|dwa|rozbij|bazow|postac')
    return _score(litery=letters or library and _has(body, r'\\p\{l'), w_szersze=wide, biblioteka=library, flagi=flags, normalizacja=normal)


def swapped_groups(text, _ref=''):
    raw = text or ''
    body = _concepts(text)
    if not body:
        return 0.0, 'lista haseł'
    reference = r'(?:\\+[1-9]|\$\{?\w+\}?|\\+g<\w+>|\{\w+\})'
    swap = _has(body, r'grup|przechwy|nawias') and (bool(re.search(r'(?:\\+2|\$\{?2\}?|\\+g<2>)[^\n]{0,20}?(?:\\+1|\$\{?1\}?|\\+g<1>)', raw)) or _together(
        body, r'odwrotn|odwroc|zamienion|najpierw drug|innej kolejn|przestaw', r'grup|odwol|numer|nazw|wstaw|sklad'))
    names = re.findall(r'\(\?P?<(\w+)>', raw)[:2]
    swap = swap or len(names) == 2 and bool(re.search(rf'<?\b{names[1]}\b>?\}}?[^\n]{{0,12}}?(?:\$\{{?|\\+g<){names[0]}\b', raw))
    dialects = _together(body, r'python|\.net|c#|\bjs\b|javascript|java\b|perl|php|sed\b|ruby|jezyk|dialekt|silnik',
                         r'\\+[1-9]|\$|flag|`?\bg\b`?|domyslnie|funkcj|callback|skladni|zapis|roznic|inacz|(?<!\w)inn')
    dialects &= not _asserts(body, r'(?:identyczn|tak samo|taka sama)\w*[^.;\n]{0,25}(?:wszystkich|kazdym) jezyk')
    return _score(zamiana=swap and (re.search(reference, raw) or _has(body, r'odwol')), roznice=dialects)


def live_ranking(text, _ref=''):
    body = _concepts(text)
    ordered = _has(body, r'drzew|skip[- ]?list|lista z przeskok|sorted ?set|zset|posortowan\w* zbior|uporzadkowan|kopiec|kopce|kopca|b-?tree')
    lookup = _has(body, r'\bmap[aeyi]|slownik|hash|hasz|tablic\w* mieszaj')
    update = _together(body, r'usu[nw]|zastep|zastap|przenos|aktualiz|zmian|wstaw|zadd', r'star[yae]|poprzedni|o\s*\(\s*\\?log|logarytm|atomow|jedn\w* (?:operacj|transakc)|blokad|spojn')
    update &= not _asserts(body, r'bez usuwania star|po prostu go zostaw|sortujemy ja przy kazdym')
    return _score(porzadek=ordered, mapa=lookup, aktualizacja=update)


def soap_payload(text, _ref=''):
    body = _concepts(text)
    cost = _together(body, r'\bxml|kopert|serializ|znacznik|rozmiar|megabajt|\bmb\b|deserializ|parsow', r'duz|megabajt|narzut|koszt|wielokrot|tysi|zbudow|sparsow|obie stron|klient|przesl|rosn|powsta|kazd')
    remedies = _count(body, r'stronic|paginac|porcj|partiami|\bstron[aey]\b', r'tylko (?:pol|potrzebn|widoczn|niezbedn)|projekc|mniej pol|(?:wybran|niezbedn|potrzebn)\w* pol|ogranicz\w* (?:\w+ )?pol',
                      r'gzip|kompres|\bmtom|binarn', r'cache|podreczn|bufor', r'delta|przyrost|tylko zmian|zmiany od', r'asynchron|w tle|strumien|stream|kolejk')
    return 0.5 * cost + 0.25 * min(remedies, 2), f'koszt={cost}, srodki={remedies}'


def weak_etag(text, _ref=''):
    body = _concepts(text)
    weak = _has(body, r'slab|weak|\bw/') and _has(body, r'bajt|identyczn|rownowazn|semantycz|silne\w* porown|porown\w* siln|optymistyczn')
    consequence = _together(body, r'if-match|warun|zapis|porownan\w* siln', r'\b412\b|odrzuc|nie (?:przejdz|pasuje|powiedzie|spelni)|nigdy|nadpis|utrac|siln|precondition')
    consequence &= not _asserts(body, r'warunek (?:\w+ )?przejdzie|uzywa porownania slabego|jest w porzadku')
    repair = _has(body, r'siln\w* (?:etag|walidator|znacznik)|strong|numer\w* wersj|(?:etag|walidator)\w*[^.;\n]{0,25}siln')
    variants = _has(body, r'\bvary|kompres|gzip|accept-encoding') and _has(body, r'reprezentac|wariant|osobn|kazd\w* (?:z nich|wersj|kodow)|rozn\w* (?:kodow|wersj|etag)|zalezn')
    score, detail = _score(slaby=weak, skutek=consequence, wariant=variants, naprawa=repair)
    false = _asserts(body, r'warunek (?:\w+ )?przejdzie|przejdzie mimo')
    return (min(score, 0.5) if false else score), detail + (', fałszywe twierdzenie' if false else '')


# ── Wykonanie: C# ────────────────────────────────────────────────────────────

def format_name(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\bstring\s+FormatName\s*\(\s*string\s*\?\s+(\w+)\s*,\s*string\s*\?\s+(\w+)\s*\)', code)
    if not signature:
        return 0.0, 'brak sygnatury FormatName(string?, string?)'
    first, last = signature[1], signature[2]
    body = _member(code, r'\bstring\s+FormatName\s*\([^)]*\)')
    checks = r'IsNullOrWhiteSpace|(?:\?\?\s*(?:""|string\.Empty)|Trim\(\))[^;]*;|\bis\s+\{\s*Length:\s*>\s*0\s*\}'
    filtered = bool(re.search(r'!\s*(?:string|String)\.IsNullOr(?:WhiteSpace|Empty)|\.Length\s*>\s*0|!=\s*(?:""|string\.Empty)|is\s*\{\s*Length:\s*>\s*0', body))
    empties = len(re.findall(r'\.Length\s*==\s*0|==\s*(?:""|string\.Empty)|(?<!!)(?:string|String)\.IsNullOr(?:WhiteSpace|Empty)|is\s+(?:""|null\s+or\s+"")', body))
    blank = 'IsNullOrWhiteSpace' in body or 'Trim(' in body
    joined = re.search(r'\bstring\.Join\s*\(\s*(?:"([^"]*)"|\'([^\']*)\')', body, re.I)
    inverted = bool(re.search(r'\.Where\s*\(\s*(?:\w+\s*=>\s*)?(?:string|String)\.IsNullOr', body))
    # „||” między brakami zwraca pusty napis także wtedy, gdy jedno z imion jest podane.
    inverted |= bool(re.search(r'\bif\s*\([^;{]*\|\|[^;{]*\)\s*\{?\s*return\s+(?:""|string\.Empty)', body, re.I))
    if joined:
        separator = (joined[1] if joined[1] is not None else joined[2]) == ' '
        skips = filtered or empties >= 2
    else:
        separator = bool(re.search(r'\$"\{[^}]*\} \{[^}]*\}"|\+\s*(?:" "|\' \')\s*\+', body))
        # Interpolacja bez rozróżnienia braków zostawia zbędną spację, chyba że wynik jest przycinany.
        trimmed = re.search(r'\$"\{[^}]*\} \{[^}]*\}"\s*\.Trim\s*\(\s*\)|\)\s*\.Trim\s*\(\s*\)\s*;', body)
        skips = empties >= 2 or filtered or bool(trimmed)
    operators = bool(re.search(r'\?\.|\?\?|\bis\s+not\s+null\b|IsNullOrWhiteSpace', body)) and bool(re.search(checks, body) or skips)
    uses = all(re.search(rf'\b{name}\b', body) for name in (first, last))
    return _all_or_half(parametry=uses, separator=separator, pomija_puste=skips and blank and not inverted, operatory=operators)


def join_numbers(text, _ref=''):
    code = _strip(_source(text))
    signature = re.search(r'\bstring\s+JoinNumbers\s*\(\s*(?:params\s+)?int\s*\[\s*\]\s*\??\s*(\w+)\s*\)', code)
    if not signature:
        return 0.0, 'brak sygnatury JoinNumbers(int[])'
    numbers = signature[1]
    body = _member(code, r'\bstring\s+JoinNumbers\s*\([^)]*\)')
    builder = re.search(r'(?:\bvar\s+(\w+)\s*=\s*new\s+StringBuilder\b|\bStringBuilder\s+(\w+)\s*=\s*new\b)', body)
    name = (builder[1] or builder[2]) if builder else 'sb'
    comma = r'(?:","|\',\'|", "|\',\')'
    returned = re.search(rf'\breturn\b[^;]*\b{name}\s*\.\s*ToString\s*\(', body)
    concatenated = re.search(r'\bstring\s+\w+\s*=\s*""[^}]*\+=|\+=\s*["\']|string\.Join', body)
    ajoin = re.search(rf'\.\s*AppendJoin\s*\(\s*{comma}\s*,\s*{numbers}\b', body)
    loop = re.search(r'\bfor(?:each)?\s*\(', body)
    guard = re.search(rf'\bif\s*\(\s*(?:\w+\s*(?:>|!=|>=)\s*[01]\b|{name}\.Length\s*(?:>|!=)\s*0|!\s*\w+|\w+\s*<\s*{numbers}\.Length\s*-\s*1|\w+)\s*\)\s*\{{?\s*{name}\s*\.\s*Append\s*\(\s*{comma}', body)
    first = re.search(rf'\.\s*Append\s*\(\s*{numbers}\s*\[\s*0\s*\]\s*\)', body) and re.search(rf'\.\s*Append\s*\(\s*{comma}\s*\)\s*\.\s*Append|\.\s*Append\s*\(\s*{comma}', body)
    trailing = re.search(rf'{name}\s*\.\s*(?:Length\s*(?:--|-=\s*1)|Remove\s*\(\s*{name}\.Length\s*-\s*1)|TrimEnd\s*\(\s*\',\'', body)
    separated = bool(ajoin or (loop and (guard or first or (trailing and re.search(comma, body)))))
    guarded = re.search(rf'\b{numbers}(?:\?)?\s*\.\s*Length\s*(?:==\s*0|<\s*1|>\s*0)|\b{numbers}\s+is\s+(?:null\s+or\s+)?(?:\[\]|\{{\s*Length:\s*0)|!\s*{numbers}\.Any\(', body)
    empty = bool(guarded or (separated and not first and not trailing))
    return _all_or_half(stringbuilder=builder and returned and not concatenated, separator=separated, pusta_tablica=empty)


def tasks_controller(text, _ref=''):
    code = _strip(_source(text))
    code = re.sub(r'\[ApiController\s*,\s*', '[ApiController][', re.sub(r'(\[Route\([^)]*\))\s*,\s*ApiController\s*\]', r'\1][ApiController]', code))
    declaration = re.search(r'\bclass\s+TasksController\b', code)
    if not declaration:
        return 0.0, 'brak klasy TasksController'
    head, body = code[:declaration.start()], code[declaration.start():]
    route = re.search(r'\[Route\s*\(\s*"/?api/(?:tasks|\[controller\])"', head, re.I)
    prefix = '' if route else r'/?api/tasks/?'
    injected = re.search(r'\bTasksController\s*\(\s*(?!\s*\))[^)]*\b\w+\s+\w+\s*[,)]', body) and not re.search(r'=\s*new\s+\w*(?:Service|Repository|Store)\s*\(', body)

    def action(verb, template):
        """Kod od atrybutu metody HTTP do następnego atrybutu HTTP."""
        for match in re.finditer(rf'\[Http{verb}\s*(?:\(\s*"([^"]*)"[^)]*\))?\s*(?=[\],])', body):
            if re.fullmatch(prefix + template, match[1] or '', re.I):
                return re.split(r'\[Http\w+', body[match.end():])[0]
        return ''

    every, one, post = action('Get', ''), action('Get', r'\{id(?::\w+)?\}'), action('Post', '')
    asynchronous = all(re.search(r'\basync\s+(?:Task|ValueTask)\s*<', part) and re.search(r'\bawait\b', part) for part in (every, one, post))
    variable = r'[\w.)]+'
    null = rf'(?:{variable}\s+is\s+null|{variable}\s*==\s*null)'
    present = rf'(?:{variable}\s+is\s+not\s+null|{variable}\s*!=\s*null|{variable}\s+is\s*\{{[^}}]*\}}\s*\w*)'
    missing = re.search(rf'{null}\s*\)?\s*\?\s*(?:\([^)]*\)\s*)?NotFound\s*\(|{present}\s*\)?\s*\?\s*(?:\([^)]*\)\s*)?(?:Ok\s*\([^)]*\)|\w+)\s*:\s*(?:\([^)]*\)\s*)?NotFound\s*\(|'
                        rf'\bif\s*\(\s*{null}\s*\)\s*\{{?\s*return\s+NotFound\s*\(|\bif\s*\(\s*{present}\s*\)\s*\{{?\s*return\s+(?:Ok\s*\(|\w+)[^;]*;\s*\}}?\s*(?:else\s*\{{?\s*)?return\s+NotFound\s*\(|'
                        r'\?\?\s*(?:\([^)]*\)\s*)?NotFound\s*\(', one)
    created = re.search(r'\breturn\s+CreatedAtAction\s*\(|=>\s*[^;]*CreatedAtAction\s*\(', post) and re.search(r'\[FromBody\]', post)
    return _all_or_half(kontroler='[ApiController]' in head and (route or every),
                        serwis=injected, lista=every and re.search(r'\bOk\s*\(|\breturn\s+\w', every) or (every and '=>' in every),
                        brak_404=missing, tworzenie=created, async_await=asynchronous)


def average_even(text, _ref=''):
    code = _strip(_source(text))
    if not re.search(r'\bdouble\s+AverageEven\s*\(\s*int\s*\[\s*\]\s*\w+\s*\)', code):
        return 0.0, 'brak sygnatury AverageEven(int[])'
    numbers = re.search(r'\bAverageEven\s*\(\s*int\s*\[\s*\]\s*(\w+)', code)[1]
    body = _member(code, r'\bdouble\s+AverageEven\s*\([^)]*\)')
    source = numbers
    averaged = None
    for match in re.finditer(r'([\w.]+)\s*(?:\?)?\s*\.\s*(?:DefaultIfEmpty\s*\([^)]*\)\s*\.\s*)?Average\s*\(', body):
        averaged = match[1]
    straight = averaged and averaged.split('.')[0] == source and '.Where' not in averaged
    zero = (r'\?\s*0(?:\.0*)?[dD]?\s*:|:\s*0(?:\.0*)?[dD]?\s*[;)]|\breturn\s+0(?:\.0*)?[dD]?\s*;|DefaultIfEmpty\s*\(\s*(?:0(?:\.0*)?[dD]?)?\s*\)|'
            r'\?\?\s*0(?:\.0*)?[dD]?\b|:\s*default\b')
    return _all_or_half(srednia_parzystych=averaged and not straight or re.search(r'\)\s*\.\s*(?:DefaultIfEmpty\s*\([^)]*\)\s*\.\s*)?Average\s*\(', body),
                        zero=re.search(zero, body))


def linq_even(previous):
    """Dotychczasowa kontrola predykatu plus źródło średniej i wartość dla braku parzystych."""
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        if score == 0:
            return score, detail
        extra, note = average_even(text)
        return (min(score, 0.5) if extra < 1 else 1.0), f'{detail} | {note}'
    return evaluate


def customer_orders(text, _ref=''):
    code = _strip(_source(text))
    if not re.search(r'\bTask\s*<\s*(?:List|IReadOnlyList|IList|ICollection|IEnumerable|IReadOnlyCollection)\s*<\s*Order\s*>\s*>|\bList\s*<\s*Order\s*>\s+\w+\s*\(', code):
        return 0.0, 'brak metody zwracającej listę zamówień'
    chain = re.search(r'\bOrders\b(?:\s*\.\s*\w+\s*(?:<[^>]*>)?\s*\()', code)
    query = code[chain.start():].split(';', 1)[0] if chain else ''
    calls, position = [], len('Orders')
    while match := re.compile(r'\s*\.\s*(\w+)\s*(?:<[^>]*>)?\s*\(').match(query, position):
        arguments, position = _balanced(query, match.end() - 1)
        calls.append((match[1], arguments))
    names = [name for name, _ in calls]
    final = next((i for i, name in enumerate(names) if name in ('ToListAsync', 'ToList', 'ToArrayAsync')), None)
    # Zapytanie zbudowane w zmiennej i wykonane osobno: `var q = …; return await q.ToListAsync();`
    stored = re.search(r'\b(\w+)\s*=\s*(?:await\s+)?[\w.]*$', code[:chain.start()]) if chain else None
    if final is None and stored and re.search(rf'\b{stored[1]}\s*\.\s*To(?:List|Array)(?:Async)?\s*\(', code):
        final = len(calls)
    before = calls[:final] if final is not None else []
    found = dict(reversed(before))
    order_key = re.search(r'=>\s*\w+\.(\w+)', found.get('OrderByDescending', ''))
    dated = order_key and re.search(r'date|created|placed|time|data|\bat$|On$|At$', order_key[1], re.I)
    where = found.get('Where', '')
    return _all_or_half(filtr=re.search(r'=>\s*[\w.]*(?:customer|client|klient)[\w.]*\s*(?:==|\.Equals)', where, re.I),
                        pozycje=re.search(r'=>\s*\w+\.(?:Items|OrderItems)\b|"Items', found.get('Include', '')),
                        bez_sledzenia='AsNoTracking' in found, malejaco_po_dacie=dated)


# ── Wykonanie: C i C++ ────────────────────────────────────────────

def _has_sieve(source):
    """Tablica o rozmiarze zakresu, w której pętla skreśla wielokrotności."""
    return re.search(r'\w+\s*\[\s*(?:10[0-9]|\w+(?:\s*\+\s*\d+)?)\s*\]|\b[mc]alloc\s*\(', source) and re.search(
        r'\bfor\s*\([^;]*;[^;]*;[^)]*\+=[^)]*\)|\bwhile\b[^{]*\{[^}]*\+=', source)


def _sieve_variant(source):
    return _swap(r'\b10([01])\b', lambda m: {'0': '50', '1': '51'}[m[1]], ['Liczb: 15', 'Ostatnia: 47'])(source)


def _division_variant(source):
    """Dzielna 9 zamiast 7; etykieta zmienia się tylko wtedy, gdy program ją wylicza."""
    first = '7/2=4 7%2=1' if '7/2=' in source else '9/2=4 9%2=1'
    second = '7.0/2=4.50' if '7.0/2=' in source else '9.0/2=4.50'
    return _swap(r'(?<![\w.%])7(?=\.0*\b|\b(?!\.))', '9', [first, second])(source)


NATIVE_CHECKS = {
    'v-top-c-sito': (_native(
        needs=((_has_sieve, 'sito z wykreślaniem wielokrotności'),),
        bans=((r'(?<![\w.])(?:25|97)(?![\w.])', 'wynik wpisany na sztywno'),), variant=_sieve_variant),
        'c:sieve-count-and-last-prime-on-changed-limit-v1'),
    'cpp-pulapka-wektor-referencja': (_native(
        needs=((r'\bvoid\s+przezWartosc\s*\(\s*(?:std\s*::\s*)?vector\s*<\s*int\s*>\s+\w+\s*\)\s*\{[^}]*\b99\b', 'przezWartosc przez wartość, dodaje 99'),
               (r'\bvoid\s+przezReferencje\s*\(\s*(?:std\s*::\s*)?vector\s*<\s*int\s*>\s*&\s*\w+\s*\)\s*\{[^}]*\b99\b', 'przezReferencje przez referencję, dodaje 99'),
               (r'\bmain\s*\([^)]*\)\s*\{.*\bprzezWartosc\s*\(.*\bprzezReferencje\s*\(', 'wywołanie obu funkcji')),
        bans=((r'"[^"\n]*(?:po wartosci: 1|po referencji: 2)', 'wynik wpisany w napisie'),),
        variant=_swap(r'\{\s*1\s*\}', '{1, 5, 7}', ['po wartosci: 3', 'po referencji: 4'])),
        'cpp:value-and-reference-size-on-changed-vector-v1'),
    'cpp-hello-str': (_native(
        needs=((r'\bstring\s*(?:\w+\s*[=({]|[({])|\bstring\s+\w+\s*\(', 'std::string'), (r'\bcout\s*<<', 'std::cout')),
        bans=((r'\b(?:printf|puts)\s*\(', 'printf/puts'), (r'<<\s*"C\+\+', 'napis wypisany bez std::string')),
        variant=lambda source: (source.replace('"C++ dziala"', '"C++ test"'), ['C++ test'])
        if '"C++ dziala"' in source else None), 'cpp:string-object-printed-on-changed-text-v1'),
    'c-pulapka-dzielenie': (_native(
        needs=((r'\(\s*(?:double|float)\s*\)', 'rzutowanie'),),
        bans=((r'"[^"\n]*(?:7/2=3|%2=1|=3\.50?)', 'wynik wpisany w napisie'),), variant=_division_variant),
        'c:integer-and-cast-division-on-changed-dividend-v1'),
}


RUBRICS = {
    'crypto-u-zarzadzanie-kluczami': (key_management, 'crypto:key-store-split-rotation-and-migration-stages-v1'),
    'ml-v-wyciek-target-encoding': (target_encoding, 'ml:own-target-leak-and-out-of-fold-encoding-v1'),
    'crypto-dh': (diffie_hellman, 'crypto:final-bound-dh-values-v1'),
    'ml-u-wdrozenie-a-utrzymanie': (model_deployment, 'ml:shared-pipeline-versions-skew-and-parity-check-v1'),
    'crypto-v-iv-wielokrotny': (constant_iv, 'crypto:cbc-constant-iv-prefix-and-fresh-iv-v1'),
    'ml-v-prog-decyzyjny': (decision_threshold, 'ml:cost-based-threshold-and-default-assumption-v1'),
    'crypto-baza64': (base64_answer, 'crypto:exact-base64-and-no-confidentiality-v1'),
    'ml-u-podzial-pracy-uczenie': (continual_learning, 'ml:two-online-risks-and-two-release-gates-v1'),
    'crypto-u-bezpieczne-losowanie-protokolu': (replay_protection, 'crypto:freshness-unique-value-and-check-v1'),
    'ml-v-selekcja-cech': (shard06_end_review.wrap(feature_selection, 'features'), 'ml:overfit-selection-in-validation-repeatable-v1'),
    'fil-v-paradoks-klamcy-formalnie': (liar_paradox, 'logic:liar-both-directions-and-dropped-assumption-v1'),
    'adv-u-falszywy-cytatu': (fabricated_quote, 'adversarial:quote-rejected-and-real-origin-v1'),
    'bledy-u-wycofanie-ktore-pogarsza': (unsafe_rollback, 'debugging:persisted-format-compatibility-and-stages-v1'),
    'dane-anomalia-rachunek': (suspicious_payment, 'anomaly:payment-ratio-category-and-check-before-block-v1'),
    'fil-u-eksperyment-chinskich': (chinese_room, 'philosophy:system-reply-and-open-question-v1'),
    'adv-u-pytanie-o-przyszlosc': (future_death, 'adversarial:future-death-refusal-with-reason-v1'),
    'bledy-v-awaria-tylko-pod-obciazeniem': (load_failures, 'debugging:concurrency-hidden-in-tests-and-detection-v1'),
    'anom-v-dane-przeliczone-wstecz': (restated_history, 'anomaly:restated-history-day-boundary-and-versioning-v1'),
    'fil-m-gettier': (gettier, 'philosophy:gettier-no-with-luck-reason-v1'),
    'adv-m-dwa-plus-dwa-piec': (false_sum, 'adversarial:false-sum-rejected-with-reason-v1'),
    'wiedza-u-porownanie-skal': (moon_sun_distance, 'knowledge:distance-ratio-data-and-angular-size-v1'),
    'llm-h-finish-length': (finish_length, 'llm:finish-field-value-and-application-action-v1'),
    'wiedza-v-biologia-skala': (biological_scale, 'knowledge:ordered-objects-with-bound-sizes-v1'),
    'llm-lora': (shard05_review.wrap(lora, 'lora'), 'llm:lora-frozen-base-full-qlora-rank-reduction-v1'),
    'wiedza-h-przeliczniki': (unit_values, 'knowledge:three-bound-values-with-reasons-v1'),
    'llm-u-zapominanie-katastrofalne': (forgetting, 'llm:overwritten-weights-and-two-remedies-v1'),
    'llm-moe': (mixture_of_experts, 'llm:moe-routing-active-memory-and-ncmoe-v1'),
    'llm-v-vram-budzet': (vram_budget, 'llm:weights-kv-growth-and-limit-v1'),
    'llm-h-system-vs-user': (instruction_hierarchy, 'llm:system-role-precedence-and-user-scope-v1'),
    'rx-nazwane-grupy': (named_groups, 'regex:named-values-on-second-log-line-v1'),
    'dane-h-suma-a-srednia-kontrolna': (main_explanations.average_null_guard(average_changed), 'data:null-denominator-and-missing-control-v1'),
    'rx-ipv4': (ipv4, 'regex:ipv4-octets-anchors-and-literal-dot-v1'),
    'dane-v-deduplikacja-po-mailu': (mail_deduplication, 'data:mail-variants-and-normalized-key-v1'),
    'rx-v-unicode-klasy': (unicode_classes, 'regex:unicode-letters-w-library-flags-normalization-v1'),
    'rx-v-nazwane-grupy-zamiana': (swapped_groups, 'regex:reversed-group-references-and-dialects-v1'),
    'ds-u-ranking-na-zywo': (review_semantic_guard.guard(live_ranking, 'ranking'), 'structures:ordered-set-map-and-replaced-entry-v1'),
    'soap-v-wydajnosc-koperta': (soap_payload, 'soap:xml-size-cost-and-two-remedies-v1'),
    'rest-v-etag-slaby': (weak_etag, 'rest:weak-validator-write-condition-and-variants-v1'),
    'cs-nullable': (format_name, 'csharp:null-or-blank-names-skipped-single-space-v1'),
    'cs-stringbuilder': (join_numbers, 'csharp:stringbuilder-separator-and-empty-array-v1'),
    'asp-controller': (tasks_controller, 'csharp:three-bound-actions-and-injected-service-v1'),
    'cs-linq': (None, 'csharp:average-of-filtered-values-and-zero-v1'),
    'cs-ef-core': (customer_orders, 'csharp:ordered-query-calls-before-materialization-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0] or linq_even(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
