# Rozszerzenie `core-v1`: 50 kandydatów

**Postęp: 5/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Kolejka poniżej ustala kolejność pracy. Po każdym zadaniu zapisujemy wynik, kryteria częściowe i dowody. Status „sprawdzony” oznacza test autora, przed niezależną recenzją.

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
| 6 | Liczby | `mat-prawd-rzut` | 2 | kolejka |
| 7 | Logika | `log-bitowe-maska` | 2 | kolejka |
| 8 | Język | `en-v-inversion` | 5 | kolejka |
| 9 | Struktury | `json-v-jcs-kanoniczny` | 5 | kolejka |
| 10 | Wykonanie | `u-top-python-hanoi` | 6 | kolejka |
| 11 | Liczby | `mat-h-pakowanie-zaokraglenie-w-gore` | 4 | kolejka |
| 12 | Logika | `logika-u-wiedza-o-wiedzy` | 6 | kolejka |
| 13 | Język | `en-h-past-perfect-vs-past` | 4 | kolejka |
| 14 | Struktury | `json-u-schema-rekurencja` | 6 | kolejka |
| 15 | Wykonanie | `edge-unicode` | 4 | kolejka |
| 16 | Liczby | `prawd-u-warunkowanie-na-niezajsciu` | 6 | kolejka |
| 17 | Logika | `log-sylogizm-1` | 3 | kolejka |
| 18 | Język | `en-cloze` | 2 | kolejka |
| 19 | Struktury | `yaml-u-merge-wielopoziomowy` | 6 | kolejka |
| 20 | Wykonanie | `ds-topk-kod` | 2 | kolejka |
| 21 | Liczby | `prob-wartosc-oczekiwana` | 2 | kolejka |
| 22 | Logika | `wniosk-u-kolejnosc-regul` | 6 | kolejka |
| 23 | Język | `pl-gramatyka-przypadki` | 2 | kolejka |
| 24 | Struktury | `yaml-v-wartosc-null` | 5 | kolejka |
| 25 | Wykonanie | `debug-kolejka` | 3 | kolejka |
| 26 | Liczby | `prawd-u-dwa-etapy-bez-zalozenia` | 6 | kolejka |
| 27 | Logika | `wniosk-u-zdanie-i-jego-negacja` | 6 | kolejka |
| 28 | Język | `pl-h-strona-bierna-podmiot` | 4 | kolejka |
| 29 | Struktury | `xml-u-mieszany-model` | 6 | kolejka |
| 30 | Wykonanie | `v-top-jozefat-python` | 5 | kolejka |
| 31 | Liczby | `stat-pulapka-ekstrapolacja` | 4 | kolejka |
| 32 | Logika | `wniosk-v-regula-a-wyjatek` | 5 | kolejka |
| 33 | Język | `pl-ortografia` | 1 | kolejka |
| 34 | Struktury | `xml-h-cdata-vs-escape` | 4 | kolejka |
| 35 | Wykonanie | `debug-off-by-one` | 2 | kolejka |
| 36 | Liczby | `u-top-urodziny-23` | 5 | kolejka |
| 37 | Logika | `wniosk-u-rozklad-nie-wynika-ze-zbioru` | 6 | kolejka |
| 38 | Język | `instr-u-lancuch-przeksztalcen` | 6 | kolejka |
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

## Sprawdzenie po pierwszych pięciu kartach

W izolowanym WSL przeszły 74 testy. TaskSpec v3 jest zgodny dla 1786 zadań. Manifest `ts-a187ee5a86d9` zmienia pięć rubryk i odcisk testów wykonawczych `alg-binary-search-kod`; polecenia i wzorce pozostały takie same. Pomiar i kontrola manifestu `core-v1` potwierdzają 74 dotychczasowych kandydatów i 0 przyjęć; zmieniła się tylko etykieta rejestru.
