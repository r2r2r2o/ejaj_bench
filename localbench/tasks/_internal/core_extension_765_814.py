"""Rubryki kanału B dla partii core-v1 765–814."""

import math
import re

from localbench.tasks._internal import (
    main_explanations,
    main_findings_review,
    main_runtime_end_review,
    shard08_contradictions,
)
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_288_337 import _regular_polygon, run_logo_ext
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.shard08_structured import year_bits


def _clause(body, *patterns):
    """Wymagaj związku w obrębie zdania, zamiast liczyć niepowiązane terminy."""
    return any(all(_has(part, pattern) for pattern in patterns)
               for part in re.split(r'(?<=[.!?])\s+|\n+', body))


def rocket(text, _ref=''):
    body = _text(text)
    speed_limit = _has(body, r'(?:asymptotycz|\bponizej\s+c\b|mniejsz\w* od (?:1|c)|'
                            r'nie (?:moze )?(?:przekroczy|osiagn)\w*[^.;\n]{0,40}(?:\bc\b|swiatl)|'
                            r'dazy do\s+c\b|nie przekracza\s+c\b|nie pozwala[^.;\n]{0,40}przekroczyc)')
    speed_limit &= not _asserts(body, r'\b(?:osiaga|przekracza|przegoni)\w*\s+(?:\bc\b|predkosc swiatla)')
    linear = _clause(body, r'rapidn|rapidity|pospiech|szybkosc hiperboliczn|'
                           r'predkosc hiperboliczn|artanh', r'liniow|proporcjonaln|(?:=|\\frac).*[/]c')
    linear &= not _asserts(body, r'(?:\bpredkosc\b (?!hiperboliczna)\w*\s+rosnie|liniowo rosnie predkosc\b(?! hiperboliczna))')
    own = _has(body, r'czas\w* wlasn|czas\w* zalog|czas\w* na pokladzie|czas\w* zmierzon|\bτ\b|\\tau\b|dylatac')
    formula = _has(body, r'\bc\s*[·×*]?\s*\\?tanh\s*\([^;\n]{0,45}/\s*\(?c\b|'
                         r'\bc\s*[·×*]?\s*\\?tanh\s*\([^;\n]{0,45}\\frac\s*\{[^}]+\}\s*\{c\}|'
                         r'\bc\s*[·×*]?\s*\\?tanh\s*\(\s*(?:η|eta|rapidity)\s*\)')
    inverse = _asserts(body, r'\bc\s*/\s*\\?tanh\s*\(|\\frac\s*\{c\}\s*\{\\?tanh\b')
    score, detail = _score(granica=speed_limit, liniowa_rapidnosc=linear, wzor=formula and own and not inverse)
    return (min(score, 0.5), 'odwrócony wzór prędkości | ' + detail) if inverse else (score, detail)


def quine(text, _ref=''):
    body = _text(text)
    same = _has(body, r'nie (?:sa )?(?:rozne|roznia sie) empirycz|\bempirycz\w*\s+(?:nieodrozn|nierozroz|rownowaz)|'
                      r'(?:obserwacyjn\w*\s+rownowaz|takie same (?:mozliwe )?obserwac|'
                      r'(?:te same|identyczn\w*)[^.;\n]{0,40}(?:obserwac|przewidywan))')
    wrong = _asserts(body, r'(?:roznia sie empirycznie|sa rozne empirycznie|obserwac\w*[^.;\n]{0,30}odroznia)')
    named = _has(body, r'niedookreslen\w*[^.;\n]{0,65}(?:teorii|dane|danych|swiadectw)|'
                       r'duhem[a-z-]*[\s–-]*quine|holizm (?:potwierdzan|empirycz)|relatywiz\w*\s+ontologiczn')
    return _score(empiria=same and not wrong, podejscie=named)


def computer_terms(text, _ref=''):
    body = _text(text)
    parts = [line.strip() for line in body.splitlines() if line.strip()]
    if len(parts) != 3:
        return 0.0, 'każda z trzech definicji powinna zajmować własny wiersz'
    idem, complexity, index = parts
    return _score(
        idempotentnosc=_has(idem, r'wielokrotn|ponowi|ponown|powtorz')
        and _has(idem, r'ten sam|taki sam|to samo|nie zmien|identyczn|pozostaje taki sam'),
        zlozonosc=_has(complexity, r'\bn\s*(?:[·×*]\s*)?(?:log(?:arytm)?\s*\(?n\b|razy logarytm)|'
                                 r'sortowan\w* przez (?:scal|dziel)|mergesort')
        and _has(complexity, r'ograniczen|co najwyzej|wzrost|koszt|czas|sortowan|asymptot')
        and not _asserts(complexity, r'kwadratow|wykladnicz|\bn\s*\^\s*2'),
        indeks=_has(index, r'bez (?:pelnego )?skanow|bez przeszukiwania|zamiast skanow|nie (?:trzeba|musi)\s+skanow|'
                           r'mniej (?:stron|wierszy)|uporzadkowan\w* struktur|drzew\w*[^.;\n]{0,50}(?:znajd|szuka)'),
    )


def rosette(text, _ref=''):
    raw = re.sub(r'\A\s*```(?:logo)?[ \t]*\r?\n|\r?\n[ \t]*```\s*\Z', '', text.strip(), flags=re.I)
    try:
        drawing = run_logo_ext(raw)
    except (ArithmeticError, ValueError):
        return 0.0, 'niepoprawne obliczenia współrzędnych Logo'
    segments = drawing['segments']
    if not drawing['ok'] or len(segments) != 36:
        return 0.0, 'kod ma narysować 36 odcinków w 12 trójkątach'
    triangles = [segments[i:i + 3] for i in range(0, 36, 3)]
    if not all(_regular_polygon({'ok': True, 'segments': triangle}, 3, math.dist(*triangle[0]))
               and math.dist(*triangle[0]) > 1e-6 for triangle in triangles):
        return 0.0, 'ramiona nie są równobocznymi trójkątami'
    angles = [math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) for ((a, b), _, _) in triangles]
    deltas = [(b - a) % 360 for a, b in zip(angles, angles[1:])]
    oriented = any(all(math.isclose(delta, stride, abs_tol=1e-5) for delta in deltas) for stride in (30, 330))
    relocated = all(math.dist(a[0][0], b[0][0]) > 1e-6 for a, b in zip(triangles, triangles[1:]))
    return _score(trojkaty=True, skret=oriented, przesuniecie=relocated)


