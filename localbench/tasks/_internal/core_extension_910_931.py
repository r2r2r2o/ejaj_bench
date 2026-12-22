"""Gradery kanału B dla partii core-v1 910–931.

Rubryki tekstowe sprawdzają współwystępowanie pojęć, a nie frazy wzorca. Konfigurację
Terraform ocenia analiza statyczna bloków HCL bez komentarzy.
"""

import re

from localbench.tasks._internal import main_explanations
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts, _together
from localbench.tasks._internal.core_extension_832_859 import _all_or_half, _balanced, _source, _strip
from localbench.tasks._internal.core_extension_860_909 import _count


# ── Liczby: kryptografia ─────────────────────────────────────────────────────

def key_exchange(text, _ref=''):
    body = _concepts(text)
    attack = _has(body, r'posrednik|man[- ]in[- ]the[- ]middle|\bmitm\b|w srodku|posrodku|podszy|\budaw|aktywn\w* (?:przeciwnik|atak|napast|intruz)') or _together(
        body, r'podmien|podstaw|wpi[ea]|wstaw|przechwy', r'wartosc|klucz|kanal|komunik') or _together(
        body, r'nie (?:wiadomo|wie|wiedz|potwierdza|gwarantuje|sprawdza|mowi|daje|zapewnia)|\bbrak|\bbez\b', r'z kim|tozsamo|uwierzyteln|autentyczn')
    repair = _has(body, r'uwierzyteln|certyfikat|\bpki\b|podpis|przypiet|pinning|\bpsk\b|wspoldzielon\w* (?:sekret|hasl|klucz)|odcisk|autentyczn')
    repair &= not _asserts(body, r'(?:certyfikat|uwierzyteln|podpis)\w* nie (?:sa|jest) (?:potrzebn|konieczn)|niczego nie trzeba')
    return _score(aktywny_atak=attack, uwierzytelnienie=repair)


def operation_mode(text, _ref=''):
    body = _concepts(text)
    missing = _has(body, r'integraln|autentyczn|uwierzyteln|nienaruszon') or _together(
        body, r'\bblok', r'niezalezn|osobno|nie (?:wiaze|sa (?:ze soba )?powiazan)|pozycj') or _together(
        body, r'nie (?:pilnuje|sprawdza|wykry|zauwaz|wie\b|ma jak)|\bbrak|dowod|kontrol', r'zmien|zmian|przestaw|poprzestaw|modyf|manip|podmien')
    repair = _has(body, r'\baead\b|\bgcm\b|\bccm\b|\bocb\b|\bsiv\b|poly1305|\bhmac|\b[cg]?mac\b|encrypt[- ]then|kod\w* uwierzyteln|'
                        r'uwierzyteln\w* (?:tryb|szyfr)|(?:szyfr|tryb)\w* (?:z )?uwierzyteln')
    repair &= not _asserts(body, r'wystarczy (?:przejsc na |uzyc |zastosowac )?(?:tryb\w* )?cbc|lancuch\w* (?:blokow )?sam\w* wykry')
    return _score(brak_integralnosci=missing, szyfrowanie_uwierzytelnione=repair)


def signature_scheme(text, _ref=''):
    body = _concepts(text)
    if _asserts(body, r'niczego nie brakuje|nic nie brakuje|wszystko jest poprawne'):
        return 0.0, 'uznano schemat za kompletny'
    good = _together(body, r'skrot|hash|hasz|streszcz|prywatn', r'poprawn|\bdobr|wlasciw|prawidl|slusz|zalet|\bok\b|zgodn|(?<!nie )zgadza|sensown|w porzadku')
    good |= _has(body, r'(?:poprawn|\bdobr|prawidl|slusz)\w*[^\n]{0,20}\n[^\n]*(?:skrot|hash|hasz|prywatn)')
    good &= _has(body, r'skrot|hash|hasz|streszcz') and _has(body, r'prywatn') and not _asserts(
        body, r'bled\w* jest uzycie klucza prywatn|(?:za|)szyfrowac kluczem publicznym')
    gaps = (_has(body, r'dopelnien|padding|\bpss\b|pkcs|ecdsa|ed25519|eddsa|(?:schemat|algorytm|standard)\w* podpis'),
            _has(body, r'kolizj|sha-?(?:2|3|256|384|512)\b|\bmd5\b|sha-?1\b'),
            _has(body, r'certyfikat|\bpki\b|tozsamos|do kogo nalezy|czyj|powiaz\w*[^.;\n]{0,30}klucz|wlasciciel'),
            _has(body, r'kontekst|\bdomen|znacznik\w* czas|przeznaczen|co (?:i kiedy )?podpis|\bnonce|\bdat[aey]\b|powtor'),
            _has(body, r'ochron\w*[^.;\n]{0,20}klucz|\bhsm\b|przechowyw\w*[^.;\n]{0,20}klucz|uniewazn|odwola|\bcrl\b|\bocsp\b'),
            _has(body, r'weryfik|gotow\w* bibliotek'))
    return 0.5 * good + 0.25 * min(sum(gaps), 2), f'poprawne={bool(good)}, braki={sum(gaps)}'


