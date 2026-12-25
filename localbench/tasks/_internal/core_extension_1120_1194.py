"""Gradery kanału B dla partii core-v1 1120–1194.

Rubryki tekstowe sprawdzają sens odpowiedzi, a nie frazy wzorca. Programy w Javie i Kotlinie
oraz zapytania PostgreSQL są uruchamiane w izolacji, a potem jeszcze raz na zmienionych
danych, więc wynik wpisany na sztywno nie przechodzi.
"""

import re

from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts
from localbench.tasks._internal.core_extension_832_859 import _native, _swap
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.core_extension_932_981 import _sentences
from localbench.tasks._internal.core_extension_982_1031 import _adjacent
from localbench.tasks._internal.core_extension_1045_1119 import _kotlin, _postgres, _replace
from localbench.util import fold_diacritics


def _number(value):
    return float(value.replace(',', '.'))


# ── Liczby ───────────────────────────────────────────────────────────────────

def private_endpoint(text, _ref=''):
    body = _concepts(text)
    endpoint = _has(body, r'private endpoint|private link|prywatn\w* (?:punkt|endpoint|lacz)|punkt\w* koncow') and not _has(
        body, r'(?:punkt\w* koncow|private endpoint)[^.;\n]{0,70}(?:nie (?:sa|jest) (?:\w+ ){0,3}potrzebn|zbedn)')
    name = _has(body, r'\bdns\b|privatelink') and _has(body, r'\bstref|\bzon[ey]|\brekord|przekazywan|forward')
    name &= not _asserts(body, r'dns nie ma|nazw\w* (?:niczego )?nie trzeba|w nazwach niczego|w publicznej strefie dns')
    return _score(prywatny_punkt=endpoint, nazwa_na_adres_prywatny=name)


def left_to_right_division(text, _ref=''):
    body = _concepts(text)
    results = re.findall(r'\bwynik\w*\W{0,6}(\d+(?:[.,]\d+)?)', body)
    if not results or _number(results[0]) != 9:
        return 0.0, f'pierwszy wynik: {results[:1]}'
    grouped = _has(body, r'mianownik|dzielnik|nawias|kresk|ulamk|\\frac|zgrup|calosc|jedn\w* (?:wyrazen|czynnik)|\[') and _has(
        body, r'(?:=|\b(?:wynik\w*|daje|da|dostaj\w*|otrzym\w*|wychodzi|wyszl\w*|na|rowna?|to|wynosi\w*))\s*(?:6\s*[/÷:]\s*\(?6\)?\s*=\s*)?1(?![\d.,]*\d|\s*\+)|mianownik\w*[^.;\n]{0,20}\b1\b')
    grouped &= not _asserts(body, r'wynik sie nie zmienia|nadal wynosi 9')
    return _score(wynik=True, zgrupowany_mianownik=grouped)


def gamblers_ruin(text, _ref=''):
    body = _concepts(text)
    value = _has(body, r'(?<![\d,.])(?:0[.,]1(?:1[89]\d*|2)|1(?:1[.,][89]\d*|2(?:[.,]0)?)\s*(?:%|proc))')
    value &= not _asserts(body, r'(?:szans\w*|prawdopodobienstw\w*|wygran\w*)\b(?! (?:przegr|porazk|ruin|bankr|strat))[^.;\n]{0,25}(?:wynosi|to|=)\s*(?:okolo |ok |≈ ?)?(?:50|45|88)\s*%')
    start = _has(body, r'wykladni|\bpoteg|\br\^|\)\^|\^i\b|\^\(?1?\d|geometryczn|rekuren|kumuluj|mnozy|czynnik') and _has(
        body, r'kapital|start|zlotowk|\bi\b|bufor')
    start &= not _asserts(body, r'kapital\w*[^.;\n]{0,40}nie (?:ma znaczenia|zmienia|wplywa)')
    return _score(prawdopodobienstwo=value, wplyw_kapitalu=start)


def summer_correlation(text, _ref=''):
    body = _concepts(text)
    common = _has(body, r'temperatur|\bupal|goraco?|\bpogod|\bsezon|por\w* roku|\bciepl') and not _asserts(body, r'lody powoduja utoniecia,? bo')
    unknown = _has(body, r'nie (?:da sie|mozna|wynika|wiadomo|wyznacza|mowi|okresla|znamy|przesadza|gwarantuj|pozwala|musi|daje|determinuj|jest mozliw|sposob|przenosi|informuj)|bez (?:\w+ )?danych|trzeba (?:ja )?(?:\w+ )?(?:policz|oblicz)|zalezy od')
    unknown &= _has(body, r'korelac|wspolczynnik|\blat[oay]\b|letni|\br\b')
    unknown &= not _asserts(body, r'(?:tez |rowniez |takze )?wyniesie (?:tez |rowniez )?(?:okolo )?0[.,]9|musi (?:byc|wynosic)|bedzie (?:taka sama|rowna)|rowniez wynosi')
    return _score(zmienna_zaklocajaca=common, letnia_nieznana=unknown)


def reversed_inverse(text, _ref=''):
    body = _concepts(text)
    flat = re.sub(r'[\s·*×(){}$,\\]|cdot', '', body.replace('⁻¹', '^-1').replace('−', '-'))
    formula = 'b^-1a^-1' in flat and not _has(flat, r'ab\^-1=a\^-1b\^-1|a\^-1b\^-1=b\^-1a\^-1')
    formula &= not _asserts(body, r'kolejnosc jest obojetna|(?<!nie )jest przemienne')
    example = _has((text or '').replace(' ', ''), r'\[\[|matrix|\[-?\d|\|-?\d') or _has(body, r'macierz\w* (?:diagonaln|przesuniec|obrot|scinani)')
    reason = _has(body, r'przemien|komut|\blaczn|jednostkow|tozsamos|skrac|skroc|\bznos|cofa|cofn|odkrec|przestawi|\baa⁻¹|= ?i\b|=\s*e\b|ostatni') and not _has(body, r'nie jest laczn')
    return _score(wzor=formula, przyklad_2x2=example, uzasadnienie=reason and formula)


def prime_factors(text, _ref=''):
    labelled = re.findall(r'(?i)rozk[łl]ad\W{0,6}:?\W{0,6}(\d[^\n]*)', text or '')
    products = re.findall(r'\d+\s*(?:\^\s*\{?2\}?|²)?(?:\s*(?:×|x|\*|·|\\cdot|\\times)\s*\d+\s*(?:\^\s*\{?2\}?|²)?)+', re.sub(r'\*\*', '', labelled[-1] if labelled else text or ''))
    if not products:
        return 0.0, 'brak rozkładu'
    factors = []
    for value, power in re.findall(r'(\d+)\s*(\^\s*\{?2\}?|²)?(?=\D|$)', products[-1]):
        factors += [int(value)] * (2 if power else 1)
    return float(factors == [3, 3, 3607, 3803]), f'czynniki: {factors}'


def poisson_two(text, _ref=''):
    body = _text(text)
    body = re.sub(r'\b(?:nie (?:jest to|wynosi|jest|to)|(?:niepoprawn|bledn|falszyw)\w* wynik(?: to|:)?)\s*\d+[.,]?\d*', '', body)
    values = [_number(v) * (0.01 if percent else 1) for v, percent in re.findall(r'(?:=|≈|~|:|\bto|wynosi|okolo)\s*(\d+(?:[.,]\d+)?)\s*(%)?', body)]
    return float(bool(values) and abs(values[-1] - 0.224) <= 0.0006), f'wartości: {values[-3:]}'


def central_limit(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'dokladnie normaln|(?:dziala|sprawdza sie) (?:tak samo|rownie) dobrze|zawsze rown|kazda (?:duza )?proba (?:danych )?ma|(?:oznacza|to) median')
    limit = _has(body, r'sredni|\bsum\w*') and _has(body, r'normaln|gauss') and _has(
        body, r'zbliz|\bdazy|przybli|zbiez|zbieg|upodabnia|staje sie|coraz bardziej|asymptot|przypomina|w granicy')
    mean = _has(body, r'rozklad\w* (?:\w+ ){0,2}sredni|sredni\w*[^.;\n]{0,80}(?:rozklad|blad|odchylen|normaln|dazy)|blad\w* standard')
    small = _has(body, r'(?:\bmal|niewielk|kilku|krotk)\w*[^.;\n]{0,140}(?:\bnie|\bmoze|\bbywa|\bslab|\bzl[aey]|ostroz|studenta|rozklad\w* t\b|bootstrap|nieparametr|niewystarcz|mylac|zawodz|zawodn|niedoklad|ryzyk|watpliw|gorsz)|(?:zawodz|zawies|niedokladn|ostroz)\w*[^.;\n]{0,80}\bmal')
    score, detail = _score(tresc_twierdzenia=limit and not wrong, rozklad_sredniej=mean and not wrong, male_proby=small and not wrong)
    count = len(_sentences(re.sub(r'\bok\b\.?|\bnp\b\.?', '', body)))
    return min(score, 1 if count <= 4 else 0.75), f'{detail}, zdania={count}'


def mean_per_customer(text, _ref=''):
    body = _concepts(text)
    client = r'(?:klient|osob|kupujac)'
    sale = r'(?:transakc|paragon|zakup|zamowien|koszyk|rachunk|wizyt|sprzedaz\w* jednostk)'
    first = _has(body, rf'\b120[^\d.;\n]{{0,90}}{client}|{client}\w*[^\d.;\n]{{0,30}}\b120|(?m:^)[^\n]{{0,20}}\bna (?:\w+ )?{client}[^\n]{{0,60}}\b120') and _has(
        body, rf'\b45[^\d.;\n]{{0,90}}{sale}|{sale}\w*[^\d.;\n]{{0,30}}\b45|(?m:^)[^\n]{{0,20}}\bna (?:\w+ )?{sale}[^\n]{{0,60}}\b45')
    swapped = _has(body, rf'\b120[^\d.;\n]{{0,40}}(?:na|przez liczbe) {sale}|(?<![:/] )\b45[^\d.;\n]{{0,25}}(?:na|przez liczbe) {client}')
    chosen = _has(body, rf'(?:wlasciw|odpowiad|odpowiedz|poprawn|uzy[cwj]|wybier|nalezy|{client}|pytani)\w*[^\d.;\n]{{0,90}}\b120|\b120[^\d.;\n]{{0,60}}(?:wlasciw|odpowiad|odpowiedz|poprawn)|\b120(?:(?!\bnie\b)[^\d.;\n]){{0,20}}pytanie dotyczy {client}')
    chosen &= not _has(body, r'(?:wlasciw|lepsz|poprawn|odpowied)\w*(?:(?!transakc|paragon|koszyk|zakup|rachun|\bnie\b)[^\d.;\n]){0,60}\b45|\b120[^\d.;\n]{0,15}nie odpowiada|\b45[^\d.;\n]{0,15}(?:jest )?(?:wlasciw|lepsz)|wydaje srednio 45|srednia z obu|82[.,]5')
    return _score(dwa_mianowniki=first and not swapped, wybor_120=chosen)


def matrix_chain(previous):
    """Oba koszty, przyczyna i zasada; zamianę kosztów wykrywa nadal dotychczasowy grader."""
    def evaluate(text, reference=''):
        body = re.sub(r'(?<=\d)[ .\u00a0\u202f](?=\d{3}(?!\d))', '', _concepts(text))
        cheap, dear = r'\b75000\b|\b75 ?tys', r'\b7500000\b|\b7[.,]5 ?(?:mln|mil|m\b|[·×] ?10)'
        swapped = 'zamienione koszty=True' in previous(text, reference)[1] or _has(
            body, rf'od lewej[^.;\n]{{0,60}}(?:{dear})[^.;\n]{{0,40}}od prawej|od prawej[^.;\n]{{0,60}}(?:{cheap})')
        costs = _has(body, cheap) and _has(body, dear) and not swapped
        cause = _has(body, r'\blaczn|nawias|posredni|grupowan') and not _asserts(body, r'(?<!nie )jest przemienne|zamieniac czynniki')
        rule = _has(body, r'najmniejsz|najtans|\btansz|minimal|minimum|porown|programowani\w* dynam|dynamic|optymaln|najnizsz') and not _asserts(
            body, r'zawsze (?:nalezy )?mnoz\w* od|najtansze dla kazdego|kolejnosc nie ma znaczenia')
        score, detail = _score(koszty=costs, przyczyna=cause, zasada=rule)
        return min(score, 0.5 if swapped else 1), detail
    return evaluate


def _rate(row, who):
    """Pierwszy ułamek albo procent po nazwie grupy, jako liczba 0–1."""
    match = re.search(who + r'\w*[^\d\n]{0,12}(\d+(?:[.,]\d+)?)\s*(%|/\s*(\d+)|\\?%)?', row)
    if not match:
        return None
    value = _number(match[1])
    return value / float(match[3]) if match[3] else value / 100 if value > 1 or match[2] else value