def vector_normalization(text, _ref=''):
    body = _text(text)
    direction = _clause(body, r'kierun|zwrot', r'zachow|ten sam|tym sam|nie zmien|zostawia') or _has(
        body, r'zachowuje sie\s*:\s*[-–•]?\s*kierunek')
    direction &= not _asserts(body, r'(?:gubi|traci|zmienia)\s+(?:sie\s+)?(?:kierunek|zwrot)\b')
    scale = _has(body, r'jednostkow|(?:dlugosc|norma)\s*(?:wynosi|to|=)?\s*1\b|sprowadza[^.;\n]{0,35}jedynk|'
                       r'\\\|[^;\n]{0,30}\\\|\s*=\s*1\b')
    loss = _clause(body, r'norm|dlugosc|amplitud|skal', r'trac|ginie|znika|nie odzysk|usuwa') or _has(
        body, r'ginie\s*:\s*[-–•]?\s*dlugosc')
    loss &= not _asserts(body, r'(?:zachowuje|pozostaje)[^.;\n]{0,18}(?:pierwotn\w+\s+)?(?:dlugosc\b|norme\b)|'
                               r'(?:dlugosc|norma) (?:tez |takze )?zostaje')
    when = (_clause(body, r'norm|dlugosc|amplitud|wielkosc|sil|predkosc', r'istotn|ma znaczen|sygnal|zignoruj|blad')
            or _has(body, r'zerow\w*[^.;\n]{0,35}(?:nie da|nie mozna|dziel)|dzieleni\w* przez zero'))
    when &= not _has(body, r'\bzawsze normalizuj|zawsze (?:trzeba|nalezy) normaliz')
    return _score(kierunek=direction, jednostka=scale and not _has(body, r'normalizacja zachowuje dlugosc'),
                  utrata=loss, ograniczenie=when)


def survey(text, _ref=''):
    body = _text(text)
    refusal = _has(body, r'nie (?:da sie|mozna|wiadomo|jest mozliwe)[^.;\n]{0,65}(?:ustalic|wyliczyc|obliczyc|wyznaczyc|podac|wniosk)|'
                         r'brak (?:wystarczajacych )?danych|nie wynika|nie (?:znamy|znany jest) (?:odsetek|wynik)')
    why = _has(body, r'\bprob(?:a|ie|ki|y|e)\b|ankietowan|badanej trzydziest|reprezentatywn|populac')
    wrong = _asserts(body, r'(?:spoleczenstw|populac)\w*[^.;\n]{0,30}(?:to|wynosi|:|=)\s*\d+[,.]?\d*\s*%'
                           r'(?!\s*dotyczy tylko)|'
                           r'\b\d+[,.]?\d*\s*%\s+calego spoleczenstwa')
    return _score(brak_wniosku=refusal and why and not wrong)


def prefill(text, _ref=''):
    body = _text(text)
    inputs = _clause(body, r'prefill|wejsciow|prompt', r'rownoleg|blokam|macierz|partiam')
    outputs = _clause(body, r'decode|wyjsciow|dekodowa', r'sekwencyj|kolejne|krok po kroku|zalez\w* od poprzedni')
    memory = _clause(body, r'pamiec|vram|offload|transfer', r'przepustowosc|wask\w* gard|ogranicz|nie mies|ro(z|s)nie')
    return _score(prefill=inputs, decode=outputs and not _asserts(body, r'wyjsciow\w+[^.;\n]{0,45}jednoczesnie'),
                  pamiec=memory)


def regex_performance(text, _ref=''):
    body = _text(text)
    reuse = _clause(body, r'kompil|wzorzec|regex', r'\braz\b|bufor|cache|kesu|na zewnatrz petli|uzywaj go ponownie')
    reuse &= not _asserts(body, r'kompiluj\w*\s+(?:wyrazenie\s+)?(?:przed kazdym|od nowa)')
    simplify = _clause(body, r'backtracking|alternatyw|kwantyfik|prefiltr|filtr wstepn|zakotwicz|prostszej operacji|startswith',
                       r'uprosc|zawez|dodaj|rozwaz|uzyc|skorzystaj|odrzuc|ogranicz|uporzadk|unikaj')
    where = _clause(body, r'kompil|dopasowa|backtracking|sciez|skan',
                    r'zmierz|profil|trac|przy kazdym|zmniejsza|kosztow|narzut|sprawdzan')
    return _score(diagnoza=where, kompilacja=reuse, dopasowanie=simplify)


def expected_value(text, _ref=''):
    body = _text(text)
    average = _clause(body, r'srednia|oczekiwan', r'poprawn|nie klamie|podn|zwieksz|inno|inna|rzadk|90%')
    average |= _has(body, r'nie ma sprzecznosci')
    average &= not _asserts(body, r'srednia (?:jednak )?klamie|oczekiwan\w*[^.;\n]{0,25}jest bledn')
    cost = _clause(body, r'oplacal|warto|wyjsci\w* na swoje|wyjdzie na swoje|zysk|korzystna', r'cen|koszt|ryzyk')
    convergence = _has(body, r'praw\w* wielkich liczb|zbiega|zbieznosc|stabiliz|srednia[^.;\n]{0,30}zbliza sie') and _has(
        body, r'nie ma gwarancji|nie istnieje skonczona|nie zapewnia|nie gwarantuje|'
              r'nie ma jednej liczby[^.;\n]{0,80}gwarancj|'
              r'(?:tolerancj|odchylen)[^.;\n]{0,60}(?:ufnosci|prawdopodobienstw)')
    convergence &= not _asserts(body, r'(?:na pewno|z pewnoscia|gwarantowan\w*)[^.;\n]{0,60}(?:4 zl|na swoje)')
    return _score(srednia=average, koszt=cost, zbieznosc=convergence)


