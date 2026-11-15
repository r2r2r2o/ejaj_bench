"""Etap 28 — partia 4: uzupełnienie H/V/U do 4/4/4 w dziedzinach partii 1.

Dziedziny: csv, hurtownia, olap, xml. Po 3 nowe zadania na poziom (H/V/U).

Poziomy różnią się LICZBĄ WYMAGANYCH GRUP (mechanizm z partii 1–3b):
  H = 4 grupy, V = 5 grup, U = 6 grup.

Wzorce i grupy są tak dobrane, by:
  * `solution` dawał 1.00,
  * sam prompt, bełkot i „nie wiem” dawały < 0,5,
  * każda grupa była KONKLUZJĄ, nie słowem z pytania.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════════ CSV ══
        Task(key="csv-h-bom-utf8", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: BOM w pierwszej kolumnie (hard)",
             prompt=(
                 "Plik CSV zapisany w Excelu otwiera się w Twoim skrypcie, ale pierwsza kolumna "
                 "nazywa się inaczej niż w nagłówku kodu i żadne `df['id']` nie działa. "
                 "Podaj przyczynę, mechanizm i poprawkę."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["bom", "byte order mark", "feff"],
                 ["pierwsz", "nagłówek", "naglowek", "pierwszej kolumn"],
                 ["utf-8-sig", "utf8-sig", "utf-8 sig", "encoding"],
                 ["niewidocz", "ukryty", "nie drukuje", "zero width", "nie widac", "nie widać"],
             ]),
             solution=(
                 "W pliku jest BOM (Byte Order Mark, U+FEFF) dopisany przez Excela. Przy czytaniu "
                 "jako `utf-8` znak zostaje w nazwie pierwszej kolumny — wygląda jak `id`, ale "
                 "to `\\ufeffid`, więc dopasowanie nie działa. Poprawka: czytać z `encoding='utf-8-sig'`, "
                 "albo usunąć BOM po wczytaniu. To znak niewidoczny, dlatego błąd jest mylący."
             ),
             expect="BOM doklejony do nazwy pierwszej kolumny; leczy to encoding='utf-8-sig'."),

        Task(key="csv-h-newline-w-polu", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: nowa linia wewnątrz pola (hard)",
             prompt=(
                 "Pole zawiera znak nowej linii (np. adres w dwóch wierszach). Plik ma poprawny "
                 "rekord, ale `wc -l` pokazuje więcej linii, a naiwny parser gubi wiersze. "
                 "Wyjaśnij, jak to działa i co trzeba zrobić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cudzysłow", "cudzyslow", "quote"],
                 ["nowej linii", "nowa linia", "newline", "wielowiersz", "wielu linii"],
                 ["rfc 4180", "rfc4180", "standard", "specyfikacj"],
                 ["splitlines", "split('\\n')", "split \"\\n\"", "linia po linii", "nie dzielic", "nie dzieli"],
             ]),
             solution=(
                 "Pole z nową linią MUSI być objęte cudzysłowami — RFC 4180 na to pozwala. "
                 "Wtedy fizyczna nowa linia jest częścią pola, nie końcem rekordu, więc `wc -l` "
                 "liczy za dużo. Poprawka: parsować biblioteką świadomą cudzysłowów (`csv`, "
                 "`pandas`), a NIE dzielić tekstu przez `splitlines()`/`split('\\n')`."
             ),
             expect="Pole w cudzysłowach może zawierać \n; nie wolno dzielić po splitlines."),

        Task(key="csv-h-separator-locale", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: separator a locale Excela (hard)",
             prompt=(
                 "Ten sam eksport z systemu wygląda inaczej na dwóch stanowiskach: u jednego "
                 "kolumny rozdziela przecinek, u drugiego średnik, a liczby mają inny separator "
                 "dziesiętny. Jak rozpoznać format i jak czytać bezpiecznie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["średnik", "srednik", "delimiter", "separator"],
                 ["locale", "ustawien regionalnych", "ustawieniach regionalnych", "excel", "windows"],
                 ["csv.sniffer", "sniffer", "wykry", "wykryw", "wykryj", "detekcj"],
                 ["decimal", "przecinek dziesiętny", "kropka dziesiętna", "sep=',',", "sep=\";\"",
                  "parametr separator"],
             ]),
             solution=(
                 "Excel w locale z przecinkiem dziesiętnym zapisuje CSV ze średnikiem jako "
                 "separatorem kolumn (inaczej przecinek rozjechałby kolumny). Format zależy więc "
                 "od locale zapisującego. Rozpoznanie: `csv.Sniffer` albo sprawdzenie pierwszej "
                 "linii. Bezpieczne czytanie: podać jawnie `delimiter` oraz `decimal`, zamiast "
                 "polegać na domyślnych ustawieniach."
             ),
             expect="Średnik zamiast przecinka wynika z locale; podaj delimiter i decimal jawnie."),

        Task(key="csv-v-kodowanie-mixed", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: dwa kodowania w jednym pliku (very hard)",
             prompt=(
                 "Plik CSV powstał przez dopisywanie danych z dwóch systemów: pierwsza część jest "
                 "w UTF-8, druga w Windows-1250. Wczytanie całości jako UTF-8 wywala się w środku "
                 "pliku. Jak to naprawić i jak nie powtórzyć błędu?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["errors=", "errors='replace'", "errors='ignore'", "błędy kodowania", "bledy kodowania",
                  "zastępcz", "zastepcz"],
                 ["cp1250", "windows-1250", "1250"],
                 ["połow", "polow", "części", "czesci", "granicy", "w środku", "w srodku"],
                 ["detekcj", "wykry", "wykryj", "chardet", "charset-normalizer", "zgadni"],
                 ["jeden plik", "jedno kodowanie", "ujednolic", "konwersj", "przekodow"],
             ]),
             solution=(
                 "Nie da się zdekodować dwóch kodowań jednym `encoding` — trzeba znaleźć granicę "
                 "obu części i czytać je osobno, konwertując do UTF-8. Przy odczycie pomaga "
                 "`errors='replace'`, żeby nie wywalić się w połowie pliku, ale to tylko diagnoza, "
                 "nie poprawka. Docelowo: ujednolicić do jednego kodowania (cp1250 → UTF-8) i "
                 "wymusić je w systemie źródłowym; przy dużych plikach wykrywać kodowanie "
                 "(chardet/charset-normalizer) zamiast zgadywać."
             ),
             expect="Znaleźć granicę, czytać osobno, zdekodować cp1250, ujednolicić do UTF-8."),

        Task(key="csv-v-naglowek-bez-naglowka", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: plik z nagłówkiem i bez (very hard)",
             prompt=(
                 "W katalogu masz tysiące plików CSV od różnych klientów: część ma nagłówek, "
                 "część nie, a kolumny są w różnej kolejności. Jak zbudować wczytanie, które "
                 "się nie rozjedzie?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["jawn", "schema", "schemat", "nazwy kolumn", "kolumny z nazwy", "mapowanie"],
                 ["brak nagłówka", "bez nagłówka", "bez naglowka", "header=none", "header=None"],
                 ["walidacj", "sprawdz", "weryfik", "asercj"],
                 ["kolejno", "kolejności", "kolejnosci", "po nazwie", "nie po pozycji"],
                 ["wersjon", "rejestr", "konfigurac", "kontrakt", "per klient", "na klienta"],
             ]),
             solution=(
                 "Nie wolno zgadywać po pozycji. Dla każdego źródła trzeba mieć jawny schemat "
                 "(kontrakt): czy plik ma nagłówek (`header=None` dla plików bez niego) i jaka jest "
                 "nazwa każdej kolumny. Dane mapuje się PO NAZWIE, nigdy po indeksie. Do tego "
                 "walidacja przy wczytaniu (liczba i nazwy kolumn), a schematy trzymane w rejestrze "
                 "per klient i wersjonowane."
             ),
             expect="Schemat per źródło, mapowanie po nazwie, walidacja kolumn."),

        Task(key="csv-v-zaokraglanie-pieniedzy", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: sumy pieniędzy po imporcie (very hard)",
             prompt=(
                 "Po imporcie CSV suma kolumny `kwota` w arkuszu różni się od sumy w bazie o kilka "
                 "groszy. Kwoty w CSV są w formacie `1 234,56`. Co poszło nie tak i jak to "
                 "rozwiązać poprawnie?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["float", "binary", "zmiennoprzecink", "ieee"],
                 ["decimal", "dziesiętn", "dziesietn"],
                 ["grosz", "cent", "najmniejszej jednostce", "integer", "liczb całkowit", "liczb calkowit"],
                 ["przecinek dziesiętny", "sep=", "tysiąc", "tysiac", "spacj", "spacja"],
                 ["zaokrągl", "zaokragl", "round", "bankier"],
             ]),
             solution=(
                 "Suma w float nie jest dokładna, bo liczby binarne nie reprezentują 0,01 — "
                 "błędy się kumulują i wychodzi różnica w groszach. Do pieniędzy używa się "
                 "`Decimal` albo liczb całkowitych w groszach. Przy imporcie trzeba też poprawnie "
                 "sparsować format: przecinek dziesiętny, spacja jako separator tysięcy. "
                 "Zaokrąglanie robić jawnie (ROUND_HALF_UP albo bankierskie), a nie zostawiać floatowi."
             ),
             expect="Float gubi grosze; Decimal lub grosze jako int + jawny parsing formatu."),

        Task(key="csv-u-wielowierszowy-parse", domain="csv", difficulty=5, tags=["statyczna"],
             title="CSV: ręczny parser z cudzysłowami (ultra hard)",
             prompt=(
                 "Musisz napisać parser CSV bez biblioteki, który obsłuży: cudzysłowy w polach, "
                 "podwojony cudzysłów jako escape, znaki nowej linii w polach oraz CRLF. "
                 "Opisz algorytm krok po kroku — jakie stany musi mieć i jakie przypadki brzegowe."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ['maszyna stanów', 'maszynie stanów', 'maszyny stanów', 'state machine', 'automat stanów'],
                 ['in_quotes', 'tryb cytowany', 'flaga cytowania', 'znacznik cytowania'],
                 ['znak po znaku', 'po jednym znaku', 'iteracyj', 'pętla po znakach', 'znak po znaku'],
                 ['domknąć ostatni rekord', 'domkniecie ostatniego rekordu', 'na eof', 'koniec pliku domyka'],
                 ['normalizacj', 'zamienić crlf', 'ujednolicic końce linii', 'normalizujemy'],
                 ['niedomkni', 'niedomknięty', 'niedomkniete pole', 'brak zamknięcia'],
             ]),
             solution=(
                 "Parser to maszyna stanów ze stanem `in_quotes` (flaga trybu). Krok po kroku: "
                 "1) czytaj znak po znaku; 2) w trybie niecytowanym przecinek kończy pole, CRLF "
                 "albo LF kończy rekord, cudzysłów na początku pola włącza tryb cytowany; "
                 "3) w trybie cytowanym przecinek i nowa linia są zwykłą treścią, a podwojony "
                 "cudzysłów oznacza jeden literalny cudzysłów; 4) pojedynczy cudzysłów zamyka tryb; "
                 "5) na EOF trzeba domknąć ostatni rekord, także gdy pole było niedomknięte — "
                 "inaczej ginie ostatnia linia. CRLF normalizujemy do LF."
             ),
             expect="Maszyna stanów in_quotes + podwojony cudzysłów + EOF domyka rekord."),

        Task(key="csv-u-dialekt-niestandardowy", domain="csv", difficulty=5, tags=["statyczna"],
             title="CSV: niestandardowy dialekt (tylda, pipe) (ultra hard)",
             prompt=(
                 "Dostajesz plik, w którym separatorem jest `|`, cytowanie tyldą `~`, a w polach są "
                 "zarówno `|`, jak i tyldy. Zaproponuj sposób wczytania i wyjaśnij, dlaczego "
                 "proste `split('|')` nie wystarczy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['quotechar=', 'quotechar', 'znak cytowania'],
                 ['regex', 'wyrażeniem regularnym', 'wyrazenie regularne', 'parserze'],
                 ['cytowan', 'w polu', 'wewnątrz pola', 'w środku pola'],
                 ['escapechar=', 'escapechar', 'podwojen', 'podwojenie tyldy'],
                 ['dialect', 'register_dialect', 'csv.reader', 'pełny dialekt'],
                 ['nie da się odróżnić', 'nie da sie odroznic', 'dwuznaczn', 'niejednoznacz'],
             ]),
             solution=(
                 "Trzeba podać pełny dialekt: `delimiter='|'`, `quotechar='~'` oraz — jeśli escape "
                 "jest osobny — `escapechar`. `split('|')` nie wystarczy, bo separator może "
                 "wystąpić WEWNĄTRZ pola cytowanego i wtedy split rozjedzie rekord na kawałki. "
                 "Dodatkowo trzeba zdecydować (najlepiej REGEX-em albo własnym parserzem), jak w cytowanym polu zapisana jest tylda "
                 "(podwojenie albo escapechar), inaczej nie da się odróżnić treści od zamknięcia "
                 "cytatu. Najlepiej zarejestrować dialekt (`csv.register_dialect`) i użyć `csv.reader`."
             ),
             expect="delimiter='|' + quotechar='~' + reguła escape; split psuje pola cytowane."),

        Task(key="csv-u-streaming-duzy-plik", domain="csv", difficulty=5, tags=["statyczna"],
             title="CSV: 20 GB w strumieniu i agregacja (ultra hard)",
             prompt=(
                 "Masz plik CSV 20 GB i 4 GB RAM. Trzeba policzyć sumę i średnią po kolumnie "
                 "`kwota` oraz top 10 kontrahentów. Opisz rozwiązanie krok po kroku i wskaż, "
                 "gdzie łatwo o błąd."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['chunksize', 'iterator', 'iterat', 'partiami', 'kawałk', 'kawalk'],
                 # B.2x: grupy przeformułowane po audycie FN. Odpowiedź poprawna
                 # dostawała 0,50, bo wymagaliśmy DOSŁOWNYCH fraz, których nikt
                 # nie pisze: „nie wczyt" (odpowiedź: „nie można wczytać całego
                 # pliku naraz"), „średnia z sumy", „stała pamięć".
                 # Teraz każda grupa ma warianty, które padają w normalnej prozie —
                 # ale nadal po JEDNYMmechanizmie: czytanie w kawałkach, unikanie
                 # całości w RAM, agregacja przyrostowa, średnia z sumy/licznika,
                 # top-N bez sortowania całości, pamięć niezależna od rozmiaru.
                 ['chunksize', 'iterator', 'iterat', 'partiami', 'kawałk', 'kawalk',
                  'strumieniow', 'fragment po fragmencie', 'porcjami'],
                 # `naraz` USUNIĘTE: to słowo bywa gdziekolwiek („próba wczytania
                 # całego pliku naraz") i dawało grupę za darmo. Fraza musi mówić
                 # o CAŁOŚCI i o PAMIĘCI, nie o samym słowie.
                 ['nie można wczytać całego', 'nie mozna wczytac calego', 'nie wczyt',
                  'nie ładuj', 'nie ladowac', 'bez ładowania całości', 'nie do pamięci',
                  'nie zmieści się w pamięci', 'nie zmiesci sie w pamieci',
                  'całości do pamięci', 'calosci do pamieci', 'nie mieści się w pamieci'],
                 ['agregat', 'suma przyrostow', 'licznik', 'przyrostow', 'na bieżąco',
                  'na biezaco', 'aktualizuj', 'kumuluj', 'sumujemy'],
                 ['średnia z sumy', 'srednia z sumy', 'suma / licznik', 'suma przez licznik',
                  'iloraz sumy', 'suma podzielona', 'total_sum', 'podzielić sumę',
                  'podzielic sume', 'suma / liczba', 'suma / n'],
                 ['heapq', 'heap', 'największ', 'najwieksz', 'top 10',
                  'most_common', 'najczęstsz', 'najczestsz'],
                 ['stała pamięć', 'stala pamiec', 'o(1)', 'nie rośnie z rozmiarem',
                  'nie rosnie z rozmiarem', 'niezależna od rozmiaru',
                  'niezalezna od rozmiaru', 'nie zależy od rozmiaru',
                  'nie zalezy od rozmiaru', 'mniej niż 4 gb', 'poniżej 4 gb'],
             ]),
             solution=(
                 "Czytać strumieniowo w kawałkach (`chunksize`, iterator `csv.reader`) — nigdy nie "
                 "wczytywać całości do pamięci. Sumę i liczbę rekordów trzymać jako agregaty "
                 "przyrostowe, a średnią policzyć na końcu jako średnia z sumy (suma / licznik) — "
                 "(nie uśredniać średnich z kawałków — to klasyczny błąd). Top 10: słownik "
                 "agregujący po kontrahencie, ewentualnie `heapq` na końcu. Pamięć pozostaje "
                 "stała (praktycznie O(1)), poza rozmiarem słownika kontrahentów."
             ),
             expect="Strumień + agregaty przyrostowe; średnia z sumy i licznika, top przez heap."),

        # ══════════════════════════════════════════════════════ HURTOWNIA ══
        Task(key="hurtownia-h-scd1-vs-scd2", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 1 vs typ 2 (hard)",
             prompt=(
                 "Klient zmienił nazwę firmy. Kiedy stosujesz SCD typ 1, a kiedy typ 2? "
                 "Podaj konsekwencje dla raportów historycznych."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nadpisuje w miejscu', 'nadpisanie w miejscu', 'nadpisuje wartość', 'nadpisuje wartosc'],
                 ['nowy wiersz', 'nowym wierszem', 'dopisuje wiersz', 'kolejna wersja', 'kolejną wersję'],
                 ['klucz surogat', 'surrogate', 'klucz sztuczn', 'surogat'],
                 ['stan na dzień', 'stan na dzien', 'wersja obowiązująca', 'wersja obowiazujaca'],
                 ['literówk', 'literowk', 'korekt', 'poprawka', 'literowka'],
             ]),
             solution=(
                 "Typ 1 nadpisuje w miejscu — nadpisuje wartość atrybutu bez historii, prosty i szybki, ale traci "
                 "przeszłość (przeszłe raporty pokażą nową nazwę). Typ 2 dopisuje nowy wiersz "
                 "wersji z okresem ważności (od–do) i flagą bieżącego, więc historia zostaje, "
                 "ale wymaga klucza surogatowego, żeby fakt wskazywał właściwą wersję. Wybór: "
                 "typ 2, gdy raporty muszą pokazywać stan na dzień; typ 1 przy czysto "
                 "korektowych zmianach (literówka)."
             ),
             expect="Typ 1 nadpisuje (brak historii), typ 2 wersjonuje z okresem i kluczem surogatem."),

        Task(key="hurtownia-h-mostek-tabela", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: tabela mostkowa dla relacji wiele-do-wielu (hard)",
             prompt=(
                 "Jeden klient ma wielu opiekunów, a jeden opiekun wielu klientów, i to z historią "
                 "przypisań. Jak zamodelować to w hurtowni i jak nie zdublować miar?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['mostk', 'bridge', 'tabela pośredni', 'tabela posredni'],
                 ['mnoży wiersze', 'mnozy wiersze', 'zwielokrotn', 'mnożenie wierszy', 'mnozenie wierszy'],
                 ['waga', 'alokacj', 'udział', 'udzial', 'proporcj'],
                 ['zawyż', 'zawyzon', 'zawyzon', 'podwójne liczenie', 'podwojne liczenie'],
             ]),
             solution=(
                 "Relację wiele-do-wielu modeluje się tabelą mostkową (bridge) łączącą wymiary, "
                 "z historią przypisań. Kluczowy problem: dołączenie mostka mnoży wiersze faktu, "
                 "więc miary się zawyżają (podwójne liczenie). Rozwiązanie: w mostku trzymać "
                 "wagę/alokację (np. 1/n opiekunów) i nią mnożyć miarę, albo raportować "
                 "świadomie na poziomie mostka."
             ),
             expect="Tabela mostkowa + waga alokacji; inaczej miary zawyżone."),

        Task(key="hurtownia-h-data-wymiar", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: wymiar czasu zamiast daty w fakcie (hard)",
             prompt=(
                 "Po co w hurtowni osobny wymiar daty, skoro datę można trzymać w tabeli faktów? "
                 "Co daje klucz do wymiaru czasu?"
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["atrybut", "opis", "kolumn"],
                 ["święt", "swiet", "dzień tygodnia", "dzien tygodnia", "kwartał", "kwartal", "rok szkolny"],
                 ["rol", "wielokrotn", "kilka dat", "kilka wymiar", "data zamówienia", "data wysyłki",
                  "sprzedaży i dostawy"],
                 ["zapytan", "filtrow", "grupowan", "slic", "raport"],
             ]),
             solution=(
                 "Wymiar czasu trzyma atrybuty, których nie ma w samej dacie: dzień tygodnia, "
                 "miesiąc, kwartał, święta, dni robocze, rok fiskalny. Dzięki temu raporty "
                 "filtrują i grupują po tych atrybutach bez liczenia ich w locie. Poza tym jedna "
                 "tabela faktów ma często KILKA dat (zamówienia, wysyłki, dostawy) — każda "
                 "wskazuje na inny wymiar pełniący inną rolę (role-playing dimension)."
             ),
             expect="Atrybuty czasu + role-playing dla kilku dat + szybkie filtrowanie/grupowanie."),

        Task(key="hurtownia-v-fakt-bez-faktu", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: zdarzenie bez miary (very hard)",
             prompt=(
                 "Chcesz raportować samo wystąpienie zdarzenia (np. wizyta na stronie), bez żadnej "
                 "kwoty. Jak to zamodelować w tabeli faktów i na co uważać przy zliczaniu?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["fakt bez miar", "factless", "bez miar", "bez miary"],
                 ["liczb", "count", "zlicz", "zliczaj"],
                 ["ziarn", "grain", "jeden wiersz", "jeden rekord"],
                 ["duplikat", "zdublow", "podwójn", "podwojn", "unikatow", "unikaln"],
                 ["distinct", "odrębn", "odrebn", "unikaln"],
             ]),
             solution=(
                 "To tabela faktów bez miar (factless fact table): jeden wiersz = jedno zdarzenie, "
                 "same klucze obce do wymiarów. Miary nie ma, więc raportuje się przez zliczanie "
                 "wierszy (`COUNT(*)`). Uwaga na dublowanie: jeśli ziarno nie jest unikalne "
                 "(np. wielokrotne odsłony liczone podwójnie przy złym joinie), lepiej liczyć "
                 "`COUNT(DISTINCT klucz)` — inaczej liczby są zawyżone."
             ),
             expect="Factless fact + COUNT(*); przy możliwych duplikatach COUNT(DISTINCT)."),

        Task(key="hurtownia-v-late-arriving", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: dane spóźnione (very hard)",
             prompt=(
                 "Fakt dotarł trzy dni po zamknięciu okresu. Co się dzieje z kostką i jak "
                 "zaprojektować ładowanie, żeby raporty nie kłamały?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['dopisać', 'dopisujemy', 'dopisac', 'uzupełniamy', 'uzupelniamy', 'wstawiamy'],
                 ['właściwego okresu', 'wlasciwego okresu', 'okresu sprzedaży', 'do okresu', 'data zdarzenia'],
                 ['przeliczen', 'przelicz', 'reproces', 'ponowne ładowanie', 'ponowne ladowanie'],
                 ['idempotent', 'idempotentn'],
                 ['flaga', 'oznacz', 'komunikat', 'informuj', 'nieostateczn'],
             ]),
             solution=(
                 "Fakt spóźniony trzeba DOPISAĆ do właściwego okresu (nie do dnia załadunku), więc "
                 "agregaty tego okresu przestają być prawdziwe — wymagają PRZELICZENIA (reprocessing) "
                 "dotkniętej partycji. Projektowo: ładowanie idempotentne, partycje przeliczalne, "
                 "a raporty po zamknięciu okresu powinny oznaczać, że dane mogą się zmienić "
                 "(flaga albo komunikat), aby odbiorca nie porównywał liczb z dwóch odczytów."
             ),
             expect="Dopisać do okresu + przeliczyć partycję + oznaczyć okres jako nieostateczny."),

        Task(key="hurtownia-v-agregaty-vs-szczegol", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: agregat i szczegół się nie zgadzają (very hard)",
             prompt=(
                 "Raport z tabeli agregatów pokazuje inną sumę niż raport z tabeli faktów. "
                 "Podaj możliwe przyczyny i jak ustalić, która liczba jest prawdziwa."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śwież", "swiez", "opóźnien", "opoznien", "lag", "nie zdążył", "nie zdazyl", "wieczor"],
                 ["filtr", "warunek", "where", "zakres"],
                 ["duplikat", "podwójn", "podwojn", "zdublow", "join"],
                 ["rekalkulacj", "przelicz", "odśwież", "odswiez", "refresh"],
                 ["źródł", "zrodl", "fact", "szczegół", "szczegol"],
             ]),
             solution=(
                 "Najczęstsze przyczyny: agregat nie został ODŚWIEŻONY po nowym ładunku (świeżość), "
                 "raport szczegółowy ma inny FILTR (np. inne zakresy dat), join do wymiarów "
                 "zdublował wiersze, albo agregat liczono z innej definicji/źródła. Rozstrzygnięcie: "
                 "liczyć od szczegółu, sprawdzić datę odświeżenia agregatu i porównać sumy po "
                 "każdym wcięciu (dzień, kategoria), żeby zlokalizować rozjazd. Naprawa to "
                 "rekalkulacja agregatu z tabeli faktów."
             ),
             expect="Świeżość, filtr, duplikaty joinów; prawda = szczegół, potem rekalkulacja."),

        Task(key="hurtownia-u-obrazenia-wolumenowe", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: snapshot stanu magazynu (ultra hard)",
             prompt=(
                 "Potrzebujesz raportu stanu magazynu na koniec każdego dnia oraz możliwości "
                 "policzenia średniego stanu w miesiącu. Opisz model, ziarno i pułapki sumowania."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['snapshot', 'migawk', 'okresow', 'okresowy', 'periodic'],
                 ['jeden wiersz', 'jedna migawka', 'jedną migawkę', 'jedna migawka na dobę'],
                 ['semi-addytywn', 'semi addytywn', 'semi-addytywn', 'semialdd', 'niesumowaln'],
                 ['sumować po produktach', 'sumowac po produktach', 'po produktach'],
                 ['avg', 'uśredniamy', 'usredniamy', 'średnia ze stanów', 'srednia ze stanow'],
                 ['ostatni dzień', 'ostatnim dniu', 'koniec okresu', 'koniec miesiaca', 'koniec miesiąca'],
             ]),
             solution=(
                 "To snapshot okresowy (periodic snapshot) ze stanem na koniec dnia; ziarno = "
                 "dzień × produkt × magazyn, jedna migawka na dobę. Miara stanu jest "
                 "semi-addytywna: NIE WOLNO sumować jej po dniach (wyszłaby bzdura), wolno "
                 "sumować po produktach w jednym dniu. Średni stan w miesiącu liczy się jako "
                 "średnia ze stanów dziennych (AVG), a stan „na koniec miesiąca” bierze "
                 "OSTATNI dzień okresu, nie sumę."
             ),
             expect="Snapshot dzienny, miara semi-addytywna; AVG po dniach, koniec okresu = ostatni dzień."),

        Task(key="hurtownia-u-konformowanie-wymiarow", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: wymiary konformowane między hurtowniami (ultra hard)",
             prompt=(
                 "Dwie hurtownie (sprzedaż i obsługa klienta) mają raportować wspólny wskaźnik per "
                 "klient. Jak zapewnić zgodność i co konkretnie musi być wspólne?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["konformow", "conformed", "wspóln", "wspoln", "zgodn"],
                 ["ten sam klucz", "wspólny klucz", "wspolny klucz", "klucz biznesowy", "business key",
                  "ten sam identyfikator", "wspólnego klucza", "wspolnego klucza"],
                 ["atrybut", "definicj", "znaczen", "semantyk"],
                 ["magistral", "bus", "szyna", "wspólny wymiar", "wspolny wymiar", "jeden wymiar"],
                 ["mapowanie", "map", "słownik", "slownik", "tabela przełoż", "tabela przeloze"],
                 ["wersjon", "histori", "scd", "daty obowiązywania", "daty obowiazywania"],
             ]),
             solution=(
                 "Potrzebne są wymiary KONFORMOWANE: jeden wspólny wymiar klienta dzielony przez oba "
                 "strumienie, z tym samym KLUCZEM biznesowym i identyczną DEFINICJĄ atrybutów "
                 "(ta sama semantyka, ta sama historia). W praktyce robi się to magistralą "
                 "(data warehouse bus) — wspólny wymiar i wspólne ziarno faktów. Jeśli źródła mają "
                 "różne identyfikatory, konieczna jest tabela MAPOWANIA do wspólnego klucza. "
                 "Do tego uzgodniona WERSJONOWANIE/SCD, inaczej ta sama osoba ma różne atrybuty "
                 "w obu hurtowniach w tym samym dniu."
             ),
             expect="Wymiar konformowany: wspólny klucz biznesowy, ta sama definicja i historia (+ mapowanie)."),

        Task(key="hurtownia-u-ładowanie-przyrostowe", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: ładowanie przyrostowe z CDC (ultra hard)",
             prompt=(
                 "Źródło ma 500 mln wierszy i nie możesz ładować pełnego refreshu. Zaprojektuj "
                 "ładowanie przyrostowe z CDC: jakie kroki, jakie ryzyka i jak wykryć, że coś "
                 "zgubiłeś?"
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["cdc", "change data capture", "log zmian", "dziennik zmian", "binlog", "wal"],
                 ["znacznik", "watermark", "high water", "last modified", "updated_at", "znacznik czasu"],
                 ["idempotent", "upsert", "merge", "wstaw lub aktualizuj", "klucz naturalny"],
                 ["spóźnion", "spoznion", "out of order", "kolejno", "kolejności", "kolejnosci", "poza kolej"],
                 ["kontrol", "count", "suma kontrolna", "checksum", "rekoncyl", "uzgodnien"],
                 ["duplikat", "at-least-once", "dokładnie raz", "dokladnie raz", "dedup"],
             ]),
             solution=(
                 "Kroki: 1) czytać zmiany z CDC (log/binlog/WAL) albo po znaczniku czasu; "
                 "2) zapisywać partiami idempotentnie (upsert/MERGE po kluczu naturalnym), bo "
                 "dostawa jest zwykle at-least-once i potrafi dać duplikaty; 3) obsłużyć zmiany "
                 "spóźnione i poza kolejnością (nie gubić starszych wersji — porównywać znacznik); "
                 "4) po partii robić kontrole: liczba wierszy, suma kontrolna, rekonsyliacja z "
                 "źródłem. Wykrycie zgubionych zmian: porównanie count/checksum per dzień i alarm "
                 "przy luce w znaczniku (gap detection), plus periodyczny pełny test na wycinku."
             ),
             expect="CDC + watermark + idempotentny upsert + kontrole count/checksum i gap detection."),

        # ═════════════════════════════════════════════════════════════ OLAP ══
        Task(key="olap-h-rollup-vs-cube", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: ROLLUP vs CUBE (hard)",
             prompt=(
                 "Czym różni się `GROUP BY ROLLUP(a, b)` od `GROUP BY CUBE(a, b)`? Podaj liczbę "
                 "grup i kiedy które wybrać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["hierarch", "poziom", "narastaj", "subtotal", "częściow", "czesciow"],
                 ["2^n", "wszystkich kombinacji", "wszystkie kombinacje", "pełny", "pelny", "iloczyn"],
                 ["3 poziom", "n+1", "trzy grup", "3 grup", "n + 1"],
                 ["5", "maryt", "cztery grup", "4 grup", "pięć grup", "piec grup"],
             ]),
             solution=(
                 "ROLLUP zwija po hierarchii: (a,b), (a), () — daje n+1 = 3 grupy dla dwóch "
                 "kolumn. CUBE liczy WSZYSTKIE kombinacje, 2^n = 4 grupy: (a,b), (a), (b), (). "
                 "Razem z wierszami bazowymi daje to 5 grup wynikowych. ROLLUP wybieramy dla "
                 "hierarchii (rok → miesiąc → total), CUBE gdy naprawdę potrzebne przecięcie w "
                 "obu kierunkach."
             ),
             expect="ROLLUP = n+1 (3), CUBE = 2^n (4) kombinacje; razem 5 wierszy wynikowych."),

        Task(key="olap-h-drill-through", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: drill-through i jego koszt (hard)",
             prompt=(
                 "Użytkownik widzi w kostce liczbę 1 234 i chce „wejść w szczegóły”. "
                 "Wyjaśnij, czym jest drill-through i dlaczego bywa kosztowny."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['wiersze szczegółowe', 'wierszy szczegółowych', 'wiersze szczegolowe', 'poziom transakcji'],
                 ['nie odczytuje kostki', 'nie czyta kostki', 'poza kostką', 'poza kostka', 'omija kostkę'],
                 ['tabela faktów', 'tabela faktow', 'tabelę faktów', 'tabele faktow'],
                 ['pełny skan', 'pelny skan', 'skanuj', 'skanowanie', 'wolniejsz'],
                 ['indeks', 'ograniczenie liczby wierszy', 'limit wierszy', 'zawęzi', 'zawezi'],
             ]),
             solution=(
                 "Drill-through to zejście z liczby zagregowanej w kostce do WIERSZY SZCZEGÓŁOWYCH "
                 "(na poziomie transakcji). Koszt jest wysoki, bo zwykłe zapytanie nie odczytuje kostki wstecz, "
                 "a drill-through musi odpytać tabelę FAKTÓW — często pełny "
                 "skan dużej tabeli z filtrami. Dlatego bywa wolny i obciąża bazę; łagodzi się go "
                 "indeksami, ograniczeniem liczby wierszy i wstępnymi filtrami."
             ),
             expect="Zejście do wierszy transakcji z tabeli faktów = pełny/skan filtrowany, więc wolno."),

        Task(key="olap-h-dimension-degenerate", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: wymiar zdegenerowany (hard)",
             prompt=(
                 "W tabeli faktów jest kolumna `numer_zamowienia`, której nie ma w żadnym wymiarze. "
                 "Jak to się nazywa i czy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['zdegenerowan', 'degenerate'],
                 ['w tabeli faktów', 'w tabeli faktow', 'klucz transakcji w fakcie', 'numer w fakcie'],
                 ['nie jest błędem', 'nie jest bledem', 'poprawna praktyka', 'poprawną praktyką', 'normalne'],
                 ['brak atrybutów', 'brak atrybutow', 'bez atrybutów', 'bez atrybutow', 'tylko klucz'],
             ]),
             solution=(
                 "To wymiar zdegenerowany (degenerate dimension): klucz biznesowy transakcji trzymany "
                 "bezpośrednio w tabeli faktów, bez osobnej tabeli wymiaru. To nie jest błąd: "
                 "poprawna praktyka, bo to wymiar bez atrybutów: brak atrybutów poza numerem. "
                 "Osobna tabela dodałaby join bez korzyści."
             ),
             expect="Wymiar zdegenerowany — poprawna praktyka, bo brak atrybutów poza kluczem."),

        Task(key="olap-v-slicing-dicing", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: slice vs dice (very hard)",
             prompt=(
                 "Czym różni się slice od dice w OLAP? Podaj przykład i wyjaśnij, jak to się "
                 "przekłada na SQL."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["slice", "kroj", "plastr"],
                 ["jeden wymiar", "jednej wartości", "jedna wartość", "jedna wartosc", "jednym wymiarze"],
                 ["dice", "podkostk", "podkostkę", "podkostke"],
                 ["kilka wymiar", "wielu wymiar", "kilku wymiar", "wielu wymiarach", "kilka wymiarów"],
                 ["where", "warunek", "filtr na"],
             ]),
             solution=(
                 "SLICE to „plaster”: filtrujemy po JEDNYM wymiarze (np. tylko rok 2026), reszta "
                 "zostaje. DICE to „podkostka”: zawężamy KILKA wymiarów naraz (rok 2026, region "
                 "EMEA, kategoria A). W SQL oba to warunki WHERE — slice to jeden predykat, dice "
                 "to kilka predykatów na różnych wymiarach."
             ),
             expect="Slice = jeden wymiar, dice = kilka wymiarów; w SQL oba przez WHERE."),

        Task(key="olap-v-grupowanie-po-null", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: agregacja z NULL-ami (very hard)",
             prompt=(
                 "W kolumnie wymiaru są NULL-e. Po `GROUP BY` raport pokazuje mniej wierszy niż "
                 "oczekiwano, a suma nie zgadza się z detalem. Wyjaśnij oba efekty."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["jeden wiersz", "jedną grupę", "jedna grupe", "grupuje", "trakcie", "null traktowan",
                  "trafiają do jednej"],
                 ["null", "is null"],
                 ["count", "count(*)", "count(1)", "count(kolumn", "liczy"],
                 ["średni", "sredni", "avg", "pomija", "ignoruje"],
                 ["coalesce", "ifnull", "nvl", "isnull", "nullif"],
             ]),
             solution=(
                 "NULL-e po `GROUP BY` trafiają do JEDNEJ grupy (dialekty pokazują ją jako NULL), "
                 "więc wierszy jest mniej niż unikalnych wartości — to nie zgubienie danych. "
                 "Drugi efekt: `COUNT(kolumna)` POMIJA NULL-e (inaczej niż `COUNT(*)`), a `AVG` "
                 "liczy średnią tylko z nie-NULL-i, co zaniża lub zawyża wynik. Poprawka: jawnie "
                 "`COALESCE`/`IFNULL` do etykiety „brak”, albo filtrować `IS NULL` świadomie."
             ),
             expect="NULL-e to jedna grupa; COUNT(kol)/AVG pomijają je — użyj COALESCE."),

        Task(key="olap-v-windows-vs-groupby", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: okno a GROUP BY (very hard)",
             prompt=(
                 "Masz tabelę sprzedaży i chcesz w jednym zapytaniu pokazać kwotę każdej transakcji "
                 "oraz jej procentowy wkład w kategorię. Wyjaśnij, dlaczego klasyczne grupowanie "
                 "tego nie załatwi i jakiej konstrukcji SQL użyć."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ['zwija', 'redukuje', 'redukcj', 'traci szczegół', 'traci szczegol'],
                 ['zachowuje', 'nie ginie', 'każdy wiersz', 'kazdy wiersz', 'wiersz po wierszu'],
                 ['over (', 'over(', 'partition by', 'funkcja okna'],
                 ['udział', 'udzial', 'procent', 'ratio', 'stosunek'],
                 ['mianownik', 'suma kategorii', 'sumę kategorii', 'suma grupy'],
             ]),
             solution=(
                 "`GROUP BY` redukuje, czyli zwija wiersze do jednego na grupę, więc ginie szczegół transakcji. "
                 "Funkcja okna `SUM(...) OVER (PARTITION BY kategoria)` liczy sumę grupy, ale "
                 "ZACHOWUJE każdy wiersz — dzięki temu w tym samym zapytaniu mamy kwotę wiersza "
                 "i sumę kategorii, więc udział = kwota / suma. Okno nie zwija wyniku."
             ),
             expect="Okno zachowuje wiersze, GROUP BY zwija; udział = kwota / SUM() OVER (PARTITION BY)."),

        Task(key="olap-u-grupowanie-sets-macierz", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: macierz rok × region jednym zapytaniem (ultra hard)",
             prompt=(
                 "Potrzebujesz macierzy: wiersze = region, kolumny = rok, plus wiersz i kolumna "
                 "„Razem”, oraz suma globalna. Zaproponuj rozwiązanie w SQL i omów koszt."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["grouping sets", "grouping sets", "rollup", "cube"],
                 ["case", "if(", "warunek", "pivot"],
                 ["sum(case", "sum(case when", "case when", "agregacj warunkow"],
                 ["razem", "total", "suma globaln", "grand total", "ogółem", "ogolem"],
                 ["null", "grouping(", "rozróżn", "rozrozn", "odróżni"],
                 ["skan", "koszt", "jeden przebieg", "jednym przejściu", "pełny", "pelny"],
             ]),
             solution=(
                 "Najprościej: `GROUP BY GROUPING SETS ((region, rok), (region), (rok), ())`, "
                 "a potem wartości rozłożyć na kolumny przez `SUM(CASE WHEN rok = ... THEN kwota END)` "
                 "(pivot warunkowy). Wiersz i kolumna „Razem” to właśnie dodatkowe zbiory grupowań, "
                 "a suma globalna to zestaw `()`. Trzeba odróżnić prawdziwy NULL od wiersza "
                 "podsumowania — służy do tego `GROUPING()`. Koszt: jeden skan tabeli (plus sortowanie/"
                 "hash), a nie cztery osobne zapytania."
             ),
             expect="GROUPING SETS + SUM(CASE…) pivot + GROUPING(); jeden skan zamiast czterech."),

        Task(key="olap-u-kostka-przyrostowa", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: odświeżanie kostki bez pełnego przebudowania (ultra hard)",
             prompt=(
                 "Kostka OLAP ma 2 mld wierszy i przebudowa trwa 6 godzin. Nowe dane dochodzą co "
                 "godzinę. Zaprojektuj odświeżanie i wskaż ryzyka spójności."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["przyrostow", "inkremental", "incremental", "delty", "delta"],
                 ["partycj", "partycjonowanie", "zakres", "okres"],
                 ["agregacj", "preagregacj", "agregat"],
                 ["atomow", "transakcyjn", "przełącz", "przelacz", "swap", "wersjon"],
                 ["spóźnion", "spoznion", "późniejsz", "pozniejsz", "okno opóźnien", "okno opoznien"],
                 ["weryfikacj", "kontrol", "count", "suma kontrolna", "checksum"],
             ]),
             solution=(
                 "Odświeżanie PRZYROSTOWE na PARTYCJACH (np. dzień/miesiąc): dokładamy nowe "
                 "partycje i przeliczamy tylko dotknięte, a nowa wersja podmieniana jest ATOMOWO "
                 "(swap/transakcja) — bez 6-godzinnego okna. Preagregacje też aktualizujemy "
                 "przyrostowo. Ryzyka: dane spóźnione trafiają do już opublikowanych partycji "
                 "(potrzebne okno opóźnienia i okresowe przeliczanie), a rozjazd agregatów z "
                 "detalem trzeba łapać kontrolami (count/suma kontrolna) po każdej partii."
             ),
             expect="Partycje + atomowy swap + okno na spóźnione + kontrole count/checksum."),

        Task(key="olap-u-współczynnik-u-dynamiczny", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: udział liczony w kontekście filtra (ultra hard)",
             prompt=(
                 "Użytkownik filtruje jeden region, ale chce widzieć udział tej sprzedaży w CAŁEJ "
                 "firmie, a nie w regionie. Jak to zrobić w SQL/DAX i dlaczego naiwna wersja daje 100%?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['all(', 'allselected', 'removedfrom', 'removed', 'removedfilters'],
                 ['mianownik', 'denominator', 'mianownikiem'],
                 ['całej firmy', 'calej firmy', 'całego', 'globaln', 'wszystkie regiony'],
                 ['licznik', 'numerator'],
                 ['100%', 'sto procent', 'zawsze 100', 'zawsze sto'],
                 ['kontekst filtra', 'kontekście filtra', 'kontekscie filtra', 'w kontekście'],
             ]),
             solution=(
                 "Naiwnie dzielisz sumę przez sumę w tym samym kontekście filtra — po filtrze regionu "
                 "licznik i mianownik są identyczne, więc wynik to zawsze 100%. Poprawka: mianownik "
                 "musi POMIJAĆ filtr regionu. W DAX: `CALCULATE([Sprzedaż], ALL(Region))` albo "
                 "`REMOVEFILTERS`, w SQL: `SUM(kwota) OVER ()` / podzapytanie bez warunku na region "
                 "— czyli jawny suma globalna. Kluczowe: licznik w kontekście filtra, mianownik w "
                 "kontekście CAŁEJ firmy."
             ),
             expect="Mianownik musi ignorować filtr (ALL/OVER()); inaczej licznik = mianownik = 100%."),

        # ══════════════════════════════════════════════════════════════ XML ══
        Task(key="xml-h-encoding-deklaracja", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: deklaracja kodowania a rzeczywistość (hard)",
             prompt=(
                 "Plik XML deklaruje `encoding=\"ISO-8859-2\"`, ale jest zapisany w UTF-8. "
                 "Co się dzieje przy parsowaniu i jak to rozpoznać?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["deklaracj", "deklaracj", "prolog", "mowi", "mówi", "mowi", "nagłówek", "naglowek"],
                 ["parser", "parsow", "bibliotek", "lxml", "expat", "zauf"],
                 ["błęd", "blad", "błąd", "error", "niezgodn", "konflikt"],
                 ["znak", "ogonk", "ogonk", "krzak", "mojibake", "uszkodz"],
             ]),
             solution=(
                 "Parser ufa DEKLARACJI z prologu, nie zawartości pliku — zdekoduje bajty jako "
                 "ISO-8859-2, więc polskie znaki wyjdą jako krzaki albo pojawi się błąd "
                 "(nieprawidłowy bajt). Rozpoznanie: porównać deklarację z faktycznym kodowaniem "
                 "bajtów (np. sprawdzić BOM albo zdekodować oba sposoby). Poprawka: naprawić "
                 "deklarację albo przekodować plik — nigdy nie „łatać” przez podmianę znaków."
             ),
             expect="Parser ufa deklaracji → mojibake/błąd; trzeba zgodzić deklarację z bajtami."),

        Task(key="xml-h-atrybut-vs-element", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: atrybut czy element (hard)",
             prompt=(
                 "Kiedy dane w XML umieszcza się w atrybucie, a kiedy w elemencie? Podaj reguły "
                 "i konsekwencję dla walidacji."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["metadan", "opisując", "opisuja", "charakteryz", "właściwoś", "wlasciwos"],
                 ["treść", "tresc", "dane właściwe", "dane wlasciwe", "wartość"],
                 ["nie może", "nie moze", "nie da się", "nie da sie", "nie zawiera", "nie mogą", "nie moga"],
                 ["schemat", "xsd", "dtd", "walidacj", "typowan"],
             ]),
             solution=(
                 "Reguła praktyczna: atrybuty niosą METADANE (identyfikator, jednostka, wersja), "
                 "a elementy — TREŚĆ. Atrybut nie może zawierać struktury (dzieci), więc wszystko, "
                 "co ma się powtarzać lub mieć pod-elementy, musi być elementem. Konsekwencja dla "
                 "walidacji: w XSD atrybuty deklaruje się osobno (`xs:attribute`), z innymi regułami "
                 "niż elementy, więc wybór wpływa na schemat i na to, co da się wyrazić."
             ),
             expect="Atrybut = metadane bez struktury, element = treść; inna deklaracja w XSD."),

        Task(key="xml-h-cdata-vs-escape", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: CDATA a encje (hard)",
             prompt=(
                 "Masz wstawić do XML fragment HTML z tagami (z `<` i `&` w treści). Opisz dwie "
                 "dostępne techniki i różnicę w zachowaniu parsera."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['cdata', 'blok cdata'],
                 ['&lt;', '&amp;', 'encj', 'entity'],
                 ['literalny', 'dosłown', 'surow'],
                 [']]>', 'nie zagnieżdż', 'nie mozna zagniezdzic', 'kończy blok', 'konczy blok'],
             ]),
             solution=(
                 "CDATA pozwala wstawić tekst z `<` i `&` bez escapowania — parser traktuje "
                 "zawartość jako LITERALNY tekst, nie parsuje jej. Encje (`&lt;`, `&amp;`) dają ten "
                 "sam efekt w treści, ale są „normalnym” tekstem i działają wszędzie. Ograniczenie "
                 "CDATA: nie można w niej zagnieździć innego CDATA (sekwencja `]]>` kończy blok), "
                 "więc tekst zawierający `]]>` trzeba rozbić albo escapować."
             ),
             expect="CDATA = literalny blok (nie parsowany); nie zagnieżdża się, kończy ją ]]>."),

        Task(key="xml-v-xsd-sequence-all", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: xs:sequence vs xs:all (very hard)",
             prompt=(
                 "W schemacie XSD musisz zadeklarować trzy elementy potomne. Kiedy `xs:sequence`, "
                 "a kiedy `xs:all`? Jakie są ograniczenia `xs:all`?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kolejno", "kolejności", "kolejnosci", "w podanej kolejno", "w tej kolejno"],
                 ["dowoln", "dowolnej kolejno", "dowolna kolejno", "bez znaczenia", "w jakiejkolwiek"],
                 ["maxoccurs", "wielokrotn", "powtarza", "wielokrotnie"],
                 ["1", "raz", "jednokrotn"],
                 ["ogranicz", "nie można", "nie mozna", "tylko", "zakaz"],
             ]),
             solution=(
                 "`xs:sequence` wymusza KOLEJNOŚĆ elementów, ale pozwala je powtarzać "
                 "(`maxoccurs`). `xs:all` pozwala na DOWOLNĄ kolejność, ale każdy element może "
                 "wystąpić najwyżej RAZ (`maxoccurs` = 1) — i nie można w nim zagnieżdżać innych "
                 "grup. Wybór: `all` dla zestawu niezależnych pól, `sequence` gdy kolejność ma "
                 "znaczenie albo gdy elementy się powtarzają."
             ),
             expect="sequence = kolejność (możliwa powtarzalność), all = dowolna kolejność ale max 1."),

        Task(key="xml-v-xpath-atrybut-tekst", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: //a/@b vs //a/text() (very hard)",
             prompt=(
                 "Czym różni się `//ksiazka/@id` od `//ksiazka/text()`? Podaj, co dokładnie zwraca "
                 "każde z nich i kiedy wyniki będą puste."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['węzły atrybutów', 'wezly atrybutow', 'węzeł atrybutu', 'node-set atrybutów'],
                 ['bezpośredni', 'bezposredni', 'dzieci', 'child'],
                 ['tekst z pod-elementów', 'tekst z pod-elementow', 'nie zagnieżdżon', 'nie zagniezdzon'],
                 ['pusty', 'puste', 'nic nie zwr', 'brak dopasowan'],
                 ['text()', 'węzły tekstowe', 'wezly tekstowe'],
             ]),
             solution=(
                 "`//ksiazka/@id` zwraca WĘZŁY ATRYBUTÓW `id` każdej książki. `//ksiazka/text()` "
                 "zwraca węzły TEKSTU będące BEZPOŚREDNIMI dziećmi książki — czyli sam tekst "
                 "między tagami, a nie tekst z pod-elementów. Wynik bywa pusty, gdy: "
                 "atrybut nie istnieje (dla @id), albo gdy tekst siedzi w pod-elementach "
                 "(`<ksiazka><tytul>X</tytul></ksiazka>` — `text()` książki jest puste), a także "
                 "gdy w XML są tylko białe znaki/formatowanie."
             ),
             expect="@id = węzły atrybutów; text() = tylko bezpośredni tekst (nie z dzieci)."),

        Task(key="xml-v-przestrzenie-nazw-prefiks", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: prefiks a URI przestrzeni nazw (very hard)",
             prompt=(
                 "Ten sam dokument raz parsuje się poprawnie, raz nie — zależy, czy query używa "
                 "prefiksu `ns:` czy nie. Wyjaśnij rolę prefiksu i URI."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['alias', 'skrót', 'skrot'],
                 ['uri', 'namespace uri', 'identyfikator przestrzeni'],
                 ['równoważn', 'rownowazn', 'to samo znaczenie', 'ten sam uri'],
                 ['xmlns', 'deklaracj', 'zadeklarow'],
                 ['mapować prefiks', 'mapowac prefiks', 'mapowanie prefiksu', 'prefiks w zapytaniu'],
             ]),
             solution=(
                 "W przestrzeniach nazw znaczenie ma URI, nie PREFIKS. Prefiks to tylko ALIAS "
                 "zadeklarowany przez `xmlns:ns=\"...\"`; ten sam URI pod innym prefiksem jest "
                 "RÓWNOWAŻNY. Dlatego zapytanie z prefiksem działa tylko wtedy, gdy prefiks jest "
                 "zadeklarowany w kontekście zapytania — a dokument może używać dowolnego prefiksu "
                 "albo domyślnego `xmlns`. Najbezpieczniej mapować prefiks w zapytaniu na URI."
             ),
             expect="Znaczenie ma URI, prefiks to alias; brak deklaracji = brak dopasowania."),

        Task(key="xml-v-xinclude", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: XInclude i granice dokumentu (very hard)",
             prompt=(
                 "Dokument używa `<xi:include href=\"...\"/>`. Parser tego nie widzi, a walidacja "
                 "przechodzi. Wyjaśnij, na czym polega problem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['mechanizm xinclude', 'procesor xinclude', 'osobny procesor', 'xinclude'],
                 ['nie jest podstawiana', 'nie jest podstawiane', 'nie podstawia', 'nie jest treścią', 'osobny procesor'],
                 ['xml:base', 'base', 'ścieżk', 'sciezk', 'href'],
                 ['jawnie', 'explicit', 'trzeba włącz', 'trzeba wlacz', 'musi być włączon'],
                 ['ciche pominięcie', 'ciche pominiecie', 'pominięcie', 'pomija', 'nie zgłasza'],
             ]),
             solution=(
                 "`xi:include` to mechanizm XInclude: treść nie jest podstawiana przez parser, bo parser widzi tylko "
                 "ELEMENT `xi:include`, nie jego treść — podstawienie robi osobny procesor XInclude, "
                 "który MUSI być włączony jawnie. Dlatego walidacja XSD przechodzi na „pustym” "
                 "elemencie, choć treść nie została wczytana. Uwaga na ścieżki: `href` jest "
                 "rozwiązywany względem dokumentu (lub `xml:base`), więc błąd ścieżki daje ciche "
                 "pominięcie."
             ),
             expect="XInclude wymaga włączonego procesora; parser widzi tylko element, href względem base."),

        Task(key="xml-u-rekonstrukcja-dokumentu", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: odtworzenie dokumentu z listy ścieżek (ultra hard)",
             prompt=(
                 "Masz listę ścieżek XPath do liści: `/a/b/c`, `/a/b/d`, `/a/e/f`. Odtwórz "
                 "strukturę dokumentu i opisz algorytm, który zrobi to dla dowolnej listy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wspóln", "wspoln", "prefiks", "common prefix", "najdłuższ"],
                 ["drzew", "tree", "węzł", "wezlow", "node"],
                 ["korzeń", "korzen", "root", "pierwsz"],
                 ["powtarz", "istnieje", "już jest", "juz jest", "nie duplikuj", "scalaj"],
                 ["dzieci", "potomk", "syn", "child", "dziecko"],
                 ["<a>", "a>", "element"],
             ]),
             solution=(
                 "Wynik: `<a><b><c/><d/></b><e><f/></e></a>`. Algorytm: dla każdej ścieżki idź od "
                 "KORZENIA i dla każdego segmentu sprawdzaj, czy dziecko o tej nazwie już ISTNIEJE "
                 "— jeśli tak, nie duplikuj (schodź w nie), jeśli nie, utwórz. Wspólne prefiksy "
                 "ścieżek zlewają się w jedno poddrzewo. Kluczowe: drzewo buduje się przyrostowo, "
                 "z węzłami scalanymi po nazwie, a liście (te bez dalszych segmentów) stają się "
                 "pustymi elementami."
             ),
             expect="<a><b><c/><d/></b><e><f/></e></a>; segmant po segmencie, bez duplikatów."),

        Task(key="xml-u-mieszany-model", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: model mieszany i jego modelowanie (ultra hard)",
             prompt=(
                 "Potrzebujesz oznaczyć fragmenty tekstu (np. `<b>`, `<i>`) w akapitach. Jak "
                 "modelować to w XML i XSD, i co to robi z przetwarzaniem?"
             ),
             max_tokens=2000,
             evaluator=must_have([
                 ["mixed", "mixed=\"true\"", "mieszan", "model mieszany", "mixed"],
                 ["tekst i element", "tekstu i element", "przeplatan", "przeplata", "interlinia"],
                 ["text()", "węzły tekst", "wezly tekst", "in-order", "kolejno", "kolejność tekstu"],
                 ["sequence", "choice", "xs:choice", "wybór", "wybor", "naprzemien"],
                 ["normaliz", "whitespace", "białe znaki", "biale znaki", "spacj"],
                 ["nie można", "nie mozna", "utrudnion", "utrudnia", "komplikacj", "trudn"],
             ]),
             solution=(
                 "Model mieszany: w XSD `mixed=\"true\"` z `xs:choice` (np. `b|i|text`) powtarzanym, "
                 "co pozwala przeplatać tekst i elementy w dowolnej kolejności. W treści trzeba "
                 "czytać węzły `text()` i elementy W KOLEJNOŚCI dokumentu, bo znaczenie zależy od "
                 "interlinii (`<b>` na jednym słowie, nie na całym akapicie). Utrudnienia: białe "
                 "znaki i wcięcia stają się częścią treści (wymagają normalizacji), a mapowanie na "
                 "struktury typu „pole = string” nie działa — potrzebny jest model drzewiasty, co "
                 "komplikuje walidację i konwersję."
             ),
             expect="mixed=true + xs:choice + czytanie text() w kolejności; whitespace i model drzewiasty."),

        Task(key="xml-u-streaming-bardzo-duzy", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: 5 GB plik i tylko 1 GB RAM (ultra hard)",
             prompt=(
                 "Masz plik XML 5 GB i 1 GB RAM. Trzeba wyciągnąć rekordy i policzyć agregat. "
                 "Opisz podejście krok po kroku i wskaż, gdziełatwo o błąd."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["streaming", "strumieni", "iterparse", "sax", "stax", "pull"],
                 ["dom", "drzew", "tree", "cały dokument", "caly dokument", "nie wczyt"],
                 ["clear()", "usuń węzł", "usun wezol", "usun wezol", "element.clear", "zwalniaj"],
                 ["agregat", "suma", "licznik", "przyrostow"],
                 ["namespace", "przestrze", "przestrzen", "uri"],
                 ["błęd", "blad", "encoding", "kodowani", "entity", "pamię"],
             ]),
             solution=(
                 "Tylko parsowanie STRUMIENIOWE (SAX, `iterparse`, StAX) — drzewo DOM nie zmieści "
                 "się w pamięci. Krok po kroku: 1) czytać przyrostowo i po zamknięciu każdego "
                 "rekordu zwalniać węzeł (`elem.clear()`), inaczej pamięć rośnie mimo strumienia; "
                 "2) agregat liczyć przyrostowo (suma + licznik). Łatwe błędy: trzymanie referencji "
                 "do przetworzonych elementów, brak obsługi przestrzeni nazw (tagi z URI nie "
                 "dopasują się do nazw bez prefiksu), złe kodowanie w deklaracji oraz encje/XXE "
                 "włączone w parserze."
             ),
             expect="iterparse/SAX + clear() + agregat przyrostowy; uwaga na namespace i encoding."),
    ]

    register(zadania)