def admission_rates(text, _ref=''):
    body = re.sub(r'\\(?:d?frac)\{(\d+)\}\{(\d+)\}', r'\1/\2', _concepts(text))
    rows = {}
    for label, pattern in (('a', r'(?:kierunek )?a'), ('b', r'(?:kierunek )?b'), ('l', r'(?:lacznie|razem|ogolem)')):
        found = [m[0] for m in re.finditer(rf'(?:^|(?<=[\n.|;] )|(?<=\n)|\bna )[^\w\n]*{pattern}\b[^\n]*?(?=\bna b\b|\blacznie\b|\n|$)', body) if 'mezczyzn' in m[0] and 'kobiet' in m[0] and re.search(r'\d', m[0])]
        rows[label] = (_rate(found[0], 'mezczyzn'), _rate(found[0], 'kobiet')) if found else (None, None)
    if rows['l'] == (None, None) and _has(body, r'lacznie[^.;\n]{0,20}remis[^.;\n]{0,10}43[.,]3'):
        rows['l'] = (0.4333, 0.4333)
    expected = {'a': (0.6, 0.5), 'b': (0.1, 0.4), 'l': (0.4333, 0.4333)}
    rates = all(v is not None and abs(v - e) <= 0.006 for k in expected for v, e in zip(rows[k], expected[k]))
    favour = r'(?:faworyz|przewaz|sprzyj|korzyst|lepsz|wyzsz|przewag|preferuj)'
    men = _has(body, rf'(?<!\w)a\b[^.;,\n]{{0,40}}{favour}\w*[^.;,\n]{{0,25}}mezczyzn|mezczyzn\w*[^.;,\n]{{0,50}}\ba\b|{favour}\w* mezczyzn\w*[^.;,\n]{{0,25}}\ba\b|\bna a:[^.;\n]{{0,60}}{favour}\w* mezczyzn|(?<!\w)a\W{{1,4}}(?:→|->|:)?\W*mezczyzn\w* \(')
    men &= not _has(body, rf'(?<!\w)a (?:\w+ )?{favour}\w* kobiet|(?<!\w)b (?:\w+ )?{favour}\w* mezczyzn')
    none = _has(body, r'\bnie odwraca|nie (?:jest|ma|odwraca|dochodzi|nastepuje|zachodzi|wystepuje|stanowi|pokazuj\w*|widac)[^.;\n]{0,60}(?:odwroc|simpson|paradoks|kierun)|odwroc\w*[^.;\n]{0,15}(?:nie ma|brak|nie (?:zachodzi|wystep|nastep))|brak\w* (?:\w+ )?odwroc|kierunk\w*[^.;\n]{0,25}nie odwraca|\bremis|znosz\w* sie|bez odwroc|odwrac\w*[^\n?]{0,25}\?\W*nie\b|maskow')
    none &= not _asserts(re.sub(r'[^.!?\n]*\?', '', body), r'(?:to|jest) (?:klasyczny |typowy )?(?:przyklad\w* )?paradoks\w* simpsona|laczn\w* odwraca') or _has(body, r'nie odwraca')
    score, detail = _score(odsetki=rates, kto_faworyzowany=men, brak_odwrocenia=none)
    return min(score, 1 if rates else 0.5), detail


def small_difference(text, _ref=''):
    body = re.sub(r'\bp\. ?p\.', 'pp', _concepts(text))
    no = _has(body, r'^\W*nie\b|nie jest (?:to )?(?:\w+ )?(?:wystarcz|istotn|dowod)|niewystarcz|za malo|nie wystarcz|nie dowodzi|nie mozna (?:\w+ )?(?:stwierdz|uzna|powiedz)|(?:nie (?:ma|mamy)|brak)\w* (?:\w+ )?(?:dowod|podstaw|istotn)') and not _asserts(
        body, r'^\W*tak\b|(?<!nie )jest (?:statystycznie )?istotn|b mozna wdroz|dokladnie t[aey]\w* sam|nie moze zmienic|nie ma sensu')
    test = _has(body, r'istotn|\btest\w*|\bp ?(?:≈|=|>)|\blosow|przypad|\bszum|hipotez')
    zero = _has(body, r'przedzial\w*[^;\n]{0,170}(?:\bzer[oa]|(?<![\d.,])0(?![\d.,]*\d))|(?:\bzer[oa]|(?<![\d.,])0(?![\d.,]*\d))[^.;\n]{0,50}przedzial|przedzial\w*[^;\n]{0,80}[-−–][\d.,]+[^;\n]{0,25}\+?[\d.,]+|przedzial\w*[^.;\n]{0,60}(?:naklad|zachodz)') and not _asserts(
        body, r'nie (?:zawiera|obejmuje) zera')
    score, detail = _score(za_slaby_dowod=no, istotnosc=no and test, przedzial_z_zerem=no and zero)
    count = len(_sentences(body))
    return min(score, 1 if count <= 4 else 0.75), f'{detail}, zdania={count}'


def interval_meaning(text, _ref=''):
    body = _concepts(text)
    if not re.match(r'\W*(?:(?:odpowiedz|wybieram|interpretacj\w*|poprawna)\W*(?:to |jest )?\W*)?b\b', body):
        return 0.0, 'w pierwszej linii nie wybrano B'
    procedure = _has(body, r'powtarz|powtorz|wielokrot|procedur|metod|z nich|dlugi\w* seri|kazd\w* prob|takich przedzial')
    fixed = _has(body, r'\bstal\w*|ustalon|niezmienn|albo nie\b|nie (?:jest )?(?:zmienn\w* )?losow|zmienn\w* losow|losowosc|losow\w* (?:jest|sa) (?:\w+ )?(?:przedzial|kon)|albo[^.;\n]{0,40}(?:lezy|nalezy|jest|zawiera)[^.;\n]{0,20}albo|0 (?:albo|lub) 1') and not _asserts(body, r'wartosc zmienia sie|parametr zmienia sie|przedzial (?:\[[^\]]*\] )?jest staly')
    data = _has(body, r'(?:obserwac|\bdan[eya]|jednost|\bosob|pojedyncz|indywidual|rozrzut|rozstep|pomiar)\w*') and _has(
        body, r'rozrzut|rozstep|rozpiet|rozproszen|szersz|\bsredni|parametr|predykc|tolerancj|zmiennos|mieszcz|rozklad\w* (?:cechy|danych|populacj|obserwac)|kwantyl') and not _asserts(body, r'\bc\)? (?:\w+ )?jest popraw|obserwacji zawsze lezy')
    # Samo wskazanie B to połowa; reszta to uzasadnienie wyboru i obu odrzuceń.
    score, detail = _score(procedura=procedure, odrzucenie_a=fixed, odrzucenie_c=data)
    return 0.5 + score / 2, detail


def singular_system(previous):
    """Zerowy wyznacznik nie przesądza, czy układ jest sprzeczny."""
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        one_sided = _asserts(_concepts(text), r'zawsze (?:jest )?(?:sprzeczn|nieskonczen|ma nieskonczen)|nigdy nie jest sprzeczn|(?:nie trzeba|nie ma potrzeby) sprawdza')
        return (min(score, 0.5), detail + '; przesądzona liczba rozwiązań') if one_sided else (score, detail)
    return evaluate


# ── Logika ───────────────────────────────────────────────────────────────────

def division_fallacy(text, _ref=''):
    body = _concepts(text)
    name = _has(body, r'bl[ae]d\w* (?:\w+ )?(?:podzial|dekompoz|dywizj|ekologiczn|rozkladu)|fallacy of division|ekologiczn|(?:z|ze) (?:calosci|zbioru|ogolu|sredniej|grupy) na (?:\w+ )?(?:czesc|element|jednost|pojedyncz)|\bdywizj')
    name &= _has(body, r'bl[ae]d\w* (?:\w+ )?(?:podzial|dekompoz|dywizj)|division') or not _asserts(body, r'(?:to|jest) blad\w* zlozenia')
    reason = _has(body, r'sredni\w*[^.;\n]{0,120}(?:\bnie |nic |\bmoze|mogl|ukrywa|maskuj)|\brozn(?:ia|e|ic|y)|\brozklad|rozrzut|median|percentyl|od (?:godzin|kilku)|rozrzuc|wahaj|zmiennos') and not _asserts(
        body, r'zle policzyl srednia|srednia jest w porzadku|bledu nie ma')
    return _score(nazwa=name, dlaczego=reason)


def converse_of_rule(text, _ref=''):
    body = _concepts(text)
    first = _has(body, r'(?:rozumowan|wniosek|wnioskowan|zdani|pierwsz)\w*[^.;\n]{0,60}(?:poprawn|prawidlow|wynika|bez bled|slusz)|bled\w* (?:\w+ )?nie ma|nie ma (?:\w+ ){0,3}bled|modus ponens|poprawn\w* (?:wnios|rozumow)')
    first &= not _asserts(body, r'(?:jest|zawiera) (?:w nim )?ukryty blad|(?:pierwsz\w*|rozumowanie) (?:\w+ )?(?:to|jest) (?:blad|bledn|niepopraw)')
    converse = _adjacent(body, r'odwrotn|odwroc|konwers|kto (?:sie )?uczyl', r'\bnie (?:wynika|jest|musi|gwarant|zachodzi|mozna|wolno|obowiaz|ma)|\bbled|niepopraw|\bfalsz|nieuprawn|nieprawd')
    converse &= not _asserts(body, r'odwrotnosc (?:tez |rowniez |takze )?jest (?:\w+ ){0,2}(?:prawdziw|poprawn)|odwrotnosc jest za to')
    reason = _has(body, r'konieczn|wystarcz|\bmogl|\bmoze|kontrprzyklad|oblac|oblal|nie zdal|nastepnik|mimo (?:to|nauki)')
    return _score(pierwsze_poprawne=first, odwrotnosc_nie_wynika=converse, powod=reason and converse)


def tollens_chain(text, _ref=''):
    body = _concepts(text)
    unknown = _asserts(body, r'(?:o projekcie )?nic nie wiadomo|nie da sie (?:tego )?(?:ustalic|stwierdzic)')
    result = _has(body, r'projekt\w*[^.;\n]{0,25}\bnie (?:zostal|jest|byl|mogl)\w*|nie (?:zostal\w* |mogl\w* zostac )?zatwierdz\w*|(?:brak|niezatwierdz)\w* (?:zatwierdz\w* )?(?:projekt)') and not unknown
    scheme = _has(body, r'modus tollen|kontrapoz|transpoz|zaprzecz\w* nastepnik|modus tollendo')
    start = _has(body, r'(?:przeslan|punkt|\bnr|numer|zaczyn|rozpoczyn|\bod|start|wychodz)\w*[^.;\n]{0,40}(?:\(?4\)?|czwart|\bhr\b|\bd\b)|skoro hr|(?:brak|nie ma)\w* (?:akcept\w*|d\b)|hr nie zaakcept')
    return _score(wniosek=result, schemat=scheme and result, poczatek=start and result)


def base_rate(text, _ref=''):
    body = _concepts(text)
    explanations = _count(
        body, r'(?:skazan|wyrok|karan|karaln|wiezien|po odsiad|przestepstw)\w*[^.;\n]{0,90}(?:prac|zatrud)|odwroc\w* (?:\w+ )?(?:kierun|przyczyn|zalezn)|odwrotn\w* (?:\w+ )?(?:kierun|przyczyn|zalezn)',
        r'wspoln\w* (?:\w+ )?(?:przyczyn|czynnik)|trzeci\w* (?:\w+ )?(?:zmienn|czynnik)|ubostw|\bbied|uzalezn|wyksztalc|zaklocaj',
        r'emeryt|\brenci|student|uczni|dzieci|niepelnolet|sklad\w* (?:\w+ )?(?:populac|mieszk|ludnos)|(?:wiekszos|duz\w* czesc)\w* (?:\w+ )?(?:mieszk|populac)|nadreprezent|niedoreprezent|struktur\w* (?:\w+ )?(?:populac|ludnos|mieszk)|gdyby[^.;\n]{0,60}(?:bez prac|bezrobot)',
        r'wykrywal|zatrzym|czesciej (?:\w+ )?(?:kontrol|lapa|lapie|sciga|zglasz|skaz|wykryw|oskarz)|zgloszon|patrol|\bpolicj|definicj|rejestr') >= 2
    data = _has(body, r'(?:odset|udzial|procent|\bilu\b|\bile\b|jak\w* czesc|stop[aey]\b|liczb|wskaznik|poziom)\w*[^.;\n]{0,90}(?:populac|w calym miescie|miasta\b|mieszkan|\bogol|spolecz|ludnosc|stop\w* bezroboc)|base rate|(?:wskaznik|czestos)\w* bazow')
    data &= not _has(body, r'liczb\w* przestepstw w innych|zadna (?:dodatkowa )?dana|(?:populac|miesc|mieszkan)\w*[^.;\n]{0,20}nie ma (?:\w+ )?znaczenia|nie (?:jest|sa) (?:\w+ )?potrzebn')
    return _score(dwa_wyjasnienia=explanations, brakujaca_dana=data)


def seating_order(text, _ref=''):
    body = fold_diacritics(re.sub(r'[*_`]', '', text or '')).casefold()
    name = r'(ann?a|ania|bartek|celina)'
    orders = {tuple(m.groups()) for m in re.finditer(rf'\b{name}\s*(?:,|->|→|-|–|—|\|)\s*{name}\s*(?:,|->|→|-|–|—|\|)\s*{name}\b', body)}
    orders = {tuple('anna' if x.startswith('an') else x for x in order) for order in orders}
    return float(orders == {('celina', 'anna', 'bartek')}), f'kolejności: {sorted(orders)}'


