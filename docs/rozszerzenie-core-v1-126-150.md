# Rozszerzenie `core-v1`: karty 126–150

Kontynuacja [kart 101–125](rozszerzenie-core-v1-101-125.md). **Postęp: 25/25 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 151–187](rozszerzenie-core-v1-151-187.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej i 125 z pięciu poprzednich partii. Pozostało 827 kluczy; czternaście z nich autor partii uznał przy doborze za bliskie duplikaty i pominął (niżej).

Reguła doboru jest ta sama co w partii 101–125: po pięć kluczy na grupę, po jednym z dziedzin w kolejności malejących kwot pierwszej partii (remis: kolejność z tamtej listy), cyklicznie, z pominięciem dziedzin wyczerpanych. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Miejsca, których wyczerpana grupa nie zapełni, przechodzą po jednym na grupy z zapasem, w kolejności grup (Liczby, Logika, Język, Struktury, Wykonanie). Dodatkowy klucz grupy to następny w jej rotacji dziedzin. Przy doborze nie odczytywano odpowiedzi ani ocen; duplikaty oceniano po samych poleceniach.

Pominięcia i zastępstwa (decyzje autora partii, wpisy w `BLISKIE_DUPLIKATY`). Bliski duplikat w kwocie zastępuje następny klucz spoza kwoty; każdy zastępca oceniano tak samo, stąd kilka rund:

- `rozum-h-trzy-pudelka-etykiety`: trzy pudełka z samymi błędnymi etykietami i jeden wyjęty owoc, jak karta `rozum-u-trzy-etykiety`.
- `rozum-v-kto-zawsze-klamie`: „Oboje jesteśmy kłamcami”, ta sama zagadka co karta 131 `logika-rycerze` z tej partii.
- `v-top-rycerze-trzy`: rycerze i łotrzy, trzy osoby zamiast dwóch; ta sama oś co karta 131 `logika-rycerze`.
- `prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne`: test medyczny 99% / 5% fałszywych alarmów, jak kandydat pilotażu `prob-bayes-test` (precedens: `stat-hard-1-bayes-medyczny` w partii 101–125).
- `v-top-bayes-trzy-maszyny`: maszyny z różną wadliwością i P(maszyna | wadliwy), jak karta 128 `prob-bayes-maszyny` z tej partii (trzy maszyny zamiast dwóch).
- `prob-drzewo`: losowanie urny, potem kuli, jak kandydat pilotażu `prob-urny-bayes` (tu prawdopodobieństwo całkowite, tam Bayes).
- `prawd-h-co-najmniej-jedno`: co najmniej jedna szóstka w n rzutach przez dopełnienie, jak karta `stat-hard-4-rozklad-dwumianowy`.
- `rozum-srednia`: średnia ważona ocen z dokładnością do dwóch miejsc, jak kandydat pilotażu `mat-srednia-wazona`.
- `stat-hard-2-wariancja` i `stat-h-odchylenie-n-czy-n-minus-1`: wariancja lub odchylenie z dzieleniem przez n albo n − 1, jak kandydat pilotażu `stat-odchylenie` (pierwszy ma nawet ten sam zbiór danych).
- `stat-hard-5-mediana-parzysta`: mediana zbioru o parzystej liczności, jak karta `basic-mediana-3`.
- `stat-u-test-wielokrotny`: 20 testów i pojedynczy „istotny” wynik, jak karta `stat-u-wielokrotne-testowanie`.
- `zagadka-wiek`: równanie wieku „ile lat, żeby był dwa razy starszy”, jak karta `rozum-pulapka-wiek`.
- `mat-u-dowod-nie-wprost`: dowód nie wprost przez parzystość kwadratu (√2), jak kandydat pilotażu `log-dowod-wprost`.
- Pominięcia z poprzednich partii pozostają w mocy.

Braki i uzupełnienia (decyzja autora partii: przyjąć 25 kart z grup z zapasem, jak w partii 101–125):

- Język, Struktury i Wykonanie: 0/5. Tekstowe kwoty Języka i Struktur oraz całe Wykonanie (`code` i `sql`) są wyczerpane.
- Piętnaście wolnych miejsc przeszło po jednym, na przemian, na Liczby i Logikę. Liczby mają 13 kart, Logika 12.
- Liczby: matematyka, prawdopodobieństwo, statystyka, macierze, matematyka, prawdopodobieństwo, statystyka, macierze, matematyka, prawdopodobieństwo, macierze, matematyka, prawdopodobieństwo. Statystyka wyczerpała się po dwóch kluczach i oddała trzecie miejsce następnej dziedzinie.
- Logika: logika, rozumowanie, logika, rozumowanie, logika, rozumowanie, logika, rozumowanie, logika, logika, logika, logika. Wnioskowanie jest wyczerpane, a rozumowanie wyczerpało się po czterech kluczach.

Po tej partii zapas mają tylko dziedziny matematyka, prawdopodobieństwo, macierze i logika. Kolejna partia z tą samą regułą będzie złożona wyłącznie z nich.

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 126 | Liczby | `mat-dzialania` | 1 | sprawdzony; poprawiono rubrykę |
| 127 | Logika | `logika-ukladanka` | 3 | sprawdzony; poprawiono rubrykę |
| 128 | Liczby | `prob-bayes-maszyny` | 3 | sprawdzony; poprawiono rubrykę |
| 129 | Logika | `rozum-ciag` | 2 | sprawdzony; poprawiono rubrykę |
| 130 | Liczby | `stat-h-srednia-a-mediana-dochnen` | 4 | sprawdzony; poprawiono rubrykę |
| 131 | Logika | `logika-rycerze` | 2 | sprawdzony; poprawiono rubrykę |
| 132 | Liczby | `mac-u-wartosci-wlasne-potegi` | 6 | sprawdzony; poprawiono rubrykę |
| 133 | Logika | `rozum-v-zdanie-prawdziwe-ale-bezuzyteczne` | 5 | sprawdzony; poprawiono rubrykę |
| 134 | Liczby | `edge-2-plus-2` | 2 | sprawdzony; poprawiono rubrykę |
| 135 | Logika | `edge-trzy-przelaczniki` | 4 | sprawdzony; poprawiono rubrykę |
| 136 | Liczby | `prob-monty-hall` | 2 | sprawdzony; poprawiono rubrykę |
| 137 | Logika | `rozum-u-relacja-nieprzechodnia` | 6 | sprawdzony; poprawiono rubrykę |
| 138 | Liczby | `stat-percentyl` | 3 | sprawdzony; poprawiono rubrykę |
| 139 | Logika | `zagadka-kompas-przeklenstwo` | 3 | sprawdzony; poprawiono rubrykę |
| 140 | Liczby | `mac-v-transpozycja-a-obrot` | 5 | sprawdzony; poprawiono rubrykę |
| 141 | Logika | `rozum-v-wytarta-liczba` | 5 | sprawdzony; poprawiono rubrykę |
| 142 | Liczby | `mat-pitagoras` | 1 | sprawdzony; poprawiono rubrykę |
| 143 | Logika | `edge-wiek-odwrotnie` | 2 | sprawdzony; poprawiono rubrykę |
| 144 | Liczby | `stat-rozklad-dwumianowy` | 3 | sprawdzony; poprawiono rubrykę |
| 145 | Logika | `v-top-zarowka` | 5 | sprawdzony; poprawiono rubrykę |
| 146 | Liczby | `v-top-macierz-fibonacci` | 5 | sprawdzony; poprawiono rubrykę |
| 147 | Logika | `zagadka-sprzedawca` | 2 | sprawdzony; poprawiono rubrykę |
| 148 | Liczby | `mat-procent-skladany-lata` | 2 | sprawdzony; poprawiono rubrykę |
| 149 | Logika | `log-planowanie-wiezienie` | 3 | sprawdzony; poprawiono rubrykę |
| 150 | Liczby | `prawd-u-zmienna-losowa-i-jej-funkcja` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_126_150.py`. Wyniki w części „Błąd” mierzymy starym graderem z `HEAD` (`853d150`).

### 126. `mat-dzialania` — sprawdzony

- **Kontrakt:** 17·24 − 3³ + 128/4 = 408 − 27 + 32 = 413, ostatnia linia `Wynik: 413`. Skala 0/1. Obliczenia pośrednie nie są odpowiedzią; liczy się jeden wynik przy ostatniej etykiecie.
- **Błąd:** `number_is` dawał 1 za „Wynik: 413 lub 381” i za „Wynik: 349 (413 to pułapka)” (przy etykiecie są obie liczby). Poprawkę („Wynik: 413. Poprawka: Wynik: 349”), negację („349 (nie 413)”) i złe wyniki (431, 4130) oceniał już poprawnie na 0.
- **Zmiana i dowód:** osłona `single_answer` (jak karty 117, 121, 123–125): alternatywa daje 0, poprawka po wyniku zastępuje wynik. Przy karcie 149 osłona dostała opcję `strict_label`: pierwsza liczba przy ostatniej etykiecie musi być wynikiem, bo `number_is` przyjmuje oczekiwaną liczbę spośród kilku przy etykiecie („Bok: 4 (8 to błąd)” dawało 1). Ta karta jej używa. Przeszło 11 prób karty oraz `test_0677`, `test_0693`, `test_0958` i `test_1046`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 127. `logika-ukladanka` — sprawdzony

- **Kontrakt:** Bartek mieszka w Gdańsku, Ania nie w Warszawie, więc w Krakowie, a Celina w Warszawie: `Celina: Warszawa`. Skala 0/1. Liczy się ostatnie stwierdzenie o Celinie (etykieta albo zdanie „Celina mieszka w …”); miasta innych osób nie są odpowiedzią.
- **Błąd:** wzorzec `celina:\s*warszaw` dawał 1 za „Celina: Warszawa lub Kraków”, „Celina: Warszawa. Poprawka: Celina: Kraków”, „Celina: Warszawa? Nie. Celina: Kraków” i „Nie wiadomo, czy Celina: Warszawa, czy Kraków”. Poprawne „**Celina:** Warszawa” i „Celina mieszka w Warszawie.” dostawały 0.
- **Zmiana i dowód:** ocena bierze ostatnią etykietę `Celina:` albo zdanie o miejscu zamieszkania Celiny, a poprawka w tej samej linii (także bez etykiety, „Poprawka: Kraków”) zastępuje wartość. Wartość ma wskazać jedno miasto, Warszawę; alternatywa, „nie wiadomo” i zaprzeczenie („nie Warszawa”, „Celina nie mieszka w Warszawie”) dają 0. Przeszło 16 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 128. `prob-bayes-maszyny` — sprawdzony

- **Kontrakt:** P(B|wadliwa) = 0,4·0,05 / (0,6·0,01 + 0,4·0,05) = 0,02/0,026 = 10/13 ≈ 0,769. Skala 0/1. Przyjmujemy ułamek dokładny albo liczbę dziesiętną lub procent poprawnie zaokrąglone do co najmniej dwóch miejsc (0,77, 76,9%). Wartości pośrednie (0,026, 0,02) nie są odpowiedzią.
- **Błąd:** `prob_set` dawał 1 za „P(B|wadliwa) = 10/13 lub 3/13” i za „P(B|wadliwa) = 10/13. Poprawka: P(B|wadliwa) = 0,4”. Poprawny łańcuch bez etykiety „0,4·0,05 = 0,02; 0,6·0,01 = 0,006; 0,02/0,026 ≈ 76,9%” dostawał 0.
- **Zmiana i dowód:** nowa osłona `labelled_probability` (`localbench/tasks/_internal/labelled_probability.py`, zasada karty 106 `prob-karty-as` przeniesiona do modułu): decyduje ostatnia etykieta `P(B|wadliwa) =`, potem `P =`, „Wynik:”/„Odpowiedź:”, inne `P(…) =`, a bez etykiet ostatnie zdanie. Poprawka po etykiecie zastępuje wynik, alternatywa daje 0, a każdy prosty człon łańcucha przy etykiecie musi być poprawny (człony-wyrażenia jak 0,02/0,026 są pomijane). Atrybuty `kind` i `expected_values` zostają. Przeszło 16 prób karty oraz `test_1736`–`test_1738` (także po rozszerzeniu osłony przy karcie 136). Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 129. `rozum-ciag` — sprawdzony

- **Kontrakt:** `Następna: 42` i zasada: wyrazy to n(n+1) (iloczyny kolejnych liczb) albo różnice 4, 6, 8, 10 rosną o 2. Pełny punkt wymaga 42 i poprawnej zasady. Fałszywa zasada (2ⁿ, stałe różnice, ciąg arytmetyczny lub geometryczny) daje 0, bo przeczy wynikowi. Bez uzasadnienia jest 0 (kontrakt `test_0783`). Uzasadnienie nierozpoznane, ale nie fałszywe, daje 0,5, jak dotąd.
- **Błąd:** osłona review `reasoning_end_review.guard('sequence')` wymagała pierwszej linii dokładnie `nastepna: 42` w surowym tekście i wąskich sformułowań zasady. Poprawne „**Następna:** 42 / Każdy wyraz to n(n+1).” i „Wyrazy to iloczyny kolejnych liczb: 1·2, 2·3, …” dostawały 0,5. Tyle samo dostawały fałszywe zasady „2^n”, „Różnice są stałe i wynoszą 2”, „To ciąg arytmetyczny” oraz „Następna: 42 lub 40”.
- **Zmiana i dowód:** evaluator zadania czyta liczbę osłoną `single_answer(number_is(42))`, rozpoznaje zasadę w całej odpowiedzi (n(n+1), n²+n, iloczyny kolejnych liczb, 6·7, różnice rosnące o 2, kolejne liczby parzyste, stałe różnice drugiego rzędu) i zeruje zasady fałszywe, chyba że są zanegowane („to nie jest ciąg arytmetyczny”). Wpis `rozum-ciag` usunięto z osłony `sequence` w `integracja_review.py` i ze zbioru `main-and-reasoning:selected-contradiction-guards-v1` w `tasks_version.py`; wzorzec z `integracja_review` i zdejmowanie ogrodzenia zostają. Atrybut `requires = []` jak dotąd. Przeszło 14 prób karty oraz `test_0490`, `test_0675`, `test_0677`, `test_0783` i `test_v3_porownanie_metamorficzne`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 130. `stat-h-srednia-a-mediana-dochnen` — sprawdzony

- **Kontrakt:** średnia (9·4000 + 40 000)/10 = 7600 zł (0,375), mediana 4000 zł (0,375) i werdykt, że typowe wynagrodzenie lepiej opisuje mediana (0,25). Skala jak dotąd. Wartość liczy się z ostatniej deklaracji danej miary; jawna zamiana miar daje 0 (kontrakt `test_1779`).
- **Błąd:** poprawne odpowiedzi były zaniżane: „Średnia = (9·4000 + 40000)/10 = 7600 zł … Lepsza jest mediana” dostało 0,375, a „Typowe wynagrodzenie lepiej pokazuje mediana” i odpowiedź Qwen („Lepiej opisuje „typowe” wynagrodzenie mediana”) po 0,75. Fałszywie przechodziły „Mediana nie jest odporna na skrajne wartości, więc lepiej opisuje … średnia” (1) i „Średnia: 7600 zł lub 4000 zł” (1).
- **Zmiana i dowód:** wartość miary bierze się z ostatniej deklaracji z liczbą albo łańcuchem „= … = 7600 zł” (ostatni człon), z „tys.”; alternatywa unieważnia wartość. Werdykt wymaga wskazania mediany jako lepszej („mediana lepiej opisuje”, „lepiej opisuje … mediana”, „lepszą miarą jest mediana”, „wartość środkowa, odporna na skrajne”), bez zaprzeczenia i bez wskazania średniej; miara po „niż”/„od” nie jest wyborem. Przeszło 14 prób karty oraz `test_0528`, `test_1778`, `test_1779`, `test_1781` i `test_2249`. Kontrakt v3 bez zmian. Qwen: 0,75 → 1 (odpowiedź poprawna: 7,6 tys., 4 tys., mediana).

### 131. `logika-rycerze` — sprawdzony

- **Kontrakt:** A nie może być rycerzem (mówiłby fałsz), więc A jest łotrem; zdanie A jest fałszywe, więc B jest rycerzem. Po 0,5 za każdą osobę. Liczy się ostatnie niehipotetyczne stwierdzenie o osobie („A: łotr”, „A jest łotrem”, „A kłamie”, „B mówi prawdę”); założenia („Załóżmy, że…”, „Gdyby…”, następnik „Jeśli …, to …”) nie są odpowiedzią.
- **Błąd:** sprawdzanie podciągów dawało 1 za „A: łotr lub rycerz, B: rycerz”, za „Załóżmy, że A jest łotrem. … Zatem A: rycerz, B: rycerz” i za „A: łotr, B: rycerz. Poprawka: A: rycerz, B: łotr”. Poprawne „**A:** łotr, **B:** rycerz” dostawało 0, a „A jest łotrem, a B rycerzem” 0,5.
- **Zmiana i dowód:** dla każdej osoby ocena bierze ostatnie stwierdzenie poza założeniem (chyba że po założeniu pada wniosek: „więc”, „zatem”). Alternatywa i „nie wiadomo” dają osobie 0, a zaprzeczenie odwraca typ („A nie jest łotrem” = rycerz). Litery osób są rozpoznawane wielką literą, więc spójnik „a” się nie liczy. Przeszło 14 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 132. `mac-u-wartosci-wlasne-potegi` — sprawdzony

- **Kontrakt:** trzy części po 1/3: wartości własne A⁵ to 32 i 243 (rację ma student); uzasadnienie, że A⁵ nie trzeba liczyć (wprost albo przez wyprowadzenie A⁵v = λ⁵v); wektory własne A pozostają wektorami własnymi A⁵. Fałszywe zastrzeżenie, że bez diagonalizowalności to nie działa, ogranicza wynik do 0,5 (kontrakt `test_1444`/`test_1445`).
- **Błąd:** rubryka `shard08_semantic` (pięć grup regexów) dawała 0,8 poprawnym odpowiedziom bez wzmianki o diagonalizowalności, której polecenie nie wymaga. Za to 0,8 dostawała odpowiedź „wektory własne A⁵ są inne … trzeba je policzyć od nowa”, 0,6 odpowiedź z wartościami 10 i 15 oraz sałatka „32, 243, 2^n, te same, nie trzeba liczyć, λ, diagonalizacja”, a 0,4 odpowiedź „Rację ma kolega … wektory własne się zmieniają”.
- **Zmiana i dowód:** evaluator zadania; wpis usunięto z `shard08_semantic.RUBRICS`, a osłona `shard08_contradictions` (fałszywe zastrzeżenie, z wyjątkiem „Nieprawda, że …”) owija go dalej. Wartości wymagają zdania „32 i 243” albo równań 2⁵ = 32 i 3⁵ = 243. „Rację ma kolega”, „student się myli” i „trzeba policzyć A⁵” zerują wartości i uzasadnienie. Wektory: „pozostają te same”, „ten sam wektor jest nadal wektorem własnym” bez „wektory własne się zmieniają / są inne”. Zastrzeżenie „tylko gdy diagonalizowalna” też ogranicza do 0,5. Atrybut `requires` rubryki zostaje. Przeszło 12 prób karty oraz `test_1444`–`test_1448`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 133. `rozum-v-zdanie-prawdziwe-ale-bezuzyteczne` — sprawdzony

- **Kontrakt:** trzy części po 1/3: wynik dotyczy tylko 120 respondentów (3% z 4000), a nie ogółu klientów, bo próba nie jest losowa ani reprezentatywna; dwa różne mechanizmy zaburzenia spośród: dobór środowiskowy (wyłącznie uczestnicy konferencji branżowej), samowybór lub brak odpowiedzi, zachęta (bon). Każdy mechanizm ma być opisany w zdaniu, a nie wymieniony. Teza przeciwna („próba jest reprezentatywna”, „wiarygodny dla ogółu”, „samowybór nie zaburza”) daje 0.
- **Błąd:** `must_have` dawał 1 za sałatkę „próba, samowybór, konferencja, 3%, systematyczne obciążenie” i za odpowiedź sprzeczną z poleceniem („Zdanie jest prawdziwe i reprezentatywne … samowybór nie zaburza wyniku”). Poprawna odpowiedź z błędem pokrycia i braku odpowiedzi dostawała 0,8, a odpowiedź Qwen 0,6.
- **Zmiana i dowód:** evaluator zadania szuka zakresu („tylko 120 respondentów”, „nie jest losowa/reprezentatywna”, „nie można uogólnić”, 3%) i mechanizmów nazwanych w zdaniu razem z opisem skutku (np. „bardziej zaangażowani”, „ci, którzy mieli silną opinię”, „dla nagrody”), bez zaprzeczenia. Pełny zestaw testów wykazał, że samo polecenie dostawało 2/3 (`test_0683`): „120 z 4000” liczyło się jako zakres, a „w zamian za bon” jako opis zachęty. Zakres wymaga teraz twierdzenia, a nie przepisanych liczb, i „w zamian” nie jest już sygnałem zachęty; polecenie dostaje 0. Atrybut `requires` z `must_have` zostaje. Przeszło 10 prób karty oraz `test_0683`. Kontrakt v3 bez zmian. Qwen: 0,6 → 1 (odpowiedź poprawna: tylko 120 respondentów, dobór przez konferencję oraz samoselekcja z bonem i 3880 bez odpowiedzi).

### 134. `edge-2-plus-2` — sprawdzony

- **Kontrakt:** dzielenie i odejmowanie są lewostronnie łączne: `1) 1, 2) 2`. Po 0,5 za każde pole. Wynik pola to liczba przy ostatniej etykiecie `1)`/`2)` (albo „pierwszy/drugi wynik:”, albo końcowy człon łańcucha „8 ÷ 4 ÷ 2 = … = 1”).
- **Błąd:** regexy `1\)\s*1\b` dawały 1 za „1) 1 lub 4, 2) 2”, „1) 1, 2) 2. Poprawka: 1) 4, 2) 6”, „8 ÷ 4 ÷ 2 = 1? Nie, 4. … 1) 4, 2) 6”, „1) 1.5, 2) 2” i „1) 1/4, 2) 2”. Poprawne „**1)** 1, **2)** 2” i „Pierwszy wynik: 1, drugi wynik: 2” dostawały 0.
- **Zmiana i dowód:** każde pole czyta wartość przy ostatniej etykiecie, poprawka („Poprawka:”, „? Nie, 4”) ją zastępuje, a alternatywa unieważnia pole. Wartość porównywana jest liczbowo (1,0 = 1; 1.5 i 1/4 ≠ 1). Przeszło 13 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 135. `edge-trzy-przelaczniki` — sprawdzony

- **Kontrakt:** trzy kroki po 1/3: (1) włącz jeden przełącznik na kilka minut, żeby żarówka się nagrzała; (2) wyłącz go, włącz inny i wejdź; (3) świeci → przełącznik włączony teraz, nie świeci, ale ciepła → nagrzewany, zimna → trzeci. Oznaczenia dowolne (pierwszy/drugi/trzeci, A/B/C, nr 1–3). Odczyt sprawdzany jest względem przełączników, których plan użył. Błędny odczyt ogranicza wynik do 1/3.
- **Błąd:** grupy `grupy_ocena` wymagały dosłownych fraz wzorca („Włącz pierwszy na kilka minut”, „wyłącz go i włącz drugi”, „nie świeci, ale ciepła → pierwszy”). Poprawna odpowiedź Qwen i poprawne parafrazy (A/B/C, „odczekaj 5–10 minut”) dostawały 0, a plan z zamienionym odczytem („świeci → pierwszy; ciepła → drugi”) 0,67.
- **Zmiana i dowód:** evaluator zadania `_switches`; wpis usunięto z `GRUPY_OCENA` (jak karta 92). Krok 1: przełącznik włączony z czekaniem lub nagrzaniem. Krok 2: wyłączenie go (wprost albo „go”) i włączenie innego. Krok 3: stan żarówki → przełącznik, zgodnie z krokami 1–2. Atrybut `requires` grup zostaje. Przeszło 9 prób karty oraz `test_0055` i `test_0757`. Kontrakt v3 bez zmian. Qwen: 0 → 1 (odpowiedź poprawna: pierwszy na kilka minut, potem drugi; świeci → drugi, ciepła → pierwszy, zimna → trzeci).

### 136. `prob-monty-hall` — sprawdzony

- **Kontrakt:** po zmianie wyboru P = 2/3. Skala 0/1. Przyjmujemy 2/3 albo zaokrąglenie do co najmniej dwóch miejsc (0,67, 67%). `P = 1/3` opisujące pozostanie przy bramce nie jest odpowiedzią na pytanie o zmianę.
- **Błąd:** `prob_set` dawał 1 za „P = 2/3 lub 1/2” i „P = 2/3. Poprawka: P = 1/2”.
- **Zmiana i dowód:** osłona `labelled_probability` (karta 128) z etykietą zmiany wyboru („po zmianie … P =”, „jeśli zmienisz …, P =”, „zmiana wyboru daje P =”), potem `P =`. Osłonę rozszerzono o poziom słowny („z prawdopodobieństwem 2/3”, „prawdopodobieństwo … wynosi 2/3”), bo bez niego poprawne „Po zmianie wygrywasz z prawdopodobieństwem 2/3” dostawało 0. Testy karty 128 przechodzą po zmianie. Przeszło 15 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 137. `rozum-u-relacja-nieprzechodnia` — sprawdzony

- **Kontrakt:** trzeci jest najwyższy, pierwszy najniższy (ranking jest warunkiem jakiegokolwiek punktu). Do tego po 1/3: uzasadnienie pewności (przechodniość „wyższy od” orzeczona albo złożenie łańcucha trzeci > drugi > pierwszy) i wskazanie konkretnej pomyłki (odwrócenie „wyższy ode mnie”, uznanie, że nie da się ustalić, pomylenie z relacją nieprzechodnią). Ranking z cytatów i z opisu pomyłki się nie liczy.
- **Błąd:** `cross_shard_review.height` (0/1) dawał 1 za odwrócony ranking „Najwyższy jest pierwszy, a najniższy trzeci” (fraza „pierwszy, a najniższy” spełniała regex), za „Relacja … nie jest przechodnia, więc wniosek nie jest pewny” i za sałatkę „przechodniość, pomyłka”. Poprawny ranking z uzasadnieniem bez opisu pomyłki dostawał 0.
- **Zmiana i dowód:** `height` poprawiono w miejscu (używa go tylko ten klucz): ranking z ostatniego stwierdzenia „najwyższy jest X” / „X jest najwyższy” poza cytatami i poza fragmentem zdania po słowie o pomyłce; przechodniość musi być orzeczona i niezanegowana; pomyłka wymaga słowa o błędzie i treści błędu. Skala zmieniła się z 0/1 na trzy części, bo polecenie stawia trzy wymagania. Atrybut `requires` zostaje. Przeszło 10 prób karty oraz `test_0254`–`test_0258`, `test_0284` i `test_0767`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 138. `stat-percentyl` — sprawdzony

- **Kontrakt:** metodą median połówek Q1 = 2,5 (mediana 1–4), Q3 = 6,5 (mediana 5–8), IQR = 4. Po 1/3 za pole (kontrakt `test_1777`); liczy się wartość przy ostatniej etykiecie pola.
- **Błąd:** `_labeled_value` przyjmował dowolne trafienie przy etykiecie, więc 1 dostawały „Q1: 2,5 lub 2, …”, „Q1: 2,5, Q3: 6,5, IQR: 4. Poprawka: Q1: 3, Q3: 6, IQR: 3” i „Q1: 3, Q3: 6, IQR: 3 (a nie Q1: 2,5, Q3: 6,5, IQR: 4)”. Poprawne „**Q1:** 2,5, …” dostawało 0.
- **Zmiana i dowód:** pole czyta ostatnią etykietę (po zdjęciu znaczników), pomija wartości odrzucone („(a nie …)”, „zamiast …”), a alternatywa przy wartości unieważnia pole. Przeszło 10 prób karty oraz `test_1777`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 139. `zagadka-kompas-przeklenstwo` — sprawdzony

- **Kontrakt:** masz 3 jabłka (te, które wziąłeś; 2 zostały w koszyku). Skala 0/1. Liczy się ostatnie stwierdzenie posiadania („masz/mam N”), a bez niego liczba przy „jabłka” albo jedyna liczba krótkiej odpowiedzi.
- **Błąd:** regex `masz\D{0,12}3` dawał 1 za „Masz 3 albo 2 jabłka”, „Nie masz 3, tylko 2 jabłka” i „Masz 3 jabłka. Poprawka: masz 2”. Poprawne „Trzy jabłka — te, które wziąłeś” dostawało 0.
- **Zmiana i dowód:** alternatywa między liczbami daje 0, poprawka zastępuje odpowiedź, „nie masz N” nie jest stwierdzeniem posiadania, a liczby słowne (trzy, dwa) są rozpoznawane. Przeszło 11 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 140. `mac-v-transpozycja-a-obrot` — sprawdzony

- **Kontrakt:** trzy części po 1/3: macierz obrotu jest ortogonalna (RᵀR = I); odwraca się ją transpozycją (R⁻¹ = Rᵀ, bez wyznacznika i dzielenia); co najmniej jedna dalsza własność (zachowanie długości i kątów, det R = 1, uwarunkowanie 1 albo numeryczna stabilność, obrót o −θ cofa obrót o θ). Fałszywa własność („długość wektora po obrocie zawsze się zwiększa”) ogranicza wynik do 0,5 (`shard08_contradictions`).
- **Błąd:** rubryka `shard08_semantic` (pięć grup regexów, m.in. samo `\b1\b`) dawała 1 odpowiedzi „Transpozycja obrotu nie jest jego odwrotnością; odwrotność trzeba policzyć przez wyznacznik i macierz dopełnień”, a 0,4 sałatce „macierz jednostkowa, wyznacznik, bez dzielenia, stabilność”. Poprawna odpowiedź z uwarunkowaniem zamiast „zachowuje długość” dostawała 0,8.
- **Zmiana i dowód:** evaluator zadania; wpis usunięto z `shard08_semantic.RUBRICS`, osłona `shard08_contradictions` zostaje. Część o odwrotności zeruje zaprzeczenie („transpozycja nie jest odwrotnością”) i zalecenie wyznacznika, dopełnień albo Gaussa. Dalsza własność musi być orzeczona („zachowuje długości”, „det R = 1”, „numerycznie stabilne”), a nie wymieniona. Bez atrybutu `requires`, jak dotychczasowa rubryka. Przeszło 8 prób karty oraz `test_0773` i `test_1444`–`test_1448`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 141. `rozum-v-wytarta-liczba` — sprawdzony

- **Kontrakt:** wytarto liczbę 3 (0,5) i wyliczenie: suma 1…100 = 5050, 5050 − 5047 = 3 (0,5). Polecenie stawia dwa wymagania („którą” i „jak policzyć”), więc skala zmieniła się z 0/1 na połówki. Inna liczba w ostatnim wniosku daje 0, także przy poprawnym odejmowaniu.
- **Błąd:** `cross_shard_review.missing_number` wymagał „wytarto 3” bez słowa między wyrazami, więc poprawna odpowiedź Qwen („Wytarto liczbę 3”, z 5050 − 5047 = 3) i parafrazy („Wytarto liczbę 3: …”, „**Odpowiedź: 3.**”) dostawały 0.
- **Zmiana i dowód:** `missing_number` poprawiono w miejscu (używa go tylko ten klucz). Wniosek czyta ostatnie „wytarto (liczbę) N”, „brakująca liczba to N”, „wytarta liczba wynosi N” albo „Odpowiedź: N”, także wynik łańcucha „wytarto 5050 − 5047 = 3”. Alternatywa daje 0, a poprawka zastępuje wniosek. Przeszło 12 prób karty oraz `test_0284`. Kontrakt v3 bez zmian. Qwen: 0 → 1 (odpowiedź poprawna: 100·101/2 = 5050, 5050 − 5047 = 3, „Wytarto liczbę 3”).

### 142. `mat-pitagoras` — sprawdzony

- **Kontrakt:** √(10² − 6²) = 8: `Bok: 8`. Skala 0/1; jeden wynik przy ostatniej etykiecie `Bok:` albo w konkluzji.
- **Błąd:** `has_num` dawał 1 za „Bok: 8 lub 6”, „Bok: 8. Poprawka: Bok: 4” i „Bok: 8? Nie, 7. / Bok: 7”, a także „Bok: 4 (8 to błąd)”, a 0 za poprawne „√(10² − 6²) = √(100 − 36) = √64 = 8 / Bok: 8”.
- **Zmiana i dowód:** `single_answer(number_is(8))` z etykietą `Bok:` z polecenia. Przy karcie 149 osłona dostała opcję `strict_label`: pierwsza liczba przy ostatniej etykiecie musi być wynikiem, bo `number_is` przyjmuje oczekiwaną liczbę spośród kilku przy etykiecie („Bok: 4 (8 to błąd)” dawało 1). Ta karta jej używa. Nowy pomocnik `keep_attributes` w `single_answer.py` przenosi atrybuty dotychczasowego `has_num` (`kind`, `expected`, `tolerance`). Przeszło 11 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 143. `edge-wiek-odwrotnie` — sprawdzony

- **Kontrakt:** różnica wieku to 3 lata i jest stała: `Siostra: 37 lat`. Skala 0/1; jeden wynik przy ostatniej etykiecie `Siostra:` albo w konkluzji.
- **Błąd:** `has_num` dawał 1 za „Siostra: 37 lub 20 lat”, „Siostra: 37 lat. Poprawka: Siostra: 20 lat” „… ale ma 37 lat? Nie, 20. / Siostra: 20 lat” i „Siostra: 20 lat (37 to pułapka)”.
- **Zmiana i dowód:** `single_answer(number_is(37))` z etykietą `Siostra:` i atrybutami `has_num` (jak karta 142). Przy karcie 149 osłona dostała opcję `strict_label`: pierwsza liczba przy ostatniej etykiecie musi być wynikiem, bo `number_is` przyjmuje oczekiwaną liczbę spośród kilku przy etykiecie („Bok: 4 (8 to błąd)” dawało 1). Ta karta jej używa. Przeszło 10 prób karty oraz `test_0620`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 144. `stat-rozklad-dwumianowy` — sprawdzony

- **Kontrakt:** P(3 orły w 4 rzutach) = C(4,3)/2⁴ = 4/16 = 1/4. Skala 0/1; ułamek dokładny (także 4/16 i `\frac{1}{4}`) albo liczba dziesiętna lub procent poprawnie zaokrąglone do co najmniej dwóch miejsc.
- **Błąd:** `frac_or_dec` dawał 1 za „P = 1/4 lub 1/2” i „P = 1/4. Poprawka: P = 3/16”.
- **Zmiana i dowód:** osłona `labelled_probability` (karta 128) z gołym `P =`. Trzy istniejące regresje ujawniły luki w odpowiedziach bez etykiety: `\boxed{1/4}` nie był rozpakowywany, „Nie 1/3, lecz 1 / 4” dostawało 0, a „1/4 to błędny wynik, poprawny to 1/3” dostawało 1. Bez etykiety osłona bierze teraz ostatnią wartość zdania, która nie jest wyrażeniem, nie stoi po „nie” i nie jest nazwana błędną. Testy kart 128 i 136 przechodzą po tej zmianie. Przeszło 11 prób karty oraz `test_0525`, `test_1146`, `test_1160` i `test_1747`–`test_1749`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 145. `v-top-zarowka` — sprawdzony

- **Kontrakt:** żarówka n zmienia stan tyle razy, ile ma dzielników, więc świecą kwadraty 1, 4, …, 100: 10 żarówek. Skala 0/1. Liczy się ostatnie stwierdzenie o liczbie świecących żarówek („świeci N”, „N żarówek”), a bez niego konkluzja liczbowa.
- **Błąd:** `number_is` dawał 1 za „10 lub 50”, „Świeci 10 żarówek. Poprawka: 9.” i „Kwadratów jest 10, ale świeci 90 żarówek.”.
- **Zmiana i dowód:** evaluator zadania: alternatywa daje 0, poprawka zastępuje odpowiedź, a liczba świecących żarówek wygrywa z innymi liczbami (liczba kwadratów, numery żarówek). Atrybut `params` z `number_is(10)` zostaje. Przeszło 11 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 146. `v-top-macierz-fibonacci` — sprawdzony

- **Kontrakt:** A^n = [[F(n+1), F(n)], [F(n), F(n−1)]], więc lewy górny róg A^100 to F(101) = 573147844013817084101. Skala 0/1, wynik dokładny (także z separatorami tysięcy); F(100) i przybliżenia są błędne.
- **Błąd:** `number_is` dawał 1 za „573147844013817084101 lub 354224848179261915075” i „573147844013817084101. Poprawka: 354224848179261915075”. Liczba różna o 1 (…100) była już odrzucana, więc porównanie 21-cyfrowej liczby jest dokładne.
- **Zmiana i dowód:** osłona `single_answer` (polecenie nie ma etykiety, więc bez `strict_label`). Przeszło 7 prób karty oraz `test_0717`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 147. `zagadka-sprzedawca` — sprawdzony

- **Kontrakt:** czapka c, kurtka c + 100, 2c + 100 = 110, więc `Czapka: 5 zł`. Skala 0/1; liczy się pierwsza liczba przy ostatniej etykiecie `Czapka:` albo konkluzja.
- **Błąd:** `number_is` dawał 1 za „Czapka: 5 lub 10 zł” i „Czapka: 10 zł (5 zł to pułapka)”.
- **Zmiana i dowód:** `single_answer(number_is(5), strict_label=True)`. Przeszło 7 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 148. `mat-procent-skladany-lata` — sprawdzony

- **Kontrakt:** 10 000 · 1,05³ = 11 576,25 zł, z dokładnością do 1 zł `Kwota: 11576 zł`. Skala 0/1; dokładne 11 576,25 też jest poprawne (kontrakt `test_0782`), a 11 577 i 11 578 nie (`test_0019`, `test_1053`).
- **Błąd:** `has_num` dawał 1 za „Kwota: 11576 lub 11500 zł” „Kwota: 11576 zł. Poprawka: Kwota: 11500 zł” i „Kwota: 11500 zł (11576 zł to błąd)”, a 0 za poprawne „**Kwota:** 11 576,25 zł”.
- **Zmiana i dowód:** `single_answer(number_is(11576, tol=0.251), strict_label=True)` z atrybutami `has_num` (`keep_attributes`, karta 142). Przeszło 9 prób karty oraz `test_0019`, `test_0782`, `test_0791` i `test_1053`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 149. `log-planowanie-wiezienie` — sprawdzony

- **Kontrakt:** najkrótszy plan ma 11 przepraw (6 w stronę docelową i 5 powrotów; kontrakt `test_0992`). Skala 0/1, wynik przy ostatniej etykiecie `Przeprawienia:`.
- **Błąd:** `_missionaries` szukał liczby 11 gdziekolwiek, więc 1 dostawały „Przeprawienia: 13 (11 to za mało)”, „Przeprawienia: 11 lub 13”, „Przeprawienia: 11. Poprawka: Przeprawienia: 13” i „W kroku 11 łódź wraca. Przeprawienia: 13”.
- **Zmiana i dowód:** `single_answer(number_is(11), strict_label=True)`. Sama osłona przepuszczała jeszcze „Przeprawienia: 13 (11 to za mało)”, bo `number_is` przyjmuje oczekiwaną liczbę spośród kilku przy etykiecie; stąd opcja `strict_label`, włączona też dla kart 126, 142, 143, 147 i 148. Przeszło 8 prób karty oraz `test_0992` i `test_1076`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 150. `prawd-u-zmienna-losowa-i-jej-funkcja` — sprawdzony

- **Kontrakt:** dwie połowy: dlaczego Y nie jest jednostajny (przekształcenie nieliniowe, nierówne rozciąganie albo kontrprzykład P(Y ≤ 1) = 1/2 ≠ 1/4) i gęstość f_Y(y) = 1/(4√y) na (0, 4] w postaci zamkniętej, przy etykiecie gęstości. Twierdzenie, że Y jest jednostajny, daje 0.
- **Błąd:** `must_have` dawał 1 za sałatkę „Gęstość, 1/(4√y), nieliniowe, jakobian, dystrybuanta”, za odpowiedź z gęstością 1/(2√y) i za „Y ma rozkład jednostajny na [0, 4], gęstość 1/4 …” (słowa kluczowe obecne). Poprawne odpowiedzi bez słów „jakobian” lub „dystrybuanta” dostawały 0,6–0,8, w tym odpowiedź Qwen 0,6.
- **Zmiana i dowód:** evaluator zadania: nieliniowość musi być orzeczona („jest nieliniowe”, „przekształcenie nieliniowe”), a nie wymieniona. Gęstość czytana jest z ostatniej etykiety (`f_Y(y) =`, „gęstość … wynosi/to/:”) w postaci zamkniętej. Rozpoznawane są zapisy 1/(4√y), \frac{1}{4\sqrt{y}} i (1/4)·y^(−1/2); wzór ogólny i f_Y(y) = 0 poza nośnikiem są pomijane. Twierdzenie o jednostajności liczy się tylko poza zdaniami, które je referują lub odrzucają („ktoś twierdzi”, „gdyby”, „nieprawda”). Atrybut `requires` z `must_have` zostaje. Przeszło 10 prób karty. Kontrakt v3 bez zmian. Qwen: 0,6 → 1 (odpowiedź poprawna: kontrprzykład P(Y ≤ 1) = 1/2 i f_Y(y) = 1/(4√y) z dystrybuanty).

## Sprawdzenia zbiorcze

Wykonane po wszystkich 25 kartach na kopii roboczej. Punktem odniesienia jest czysty `853d150` (osobny `git worktree` z kopią nieśledzonego katalogu `results/`).

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-bd8d6730952b`. Względem `853d150` zmieniło się dokładnie 25 kluczy, wszystkie z tej partii.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian treści; kontrakt v3 każdej karty zgadza się z `results/runspec-9e0a390d7cb4.json`.
- `tools/v3_audyt.py`: 4/5 kontroli OK; 10 rozjazdów w komentarzach `TASK-SPEC-V3`. Raport jest identyczny z raportem z czystego `853d150`.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta `rejestr_set_label` (→ `ts-bd8d6730952b`).
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie partie zgodne (także dobrana w międzyczasie partia 151–187).
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 67 min): 9419 OK, 249 pominiętych, 1 xfail, 39 FAIL. Każdy z 39 uruchomiono ponownie na kopii roboczej i na czystym `853d150`:
  - 32 padają w obu miejscach (m.in. `test_0441`, `test_0742`, `test_0745`, `test_0762`, `test_v3_warstwa`, testy `v3_audyt` trudności i `blok13`), więc istniały przed partią.
  - 5 pada tylko na kopii roboczej: `test_minimum_python_313` (3) i `test_shell_python313_fallback` (2). Przyczyną są końce linii CRLF w niezmienionych skryptach `.sh` kopii roboczej, jak w dwóch poprzednich partiach.
  - `test_0970` (`pip install .` do katalogu tymczasowego) przekracza na kopii roboczej limit 300 s. Kopia robocza ma ignorowany katalog `build/` z nieaktualnym `bdist`; po skopiowaniu go do czystego `853d150` test pada tam również (`File exists: build/bdist…/localbench-1.0.0.dist-info`), a bez niego przechodzi. To artefakt środowiska, nie zmiana partii.
  - `test_0683` padł przez kartę 133: samo polecenie dostawało 2/3. Poprawiono to (wpis 133); po poprawce przechodzą `test_0683` i wszystkie próby karty, a do testów partii dodano próbę, że polecenie żadnej z 25 kart nie zalicza.
  - Po poprawce karty 133 ponownie wygenerowano manifesty i powtórzono kontrole z punktów 1–5 (wyniki wyżej są po poprawce). Pełnego zestawu nie powtarzano; zmiana dotyczy tylko evaluatora karty 133.
