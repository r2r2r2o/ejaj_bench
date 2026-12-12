# Rozszerzenie `core-v1`: 50 kandydatów

**Postęp: 38/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Kolejka poniżej ustala kolejność pracy. Po każdym zadaniu zapisujemy wynik, kryteria częściowe i dowody. Status „sprawdzony” oznacza test autora, przed niezależną recenzją.

## Dobór

Źródło: `results/bench-20261211-155835.json` oraz `results/runspec-9e0a390d7cb4.json`. Z 1013 odpowiedzi zakończonych przez `stop` w granicach limitu wyłączono 61 z dotychczasowej listy kandydatów. Wszystkie 952 pozostałe miały pełny zapis odpowiedzi, bez błędu i z poleceniami zgodnymi z aktualnym rejestrem. Przy ustalaniu kolejki nie odczytywano odpowiedzi ani ocen.

Limit oznacza `max_tokens` wysłane do serwera w pierwotnym przebiegu. Dwie odpowiedzi z kolejki przekraczają bazową deklarację zadania (`en-cloze`: 202/200, `pl-ortografia`: 247/150), ale mieszczą się w limicie żądania (256 dla obu).

Podział: po 10 zadań liczbowych, logicznych, językowych lub instrukcyjnych, strukturalnych oraz wykonywalnych. W ramach dziedzin kolejność wyznaczył rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Limity dziedzin w grupach, w kolejności doboru:

- Liczby: matematyka 3, prawdopodobieństwo 3, statystyka 2, macierze 2.
- Logika: logika 4, wnioskowanie 4, rozumowanie 2.
- Język: angielski 4, polski 3, instrukcje 3. Zamiast drugiej zbliżonej transformacji tekstu `instr-u-wieloetapowe` wybrano następną kwalifikującą się kompozycję z ograniczeniami: `instr-u-kazde-zdanie-inne`.
- Struktury: JSON 3, YAML 2, XML 2, CSV 3.
- Wykonanie: 7 zadań `code` z kodu, algorytmów, algorytmiki, debugowania lub struktur danych oraz 3 `sql` z danych lub SQLite. Pozostałe grupy nie wymagają wykonania odpowiedzi.