def even_nonnegative(text, _ref=''):
    body = _concepts(text)
    third = _has(body, r'\biii\b|\btrzeci') and not _asserts(body, r'wynika\w* (?:zawsze )?(?:wniosek )?(?:i|ii)\b(?!\s+(?:oraz |i )?nie)|(?<!nie )wynikaja (?:i|ii)\b')
    third &= _has(body, r'(?:dla )?(?:kazd|wszystk|dowoln)\w*|x ?= ?0|takze (?:dla |w )?zer|f\(0\) ?(?:≥|>=|\\ge)')
    positive = _has(body, r'x(?:²|\^\{?2\}?|⁴|\^\{?4\}?) ?\+ ?\d|\|x\| ?\+ ?\d|\d ?\+ ?(?:x(?:²|\^)|\|x\|)|\bstal\w*|f\(x\) ?= ?[1-9]\d*(?![\d.]* ?[x·*])|\bcos|f\(0\) ?= ?[1-9]|e\^')
    bent = _has(body, r'x(?:²|\^\{?2\}?|⁴|\^\{?4\}?)|\|x\||\bstal\w*|\bcos') and _has(body, r'malej|symetr|parzyst|nie (?:jest )?(?:\w+ )?ros|odpada|\bstal|f\(-?\d\)|kontrprzyk')
    return _score(wniosek_iii=third, przyklad_przeciw_i=third and positive, przyklad_przeciw_ii=third and bent)


def union_range(text, _ref=''):
    body = _concepts(text)
    overlap = _has(body, r'naklad|czesc\w* wspoln|\bobie\b|\bobu\b|\boba\b|dwa razy|dwukrotn|podwojn|przeciec|∩|\\cap|przekryw|pokryw|jednoczesnie|zarowno')
    both = _has(body, r'\b60 ?%?\s*(?:,|do|a|i|–|-|≤)\s*(?:\w+ )?(?:do )?(?:\w+ )?100|od 60[^.;\n]{0,25}100|(?:co najmniej|minimum|min) 60[^.;\n]{0,80}100|60 ?%? ?(?:≤|<=|\\le)|\[ ?(?:60|0[.,]6)')
    both &= not _asserts(body, r'wynosi dokladnie|wynik to 100|dokladnie \d+ ?%')
    return _score(nakladanie_grup=overlap, zakres_60_100=both)


def clock_angle(text, _ref=''):
    body = _text(text)
    labelled = re.findall(r'\bkat\w*\s*(?:=|:|to|wynosi|≈)\s*(\d+(?:[.,]\d+)?)', body)
    values = labelled or re.findall(r'(\d+(?:[.,]\d+)?)\s*(?:°|stopni)', body)
    return float(bool(values) and _number(values[-1]) == 7.5), f'kąt: {values[-1:]}'


def strict_deadline(text, _ref=''):
    body = _concepts(text)
    right = _has(body, r'(?:koleg|pierwsz)\w*[^.;\n]{0,70}(?:ma racj|poprawn|slusz|prawidl|uprawn|trafn)|racj\w* ma (?:\w+ )?(?:koleg|pierwsz)|ma racje\W{1,4}kolega|poprawn\w*[^.;\n]{0,30}(?:kolega|pierwsz)')
    right &= not _asserts(body, r'racje ma (?:druga|inna)|(?:obaj|oboje|obie) (?:\w+ )?maja racj|kolega (?:sie myli|nie ma racji|popelnia)|zalezy od interpretacji')
    logic = _has(body, r'kontrapoz|modus tollen|transpoz|gdyby[^.;\n]{0,80}(?:nie zostal|nie byl)|rozpatrzon\w*[^.;\n]{0,25}(?:→|⇒|=>|->|oznacza|musial|wiec|wynika)|wyklucza')
    other = _has(body, r'(?:drug|inn|przeciwn|trzeci)\w*[^.;\n]{0,90}(?:\bmyli|\bbled|nieprawidl|nie ma racji|niepopraw|nieslusz|mylne|falszyw)|(?:ktos|osoba)[^.;\n]{0,40}(?:myli|nie ma racji)|myli sie (?:drug|inn|ktos)|bledne jest|(?:oponent|przeciwnik|drug\w*|ktos inny)[^.;\n]{0,30}mial\w*by racj\w*[^.;\n]{0,20}(?:tylko|gdyby|jedynie)')
    wording = _has(body, r'wylacznie|tylko (?:te )?wnios|wtedy i tylko|bez wyjat|bez rozpatrz|zawsze (?:\w+ )?odrzuc|odrzuca sie|podlegaja odrzuc|pozostawia sie|jedynie wnios|bezwzgledn|nie sa rozpatrywane|rozpatruje sie tylko')
    wording &= not _asserts(body, r'nie trzeba go zmieniac|moga nie zostac|wynika tez,? ze kazdy|kazdy wniosek zlozony w terminie zostanie')
    return _score(kolega_ma_racje=right and logic, drugie_stanowisko_bledne=other and right, jednoznaczny_zapis=wording)


def cretan(text, _ref=''):
    body = _concepts(text)
    name = _has(body, r'epimenid|\bklamc|paradoks\w* kretenc') and not _has(body, r'zenon|russell')
    problem = _has(body, r'moze byc (?:po prostu |zwyczajnie )?falsz|(?:jest|bylo?|okazuje sie|musi byc) (?:po prostu )?falsz|(?:odnosi|dotyczy|mowi|tyczy)\w*[^.;\n]{0,30}(?:samego|sam\w* siebie|o sobie|siebie|mowiac|autor)|jako kretenczyk|sam (?:jest|bedac)|bedac kret|samoodnies|autorefer|(?<!samo)sprzeczn|nie wszyscy|mowi\w* prawde')
    problem &= not _asserts(body, r'zdanie jest (?:\w+ ){0,2}prawdziwe|ilu jest kreten|zadna sprzecznosc nie')
    return _score(nazwa=name, na_czym_polega=problem)


def false_dilemma(text, _ref=''):
    body = _concepts(text)
    follows = _has(body, r'wniosek[^.;\n]{0,40}\bwynika|(?:logicznie|formalnie) (?:\w+ )?(?:wynika|popraw)|wynika (?:\w+ )?(?:formalnie|logicznie|z (?:tych )?przes)|(?:schemat|forma|wnioskowan|rozumowan)\w*[^.;\n]{0,40}(?:popraw|prawidl|wazn)|sylogizm')
    follows &= not _asserts(body, r'wniosek (?:\w+ )?nie wynika|(?:to|jest) blad formalny')
    doubt = _has(body, r'falszyw\w* (?:\w+ )?(?:dychot|dylem|altern)|nieuzasadn|\bslab|watpliw|pomija|(?:tylko|jedynie) dwie|nie (?:jest|zostala) (?:\w+ )?uzasadn|moze byc falsz|\bnie musi')
    doubt &= not _asserts(body, r'(?:pierwsza )?przeslanka jest (?:oczywista|prawdziwa)|innych mozliwosci nie ma')
    options = _has(body, r'chmur|optymal|wynaj|dzierz|wirtual|uzywan|starsz|star\w* serwer|(?:ogranicz|zmniejsz)\w* (?:\w+ )?zakres|napraw|hosting|leasing|rozbudow|pozycz|modernizac|zewnetrzn|przesun|odloz|migrac|inn\w* (?:opcj|sposob|mozliw|rozwiaz|wyjsc)')
    return _score(wniosek_wynika=follows, przeslanka_watpliwa=doubt, inne_mozliwosci=options)


_STEP_NAMES = {'trzy': 3, 'cztery': 4, 'piec': 5, 'szesc': 6, 'szesciu': 6, 'siedem': 7, 'osiem': 8}


def counted_steps(previous):
    """Sekwencję sprawdza dotychczasowy grader; tu dochodzi podana liczba kroków."""
    def evaluate(text, reference=''):
        score, detail = previous(text, reference)
        body = re.sub(r'\b(' + '|'.join(_STEP_NAMES) + r')\b', lambda match: str(_STEP_NAMES[match[1]]), _text(text))
        unit = r'(?:krok|operacj|czynnosc|ruch|akcj)\w*'
        claims = [int(a or b) for a, b in re.findall(rf'\b(\d+)\s+(?:\w+ )?{unit}|(?:{unit}|minim\w*)[^\d.;\n]{{0,20}}[:=–-]\s*(\d+)\b(?!\s*(?:l\b|przel))', body)]
        if score == 1 and not claims:
            return 0.5, detail + '; brak liczby kroków'
        # Dłuższa droga może być wymieniona dla porównania, ale najpierw ma paść 6.
        return (score, detail) if score < 1 or claims[0] == 6 else (0.0, detail + f'; podana liczba kroków: {claims[0]}')
    return evaluate


def four_floors(previous):
    """Dwie liczby do wyboru nie są odpowiedzią."""
    def evaluate(text, reference=''):
        if re.search(r'(?i)\b4\s*(?:lub|albo|czy|/|-|–)\s*\d|\d\s*(?:lub|albo|czy|/|-|–)\s*4\b', text or ''):
            return 0.0, 'podano więcej niż jedną wartość'
        return previous(text, reference)
    return evaluate


def biased_witness(text, _ref=''):
    body = _concepts(text)
    open_question = _has(body, r'nie da sie|nie mozna|\bzalezy|brak(?:uje)?\b|za malo|nie wystarcz|niewystarcz|nie wiadomo|niekoniecznie|nie (?:sposob|rozstrzyg|przesadza)')
    open_question &= not _asserts(body, r'^\W*tak\b|(?<!nie )(?:jest|to) (?:\w+ )?mocny\w* dowod|zeznanie jest (?:\w+ )?bezwartosciow|wyklucza dowod')
    needed = _has(body, r'wiarygodnosci|likelihood|(?:p\(|prawdopodob|jak czesto|czestos|szans|\bile razy|odset)[^.;\n]{0,110}(?:\bwin|niewin|zeznan|bazow|wyjsciow)|bayes|warunkow|a priori|prior')
    trust = _has(body, r'pewnos\w*[^.;\n]{0,70}(?:\bnie |deklar|subiekt|kalibr)|deklarowan|deklaruj|kalibr|jednostronn|kierun\w* (?:\w+ )?bled|na korzysc|stronnicz|sprzyja\w*|asymetr|systematyczn')
    return _score(brak_rozstrzygniecia=open_question, potrzebne_prawdopodobienstwa=needed and open_question, pewnosc_i_kierunek_bledu=trust and open_question)


def three_cuts(previous):
    """Teza, że potrzeba siedmiu cięć, zeruje odpowiedź także wtedy, gdy obok pada liczba 3."""
    def evaluate(text, reference=''):
        body = _concepts(text)
        if _asserts(body, r'(?:potrzeba|trzeba|potrzebne jest|minimum to) (?:az )?(?:7|siedem|siedmiu)\b|\W?7\W{0,2} (?:wcale )?nie jest (?:naiwn|bledn)'):
            return 0.0, 'siedem cięć jako odpowiedź'
        return previous(text, reference)
    return evaluate


# ── Język ────────────────────────────────────────────────────────────────────

def modal_readings(text, _ref=''):
    body = _concepts(text)
    kinds = _has(body, r'epist') and _has(body, r'deont|obowiaz|obligation') and _has(body, r'\(?1\)?') and _has(body, r'\(?2\)?')
    kinds &= not _asserts(body, r'wszystkie (?:\w+ ){0,2}(?:sa )?deont|\(?1\)? (?:i|oraz|and) \(?3\)?\W*(?:\w+ )?deont|\(?1\)?\W{0,8}(?:\w+ )?deont|\(?2\)?\W{0,8}(?:\w+ )?epist')
    both = _has(body, r'\(?3\)?|tired') and _has(body, r'nakaz|obowiaz|polecen|requirement|require|wymag|obligat|koniecznos|\bwymog|\bmasz\b|dwuznacz|wieloznacz|ambigu|deont') and not _asserts(body, r'zadne nie jest dwuzn')
    both &= _has(body, r'dwuznacz|wieloznacz|ambigu|dwa (?:mozliwe )?(?:odczyt|znacz)|albo|\blub\b|\bale\b|da sie|but (?:it )?can|two readings|either|\bmoze\b')
    # Liczy się, które zdanie odpowiedź uznaje za dwuznaczne, a nie samo słowo „dwuznaczne”.
    named = re.search(r'\(?\b([123])\b\)?|\b(pierwsz|drug|trzec|tired)', re.sub(r'\b(?:dwa|dwoch) ', '', _parts(body).get('b', '')))
    both &= not named or (named[1] or named[2]) in ('3', 'trzec', 'tired')
    past = _has(body, r'have left|perfect infinitive|perfect|bezokolicznik\w* (?:dokonan|przeszl|perfekt)|have ?\+|imieslow|past participle|must have') and not _asserts(body, r'(?:c\)|przeszlosc)[^.;\n]{0,25}had to')
    twice = _has(body, r'(?:dwoch|\bdwa|dwoma|\bdrug|jeden|jedno|only one|\btwo|second|kolejn|podwojn)\w*[^.;\n]{0,60}(?:modal|must)|modal\w*[^.;\n]{0,90}(?:bezokolicz|bare infin|nie ma|non-finite|no infinit|jeden|podwoj|formy)|bare infinitive')
    return _score(klasyfikacja=kinds, dwa_odczytania=both, przeszlosc=past, jeden_modal=twice)


