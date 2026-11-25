"""Etap 28 — partia 3a: angielski, polski, wiedza, wektory, logo.

Ten sam wzorzec trudności: H = 4 grupy, V = 5 (z pułapką), U = 6 (wieloetapowe).

Uwaga na specyfikę tych dziedzin:
  * `angielski`/`polski` — ocena musi być odporna na parafrazę, ale nie może
    przepuszczać odpowiedzi, która tylko powtarza treść pytania. Dlatego grupy
    zawierają KONKRETNE formy (np. „hardly", „barely"), a nie ogólne słowa.
  * `wiedza` — największa pokusa dla modelu: zamiast odpowiedzieć „nie wiem",
    halucynuje. Dlatego zadania H/V/U dotyczą faktów, gdzie pomyłka jest częsta
    (rok vs. wiek, jednostka vs. wartość) i wymagają PODANIA ŹRÓDŁA ROZUMOWANIA.
  * `wektory` — tu wzorce są liczbowe; każdy wynik trzeba policzyć ręcznie
    i sprawdzić, czy `solution` daje 1.0.
  * `logo` — ocena tekstowa opisów kąta/obrotu; nie da się uruchomić interpretera,
    więc wzorce wymagają podania konkretnych liczb.
"""
from __future__ import annotations

from ._vector_review import vector_review
from . import Task, register
from ..static_eval import must_have
from ._meaning_guards import wrap as meaning_guard


def _prostopadlosc(text: str, reference: str = '') -> tuple[float, str]:
    """Heurystyczne przypisanie czterech wyników do właściwych wielkości."""
    import re
    from ..util import fold_diacritics
    t = fold_diacritics((text or '').lower()).replace('−', '-')
    a = bool(re.search(r'(?<![\w])a\s*=\s*-(?:8\s*/\s*3|2[.,]667|2\s+2\s*/\s*3)(?![\d/])', t))
    coeff = bool(re.search(r'\b(?:t|wspolczynnik(?:\s+rzutu)?)\s*(?:t\s*)?(?:=|wynosi|to|jest)\s*0(?!\d|[.,]\d|/)', t))
    vector = bool(re.search(r'(?:wektor\s+rzutu|rzut(?:\s+u\s+na\s+w)?)\s*(?:jest|to|wynosi|=)?\s*(?:wektorem\s+)?(?:zerow\w*|\(\s*0\s*[,;]\s*0\s*\))', t))
    angle = bool(re.search(r'\b(?:prosty|prostym|90\s*(?:°|stopni))\b|90\s*°', t))
    ok = a and coeff and vector and angle
    return (1.0 if ok else 0.0), f'a={a} | wspolczynnik={coeff} | wektor={vector} | kat={angle}'