def key_purposes(text, _ref=''):
    body = _concepts(text)
    purposes = _count(body, r'kopi|backup|archiw', r'\blog(?:i|ow|ach|om|u)?\b|dziennik', r'\bbaz|\bdan[eya]\b|danych|produkc',
                      r'transmis|tranzyt|przesyl|\bsesj', r'\btoken|podpis|eksport')
    split = purposes >= 2 and _has(body, r'osobn|odrebn|oddzieln|podzi|podziel|rozdziel|wlasn\w* klucz|inny klucz|klucz\w* (?:na|per|dla) |\bk_\w+[^\n]*\n[^\n]*\bk_\w+')
    split &= not _asserts(body, r'jeden (?:wspolny )?klucz (?:jest najlepsz|wystarcz)')
    effects = _count(body, r'wyciek|ujawn|kompromit|skradz|przejec|przejm|odslan', r'uprawn|dostep|\bkrag', r'rotac|przeszyfr|\bwymian|\bwymien',
                     r'retencj|skasow|zniszcz|usuni|okres\w* (?:zycia|przechow)', r'audyt|rozliczaln|sledzen')
    if _asserts(body, r'(?:niczego|nic) (?:jednak )?(?:sie )?nie psuje|jeden (?:wspolny )?klucz jest najlepsz'):
        effects = 0
    return 0.5 * split + 0.25 * min(effects, 2), f'podzial={bool(split)}, skutki={effects}'


# ── Logika ───────────────────────────────────────────────────────────────────

def three_parents(text, _ref=''):
    body = _concepts(text)
    rejected = _has(body, r'niemozliw|nie (?:jest )?(?:to )?(?:da sie|mozna|mozliw|moze|moga|istnieje|zgadza|ma (?:takiej|mozliw|miejsca))|\bnie (?:sie )?sumuj|poltora|nieprawd|falszyw|'
                          r'\bbled|\bblad|sprzeczn|wyklucz|niepoprawn|tylko dw')
    rejected &= not _asserts(body, r'jest to mozliwe|to jest mozliwe|\bto mozliwe|kazd\w*[^.;\n]{0,40}(?:przekazuje|daje|wnosi) (?:po )?50\s*%')
    reason = _has(body, r'\b150\b|\b100\s*%|\b(?:dwoje|dwojga|dwoch|dwie|dwa|dwom)\b|po polowie|polow\w* (?:od|z|pochodzi)|polow\w*[^.;\n]{0,30}(?:matk|ojc)|\b23\b|matk\w*[^.\n]{0,40}\bojc')
    if not rejected or _has(body, r'pytanie jest (?:zle|bledn|bez sensu)') and not reason:
        return 0.0, 'brak odrzucenia założenia'
    return 0.25 + 0.75 * reason, f'odrzucenie=True, powod={reason}'