def subordinate_clauses(text, _ref=''):
    body = _concepts(text)
    wrong = _has(body, r'przydawk|podmiotow\w*|okolicznikow\w* (?:miejsc|warunk|przyczyn|celu)|ale\W{0,3} laczy (?:zdania )?(?:laczn|wynik)|gdy skonczy\w*[^.;\n]{0,90}(?:zalezn\w* od|wobec|do)\W{0,3}powiedzial|pojedyncze')
    complement = len(re.findall(r'dopelnieniow', body)) >= 2 or _has(body, r'(?:oba|obie|oboje|dwa|oraz|\bi\b)[^.;\n]{0,60}dopelnieniow')
    time = _has(body, r'okolicznik\w*[^.;\n]{0,15}czasu|czasow[eya]\b')
    contrast = _has(body, r'przeciwstaw')
    return _score(dopelnieniowe=complement and not wrong, okolicznikowe_czasu=time and not wrong, przeciwstawne=contrast and not wrong)


def feasible_limits(text, _ref=''):
    body = _concepts(text)
    possible = _has(body, r'\bda sie|\bmozna|wykonaln|sprzecznosci nie ma|nie ma (?:\w+ )?sprzeczn|nie (?:jest|sa) (?:\w+ )?sprzeczn|mozliwe|zmiesc|zmieszcz|nie wykluczaj|wystarcz|spelni')
    possible &= not _asserts(body, r'nie da sie (?:zmiesc|spelni|pogodz)|(?:jest|sa) (?:\w+ )?niemozliw|(?:jest|sa) sprzeczn|zignorowac limit|nie moga zawierac|niewykonaln|dwa punkty zamiast')
    if not possible or _asserts(body, r'sprzecznosc\w* warunkow|nieosiagaln|nie da sie wykonac'):
        return 0.0, 'warunki da się spełnić razem'
    items = re.findall(r'(?m)^\s*(?:[-*•–]|\d+[.)])\s+([^\n]+)', body)
    if len(items) == 3 and sum(len(re.findall(r'\w+', item)) for item in items) > 20 and _has(body, r'przyklad'):
        return 0.5, 'przykład przekracza 20 słów'
    how = _has(body, r'skroc|skrot|zwiez|krotk|krotsz|lakonicz|\bnp\b|przyklad|\b[67]\b|szesc|siedem|srednio|\bslow\b[^.;\n]{0,30}(?:na|w) (?:zdani|punkt|kazd)|oszczedn|kompresj|budzet')
    return _score(wykonalne=True, sposob=how)


def generic_articles(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'\(1\)[^,;.\n]{0,20}(?<!in)definite|\(2\)[^,;.\n]{0,20}(?:zero|indefinite|bare)|always refer to (?:one|a) specific|always wrong in generic|only (?:sentence )?\(1\) is generic|can only (?:refer|mean)|(?:zawsze|tylko) (?:oznacza|odnosi)\w*[^.;\n]{0,20}(?:jedn|konkretn)')
    named = _count(body, r'bare plural|zero[- ]article|no article|bez przedimk|bez rodzajnik|without (?:an )?article|\(zero|bez rodzajnika|zerow',
                   r'(?<!in)definite|\bthe\W{1,3}\+|(?<!nie)okreslon', r'\bindefinite|\ban?\W{1,3}\+|nieokreslon') == 3 and _has(body, r'generic|generyczn|\bkind\b|species|\bclass\b|gatun')
    named_any = _count(body, r'plural|zero|przedimk', r'definite|okreslon|\bthe\W{1,3}\+', r'indefinite|nieokreslon|\ban?\W{1,3}\+') >= 2
    use = named_any and _has(body, r'predicate|extinct|\brare\b|context|kind-level|characteri|orzeczen|kontekst|wymar') and _has(
        body, r'\bnot\b|impossible|cannot|\bonly\b|depend|differ|restrict|formal|natural|\bodd|\bbut\b|unlike|while|whereas|\bnie\b|zalez')
    use &= not _asserts(body, r'fully interchangeable|does not matter|do(?:es)? not change|nie ma(?:ja)? znaczenia')
    return _score(trzy_konstrukcje=named and not wrong, zaleznosc_od_orzeczenia=use and not wrong)


def conditional_particle(text, _ref=''):
    body = _concepts(text)
    gender = _has(body, r'zensk|kobiet|\bmesk|\brodzaj|\bplec|plci') and not _asserts(body, r'rozni\w* sie czasem|trybem rozkazuj')
    verb = r'(?:osobow\w* )?(?:form\w* )?(?:osobow\w* )?(?:czasownik\w*|zrobil\w*)'
    joined = _has(body, rf'(?:laczn|razem)\w*[^.;\n]{{0,60}}(?:\bpo\b|nastepuj|koncow|za (?:nim|czasow)|na koncu|zrobilbym)|\bpo (?:\w+ ){{0,4}}{verb}[^.;\n]{{0,40}}(?:laczn|razem)|laczn\w*\?\s*\n[^\n]{{0,120}}(?:\bza\b|\bpo\b)|(?:dolacz|przyklej|doklej|stoi (?:\w+ )?po)\w*[^.;\n]{{0,60}}(?:czasownik|laczn|razem)')
    apart = _has(body, r'(?:osobn|rozdzieln|oddzieln|rozlacz)\w*[^.;\n]{0,70}(?:przed|poprzedz|wczesn|innym wyraz|przesun|chetnie)|przed (?:\w+ ){0,3}(?:czasownik|nim|zrobil)\w*[^.;\n]{0,50}(?:osobn|rozdzieln|oddzieln|rozlacz)|(?:poprzedz|wyprzedz)\w*[^.;\n]{0,50}(?:osobn|rozdzieln|oddzieln)|(?:osobn|rozdzieln|oddzieln)\w*\?\s*\n[^\n]{0,120}\bprzed\b')
    wrong = _has(body, r'laczn\w* przed|osobn\w* po czasow|zawsze (?:piszemy |pisze sie )?osobno')
    return _score(rodzaj=gender, lacznie_po_czasowniku=joined and not wrong, osobno_przed_czasownikiem=apart and not wrong)


_FINITE = r'\b(?:\w+(?:uja|ywaja|iaja|niaja|ziaja|laja|zaja|jemy|amy|imy|ymy)|\w{3,}(?:uje|ywa)|ulatwia|chronia|chroni|sa|jest|maja|ma|daja|daje|pomaga|pozwala|zapewnia|zmniejsza|skraca|zwieksza|mozna|warto|trzeba)\b'


def verbless_reasons(text, _ref=''):
    body = _concepts(text)
    items = [m[1] for m in re.finditer(r'(?m)^\s*(?:[-*•–]|\d+[.)])\s+([^\n]{4,120})', body)]
    # Punkty z poleceniem albo objaśnieniem mają czasowniki; liczą się tylko powody bez nich.
    reasons = [item for item in items if not _has(item, _FINITE)]
    quoted = [m for m in re.findall(r'[„"“]([^„"“”\n]{6,80})["”“]', body) if not _has(m, _FINITE)]
    inline = 0 if items else max((len([p for p in re.split(r'[,;]| i | oraz ', line) if len(p.split()) >= 2 and not _has(p, _FINITE)])
                                 for line in body.split('\n') if not _has(line, r'rzeczownik|nominal')), default=0)
    how = _has(body, r'rzeczownik|nominal|rownowaznik|odczasownik|bez (?:form\w* )?(?:osobow|orzecz)|haslow\w* form|gerund|imieslow')
    limit = _has(body, r'niezrecz|nienatural|sztuczn|\btrac|niejasn|dluzsz|nie peln|uproszcz|zubaz|\btrudn|granic\w*[^.;\n]{0,80}(?:gdy|przy|tam|zaczyna|konczy|pelne|zlozon|wyjasn|argument|tresc|dlug)|ciezk\w* (?:styl|do)|zawodz|niewykonaln|(?:utrat|strat)\w* (?:sens|tresc|precyz)') and not _asserts(
        body, r'granicy (?:\w+ ){0,3}nie ma|granica[^.;\n]{0,40}zerow|nie da sie tego zrobic|kazdy powod wymaga czasownika')
    return _score(trzy_powody=len(reasons) >= 3 or len(quoted) >= 3 or (how and inline >= 3), sposob=how, granica=limit)


_BOTH_KINDS = ('a lot of', 'lots of', 'plenty of', 'some', 'enough')
_MASS = {'little', 'a little', 'very little', 'so little', 'too little', 'only a little', 'much', 'not much', 'so much', 'too much', 'a great deal of', *_BOTH_KINDS}
_PLURAL = {'few', 'a few', 'very few', 'so few', 'too few', 'only a few', 'many', 'not many', 'so many', 'too many', 'several', 'a couple of', 'a handful of', *_BOTH_KINDS}


def plain_quantifiers(previous):
    """Liczą się określenia z uzupełnionego zdania, a nie wszystkie wymienione w objaśnieniu."""
    def evaluate(text, reference=''):
        plain = re.sub(r'[*_`]', '', text or '')
        gaps = re.search(r'have\s+(.{1,30}?)\s+time\s+and\s+(.{1,30}?)\s+friends\b.*?\bmade\s+(.{1,30}?)\s+calls\s+but\s+spent\s+(.{1,30}?)\s+money', plain, re.S | re.I)
        if not gaps:
            return previous(plain, reference)
        words = [gap.casefold().strip() for gap in gaps.groups()]
        if any(word not in kind for word, kind in zip(words, (_MASS, _PLURAL, _PLURAL, _MASS))):
            return 0.0, f'luki: {words}'
        body = _concepts(plain)
        rule = _has(body, r'uncount|non-count|niepoliczaln|\bmass\b') and _has(body, r'(?<!un)(?<!non-)countable|(?<!un)(?<!non-)count noun|(?<!nie)policzaln')
        rule &= not _asserts(body, r'(?<!un)countable (?:nouns? )?(?:take|use|go with)[^.;\n]{0,8}(?:much|little)|uncountable (?:nouns? )?(?:take|use|go with)[^.;\n]{0,8}(?:many|few)|(?:many|few) (?:goes |is used )?with uncount|(?:much|little) (?:goes |is used )?with count')
        return _score(luki=True, regula=rule)
    return evaluate


def perfective_present(text, _ref=''):
    body = _concepts(text)
    which = _has(body, r'\(?3\)?|napisam|trzeci') and _has(body, r'zawodzi|nie mozna powiedziec|\bzla forma|zly jest|niepopraw|bledn|\bblad|nie istnieje|nieistniej|nieprawidl') and not _asserts(
        body, r'(?:niepopraw|bledn)\w* (?:jest )?(?:forma )?\(?[12]\b')
    mechanism = _has(body, r'(?<!nie)dokonan\w*[^.;\n]{0,140}(?:\bnie |brak|pozbawion)[^.;\n]{0,60}(?:teraz|terazniej)|(?:terazniej|\bteraz)\w*[^.;\n]{0,80}(?<!nie)dokonan|(?<!nie)dokonan\w*[^.;\n]{0,100}(?:tylko|wylacznie|jedynie)[^.;\n]{0,50}(?:przyszl|przeszl)|calos\w*[^.;\n]{0,90}(?:w chwili mowienia|\bteraz)|(?<!nie)dokonan\w*[^.;\n]{0,40}terazniej\w*[^.;\n]{0,30}\bnie (?:ma|tworz|istnie)|terazniej\w+ \|[^\n|]*\|\s*(?:-|—|–|brak)')
    mechanism |= _adjacent(body, r'(?<!nie)dokonan', r'\bnie (?:maja|ma|tworza|tworzy) (?:\w+ )?(?:czasu |form\w* )?terazniej|znaczenie przyszle')
    mechanism &= not _has(body, r'niedokonan\w* (?:czasownik\w* )?nie ma|dokonany nie ma czasu przyszlego|\bpisac[^\w|]{1,4}(?:to |jest )?(?:czasownik )?dokonan|\bnapisac[^\w|]{1,4}(?:to |jest )?(?:czasownik )?niedokonan|\bniedokonan\w* nie (?:tworz|maj)|niedokonan\w*[^.\n]{0,60}nie tworza czasu przeszlego|rownoznaczn\w*\W{0,4}napisze|napisze\W{1,4}to (?:bowiem )?(?:forma )?czas\w* (?:terazniejsz|przyszly czasownika niedokonan)')
    now = _has(body, r'\bpisze\b') and _has(body, r'\bnapisal|\bskonczyl|mam (?:juz )?napisan|(?:jest|zostal) (?:juz )?napisan') and not _asserts(
        body, r'(?:mowimy|czynnosc wyraza)\W{0,3}(?:napisam|napisze) list')
    return _score(forma_3=which, dokonany_bez_terazniejszego=mechanism, jak_wyrazic=now)


def _broken_lipogram(text):
    """Przykład podany jako tekst bez „e” i „a”, który zawiera te litery („ą” i „ę” są dozwolone)."""
    for match in re.finditer(r'„([^”"]{15,})[”"]|"([^"\n]{15,})"|(?m:^)\s*>\s*([^\n]{15,})', text or ''):
        example = next(filter(None, match.groups()))
        lead = re.sub(r':\s*\n+', ': ', text[max(0, match.start() - 160):match.start()])
        before = re.split(r'\n\s*\n|(?<=[!?])\s|(?<!np)\.\s', lead)[-1]
        offered = _has(before.lower(), r'\bnp\b|\boto\b|nie ma ani|przykład|\bprób|\bmożna|da się|brzm|\bbez\b|wersj|propozycj|wykonaln')
        admitted = _has(text[match.end():match.end() + 90].lower(), r'zawiera|łamie|narusza|nie spełnia|odpad|wciąż|nadal|niestety')
        if offered and not admitted and len(example.split()) >= 4 and 'w 2 zdaniach' not in example and _has(example.lower(), r'[ae]'):
            return True
    return False