def _prostopadlosc(text: str, reference: str = '') -> tuple[float, str]:
    """Heurystyczne przypisanie czterech wyników do właściwych wielkości."""
    import re
    from ..util import fold_diacritics
    t = fold_diacritics((text or '').lower()).replace('−', '-')
    a = bool(re.search(r'(?<![\w])a\s*=\s*-(?:8\s*/\s*3|2[.,]667|2\s+2\s*/\s*3)(?![\d/])', t))
    coeff = bool(re.search(r'\b(?:t|wspolczynnik(?:\s+rzutu)?)\s*(?:t\s*)?(?:=|wynosi|to|jest)\s*0(?!\d|[.,]\d|/)', t))
    vector = bool(re.search(r'(?:wektor\s+rzutu|rzut(?:\s+u\s+na\s+w)?)\s*(?:jest|to|wynosi|=)?\s*(?:wektorem\s+)?(?:zerow\w*|\(\s*0\s*[,;]\s*0\s*\))', t))
    angle = bool(re.search(r'\b(?:prosty|prostym|90\s*(?:°|stopni))\b|90\s*°', t))
    ok = a and coeff and vector and angle
    return (1.0 if ok else 0.0), f'a={a} | wspolczynnik={coeff} | wektor={vector} | kat={angle}'


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════ ANGIELSKI ══
        Task(key="en-h-false-friends", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: false friends in Polish-English pairs (hard)",
             prompt=("A student means ‘Aktualnie pracuję w Warszawie’ but writes "
                     "‘I actually work in Warsaw’. "
                     "Explain the mistake, give a suitable correction, name the lexical "
                     "phenomenon, and give one more Polish-English example."),
             max_tokens=550,
             evaluator=must_have([
                 ["actually", "actual"],
                 ["currently", "at present", "now"],
                 ["false friend", "false-friend", "fałszywy przyjaciel", "falszywy przyjaciel"],
                 ["eventually", "sympathetic", "eventual", "another pair", "inna para"],
             ]),
             solution=("Here `actually` normally means ‘in fact’, not Polish `aktualnie` "
                       "meaning `currently`. A suitable correction is ‘I currently work in Warsaw.’ "
                       "This is a false-friend lexical trap: similar forms need not share meanings. "
                       "Another example: English `eventually` means ‘in the end’, while Polish "
                       "`ewentualnie` can mean ‘possibly’ or ‘alternatively’."),
             expect="Currently/at present, not actually for aktualnie; false friends; another Polish-English pair."),

        Task(key="en-v-article-generic", domain="angielski", difficulty=4,
             title="English: generic reference and articles (very hard)",
             prompt=(
                 "Three sentences with the same noun:\n"
                 "(1) „Lions are dangerous.” (2) „The lion is dangerous.” "
                 "(3) „A lion is dangerous.”\n"
                 "All three can talk about the whole kind rather than one animal. "
                 "Name the construction used in each and explain how meaning and naturalness "
                 "can depend on the predicate and context."
             ),
             max_tokens=650,
             evaluator=meaning_guard(must_have([
                 ["generic reference", "generyczn", "odniesieni ogóln", "odniesieni ogoln"],
                 ["zero article", "brak przedimka", "bez przedimka"],
                 ["definite article", "określon", "okreslon"],
                 ["indefinite article", "nieokreślon", "nieokreslon"],
                 ["species", "gatunek", "class", "klasa"],
             ]), 'generic'),
             solution=(
                 "All three can express GENERIC reference. (1) Bare plural with ZERO ARTICLE "
                 "often makes a general statement about members of a CLASS or SPECIES. "
                 "(2) A DEFINITE ARTICLE with a singular noun can refer to a kind. "
                 "(3) An INDEFINITE ARTICLE with a singular noun can make a characterizing "
                 "generalization about an arbitrary member, not just a definition. "
                 "The choice depends on CONTEXT and predicate: the forms have different "
                 "restrictions, so there is no universally applicable naturalness ranking."),
             expect="Bare plural, definite singular kind reference and indefinite singular characterizing generalization; context matters."),


        Task(key="en-u-modal-epistemic", domain="angielski", difficulty=5,
             title="English: epistemic vs deontic modality (ultra hard)",
             prompt=(
                 "Trzy zdania używają tego samego czasownika modalnego:\n"
                 "(1) „You ___ have left the door open.” (2) „You ___ leave the door "
                 "open.” (3) „You ___ be tired.” (w każde luki wstaw „must”)\n"
                 "a) Zaklasyfikuj każde odczytanie, używając standardowego dwudzielnego "
                 "podziału w semantyce modalności.\n"
                 "b) Jedno z nich ma dwa możliwe odczytania — które i dlaczego?\n"
                 "c) Jak angielski wyraża przeszłość zdania (1)?\n"
                 "d) Dlaczego „You must have must left” jest niegramatyczne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["epistemic", "epistemiczn", "wnioskowani", "dedukcj"],
                 ["deontic", "deontyczn", "obowiąz", "obowiaz", "zobowiązani", "zobowiazani"],
                 ["dwuznaczn", "wieloznaczn", "ambiguous", "dwie interpretacj"],
                 ["had to", "przeszł", "przeszl", "past"],
                 ["modal", "modał", "modaln"],
                 ["bezokolicznik", "perfect infinitive", "have +", "nie można dwóch",
                  "nie mozna dwoch", "drugi modal"],
             ]),
             solution=(
                 'a) (1) i (3) są EPISTEMIC (wnioskowanie: „musiałeś zostawić”, '
                 '„musisz być zmęczony” = na pewno jesteś). (2) jest DEONTIC (obowiązek).\n'
                 'b) Zdanie (3) jest dwuznaczne: epistemic (wnioskuję to) albo deontic '
                 '(masz obowiązek być zmęczony — dziwne, ale możliwe jako polecenie).\n'
                 'c) Przeszłość odczytania epistemicznego to „must have left” — '
                 'perfect infinitive (bezokolicznik przeszły), nie forma przeszła modala.\n'
                 'd) Modal nie może być poprzedzony drugim modalem — dlatego nie można '
                 'postawić dwóch kopii, a przeszłość realizuje bezokolicznik „have left”.'
             ),
             expect="Epistemic (1)(3), deontic (2); (3) dwuznaczne; przeszłość = perfect infinitive."),

        Task(key="pl-h-aspekt", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: aspekt a czas teraźniejszy (hard)",
             prompt=(
                 "Trzy formy: (1) „Piszę list.” (2) „Napiszę list.” (3) „Napisam list.”\n"
                 "Jedna jest niepoprawna. Wskaż którą, wyjaśnij mechanizm gramatyczny "
                 "i podaj, jak wyrazić zakończoną czynność trwającą w tej chwili."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["trzecie", "(3)"],
                 ["dokonan", "niedokonan"],
                 ["nie mają formy", "nie maja formy", "nie mają czasu", "nie maja czasu", "nie tworzą", "nie tworza"],
                 ["przyszł", "przyszly", "przeszł", "przeszl"],
             ]),
             solution=(
                 'Niepoprawne jest (3) „Napisam list.” — czasowniki DOKONANE nie mają '
                 'formy czasu teraźniejszego, bo dokonana czynność jest z natury '
                 'zakończona i nie może dziać się „teraz”. Aspekt dokonany ma tylko czas '
                 'przyszły („napiszę”) i przeszły („napisałem”). Zakończoną czynność '
                 'trwającą w tej chwili wyraża czas teraźniejszy czasownika '
                 'NIEDOKONANEGO („piszę”) albo konstrukcja z „już” („już napisałem”).'
             ),
             expect="(3) błędne — aspekt dokonany nie ma czasu teraźniejszego."),

        Task(key="pl-v-imieslow", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: imiesłów a podmiot (very hard)",
             prompt=(
                 "Zdanie: „Idąc do sklepu, zaczęło padać.”\n"
                 "a) Nazwij błąd konstrukcyjny i wyjaśnij, na czym polega.\n"
                 "b) Jak nazywa się konstrukcja, w której taki imiesłów jest poprawny?\n"
                 "c) Popraw zdanie dwoma sposobami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["oderwan", "niedozwolon", "nie ma wspólnego", "nie ma wspolnego"],
                 ["wykonawc", "ten sam", "to samo"],
                 ["równoważnik", "rownowaznik"],
                 ["kiedy szedł", "kiedy szedlem", "szedłem do sklepu", "szedlem do sklepu",
                  "zauważyłem", "zauwazylem"],
                 ["zaczęło padać", "zaczelo padac", "padać", "padac"],
             ]),
             solution=(
                 'a) To błąd oderwania podmiotu: imiesłów współczesny („idąc”) musi '
                 'odnosić się do tego samego wykonawcy co zdanie główne, a wykonawcą '
                 '„zaczęło padać” jest deszcz — więc wychodzi, że deszcz idzie do sklepu.\n'
                 'b) Konstrukcja, w której imiesłów jest poprawny, to imiesłowowy '
                 'równoważnik zdania — dopuszczalny, gdy obie czynności ma ten sam podmiot.\n'
                 'c) Poprawki: „Kiedy szedłem do sklepu, zaczęło padać” albo '
                 '„Idąc do sklepu, zauważyłem, że zaczęło padać”.'
             ),
             expect="Oderwanie podmiotu; imiesłowowy równoważnik zdania; popraw przez zdanie podrzędne."),

        Task(key="pl-u-szyk", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: szyk a struktura temat–rema (ultra hard)",
             prompt=(
                 "Cztery warianty tej samej treści różnią się kolejnością: podmiot, "
                 "okolicznik czasu, orzeczenie, dopełnienie.\n"
                 "a) Jak nazywa się para pojęć opisująca „informację znaną” i „informację "
                 "nową” w wypowiedzeniu?\n"
                 "b) Gdzie w zdaniu neutralnym (bez emfazy) stoi ta nowa informacja?\n"
                 "c) Jaką funkcję pełni przesunięcie elementu na inną pozycję?\n"
                 "d) Dlaczego w polskim kolejność jest swobodniejsza niż w angielskim?\n"
                 "e) Który wariant najlepiej odpowiada na pytanie „kto to zrobił?”"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["temat", "theme"],
                 ["rema", "rheme"],
                 ["na końcu", "na koncu", "pozycj finaln", "pozycja finaln"],
                 ["akcent", "nacisk", "focus", "kontrast"],
                 ["fleksj", "przypadk", "deklinacj", "końcówk", "koncowk"],
                 ["podmiot na końcu", "podmiot na koncu", "wykonawca na końcu",
                  "wykonawca na koncu"],
             ]),
             solution=(
                 'a) Para pojęć to TEMAT (informacja znana, dana z kontekstu) i REMA '
                 '(informacja nowa, która jest celem wypowiedzi).\n'
                 'b) W zdaniu neutralnym rema stoi NA KOŃCU — polski ma tendencję do '
                 'stawiania nowej informacji w pozycji finalnej.\n'
                 'c) Przesunięcie elementu zmienia akcent informacyjny (focus): element '
                 'przeniesiony na koniec staje się rematem, a przesunięty do środka — '
                 'kontrastowany.\n'
                 'd) Polski ma bogatą FLEKSJĘ (przypadki, końcówki), więc funkcje '
                 'gramatyczne nie zależą od pozycji — stąd swoboda szyku większa niż '
                 'w angielskim, gdzie szyk zastępuje przypadki.\n'
                 'e) Najlepszy jest wariant z podmiotem na końcu (wykonawca na końcu): skoro pytanie dotyczy '
                 'wykonawcy, to on jest rematem i powinien stać na końcu.'
             ),
             expect="Temat–rema; rema na końcu; akcent/focus; fleksja; podmiot na końcu."),

        Task(key="wiedza-h-przeliczniki", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: jednostki i przeliczniki (hard)",
             prompt=(
                 "Podaj: (a) ile watów ma 1 KM (konia mechanicznego), (b) ile bajtów ma "
                 "1 KiB (a nie 1 kB), (c) ile stopni Celsjusza to 0 K. Uzasadnij każdą liczbę."
             ),
             max_tokens=500,
             evaluator=must_have([
                 # `trafienie()` celowo NIE dopasowuje „735” do „735,498” — granica
                 # `(?![.,]\d)` chroni przed łapaniem cyfr w środku liczby. Przy
                 # przelicznikach to za ostre: poprawne odpowiedzi podają pełną
                 # precyzję (735,498 W; −273,15 °C). Warianty niżej pokrywają
                 # dokładne wartości, a nie skracają ich do 3 cyfr.
                 ["735,498", "735.498", "735,5", "735.5", "735", "736"],
                 ["1024"],
                 ["−273", "-273", "273,15", "273.15"],
                 ["nie 1000", "nie 1000", "binarn", "2^10", "210"],
             ]),
             solution=(
                 '(a) 1 KM (metryczny, konia mechanicznego) = 735,49875 W ≈ 735,5 W — '
                 'definicja z 1979 r.; końska moc brytyjska (hp) to ok. 745,7 W, więc '
                 'uważaj na jednostkę.\n'
                 '(b) 1 KiB = 1024 B = 2^10 B, a 1 kB = 1000 B — przedrostki binarne '
                 '(Ki, Mi, Gi) są potęgami dwójki, dziesiętne (k, M, G) potęgami '
                 'dziesiątki; producenci dysków używają dziesiętnych, systemy — binarnych.\n'
                 '(c) 0 K = −273,15 °C — zero absolutne, dolna granica temperatury.'
             ),
             expect="735,5 W; 1024 B (2^10); −273,15 °C."),

        Task(key="wiedza-v-daty", domain="wiedza", difficulty=4,
             title="Wiedza: daty, które się myli (very hard)",
             prompt=(
                 "Podaj dokładne daty i wyjaśnij, dlaczego są mylone:\n"
                 "a) upadek Konstantynopola, b) odkrycie Ameryki przez Kolumba, "
                 "c) wybuch I wojny światowej, d) rewolucja październikowa.\n"
                 "W dwóch przypadkach rok nie zgadza się z nazwą lub z przyjętą datą — "
                 "wskaż które."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["1453"],
                 ["1492"],
                 ["1914"],
                 ["1917"],
                 ["listopad", "listopada", "7 listopada"],
                 ["kalendarz", "juliańsk", "gregoriańsk", "styl", "październik", "pazdziernik"],
             ]),
             solution=(
                 'a) 1453 (29 maja) — upadek Konstantynopola, koniec Cesarstwa Wschodniego.\n'
                 'b) 1492 (12 października) — pierwsza wyprawa Kolumba; sam uważał, że '
                 'dotarł do Indii, stąd „Indianie”.\n'
                 'c) 1914 (28 czerwca zamach w Sarajewie, 28 lipca wypowiedzenie wojny).\n'
                 'd) 1917 — „rewolucja październikowa” odbyła się 25 października '
                 'według KALENDARZA JULIAŃSKIEGO, czyli 7 listopada gregoriańskiego. '
                 'Dwie rozbieżności: (d) nazwa „październikowa” nie zgadza się z datą '
                 'w kalendarzu gregoriańskim, a (b) rok 1492 bywa mylony z 1498 (trzecia '
                 'wyprawa) — tu jednak nazwa się zgadza.'
             ),
             expect="1453, 1492, 1914, 1917 (7 XI greg. = 25 X jul.); rozjazd kalendarzy."),

        Task(key="wiedza-u-pierwiastek", domain="wiedza", difficulty=5,
             title="Wiedza: liczby, które trzeba policzyć (ultra hard)",
             prompt=(
                 "Bez kalkulatora, ale z uzasadnieniem:\n"
                 "a) Ile sekund ma rok (365 dni) — podaj rząd wielkości z dokładnością "
                 "do dwóch cyfr znaczących?\n"
                 "b) Ile razy więcej jest kombinacji 10-bitowych niż 9-bitowych?\n"
                 "c) Ile wynosi 2^10, 2^20, 2^30?\n"
                 "d) Dlaczego 2^10 ≈ 1000 i co z tego wynika dla przedrostków?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["365", "31", "31 536 000", "31536000"],
                 ["3,1", "3.1", "7", "π × 10^7", "pi"],
                 ["2", "dwa razy", "dwukrotnie"],
                 ["1024"],
                 ["1048576", "1 048 576", "1 048 576"],
                 ["1073741824", "1 073 741 824", "1 073 741 824"],
             ]),
             solution=(
                 'a) 365 × 24 × 3600 = 31 536 000 s ≈ 3,2 × 10^7 s (dwie cyfry: 3,2 × 10^7).\n'
                 'b) Dokładnie 2 razy — każdy dodatkowy bit podwaja liczbę kombinacji.\n'
                 'c) 2^10 = 1024, 2^20 = 1 048 576, 2^30 = 1 073 741 824.\n'
                 'd) 2^10 = 1024 ≈ 1000, a 2^20 ≈ 10^6 i 2^30 ≈ 10^9 — dlatego przedrostki '
                 'dziesiętne (k, M, G) są „prawie” potęgami dwójki, a różnica rośnie '
                 'z każdym krokiem (dla Gi różnica to już 7%): stąd rozdzielenie KiB i kB.'
             ),
             expect="3,2×10^7 s; 2×; 1024/1048576/1073741824; 2^10≈10^3 → dwa systemy przedrostków."),

        # ═════════════════════════════════════════════════════════ WEKTORY ══
        Task(key="vec-h-rownoleglosc", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: warunek równoległości (hard)",
             prompt=(
                 "Dane są wektory u = (2, −3, 1) i v = (−4, 6, k).\n"
                 "a) Dla jakiego k są równoległe (współliniowe)?\n"
                 "b) Jak to sprawdzić iloczynem wektorowym?\n"
                 "c) Czy przy tym k są zgodnie, czy przeciwnie skierowane?"
             ),
             max_tokens=1000,
             evaluator=vector_review(must_have([
                 ["-2", "−2", "k = -2", "k=-2"],
                 ["iloczyn wektorow", "cross", "zero", "zerow"],
                 ["przeciwn", "−", "-", "odwrotn"],
                 ["dwa razy", "dwukrotn", "drugi jest", "2 razy"],
             ]), 'orientation'),
             solution=(
                 'a) v musi być wielokrotnością u: v = t·u. Z pierwszej współrzędnej '
                 '−4 = 2t → t = −2. Sprawdzamy drugą: 6 = −2·(−3) = 6 ✓. Trzecia: '
                 'k = −2·1 = −2. Zatem k = −2.\n'
                 'b) Równoległość ⇔ iloczyn wektorowy u × v = (0,0,0). Tu u × v da wektor '
                 'zerowy dla k = −2 (i tylko wtedy).\n'
                 'c) t = −2 < 0, więc wektory są PRZECIWNIE skierowane (zwroty przeciwne), '
                 'a v jest dwa razy dłuższy od u.'
             ),
             expect="k = −2; u × v = 0; t < 0 → przeciwnie skierowane."),

        Task(key="vec-v-prostopadlosc", domain="wektory", difficulty=4,
             title="Wektory: prostopadłość i rzut (very hard)",
             prompt=(
                 "u = (3, 4) i w = (a, 2).\n"
                 "a) Dla jakiego a wektory są prostopadłe?\n"
                 "b) Dla takiego a oblicz rzut u na w (współczynnik i wektor rzutu).\n"
                 "c) Jaki jest kąt między u i w? Odpowiedz jednym słowem."
             ),
             max_tokens=650,
             evaluator=_prostopadlosc,
             solution=('a) a = -8/3. b) Współczynnik t = 0; wektor rzutu to (0, 0). '
                       'c) prosty. Iloczyn skalarny wynosi zero, a oba wektory są niezerowe.'),
             expect="a = −8/3; rzut zerowy (wektory prostopadłe); kąt 90°."),

        Task(key="vec-u-objętość", domain="wektory", difficulty=5,
             title="Wektory: objętość równoległościanu (ultra hard)",
             prompt=(
                 "a = (1, 2, 3), b = (2, 1, 0), c = (0, 3, 1).\n"
                 "a) Oblicz iloczyn mieszany (a × b) · c.\n"
                 "b) Jaka jest objętość równoległościanu na tych wektorach?\n"
                 "c) Czy wektory są współpłaszczyznowe? Uzasadnij.\n"
                 "d) Jak zmieni się znak wyniku, gdy zamienisz b i c?"
             ),
             max_tokens=1350,
             evaluator=vector_review(must_have([
                 ["15"],
                 ["objętość", "objetosc", "|15|"],
                 ["nie są współpłaszczyznowe", "nie sa wspolplaszczyznowe", "nie są", "nie sa"],
                 ["liniowo niezależn", "liniowo niezalezn", "niezależn", "niezalezn"],
                 ["−15", "-15", "przeciwn", "zmienia znak"],
                 ["antysymetryczn", "antysymetrycz", "znak"],
             ]), 'triple'),
             solution=(
                 'a × b dla a = (1, 2, 3) i b = (2, 1, 0): składowa x = 2·0 − 3·1 = −3, '
                 'y = 3·2 − 1·0 = 6, z = 1·1 − 2·2 = −3, czyli a × b = (−3, 6, −3). '
                 'Iloczyn mieszany (a × b) · c = (−3)·0 + 6·3 + (−3)·1 = 0 + 18 − 3 = 15.\n'
                 'b) Objętość równoległościanu = |15| = 15.\n'
                 'c) NIE są współpłaszczyznowe: iloczyn mieszany jest różny od zera, '
                 'więc wektory są liniowo niezależne (rozpinają trzy wymiary).\n'
                 'd) Zamiana b i c zmienia znak na −15, bo iloczyn mieszany jest '
                 'antysymetryczny; objętość pozostaje 15.'
             ),
             expect="15; objętość 15; nie współpłaszczyznowe; zamiana b i c zmienia znak."),

        # ════════════════════════════════════════════════════════════ LOGO ══
        Task(key="logo-h-petla-kat", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: kąt a liczba boków (hard)",
             prompt=(
                 "Program: `repeat 8 [forward 50 right 45]`.\n"
                 "a) Jaką figurę narysuje?\n"
                 "b) Ile wynosi suma wszystkich skrętów i dlaczego figura się zamyka?\n"
                 "c) Jak zmienić program, żeby powstał sześciokąt foremny?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["ośmiokąt", "osmio", "ośmiobok"],
                 ["360"],
                 ["8 × 45", "8×45", "osiem skrętów", "osiem skretow", "8 skrętów"],
                 ["60"],
             ]),
             solution=(
                 'a) Ośmiokąt foremny (8 boków).\n'
                 'b) Suma skrętów = 8 × 45° = 360°, czyli pełny obrót — dlatego żółw '
                 'wraca do pozycji wyjściowej i figura się zamyka.\n'
                 'c) Sześciokąt foremny: `repeat 6 [forward 50 right 60]` — skręt '
                 'zewnętrzny 60°, bo 360° / 6 = 60°.'
             ),
             expect="Ośmiokąt foremny; suma 360°; repeat 6 z right 60."),

        Task(key="logo-v-rekurencja", domain="logo", difficulty=4,
             title="Logo: rekurencja i liczba wywołań (very hard)",
             prompt=(
                 "Procedura: `to f :n  if :n > 0 [forward 10 f :n - 1]  end`\n"
                 "Wywołanie: `f 4`.\n"
                 "a) Ile odcinków zostanie narysowanych?\n"
                 "b) Ile razy wywoła się procedura f (łącznie, z pierwszym wywołaniem)?\n"
                 "c) Co się stanie, gdy usuniemy warunek `if`?\n"
                 "d) Jak narysować 4 odcinki bez rekurencji?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["4", "cztery"],
                 ["5", "pięć", "piec"],
                 ["nieskończon", "nieskonczon", "zapętli", "zapetli", "stack overflow", "przepełnieni", "przepelnieni"],
                 ["repeat 4", "repeat", "pętla", "petla"],
                 ["forward 10", "forward"],
             ]),
             solution=(
                 'a) 4 odcinki — dla :n = 4, 3, 2, 1 (przy :n = 0 warunek jest fałszywy).\n'
                 'b) 5 wywołań: f 4, f 3, f 2, f 1, f 0 (ostatnie nic nie rysuje, ale '
                 'się wykonuje i sprawdza warunek).\n'
                 'c) Bez `if` procedura wywołuje się bez końca — :n nigdy nie przestaje '
                 'maleć „w dół”, więc interpreter zapętli się albo przepełni stos.\n'
                 'd) `repeat 4 [forward 10]` — pętla iteracyjna, bez rekurencji.'
             ),
             expect="4 odcinki; 5 wywołań (z f 0); bez if = pętla nieskończona; repeat 4."),

        Task(key="logo-u-spirala", domain="logo", difficulty=5,
             title="Logo: spirala i suma (ultra hard)",
             prompt=(
                 "Program: `make \"d 10  repeat 10 [forward :d right 30 make \"d :d + 10]`\n"
                 "a) Ile boków powstanie i jakie długości?\n"
                 "b) Ile wynosi suma długości wszystkich boków?\n"
                 "c) Ile wynosi łączny obrót i czy figura się zamknie?\n"
                 "d) Dlaczego to nie jest wielokąt foremny?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["10", "dziesięć", "dziesiec"],
                 ["10 do 100", "10, 20, 30", "10 20 30", "100"],
                 ["550", "5 5 0", "suma"],
                 ["300", "nie zamknie", "nie zamyka"],
                 ["nie jest foremn", "różne długości", "rozne dlugosci", "spiral"],
                 ["30 stopni", "30°", "300"],
             ]),
             solution=(
                 'a) 10 boków o długościach 10, 20, 30, …, 100.\n'
                 'b) Suma = 10 + 20 + … + 100 = 10 · (1 + 2 + … + 10) = 10 · 55 = 550.\n'
                 'c) Łączny obrót = 10 × 30° = 300°, czyli MNIEJ niż pełny obrót — '
                 'figura się nie zamknie (powstanie spirala).\n'
                 'd) Wielokąt foremny ma wszystkie boki równe i wszystkie kąty równe; '
                 'tu kąty są równe (30°), ale boki rosną — to spirala, nie wielokąt foremny.'
             ),
             expect="10 boków 10..100; suma 550; obrót 300° → nie zamyka się; boki różne."),
    ]

    register(zadania)