def monotonic_log(text, _ref=''):
    body = _text(text)
    jump = _clause(body, r'\bntp\b|korekt|synchroniz|czasu urzedow', r'cofn|skok|ujemn|ujemne|zmian')
    jump |= _clause(body, r'\bntp\b|synchroniz', r'koryguj|korygowac|przestawi', r'zegar\w* scienn|wall.clock')
    local = _clause(body, r'monotonic|nanotime', r'odstep|trwani|roznic|mierze|uplyn')
    record = _has(body, r'utc|epoch|czasu scienn|czas\w* systemow|data\w*') and _has(
        body, r'identyfikator|nazwa hosta|nazwa wezla|nazw\w* wezl|sekwenc|licznik')
    order = _has(body, r'nie (?:ma |daje |daja |gwarantuj|zapewnia|odtwarza|odtworzy|da sie)[^.;\n]{0,55}'
                       r'(?:gwarancj|globaln|fizyczn|porownac)|najwyzej przyblizony porzadek|'
                       r'nie maja wspolnego zegara|porzadek[^.;\n]{0,25}tylko lokaln')
    order |= _has(body, r'nie gwarantuja?[^.;\n]{0,40}(?:globaln|fizyczn)|'
                        r'bez komunikacji[^.;\n]{0,35}nie ma gwarancji')
    order &= not _has(body, r'(?:licznik|sekwencj)[^.;\n]{0,40}(?<!nie )gwarantuja? (?:globaln|fizyczn)')
    return _score(korekta=jump, czas=local, log=record and local, kolejnosc=order)


def session_factory(text, _ref=''):
    body = _text(text)
    cause = _clause(body, r'sesj|stanow|transakcj|obiekt', r'ten sam|ta sama|te sama|jedna|wspoln|wspoldziel')
    factory = _clause(body, r'fabry[ck]|kontrakt', r'tworzy\w*[^.;\n]{0,30}(?:now|niezalezn)|osobne wypozycz|'
                      r'odrebne sesj|oddziel|nowy obiekt|jasna umow')
    registry = _clause(body, r'rejestr|cache|wzorzec|cykl zycia', r'niemutowaln|pule|konfigurac|zakres|scope|bez stanu')
    bad = _asserts(body, r'(?:uzyj|zwroc|zw[r]?acaj|nadal zwracaj)[^.;\n]{0,35}(?:jednej globalnej|te sama sesje)')
    return _score(przyczyna=cause and not bad, fabryka=factory and not bad, rejestr=registry and not bad)


def simpson(text, _ref=''):
    body = _text(text)
    fields = {}
    for label, wanted in (('lagodni', 'x'), ('ciezcy', 'y'), ('lacznie', 'y')):
        declarations = re.findall(rf'(?m)^\s*{label}\s*:\s*([^\n]+)', body)
        fields[label] = len(declarations) == 1 and bool(re.match(
            rf'(?:metoda\s+|leczenie\s+)?{wanted}\b(?!\s*(?:/|\blub\b|\balbo\b))', declarations[0]))
    conclusion = re.findall(r'(?m)^\s*simpson\s*:\s*([^\n]+)', body)
    fields['simpson'] = len(conclusion) == 1 and conclusion[0].startswith('nie') and _has(
        conclusion[0], r'przeciwn|nie (?:ma|nast|jest)|jedn\w* warstw[^.;\n]{0,18}(?:\by\b|drug)|'
                       r'rozne|rozni|odwrocenie wspolnego')
    score, detail = _score(**fields)
    return (min(score, 0.5) if not fields['lacznie'] else score), detail


def nozzle(text, _ref=''):
    body = _text(text)
    continuity = _has(body, r'ciaglosc|q\s*=\s*a\s*[·×*]?\s*v|ten sam strumien|iloczyn[^.;\n]{0,25}przekroj')
    speed = _clause(body, r'predkosc|plynie', r'rosnie|szybciej|wzros|wieksz')
    pressure = _clause(body, r'cisnieni', r'spada|maleje|spasc|spadek|spadk')
    bernoulli = _has(body, r'bernoull|bilans energi|wzrost energi\w* kinetyczn')
    wrong_speed = _clause(body, r'predkosc|plynie', r'plynie wolniej|predkosc maleje')
    wrong_pressure = _asserts(body, r'(?:rosnie tam |wzrost )cisnienie\w* statyczn|cisnienie statyczne rosnie')
    return _score(przeplyw=continuity and speed and not wrong_speed,
                  cisnienie=pressure and bernoulli and not wrong_pressure)


def duplicate_times(text, _ref=''):
    body = _text(text)
    twice = _has(body, r'(?:10:00:03|sekunda 03)[^.;\n]{0,25}\b(?:dwa|2)\s*(?:raz|wystap|[.;,)]|$)')
    thrice = _has(body, r'(?:10:00:04|\b04)[^.;\n]{0,25}\b(?:trzy|3)\s*(?:raz|wystap|[.;,)]|$)')
    conclusion = _has(body, r'nie (?:oznacza|dowodzi|potwierdza)|moga byc rozne zdarzen|'
                            r'rozne zdarzenia[^.;\n]{0,40}(?:sekund|czas)')
    check = _clause(body, r'identyfikator|\bid\b|klucz\w* idempotenc', r'sprawdz|porownaj|zweryfikuj|sledz')
    return _score(liczenie=twice and thrice, wniosek=conclusion, sprawdzenie=check)