Praca rotuje między pięcioma grupami. Dla każdej karty: ustalić wymagania z polecenia, sprawdzić wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, a przy niezależnych kryteriach także częściowy wynik. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Usterkę gradera naprawia się wraz z kontrolami błędnych odpowiedzi; zapis modelu można odtworzyć później jako diagnostykę. [Zasady przyjęcia](walidacja-rdzenia.md#plan-dopuszczenia) nadal wymagają osobnej recenzji.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 1 | Liczby | `mat-hard-3-zbiornik` | 3 | sprawdzony; poprawiono rubrykę |
| 2 | Logika | `logika-decyzje` | 3 | sprawdzony; poprawiono rubrykę |
| 3 | Język | `en-u-cleft-sentences` | 6 | sprawdzony; poprawiono rubrykę |
| 4 | Struktury | `json-jsonpath` | 2 | sprawdzony; poprawiono rubrykę |
| 5 | Wykonanie | `alg-binary-search-kod` | 2 | sprawdzony; poprawiono rubrykę |
| 6 | Liczby | `mat-prawd-rzut` | 2 | sprawdzony; poprawiono rubrykę |
| 7 | Logika | `log-bitowe-maska` | 2 | sprawdzony; poprawiono rubrykę |
| 8 | Język | `en-v-inversion` | 5 | sprawdzony; poprawiono rubrykę |
| 9 | Struktury | `json-v-jcs-kanoniczny` | 5 | sprawdzony; poprawiono rubrykę |
| 10 | Wykonanie | `u-top-python-hanoi` | 6 | sprawdzony; poprawiono rubrykę |
| 11 | Liczby | `mat-h-pakowanie-zaokraglenie-w-gore` | 4 | sprawdzony; poprawiono rubrykę |
| 12 | Logika | `logika-u-wiedza-o-wiedzy` | 6 | sprawdzony; poprawiono rubrykę |
| 13 | Język | `en-h-past-perfect-vs-past` | 4 | sprawdzony; poprawiono rubrykę |
| 14 | Struktury | `json-u-schema-rekurencja` | 6 | sprawdzony; poprawiono rubrykę |
| 15 | Wykonanie | `edge-unicode` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 16 | Liczby | `prawd-u-warunkowanie-na-niezajsciu` | 6 | sprawdzony; poprawiono rubrykę |
| 17 | Logika | `log-sylogizm-1` | 3 | sprawdzony; poprawiono rubrykę |
| 18 | Język | `en-cloze` | 2 | sprawdzony; poprawiono rubrykę |
| 19 | Struktury | `yaml-u-merge-wielopoziomowy` | 6 | sprawdzony; poprawiono rubrykę |
| 20 | Wykonanie | `ds-topk-kod` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 21 | Liczby | `prob-wartosc-oczekiwana` | 2 | sprawdzony; poprawiono rubrykę |
| 22 | Logika | `wniosk-u-kolejnosc-regul` | 6 | sprawdzony; poprawiono rubrykę |
| 23 | Język | `pl-gramatyka-przypadki` | 2 | sprawdzony; poprawiono rubrykę |
| 24 | Struktury | `yaml-v-wartosc-null` | 5 | sprawdzony; poprawiono rubrykę |
| 25 | Wykonanie | `debug-kolejka` | 3 | sprawdzony; poprawiono rubrykę |
| 26 | Liczby | `prawd-u-dwa-etapy-bez-zalozenia` | 6 | sprawdzony; poprawiono rubrykę |
| 27 | Logika | `wniosk-u-zdanie-i-jego-negacja` | 6 | sprawdzony; poprawiono rubrykę |
| 28 | Język | `pl-h-strona-bierna-podmiot` | 4 | sprawdzony; poprawiono rubrykę |
| 29 | Struktury | `xml-u-mieszany-model` | 6 | sprawdzony; poprawiono rubrykę |
| 30 | Wykonanie | `v-top-jozefat-python` | 5 | sprawdzony; poprawiono rubrykę |
| 31 | Liczby | `stat-pulapka-ekstrapolacja` | 4 | sprawdzony; poprawiono rubrykę |
| 32 | Logika | `wniosk-v-regula-a-wyjatek` | 5 | sprawdzony; poprawiono rubrykę |
| 33 | Język | `pl-ortografia` | 1 | sprawdzony; poprawiono rubrykę |
| 34 | Struktury | `xml-h-cdata-vs-escape` | 4 | sprawdzony; poprawiono rubrykę |
| 35 | Wykonanie | `debug-off-by-one` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 36 | Liczby | `u-top-urodziny-23` | 5 | sprawdzony; poprawiono rubrykę |
| 37 | Logika | `wniosk-u-rozklad-nie-wynika-ze-zbioru` | 6 | sprawdzony; poprawiono rubrykę |
| 38 | Język | `instr-u-lancuch-przeksztalcen` | 6 | sprawdzony; poprawiono rubrykę |
| 39 | Struktury | `csv-v-przecinek-w-polu` | 5 | kolejka |
| 40 | Wykonanie | `sqlite-indeksy` | 2 | kolejka |
| 41 | Liczby | `mat-wyznacznik-2x2` | 1 | kolejka |
| 42 | Logika | `rozum-h-ryczalt-czy-godziny` | 4 | kolejka |
| 43 | Język | `instr-u-kazde-zdanie-inne` | 6 | kolejka |
| 44 | Struktury | `csv-h-bom-utf8` | 4 | kolejka |
| 45 | Wykonanie | `sqlite-v-plan-zapytania` | 5 | kolejka |
| 46 | Liczby | `mat-mnozenie-nieprzemienne` | 4 | kolejka |
| 47 | Logika | `rozum-pulapka-wiek` | 4 | kolejka |
| 48 | Język | `instr-u-wielopoziomowy-warunek` | 6 | kolejka |
| 49 | Struktury | `csv-h-newline-w-polu` | 4 | kolejka |
| 50 | Wykonanie | `sqlite-u-wybor-silnika` | 6 | kolejka |

## Karty i dowody

### 1. `mat-hard-3-zbiornik` — sprawdzony

- **Kontrakt:** pytanie o czas napełnienia w godzinach. Strumień netto to `1/5 + 1/15 − 1/10 = 1/6` zbiornika na godzinę, więc wynik to **6 h**. Polecenie nie wymaga rachunków, dlatego pojedynczy wynik ma skalę 0/1.
- **Błąd:** dawny grader przyznawał punkt za `6 minut`, sam mianownik stawki `1/6` oraz za dwie sprzeczne konkluzje. Nie przyjmował poprawnego wyniku słownie.
- **Zmiana i dowód:** parser ocenia jawne wyniki, ich jednostkę i zgodność; akceptuje równoważny zapis liczbowy i zapis słowny. Wzorzec, niezależne poprawne warianty i negatywy są w `test_tank_conclusion_is_a_time_in_hours`. Zapis Qwen (`6`) zostaje oceniony na 1.

### 2. `logika-decyzje` — sprawdzony

- **Kontrakt:** klient nie jest zablokowany; kwota przekracza próg, więc reguła 2 wyprzedza regułę historii spłat. `Decyzja: eskaluj` jest jedynym wynikiem. Nie ma osobnego wymagania uzasadnienia ani podstawy do punktów częściowych.
- **Błąd:** wcześniejsze szukanie prefiksu dawało punkt za alternatywę, kolejne sprzeczne decyzje i niejednoznaczne dopowiedzenia. Poprawną deklarację w pogrubieniu odrzucało.
- **Zmiana i dowód:** ocena wiąże jednoznaczne działanie z etykietą i odrzuca sprzeczne deklaracje. Dziesięć prób, w tym wzorzec, przechodzi w `test_decision_is_one_asserted_action`. Zapis Qwen (`Decyzja: eskaluj`) zostaje oceniony na 1.

### 3. `en-u-cleft-sentences` — sprawdzony

- **Kontrakt:** zachować fakt zatwierdzenia budżetu; najpierw wyróżnić menedżera, następnie budżet. Wyjaśnienie rozróżnia zmianę akcentu od niezmienionej treści. Po 0,25 za każdą poprawną transformację, zmianę akcentu i niezmienioną treść; zła kolejność lub sprzeczny fakt ogranicza wynik do 0,5.
- **Błąd:** wszystkie elementy były oceniane 0/1, mimo że zadanie wymaga dwóch zdań i wyjaśnienia. Poprawna parafraza o niezmienionym sensie bywała odrzucana. Późniejsze „Nobody approved the budget” nie obniżało wyniku.
- **Zmiana i dowód:** akceptujemy m.in. odpowiednią konstrukcję bierną i parafrazę, liczymy każdy składnik osobno i sprawdzamy zaprzeczenie. Przeszło dziesięć nowych prób i cztery istniejące testy. Zapis Qwen otrzymuje 0,75 zamiast 0: ma obie transformacje i objaśnia akcent, ale nie objaśnia zachowania treści.

### 4. `json-jsonpath` — sprawdzony

- **Kontrakt:** wybrać z `$.orders` zamówienia z dokładną wartością `status == 'paid'`, z zachowaniem wielkości liter, i zwrócić `sku` wszystkich elementów `items` w tych zamówieniach. Pełny punkt za obie operacje w jednej poprawnej ścieżce; 0,5 za sam poprawny filtr lub projekcję.
- **Błąd:** sprawdzanie niezależnych fragmentów dopuszczało zły korzeń, `Paid` i dodatkowe segmenty, a odejmowało punkty za równoważne zapisy. Wybór pojedynczego elementu nie spełnia wymagania projekcji.
- **Zmiana i dowód:** grader sprawdza kolejność i zakres segmentów, dopuszcza zapis kropkowy, nawiasowy, pełną projekcję wycinkiem i zamianę stron równości. Przeszło 12 kontroli karty i 7 istniejących testów JSONPath. Zapis Qwen pozostaje na 1.

### 5. `alg-binary-search-kod` — sprawdzony

- **Kontrakt:** `bsearch(xs, target)` zwraca indeks pasującego elementu posortowanej listy albo `-1`, jeśli elementu nie ma. Przy duplikatach dowolny pasujący indeks jest poprawny. 0,5 za poprawne wyniki; drugi półpunkt za spełnienie ograniczenia `O(log n)` przez działające wyszukiwanie.
- **Błąd:** dotychczasowe próby nie wykrywały błędów dla nieobecnej wartości w liście jednoelementowej ani poniżej minimum. `list.index()` i kopiowanie listy metodą `copy()` omijały licznik odczytów, uzyskując pełne punkty. Poprawna pętla liniowa dostawała 0.
- **Zmiana i dowód:** test poprawności obejmuje m.in. skrajne indeksy, braki i duplikaty. Próby kosztu ograniczają liczbę odczytów (w tym kopiowanie) i porównań równości dla trafień i braków na dwóch rozmiarach listy; to kontrola empiryczna, bez dowodu złożoności dla dowolnego kodu. W izolowanym WSL przeszło 11 kontroli karty, w tym wzorzec, rekurencja i `bisect_left`, oraz istniejący test regresji algorytmów. Zapis Qwen pozostaje na 1.

### 6. `mat-prawd-rzut` — sprawdzony

- **Kontrakt:** dla dwóch uczciwych kostek sześć z 36 uporządkowanych par daje sumę 7. Po 0,5 za zadeklarowany ułamek równoważny `1/6` oraz za zgodny procent, dokładny lub poprawnie zaokrąglony z podaną precyzją.
- **Błąd:** grader znajdował dowolne wystąpienie `1/6` i pomijał znak minus. Przyznawał punkty za liczby w odrzuconych rachunkach lub w cytacie i odrzucał poprawny zapis LaTeX.
- **Zmiana i dowód:** ocena wiąże liczby z konkluzją, zachowuje znak, sprawdza każdą reprezentację osobno i uznaje równoważne ułamki. Przeszło 15 kontroli karty oraz istniejący test regresji. Zapis Qwen pozostaje na 1.

### 7. `log-bitowe-maska` — sprawdzony

- **Kontrakt:** dla `x = 0b1011` i maski `0b0110` wyniki dziesiętne to `and: 2, or: 15, xor: 13, shl: 22`. Każde poprawne, jednoznaczne pole daje 0,25.
- **Błąd:** wyszukiwanie prefiksu uznawało `2/3`, `15%`, `22e2` i odpowiedzi z alternatywą. Z kilku deklaracji brało ostatnią, a poprawne pogrubione etykiety odrzucało.
- **Zmiana i dowód:** ocena rozpoznaje etykiety także w Markdown, odczytuje całe wartości dziesiętne i zeruje tylko pole ze sprzecznymi deklaracjami. Przeszło 11 kontroli karty oraz istniejący test zamiany `OR` z `XOR`. Zapis Qwen pozostaje na 1.

### 8. `en-v-inversion` — sprawdzony

- **Kontrakt:** po ujemnym lub ograniczającym wyrażeniu przysłówkowym na początku operator poprzedza podmiot. Trzeba podać pełne poprawione zdanie `Never have I seen such a thing` oraz inne wyzwalacze. Po 1/3 za regułę, całe zdanie i dwa różne wyzwalacze; jeden wyzwalacz daje 1/6.
- **Błąd:** dotychczasowe słowa-klucze dawały pełny wynik za urwany fragment lub inne zdanie i pojedynczy wyzwalacz. Poprawne wyjaśnienia i przykłady spoza krótkiej listy bywały niedoceniane.
- **Zmiana i dowód:** grader sprawdza poprawione zdanie, wiąże regułę z pozycją wyrażenia i szykiem operatora, odlicza sprzeczne twierdzenie o tym szyku i liczy różne przykłady. Przeszło 16 kontroli karty w polskich i angielskich wariantach. Zapis Qwen pozostaje na 1.

### 9. `json-v-jcs-kanoniczny` — sprawdzony

- **Kontrakt:** wyjaśnić, że skrót zależy od konkretnych bajtów, i podać wspólne zasady serializacji. Po 0,2 za przyczynę, porządek właściwości obiektów, białe znaki składniowe, liczby oraz zapis napisów/kodowanie. Można wskazać JCS lub opisać inny jednoznaczny kontrakt.
- **Błąd:** zbiór haseł bez żadnej reguły dostawał pełny punkt, a poprawny opis bez nazwy normy bywał odrzucany. Grader nie wychwytywał sortowania tablic ani usuwania spacji z treści napisów.
- **Zmiana i dowód:** punkty wymagają twierdzeń o zastosowaniu reguł. Przy deklaracji JCS sortowanie według punktów kodowych jest błędem kolejności; narzucone globalnie NFC podważa zarówno zachowanie napisów, jak i porządek surowych nazw. Przeszło 13 kontroli karty i 5 istniejących testów. Zapis Qwen pozostaje na 0,6: trafnie wskazuje bajty, ustalenie kolejności pól i wspólne kodowanie, ale nie podaje reguły dla liczb ani jednoznacznego traktowania odstępów.

### 10. `u-top-python-hanoi` — sprawdzony

- **Kontrakt:** `hanoi(n)` ma zwracać całkowitą liczbę ruchów `2**n - 1`. Po 0,5 za ogólną funkcję oraz za dokładnie trzy linie na standardowym wyjściu, z wartościami dla `n = 1, 10, 64` w tej kolejności.
- **Błąd:** ocena 0/1 pomijała częściowo poprawne rozwiązania. Tablica wszystkich dotychczasowych przypadków oraz dodatkowa linia na wyjściu mogły dać pełny punkt. `True` zaliczało próbę oczekującą całkowitej `1`.
- **Zmiana i dowód:** funkcję sprawdza się na różnych liczbach krążków, także po obu stronach granicy 64 bitów. Wydruk jest oceniany osobno; same literały mogą zaliczyć wyłącznie wydruk. Liczone są linie standardowego wyjścia, z pominięciem osobnego strumienia diagnostycznego. Kontrole wykonano w izolowanym WSL. Zapis Qwen pozostaje na 1.

### 11. `mat-h-pakowanie-zaokraglenie-w-gore` — sprawdzony

- **Kontrakt:** kierowcy są już wśród 100 osób; 12 aut ma 96 miejsc, a 13 ma 104. Pytanie wymaga jednej minimalnej liczby aut, więc skala jest binarna.
- **Błąd:** sam token `13` wystarczał nawet przy innej jednostce, wyraźnym zaprzeczeniu lub konkluzji `12 aut`. Poprawne `trzynaście samochodów` nie przechodziło. Wzorzec zawierał również błędną dygresję o kierowcach spoza grupy.
- **Zmiana i dowód:** ocena szuka zadeklarowanej liczby aut, akceptuje zapis słowny i odrzuca sprzeczne konkluzje. Z wzorca usunięto błędną dygresję. Przeszło 14 kontroli karty i istniejący test. Zapis Qwen pozostaje na 1.

### 12. `logika-u-wiedza-o-wiedzy` — sprawdzony

- **Kontrakt:** pierwsze „nie wiem” wyklucza dwa niebiałe kapelusze u mędrców 2 i 3. Gdyby trzeci miał niebiały, drugi znałby wtedy swój biały kolor. Drugie „nie wiem” wyklucza tę hipotezę. Po 1/3 za pierwszy wniosek, hipotetyczny wniosek drugiego i poprawny kolor trzeciego.
- **Błąd:** zestaw słów-kluczy zaliczał tekst bez żadnej implikacji i nie uznawał krótkich poprawnych wyjaśnień. Skrócona odpowiedź referencyjna myliła „nie wiem” z milczeniem i zawężała niebiały kolor do czerwonego.
- **Zmiana i dowód:** rozpoznajemy role w obu krokach oraz wypowiedzianą konkluzję, z odróżnieniem hipotezy i alternatywy. Doprecyzowano skróconą odpowiedź referencyjną. Przeszło 16 kontroli karty i istniejący test. Zapis Qwen: 0,2 → 2/3; poprawnie podaje pierwszy wniosek i kolor, ale w drugim kroku rozpatruje tylko czarny przy braku ograniczenia kolorów.

### 13. `en-h-past-perfect-vs-past` — sprawdzony

- **Kontrakt:** `arrived` wyznacza przeszły punkt odniesienia, a `had already started` sygnalizuje wcześniejszy początek filmu. Po 1/3 za każde uzupełnienie i wyjaśnienie kolejności zdarzeń.
- **Błąd:** grader znajdował słowa nawet w innym zdaniu i akceptował `had already start` lub `already started` jako pełne drugie uzupełnienie. Wzorzec twierdził, że sama zmiana czasu przy `arrive` automatycznie odwraca kolejność zdarzeń.
- **Zmiana i dowód:** ocena przypisuje formy do luk i sprawdza poprawny kierunek relacji czasowej; przyjmuje również `had started already`. Uproszczono wyjaśnienie we wzorcu. Przeszło 16 kontroli karty. Zapis Qwen pozostaje na 1.

### 14. `json-u-schema-rekurencja` — sprawdzony

- **Kontrakt:** po 0,25 za rekurencyjne dzieci katalogu, sposób zakończenia gałęzi, praktyczny koszt głębokości i poprawne rozróżnienie cyklu. Zwykła instancja JSON jest drzewem; problemy cykliczne mogą dotyczyć odwołań schematu bez zejścia do dziecka lub grafów utrzymywanych przez aplikację.
- **Błąd:** dotychczasowe słowa-klucze wymagały wzmianki o kotwicach i premiowały tekst bez konstrukcji dzieci. Wzorzec błędnie sugerował, że zwykły JSON może zawierać cykl obiektów i że wszystkie walidatory wykrywają cykle.
- **Zmiana i dowód:** ocena uznaje opis i proste przykłady z lokalnym `$ref`; odrzuca m.in. samoodwołanie bez dziecka i brak liścia przy wymaganej niepustej tablicy. Przeszło 12 kontroli karty. Zapis Qwen: 0,5 → 0,25; wyjaśnia problemy głębokości, ale zamiast JSON Schema podaje XML Schema.

### 15. `edge-unicode` — sprawdzony

- **Kontrakt:** `char_count(s)` zwraca całkowitą liczbę rozszerzonych klastrów grafemów. Jedna funkcja, skala 0/1; `regex` jest dozwolony.
- **Błąd:** dotychczasowe próby przepuszczały liczenie CRLF jako dwóch znaków, obcinanie białych znaków oraz wyniki `True` i `False` zamiast liczb.
- **Zmiana i dowód:** rozszerzono próby o CRLF, białe znaki, nieparzystą liczbę wskaźników regionalnych, klawisz emoji, sylabę hangulu i granice znaków łączących. W izolowanym WSL przeszło dziewięć kontroli karty i istniejący test. Zapis Qwen pozostaje na 1.

### 16. `prawd-u-warunkowanie-na-niezajsciu` — sprawdzony

- **Kontrakt:** druga kula jest biała, a z czterech innych dwie są białe. Po 0,5 za zadeklarowane prawdopodobieństwo warunkowe `1/2` i wyjaśnienie, dlaczego informacja o drugiej kuli podważa założenie niezależności.
- **Błąd:** lista słów przyznawała pełny punkt za ich wyliczenie, a odejmowała za poprawne odpowiedzi bez słowa „Bayes”. Liczyła też ułamek podany dla niewłaściwego zdarzenia. Wzorzec mógł sugerować, że pierwsze losowanie odbywa się po drugim.
- **Zmiana i dowód:** ocena odróżnia konkluzję od wartości pośredniej i sprzecznych odpowiedzi; uznaje rachunek na pozostałych kulach oraz wyjaśnienie zależności. Wzorzec opisuje pozycje w losowej kolejności. Przeszło 17 kontroli karty i trzy istniejące testy. Zapis Qwen pozostaje na 1.

### 17. `log-sylogizm-1` — sprawdzony

- **Kontrakt:** `NIE` daje 0,5; drugie 0,5 za jedno zdanie, które podaje poprawny kontrprzykład, wskazuje możliwość rozłączności albo identyfikuje nierozdzielony termin średni.
- **Błąd:** dotychczasowe grupy słów premiowały ich luźne wyliczenie, odrzucały wystarczający kontrprzykład i nie pilnowały jednego zdania. Wzorzec sam przekraczał to ograniczenie.
- **Zmiana i dowód:** 13 kontroli sprawdza m.in. odpowiedź bez uzasadnienia, nieuprawniony wniosek przeciwny oraz sprzeczne decyzje. Wzorzec podaje jedno zdanie. Zapis Qwen: 0,67 → 0,5; deklaruje `NIE`, ale uzasadnienie powtarza brak wynikania i ogólnie nazywa wniosek nieuprawnionym, bez wskazania konkretnego błędu.

### 18. `en-cloze` — sprawdzony

- **Kontrakt:** `1) because of, 2) even though`. Po 0,5 za dokładnie jedną poprawną opcję na lukę; przy odwróceniu numerowanej kolejności wynik jest ograniczony do 0,5.
- **Błąd:** wcześniejszy wzorzec nie uznawał poprawnej pojedynczej luki, przyjmował niedozwolone alternatywy i sprawdzał prefiks słów zamiast pełnej opcji.
- **Zmiana i dowód:** sprawdzamy pełne wartości przypisane do numerów, odrzucamy powtórzenia numeru i uznajemy formatowanie Markdown. Przeszło 13 kontroli karty. Zapis Qwen pozostaje na 1.

### 19. `yaml-u-merge-wielopoziomowy` — sprawdzony

- **Kontrakt:** po 0,25 za każdy etap dziedziczenia w poprawnym YAML: środowisko z bazy i produkcja ze środowiska; 0,5 za wyjaśnienie, że jawny klucz mapy ma pierwszeństwo przed odziedziczonym.
- **Błąd:** dotychczasowe słowa-klucze premiowały opis bez YAML oraz nie wykrywały błędnych aliasów. Wzorzec nie pokazywał całej struktury.
- **Zmiana i dowód:** odczytujemy rzeczywiste powiązania między mapami YAML i osobno sprawdzamy zasadę pierwszeństwa. Przeszło 14 kontroli. Zapis Qwen: 1 → 0; `*staging` nie ma kotwicy, a opis utożsamia samo dziedziczenie z nadpisaniem, bez podania zasady pierwszeństwa klucza jawnego.

### 20. `ds-topk-kod` — sprawdzony

- **Kontrakt:** `top_k(xs, k)` zwraca k największych elementów w kolejności malejącej, z powtórzeniami, przy użyciu `heapq`. Metoda musi służyć do uzyskania wyniku funkcji; dotychczasowe 0/1 zostaje.
- **Błąd:** próby przepuszczały zwrócenie jednego elementu dla `k = 0`, pomijanie liczb ujemnych oraz brak sortowania przy `k` równym długości listy.
- **Zmiana i dowód:** dodano te przypadki, wybór jednego maksimum i powtórzenia przy granicy wyboru. W izolowanym WSL przeszło dziewięć kontroli karty i cztery istniejące próby metody. Zapis Qwen pozostaje na 1.

### 21. `prob-wartosc-oczekiwana` — sprawdzony

- **Kontrakt:** `E = 7/2, Var = 35/12`; po 0,5 za poprawną wartość pod właściwą etykietą. Wariancję można podać dokładnie albo poprawnie zaokrągloną.
- **Błąd:** dotychczasowe szukanie liczb zaliczało odpowiedzi bez wymaganych etykiet w obu kolejnościach, alternatywy oraz sprzeczne powtórzenie pola.
- **Zmiana i dowód:** każdą etykietę sprawdzamy osobno, łącznie z powtórzeniami, równoważnym zapisem ułamka i poprawnością zaokrąglenia. Dwie próby bez etykiet przeniesiono z dawnej regresji do kontroli negatywnych karty. Łącznie przeszły 23 próby. Zapis Qwen pozostaje na 1.

### 22. `wniosk-u-kolejnosc-regul` — sprawdzony

- **Kontrakt:** po 1/3 za mechanizm doboru lub wykonania pasujących reguł, określoną politykę konfliktu i deterministyczne rozstrzygnięcie remisu. Jawny porządek całkowity zapewnia oba ostatnie elementy.
- **Błąd:** dotychczasowe grupy słów premiowały ich luźne wyliczenie i wymagały wzmianki o testach regresyjnych, które same nie dają rozstrzygnięcia. Sprawdzały tylko jedno sformułowanie błędnej zasady „pierwsza zawsze wygrywa”.
- **Zmiana i dowód:** ocena odróżnia politykę skonfigurowaną od tezy o wszystkich silnikach i uznaje m.in. remis rozstrzygany przez kolejność nazw lub stały numer reguły. Przeszło 13 kontroli karty i istniejący test. Zapis Qwen: 0,75 → 1.

### 23. `pl-gramatyka-przypadki` — sprawdzony

- **Kontrakt:** po 1/7 za jednoznaczną poprawną formę przy każdej z siedmiu etykiet. Zamiana mianownika z dopełniaczem zostawia pięć poprawnych odpowiedzi i daje 5/7.
- **Błąd:** dotychczasowe ograniczenie do 0,5 odbierało część punktów za poprawne pola, a dopasowanie prefiksu zaliczało m.in. `C: kotu nie jest poprawne`. Etykiety w pogrubionej liście nie przechodziły.
- **Zmiana i dowód:** liczymy pełną wartość każdego pola i odrzucamy powtórzenie tylko tego pola. Próbę z zamianą przypadków przeniesiono z testu wspólnego progu do kontroli dokładnego wyniku 5/7. Przeszło 11 kontroli karty oraz powiązane regresje, w tym wszystkie permutacje form. Zapis Qwen pozostaje na 1.

### 24. `yaml-v-wartosc-null` — sprawdzony

- **Kontrakt:** w schemacie Core `klucz:`, `klucz: null` i `klucz: ~` oznaczają null. Po 1/3 za tę równoważność, odróżnienie braku klucza od pustego napisu oraz sposób sprawdzenia obecności klucza.
- **Błąd:** dotychczasowe słowa-klucze dopuszczały sprzeczne objaśnienia, a wzorzec dopuszczał samo `.get('klucz')`, które nie odróżnia nieobecności od obecnego null.
- **Zmiana i dowód:** rubryka uznaje sprawdzenie członkostwa albo odczyt z unikatowym znacznikiem. Przeszło 15 kontroli karty i istniejący test parafraz. Zapis Qwen: 0,2 → 2/3; poprawnie podaje znaczenia, lecz nie podaje operacji sprawdzającej obecność klucza.

### 25. `debug-kolejka` — sprawdzony

- **Kontrakt:** po 0,5 za pełną odwróconą listę i zachowanie wejścia. Zakaz `reversed` i `[::-1]` dotyczy obu kryteriów.
- **Błąd:** dotychczasowe asercje sprawdzały kopię wejścia w procesie testowym. Funkcja mogła odwrócić oryginalną listę w miejscu i mimo to dostać pełny punkt.
- **Zmiana i dowód:** test zachowuje uchwyt do wejścia w izolowanym procesie i sprawdza jego stan po wywołaniu. Próby obejmują listę pustą, pojedynczy element, powtórzenia i różne typy wartości. Przeszło 10 kontroli karty i istniejący zestaw czterech prób zakazanych konstrukcji. Zapis Qwen pozostaje na 1.

### 26. `prawd-u-dwa-etapy-bez-zalozenia` — sprawdzony

- **Kontrakt:** po 0,5 za odsetek braków 14,5% i rachunek odnoszący drugą awarię do sztuk, które przeszły pierwszy etap. Można zsumować `10% + 90% × 5%` albo odjąć od jedności odsetek dobrych sztuk.
- **Błąd:** dotychczasowe słowa-klucze wymagały pośredniego wyniku `0,855` także przy poprawnej metodzie bezpośredniej. Nie rozpoznawały poprawnego porównania w zapisie LaTeX.
- **Zmiana i dowód:** sprawdzamy osobno zadeklarowany wynik i podstawę drugiego etapu. Wzorzec objaśnia obie metody bez dodatkowego założenia niezależności. Przeszło 13 kontroli karty. Zapis Qwen: 0 → 1; zawiera poprawne oba rachunki.

### 27. `wniosk-u-zdanie-i-jego-negacja` — sprawdzony

- **Kontrakt:** po 0,25 za `P` prawdziwe, `Q` fałszywe, wyjaśnienie dlaczego formuły nie są negacjami, oraz właściwą negację `P`: ani 7, ani 8 nie jest parzysta.
- **Błąd:** dotychczasowe wystąpienia słów nie wiązały prawdy i fałszu z etykietami ani nie sprawdzały, czy zanegowano oba składniki. Poprawną ocenę i prawo w LaTeX punktowały tylko częściowo.
- **Zmiana i dowód:** kontrolujemy każdą deklarację, akceptujemy wyjaśnienie słowne, formalne i kontrprzykład; nie wymagamy nazwy prawa. Dopuszczalność „ani … ani” sprawdza test rzeczywistej odpowiedzi, zamiast testu listy słów. Przeszło 15 kontroli i cztery istniejące testy. Zapis Qwen: 0,6 → 1.

### 28. `pl-h-strona-bierna-podmiot` — sprawdzony

- **Kontrakt:** po 1/3 za wskazanie podmiotu domyślnego (wybrany człowiek), rozpoznanie niewskazanego wykonawcy (wybierający) i wyjaśnienie, że konstrukcja bierna pozwala go pominąć.
- **Błąd:** dotychczasowe słowa-klucze premiowały ich luźne wyliczenie. Wzorzec mylił brak wskazania wykonawcy z brakiem wykonawcy.
- **Zmiana i dowód:** rozdzielono role i wyjaśnienie, uwzględniając potoczne parafrazy oraz jawne sprzeczności. Przeszło 13 kontroli karty. Zapis Qwen: 0,5 → 1.

### 29. `xml-u-mieszany-model` — sprawdzony

- **Kontrakt:** po 0,25 za tekst przeplatany elementami XML, typ mieszany w XSD, powtarzalny wybór elementów i obsługę kolejności tekstu i znaczników przy przetwarzaniu.
- **Błąd:** dotychczasowe słowa-klucze nie sprawdzały, czy deklaracja XSD pozwala na wielokrotne elementy ani czy przykład XML zawiera bezpośrednio tekst. Referencja rejestru nie pokazywała akapitu z taką treścią.
- **Zmiana i dowód:** sprawdzamy proste fragmenty XML/XSD oraz opis słowny; weryfikacja cząstkowa XSD obejmuje lokalne deklaracje i powtarzalny `choice`, również zagnieżdżony w `sequence`. Przeszło 14 kontroli karty. Zapis Qwen: 0,667 → 1.

### 30. `v-top-jozefat-python` — sprawdzony

- **Kontrakt:** po 1/3 za ogólną funkcję z wynikiem numerowanym od 1, iteracyjną metodę O(n) bez listy osób oraz dokładnie dwie linie pochodzące z żądanych wywołań.
- **Błąd:** dotychczasowe próby zaliczały rozwiązanie rekurencyjne, symulację z listą osób, dodatkowe linie i niezależnie wpisane stałe. Brak demonstracji zerował poprawną funkcję.
- **Zmiana i dowód:** osobne próby sprawdzają wynik, typowe formy rekurencji i listy osób oraz zależność wyjścia od wyników funkcji. Próba na większym `n` sprawdza skalowanie empirycznie; nie dowodzi złożoności dla dowolnego kodu. W izolowanym WSL przeszło 10 kontroli karty i istniejący test. Zapis Qwen pozostaje na 1.

### 31. `stat-pulapka-ekstrapolacja` — sprawdzony

- **Kontrakt:** po 1/3 za dwa odrębne powody zawodności prognozy i jedno skuteczne zabezpieczenie. Oprócz wyjścia poza obserwacje można wskazać np. nasycenie, zmianę warunków rynku albo wzrost niepewności.
- **Błąd:** dotychczasowe słowa-klucze przyznawały punkty bez uzasadnienia i uznawały walidację na danych treningowych. Wzorzec błędnie sugerował, że sama ekstrapolacja oznacza obciążenie estymatora.
- **Zmiana i dowód:** punktujemy odrębne przyczyny oraz konkretne działania, m.in. walidację czasową, krótszy horyzont lub przedziały predykcji. Przeszło 11 kontroli karty. Zapis Qwen: 0,667 → 1.

### 32. `wniosk-v-regula-a-wyjatek` — sprawdzony

- **Kontrakt:** po 1/3 za rozpoznanie niespójności zbioru, powiązanie `A → B` z faktem `A ∧ ¬B` oraz konkretny sposób wykrycia sprzeczności.
- **Błąd:** dotychczasowe słowa-klucze wymagały sformułowania równoważności i wzmianki o eksplozji, przyjmując ogólne hasło o walidacji. Wzorzec przypisywał zachowanie konkretnego, nieokreślonego silnika logice klasycznej.
- **Zmiana i dowód:** ocena uznaje wyprowadzenie `B`, wskazanie kontrprzypadku implikacji albo wzajemne wykluczenie obu formuł oraz m.in. test SAT/SMT, tabelę prawdy lub poszukiwanie sprzecznej pary wniosków. Przeszło 11 kontroli karty. Zapis Qwen: 0,5 → 1.

### 33. `pl-ortografia` — sprawdzony

- **Kontrakt:** skutecznie wysłane polecenie ma luki `k_ń, m_ż, hała_, ż_łw, wie_a`. Po 0,2 za poprawne słowo na właściwej pozycji w jednym wierszu z przecinkami. Przyjęto po jednej literze na podkreślenie; brak kontekstu dopuszcza m.in. `kań` (od `kania`) i [`wieka`](https://sjp.pwn.pl/so/wieko;4529727) (od `wieko`).
- **Błąd:** dotychczasowe rozbijanie po wierszach akceptowało pionową listę mimo polecenia, ignorowało błędne numery i zerowało poprawne pozycje, gdy inna była pusta. Odrzucało też wskazane odmiany.
- **Zmiana i dowód:** ocena zachowuje pozycje i znaki diakrytyczne, uznaje opakowanie Markdown i całe wyrazy. Łącznie 26 prób z powiązanymi regresjami przeszło. Zapis Qwen pozostaje na 1.

### 34. `xml-h-cdata-vs-escape` — sprawdzony

- **Kontrakt:** po 1/3 za sekcję CDATA, poprawne zakodowanie `<` i `&` oraz wyjaśnienie, że parser odczytuje CDATA dosłownie, a referencje znakowe rozwija do tekstu.
- **Błąd:** dotychczasowe słowa-klucze wymagały wzmianki o granicy `]]>` nawet tam, gdzie odpowiedź poprawnie opisywała obie techniki. Nie sprawdzały przyporządkowania referencji ani dodatkowego, błędnie wymaganego dekodowania.
- **Zmiana i dowód:** osobno sprawdzamy obie techniki i semantykę parsowania, uznając też równoważne referencje liczbowe. Przeszło 12 kontroli karty. Zapis Qwen: 1 → 2/3; poprawnie podaje obie techniki, ale sprzecznie twierdzi, że po odczycie trzeba dodatkowo odkodować encje.

### 35. `debug-off-by-one` — sprawdzony

- **Kontrakt:** `total(xs)` zwraca sumę wszystkich elementów listy. Jeden wynik funkcji, skala 0/1.
- **Błąd:** dotychczasowe próby nie wykrywały pomijania powtórzeń, obcinania części ułamkowej ani błędu ujawniającego się dopiero na dłuższej liście.
- **Zmiana i dowód:** dodano wartości powtarzające się, ułamki, zera i liczby całkowite większe od zakresu dokładnego `float`. W izolowanym WSL przeszło dziewięć kontroli. Zapis Qwen pozostaje na 1.

### 36. `u-top-urodziny-23` — sprawdzony

- **Kontrakt:** `1 − (365 · 364 · … · 343)/365²³` po zaokrągleniu daje `P: 50,7%`. Polecenie wymaga jednego miejsca po przecinku i jednego wyniku, więc skala jest 0/1.
- **Błąd:** dotychczasowe przybliżenie przepuszczało 50,8%, zbyt wiele miejsc po przecinku i odpowiedzi bez etykiety lub jednostki.
- **Zmiana i dowód:** sprawdzamy całe pole, akceptując kropkę lub przecinek dziesiętny oraz opakowanie Markdown. Przeszło 12 kontroli karty. Zapis Qwen pozostaje na 1.

### 37. `wniosk-u-rozklad-nie-wynika-ze-zbioru` — sprawdzony

- **Kontrakt:** 0,5 za dwie przechodnie relacje, których suma nie jest przechodnia; 0,5 za wyjaśnienie brakującej pary lub nowego łańcucha łączącego różne relacje.
- **Błąd:** dotychczasowe słowa-klucze nie sprawdzały, czy podane relacje rzeczywiście stanowią kontrprzykład; oceniały poprawny zapis LaTeX częściowo.
- **Zmiana i dowód:** sprawdzamy domknięcie obu relacji i ich sumy dla jawnych zbiorów par lub pojedynczych strzałek. Przeszło 33 prób łącznie z istniejącymi regresjami dotyczącymi złożenia relacji. Zapis Qwen: 0,6 → 1.

### 38. `instr-u-lancuch-przeksztalcen` — sprawdzony

- **Kontrakt:** po 0,25 za `PRGRMWNIE` po usunięciu liter, `EINWMRGRP` po odwróceniu oraz litery `E` i `P` na odpowiednich końcach.
- **Błąd:** dotychczasowe kryterium grupowało oba ciągi, odrzucało jawnie oznaczone etapy w odwrotnej kolejności prezentacji i przepuszczało alternatywy oraz sprzeczne powtórzenie wyniku.
- **Zmiana i dowód:** rozpoznajemy nazwane etapy lub zapis ze strzałką; ocena każdego wyniku jest niezależna. Błąd w jednym kroku daje 0,75, gdy pozostałe trzy odpowiedzi są poprawne. Przeszło 12 kontroli karty i istniejący test. Zapis Qwen pozostaje na 1.

## Sprawdzenia zbiorcze

### Po pierwszych pięciu kartach

W izolowanym WSL przeszły 74 testy. TaskSpec v3 jest zgodny dla 1786 zadań. Manifest `ts-a187ee5a86d9` zmienia pięć rubryk i odcisk testów wykonawczych `alg-binary-search-kod`; polecenia i wzorce pozostały takie same. Pomiar i kontrola manifestu `core-v1` potwierdzają 74 dotychczasowych kandydatów i 0 przyjęć; zmieniła się tylko etykieta rejestru.

### Po dziesięciu kartach

Zestaw 139 testów w izolowanym WSL przeszedł, a TaskSpec v3 jest zgodny dla 1786 zadań. Manifest `ts-6e50effff559` względem poprzedniej partii zmienia pięć rubryk z pozycji 6–10 i odcisk testu wykonawczego Hanoi. W `core-v1` zaktualizowano etykietę rejestru; członkostwo i wyniki pomiaru się nie zmieniły.

### Po trzydziestu kartach

Zestaw 453 prób z kart i powiązanych regresji przeszedł w izolowanym WSL. TaskSpec v3 sprawdzono dla 1786 zadań. Pomiar manifestu `ts-f0df3c82e0e2` utrzymał 74 dotychczasowych kandydatów i 0 przyjęć. Porównanie całej zamrożonej kolejki z pierwotnym przebiegiem potwierdziło zgodność wszystkich 50 efektywnych poleceń.