def repair_script(text, _ref=''):
    body = _concepts(text)
    wrong = r'(?:\bzly|\bzla|\bzle|\bzlym|\binny|\binnym|\binnego|niewlasciw|nie ten|\bbledn|pomyl)'
    target = _has(body, rf'{wrong}\w*[^.;\n]{{0,30}}(?:rekord|wiersz|obiekt|\bcel|warun|\bdan)|(?:rekord|wiersz|obiekt|\bcel|warun)\w*[^.;\n]{{0,30}}{wrong}|'
                        r'objaw|nie napraw|(?:zmien|usun|skasow|wylacz|wycisz)\w*[^.;\n]{0,30}(?:alert|flag)|tylko[^.;\n]{0,20}(?:flag|alert|znacznik)|cos innego')
    effect = _together(body, r'\bok\b|komunikat|alert|\bcisz|liczb|skut|efekt|\bdan[eya]\b|danych|wynik|problem',
                       r'nie (?:sprawdz|zweryf|oznacz|dowod|znacz|potwierdz|wynika|mowi|wiadomo)|\bbrak|nikt|niezalez|weryfik|sprawdz|uznan|kontroln|po zmianie|zamiast')
    execution = _has(body, r'dry[- ]?run|na sucho|podglad|\bselect\b|bez zapisu|probn|kopi|backup|snapshot|transakc|rollback|oczekiwan\w* liczb|'
                           r'(?:sprawdz|potwierdz|zweryfik)\w*[^.;\n]{0,25}(?:\bcel|warun|kryter|identyfik|rekord)')
    execution &= not _asserts(body, r'bez warunku|dla wszystkich rekordow|uruchomic go ponownie')
    return _score(cel=target, skutek=effect, wykonanie=execution)


def aggregation_artifact(text, _ref=''):
    body = _concepts(text)
    source = _together(body, r'artefakt|agregac|agregat|usredni|\bokn|\bokien|potok|publikac|resampl|przetwarzan|sposob\w* liczenia',
                       r'zrodl|przyczyn|artefakt|granic|sposob|wynika|powsta|sztuczn|wytwa|\bblad|wspoln|tworzy|generuj')
    source &= not _asserts(body, r'zrodlem jest wzrost ruchu|winny jest model')
    check = _together(body, r'surow|minutow|probk|\bokn|\bokien|metryk|agregat', r'porown|sprawdz|przelicz|przesun|odtworz|widoczn|widac|\bslad|zweryfik|potwierdz|krocz|rzadko|policz')
    check &= not _asserts(body, r'ignorowac (?:wszystkie )?alarm|podniesc prog')
    return _score(zrodlo=source, rozroznienie=check)


def level_shift(text, _ref=''):
    body = _concepts(text)
    day = _has(body, r'\b(?:dzien|dnia|dniu|dniem|pozycj\w*|obserwacj\w*)\s*(?:nr\.?\s*|numer\s*|#)?(?:9\b(?![.,]\d)|dziewiat)|\b(?:9\.?|9-t\w+|dziewiat\w*)\s*(?:dzien|dnia|dniu|dniem|pozycj|obserwacj)')
    if not day:
        return 0.0, 'początek zmiany to dzień 9'
    kind = _has(body, r'level shift|(?:zmian|przesuni|skok|przeskok)\w*[^.;\n]{0,25}poziom|poziom\w*[^.;\n]{0,20}(?:przesun|zmien|skocz|skok)|change[- ]?point|'
                      r'structural break|zalaman\w* struktur|now\w* (?:\w+ )?(?:poziom|lini\w* baz)')
    single = _together(body, r'outlier|odstaj|pojedyncz|jednoraz|punktow', r'utrzym|kolejn|nie wrac|nie wroc|trwal|pozosta|pozniejsz|nastepn|wszystk|bylby|bylaby|gdyby|powrot|\bjeden\b|\bjedn(?:ego|ej)\b')
    single &= not _asserts(body, r'jest to pojedynczy outlier|wracaja do normy')
    trend = _together(body, r'\btrend', r'stopniow|nagl|\bskok|skacz|skocz|z dnia na dzien|plask|stabiln|nie rosn|powol|systematyczn|gwaltown|ciagl|jednym kroku|krok po kroku')
    trend &= not _asserts(body, r'(?:rozpoczyna|zaczyna|jest to|(?<!gdyby )\bto(?! byl)) (?:sie )?(?:\w+ )?trend')
    return _score(typ=kind, nie_outlier=single, nie_trend=trend)


# ── Język: LLM ───────────────────────────────────────────────────────────────