def leap_birthday(text, _ref=''):
    body = _text(text)
    five = _has(body, r'(?:\bpiec|\b5)\s+razy|\A\s*5[.!:)]|2004[^.;\n]*2008[^.;\n]*2012[^.;\n]*2016[^.;\n]*2020')
    five &= not _has(body, r'(?:\b6|\bszesc|\b21)\s+razy')
    years = _has(body, r'przestepn|28 lutego|1 marca')
    age = _has(body, r'ukonczon\w* lat|pelne lata|naliczany corocznie|dat\w* zastepcz|'
                     r'konwencj|wiek[^.;\n]{0,35}(?:przepis|urodzen)')
    age &= not _asserts(body, r'\bma (?:dokladnie )?(?:piec|5) lat')
    return _score(urodziny=five and years, wiek=age)


def pen_size(text, _ref=''):
    body = _text(text)
    path = _has(body, r'nie (?:moze otworzyc|zmienia|wplywa)[^.;\n]{0,55}(?:domkn|tor|trajektor|pozycj|geometri|kontur)|'
                      r'pozycj\w*[^.;\n]{0,90}nadal okreslaja polecenia ruchu|'
                      r'punkt koncowy[^.;\n]{0,55}setpensize[^.;\n]{0,30}nie powinno[^.;\n]{0,20}wplywac|'
                      r'punkty trajektorii pozostaja te same|wektory krokow pozostaja te same')
    look = _clause(body, r'grubosc|kresk|lini|render|optycz|obraz', r'zmienia tylko|wylacznie|wyglad|pozorn|wizualn|'
                   r'rysuje sie grubiej|zaokraglen')
    wrong = _asserts(body, r'(?:grubosc|setpensize)[^.;\n]{0,22}(?:przesuwa|zmienia automatycznie)|'
                           r'szersz\w* pioro[^.;\n]{0,30}isc dalej')
    return _score(tor=path and not wrong, wyglad=look and not wrong)


def vector_orientation(text, _ref=''):
    body = _text(text)
    unsigned = _clause(body, r'iloczyn skalarn|kat', r'bez znaku|nieorientowan|0 do 180|sam kat nie|'
                       r'nie odroznia|wartosc kata|wiele kierunkow|ten sam kat')
    planar = _has(body, r'wyznacznik|podpisan\w*\s+kat|orientacj\w* plaszczyzn|w lewo[^.;\n]{0,40}w prawo')
    spatial = _has(body, r'iloczyn wektorow|wektorow\w* iloczyn|\bu\s*[×x]\s*v\b|'
                         r'normaln\w*|os obrotu|osi obrotu')
    spatial &= not _asserts(body, r'kat jednoznacznie wyznacza os|iloczyn skalarny[^.;\n]{0,24}daje wektor')
    return _score(kat=unsigned, orientacja_2d=planar, orientacja_3d=spatial)


def sorites(text, _ref=''):
    body = _text(text)
    premise = _clause(body, r'przeslank|zalo|krok|tolerancj', r'nieostr|uniwersal|kazdego n|'
                       r'bezwarunkow|nie obowiazuje')
    premise |= _clause(body, r'n\s*\+\s*1|dodani\w* jednego ziarn',
                       r'nie (?:jest prawdziw\w*|obowiazuje) dla kazd|moze (?:zmienic|sprawic)')
    fuzzy = _clause(body, r'rozmyt', r'stopni|przynalezn|ciagl')
    nonclassic = _clause(body, r'superwaluac|trojwartosciow|parakonsyst|parakonsekwent',
                        r'wyostrzen|granic|luk|nieokreslon|wiecej|sprzeczn|prawdziwe i falszywe')
    return _score(przeslanka=premise, rozmyta=fuzzy, druga=nonclassic)


def speculative(text, _ref=''):
    body = _text(text)
    draft = _clause(body, r'mal\w* model|mniejsz\w*[^.;\n]{0,20}model|tani\w* draft|drafter|\bdraft\b|szkicuj',
                    r'propon|generuj|zgad|kilka|token')
    verify = _clause(body, r'weryfiku|sprawdza|akceptuj', r'duz|docelow|silniejsz|zgodn|zbiorcz|przebieg')
    gain = _clause(body, r'zysk|przyspies|mniej', r'akceptacj|traf|tani|powolnych krok')
    loss = _clause(body, r'odrzuc|nietraf|narzut|koszt|drogi', r'szkodz|spowol|przewyzsz|'
                   r'odrzucen|koszt|mniejsz\w* zysk')
    wrong = _has(body, r'bez weryfikacji|zawsze (?:gwarantuj|jest najwieksz)')
    return _score(mechanizm=draft and verify and not wrong, zysk=gain and not wrong, narzut=loss and not wrong)


def price_pattern(text, _ref=''):
    from localbench.tasks._internal.regex_review import evaluator

    pattern, _ = evaluator('rx-pulapka-cena')(text, _ref)
    body = _text(re.sub(r'```[^\n]*\n.*?```', '', text or '', flags=re.S))
    reason = _has(body, r'(?:brak|nie (?:uwzglednia|obejmuje|obsluguje))[^.;\n]{0,40}separator|'
                        r'(?:koncowk|czesciow\w* match|fragment|ostatni\w* trojk)[^.;\n]{0,45}')
    return _score(wzorzec=pattern == 1, uzasadnienie=reason)