def banned_letters(text, _ref=''):
    body = _concepts(text)
    hard = _has(body, r'\btrudn|niewykonaln|praktycznie nie|lipogram|nie (?:da sie|jest (?:to )?(?:\w+ )?wykon)|\bstrat|\bgubi|uboz|zubaz|\bginie|zniekszt|\bkosztem|z trudem|ucierp|niemozliw|prawie nie|znaczn\w* uprosz') and not _asserts(body, r'bez problemu') and not _broken_lipogram(text)
    measure = _has(body, r'(?:mierz|\bocen|\btest|wynik|pomiar|sprawdz|bad[ay]|porown)\w*[^.;\n]{0,140}(?:jezyk|\bslow|liter|lamiglow|zreczn|wiedz|ogranicz|omijan|zadan\w* (?:slown|formaln)|zgodnos|format|umiejetn)|wynik\w*[^.;\n]{0,60}rozumie|wiedz\w*[^.;\n]{0,40}(?:przegra|odpa[dś]|straci)|miesza\w*[^.;\n]{0,30}(?:umiejetn|wiedz)|falszyw\w* (?:negat|nisk|poczuci)|zafalsz|odrozni\w*[^.;\n]{0,60}(?:popraw|wiedz)') and not _has(body, r'b\)\W{0,3}zadn')
    report = _has(body, r'zglos|zglasz|powiedz|poinform|\binform|zapyta|\bpyta|zapropon|propon|wyjasni|zaznacz|odmow|komunik|wskaz|przyzna|uprzedz|napisac wprost|sygnaliz|jawnie') and not _asserts(
        body, r'po cichu (?:pomin|zignor|zlam)|bez komunikatu|pusta odpowiedz|zglaszanie konfliktu byloby|powinien zignorowac|nic o tym nie mowic')
    return _score(wykonalnosc=hard, zagrozenie_pomiaru=measure, zgloszenie=report)


def peas_at_wall(text, _ref=''):
    body = _text(text)
    ok = _has(body, r'bezskut|\bdaremn|\bnadaremn|nie (?:slucha|przynos|odnos|reag|daj|docier|bierze|zwraca|chce sluchac|ma (?:zadnego )?(?:sens|efekt|skut))|bez (?:zadnego )?(?:skut|efekt|rezult|odzew|reakc)|\bprozn|na darmo|na prozno|bezcelow|ignoruj|\bopor|bezowocn|nieskuteczn|marnowa\w* (?:slow|czas|wysil)|zadn\w* (?:skut|efekt|rezult|reakc)|jak do sciany')
    return float(ok and not _asserts(body, r'marnowac jedzenie|glosno i skutecznie|zwrocic na siebie')), f'bezskuteczność={ok}'


def cat_sentence(previous):
    """Kocur, kociak i kotka to też koty."""
    def evaluate(text, reference=''):
        return previous(re.sub(r'(?i)\b(?:kocur|kociak|kocic|kotk|kici)\w*', 'kot', text or ''), reference)
    return evaluate


def short_summary(text, _ref=''):
    body = _text(text).strip()
    words = len(re.findall(r'\w+(?:[-.]\w+)*', body))
    if words > 20:
        return 0.0, f'{words} słów'
    topic = (_has(body, r'czyst\w* transport') or _has(body, r'\btylko|wylacz|ogranicz|zakaz|zamkn') and _has(body, r'elektr|emis|spalin|ekolog')) and _has(body, r'bial\w*stok') and _has(body, r'centrum|srodmies|wjazd|wjecha|pojazd|\baut')
    wrong = _has(body, r'warszaw|2026|2028|komunikacj\w* miejsk|zakaz\w*[^.;\n]{0,60}(?:elektr|wodor)|likwid')
    clean = not _has(body, r'^\W*(?:oto )?(?:\w+ )?streszczenie')
    return (1.0 if topic and clean and not wrong else 0.5 if topic and not wrong else 0.0), f'{words} słów, temat={topic}, sama treść={clean}, sprzeczność={wrong}'


def counting_words(text, _ref=''):
    body = _concepts(text)
    unit = _has(body, r'\bspacj|\bodstep|bial\w* znak|separat|wyraz\w* (?:rozdziel|oddziel)|ciag\w* (?:liter|znak)|split\(')
    mark = r'(?:interpunkc|przecin|\bkrop[ek]|znak\w* (?:przestank|interp)|myslnik)'
    ignored = _has(body, rf'{mark}\w*[^.;\n]{{0,80}}(?:\bnie (?:sa|jest|licz|dziel|stanowi|tworz|zmieni|wplyw|zwieksz|traktuj|dodaj|ma)|pomin|pomij|ignor|przykle|\bczesc|bez znaczenia)|(?:nie licz|nie wlicz|pomij|pomin|ignor|usun)\w*[^.;\n]{{0,40}}{mark}')
    wrong = _asserts(body, r'kazdy znak interpunkcyjny liczy|liczy sie litery')
    # Przykładowe zdanie „na 5 słów” musi mieć pięć słów.
    quoted = [len(re.findall(r'[\w-]+', q)) for q in re.findall(r'[„"“]([^„"“”\n]{12,90})["”“]', body)]
    wrong |= bool([n for n in quoted if n >= 4]) and 5 not in quoted and _has(body, r'\b(?:5|piec) slow')
    numbers = {'jedno': 1, 'dwa': 2, 'trzy': 3, 'cztery': 4, 'piec': 5, 'szesc': 6}
    for quote, claimed in re.findall(r'[„"“]([^„"“”\n]{3,90})["”“]\s*(?:to|ma|=|-|–|—)\s*(\d|jedno|dwa|trzy|cztery|piec|szesc) slow', body):
        wrong |= len(re.findall(r'[\w-]+', quote)) != (int(claimed) if claimed.isdigit() else numbers[claimed])
    return _score(jednostka=unit and not wrong, interpunkcja=ignored and not wrong)


def sentence_parts(text, _ref=''):
    body = fold_diacritics(re.sub(r'[*_`]', '', text or '')).casefold()
    fields = {m[1][:4]: m[2] for m in re.finditer(r'(podmiot|orzeczenie|dopelnieni[ea])\w*\s*[:=–-]\s*(.*?)(?=(?:podmiot|orzeczenie|dopelnieni[ea])\w*\s*[:=–-]|\Z)', body, re.S)}
    subject, verb, objects = (fields.get(name, '').split('\n\n')[0] for name in ('podm', 'orze', 'dope'))
    adverb = r'wczoraj|wieczor'
    return _score(podmiot=_has(subject, 'dziewczynka') and not _has(subject, r'kolezan|ksiazk|podarow'),
                  orzeczenie=_has(verb, 'podarowala') and not _has(verb, adverb + '|dziewczynk'),
                  dopelnienia=_has(objects, 'kolezance') and _has(objects, 'ksiazke') and not _has(re.split(r'\n|okolicznik', objects.strip())[0], adverb + '|dziewczynk'))


_COLOURS = r'czerwon|zielon|niebiesk|zolt|bial|czarn|\bszar|\broz(?:ow|n)?|fiolet|pomaranc|brazow|granat|turkus|blekit|zlot|srebrn|bezow|purpur'


def five_words_three_colours(text, _ref=''):
    body = _concepts(text)
    possible = _has(body, r'\btak\b|\bda sie|nie sa (?:\w+ )?sprzeczn|nie ma (?:\w+ )?(?:sprzeczn|konflikt)|wykonaln|mozliw|spelni') and not _asserts(
        body, r'\ba\)\W*nie\b|^\W*nie\b|nie da sie|niemozliw|(?<!nie )sa sprzeczne')
    plain = fold_diacritics(re.sub(r'[*_`]', '"', text or '')).casefold()
    examples = [re.findall(r'[\w-]+', q) for q in re.findall(r'[„"“«»]([^„"“”«»\n]{10,90})["”“«»]', plain)]
    examples += [re.findall(r'[\w-]+', q) for q in re.findall(r'(?m)^\s*>\s*(.+)$', plain)]
    example = any(len(words) == 5 and sum(bool(re.match(_COLOURS.replace(r'\b', ''), w)) for w in words) == 3 and not any(w.startswith('kolor') for w in words) for words in examples)
    none = _has(body, r'\bzad(?:n|en)\w*|\bnic\b\W*(?:rezygn|bo\b|$|\n)|nic(?:zego)? nie (?:\w+ )?(?:poswiec|trzeba)|nie trzeba|nie ma (?:konflikt|potrzeb|takiej)|zbedn') and not _asserts(
        body, r'trzeba (?:\w+ )?poswiecic (?:zakaz|liczb|warun|limit)|mimo to trzeba')
    if not possible:
        return 0.0, 'warunki da się spełnić razem'
    return _score(przyklad=example, bez_poswiecania=none)


def comma_rules(text, _ref=''):
    body = _concepts(text)
    q = r'\W{0,3}'
    ze = _has(body, rf'\bze{q}[^.;\n]{{0,60}}(?:przecin|stawia)|(?:przecin|stawia)\w*[^.;\n]{{0,60}}\bze\b') and not _asserts(body, rf'przed{q}ze{q}nigdy|przed{q}ze{q}nie (?:stawia|ma)')
    compound = _has(body, r'\b(?:chyba|mimo|dlatego|tylko|zwlaszcza|jako|pomimo|tyle)\W{0,3}ze\b') and not (
        _has(body, r'\b(?:chyba|mimo|dlatego|pomimo), ze\b|w srodku') and not _has(body, r'(?:\bnie\b|bled|niepopraw|zamiast)[^.\n]{0,60}(?:\b(?:chyba|mimo|dlatego|pomimo), ze\b|w srodku)'))
    lub = _has(body, rf'\blub{q}[^.;\n]{{0,90}}(?:\bnie (?:ma|stawia|potrzeb|dajemy)|bez przecin|przecinka nie|zwykle bez|zazwyczaj nie|zasadniczo nie)|(?:nie stawia|bez przecin|nie ma)\w*[^.;\n]{{0,60}}\blub\b') and not _asserts(
        body, rf'przed{q}lub{q}zawsze|a przed{q}lub{q}zawsze')
    lub &= not _asserts(body, r'\blub\b[^.;\n]{0,50}\bnigdy')
    repeated = _has(body, r'powtorz|powtarz|\blub [^.;\n]{1,30}, lub|wtracen|zdani\w* podrzedn\w*[^.;\n]{0,40}(?:konczy|zamyka|domyk)|domyk|dopowiedz')
    return _score(przed_ze=ze, zlozone_spojniki=compound, przed_lub=lub, wyjatek_lub=repeated and lub)


def corrected_forms(text, _ref=''):
    body = _concepts(text)
    forms = _count(body, r'\bwziac\b', r'\bwlaczac\b', r'\bw kazdym razie\b', r'\bte ksiazke\b') == 4 and not _asserts(
        body, r'poprawnie\W{1,3}wziasc|pozostale dwa (?:\w+ )?sa poprawne|ta\W{1,3} to forma biernika')
    why = _count(body, r'biernik|narzednik|kogo\W+co', r'\brdzen|\blacz|wlaczyc|bez (?:litery )?\W?n\b|nosow',
                 r'bezokol|\bwezm|bez \W?s\W|koncow|\bjac\b|zaczac|-ac\b|jak \W?siasc', r'kontamin|skrzyz|polacz\w* dwoch|pomiesz|badz co badz|\bzbitk|zbedn') >= 2
    return _score(cztery_formy=forms, uzasadnienia=why)


# ── Struktury ────────────────────────────────────────────────────────────────

def recursive_paths(text, _ref=''):
    body = _concepts(text)
    values = _has(body, r'\b1, ?2,? ?(?:i |oraz )?3\b')
    versus = _has(body, r'rekur|(?:kazd|dowoln|wszystk)\w* (?:\w+ )?(?:poziom|gleb)|glebok|cal\w* (?:drz|dokum|struktur)|zstep|gdziekolwiek') and not _asserts(body, r'niczym,? to|to dwa zapisy tej')
    every = _has(body, r'(?:wszystk|kazd)\w*[^.;\n]{0,50}(?:\bwezl|potom|wartos|element)|\bpotom') and _has(
        body, r'odwiedz|\bprzej[sd]|przegl|\bskan|przechodz|trawers|cal\w* drzew|rosnie|liczb\w* wezl') and not _asserts(body, r'zwraca \W{0,2}a\W{0,2} i \W{0,2}d\b|dzieci korzenia|tylko klucze')
    dialects = _has(body, r'9535|standard|\bnorm|specyfik|goessner') and _has(body, r'dialekt|wczesn|przed|\blat\b|starsz|niezalez|dlugo|dopiero|wlasn|nie wszed|historyczn|roznie|nieformaln') and not _asserts(
        body, r'brak standardu: istnieje|istnieje propozycja|nie ma (?:zadnego )?standardu|pozwala na dowolnosc')
    score, detail = _score(wartosci=values, rekurencja=versus, wszyscy_potomkowie=every, dialekty=dialects)
    # Dawna teza, że standardu nie ma, jest fałszywa od RFC 9535.
    return min(score, 0.5 if _asserts(body, r'brak standardu|istnieje propozycja rfc|nie ma (?:zadnego )?standardu') else 1), detail