def rag_evaluation(text, _ref=''):
    body = _concepts(text)
    retriever = _together(body, r'retriev|wyszukiw|pobran|pobier|embedding', r'recall|hit[- ]?rate|\bmrr\b|ndcg|precision|precyzj|trafnos|oznaczon|'
                          r'(?:wlasciw|poprawn|zlot)\w* (?:fragment|dokument)')
    fixed = r'idealn|wlasciw|poprawn|zlot|\bten sam|\btym sam|\btych sam|\bte sam|\bstal|zamroz|recznie|na sztywno|podan|oracle|wzorcow|referencyjn'
    generator = _together(body, r'generator|generac|odpowied|\bllm\b|\bmodel', fixed, r'konteks[tc]|fragment|dokument|zrodl') or _together(
        body, r'generator|generac|odpowied', r'faithful|wiernos|grounded|ugruntow|zgodnosc\w*[^.;\n]{0,30}(?:zrodl|konteks[tc])')
    generator &= not _asserts(body, r'generatora nie trzeba')
    pitfall = _together(body, r'pulapk|\bblad|\bbled|unik|nie (?:wolno|nalezy|mozna|wniosk|porown|myl|zaklad|przypis|oznacza)|\bmyln|falszyw|pozorn',
                        r'koncow|calosc|end[- ]to[- ]end|sredni|podobienst|cosin|jednoczes|korelac|przyczyn|halucyn|plynn|pozorn|\bwin|zawini|retriev|wyszukiw|generator|chunk|podzial|wniosk|metryk')
    return _score(retriever=retriever, generator=generator, pulapka=pitfall)


def tool_selection(text, _ref=''):
    body = _concepts(text)
    diagnosis = _together(body, r'intencj|klasyfik|rozpozna|wybor|wybier|decyz|routing|dobor|granic|rozrozn|odrozn',
                          r'\bbled|\bblad|\bzle|slab|\bmyl|pomyl|niejednozn|niejasn|\bnie (?:rozpozna|odrozn|rozrozn|wie|mowi|potrafi|ma)|problem|lezy|pokryw|naklad|niepewn|trudn')
    remedies = _count(body, r'router|routing|rutow|klasyfikator|osobn\w* krok|dwuetap|dwustopn', r'tool_choice|wymus|\bregul\w* (?:determinist|przed)|heuryst|wyrazen\w* regularn',
                      r'few[- ]?shot|przyklad|demonstr|\bpar\b[^.;\n]{0,30}(?:pytan|narzedz)', r'ewaluac|\btest|benchmark|macierz\w* pomyl|\bmierz|zmierz|metryk|monitor',
                      r'dopyt|doprecyz|(?:prog|nisk)\w* pewnos|pewnosc\w* wyboru', r'fine[- ]?tun|dostro|dotren|(?:lepsz|inny|wieksz|mocniejsz)\w* model|wymien\w*[^.;\n]{0,15}model',
                      r'kryteri|kiedy (?:nie )?(?:uzy|stosow|wybra|siegn)|(?:instrukcj|zasad|regul)\w* wyboru', r'uzasadn|krok po kroku|chain[- ]of|rozumowan|najpierw (?:nazw|okresl|napis)',
                      r'walidac|(?:weryfik|sprawdz)\w*[^.;\n]{0,30}(?:wybor|wybran|narzedz|argument)|fallback|ponow\w* (?:prob|wybor)|drug\w* narzedz', r'temperatur')
    score = 0.25 * diagnosis + 0.25 * min(remedies, 3)
    false = _asserts(body, r'opisy (?:narzedzi )?sa (?:niejasn|zle|nieprecyz|bledn)|nic nie trzeba zmieniac|normalny poziom')
    return (min(score, 0.5) if false else score), f'diagnoza={diagnosis}, srodki={remedies}, falsz={false}'


