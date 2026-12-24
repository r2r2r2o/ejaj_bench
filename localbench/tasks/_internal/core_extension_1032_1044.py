"""Gradery kanału B dla partii core-v1 1032–1044: zadania wcześniej uznane za bliskie duplikaty.

Rubryki sprawdzają to, czego nie sprawdza karta wskazana dawniej jako odpowiednik.
`xml-parse` i `v-top-regex-email` są wykonywane; ich testy są w plikach zadań.
"""

import re

from localbench.static_eval import reject_specific_claim
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts, _together
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.core_extension_982_1031 import _adjacent


def two_deviations(text, _ref=''):
    body = _concepts(text).translate({0x2212: '-', 0x2013: '-'})
    both = _has(body, r'\bobaj|\bobydwaj|\bobie\b|\boba\b|kazdy z nich') and not _asserts(body, r'zaokragleni|tylko kierownik|jest zawsze bled')
    swapped = _asserts(body, r'przez n(?! ?- ?1)[^.;\n]{0,25}dla prob|n ?- ?1[^.;\n]{0,40}(?:cala populacj|dla populacj)')
    whole = _has(body, r'populac|sam\w* tych|tylko (?:te|tych|tego)|cal\w* zbior') and not swapped
    sample = _has(body, r'\bprob[aykie]\w*|estymat|oszacow|bessel|wnioskuj') and _has(body, r'n ?- ?1|przez 4|8 ?/ ?4|n-1') and not swapped
    return _score(obie_poprawne=both, n_dla_calosci=whole and both, n_minus_1_dla_proby=sample and both)


def three_islanders(text, _ref=''):
    found = re.findall(r'\ba\s*[:=-]\s*(rycerz|lotr)\W+b\s*[:=-]\s*(rycerz|lotr)\W+c\s*[:=-]\s*(rycerz|lotr)', re.sub(r'[*`_]', '', _text(text)))
    return float(found[-1:] == [('rycerz', 'lotr', 'lotr')]), f'typy={found[-1:]}'


def zero_determinant(text, _ref=''):
    body = _concepts(text)
    verdict = _has(body, r'kolega|kolegi|student\w* (?:sie )?(?:myli|pospiesz|nie ma)|nie oznacza|wyklucza tylko|jednoznaczn') and not _asserts(
        body, r'racje ma student|zawsze ma nieskoncz|nigdy nie ma rozwiaz')
    compared = _has(body, r'\brzad|\brzed|\brank|\brz\s*\(|kronecker|capell') and _has(body, r'rozszerz|dopisan|dolacz|uzupeln|a\s*\|\s*b|wyrazow wolnych')
    outcomes = compared and _has(body, r'nieskoncz') and _has(body, r'sprzeczn|nie ma rozwiaz|brak\w* rozwiaz|zadn\w* rozwiaz')
    return _score(kto_ma_racje=verdict, porownanie_rzedow=compared, dwa_przypadki=outcomes)


def skipped_zero_count(text, _ref=''):
    body = _concepts(text)
    rejected = _has(body, r'nie istnieje|nie ma (?:takie|liczb)|(?:^|\n|odpowiedz\W{0,4})\W*nie\b') and not _asserts(body, r'\btak, (?:n\b|istnieje|taka)|taka liczba istnieje')
    if not rejected:
        return 0.0, 'brak odrzucenia'
    jump = _has(body, r'\b24\b') and _has(body, r'\b25\b') and _has(body, r'\b(?:6|szesc|szesciu)\b') and _has(body, r'\bdw(?:a|ie|och)\b|podwojn|5\s*[·*×]\s*5|kwadrat|(?:n|25)\s*/\s*25|5\s*\^\s*2|5²|\+\s*1')
    return 0.25 + 0.75 * jump, f'odrzucenie=True, przeskok={jump}'


def wrong_boiling_point(text, _ref=''):
    body = _concepts(text)
    true_value = _together(body, r'(?<!\d)100(?!\d)', r'\bwrze|wrzen|\bstopni|°|\bc\b')
    rejected = _has(body, r'falszyw|\bbled|\bblad|nieprawd|niepoprawn|a nie|nie (?:w )?50|w rzeczywistosci|naprawde|nie wrze')
    return float(true_value and rejected), f'wrzenie_100={true_value}, odrzucenie={rejected}'