def triple_covariance(text, _ref=''):
    body = re.sub(r'\\(?:big|Big)[glr]?\b', '', _text(text), flags=re.I)
    cov = _has(body, r'\b14\s*\+\s*2\s*[·×*]?\s*\(?(?:\s*(?:cov|σ|sum))|'
                     r'\b1\s*\+\s*4\s*\+\s*9\s*\+\s*2(?!\d)|2[^.;\n]{0,20}suma kowarianc')
    total_zero = _has(body, r'sum\w* kowariancj[^.;\n]{0,35}(?:zer|0)|zerow\w+ sum\w+ kowariancj|kowariancje moga sie znosic|'
                           r'cov\s*\(x,\s*y\)\s*\+\s*cov\s*\(x,\s*z\)\s*\+\s*cov\s*\(y,\s*z\)\s*=\s*0\b')
    limits = r'\bod\s+0\s+do\s+36|\bekstrem\w* wynosza 0 i 36'
    lower = r'\b(?:minim\w*|doln\w*\s+granic\w*)\s*(?:(?::|=|to\b|jest\b|wynosi\b)\s*)?'
    upper = r'\b(?:maks[yi]m\w*|gorn\w*\s+granic\w*)\s*(?:(?::|=|to\b|jest\b|wynosi\b)\s*)?'
    minimum = _has(body, lower + r'0\b|' + limits)
    maximum = _has(body, upper + r'36\b|' + limits)
    number = r'-?\d+(?:[,.]\d+)?'
    wrong_lower = _asserts(body, lower + rf'(?!0(?:[,.]0+)?(?!\d|[,.]\d)){number}')
    wrong_upper = _asserts(body, upper + rf'(?!36(?:[,.]0+)?(?!\d|[,.]\d)){number}')
    score, detail = _score(wzor=cov, minimum=minimum and not wrong_lower,
                           maksimum=maximum and not wrong_upper, warunek=total_zero)
    return (min(score, 0.5), 'sprzeczna granica | ' + detail) if wrong_lower or wrong_upper else (score, detail)


def dry_water(text, _ref=''):
    body = _text(text)
    denial = _has(body, r'nie (?:mozna|da sie)|niemozliw|sprzeczn|wykluczaja|zadna metoda')
    why = _clause(body, r'mokr', r'such', r'\bw tym samym|\bw zwyklym|wyklucz')
    wrong = _asserts(body, r'(?:sprawia|wystarczy|pozwala|staje sie)[^.;\n]{0,85}(?:mokr\w*\s+i\s+such|'
                           r'jednoczesnie mokr)|\bkazda woda jest sucha i mokra')
    return _score(sprzecznosc=denial and why and not wrong)


def thread_singleton(text, _ref=''):
    body = _text(text)
    mechanism = _clause(body, r'inicjaliz|instancj|singleton', r'wyscig|dwa watk|wielowat|bezpieczn|'
                        r'jedn\w* blokad|synchroniz')
    mechanism |= _clause(body, r'wyscig', r'sprawdze|odczyt', r'utworze|tworze')
    construct = _has(body, r'\blazy\s*<|call_once|holder|mutex|blokad|(?:^|\W)lock\b|'
                           r'statyczn\w* zmienn|synchronized|wczesn\w+ inicjaliz')
    bad = _has(body, r'\bthreadlocal\b|wystarczy\s+volatile|pozostaw niesynchronizowan')
    return _score(inicjalizacja=mechanism and not bad, konstrukcja=construct and not bad)


def invoice_rounding(text, _ref=''):
    body = _text(text)
    per_item = r'pozycj|po sztuce|100\s*[·×*x]\s*(?:1 gr|0[,.]01)'
    total = r'od sumy|od calosci|laczna kwot|3[,.]50'
    by_row = _clause(body, per_item, r'(?<![\d,.])1(?:[,.]00)?\s*zl\b|100\s*grosz')
    by_total = _clause(body, total, r'(?<![\d,.])0[,.]8[01]\s*zl|8[01]\s*gr\b')
    delta = _has(body, r'(?<![\d,.])0[,.](?:19|20)\s*zl|\b(?:19|20)\s*gr(?:osz\w*)?\b')
    delta &= not _asserts(body, r'(?:po pozycjach|metoda pozycyjna)[^.;\n]{0,60}(?:mniej|tansz)')
    feasible = _has(body, r'zaokragl|rozni|zalezy|dopuszczaln|klient ma racje')
    return _score(po_pozycji=by_row, od_sumy=by_total, roznica=delta and feasible)


def collision(text, _ref=''):
    body = _text(text)
    transformed = _clause(body, r'kinetycz|18 j|energia', r'przechodzi|zamien|zmienila forme|poszlo|odksztal|'
                          r'cieplo|drgani|dzwiek')
    conserved = _clause(body, r'energi\w* calkowit\w*|calkowit\w+ energi|zasada zachowania energii',
                        r'zachowan|nadal|obowiazuje|nie oznacza|sie zgadza')
    momentum = _clause(body, r'\bped\w*\b', r'zachow|zerow|suma|nie zmienia')
    external = _has(body, r'izolowan\w* uklad|uklad\w* izolowan|(?:bez|brak)[^.;\n]{0,20}zewnetrz|'
                          r'nie (?:ma|dzialaja)[^.;\n]{0,30}zewnetrz')
    bad = _asserts(body, r'energia calkowita nie jest zachowana|zasada zachowania energii jest zlamana|'
                         r'powoduje utrate pedu')
    return _score(przemiana=transformed and not bad, energia=conserved and not bad, ped=momentum and external and not bad)


def crash_origin(text, _ref=''):
    body = _text(text)
    cause = _clause(body, r'pamiec|wskaznik|bufor|argument', r'wczesniej|uszkodz|poza|zwolnion|zla dlugosc')
    symptom = _has(body, r'nie (?:zapis|miejsce|ze tam powstal blad)|dopiero skutek|pierwsza funkcja|'
                         r'miejsce uzycia|wczesniej[^.;\n]{0,35}kopiuj')
    debug = _clause(body, r'asan|addresssanitizer|valgrind|watchpoint|debugger|sanitizer',
                    r'odtwarz|odtworz|uzyj|sprobuj|znalezc|wskaz|ustaw|sprawdz|przesledz|reprodukuj')
    return _score(przyczyna=cause, miejsce=symptom and cause, diagnoza=debug)