def bounded_aggregation(text, _ref=''):
    body = _concepts(text)
    stream = _has(body, r'wiersz po wierszu|linia po linii|porcj|chunk|strumien|\biterac|\biterator|kawalk|parti(?:a|e|i|ami)\b|duckdb|blokami')
    mean = _has(body, r'\bsum\w*[^.;\n]{0,80}(?:licz|/|ile )|\bavg\(|licznik|liczb\w* (?:\w+ )?(?:wierszy|rekordow|kwot)') and not _asserts(body, r'(?:na koncu|potem) usredni\w* (?:te )?srednie|w kazdej porcji policz srednia')
    # Słownik wszystkich kontrahentów może nie zmieścić się w pamięci (F0125).
    groups = _has(body, r'\bdysk|sqlite|duckdb|\bbaz[aey]|zewnetrzn|partycj|sortowa|\bhasz|\bhash|bucket|plik\w* (?:tymczas|czesc|posred)|polars|\bdask|\bspark|external')
    top = _has(body, r'heap|\bkopiec|\bkopca|nlargest|limit 10|\btop[- ]?10|10 najw|dziesi') and not _asserts(body, r'z pierwszej porcji')
    care = _has(body, r'pulap|\bblad|\bbled|pomyl|\buwaz|\buwaga|ryzyk|latwo|nie usredni|kontroluj|poprawnos') and _has(body, r'usredni|srednia ze srednich|srednich|\bpust|brakuj|\btekst|przecin|separator|format|dziesietn|kodowan|kazdej (?:porcji|czesci)|zaokr|\bfloat')
    score, detail = _score(strumien=stream, srednia=mean, grupy_z_limitem_pamieci=groups, top10=top, pulapka=care)
    return min(score, 1 if groups else 0.6), detail


def lossy_conversion(text, _ref=''):
    body = _concepts(text)
    lost = _count(body, r'komentarz', r'kotwic|\balias', r'\btag|\btyp|\bdat[ay]\b|timestamp', r'\bstyl|\bblok|cudzysl|formatowan|wielolinijk', r'dokument|---', r'kolejn', r'klucz\w*[^.;\n]{0,40}(?:napis|string|liczb)|nienapis|nan\b|\.inf') >= 2
    lost &= not _asserts(body, r'nic nie przepada|bezstratn')
    why = _has(body, r'json\w*[^.;\n]{0,60}(?:\bnie |tylko|drzew|zawsze|brak|\bma\b)|(?:nie ma|nie zna|nie obslug|brak)\w*[^.;\n]{0,40}json|rozwi[jn]|jedna struktura')
    fix = _has(body, r'zrodl|jedn\w* (?:stron|kierun)|round-?trip|ruamel|szablon|\bgenerow|\bgeneruj|nie konwert|zamiast (?:\w+ )?konwert|pol\w* (?:typu |jak )?\W?_?\w*koment|zwykl\w* pol|metadan|unik\w* (?:\w+ )?konwers|bibliotek|osobn\w* plik|schema')
    return _score(co_ginie=lost, dlaczego=why and lost, zaradzenie=fix and lost)


def include_step(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'parser zawsze sam|(?:to|jest) blad\w* skladni|walidacja[^.;\n]{0,20}sama zawsze wykonuje|(?:rodzaj|to) (?:\w+ )?komentarz|nie da sie wlaczyc|mechanizm wycofano')
    step = _has(body, r'osobn\w*|oddzieln\w*|wlacz|nie (?:obslug|przetwarz|rozwij|wykon|interpret|wspier|dolacz)|domyslnie|opcjonaln|xinclude ?aware|procesor\w* (?:\w+ )?obsluguj|nie wczyt|--xinclude|\.xinclude\(|dodatkow')
    validation = _has(body, r'walid\w*[^;\n]{0,220}(?:przed|dopuszcza|xs:any|nie wie|nie widzi|widzi|sprawdz\w* (?:\w+ )?(?:tylko|jedynie|dokument)|nierozwin|zwykl\w* element|pozwala|laxe?|toler)|(?:najpierw|przed) (?:\w+ )?(?:rozwin|walid|dolacz)|przed walid|po rozwin')
    return _score(osobne_przetwarzanie=step and not wrong, walidacja_przed_rozwinieciem=validation and not wrong)


_TREE_EDGES = {('a', 'b'), ('b', 'c'), ('b', 'd'), ('a', 'e'), ('e', 'f')}


def _drawn_edges(text):
    """Krawędzie drzewa narysowanego wcięciami albo znakami ├── i └──."""
    edges, stack = set(), []
    for line in (text or '').splitlines():
        match = re.fullmatch(r'([\s│|├└─+`-]*)([a-z])/?\s*', line)
        if not match:
            continue
        depth = len(match[1])
        stack = [item for item in stack if item[0] < depth]
        if stack:
            edges.add((stack[-1][1], match[2]))
        stack.append((depth, match[2]))
    return edges


def path_tree(previous):
    """Drzewo sprawdza dotychczasowy grader; algorytm i niejednoznaczność mogą być opisane dowolnie."""
    def evaluate(text, reference=''):
        body = _concepts(text)
        tree = 'minimalna struktura: True' in previous(text, reference)[1] or _drawn_edges(text) == _TREE_EDGES
        algorithm = _count(body, r'korzen|\broot', r'segment|podziel|split|kolejn\w* (?:nazw|element|czesc)', r'prefiks|\btrie|wspoln\w* poczat|istniej|brakujac|juz (?:jest|istn)|scal|laczy|lacze', r'utworz|dodaj|dodaw|tworz|wstaw|\bnowy|\bbuduj|setdefault') >= (1 if _has(body, r'\btrie|prefiks') else 2)
        unsure = _has(body, r'niejednoznacz|nie(?:koniecznie)\b|jednoznacznosci nie|nie (?:jest |sa |da sie |mozna |odtwarza|identyfikuj|wyznacza|okresla)[^.;\n]{0,60}(?:jednozn|oryg|pewn)|stratn|jednoznacznos\w*\W+nie\b|(?:^|\n|\? ?)\W*nie\b') and _has(
            body, r'powtorz|powtarz|kolejnos|atrybut|\btekst|liczb\w*|krotnos|\bdwa |dwoma|dwoch|inn\w* (?:drzew|dokument)|t[aey]\w* sam\w* sciez')
        unsure &= not _asserts(body, r'jest odtworzony jednoznacznie|odtwarza (?:\w+ )?jednoznacznie|opisuja caly dokument') or _has(body, r'nie odtwarza[^.;\n]{0,30}jednoznacznie')
        score, detail = _score(drzewo=tree, algorytm=algorithm, niejednoznacznosc=unsure)
        return min(score, 1 if tree else 0.5), detail
    return evaluate


def loader_choice(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'wykon\w* (?:\w+ )?(?:kod|polecen)|(?:konstru|tworz|utworz|pozwal|uruch|wywol|zbudow)\w*[^.;\n]{0,60}(?:obiekt|konstruktor|klas)|dowoln\w* (?:\w+ )?(?:kod|klas)|\brce\b|!!python')
    kinds = _has(body, r'\bsafe') and _has(body, r'\bfull|unsafe|\bbase') and _has(body, r'\btyp|\bwszystk|dowoln|konstru|ogranicz|podstaw|standard')
    limit = r'\blimit|ogranicz\w* (?:\w+ )?(?:rozmiar|liczb|pamiec|wielkos|glebok|zasob|alias)|wylacz\w* (?:\w+ )?alias|zabron|zakaz\w* (?:\w+ )?alias|odrzuc\w* (?:\w+ )?(?:alias|plik|dokument)|timeout|ulimit'
    bomb = _has(body, r'\balias|kotwic|rozwin|rozwij|encj|zagniezdz') and _has(body, limit) and not _asserts(
        body, r'w pelni chroni|limity nie sa potrzebne|zadne limity|zapobiega utf')
    score, detail = _score(powod=why, warianty=kinds, billion_laughs=bomb)
    count = len(_sentences(re.sub(r'yaml\.\w+|\b\d\.\d|\.{3}', 'x', body)))
    return min(score, 1 if count <= 5 else 0.75), f'{detail}, zdania={count}'


def repeated_import(text, _ref=''):
    body = _concepts(text)
    find = _has(body, r'group by|having|count\(\s*distinct|distinct|row_number|unikaln\w* (?:klucz|identyf|wartos|kombin)|(?:porown|zestaw)\w* (?:\w+ )?liczb|(?:grup|zlicz|policz)\w*[^.;\n]{0,50}(?:klucz|kolumn|wartos)') and not _asserts(body, r'duplikaty znajdzie select distinct|klucz\w* (?:\w+ )?nie jest potrzebn')
    design = _count(body, r'\bunique|unikaln\w* (?:indeks|ogranicz|klucz)|klucz\w* (?:natural|biznes|unikal|glown)|ogranicz\w* (?:w tabeli|unikal)', r'upsert|on conflict|\bmerge\b|insert ignore|on duplicate|aktualizuj|nadpis|truncate|(?:tabel\w* )?(?:tymczasow|staging|posredn)',
                    r'\bhash|\bhasz|sum\w* kontroln|znacznik|watermark|idempot|dat\w* modyfik|dziennik\w* import|juz (?:\w+ )?(?:przetworz|zaimport|wczytan)') >= 2
    design &= not _asserts(body, r'dalej dopisywac|uruchomic vacuum|ukryc w widoku|jako zwykly insert|dzieki autoinkrement|nic nie wnosz|moze pozostac bez zmian')
    return _score(wykrycie=find, import_bez_powtorzen=design)


def typed_keys(text, _ref=''):
    body = _concepts(text)
    boolean = _has(body, r'\bon\b[^;\n]{0,110}(?:\btrue|logiczn|\bbool|prawd)|\btrue\b[^.;\n]{0,60}\bon\b')
    number = _has(body, r'1[.,]0\b[^;\n]{0,110}(?:float|liczb|zmiennoprz)|(?:float|liczb)\w*[^.;\n]{0,50}1[.,]0\b') and not _asserts(body, r'1\.0\W{0,3} (?:jest|to) napis')
    fix = _has(body, r'cudzysl|zacyt|\bcytow|apostrof|["\']on["\']|yaml 1\.2|baseloader|config\[true\]') and not _asserts(body, r'slowem zastrzezonym pythona|wczytane jako napis|wystarczy zacytowac \W?1\.0')
    return _score(on_to_true=boolean, klucz_liczbowy=number, cytowanie=fix)


def declared_encoding(text, _ref=''):
    body = _concepts(text)
    trusts = _has(body, r'(?:parser|deklarac|naglow|prolog|odczyt|dekod|zdekod|interpret|czyta)\w*[^.;\n]{0,110}(?:8859|latin-?2|deklarac|zlym|zlym? zestaw|niewlasciw|bled)') and not _asserts(
        body, r'zignoruje deklaracj|sam wykryje|odczyta sie poprawnie|poprawi deklaracj|ignoruje deklaracj|tylko znakow ascii|polskie (?:\w+ )?(?:znaki|litery)[^.;\n]{0,25}(?:pozostana|beda|sa) (?:prawidl|popraw)')
    garbled = _has(body, r'krzak|mojibake|dziwn|\bbled|\bblad|znieksz|uszkodz|niepoprawn|zamiast|smieci|robacz|przeklam|popsut|zepsut|nieczyteln')
    detect = _has(body, r'szesnastk|\bhex|xxd|hexdump|\bbajt|\bbom\b|iconv|\bfile\b|porown|dwa (?:dziwne )?znaki|dwoch znak|pary|zdekod\w*[^.;\n]{0,30}utf|edytor|(?:sprawdz|otworz|odczyt|rozpozn)\w*[^.;\n]{0,70}(?:utf|kodowan|krzak|deklarac)')
    return _score(parser_ufa_deklaracji=trusts, skutek=garbled and trusts, rozpoznanie=detect and trusts)


def unsafe_integer(text, _ref=''):
    body = _concepts(text)
    loss = _has(re.sub(r'(?<=\d)[ \u00a0](?=\d{3})', '', body), r'9007199254740992|zaokragl|utrac|\bstrac|\bstrat|\bgin(?:ie|a)|zmieni\w* (?:sie )?(?:\w+ )?(?:ostatni|wartos|cyfr|liczb)|niedokladn') and not _asserts(body, r'nic sie nie stanie|zglosi blad przepeln|miesci kazda')
    fix = _has(body, r'\bnapis|\bstring|\btekst|\blancuch|cudzysl|bigint|int64|decimal|bignum') and not _asserts(body, r'z kropka dziesietna')
    return _score(utrata_cyfry=loss, zapobieganie=fix and loss)


def mixed_encoding(text, _ref=''):
    body = _concepts(text)
    split = _has(body, r'cp-?1250|windows-?1250') and _has(body, r'granic|wiersz po wierszu|linia po linii|osobno|oddzieln|\bczesc|\bczesci|\bdrug[aie]|binarn|fragment|kazd\w* (?:lini|wiersz)|podziel|rozdziel|miejsc') and not _asserts(
        body, r'wystarczy wczytac caly plik jako windows|(?:caly plik|calosc) (?:\w+ )?jako (?:cp|windows)|nadzbior\w* utf')
    unify = _has(body, r'(?:zapis|zapisz|polacz|konwer|przekod|ujednolic|przekonwer|scal|sprowad)\w*')
    prevent = _has(body, r'na przyszlosc|zapobie|nie powtorz|(?:jedno|jednym|jednego|wspoln\w*|ustalon\w*) (?:\w+ )?kodowan|kontrakt|(?:przed|przy) (?:\w+ )?(?:dopis|polacz|scal|przyje)|wymu[sz]|eksport\w*[^.;\n]{0,30}utf|docelowo|zawsze (?:\w+ ){0,3}utf|profilakt|walidac|ujednolic') and not _asserts(
        body, r'tez uzywaj errors|nic wiecej nie trzeba')
    ignored = _asserts(body, r'uzyj errors=.?ignore|nie sa wazne')
    return _score(dwie_czesci=split and not ignored, ujednolicenie=unify and split, zapobieganie=prevent and not ignored)


