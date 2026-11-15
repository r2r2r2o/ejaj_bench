# -*- coding: utf-8 -*-
"""Dane etapu 35."""

V1 = [
    (
        'wiedza-v-powietrze-litr',
        'wiedza',
        'Wiedza: ile waży litr powietrza (V)',
        ('Ile w przybliżeniu waży litr powietrza w warunkach pokojowych? Podaj wynik i uzasadnij rząd '
 'wielkości.'),
        [['1,2', '1.2', '1,3', '1.3'],
 ['gęstość', 'gestosc', 'kg/m3', 'kg/m³', 'kilogram na metr'],
 ['litr to', 'decymetr sześcienny', 'dm3', 'dm³', 'tysiąc'],
 ['wod', '1000 razy', 'tysiąc razy', 'razy cięższ']],
        ('Litr powietrza waży około 1,2 grama. Powietrze ma GĘSTOŚĆ około 1,2 kg/m³ w warunkach '
 'pokojowych, a litr to decymetr sześcienny, czyli tysięczna część metra sześciennego: 1,2 kg / '
 '1000 = 1,2 g. Dla porównania litr wody waży kilogram, więc powietrze jest około 1000 razy '
 'lżejsze od wody — stąd błąd intuicji, że litr powietrza „coś waży”.'),
    ),
    (
        'rozum-v-wytarta-liczba',
        'rozumowanie',
        'Rozumowanie: wytarta liczba z tablicy (V)',
        ('Na tablicy wypisano liczby od 1 do 100, po czym jedną liczbę wytarto. Suma pozostałych wynosi '
 '5047. Którą liczbę wytarto i jak to policzyć?'),
        [['5050'],
 ['5050 - 5047', '5050 − 5047', 'wynosi 3', 'daje 3', 'równe 3', 'rowne 3'],
 ['odejm', 'różnic', 'roznica', 'różnica'],
 ['trzy', 'liczba 3', 'była to 3', 'byla to 3']],
        ('Suma liczb od 1 do 100 to 5050 — ze wzoru n(n+1)/2 dla n = 100. Skoro po wytarciu zostało 5047, '
 'to brakująca liczba wynosi 5050 - 5047 = 3. Metoda działa, bo suma całości jest znana z góry: '
 'wystarczy ODEJMOWAĆ sumę reszty od sumy pełnej, a nie zgadywać. Odpowiedź: wytarto liczbę trzy. '
 'Uwaga na wariant trudniejszy: gdyby suma reszty była większa od 5050, założenie byłoby sprzeczne '
 'i trzeba by sprawdzić, czy na tablicy na pewno były liczby 1–100.'),
    ),
    (
        'instr-v-trzy-powody-bez-cyfr',
        'instrukcje',
        'Instrukcje: powody bez ani jednej cyfry (V)',
        ('Podaj trzy powody, dla których warto pisać testy automatyczne. Każdą liczbę zapisz słowami, nie '
 'cyframi, i nie używaj wypunktowania ani myślników na początku wiersza.'),
        [['regresj'],
 ['refaktor', 'refaktoryzac', 'zmian'],
 ['dokumentacj', 'opisuje', 'żywą dokumentacją', 'zywa dokumentacja'],
 ['odwag', 'odwaga do refaktoryzacji', 'daja odwage', 'dają odwagę']],
        ('Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, '
 'bo psucie zostaje natychmiast wykryte. Dają ODWAGĘ do REFAKTORYZACJI, bo istniejąca siatka '
 'testów zamienia „nie wiem, czy coś zepsułem” na konkretny wynik. Pełnią też rolę DOKUMENTACJI: '
 'pokazują, jak system ma się zachowywać w przypadkach brzegowych, których nikt nie opisał w '
 'specyfikacji. Wszystkie liczby w tej odpowiedzi są zapisane słowami, tak jak wymagało polecenie.'),
    ),
    (
        'kod-v-strefy-czasowe-dst',
        'kod',
        'Kod: czas letni gubi godzinę (V)',
        ('Aplikacja liczy termin ważności jako „data utworzenia + 30 dni” w czasie lokalnym. Dwa razy w '
 'roku terminy przesuwają się o godzinę, a raz zdarza się termin o dzień wcześniej. Co jest '
 'przyczyną i jak liczyć poprawnie?'),
        [['czas letni', 'czasu letniego', 'dst', 'przejście na czas', 'przejscie na czas'],
 ['utc', 'unix', 'epoch', 'znacznik czasu'],
 ['stref', 'strefa', 'timezone', 'strefie'],
 ['dzień', 'dzien', 'doba', 'dobę', 'dobe', '24 godzin']],
        ('Przyczyna: liczenie w CZASIE LOKALNYM. Do daty dodaje się 30 dni kalendarzowych, ale konwersja '
 'na lokalny czas natrafia na zmianę CZASU LETNIEGO — w nocy zegar przeskakuje o godzinę, więc ten '
 'sam termin wypada inaczej. Rozwiązanie: trzymać znaczniki w UTC (albo jako unix/epoch), dodawać '
 'całe DOBY do wartości UTC, a na czas lokalny przeliczać dopiero przy wyświetlaniu, z jawną '
 'STREFĄ. Wtedy 30 dni to zawsze 30 × 24 godzin i data nie przesuwa się o dzień. Druga zasada: '
 'strefę trzeba podać jawnie (np. Europe/Warsaw), a nie polegać na strefie serwera, bo serwer w '
 'innym regionie da inny wynik.'),
    ),
    (
        'debug-v-cache-przy-obciazeniu',
        'debug',
        'Debug: błąd widoczny tylko pod obciążeniem (V)',
        ('Funkcja zwraca poprawne wyniki przy jednym użytkowniku, a przy stu zwraca czasem dane innego '
 'użytkownika. Testy jednostkowe przechodzą. Co jest najbardziej prawdopodobną przyczyną i jak ją '
 'potwierdzić?'),
        [['współdziel', 'wspoldziel', 'global', 'statyczn', 'wspóln', 'wspoln'],
 ['wątk', 'watk', 'równoleg', 'rownoleg', 'kontekst'],
 ['klucz', 'parametr', 'zależn', 'zalezn', 'argument'],
 ['obciążeni', 'obciazeni', 'równoległ', 'rownolegl', 'test obciążeniowy']],
        ('Najbardziej prawdopodobna przyczyna to WSPÓŁDZIELONY stan: bufor, CACHE albo pole STATYCZNE '
 'trzymane poza żądaniem. Przy jednym użytkowniku nadpisanie jest niewidoczne, przy wielu WĄTKI '
 'piszą do tego samego miejsca i jeden odczytuje dane drugiego. Testy jednostkowe przechodzą, bo '
 'wywołują funkcję szeregowo i w jednym kontekście. Potwierdzenie: uruchomić funkcję RÓWNOLEGLE z '
 'różnymi parametrami (np. identyfikatorem użytkownika) i sprawdzić, czy wynik zależy od KLUCZA, '
 'czy od tego, kto wywołał ostatni — wtedy widać przeciek. Naprawa: stan trzymany per żądanie, a '
 'klucz cache musi zawierać wszystkie parametry, od których zależy wynik.'),
        'Klucz cache bez parametru żądania (np. bez identyfikatora użytkownika).',
    ),
    (
        'dane-v-procenty-nie-suma',
        'dane',
        'Dane: procenty, które nie sumują się do stu (V)',
        ('Raport pokazuje udziały czterech kanałów sprzedaży, a po zaokrągleniu do liczb całkowitych suma '
 'wychodzi 99% albo 101%. Czy to błąd raportu, i jak to poprawnie rozwiązać?'),
        [['zaokrągl', 'zaokragl', 'round', 'zaokrąglenie', 'zaokraglenie'],
 ['nie jest błęd', 'nie jest bled', 'nie błąd', 'nie blad', 'poprawne', 'oczekiwan'],
 ['największ', 'reszt', 'korekt', 'dolibr', 'resztę', 'reszte'],
 ['100', 'stu procent', 'do stu', 'setk']],
        ('To NIE JEST BŁĄD raportu, tylko skutek ZAOKRĄGLANIA: każde z czterech udziałów zaokrągla się '
 'niezależnie, a suma zaokrągleń nie musi równać się 100. Poprawne rozwiązanie to korekta resztą '
 "(metoda największych reszt, Hare'a-Niemeyera): zaokrąglij w dół, policz, ile  brakuje do 100, i "
 'rozdziel brakujące jednostki tym kanałom, którym zaokrąglenie zabrało NAJWIĘKSZĄ resztę. Wtedy '
 'suma wynosi dokładnie sto procent, a żaden udział nie różni się od prawdziwego o więcej niż '
 'jednostkę. Warto też oznaczyć w raporcie, że wartości są zaokrąglone, i nie liczyć procentów z '
 'już zaokrąglonych liczb, bo błąd się kumuluje.'),
    ),
    (
        'prog-v-kolejnosc-blokad',
        'programowanie',
        'Programowanie: dwie blokady brane w różnej kolejności (V)',
        ('Dwie funkcje biorą dwie te same blokady, ale w odwrotnej kolejności. System działa tygodniami, '
 'potem zawiesza się na zawsze. Dlaczego błąd jest tak rzadki i jak go wyeliminować?'),
        [['zakleszcz', 'deadlock', 'wzajemn', 'zawieszen'],
 ['zajmowania blokad', 'zajmowanie blokad', 'w tej samej'],
 ['krytyczne okno', 'okno', 'wyścig', 'wyscig', 'timing', 'zbieg'],
 ['globaln', 'jeden poziom', 'hierarchi', 'wspóln', 'wspoln', 'poziom blokad']],
        ('To ZAKLESZCZENIE (deadlock): pierwszy wątek trzyma blokadę A i czeka na B, a drugi trzyma B i '
 'czeka na A — żaden nie może ruszyć. Błąd jest RZADKI, bo wymaga, by oba wątki weszły w krytyczne '
 'OKNO niemal jednocześnie; przy małym obciążeniu wywołania są rozsunięte w czasie i kolizja nie '
 'zachodzi. Rozwiązanie: narzucić GLOBALNY PORZĄDEK zajmowania blokad — każdy wątek bierze je w '
 'tej samej, ustalonej KOLEJNOŚCI (np. według identyfikatora). Wtedy cykl oczekiwania nie może '
 'powstać. Alternatywy: jedna blokada na cały wspólny zasób, blokady z limitem czasu i wycofaniem, '
 'albo struktura bez blokad (kolejka komunikatów).'),
    ),
    (
        'cs-v-ienumerable-odroczone',
        'csharp',
        'C#: zapytanie wykonuje się przy wyliczaniu, nie przy tworzeniu (V)',
        ('Zmienna z wynikiem zapytania jest tworzona raz, a wyliczana wielokrotnie w pętli. Liczba zapytań '
 'do bazy rośnie nieoczekiwanie, a raz wynik jest inny niż poprzednio. Co się dzieje?'),
        [['odrocz', 'deferred', 'leniw', 'lazy', 'przy wyliczaniu'],
 ['ienumerable', 'ienumerator', 'yield'],
 ['tolist', 'toarray', 'materializ', 'zbuforow', 'wykonanie od razu'],
 ['kilka razy', 'wielokrotn', 'każdym', 'kazdym', 'raz na iteracj']],
        ('Interfejs IEnumerable opisuje ZAPYTANIE, nie dane — wykonanie jest ODROCZONE do momentu '
 'wyliczania (foreach, Count, ToList). Dlatego ta sama zmienna wyliczona KILKA RAZY uruchamia '
 'zapytanie ponownie: stąd wiele rund do bazy, a jeśli dane zmieniły się między iteracjami, wynik '
 'jest inny. Naprawa: MATERIALIZACJA raz przez ToList albo ToArray, gdy wynik ma być użyty '
 'wielokrotnie — wtedy dane są zbuforowane i zapytanie idzie raz. Odwrotna pułapka: ToList '
 'wywołane wewnątrz pętli NIE pomaga, jeśli samo jest w środku iteracji — trzeba je wynieść przed '
 'pętlę. Uwaga też na wyliczanie po zamknięciu połączenia: odroczone zapytanie wykona się dopiero '
 'przy foreach i wtedy może już nie mieć kontekstu.'),
    ),
    (
        'en-v-much-many',
        'angielski',
        'English: much, many, a few, a little (V)',
        ('Fill the gaps: I have ___ time and ___ friends, so I only made ___ calls but spent ___ money. '
 'Explain the rule you used.'),
        [['little'], ['few'], ['a few'], ['a little', 'little money']],
        ('I have LITTLE time and FEW friends, so I only made A FEW calls but spent A LITTLE money. Reguła: '
 'rzeczowniki NIEPOLICZALNE (time, money, water) łączą się z little / a little, a POLICZALNE w '
 'liczbie mnogiej (friends, calls) z few / a few. Różnica między „little/few” a „a little/a few” '
 'jest znaczeniowa, nie gramatyczna: bez rodzajnika to „prawie nic” (zabarwienie negatywne), z '
 'rodzajnikiem „trochę, ale wystarczająco”. Dlatego LITTLE time i FEW friends brzmi '
 'pesymistycznie, a A FEW calls i A LITTLE money to już konkret: kilka telefonów i trochę '
 'pieniędzy. Much i many w zdaniach twierdzących brzmią sztucznie — lepiej a lot of.'),
    ),
    (
        'ts-v-never-wyczerpanie',
        'typescript',
        'TypeScript: never i wyczerpujące sprawdzenie (V)',
        ('Funkcja ma obsłużyć trzy warianty unii, a po dodaniu czwartego wariantu kompilator milczy i '
 'program wpada w gałąź domyślną. Jak wymusić błąd kompilacji przy nieobsłużonym wariancie?'),
        [['never'],
 ['wyczerp', 'exhaustive', 'wszystkie przypadki', 'wszystkie warianty'],
 ['przypisz', 'przypisanie', 'koniec switch'],
 ['zawęża się', 'zawężanie', 'zawęż', 'trybie strict']],
        ('Wzorzec: w gałęzi default (albo na końcu łańcucha if) przypisz wartość do zmiennej typu NEVER. '
 'Dopóki wszystkie WARIANTY unii są obsłużone, typ zawęża się do never i przypisanie jest '
 'poprawne; po dodaniu nowego wariantu typem staje się ten wariant, a przypisanie do never daje '
 'BŁĄD KOMPILACJI. To WYCZERPUJĄCE (exhaustive) sprawdzenie wymuszone przez KOMPILATOR, a nie '
 'przez konwencję czy test. Wymaga włączonego trybu strict (dokładnie strictNullChecks), bo bez '
 'niego zawężanie typów jest zbyt luźne. Ten sam trik działa z `switch` po typie znacznikowym '
 '(discriminated union).'),
    ),
    (
        'aws-v-sqs-widocznosc',
        'aws',
        'AWS: komunikat wraca mimo przetworzenia (V)',
        ('Kolejka SQS, konsument przetwarza komunikat dziesięć sekund, a zadanie trwa trzydzieści. '
 'Komunikat wraca i zostaje przetworzony dwa razy. Co odpowiada za powrót i jak to naprawić?'),
        [['visibility', 'widocznoś', 'widocznos', 'niewidoczny'],
 ['timeout', 'limit czasu', 'przekroczen', 'dłuższy niż', 'dluzszy niz'],
 ['heartbeat', 'keepalive', 'przedłuż', 'przedluz', 'odśwież', 'odswiez'],
 ['idempotent', 'dwa razy', 'powtórz', 'powtorz', 'duplikat']],
        ('Za powrót odpowiada VISIBILITY TIMEOUT: po odebraniu komunikat staje się NIEWIDOCZNY tylko na '
 'zadany czas (domyślnie 30 s), a jeśli konsument nie usunie go wcześniej, SQS uzna, że '
 'przetwarzanie się nie udało, i udostępni komunikat ponownie. Skoro zadanie trwa dłużej niż TEN '
 'LIMIT, komunikat wraca w trakcie pracy. Naprawa: wydłużyć timeout powyżej najdłuższego '
 'przetwarzania albo, przy nieprzewidywalnym czasie, PRZEDŁUŻAĆ go w trakcie pracy (heartbeat, '
 'ChangeMessageVisibility). Niezależnie od tego konsument musi być IDEMPOTENTNY, bo SQS gwarantuje '
 'co najmniej jedno dostarczenie — duplikat jest normalnym zdarzeniem, a nie awarią. Dodatkowo: '
 'martwa litera (DLQ) na komunikaty, które padają wielokrotnie.'),
    ),
    (
        'terraform-v-depends-on',
        'terraform',
        'Terraform: zależność, której nie widać (V)',
        ('Zasób korzysta z identyfikatora utworzonego przez inny zasób, ale odwołanie jest schowane w '
 'szablonie tekstowym. Raz działa, raz nie. Jak wymusić kolejność i czym to się różni?'),
        [['depends_on'],
 ['niejawn', 'implicit', 'wynika z grafu', 'graf zależności'],
 ['jawn', 'explicit', 'wymusz'],
 ['poczekaj na ten zasób', 'deklaracja', 'bez przekazywania wartości']],
        ('Terraform buduje GRAF zależności z jawnych ODNIESIEŃ w konfiguracji — jeśli atrybut zasobu jest '
 'użyty bezpośrednio, zależność jest NIEJAWNA i kolejność wynika z grafu. Gdy identyfikator jest '
 'wklejony do szablonu tekstowego (heredoc, interpolacja w niepowiązanym polu), zależność znika i '
 'Terraform może utworzyć zasób PRZED tym, od którego zależy. Wtedy trzeba wymusić zależność '
 'JAWNIE przez depends_on. Różnica: niejawna jest precyzyjniejsza i sama się aktualizuje, jawna to '
 'deklaracja „poczekaj na ten zasób”, bez przekazywania wartości. Zasada: najpierw próbuj '
 'odwołania bezpośredniego, depends_on traktuj jako ostateczność.'),
    ),
    (
        'json-v-duze-liczby',
        'json',
        'JSON: duża liczba całkowita traci precyzję (V)',
        ('Identyfikator 64-bitowy zapisany w JSON po stronie przeglądarki zmienia ostatnią cyfrę. Czy to '
 'błąd serializacji i co zrobić?'),
        [['precyzj', 'dokładnoś', 'dokladnos', 'zaokrągl', 'zaokragl'],
 ['double', 'float', '64 bit', 'zmiennoprzecink', 'ieee'],
 ['ciąg', 'string', 'tekst', 'cudzysłow', 'cudzyslow'],
 ['nie jest błęd', 'nie jest bled', 'specyfikacj', 'poprawne zachowanie', 'oczekiwan']],
        ('To NIE JEST BŁĄD serializacji: specyfikacja JSON nie rozróżnia typów liczb, a JavaScript '
 'reprezentuje je jako DOUBLE w standardzie IEEE 754, gdzie wszystkie całkowite powyżej 2^53 '
 'tracone są bez reszty — ostatnie cyfry się ZAOKRĄGLAJĄ. Identyfikator 64-bitowy przekracza ten '
 'zakres. Rozwiązanie: przenosić takie wartości jako CIĄG ZNAKÓW (string w cudzysłowach) i '
 'konwertować na typ całkowity dopiero w warstwie, która go naprawdę obsługuje (BigInt, long, '
 'decimal). Ten sam problem dotyczy kwot pieniężnych i numerów kart. Zasada: w JSON liczby są '
 'bezpieczne tylko do 2^53, wszystko większe — jako tekst.'),
    ),
    (
        'csv-v-bom-na-poczatku',
        'csv',
        'CSV: pierwsza kolumna nie znajduje nagłówka (V)',
        ('Plik CSV wczytany w programie ma nagłówek pozornie poprawny, ale odwołanie do pierwszej kolumny '
 'nie działa. Podgląd w edytorze wygląda dobrze. Co jest w pliku i jak to sprawdzić?'),
        [['bom', 'byte order mark', 'feff', 'znacznik kolejnoś', 'znacznik kolejnos'],
 ['niewidocz', 'ukryt', 'na początk', 'pierwsz'],
 ['kodowani', 'utf-8', 'utf8', 'cp1250', 'windows-1250'],
 ['strip', 'usuń', 'usun', 'obetnij', 'utf-8-sig'],
 ['utf-8-sig', 'obciąć', 'obciac', 'hexdump', 'początkowe bajty', 'poczatkowe bajty']],
        ('Plik zaczyna się od BOM (Byte Order Mark, bajty EF BB BF) — znacznika kodowania UTF-8 '
 'wstawionego przez arkusz kalkulacyjny. Jest NIEWIDOCZNY w podglądzie, ale staje się pierwszym '
 'znakiem nazwy PIERWSZEJ kolumny, więc nazwa „id” w kodzie nie pasuje do „\\ufeffid”. Objaw: '
 'działa wszystko poza pierwszą kolumną, a czasem pierwsza wartość ma dziwny znak. Sprawdzenie: '
 'podejrzeć początkowe bajty pliku (hexdump) albo porównać długość nazwy z oczekiwaną. Naprawa po '
 'stronie czytnika: otwierać z kodowaniem utf-8-sig, które USUWA znacznik, albo obciąć go jawnie '
 'ze pierwszej nazwy. Po stronie zapisu: nie dodawać BOM, jeśli odbiorca go nie oczekuje.'),
    ),
    (
        'rest-v-429-retry-after',
        'rest',
        'REST: klient ignoruje nagłówek ponowień (V)',
        ('Usługa zwraca kod 429 z informacją, po jakim czasie można ponowić, ale klient ponawia '
 'natychmiast i ruch rośnie. Jak zaprojektować poprawne ponawianie?'),
        [['too many requests', 'limit zapytań', 'limit zapytan', 'przeciążonej'],
 ['retry-after', 'retry after'],
 ['wykładnicz', 'wykladnicz', 'backoff', 'losow', 'jitter', 'opóźnien', 'opoznien'],
 ['honorow', 'respekt', 'uwzględni', 'uwzgledni', 'posłuch', 'posluch', 'zastosuj']],
        ('Kod 429 (Too Many Requests) i nagłówek RETRY-AFTER mówią wprost, kiedy wolno ponowić. Klient, '
 'który ponawia NATYCHMIAST, dokłada ruch do już przeciążonej usługi — klasyczna pętla '
 'pogorszenia. Poprawnie: HONOROWAĆ RETRY-AFTER (odczekać podany czas, a nie własny), a gdy '
 'nagłówka nie ma — użyć WYKŁADNICZEGO opóźnienia z LOSOWYM rozrzutem (backoff + jitter), żeby '
 'wszyscy klienci nie uderzyli jednocześnie. Trzeba też ograniczyć liczbę prób i po wyczerpaniu '
 'zgłosić błąd, a nie próbować w nieskończoność. Ponawianie ma sens tylko dla błędów przejściowych '
 '— 429, 503, timeouts; przy 400 czy 401 ponowienie nic nie zmieni.'),
    ),
    (
        'bash-v-domyslna-a-pusta-zmienna',
        'bash',
        'Bash: `${x:-y}` a `${x-y}` (V)',
        ('Skrypt ma użyć wartości domyślnej, gdy zmienna jest pusta. W jednym miejscu działa, w innym nie. '
 'Wyjaśnij różnicę między dwoma wariantami rozszerzenia i kiedy który stosować.'),
        [['nieustawion', 'nie jest ustawion', 'brak ustawienia'],
 [':-'],
 ['-}', '${x-y', 'bez dwukropka', 'bez okrężnego', 'bez okreznego'],
 ['wartość zastępcz', 'wartosc zastepcz', 'fallback', 'podstawia']],
        ('Wariant z dwukropkiem `${x:-y}` podstawia DOMYŚLNĄ wartość w dwóch przypadkach: gdy x jest '
 'NIEUSTAWIONA albo gdy jest PUSTA. Wariant bez dwukropka `${x-y}` reaguje tylko na brak '
 'ustawienia — jeśli x istnieje i jest pustym napisem, wynikiem będzie pusty napis, a nie wartość '
 'zastępcza. To wyjaśnia różnicę w działaniu: przy `x=""` pierwszy wariant da y, drugi da nic. Do '
 'wartości domyślnych prawie zawsze chodzi o `${x:-y}`. Wariant `-` bez dwukropka przydaje się, '
 'gdy pusta wartość jest świadomą decyzją użytkownika i nie wolno jej nadpisywać. Analogicznie '
 '`${x:=y}` dodatkowo przypisuje wartość do zmiennej.'),
    ),
    (
        'llm-v-temperatura-a-powodzenie',
        'llm',
        'LLM: temperatura a powtarzalność wyjścia (V)',
        ('Ta sama temperatura 0 nie daje identycznych odpowiedzi, a przy 0,9 model częściej wychodzi poza '
 'wymagany format. Co naprawdę robi temperatura i co ją ogranicza?'),
        [['rozkład', 'rozklad', 'prawdopodobieństw', 'prawdopodobienstw', 'logit'],
 ['próbkowan', 'probkowan', 'losow', 'deterministyczn'],
 ['gramatyk', 'schemat', 'dekoder'],
 ['obniż', 'obniz', 'szablon', 'walidacj']],
        ('Temperatura skaluje ROZKŁAD PRAWDOPODOBIEŃSTW nad następnym tokenem: niska wyostrza go w stronę '
 'najprawdopodobniejszego tokenu, wysoka spłaszcza i zwiększa LOSOWOŚĆ PRÓBKOWANIA. Dlatego 0 nie '
 'gwarantuje identycznych wyników — sprzęt, batching i niedokładność liczb zmiennoprzecinkowych '
 'sprawiają, że remisy bywają rozstrzygane różnie, a „0” to nadal próbkowanie z bardzo wąskiego '
 'rozkładu. Przy wysokiej temperaturze model częściej wybiera tokeny spoza oczekiwanego FORMATU, '
 'więc odpowiedź wychodzi z JSON-a. Ograniczenia formatu nie załatwia się temperaturą, tylko '
 'wymuszaniem na poziomie dekodera (gramatyka, schemat) albo OBniżeniem temperatury razem z '
 'walidacją i ponowieniem. Do zadań formatowych: niska temperatura plus szablon i sprawdzenie '
 'wyniku.'),
    ),
    (
        'rx-v-zachlanne-a-leniwe',
        'regex',
        'Regex: zachłanne i leniwe dopasowanie (V)',
        ('Wzorzec `<.*>` na tekście `<a><b>` dopasowuje całość, a nie dwa znaczniki. Wyjaśnij dlaczego i '
 'podaj dwa sposoby naprawy.'),
        [['zachłann', 'zachlann', 'greedy', 'jak najwięcej', 'maksymaln'],
 ['leniw', 'lazy', 'niechętn', 'niechet', 'jak najmniej', 'minimaln'],
 ['*?', '+?', '??', 'kwantyfikator leniwy', 'kwantyfikator leniwy'],
 ['[^>]', '[^]', 'klasa negacji', 'negacji `[^']],
        ('Kwantytator domyślnie jest ZACHŁANNY: próbuje dopasować JAK NAJWIĘCEJ znaków, więc `.*` pożera '
 '`<a><b>` do samego końca, a potem cofa się tylko tyle, ile trzeba, by dopasować ostatnie `>` — '
 'stąd jeden wielki wynik zamiast dwóch. Dwa sposoby naprawy: (1) kwantyfikator LENIWY, czyli `*?` '
 '/ `+?` / `??` — dopasowuje JAK NAJMNIEJ znaków, więc kończy się na pierwszym `>`; (2) użycie '
 'KLASY NEGACJI `[^>]*`, która w ogóle nie pozwala przekroczyć znaku kończącego. Wariant z klasą '
 'negacji jest zwykle szybszy i odporniejszy na katastroficzne cofanie. Uwaga: dla zagnieżdżonych '
 'struktur regex nie wystarcza — potrzebny parser, bo HTML i XML nie są językami regularnymi.'),
    ),
    (
        'linux-v-uprawnienia-suid',
        'linux',
        'Linux: plik wykonywalny działa u innego użytkownika (V)',
        ('Skrypt uruchamiany przez zwykłego użytkownika nie może zapisać do katalogu, a po zmianie '
 'uprawnień zaczyna działać — ale jego efekt jest groźniejszy, niż oczekiwano. Co się stało?'),
        [['suid', 'setuid', 'set-uid'],
 ['właściciel', 'wlasciciel', 'root', 'użytkownika root'],
 ['bezpieczeństw', 'bezpieczenstw', 'ryzyk', 'podatn', 'eskalacj'],
 ['nie używać suid', 'nie uzywac suid', 'zamiast', 'grupy', 'acl']],
        ('Ktoś ustawił bit SETUID (SUID): program uruchomiony przez zwykłego użytkownika działa z '
 'uprawnieniami WŁAŚCICIELA pliku — najczęściej roota. To omija kontrolę dostępu, więc skrypt może '
 'zapisać tam, gdzie wcześniej nie mógł. Koszt: ogromny wzrost RYZYKA, bo każdy błąd w skrypcie '
 '(wstrzyknięcie zmiennej, wywołanie programu z PATH) staje się drogą do ESKALACJI uprawnień. Na '
 'Linuksie bit SUID jest zwykle ignorowany dla skryptów, ale bywa włączany w łagodniejszym trybie '
 '— i wtedy jest jeszcze groźniejszy, bo wygląda na bezpieczny. Zasada: NIE UŻYWAĆ SUID do '
 'skryptów; dać użytkownikowi prawo zapisu przez grupę, ACL albo przez usługę uruchamianą przez '
 'systemd z ograniczonymi uprawnieniami.'),
    ),
    (
        'js-v-null-a-undefined',
        'javascript',
        'JavaScript: null, undefined i porównanie luźne (V)',
        ('Warunek sprawdza `x == null` i obejmuje dwa różne przypadki, a `x == 0` przepuszcza pusty tekst. '
 'Wyjaśnij reguły, które za tym stoją.'),
        [['undefined'],
 ['null'],
 ['konwersj', 'przekształcen', 'przeksztalcen', 'rzutowan', 'koercj'],
 ['ścisł', 'scisl', '===']],
        ('W JavaScript `null` i `undefined` to dwie różne wartości: UNDEFINED znaczy „brak wartości”, NULL '
 'znaczy „wartość świadomie pusta”. Porównanie luźne `==` wykonuje KONWERSJĘ typów, a specyfikacja '
 'mówi, że null i undefined są równe tylko sobie — dlatego `x == null` jest skrótem na „x jest '
 'null albo undefined” i to jedyny sensowny wyjątek od reguły. Dla pozostałych przypadków `==` '
 'sprowadza oba argumenty do liczby: pusty tekst staje się 0, więc `"" == 0` jest prawdą. Dlatego '
 'wszędzie indziej należy używać porównania ŚCISŁEGO `===`, które nie zmienia typów. Reguła '
 'praktyczna: `== null` dopuszczalne, `==` w każdym innym miejscu — nie.'),
    ),
    (
        'msbuild-v-beforetargets',
        'msbuild',
        'MSBuild: cel uruchamiany w złej kolejności (V)',
        ('Cel ma się wykonać przed kompilacją, ale plik, który generuje, pojawia się po niej i kompilator '
 'go nie widzi. Z czego wynika kolejność i jak ją ustalić?'),
        [['beforetargets', 'before targets', 'aftertargets', 'targets='],
 ['zależnoś', 'zaleznos', 'graf', 'depends'],
 ['kolejnoś', 'kolejnosc', 'przed', 'kolejności wykonania', 'kolejnosci wykonania'],
 ['import', 'sdk', 'pliku projektu', 'kolejność importu', 'kolejnosc importu']],
        ('Kolejność w MSBuild wynika z dwu rzeczy naraz: atrybutów zależności (DependsOnTargets, '
 'BeforeTargets, AfterTargets) oraz KOLEJNOŚCI IMPORTÓW plików. Jeśli cel definiuje BeforeTargets '
 'w pliku zaimportowanym PÓŹNIEJ niż definicja celu docelowego, MSBuild i tak go podłączy, ale gdy '
 'dwa pliki nadpisują ten sam cel, wygrywa ostatni import — stąd efekt „po kompilacji”. '
 'Diagnostyka: uruchomić budowanie z logiem szczegółowym i sprawdzić rzeczywistą kolejność '
 'wykonania, a nie kolejność w pliku. Naprawa: jawnie wpisać zależność przez DependsOnTargets, '
 'przenieść generowanie do celu, od którego KOMPILACJA już zależy (np. do '
 'BeforeTargets="CoreCompile"), i pilnować, że plik definiujący cel jest importowany PO plikach '
 'SDK, które ten cel nadpisują.'),
    ),
    (
        'git-v-gitignore-juz-sledzone',
        'git',
        'Git: wpis w gitignore nie działa (V)',
        ('Plik dopisano do pomijanych, a i tak jest w repozytorium i wraca po każdym usunięciu. Dlaczego i '
 'jak to posprzątać bez szkody dla historii?'),
        [['już śledzon', 'juz sledzon', 'śledzon', 'sledzon', 'tracked'],
 ['działa tylko', 'tylko dla', 'nie działa dla', 'nie dziala dla', 'dotyczy'],
 ['rm --cached', 'git rm', 'cached'],
 ['commit', 'zacommituj', 'zatwierdz', 'zacommitow']],
        ('Wpis w gitignore DZIAŁA TYLKO dla plików jeszcze nieśledzonych: jeśli plik JUŻ ŚLEDZONY trafił '
 'do repozytorium, reguła jest ignorowana — Git ma go w indeksie i dalej porównuje zmiany. Dlatego '
 'usunięcie pliku z dysku nie pomaga, a `git pull` go przywraca. Sprzątanie: `git rm --cached '
 '<plik>` usuwa go z INDEKSU, zostawiając na dysku, i dopiero ten stan trzeba ZACOMMITOWAĆ — od '
 'tego commita plik znika z repozytorium, ale zostaje lokalnie i przestaje być śledzony. Historia '
 'wcześniejszych wersji pozostaje; jeśli plik zawierał sekrety, samo usunięcie nie wystarcza — '
 'trzeba wyczyścić historię i unieważnić klucze.'),
    ),
    (
        'fiz-v-wez-ogrodowy',
        'fizyka',
        'Fizyka: woda z węża i zwężenie (V)',
        ('Woda płynie wężem o stałym ciśnieniu; po zatkaniu wylotu częściowo strumień leci dalej, a woda w '
 'środku płynie szybciej. Jak to opisać i dlaczego ciśnienie w zwężeniu spada?'),
        [['bernoulli', 'bernoulliego', 'równanie bernoulliego', 'rownanie bernoulliego'],
 ['przekrój', 'przekroj', 'przekroju', 'mniejszy przekrój'],
 ['rośnie', 'rosnie', 'wzrasta', 'większ', 'wieksz'],
 ['kawitacj', 'parowania', 'poniżej ciśnienia']],
        ('Zasada ciągłości: przy stałym przepływie iloczyn PRZEKROJU i prędkości jest stały, więc w '
 'ZWĘŻENIU prędkość ROŚNIE (im mniejszy przekrój, tym szybciej). Równanie BERNOULLIEGO mówi, że '
 'suma ciśnienia, energii kinetycznej i potencjalnej na jednostkę objętości jest stała — skoro '
 'prędkość wzrosła, ciśnienie w zwężeniu SPADA. To nie paradoks, tylko zamiana energii: ciśnienie '
 'wykonuje pracę nad przyspieszeniem płynu. Praktyczny skutek: w zwężeniu ciśnienie może spaść '
 'poniżej ciśnienia parowania i powstać kawitacja; dlatego przy pomiarze zwężkowym mierzy się '
 'różnicę ciśnień przed i w zwężeniu, a nie samo ciśnienie.'),
    ),
    (
        'prawd-v-pierwsza-szostka',
        'prawdopodobienstwo',
        'Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)',
        ('Rzucamy kostką aż wypadnie six. Ile rzutów wykonamy średnio i jakie jest prawdopodobieństwo, że '
 'potrzeba więcej niż trzy?'),
        [['6', 'sześć', 'szesc'],
 ['1/6', 'jedna szósta', 'jedna szosta', 'p = 1'],
 ['(5/6)', '5/6', 'geometryczn', 'geometryczn'],
 ['216', '125/216', '0,58', '58']],
        ('Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba '
 'rzutów to 1/p = 6 — średnio sześć. Prawdopodobieństwo, że potrzeba WIĘCEJ niż trzy rzuty, to '
 'prawdopodobieństwo trzech porażek z rzędu: (5/6)^3 = 125/216 ≈ 0,579, czyli około 58%. Warto '
 'zauważyć, że mediana jest mniejsza od średniej (4 rzuty): rozkład geometryczny jest silnie '
 'skośny, bo długie serie porażek ciągną średnią w górę. To wyjaśnia, dlaczego „średnio sześć” nie '
 'znaczy „zwykle sześć”.'),
    ),
    (
        'crypto-v-iv-wielokrotny',
        'kryptografia',
        'Kryptografia: ten sam wektor inicjujący (V)',
        ('Szyfrowanie w trybie CBC z losowym kluczem, ale stałym wektorem inicjującym. Szyfrogram wygląda '
 'dobrze, a mimo to ujawnia wzorce. Co i dlaczego?'),
        [['iv', 'wektor inicjuj', 'wektor inicj'],
 ['identyczn', 'powtarz', 'ten sam'],
 ['xor', 'różnic', 'roznica', 'pierwsz', 'pierwszy blok'],
 ['unikaln', 'nowy iv', 'za każdym', 'za kazdym']],
        ('W trybie CBC pierwszy blok szyfrogramu to E(klucz, IV ⊕ P1). Przy STAŁYM IV i tym samym '
 'pierwszym bloku jawnym dostajemy IDENTYCZNY pierwszy blok szyfrogramu — a jeśli dwa komunikaty '
 'zaczynają się od tego samego prefiksu, widać to wprost. Co górze, przy znanej części jawnego '
 'tekstu różnica dwóch szyfrogramów ujawnia RÓŻNICĘ (XOR) odpowiednich bloków jawnych, bo IV się '
 'skraca. IV nie jest tajny — musi być LOSOWY i UNIKALNY dla każdego szyfrowania, żeby ten sam '
 'jawny tekst dawał inny szyfrogram. Reguła: nowy losowy IV za każdym razem, dołączony do '
 'szyfrogramu jawnie.'),
    ),
    (
        'vec-v-iloczyn-wektorowy-pole',
        'wektory',
        'Wektory: iloczyn wektorowy a pole (V)',
        ('Trójkąt rozpięty na dwóch wektorach ma wierzchołki w punkcie zaczepienia i na końcach wektorów. '
 'Jak policzyć jego pole i dlaczego połowa, a nie całość?'),
        [['iloczyn wektorowy', 'iloczynu wektorowego', 'cross'],
 ['prostopadł', 'prostopadl', 'prostopadły do obu'],
 ['przekątn', 'przekatn', 'dwa razy'],
 ['równoległobok', 'rownoleglobok', 'wyznacznik']],
        ('Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: '
 'P = ½·|a × b|. Skąd połowa: iloczyn wektorowy daje wektor PROSTOPADŁY do obu, a jego długość '
 'równa się polu RÓWNOLEGŁOBOKU rozpiętego na tych wektorach — a trójkąt z przekątną to dokładnie '
 'połowa tego równoległoboku. W dwu wymiarach wystarczy wartość bezwzględna wyznacznika: ½·|x1·y2 '
 '- x2·y1|. Uwaga na kolejność: a × b i b × a mają przeciwne zwroty, więc znak mówi o orientacji, '
 'a pole bierze się z wartości bezwzględnej.'),
    ),
    (
        'mac-v-transpozycja-a-obrot',
        'macierze',
        'Macierze: transpozycja obrotu to obrót odwrotny (V)',
        ('Macierz obrotu o kąt θ po transpozycji obraca o −θ. Jakie własności z tego wynikają i jak tanio '
 'odwrócić taką macierz?'),
        [['macierz jednostkowa', 'jednostkowa'],
 ['wyznacznik', 'det r', 'bezwzględna wartość'],
 ['bez dzielenia', 'przepisania elementów', 'przepisanie elementow'],
 ['stabiln', 'wzmocnienia błędów', 'wzmocnienie bledow']],
        ('Transpozycja zamienia wiersze z kolumnami. Dla macierzy obrotu R(θ) transponowana R(θ)^T obraca '
 'w ODWROTNYM kierunku, czyli o kąt −θ, a to jest dokładnie macierz obrotu o kąt przeciwny: R(θ)^T '
 '= R(−θ). Iloczyn R(θ)·R(−θ) to obrót o zero, czyli macierz jednostkowa. Stąd R(θ)^T·R(θ) = I, a '
 'to jest definicja macierzy ORTOGONALNEJ. Wniosek: dla macierzy obrotu transpozycja JEST macierzą '
 'ODWROTNĄ, więc odwracanie sprowadza się do przepisania elementów — bez wyznacznika i bez '
 'dzielenia. To ta sama własność, która czyni obroty numerycznie stabilnymi: nie ma tu wzmocnienia '
 'błędów, bo |det R| = 1.'),
    ),
    (
        'ds-v-stos-a-rekurencja',
        'struktury_danych',
        'Struktury: rekurencja a głębokość stosu (V)',
        ('Funkcja rekurencyjna działa na tysiącu elementów, a na stu tysiącach kończy się przepełnieniem '
 'stosu, choć pamięć jest wolna. Co się dzieje i jak to naprawić bez zmiany logiki?'),
        [['ramk', 'ramka', 'stack overflow'],
 ['wywołań', 'wywolan', 'ramk', 'ramk', 'frame', 'każde wywołanie', 'kazde wywolanie'],
 ['iteracj', 'pętla', 'petla', 'while', 'for', 'ogoniast', 'ogon'],
 ['sterta', 'heap', 'pamięci sterty']],
        ('Każde WYWOŁANIE rekurencyjne odkłada na STOSIE osobną ramkę (argumenty, adres powrotu, zmienne '
 'lokalne), a stos ma stały, niewielki rozmiar (typowo kilka MB). Sto tysięcy ramek przekracza go '
 'i powstaje PRZEPEŁNIENIE STOSU — mimo że sterta (HEAP) jest prawie pusta, bo problemem nie jest '
 'ilość danych, a liczba jednocześnie aktywnych ramek. Naprawa bez zmiany logiki: zamienić '
 'rekurencję na ITERACJĘ z jawnym stosem na stercie, albo użyć rekurencji ogoniastej tam, gdzie '
 'kompilator ją optymalizuje. Najprostsze: pętla z akumulatorem, jeśli wynik daje się policzyć po '
 'kolei. Warto też sprawdzić, czy rekurencja nie jest tylko sposobem obejścia prostego '
 'przechodzenia po liście.'),
    ),
    (
        'tool-v-rsync-ukosnik',
        'narzedzia',
        'Narzędzia: rsync kopiuje katalog zamiast zawartości (V)',
        ('Polecenie kopiowania miało odtworzyć zawartość katalogu, a utworzyło katalog w katalogu. Co było '
 'przyczyną i jak sprawdzić polecenie przed właściwą synchronizacją?'),
        [['końcowy ukośnik', 'koncowy ukosnik', 'na końcu źródła', 'na koncu zrodla'],
 ['podkatalog o nazwie', 'tworzy w celu podkatalog', 'podkatalog'],
 ['dry-run', 'próbny przebieg', 'probny przebieg'],
 ['obowiązkowy', 'zostanie usunięte', 'co zostanie usuniete']],
        ('W rsync KOŃCOWY UKOŚNIK znaczy „zawartość tego katalogu”, a jego brak — „ten katalog razem z '
 'nazwą”. `src/` kopiuje ZAWARTOŚĆ do celu, a `src` tworzy w celu PODKATALOG o nazwie src. Objaw '
 'opisywany w pytaniu to wersja bez ukośnika. Reguła: gdy chcesz ODTWORZYĆ zawartość, dodaj '
 'ukośnik na końcu źródła. Zawsze sprawdź to najpierw przebiegiem --dry-run (albo -n), który '
 'pokazuje planowane operacje bez zapisu — a przy kopiowaniu z usuwaniem (--delete) próbny '
 'przebieg jest wręcz obowiązkowy, bo ukośnik decyduje o tym, co zostanie usunięte po stronie '
 'docelowej.'),
    ),
    (
        'logo-v-repcount',
        'logo',
        'Logo: repcount a licznik pętli (V)',
        ('W pętli powtórzenia żółw ma rysować odcinki o długości równej numerowi powtórzenia, ale rysuje '
 'zawsze ten sam. Co jest nie tak i jak to poprawić?'),
        [['repcount', 'repcouncie', 'licznik'],
 ['repeat'],
 ['stał', 'stala', 'tej samej', 'nie zmienia'],
 ['razy', 'mnoż', 'mnoz', '*', 'pomnoż', 'pomnoz']],
        ('W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej '
 'iteracji. Jeśli długość odcinka wychodzi zawsze taka sama, to znaczy, że ktoś użył STAŁEJ liczby '
 'zamiast repcount — albo wpisał wartość poza pętlą, przez co nie zmienia się przy kolejnych '
 'obrotach. Poprawnie: wewnątrz repeat wykonuj forward (RAZY * repcount) albo forward repcount, '
 'jeśli długość ma wynosić dokładnie tyle, ile numer powtórzenia. Wartość trzeba liczyć W ŚRODKU '
 'pętli, bo dopiero tam repcount ma właściwą wartość. Typowy błąd początkujących: policzenie '
 'długości raz przed repeat i użycie jej w całej pętli.'),
    ),
    (
        'c-v-printf-znak',
        'c',
        'C: printf czyta znak jako liczbę (V)',
        ('Funkcja wypisuje dla litery ogromną liczbę zamiast znaku. Kod jest poprawny składniowo. Co jest '
 'przyczyną i jak to naprawić?'),
        [['%c', '%d', 'specyfikator', 'format'],
 ['promocj', 'promocja', 'int', 'rzutowan', 'konwersj'],
 ['char', 'pojedynczego znaku'],
 ['bit znaku', 'rozszerza się', 'rozszerza sie']],
        ('Przyczyna: niezgodność SPECYFIKATORA formatu z typem argumentu. `%d` oczekuje int, a przekazano '
 'char — wtedy następuje PROMOCJA do int i wypisywany jest KOD ZNAKU, a nie sam znak; przy `char` '
 'ze znakiem wartość dodatkowo rozszerza się zachowując bit znaku, co daje dziwne, ogromne liczby. '
 'Poprawnie: `%c` dla pojedynczego znaku, `%d` tylko wtedy, gdy naprawdę chcemy kodu. Uwaga na '
 'drugą stronę pułapki: `%c` z argumentem int wypisze znak o takim kodzie, a nie liczbę. Dlatego '
 'warto włączyć ostrzeżenia (-Wformat) i pilnować, by specyfikator odpowiadał typowi — w C '
 'kompilator sprawdza to tylko przy znanych prototypach.'),
    ),
    (
        'cpp-v-nrvo-a-move',
        'cpp',
        'C++: std::move blokuje optymalizację zwrotu (V)',
        ('Funkcja zwraca duży obiekt; po dopisaniu std::move w instrukcji return program zwolnił zamiast '
 'przyspieszyć. Dlaczego?'),
        [['nrvo', 'rvo', 'elizj', 'elision', 'optymalizacj zwrotu', 'optymalizacja zwrotu'],
 ['przeniesienie', 'przenoszen', 'rvalue'],
 ['kopia', 'kopiow', 'kopiowan'],
 ['lokalnej zmiennej', 'return obj', 'bez move']],
        ('Kompilator stosuje ELIZJĘ (RVO/NRVO): obiekt wynikowy jest budowany bezpośrednio w miejscu '
 'docelowym, bez kopii i bez przenoszenia. Gdy w instrukcji RETURN napiszesz std::move(obj), '
 'zamieniasz nazwę zmiennej na wyrażenie rvalue — a elizja wymaga właśnie nazwy, więc '
 'optymalizacja przestaje być możliwa i zamiast zera operacji powstaje PRZENIESIENIE, a przy typie '
 'bez przenoszenia — KOPIA. To jedna z niewielu sytuacji, w których std::move szkodzi. Reguła: '
 'przy zwracaniu lokalnej zmiennej pisz `return obj;`, bez move. std::move ma sens, gdy naprawdę '
 'chcesz oddać zasób z obiektu, który dalej istnieje.'),
    ),
    (
        'java-v-equals-hashcode',
        'java',
        'Java: obiekt znika ze zbioru (V)',
        ('Obiekt wstawiony do HashSet nie daje się znaleźć po zmianie jednego pola. Sprawdzenie zawierania '
 'zwraca fałsz. Co jest przyczyną i jaki kontrakt został złamany?'),
        [['hashcode', 'hash code', 'kod mieszaj', 'kod hash'],
 ['equals'],
 ['musi być spójny', 'spojny z equals', 'spójny z equals'],
 ['niemutowaln', 'mutacj', 'mutowaln', 'pol final', 'record']],
        ('HashSet najpierw liczy HASHCODE, żeby wybrać kubełek, a dopiero potem porównuje przez EQUALS '
 'wewnątrz kubełka. Jeśli pole uczestniczy w hashCode, to po ZMIANIE obiektu zmienia się jego '
 'hash, a obiekt siedzi w kubełku wyliczonym dla starej wartości — szukanie idzie do innego '
 'kubełka i nic nie znajduje, choć obiekt w zbiorze jest. To złamanie KONTRAKTU: równa się '
 'hashCode dla obiektów równych musi być SPÓJNY z equals, a klucz w strukturze mieszającej musi '
 'być NIEMUTOWALNY w zakresie pól użytych w hashCode. Naprawa: klucze niemutowalne (record, klasa '
 'z polami final) albo usuwanie i ponowne wstawianie po zmianie. Ten sam problem dotyczy HashMap i '
 'kluczy z mutowalnym polem.'),
    ),
]