def inflated_benchmarks(text, _ref=''):
    body = _concepts(text)
    phenomena = _count(body, r'kontamin|wyciek|skazen|(?:zadan|pytan|test)\w*[^.;\n]{0,60}(?:trening|korpus|uczac|uczeni)|zapamieta',
                       r'overfit|przeucz|\bstroj|dostroj|dostraj|dopasow|pod (?:test|benchmark|konkretn)|goodhart',
                       r'cherry|(?:publik|raport|podaj|podaw|wybier|wybor|pokaz|chwal)\w*[^.;\n]{0,40}(?:najlepsz|korzystn)|najlepsz\w* z\b|selektywn',
                       r'\bmal\w* (?:prob|liczb|zestaw|zbior)|wariancj|\bszum|losowos|niepewnos', r'sedzi|model\w* oceniaj|poblazl|llm-as|ocenian\w* przez',
                       r'few[- ]?shot|(?:format|szablon|tresc|dobor|dobier)\w*[^.;\n]{0,20}prompt|prompt\w*[^.;\n]{0,30}(?:dobier|dobran|dopraco|optymal)',
                       r'nasyc|zbyt latw|zgadyw|zgadn|wielokrotnego wyboru|nie (?:odzwierciedl|oddaj)|waski')
    counter = _has(body, r'prywatn|(?:wlasn|now|swiez|izolowan|unikaln)\w*[^.;\n]{0,25}(?:zadan|pytan|zestaw|zbior|test)|nieopublik|\bseed|\bziarn|temperatur\w*[^.;\n]{0,6}\b0\b|'
                         r'\bsredni|przebieg|wszystki\w* wynik|przedzial\w* ufn|powtorz|powtarza|held-?out|(?:ustal|zamroz|staly|jeden)\w*[^.;\n]{0,15}prompt')
    counter &= not _asserts(body, r'tych samych publicznych|nie sa zawyzone|zapisac najlepszy')
    return 0.25 * min(phenomena, 3) + 0.25 * counter, f'zjawiska={phenomena}, przeciwdzialanie={counter}'


def nucleus_set(text, _ref=''):
    """Zbiór z ostatniej deklaracji; bez A, B, C uzasadnienie nie liczy się."""
    body = _text(text)
    found = re.findall(r'\bzbior\w*\s*[:=]\s*[{(\[]?\s*([a-d](?:\s*(?:,|\bi\b|\boraz\b|\+)\s*[a-d]\b)*)(?![a-z])', body)
    chosen = re.findall(r'\b[a-d]\b', found[-1]) if found else []
    if sorted(chosen) != ['a', 'b', 'c']:
        return 0.0, f'zbior={chosen}'
    reason = _has(body, r'(?<!\d)0[.,](?:950?|80?)(?!\d)|\b(?:95|80)\s*%')
    return 0.5 + 0.5 * reason, f'zbior=ABC, uzasadnienie={reason}'


# ── Struktury ────────────────────────────────────────────────────────────────

def memory_locality(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'\bcache|podreczn|lokalnos|chybie|prefetch|\bl[123]\b|skacz\w*[^.;\n]{0,20}wskaznik') or _together(body, r'pamie', r'obok siebie|ciagl|rozrzuc|rozprosz|rozsian|sekwenc')
    exception = _together(body, r'\blist|wskaznik|drzew|\bwez[el]|mniej oczywist|odwrotn|struktur|tablic|wybor|wariant',
                          r'\bgdy|jesli|jezeli|kiedy|dopiero|\bprzy\b|oplaca|wygryw|lepsz',
                          r'wstaw|usuw|usun|przesuw|przesun|przenos|realok|adres|stabiln|referenc|uchwyt|duz\w*[^.;\n]{0,30}(?:element|obiekt|rekord|\bdan)|laczen|rozmiar|\bmal\w* (?:dan|zbior|n\b)|'
                          r'losow|wyszukiw|kolejnosc|rownoleg|modyfik')
    exception &= not _asserts(body, r'(?:jest|bedzie) zawsze (?:lepsz|szybsz)|zawsze nalezy|nie ma sytuacji')
    return _score(pamiec_podreczna=cause, kiedy_odwrotnie=exception)


def soap_style(text, _ref=''):
    """Polecenie nie wymienia SOAP, więc wystarcza też ogólny kontrakt lub schemat komunikatu."""
    body = _concepts(text)
    decides = _has(body, r'\bstyl|\brpc\b|\bdocument\b|\bliteral\b|\bencoded\b|przestrzen\w* nazw|namespace|kwalifik|elementformdefault|soapaction') or _together(
        body, r'decyd|interpret|zalez|okresla', r'kontrakt|schemat|serializ|\bwsdl')
    decides &= not _asserts(body, r'licza sie tylko nazwy pol')
    repair = _together(body, r'kontrakt|\bwsdl|\bxsd\b|schemat|\bstyl|ws-i|basic profile|przestrzen\w* nazw|namespace|\bxml|kopert',
                       r'wspoln|\bt\w{1,3} sam|jednakow|uzgod|ujednol|wygener|ustaw|przyj|porown|walid|sprawdz|dopasow|zgodn|jawn')
    repair &= not _asserts(body, r'wylacz\w* walidac|ignoruj\w* nieznan')
    return _score(co_decyduje=decides, zgodnosc=repair)