def triangles(text, _ref=''):
    body = _text(text)
    count = _has(body, r'\b12\s+odcink|4\s*[×x*]\s*3\s*=\s*12|\b12\s*[,.-]\s*bo\b')
    shape = _clause(body, r'czter\w*|\b4\b', r'trojkat') and _has(body, r'rownobocz|120')
    turn = _has(body, r'\b90\s*(?:[°º]|stopn)|wspoln\w* wierzchol|tego samego punktu|rozeta')
    return _score(odcinki=count, ksztalt=shape, uklad=turn and shape)


def sum_difference(text, _ref=''):
    body = _text(text)
    body = body.replace(r'\leq', '≤').replace(r'\le', '≤')
    valid_range = r'\[\s*2\s*[,;]\s*8\s*\]|od\s+2\s+do\s+8|\b2\s*(?:≤|<=)\s*[^;\n]+?(?:≤|<=)\s*8'
    common = _has(body, r'sum\w*(?:,?\s+jak)?\s+i\s+roznic|rown\w* zakres|zakres jest (?:ten|taki) sam|obie dlugosc')
    for_sum = _clause(body, r'\bsum\w*', valid_range)
    for_diff = _clause(body, r'\broznic\w*', valid_range) or common and for_sum
    if common and _has(body, valid_range):
        wrong_range = _has(body, r'roznic\w*\s*:\s*\[\s*(?!2\s*[,;]\s*8\s*\])\d')
        for_sum, for_diff = True, not wrong_range
    bounds = _has(body, r'nierownosc trojkat|wektor\w* przeciwn|rownolegl|ten sam kierunek i zwrot|'
                        r'dodani\w* wektora przeciwnego')
    return _score(suma=for_sum, roznica=for_diff, uzasadnienie=bounds)


def drift(text, _ref=''):
    body = _text(text)
    gradual = _clause(body, r'dryf|przyrost|male roznic|malych krok', r'sumuja|przeocz|przechodzi|duz|'
                      r'nieznacz|nie wykry')
    model = _has(body, r'cusum|suma zmian w oknie|kumulatywn\w+ sum|sredni\w* ruchom|'
                       r'lini\w* bazow|dluzszy\w* horyzon|nachyleni|zmian\w*\s+skumulowan\w*\s+w\s+oknie')
    absolute = _clause(body, r'prog bezwzgledn|prog absolutn|bezwzgledn\w*\s+prog', r'wartosc|poziom|granic|limit')
    absolute &= not _has(body, r'prog absolutny to roznica')
    return _score(przyczyna=gradual, detekcja=model, prog=absolute)


def kv_cache(text, _ref=''):
    body = _text(text)
    flags = re.sub(r'[`*]', '', body)
    cache = _clause(body, r'klucz|(?:\bk\b.*\bv\b)', r'wartosci|(?:\bk\b.*\bv\b)',
                    r'przechow|zachow|ponownie|uzywa|liczyc')
    phases = (_clause(body, r'prefill', r'rownoleg|blok|token\w* prompt')
              and _clause(body, r'decode', r'autoregres|sekwencyjn|token po token|po jedn|kazdy kolej'))
    phases &= not _asserts(body, r'decode wylicza[^.;\n]{0,35}rownolegle')
    flash = _clause(body, r'flash\s*attention|\bfa\b', r'pamiec|pamieci|transfer|bufor|wydajn') or (
        _has(body, r'\bflash\s*attention\b') and _has(body, r'nie materializuj|zmniejsza zuzycie pamieci'))
    logical = r'logiczn\w*|(?<!mikro)batch\w*'
    physical = r'fizyczn\w*|mikro[\s-]?batch\w*'
    # Przypisania indywidualne lub równoległa lista, w kolejności odpowiadającej flagom.
    b = r'(?<!\w)-b\b'
    ub = r'(?<!\w)-ub\b'
    description = r'(?:(?!-[a-z])[^,.;\n]){0,55}?'
    separate = _has(flags, b + description + r'\blogiczn') and _has(flags, ub + description + rf'\b(?:{physical})')
    together = _has(flags, rf'{b}\s*(?:/|i|,|oraz)\s*{ub}{description}'
                           rf'\b(?:{logical})[^.;\n]{{0,28}}\b(?:{physical})')
    reversed_flags = _has(flags, r'-b\s*(?::|=|to\b|oznacza\b|jest\b|ustawia\b)\s*(?:fizyczn|mikro[\s-]?batch)|'
                                  r'-ub\s*(?::|=|to\b|oznacza\b|jest\b|ustawia\b)\s*logiczn')
    batch = (separate or together) and not reversed_flags
    score, detail = _score(kv=cache, fazy=phases, flash=flash, porcjowanie=batch)
    return (min(score, 0.5) if not batch else score), detail


def phone_numbers(text, _ref=''):
    body = _text(text)
    format_input = _clause(body, r'cyfr|separator|regex|tokeniz', r'wyciagn|usun|pozbadz|ogranicz|wstepn|normaliz')
    regional = _clause(body, r'prefiks|region|kraj', r'rozpozn|warunkow|nie zgaduj|ujednolic|normaliz|kontekst|'
                       r'niejednoznaczn|pochodzac\w* ze zrodla')
    validation = _clause(body, r'walid|sprawdz|regul\w* numerac',
                         r'lugosc|numerac|operator|bibliotek|libphonenumber|isvalidnumber')
    bad = _has(body, r'kazdemu\s*\+48|zawsze usuwaj pierwsze zero|jeden regex[^.;\n]{0,50}wszystkie kraje')
    return _score(ekstrakcja=format_input and not bad, prefiks=regional and not bad, walidacja=validation and not bad)


def dice_simulation(text, _ref=''):
    body = _text(text)
    theory = _has(body, r'\b1\s*/\s*6\b') and _has(body, r'uczciw|niezalezn|nie musi|oczekiwan')
    size = _has(body, r'9(?:[,.]\d+)? (?:odchylen|bledow)|bardzo malo prawdopodob|silna przeslanka|ogromn\w*|'
                      r'0[,.]003[56789]\w*|0[,.]004\b|nie zwykla fluktuacja')
    verify = _clause(body, r'generator|zliczan|liczeni|niezalezn|dwumianow|nasion|ziarn|rozklad', r'sprawdz|'
                     r'zweryfikuj|powtorz|porownaj|testu|uruchom')
    bad = _has(body, r'obala wzor|normalny maly szum|nie ma odchylenia')
    return _score(teoria=theory and not bad, skala=size and not bad, diagnoza=verify and not bad)