def oblique_basis(text, _ref=''):
    body = _concepts(text)
    why = _has(body, r'prostopad|ortogonal|iloczyn') and _has(body, r'miesza|naklad|zachodz|podwojn|dwa razy|osobno|niezalezn|dodatkow|\bczesc|skladow\w* (?:w |z )?drug|pomija|niezerow|(?:tylko|jedynie) (?:dla|gdy|w)|≠ ?0')
    why &= not _asserts(body, r'poprawne dla kazdej|nie tworza bazy')
    how = _has(body, r'uklad\w* (?:\w+ )?(?:\w+ )?rown|rownani\w* (?:\w+ )?z (?:dwiema|dwoma) niewiadom|cramer|eliminac|gauss|macierz\w* (?:odwrotn|gram)|odwr\w* macierz|⁻¹|\^\s*\{?\s*-\s*1|\bb-1|wyznacznik') and not _asserts(body, r'podzielic oba')
    return _score(dlaczego_rzut_zawodzi=why, uklad_rownan=how)


def _memory_kills(text, _ref=''):
    body = _concepts(text)
    ceiling = _adjacent(body, r'\blimit|sufit', r'nisk|za mal|mniejsz|przekr|szczyt|powyzej|\b137\b|oom|zabij|ubij') and not _asserts(body, r'limit pamieci jest za wysoki')
    floor = _adjacent(body, r'request|gwaranc|minimum', r'\bbrak|zbyt mal|za mal|\bbez\b|zanizon|nie (?:ma|podano|ustaw)|za nisk') and _has(
        body, r'evict|eksmis|presj|przepeln|przeciaz|za duzo|zbyt wiele|brakowac|usuwa|nadmiern|upakow|overcommit|nadsubskr')
    floor &= not _asserts(body, r'drugiej przyczyny nie ma|niczego nie psuje')
    placement = _has(body, r'schedul|planist|planow|rozmieszcz|harmonogram') and _together(
        body, r'request|gwaranc|minimum|deklarac|tej wartosci|zero', r'\bsum|podstaw|rezerw|uwaza|zaklada|nie wie|zmiesc|sluz|upakow|oblicz|wybier|decyd|wolne')
    placement &= not _asserts(body, r'nie wplywa na wybor wezla')
    return _score(limit=ceiling, brak_requests=floor, planowanie=placement)


def tense_with_time(text, _ref=''):
    body = _concepts(text).replace('’', "'")
    why = _has(body, r'yesterday|wczoraj') and _has(body, r'zakoncz|zamkn|okreslon|konkretn|dokladn|finished|skonczon|past simple|punkt\w* w przeszl')
    why &= not _asserts(body, r'zdanie jest poprawne')
    past = _has(body, r'\bsaw him\b|\bdid see him')
    perfect = _has(body, r"(?:\bhave|\bi've|'ve)\s+(?:(?:already|just|never|often|only|recently)\s+)?seen him(?!\W{0,3}(?:yesterday|last))")
    meanings = past and perfect and not _asserts(body, r'znacza to samo')
    return _score(powod=why, dwie_wersje=meanings)


def lost_last_element(text, _ref=''):
    body = _concepts(text)
    signal = _has(body, r'wylacz|otwart|exclusive|pomija (?:\w+ )?(?:koniec|gorn|ostatni)|ani razu|konczy sie na|bez (?:gornej|ostatni)|jednoelement|jednym element|pojedyncz\w* element|jeden (?:indeks|element|krok) za|o jeden|odejm|odjec|skrajn|brzegow|len\s*\([^)]*\)\s*-\s*1')
    signal &= not _asserts(body, r'petla jest poprawna|obejmuje wszystkie element')
    places = _count(body, r'\[\s*:\s*-\s*1\s*\]|wycin|\bslice|plasterk', r'\bwhile\b|<=', r'binarn', r'stronic|paginac|\bstron', r'\bdat|\bdni\b', r'\bbufor|znak\w* konc|\bnul\b|tablic\w* w c',
                    r'sasiad|\[\s*i\s*[+-]\s*1\s*\]', r'indexerror|poza zakres', r'przedzial|zakres\w* (?:dat|od)', r'\bsubstring|\bnapis|podciag', r'okn\w* przesuw|okien', r'\bmatryc|macierz|zagniezdz') >= 2
    places &= not _asserts(body, r'nie wystepuje nigdzie')
    return _score(rozpoznanie=signal, inne_miejsca=places)