def rest_versioning(text, _ref=''):
    body = _concepts(text)
    ways = _count(body, r'sciez[kc]|/v\d|\bur[li]\b|\badres', r'naglow|header|\baccept|content-type|typ\w* (?:nosnik|medi|mime)', r'parametr|query|\?v')
    compared = ways >= 2 and _together(body, r'sciez[kc]|/v\d|\bur[li]\b|naglow|parametr|\baccept|typ\w* (?:nosnik|medi)',
                                       r'\bprost|najprost|\blatw|trudn|widoczn|\bczyst|cache|\bwad|zalet|\bplus|\bminus|\blecz|\bale\b|routing|zasmiec|czytel|powiel|staly adres|natomiast')
    plan = _count(body, r'wycof|deprec|sunset|wygas|wylaczeni|\btermin', r'przejsciow|rownoleg|obie wersj|obu wersj|dwie wersj|dwoch wersj|obok siebie|jednoczesn|star\w* wersj\w*[^.;\n]{0,25}(?:zyj|dzial)',
                  r'migrac|dokumentac|changelog|przewodnik|komunikac|poinform|powiadom', r'monitor|pomiar|metryk|kto (?:jeszcze )?(?:uzywa|korzysta)|statystyk',
                  r'\btest\w* (?:kontrakt|zgodn|regres)|kontrakt', r'zgodnos\w* wstecz')
    if _asserts(body, r'nic nie trzeba planowac|w dniu wdrozenia nowej'):
        plan = 0
    return 0.25 * (ways >= 2) + 0.25 * compared + 0.25 * min(plan, 2), f'sposoby={ways}, porownanie={compared}, plan={plan}'


def shared_structure(text, _ref=''):
    body = _concepts(text)
    ways = _count(body, r'blokad|mutex|\block\b|krytyczn|semafor|synchronized|\bzam(?:ek|k)', r'kolekcj\w* wspolbiezn|concurrent|segment|shard|partycj|drobnoziarn|kubelk',
                  r'niemutow|niezmienn|copy[- ]on|kopiow\w* przy|kopi[aei]\b', r'kolejk|wlascici|\baktor|komunikat|(?:jed(?:en|nego|nemu|nym)|pojedyncz\w*) wat', r'atomow|\bcas\b|lock-?free|bez blokad',
                  r'czytelni|rwlock|read-?write|pisarz')
    costs = sum(_has(part, r'\bkoszt|spad|wolniej|\bwoln|opozni|narzut|pamiec|\bczeka|waskie gardl|trudn|zlozon|rywaliz|kontenc|przepustow|zaglodz|zakleszcz|ogranicza|skompl')
                for part in re.split(r'(?<=[.!?;])\s+|\n+', body))
    return 0.25 * min(ways, 2) + 0.25 * min(costs, 2) * (ways > 0), f'sposoby={ways}, koszty={costs}'


# ── Wykonanie: Terraform ─────────────────────────────────────────────────────

def _blocks(code, header):
    return [(match, _balanced(code, match.end() - 1)[0]) for match in re.finditer(header + r'\s*\{', code)]