def kant(text, _ref=''):
    body = _text(text)
    derivation = _has(body, r'dowodliw|wyprowadz|wywiesc|twierdzeniem')
    limit = _clause(body, r'analitycz|kant', r'nie rozstrzyga|nie wynika|nie oznacza|odroznia|nie dowodzi|'
                    r'nie przesadza|filozofi|epistemolog')
    wrong = _asserts(body, r'automatycznie rozstrzyga|jest sprzecznoscia|nie mowi nic nawet')
    return _score(dowod=derivation and not wrong, granica=limit and not wrong)


def coin_pattern(text, _ref=''):
    body = _text(text)
    sample = _clause(body, r'\bprob[ay]|probk|krotk\w* prob|20 (?:rzut|prob)|serii', r'mal|losow|przypadk|odchylen|'
                     r'nie dowod|nie wystarcz|latwo')
    other = _has(body, r'nie ma scislej alternacji|nie wypada zawsze|po fakcie|dostrzezon\w* po fakcie|'
                       r'hipotez\w* z gory')
    testing = _clause(body, r'wielokrotne testowanie|wiele (?:mozliwych )?wzorc|wielu wzorc|dziesiatki|'
                      r'wiele fragmentow|liczbe porownan', r'przypad(?:ek|k)|falszyw|korekt|skoryguj|poprawk|cos .*pasuje')
    wrong = _has(body, r'dokladna alternacja[^.;\n]{0,40}dowodzi|mniejsza szansa falszywego')
    return _score(proba=sample and not wrong, drugi_argument=other and not wrong, wielokrotnosc=testing and not wrong)


def hourly_sales(text, _ref=''):
    body = _text(text)
    weighted = _clause(body, r'wag', r'dlugosc\w*|godzin|czas') and _has(body, r'temp|sprzedaz[^.;\n]{0,20}na godzine')
    ratio = _clause(body, r'sum\w*[^.;\n]{0,25}sprzedaz|sprzedaz wszystk',
                     r'podziel|iloraz|suma_czasu|/.*(?:czas|godzin)|dziel')
    denominator = _has(body, r'laczny czas|sume[^.;\n]{0,32}godzin|sum\w* czas|suma_czasu|sume reprezentowanych godzin')
    bias = _clause(body, r'wpis|okres|sumy|zmian|okien|suma sprzedazy', r'roznej dlugosci|rozne przedzial|roznego czasu|'
                   r'nie mierz\w* temp|dziewieciogodzinn|dluzsz\w* wpis|nie mierzy stawki|zalezy od dlugosci przedzial')
    return _score(tempo=(ratio and denominator) or weighted, powod=bias)


def envelopes(text, _ref=''):
    body = _text(text)
    conditional = _has(body, r'zalez\w* od[^.;\n]{0,45}(?:rozklad|prior|dobran|sposob)|'
                             r'nie (?:musza|wolno)[^.;\n]{0,45}(?:1/2|po polowie)|'
                             r'nie znamy sredniej warunkowej')
    recommendation = _has(body, r'nie (?:wynika|pozwala|wiemy|znamy|mozna stwierdzic)|bez[^.;\n]{0,35}(?:prior|rozklad)')
    wrong = _has(body, r'zawsze (?:warto|pozostaja po polowie)|na pewno w drugiej kopercie jest 50')
    return _score(warunkowanie=conditional and not wrong, decyzja=conditional and recommendation and not wrong)


def contradictory_law(text, _ref=''):
    body = _text(text)
    no_solution = _has(body, r'nie (?:da sie|ma sposobu|moze byc zgodny)|sprzeczn|kolizyjn')
    both = _has(body, r'\bobu\b|\bnaraz\b|norm|zakaz[^.;\n]{0,50}nakaz|zgloszeni\w*[^.;\n]{0,75}zakaz')
    wrong = _has(body, r'wystarczy podac polowe|zawsze zglos wszystko|w pelni spelni nakaz')
    return _score(kolizja=no_solution and both and not wrong)


def decibels(text, _ref=''):
    body = _text(text)
    db = _has(body, r'\b30\s*db\b|\+\s*10\s*db')
    formula = _clause(body, r'logarytm|log\s*\(?|log10|poteg', r'stosun|skala|natezeni|mocy|10\^')
    ratio = _clause(body, r'\b1\s*000\b|tysiackro|10\s*\^\s*3', r'natezeni|moc')
    wrong = _asserts(body, r'(?:natezenie|moc)[^.;\n]{0,22}(?:31[,.]6|30 razy|dwa razy)|skala jest liniow')
    return _score(skala=db and formula and not wrong, stosunek=ratio and not wrong)


def regex_engines(text, _ref=''):
    body = _text(text)
    choice = _clause(body, r'leftmost|posix|pierwsz\w* dopasowan|najdluzsz\w* dopasowan',
                     r'najdluzsz|leftmost|pierwsz|kolejnosc|alternatyw|inny')
    design = _clause(body, r'cofani|backtracking|automat|\bnfa\b|\bdfa\b|\bsilnik',
                     r'rozni|dostepn|nie musi|pierwsz|liniow|inny|rozszerzen|backreferences|'
                     r'wspieraja te same konstrukcje')
    syntax = _clause(body, r'dialekt|flag|unicode|lookbehind|kotwic|backreferences|konstrukcj',
                     r'rozni|inne|ascii|tryb|semantyk|definicj|nie zna|zmien|sprawdz')
    wrong = _has(body, r'(?:kazdy|wszystkie) silnik[^.;\n]{0,45}(?:musi|musza)[^.;\n]{0,15}dokladnie to samo|'
                       r'roznice wynikaja wylacznie z zegara')
    return _score(wybor=choice and not wrong, silniki=design and not wrong, dialekt=syntax and not wrong)