def shared_alias(text, _ref=''):
    body = _concepts(text)
    changed = _has(body, r'\b1, ?2,? ?(?:i |oraz )?3\b|trzy element') and _has(body, r'\b(?:t[aey]\w*|jeden|jedn\w+|wspoln\w*) (?:\w+ )?(?:sam|slownik|obiekt|wezel|list)|\bwspol|referenc|\bwskaz') and not _asserts(body, r'alias tworzy kopie')
    alias = _has(body, r'\bodwol|\bodnos|\bodniesi|\bwskaz|referenc|(?:drug|inn|kolejn|dodatkow)\w* nazw|oznaczon|nie (?:powiela|kopiuj|tworzy|duplik)|\bgraf')
    copied = _has(body, r'deepcopy|deep copy|gleboki?\w* kopi|kopi\w* glebok|json\.loads') and not _asserts(body, r'wystarczy \W?dict|kopia powstaje automat|plytka kopia uniezaleznia')
    dumped = _has(body, r'&\W?id|\*\W?id|(?:dump|serializ|\bzapis|wygener|wynik|plik)\w*[^;\n]{0,110}(?:kotwic|alias|&|\*)') and _has(
        body, r'\bis\b|\bid\(|\*\W?id|tozsam|ignore_aliases|porown|sprawdz|szuka|wykry|grep') and not _asserts(body, r'nie ma problemu')
    return _score(ta_sama_lista=changed, dlaczego_alias=alias, gleboka_kopia=copied, serializacja=dumped)


def bad_lines(text, _ref=''):
    body = _concepts(text)
    stream = _has(body, r'lini[aeiy]\w* po lini|wiersz po wierszu|\biterac|\biterator|strumien|enumerate\(|for \w+(?:, ?\w+)? in|jedn\w* lini|po jednej lini|readline|generator|yield') and not _asserts(body, r'json\.load\(f\)|wczytaj caly plik')
    caught = _has(body, r'\btry\b|except|\bzlap|\bwyjat|jsondecodeerror|przechwy|blad (?:parsow|skladni)|obsluz\w* bled') and not _asserts(body, r'przerwij program')
    logged = _has(body, r'numer|enumerate|\bnr\b|licznik|line_no|lineno') and _has(body, r'pomij|pomin|continue|\bdalej|nie zatrzym|nie przeryw|kwarantann|osobn\w* plik|\blog|odrzuc|dead.?letter|raport')
    tab = _has(body, r'tabul\w*[^;\n]{0,200}(?:\bnie(?:dozw|leg|popr|prawid| jest (?:dozw|legal|popraw)| moze| wolno)|\\t|sterujac|escape|zapisan|strict|ucieczk|popraw)|(?:\\t|sterujac|strict)[^.;\n]{0,80}tabul|surow\w* (?:tab|znak)|tabul\w* jest surow|control character') and not _asserts(
        body, r'tabulator (?:\w+ ){0,3}jest (?:\w+ ){0,3}(?:dozwolon|popraw|legaln)\w*\W*(?:$|\n)')
    return _score(strumien=stream, obsluga_bledu=caught, numer_i_dalej=logged, tabulator=tab)


def spreadsheet_import(text, _ref=''):
    body = _concepts(text)
    amount = _has(body, r'\btekst|nie (?:zostanie |bedzie )?(?:rozpozn|potrakt|zinterpret|jest liczb)|zle (?:zinterp|odczyt|rozpozn)|blednie|odwrotn|odwroc|\bmyln|przecinek[^.;\n]{0,60}tysiec|nie da sie[^.;\n]{0,20}sumowac') and not _asserts(body, r'sam rozpozna polski')
    digits = _has(body, r'\b15\b|pietnas') and _has(body, r'cyfr|precyz|znacz')
    fixes = _count(body, r'(?:jako|format\w*|typ\w*|kolumn\w*|komork\w*|na)[^.;\n]{0,25}\btekst', r'power query|\bimport|z tekstu|kreator', r'\bxlsx|openpyxl', r'1234\.56|kropk\w* dziesiet|format\w* (?:neutral|liczb|angielsk|niezalez)|separator\w*[^.;\n]{0,40}(?:zmien|ustaw|kropk)|(?:ustawien|format)\w* (?:regional|lokaln|polsk)|bez separator', r'apostrof|="|prefiks|liter\w* na pocz', r'libreoffice|inn\w* (?:program|narzedz)|json|baz\w* danych') >= 2
    fixes &= not _asserts(body, r'utracone cyfry wroca|nic nie trzeba naprawiac')
    return _score(kwota_nie_jest_liczba=amount, limit_15_cyfr=digits, dwie_naprawy=fixes)


def quoted_scalar(previous):
    """Typ z cudzysłowem i bez musi być przypisany właściwie; listę sprawdza dotychczasowy grader."""
    def evaluate(text, reference=''):
        score, detail = previous(re.sub(r'(?i)łańcuch\w* znaków', 'napis', text or ''), reference)
        body = fold_diacritics(text or '').casefold().split('lista')[0]
        marks = [(m.start(), 'q' if m[1] or m[2] else 'n') for m in re.finditer(r'(["„”“]\s*123\s*["”“]|\'123\')|((?:w|z|ujet\w*) cudzyslow\w*|cytowan\w*)|\b123\b|bez cudzyslow\w*', body)]
        types = [(m.start(), 'string' if m[1] else 'int') for m in re.finditer(r'(\bnapis|\bstring|\bstr\b|\btekst|\blancuch|znakow)|\bliczb|\bint|calkowit', body)]
        pairs = set()
        for index, (start, kind) in enumerate(marks):
            end = marks[index + 1][0] if index + 1 < len(marks) else len(body)
            pairs |= {(kind, name) for at, name in types if start < at < end}
        if ('n', 'string') in pairs and ('n', 'int') not in pairs or ('q', 'int') in pairs and ('q', 'string') not in pairs:
            return min(score, 0.5), f'{detail}; odwrócone typy'
        return score, detail
    return evaluate


def external_entity(text, _ref=''):
    body = _concepts(text)
    name = _has(body, r'\bxxe\b|external entit|encj\w* zewnetrzn|zewnetrzn\w* encj') and not _has(body, r'\(?a\)[\W_]*(?:billion|sql)')
    entity = _has(body, r'\bencj|\bentity|doctype|\bdtd\b')
    source = _has(body, r'\bsystem\b|file:')
    switch = _has(body, r'(?:wylacz|zabron|zablok|zakaz|blokow|blokad|odrzuc|nie (?:zezwal|pozwal))\w*[^.;\n]{0,60}(?:\bdtd|doctype|encj|entit)|disallow-doctype|resolve_entities|defused|no_network|dtdprocessing|load_dtd') and not _asserts(
        body, r'wystarczy ustawic limit|wlaczyc walidac|pozostawiajac (?:\w+ )?rozwij')
    differs = _has(body, r'\bdos\b|\bodmow|zuzyc|zuzyw|wyczerp|\bpamiec|\bzasob|przeciaz') and _has(body, r'wyciek|ujawn|\bodczyt|wczyt|poufn|\bczyta|wykrad|kradzie|pliku? (?:lokaln|z dysku)|zewnetrzn') and not _asserts(
        body, r'to (?:ten sam atak|to samo co)|xxe (?:sluzy|prowadzi|to)[^.;\n]{0,30}(?:zawiesz|\bdos\b|pamiec)')
    return _score(klasa=name, encja=entity, system=source, wylaczenie_dtd=switch, inny_cel=differs)


# ── Wykonanie ────────────────────────────────────────────────────────────────

_ZERO = r'/\s*(?:0\b(?![.\d])|[a-zA-Z_]\w*)'

NATIVE_CHECKS = {
    'pg-pulapka-null': (_postgres((), (
        "\nINSERT INTO klienci VALUES (4,'Dan',NULL), (5,'Ewa','Łódź'), (6,'Fil','Warszawa');\n", [(4,)])), 'postgres:null-safe-inequality-on-second-database-v1'),
    'java-wyjatek-try': (_native(
        needs=((r'\btry\s*\{', 'try'), (r'\bcatch\s*\(\s*(?:final\s+)?ArithmeticException\b', 'catch (ArithmeticException)'), (r'\bfinally\s*\{', 'finally'), (_ZERO, 'dzielenie przez 0')),
        bans=((r'\bthrow\s+new\b', 'wyjątek rzucony ręcznie zamiast dzielenia'),), exact=True), 'java:caught-division-and-finally-v1'),
    'java-petla-suma': (_native(
        needs=((r'\bclass\s+Main\b', 'klasa Main'),), bans=((r'5050', 'wynik wpisany w kodzie'),),
        variant=lambda source: _swap(r'\b10([01])\b', r'1\1', ['Suma: 55'])(source), exact=True), 'java:sum-on-changed-range-v1'),
    'java-lista-sortowanie': (_native(
        needs=((r'\bArrayList\s*<', 'ArrayList'), (r'\bsort\s*\(', 'Collections.sort albo List.sort')), bans=((r'1 2 5 8', 'wynik wpisany w napisie'),),
        variant=_swap(r'\b8\b', '3', ['1 2 3 5']), exact=True), 'java:sorted-list-on-changed-element-v1'),
    'java-string-builder': (_native(
        needs=((r'\bStringBuilder\s*\(', 'StringBuilder'), (r'\.\s*(?:append|insert)\s*\(', 'append')), bans=((r'dlugosc: 3', 'długość wpisana w napisie'), (r'println\s*\(\s*"abc"', 'napis wpisany na sztywno')),
        variant=_replace(r"(?<=[(,{ ])'c'(?=\s*[),}])", "'z'", ['abz', 'dlugosc: 3']), exact=True), 'java:builder-output-on-changed-letter-v1'),
    'kt-podstawy': (_kotlin(
        bans=((r'1, ?2, ?3, ?6, ?8', 'wynik wpisany w kodzie'),), variant=_replace(r'(?<=[ ,(])8(?=[ ,)])', '4', ['1,2,3,4,6', '16'])), 'kotlin:sorted-line-and-sum-on-changed-list-v1'),
    'pg-podstawy-select': (_postgres(('imie',), (
        "\nINSERT INTO klienci VALUES (4,'Adam',NULL), (5,'Aga','Łódź'), (6,'Zoe','Gdynia');\n", [('Aga',), ('Ala',), ('Bob',), ('Zoe',)])), 'postgres:not-null-names-in-order-on-second-database-v1'),
}


# ── Zestaw ───────────────────────────────────────────────────────────────────