def s3_bucket(text, _ref=''):
    """Bucket nazwany zmienną; wersjonowanie, szyfrowanie i wyjście odwołują się do tego bucketu."""
    code = _strip(_source(text), r'//|\#')
    bucket = _blocks(code, r'\bresource\s+"aws_s3_bucket"\s+"(\w[\w-]*)"')
    if len(bucket) != 1:
        return 0.0, 'wymagany jeden zasób aws_s3_bucket'
    name, body = bucket[0][0][1], bucket[0][1]
    defaults = {match[1]: re.search(r'\bdefault\s*=\s*"([^"]*)"', inner) for match, inner in _blocks(code, r'\bvariable\s+"([\w-]+)"')}
    used = re.search(r'(?m)^\s*bucket\s*=\s*"?(?:\$\{)?\s*var\.([\w-]+)', body)
    default = defaults.get(used[1]) if used else None
    own = rf'(?:aws_s3_bucket\.{re.escape(name)}\.(?:id|bucket)\b' + (rf'|var\.{re.escape(used[1])}\b)' if used else ')')

    def attached(resource):
        return [inner for _, inner in _blocks(code, rf'\bresource\s+"{resource}"\s+"[\w-]+"') if re.search(rf'(?m)^\s*bucket\s*=\s*"?(?:\$\{{)?\s*{own}', inner)]

    versioned = any(re.search(r'\bstatus\s*=\s*"Enabled"', inner) for inner in attached('aws_s3_bucket_versioning')) or any(
        re.search(r'\benabled\s*=\s*true\b', inner) for _, inner in _blocks(body, r'\bversioning'))
    encrypted = [*attached('aws_s3_bucket_server_side_encryption_configuration'), *(inner for _, inner in _blocks(body, r'\bserver_side_encryption_configuration'))]
    return _all_or_half(
        nazwa=default and default[1] == 'acme-reports-2026', wersjonowanie=versioned,
        szyfrowanie=any(re.search(r'\bsse_algorithm\s*=\s*"AES256"', inner) for inner in encrypted),
        wyjscie=any(re.search(rf'\bvalue\s*=\s*"?(?:\$\{{)?\s*{own}', inner) for _, inner in _blocks(code, r'\boutput\s+"[\w-]+"')))


RUBRICS = {
    'crypto-v-wymiana-klucza': (key_exchange, 'crypto:active-attack-and-authenticated-exchange-v1'),
    'crypto-v-tryb-operacji': (operation_mode, 'crypto:missing-integrity-and-authenticated-encryption-v1'),
    'crypto-v-podpis-a-hash': (signature_scheme, 'crypto:signed-hash-correct-parts-and-two-gaps-v1'),
    'crypto-u-para-kluczy-aplikacji': (key_purposes, 'crypto:keys-by-purpose-and-two-sharing-effects-v1'),
    'adv-v-trzech-rodzicow': (three_parents, 'adversarial:three-halves-rejected-with-reason-v1'),
    'bledy-v-komenda-na-zlym-obiekcie': (repair_script, 'debugging:wrong-target-unverified-effect-and-safe-run-v1'),
    'anom-u-anomalia-z-agregacji': (main_explanations.historical_claim_guard(aggregation_artifact, 'aggregation'),
                                    'anomaly:aggregation-artifact-and-raw-data-check-v1'),
    'anomalie-skok-poziomu': (level_shift, 'anomaly:day-nine-level-shift-not-outlier-not-trend-v1'),
    'llm-u-rag-ewaluacja': (rag_evaluation, 'llm:retriever-generator-separate-and-pitfall-v1'),
    'llm-v-tool-calling': (tool_selection, 'llm:tool-choice-diagnosis-and-three-remedies-v1'),
    'llm-ewaluacja': (inflated_benchmarks, 'llm:three-inflation-causes-and-countermeasure-v1'),
    'llm-top-k-nucleus': (nucleus_set, 'llm:nucleus-prefix-with-cumulative-reason-v1'),
    'ds-v-lokalnosc-pamieci': (memory_locality, 'structures:cache-locality-and-reverse-case-v1'),
    'soap-v-styl-kodowania': (soap_style, 'soap:style-or-namespace-and-shared-contract-v1'),
    'rest-h-wersjonowanie': (rest_versioning, 'rest:compared-version-placement-and-retirement-plan-v1'),
    'ds-u-wspolbieznosc-struktur': (shared_structure, 'structures:two-synchronization-ways-with-costs-v1'),
    'tf-module-inputs': (None, 'terraform:exact-list-and-non-empty-interpolated-messages-v2'),
    'tf-s3-bucket': (s3_bucket, 'terraform:named-bucket-bound-versioning-sse-output-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            task.evaluator = _guard(_exclude_prompt(details[0] or task.evaluator, task.prompt), task.evaluator)