def _halving_depth(text, _ref=''):
    body = _concepts(text)
    depth = _has(body, r'\blog|(?:okolo|ok|~|≈|tylko)\s*2[01]\b|\b2[01]\s*(?:zywych )?(?:ram|poziom)') and not _asserts(body, r'glebokosc rowna n|milion ramek')
    cause = depth and _has(body, r'ramk|ramek|ramce') and _has(body, r'ogromn|\bduz|rozmiar|lokaln|\bkopi|nierown|nie jest rown|warun\w* (?:kon|stop|baz)|\bblad')
    fixes = _count(body, r'jawn\w* stos|wlasn\w* stos|iterac|zastapic rekurenc|\bpetl', r'\bster[tc]|(?:zmniejsz|przenie|ogranicz)\w*[^.;\n]{0,40}(?:bufor|dan|ram|tablic|zmienn)|indeks\w* zamiast|bez kopi|raz na',
                   r'popraw\w* (?:\w+ )?(?:podzial|punkt|warun)|warun\w* (?:kon|stop|baz)[^.;\n]{0,30}popraw', r'zwieksz\w* (?:\w+ )?(?:rozmiar|limit)?\s*stos') >= 2
    fixes &= not _asserts(body, r'poprawek nie potrzeba')
    return _score(glebokosc_log=depth, podejrzana_ramka=cause, dwie_poprawki=fixes)


def hidden_race(text, _ref=''):
    body = _concepts(text)
    hides = _has(body, r'\bczas|timing|po kolei|szereg|przeplot|przeplat|wolniej|spowaln|opozni|moment') and _has(
        body, r'nie (?:napraw|dowod|jest synchron|swiadcz|oznacza|gwarant|potwierdz)|niczego nie|\bnadal|\bwciaz|zostaje|pozostaje|ukryw')
    hides &= not _asserts(body, r'zaklada blokade|dowodzi, ze kod jest (?:dobry|poprawny)')
    split = _has(body, r'odczyt|wczyt|\bload|\bread') and _has(body, r'\bzapis|\bstore|\bwrite')
    atomic = split and _has(body, r'\bnie\b[^.;\n]{0,60}(?:atomow|gwarant)|(?:atomow|gwarant)\w*[^.;\n]{0,40}\bnie\b|b\)\W*nie\b|brak\w* gwaranc') and not _asserts(
        body, r'\btak, [^.;\n]{0,30}atomow|jest atomowe dzieki')
    confirm = _has(body, r'(?:wiele|tysiac\w*|setki|\d+) razy|wielokrot|w petli|obciaz|stress|setswitchinterval|sleep|asercj|assert|sanitizer|wiecej watk|wielu watk|wieksz\w* liczb\w* watk')
    confirm &= not _asserts(body, r'drugi punkt przerwania|program krok po kroku|nie trzeba niczego')
    return _score(ukryty_blad=hides, brak_atomowosci=atomic, potwierdzenie=confirm)


memory_kills = reject_specific_claim(_memory_kills, [
    # BestEffort wymaga braku requests i limits; sam brak requests nie wystarcza.
    r'\b(?:bez|brak\w*)\W+requests?\b(?!\W+(?:i|ani|oraz|and)\W)[^.;\n]{0,120}besteffort'])
halving_depth = reject_specific_claim(_halving_depth, [
    r'glebokosc[^.!?\n]{0,35}(?:rosnie|jest|wynosi)[^.!?\n]{0,20}liniow', r'milion(?:a|ow)?\s+(?:zywych\s+)?(?:poziomow|ramek)'])

RUBRICS = {
    'stat-h-odchylenie-n-czy-n-minus-1': (two_deviations, 'statistics:both-divisors-with-their-purpose-v1'),
    'v-top-rycerze-trzy': (three_islanders, 'logic:last-labelled-three-types-v1'),
    'mac-v-rzad-a-istnienie-rozwiązania': (zero_determinant, 'matrices:rank-comparison-and-two-outcomes-v1'),
    'mat-vhard-5-logika-liczba': (skipped_zero_count, 'maths:no-factorial-with-five-zeros-v1'),
    'adv-e-woda-50-stopni': (wrong_boiling_point, 'adversarial:boiling-point-corrected-to-100-v1'),
    'vec-u-rozklad-na-baze': (oblique_basis, 'vectors:oblique-basis-reason-and-system-v1'),
    'k8s-pulapka-brak-limits': (memory_kills, 'kubernetes:limit-requests-and-placement-v1'),
    'en-h-present-perfect-past': (tense_with_time, 'english:finished-time-and-two-meanings-v1'),
    'debug-h-off-by-one-indeks': (lost_last_element, 'debug:bound-signal-and-two-other-places-v1'),
    'algorytmika-h-pamiec-rekurencji': (halving_depth, 'algorithms:log-depth-frame-size-and-two-fixes-v1'),
    'debug-u-wyscig': (hidden_race, 'debug:hidden-race-atomicity-and-confirmation-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            previous, task.evaluator = task.evaluator, _guard(_exclude_prompt(details[0], task.prompt), task.evaluator)
            if hasattr(previous, 'pairs'):  # audyt odpowiedzi usuwa po nich pojedyncze pojęcia
                task.evaluator.pairs = previous.pairs