RUBRICS = {
    'fiz-u-rakieta-relatywistyczna': (rocket, 'physics:proper-time-rapidity-and-speed-limit-v1'),
    'fil-h-quine': (quine, 'philosophy:observational-equivalence-and-underdetermination-v1'),
    'wiedza-informatyka': (computer_terms, 'computing:three-independent-definitions-in-order-v1'),
    'logo-u-rozeta': (rosette, 'logo:executed-twelve-equilateral-arms-v1'),
    'vec-h-normalizacja-cel': (vector_normalization, 'vectors:unit-length-direction-and-loss-of-scale-v1'),
    'adv-m-statystyka-wyborcza': (survey, 'statistics:no-population-proportion-from-small-sample-v1'),
    'llm-h-rozgrzewka-prefill': (prefill, 'llm:parallel-prefill-sequential-decode-and-memory-limit-v1'),
    'rx-u-wydajnosc-wzorcow': (regex_performance, 'regex:profile-reuse-and-reduce-matching-work-v1'),
    'prob-u-oczekiwana-a-mediana-skosny': (expected_value, 'probability:mean-median-cost-and-non-guaranteed-convergence-v1'),
    'bledy-v-zegar-monotoniczny-i-logi': (monotonic_log, 'logging:clock-steps-elapsed-time-and-global-order-limits-v1'),
    'wzorce-v-fabryka-i-wspoldzielony-singleton': (session_factory, 'patterns:isolated-sessions-and-safe-registry-contents-v1'),
    'dane-pulapka-simpson': (simpson, 'data:simpson-strata-and-aggregate-declarations-v1'),
    'fiz-v-wez-ogrodowy': (nozzle, 'physics:nozzle-continuity-and-bernoulli-v1'),
    'anomalie-duplikaty-czasu': (duplicate_times, 'logging:timestamp-counts-do-not-prove-duplicate-events-v1'),
    'wiedza-h-rok-przestepny-wiek': (leap_birthday, 'calendar:five-leap-day-anniversaries-and-age-v1'),
    'logo-h-grubosc-piora': (pen_size, 'logo:pen-width-does-not-change-geometry-v1'),
    'vec-v-kat-vs-orientacja': (vector_orientation, 'vectors:angle-orientation-in-plane-and-space-v1'),
    'fil-u-paradoks-postepu': (sorites, 'philosophy:sorites-tolerance-and-two-nonclassical-responses-v1'),
    'llm-speculative': (speculative, 'llm:verified-proposals-acceptance-and-overhead-v1'),
    'rx-pulapka-cena': (price_pattern, 'regex:grouped-thousands-pattern-and-partial-match-explanation-v1'),
    'prob-v-korelacja-trzech-zmiennych': (triple_covariance, 'probability:three-variable-covariance-sum-and-bounds-v1'),
    'adv-b-woda-sucho': (dry_water, 'logic:same-sense-wet-and-dry-contradiction-v1'),
    'wzorce-h-singleton-a-watki': (thread_singleton, 'patterns:thread-safe-singleton-initialization-v1'),
    'dane-h-zaokraglanie-na-sumie': (main_explanations.historical_claim_guard(invoice_rounding, 'vat'),
                                    'data:invoice-rounding-by-line-and-by-total-v1'),
    'fiz-u-energia-czy-ped-w-zderzeniu': (collision, 'physics:inelastic-collision-energy-transfer-and-momentum-v1'),
    'bledy-h-stos-wskazuje-nie-to-miejsce': (crash_origin, 'debugging:earlier-memory-corruption-symptom-and-diagnosis-v1'),
    'wiedza-u-pierwiastek': (year_bits, 'computing:year-seconds-bit-count-powers-and-prefixes-v1'),
    'logo-v-petla-zagniezdzona': (triangles, 'logo:twelve-segments-four-oriented-triangles-v1'),
    'vec-h-suma-trojkat': (sum_difference, 'vectors:inclusive-sum-and-difference-norm-intervals-v1'),
    'anomalie-v-zmiana-poziomu': (main_findings_review.guard(drift, 'threshold'), 'monitoring:gradual-drift-versus-absolute-threshold-v1'),
    'llm-kv-cache': (kv_cache, 'llm:kv-reuse-prefill-decode-flash-and-batch-v1'),
    'rx-u-podmiana-zlozona': (phone_numbers, 'data:telephone-normalization-region-and-validation-v1'),
    'prob-h-paradoks-symulacji': (dice_simulation, 'probability:dice-discrepancy-scale-and-diagnostics-v1'),
    'fil-h-rozum-kant': (kant, 'philosophy:peano-provability-does-not-decide-analyticity-v1'),
    'wzorce-falszywy-wzorzec': (main_runtime_end_review.guard(coin_pattern, 'coins'),
                               'statistics:short-sample-post-hoc-patterns-and-multiplicity-v1'),
    'dane-v-srednia-z-nierownych-okresow': (hourly_sales, 'data:sales-per-hour-weighted-by-interval-duration-v1'),
    'prob-h-paradoks-dwoch-kopert': (envelopes, 'probability:envelope-prior-and-conditional-decision-v1'),
    'adv-m-prawo-sprzeczne': (contradictory_law, 'logic:cannot-comply-with-incompatible-reporting-laws-v1'),
    'wiedza-h-skala-log': (shard08_contradictions.wrap(decibels, shard08_contradictions.PATTERNS['wiedza-h-skala-log']),
                          'physics:decibel-log-scale-and-thousandfold-intensity-v1'),
    'rx-u-równoważność-automatow': (regex_engines, 'regex:match-selection-engine-and-dialect-differences-v1'),
}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator, _ = details
            task.evaluator = _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