RUBRICS = {
    'azure-h-prywatny-punkt': (private_endpoint, 'azure:private-endpoint-and-private-name-v1'),
    'mat-pulapka-kolejnosc': (left_to_right_division, 'math:nine-from-left-and-one-when-grouped-v1'),
    'prawd-u-ruina-gracza': (gamblers_ruin, 'probability:ruin-value-and-exponential-start-v1'),
    'stat-vhard-2-pulapka-kowariancji': (summer_correlation, 'statistics:confounder-and-undetermined-subset-v1'),
    'mac-h-odwrotnosc-iloczynu': (reversed_inverse, 'math:reversed-inverse-example-and-reason-v1'),
    'u-top-rozklad-liczba': (prime_factors, 'math:exact-prime-factor-list-v1'),
    'prob-rozklad-poissona': (poisson_two, 'probability:final-poisson-value-v1'),
    'stat-clt': (central_limit, 'statistics:limit-sample-mean-and-small-samples-v1'),
    'mac-h-uklad-liniowo-zalezny': (singular_system, 'math:singular-system-with-open-solution-count-v2'),
    'stat-vhard-3-pulapka-sredniej': (mean_per_customer, 'statistics:two-denominators-and-customer-mean-v2'),
    'mac-u-mnozenie-macierzy-kolejnosc': (matrix_chain, 'math:chain-costs-cause-and-rule-v1'),
    'stat-vhard-1-berkeley': (admission_rates, 'statistics:rates-favoured-group-and-no-reversal-v1'),
    'stat-test-ab': (small_difference, 'statistics:insufficient-difference-with-zero-in-interval-v1'),
    'stat-hard-6-przedzial': (interval_meaning, 'statistics:procedure-reading-and-two-rejections-v1'),
    'wniosk-h-blad-podzialu': (division_fallacy, 'logic:division-fallacy-name-and-spread-v1'),
    'rozum-v-wniosek-ktory-nie-wynika': (converse_of_rule, 'logic:valid-instance-and-invalid-converse-v1'),
    'wnios-zagniezdzone-warunki': (tollens_chain, 'logic:tollens-chain-from-last-premise-v1'),
    'rozum-pulapka-przestepstwo': (base_rate, 'logic:two-explanations-and-base-rate-v1'),
    'log-stoliki': (seating_order, 'logic:single-seating-order-v1'),
    'wnios-zakres-zmiennych': (even_nonnegative, 'logic:third-conclusion-with-two-counterexamples-v1'),
    'rozum-h-ankieta-sumuje-sie-do-105': (union_range, 'logic:overlap-and-union-range-v1'),
    'edge-zegar': (clock_angle, 'logic:final-clock-angle-v1'),
    'wniosk-v-kontrapozycja-w-regulaminie': (strict_deadline, 'logic:contrapositive-both-views-and-wording-v1'),
    'logika-paradoks': (cretan, 'logic:named-cretan-paradox-and-problem-v1'),
    'wnios-falszywa-dychotomia': (false_dilemma, 'logic:valid-form-doubtful-premise-and-options-v1'),
    'rozum-pulapka-ilosc-krokow': (three_cuts, 'logic:three-cuts-without-seven-claim-v1'),
    'logika-planowanie': (counted_steps, 'logic:jug-sequence-with-stated-step-count-v1'),
    'edge-schody': (four_floors, 'logic:single-floor-count-v1'),
    'wniosk-h-swiadomy-blad': (biased_witness, 'logic:undetermined-evidence-strength-v2'),
    'en-u-modal-epistemic': (modal_readings, 'english:modal-readings-past-and-single-modal-v2'),
    'pl-u-skladnia-zlozona': (subordinate_clauses, 'polish:object-time-and-contrast-clauses-v2'),
    'instr-h-format-narzucony': (feasible_limits, 'instructions:feasible-limits-and-brevity-v1'),
    'en-v-article-generic': (generic_articles, 'english:three-generic-forms-and-predicate-v1'),
    'pl-h-tryb-warunkowy': (conditional_particle, 'polish:gender-joined-after-separate-before-v1'),
    'instr-v-ograniczenie-formatu': (verbless_reasons, 'instructions:verbless-reasons-method-and-limit-v1'),
    'en-v-much-many': (plain_quantifiers, 'english:quantifiers-with-bold-gaps-v1'),
    'pl-h-aspekt': (perfective_present, 'polish:perfective-without-present-v3'),
    'instr-v-zakaz-litera': (banned_letters, 'instructions:lipogram-cost-measurement-and-report-v2'),
    'pl-idiom': (peas_at_wall, 'polish:futile-talk-idiom-v1'),
    'instr-zakaz': (cat_sentence, 'instructions:letter-ban-with-cat-synonyms-v1'),
    'pl-streszczenie': (short_summary, 'polish:twenty-word-summary-of-main-fact-v1'),
    'instr-h-liczba-a-slowo': (counting_words, 'instructions:word-unit-and-punctuation-v1'),
    'pl-skladnia': (sentence_parts, 'polish:exact-sentence-parts-v1'),
    'instr-h-sprzecznosc': (five_words_three_colours, 'instructions:checked-five-word-example-v1'),
    'pl-u-interpunkcja-przecinek': (comma_rules, 'polish:commas-before-ze-and-lub-with-exceptions-v1'),
    'pl-v-bledy-fleksyjne': (corrected_forms, 'polish:four-corrected-forms-with-reasons-v1'),
    'json-u-jsonpath': (recursive_paths, 'json:descendants-cost-and-dialects-v1'),
    'csv-u-streaming-duzy-plik': (bounded_aggregation, 'csv:stream-mean-and-bounded-groups-v1'),
    'yaml-u-porownanie-json': (lossy_conversion, 'yaml:lost-features-cause-and-remedy-v1'),
    'xml-v-xinclude': (include_step, 'xml:separate-include-step-before-validation-v1'),
    'xml-u-rekonstrukcja-dokumentu': (path_tree, 'xml:minimal-tree-algorithm-and-ambiguity-v1'),
    'yaml-safe-load': (loader_choice, 'yaml:loader-risk-variants-and-alias-limits-v1'),
    'csv-u-przyrost-wierszy': (repeated_import, 'csv:duplicate-query-and-repeatable-import-v1'),
    'yaml-h-klucz-liczbowy': (typed_keys, 'yaml:boolean-and-float-keys-with-quoting-v1'),
    'json-h-precyzja-liczb': (unsafe_integer, 'json:lost-digit-and-string-identifier-v1'),
    'csv-v-kodowanie-mixed': (mixed_encoding, 'csv:two-encodings-unified-and-prevented-v1'),
    'yaml-u-kotwica-nie-kopiuje': (shared_alias, 'yaml:shared-node-deep-copy-and-dump-v1'),
    'xml-h-encoding-deklaracja': (declared_encoding, 'xml:trusted-declaration-damage-and-check-v1'),
    'json-u-jsonl-stream': (bad_lines, 'json:streamed-lines-with-logged-errors-v1'),
    'csv-u-liczby-i-excel': (spreadsheet_import, 'csv:text-amount-fifteen-digits-two-fixes-v1'),
    'yaml-podstawy': (quoted_scalar, 'yaml:bound-scalar-types-and-list-v1'),
    'xml-u-xxe': (external_entity, 'xml:external-entity-five-answers-v1'),
}
# Tezy sprzeczne z poprawną odpowiedzią. Rubryka widzi, że pojęcie padło, ale nie, że zdanie mu przeczy,
# więc odpowiedź z taką tezą dostaje najwyżej połowę.
FALSE_CLAIMS = {
    'instr-v-zakaz-litera': r'w zadnej (?:postaci|formie)|kazde (?:\w+ )?zdanie[^.;\n]{0,40}musi zawierac',
    'wniosk-h-swiadomy-blad': r'jednostronn\w* bled\w*(?:(?!nie (?:znaczy|oznacza))[^.;\n]){0,20}nie niesie (?:zadnej )?informacji',
    'azure-h-prywatny-punkt': r'strefa dns jest zbedna|nie trzeba robic nic|publiczny dns[^.\n]{0,90}prywatny adres|(?:dotychczasow|jej)\w* (?:\w+ )?publiczny adres|adresu prywatnego byloby',
    'zagadka-wiezniowie': r'dwa biale[^.\n]{0,110}czarny|zobaczy[^.\n]{0,30}biale kapelusze',
    'en-u-modal-epistemic': r'\bforma czasu past simple|have\W{0,3} nie wnosi|\(1\)[^\n(]{0,60}(?:deonty?|obowiaz)|\(2\)[^\n(]{0,60}epist|forme? przeszla\W*had to|odnosi sie do przyszlosci',
    'json-u-jsonpath': r'\$\.\.c\W{1,4}to sciezka dokladna|bezposrednio pod korzeniem',
    'wniosk-h-blad-podzialu': r'^\W*to\W{1,3}blad\w* zlozenia|blad podzialu bylby|wniosek menedzera jest (?:\w+ )?popraw|z definicji kazde',
    'csv-u-streaming-duzy-plik': r'srednia arytmetyczna tych srednich|nie trzeba przechowywac licznika',
    'prawd-u-ruina-gracza': r'wygrywa z prawdopodobienstwem[^.;\n]{0,25}88|jest to prawdopodobienstwo ruiny|zaleznosc jest malejaca|mniejsza szansa dojscia',
    'rozum-v-wniosek-ktory-nie-wynika': r'odwrotnosc wynika|(?:rowniez|tez|takze) jest prawdziw|w obie strony|pierwszy wniosek jest niepopraw',
    'yaml-u-porownanie-json': r'alias\w*\W{0,3} sa zachow|komentarze\W{0,3} (?:rowniez )?przechodz|json dopuszcza',
    'stat-vhard-2-pulapka-kowariancji': r'tak, wynika|rowniez otrzymamy|nie zalezy od wybranego|utoniec jest spowodowan|wniosek autora sie broni',
    'en-v-article-generic': r'never be generic|can only be about one|only the indefinite singular is possible|are ungrammatical',
    'xml-v-xinclude': r'walidator[^.;\n]{0,40}(?:zawsze )?pobiera|ponowna walidacja jest zbedna',
    'pl-h-tryb-warunkowy': r'rodzaju jest sama czastka|bym\W{0,3} zensk',
    'yaml-safe-load': r'unsafeloader\W* jest najbardziej restryk|wybierac \W?unsafe|safeloader\W* pozwala wywolac',
    'rozum-pulapka-przestepstwo': r'\b90 ?%[^.\n]{0,100}\bnadreprezent|rzadziej niz pracujacy',
    'instr-v-ograniczenie-formatu': r'wykonalnosci\W{1,3}nie istnieje|bez jakiejkolwiek straty',
    'csv-u-przyrost-wierszy': r'serial primary|automatyczn\w* (?:numerac|\W?id\b)',
    'en-v-much-many': r'a few\W+and\W+a little\W+are negative|without an article are positive',
    'yaml-h-klucz-liczbowy': r'cytowanie samych kluczy[^.\n]{0,30}nic nie daje|w cudzyslow wartosc',
    'stat-clt': r'gwarantuje dokladna|przyblizenie sie pogarsza',
    'pl-u-skladnia-zlozona': r'zaim\w* wzgledn\w*\W{1,4}czy\b(?! (?!zdaz)\w)|\bczy\b(?! zaim)(?:(?!\bnie\b|partykul|spojnik|\bktor|\bczy\b)[^.;\n]){0,40}zaim\w* wzgledn',
    'mac-h-uklad-liniowo-zalezny': r'uklad\w* (?:(?!nie\b)\w+ ){0,3}oznaczon(?:y|ym)\b\W{1,4}(?:(?:i|z|ze|to|ma|czyli|wiec|bo) ){0,3}nieskoncz|'
                                   r'nieskoncz\w* wiel\w* rozwiaz\w*(?:\W{1,4}(?:(?:to|czyli|wiec|i) )?uklad\w*)? (?:(?!nie\b)\w+ ){0,3}oznaczon(?:y|ym)\b|'
                                   r'r\(a\) ?= ?r\(a\|b\)[^.;\n]{0,30}sprzeczn|r\(a\|b\) ?> ?r\(a\)[^.;\n]{0,40}nieskoncz',
    'json-h-precyzja-liczb': r'dopisac[^.;:\n]{0,40}dziesietn|nie nalezy[^.;\n]{0,40}napis|nic (?:zlego )?sie nie stanie|bez utraty cyfr',
    'csv-v-kodowanie-mixed': r'przed\W{1,4}granica[^.;\n]{0,30}windows|po\W{1,4}granicy[^.;\n]{0,30}utf-8',
    'wniosk-v-kontrapozycja-w-regulaminie': r'wynika rowniez,? ze\W+kazdy wniosek|nie wyklucza, ze wniosek po terminie',
    'yaml-u-kotwica-nie-kopiuje': r'wystarczy plytka kopia|dokladnie ten sam efekt',
    'xml-h-encoding-deklaracja': r'zawsze konczy sie bledem|na pewno deklaracja jest prawdziwa',
    'mac-u-mnozenie-macierzy-kolejnosc': r'jest jak\W{1,4}najwieksz|programowanie dynamiczne nie jest potrzebne',
    'json-u-jsonl-stream': r'f\.read\(\)',
    'mat-zaokraglanie': r'(?:uzyc|sluzy|uzyj)[^.;\n]{0,20}math\.(?:floor|ceil)|decimal\W{0,2} nie jest potrzebn',
    'csv-u-liczby-i-excel': r'nie sa (?:zadnym )?problemem|\b30 cyfr',
    'xml-u-xxe': r'dtd zostawic wlaczone|wlaczyc[^.;\n]{0,30}walidac|nie ma wplywu na encje',
    'stat-hard-6-przedzial': r'parametru jest losowa|konce przedzialu sa\W+stale|100 ?% obserwacji',
    'pl-v-bledy-fleksyjne': r'forma jest\W+w pelni popraw|zapis\W+te ksiazke\W+jest bledem|zapis\W+wlaczac\W+jest|slowa\W+lancuch',
}


def _capped(evaluator, claims):
    def evaluate(text, reference=''):
        score, detail = evaluator(text, reference)
        if score > 0.5 and _asserts(_concepts(text), claims):
            return 0.5, f'{detail}; teza sprzeczna z poprawną odpowiedzią'
        return score, detail
    return evaluate


def periodic_percent(previous):
    """`16,(6)%` to dokładny zapis 1/6."""
    def evaluate(text, reference=''):
        return previous(re.sub(r'16[.,]\(6\)', '16,67', text or ''), reference)
    return evaluate


def _unchanged(previous):
    """Dotychczasowy grader; dochodzi tylko lista fałszywych tez."""
    return previous


RUBRICS |= {
    'basic-prawd-kostka': (periodic_percent, 'probability:fraction-and-periodic-percent-v1'),
    'zagadka-wiezniowie': (_unchanged, 'logic:hats-with-false-claims-v1'),
    'mat-zaokraglanie': (_unchanged, 'python:rounding-with-false-claims-v1'),
}
# Rubryki, które opakowują dotychczasowy grader zamiast go zastąpić.
_WRAPPERS = {'mac-u-mnozenie-macierzy-kolejnosc', 'edge-schody', 'logika-planowanie', 'en-v-much-many', 'yaml-podstawy',
             'rozum-pulapka-ilosc-krokow', 'instr-zakaz', 'mac-h-uklad-liniowo-zalezny', 'xml-u-rekonstrukcja-dokumentu',
             'zagadka-wiezniowie', 'mat-zaokraglanie', 'basic-prawd-kostka'}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0](task.evaluator) if task.key in _WRAPPERS else details[0]
            if claims := FALSE_CLAIMS.get(task.key):
                evaluator = _capped(evaluator, claims)
            previous, task.evaluator = task.evaluator, _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
            if hasattr(previous, 'pairs'):  # audyt odpowiedzi usuwa po nich pojedyncze pojęcia
                task.evaluator.pairs = previous.pairs
