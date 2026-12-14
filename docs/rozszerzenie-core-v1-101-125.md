# Rozszerzenie `core-v1`: karty 101–125

Kontynuacja [kart 76–100](rozszerzenie-core-v1-76-100.md). **Postęp: 25/25 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 126–150](rozszerzenie-core-v1-126-150.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej i 100 z czterech poprzednich partii. Pozostało 852 kluczy; dziesięć z nich autor partii uznał przy doborze za bliskie duplikaty i pominął (niżej).

Z każdej grupy wybrano po pięć kluczy: po jednym z dziedzin w kolejności malejących kwot pierwszej partii (remis: kolejność z tamtej listy), cyklicznie, z pominięciem dziedzin wyczerpanych. W wykonaniu proporcja 7:3 z zaokrągleniem połowy w górę daje cztery zadania `code` i jedno `sql`, a brak `sql` uzupełnia `code` (reguła partii 76–100). Grupy bez wykonania obejmują tylko zadania tekstowe. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Nowa reguła tej partii: miejsca, których wyczerpana grupa nie zapełni, przechodzą po jednym na grupy z zapasem, w kolejności grup (Liczby, Logika, Język, Struktury, Wykonanie). Dodatkowy klucz grupy to następny w jej rotacji dziedzin. Ta sama procedura odtwarza dokładnie cztery poprzednie kolejki (`tools/dobor_rozszerzenia_rdzenia.py --sprawdz`), bo w nich żadna grupa nie była krótka. Przy doborze nie odczytywano odpowiedzi ani ocen; duplikaty oceniano po samych poleceniach.

Pominięcia i zastępstwa (decyzje autora partii, wpisy w `BLISKIE_DUPLIKATY`):

- `pl-v-imieslowy-okolicznikowy`: to samo zdanie „Idąc do sklepu, zaczęło padać” co kandydat pilotażu `pl-v-imieslow`.
- `stat-hard-1-bayes-medyczny`: ten sam test medyczny z czułością 99% i fałszywymi alarmami 5% co kandydat pilotażu `prob-bayes-test`. Różni się tylko częstością choroby.
- `en-h-preposition`: te same przyimki (depend on, good at, interested in) co kandydat pilotażu `en-collocations`.
- `en-u-register-shift`: nieformalny mail z „asap” przepisany na formalny, jak w kandydacie pilotażu `en-register`.
- `en-h-present-perfect-past`: błąd czasu przy „yesterday”, jak w karcie `en-grammar-tense`.
- `log-planowanie-hanoi`: minimalna liczba ruchów wieży Hanoi (2^n − 1), jak w karcie `u-top-python-hanoi`, tyle że jako tekst zamiast kodu.
- `zagadka-krzesla`: mucha między dwoma pociągami, jak karta 123 `rozum-pulapka-dwa-pociagi`, inne liczby (precedens: `rozum-zbiornik` w partii 76–100).
- `yaml-pulapka-tabulatory` (≈ `yaml-h-wciecie-tabulatorem`), `xml-h-cdata-a-encje` (≈ `xml-h-cdata-vs-escape`), `xml-v-przestrzenie-nazw-prefiks` (≈ `xml-h-namespaces`): bliskie duplikaty kart wcześniejszych partii.
- `csv-v-bom-na-poczatku`, `instr-u-wieloetapowe` i `rozum-zbiornik` pozostają pominięte jak w poprzednich partiach.

Braki i uzupełnienia (decyzja autora partii: uzupełnić z innych grup):

- Struktury: 4/5. JSON i CSV są wyczerpane, a YAML wyczerpał się po jednym kluczu (YAML, XML, XML, XML).
- Wykonanie: 3/5. Zostały trzy klucze `code` (kod, algorytmy, algorytmika) i żaden `sql`.
- Język: 4/5. Polski i instrukcje wyczerpały się po jednym kluczu, angielski po dwóch (angielski, polski, instrukcje, angielski).
- Cztery wolne miejsca przeszły po jednym, w dwóch rundach, na Liczby i Logikę, bo tylko te grupy mają zapas. Każda ma po siedem kart.
- Liczby: matematyka, prawdopodobieństwo, statystyka, macierze, matematyka, prawdopodobieństwo, statystyka.
- Logika: logika, rozumowanie, logika, rozumowanie, logika, rozumowanie, logika. Wnioskowanie jest wyczerpane.

Reguła jest w narzędziu i ma test `test_places_of_exhausted_groups_pass_one_by_one_to_groups_with_stock`. Pula tekstowych Struktur, Języka i całego Wykonania jest po tej partii pusta albo prawie pusta. Kolejne partie będą więc złożone niemal wyłącznie z Liczb i Logiki, chyba że autor zmieni regułę.

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 101 | Liczby | `mat-godzina` | 1 | sprawdzony; poprawiono rubrykę |
| 102 | Logika | `logika-u-zdanie-o-sobie` | 6 | sprawdzony; poprawiono rubrykę |
| 103 | Język | `en-v-gerund-infinitive` | 5 | sprawdzony; poprawiono rubrykę |
| 104 | Struktury | `yaml-h-wielolinijkowy-tekst` | 4 | sprawdzony; poprawiono rubrykę |
| 105 | Wykonanie | `kod-kafelki` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 106 | Liczby | `prob-karty-as` | 2 | sprawdzony; poprawiono rubrykę |
| 107 | Logika | `rozum-u-paradoks-ktory-nie-jest-paradoksem` | 6 | sprawdzony; poprawiono rubrykę |
| 108 | Język | `pl-u-imieslow-bierny` | 6 | sprawdzony; poprawiono rubrykę |
| 109 | Struktury | `xml-v-xpath-atrybut-tekst` | 5 | sprawdzony; poprawiono rubrykę |
| 110 | Wykonanie | `alg-dijkstra-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 111 | Liczby | `basic-mediana-3` | 1 | sprawdzony; poprawiono rubrykę |
| 112 | Logika | `logika-tabela-prawdy` | 2 | sprawdzony; poprawiono rubrykę |
| 113 | Język | `instrukcje-h-liczba-od-tylu` | 4 | sprawdzony; poprawiono rubrykę |
| 114 | Struktury | `xml-v-xpath-os-pulapka` | 5 | sprawdzony; poprawiono rubrykę |
| 115 | Wykonanie | `v-top-lcs-python` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 116 | Liczby | `mat-obrot` | 2 | sprawdzony; poprawiono rubrykę |
| 117 | Logika | `rozum-procenty` | 1 | sprawdzony; poprawiono rubrykę |
| 118 | Język | `en-v-modal-perfect` | 5 | sprawdzony; poprawiono rubrykę |
| 119 | Struktury | `xml-u-streaming-bardzo-duzy` | 6 | sprawdzony; poprawiono rubrykę |
| 120 | Liczby | `mat-h-spread-walutowy` | 4 | sprawdzony; poprawiono rubrykę |
| 121 | Logika | `zagadka-falszywa-moneta` | 3 | sprawdzony; poprawiono rubrykę |
| 122 | Liczby | `prawd-h-niezalezne-nie-rozaczne` | 4 | sprawdzony; poprawiono rubrykę |
| 123 | Logika | `rozum-pulapka-dwa-pociagi` | 5 | sprawdzony; poprawiono rubrykę |
| 124 | Liczby | `stat-hard-3-wartosc-oczekiwana` | 5 | sprawdzony; poprawiono rubrykę |
| 125 | Logika | `zagadka-slimaki` | 3 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_101_125.py`. Wyniki w części „Błąd” mierzymy starym graderem z `HEAD` (`9b588cf`).

### 101. `mat-godzina` — sprawdzony

- **Kontrakt:** jedna godzina przyjazdu w formacie 24-godzinnym: 17:35 (14:45 + 2 h 50 min). Skala 0/1. Godziny z polecenia (14:45, 2:50) i obliczenia pośrednie nie są odpowiedzią; odpowiedzią jest ostatnia niezanegowana godzina.
- **Błąd:** stary wzorzec `17[:. ]?35` w dowolnym miejscu dawał 1 za „17:35 lub 18:35”, „Nie 17:35, tylko 16:35”, „17:25 (a nie 17:35)”, „17:35. Korekta: 17:45” i „17:35 albo 17:25”.
- **Zmiana i dowód:** ocena bierze ostatnią godzinę spoza danych, pomija godziny poprzedzone „nie”/„zamiast”, a 17:35 podane jako jedna z alternatyw daje 0. Przechodzą obliczenia pośrednie („16:45 + 50 min = 17:35”) i „17:35 – nie 16:35”. Przeszło 14 prób karty oraz `test_0693` i `test_0958`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 102. `logika-u-zdanie-o-sobie` — sprawdzony

- **Kontrakt:** trzy pola: `Dla P: F`, `Dla F: P`, `Liczba zgodnych przypisań: 0`; wartości jako P/F, 1/0 albo słownie. Każdy przypadek 0,25. Liczba 0 daje 0,5, ale tylko razem z obu poprawnymi przypadkami, bo wynika z nich (zero przy przypadkach P→P, F→F jest sprzeczne z własnymi wartościami odpowiedzi).
- **Błąd:** stary parser odrzucał całą odpowiedź, gdy przed polami stała choć jedna linia wyjaśnienia (poprawna odpowiedź → 0). Wartość z kropką („F.”) dawała 0, a z dopiskiem („F (sprzeczność)”) 0,5. Odpowiedź „Dla P: P, Dla F: F, liczba 0” dostawała 0,5 za samą liczbę.
- **Zmiana i dowód:** pola są czytane z etykiet w dowolnym miejscu tekstu; liczy się pierwszy wyraz wartości, alternatywa („F lub P”, „0 (albo 1)”) unieważnia pole, a pole powtórzone z inną wartością (poprawka) się nie liczy. Przeszło 13 prób karty i istniejące regresje `test_0510`, `test_0511`, `test_0516`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 103. `en-v-gerund-infinitive` — sprawdzony

- **Kontrakt:** trzy części po 1/3: „I stopped smoking” = przestał palić; „I stopped to smoke” = zatrzymał się (przerwał coś), żeby zapalić; reguła dla podobnych czasowników (remember/forget/regret/try…) ze zmianą znaczenia między -ing a to + bezokolicznik. Zamienione znaczenia albo twierdzenie, że obie formy znaczą to samo, zerują odpowiedź.
- **Błąd:** lista słów kluczowych dawała 1 za zamienione znaczenia („stopped smoking = zatrzymałem się, aby zapalić”), za sałatkę „przestał zatrzymał się cel gerund infinitive remember” i za „Oba zdania znaczą to samo… wymienne”. Poprawna odpowiedź bez słów *gerund*/*infinitive* („Stop + -ing: przestać…; Stop + to: zatrzymać się w jakimś celu…”) dostawała 0,6.
- **Zmiana i dowód:** znaczenie jest wiązane z formą: w każdym zdaniu tekst należy do najbliższej wcześniejszej formy. Formie -ing przypisujemy zaprzestanie, a formie z „to” cel. Reguła wymaga czasownika z listy w zdaniu o znaczeniu albo pary przykładów („remember doing / remember to do”) i nazw obu form. Zostaje dotychczasowa straż `meaning_guards` dla *try*. Przeszło 9 prób karty i istniejące regresje `test_2270`, `test_2271`, `test_2272`. Kontrakt v3 bez zmian (`consistency`). Qwen: 1 → 1.

### 104. `yaml-h-wielolinijkowy-tekst` — sprawdzony

- **Kontrakt:** cztery części po 0,25: `|` zachowuje nowe linie, `>` zamienia pojedyncze nowe linie na spacje, `|` do skryptu, `>` do opisu. Własność albo zastosowanie przypisane niewłaściwemu zapisowi się nie liczy.
- **Błąd:** lista słów dawała 1 za zamienione zapisy („`>` zachowuje nowe linie… do skryptów, a `|` to złożenie… do prozy”), za sałatkę „nowe linie złożenie skrypt powłoki akapit” i za „Nie ma różnicy: oba zachowują nowe linie…”. Poprawna odpowiedź z „literal… dosłownie… łączy linie, zamieniając przejścia na spacje… do tekstu opisowego” dostawała 0, a „zostawia nowe linie… skleja wiersze spacjami” 0,5.
- **Zmiana i dowód:** zdania dzielimy na człony (przecinek, średnik, dwukropek, myślnik, „a”, „natomiast”). Człon bez symbolu należy do ostatniego symbolu w zdaniu, a przed pierwszym symbolem do następnego. Każdą własność sprawdzamy w tekście przypisanym danemu zapisowi; zaprzeczenia („nie zachowuje”) się nie liczą. Wzmianka o pustych liniach, które zachowują oba zapisy, nie odbiera punktu za `>`. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 11 prób karty i regresja `test_1098`. Kontrakt v3 bez zmian. Qwen: 0,5 → 1 (odpowiedź poprawna: literal/folded, opis → `>`, skrypt → `|`).

### 105. `kod-kafelki` — sprawdzony

- **Kontrakt:** `min_cost(costs)` zwraca minimalną sumę kosztów odwiedzonych stopni przy starcie z 0 lub 1 i krokach +1/+2; szczyt jest za ostatnim stopniem. Lista jednoelementowa jest niedookreślona: przy starcie ze stopnia 1 jest się od razu na szczycie (koszt 0), a stary test żądał 5. Ten przypadek usunięto; pustej listy test nie sprawdza.
- **Błąd:** kanoniczne rozwiązanie z `dp[n]` (szczyt jako indeks n) i wersja na kopii listy dostawały 0 wyłącznie przez `min_cost([5]) == 5`. Błędne warianty (start tylko z 0, zachłanny, wymóg stanięcia na ostatnim stopniu) stary test odrzucał już wcześniej.
- **Zmiana i dowód:** zamiast przypadku jednoelementowego są trzy asymetryczne listy (start z 1, ostatni skok z n−2, pojedyncze kroki w środku). Przeszło 7 prób karty w WSL, bez pominięć. Odrzucany jest też wariant ze skokiem o 3. Kontrakt v3 bez zmian. Qwen: 0 → 0 (zwraca koszt stanięcia na ostatnim stopniu, dla `[10, 15, 20]` daje 30).

### 106. `prob-karty-as` — sprawdzony

- **Kontrakt:** P(co najmniej jeden as) = 1 − C(48,2)/C(52,2) = 33/221. Skala 0/1. Przyjmujemy każdy równoważny ułamek (198/1326) i przybliżenie z co najmniej trzema miejscami (0,149; 14,9%). Rozstrzyga ostatnia etykieta `P =` z polecenia; bez niej ostatnie „Wynik:”/„Odpowiedź:”, potem `P(zdarzenie) =`, a w końcu sama liczba. Każdy prosty człon łańcucha przy etykiecie (`= 198/1326 = 33/221 ≈ 0,149`) musi się zgadzać.
- **Błąd:** wspólny `prob_set` dawał 1 za „P = 33/221 lub 2/13”, za „P = 33/221. Poprawka: P = 1/13” i za „1 − 188/221 = 33/221, to P = 188/221”, bo wystarczało mu wystąpienie 33/221 w treści.
- **Zmiana i dowód:** lokalny evaluator wiąże wynik z etykietą i odrzuca alternatywę przy niej. `P(brak asa) = 188/221` nie przesłania `P = 33/221`, a „P = 0,15” jest za grube. Atrybuty `expected_values` i `kind` przeniesiono z `prob_set`, więc kontrakt v3 się nie zmienia (`consistency`). Przeszło 19 prób karty i istniejące regresje `test_1179`, `test_1747`. Qwen: 1 → 1.

### 107. `rozum-u-paradoks-ktory-nie-jest-paradoksem` — sprawdzony

- **Kontrakt:** cztery części po 0,25: błąd tkwi w założeniu (średnia 4 s z godzin 9–15), nie w rachunku; typ: niereprezentatywna próba / błąd doboru / uogólnienie poza zakres; naprawa tego wniosku (pomiary z całej doby, ważenie ruchem); naprawa ogólna, której polecenie żąda („nie tylko w tym jednym wniosku”): procedura weryfikacji założeń i pochodzenia danych. Niepoparte twierdzenie o znanym kierunku zmiany średniej ogranicza wynik do 0,5, jak dotąd.
- **Błąd:** lista słów dawała 1 za „Błąd nie leży w założeniu ani w doborze próby; to nie jest uogólnienie ani obciążenie systematyczne…” i za sałatkę „założenie próba uogólnienie obciążenie weryfikacja”. Poprawna odpowiedź z „przesłanką”, „niereprezentatywną próbą (selection bias)” i ogólną regułą dostawała 0,4. Kontrola `sampling` w `reasoning_end_review` nie łapała „znany jest kierunek”, bo jej wzorzec `kierunk\w*` nie obejmuje mianownika „kierunek”.
- **Zmiana i dowód:** każda część musi być stwierdzona, nie zaprzeczona („nie leży w…”, „ani…”), w zdaniu z odpowiednim sygnałem (błąd / typ / naprawa / każdy-zawsze-proces). Nagłówek z dwukropkiem łączy się z następną linią. Wpis `sampling` usunięto z `integracja_review`; jego kontrola przeszła do evaluatora z poprawioną odmianą. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 9 prób karty i regresje modułów nakładek. Kontrakt v3 bez zmian. Qwen: 0,8 → 1 (odpowiedź poprawna: przesłanka, błąd selekcji, pomiary w innych porach, reguła „żadne wnioski bez opisu próby”).

### 108. `pl-u-imieslow-bierny` — sprawdzony

- **Kontrakt:** trzy części po 1/3: w „Drzwi zostały zamknięte” imiesłów jest częścią orzeczenia (strona bierna z „zostały”), w „Zamknięte drzwi skrzypiały” jest przydawką, oraz sposób sprawdzenia (pytanie „jakie drzwi?” / „co się stało?”, usunięcie wyrazu, zamiana na stronę czynną, obecność czasownika posiłkowego). Zamienione funkcje albo „ta sama funkcja w obu” zerują odpowiedź.
- **Błąd:** lista słów dawała 1 za zamienione funkcje („w pierwszym przydawka, w drugim część orzeczenia”), za sałatkę „imiesłów orzeczenie przydawka zostały” i za „w obu zdaniach ta sama funkcja przydawki”. Poprawne odpowiedzi bez słowa „imiesłów” dostawały 0,75.
- **Zmiana i dowód:** funkcja jest wiązana ze zdaniem: w każdym zdaniu odpowiedzi tekst należy do najbliższej wcześniejszej wzmianki o pierwszym albo drugim zdaniu. „Orzeczeniem jest «skrzypiały»” nie liczy się jako funkcja imiesłowu. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 7 prób karty. Kontrakt v3 bez zmian. Qwen: 0,75 → 1 (odpowiedź poprawna: orzeczenie bierne / przydawka, sprawdzenie pytaniem i stroną czynną).

### 109. `xml-v-xpath-atrybut-tekst` — sprawdzony

- **Kontrakt:** cztery części po 0,25: `//ksiazka/@id` zwraca węzły atrybutu `id`; `//ksiazka/text()` zwraca tylko bezpośrednie węzły tekstowe (bez tekstu potomków); pierwszy wynik jest pusty bez atrybutu `id` (albo bez elementów `ksiazka`); drugi przy samych podelementach. Uwaga o białych znakach jest dopuszczalna, nie wymagana.
- **Błąd:** nakładka `shard08_semantic` (sześć grup wzorców) dawała 0,83 za sałatkę „atrybut bezpośredni tekst podelement brak pusty białe znaki wcięcia” i 0,5 za odpowiedź z błędami w obu wyrażeniach („zwraca element id”, „cały tekst razem z potomkami”, „puste tylko przy pustym dokumencie”). Poprawna odpowiedź Qwen w formie listy dostawała 0,83.
- **Zmiana i dowód:** własności wiążemy z wyrażeniem. W zdaniu decyduje najbliższa wcześniejsza wzmianka (`@id`/„pierwsze”, `text()`/„drugie”), a zdanie bez wzmianki należy do ostatnio nazwanego wyrażenia (punkty listy). Twierdzenie o tekście potomków odbiera część `text()`. Wpis usunięto z `shard08_semantic.RUBRICS`; `literal_requires` nadal dopina `requires`, więc rodzaj weryfikatora się nie zmienia. Przeszło 9 prób karty i regresje modułów nakładek. Kontrakt v3 bez zmian. Qwen: 0,83 → 1 (odpowiedź poprawna, oba przypadki pustego wyniku).

### 110. `alg-dijkstra-kod` — sprawdzony

- **Kontrakt:** `dijkstra(graph, start)` zwraca słownik najkrótszych odległości tylko do osiągalnych wierzchołków; sąsiad bez własnego klucza jest wierzchołkiem. Etykiety mieszanych typów przy remisach wymaga istniejąca regresja `test_1229`.
- **Błąd:** stary test nie miał wierzchołka nieosiągalnego, więc wersja zwracająca wszystkie wierzchołki z `inf` dla nieosiągalnych dostawała 1, choć polecenie mówi „do wszystkich osiągalnych”. Odrzucał już oznaczanie odwiedzin przy wstawieniu do kolejki i BFS bez wag.
- **Zmiana i dowód:** dodano graf z nieosiągalnym kluczem i nieosiągalnym sąsiadem. Przeszło 5 prób karty w WSL, bez pominięć, oraz `test_1229`. Wersja z wielokrotną relaksacją (bez kopca) przechodzi, bo polecenie nie wymaga złożoności. Kontrakt v3 bez zmian. Qwen: 0 → 0 (`TypeError` przy porównaniu etykiet `str` i `int` w kopcu przy remisie).

### 111. `basic-mediana-3` — sprawdzony

- **Kontrakt:** mediana zbioru 2, 5, 9, 14 to (5 + 9)/2 = 7. Skala 0/1. Rozstrzyga ostatnia etykieta „Mediana:”, a bez niej odpowiedź złożona z samej liczby. Prosty człon rachunku przy etykiecie („(5 + 9) / 2 = 7”) i dopisek w nawiasie („7 (nie 7,5 – to średnia)”) są dozwolone.
- **Błąd:** `has_num` dawał 1 za „Mediana: 7 lub 5” i „Mediana: 7. Poprawka: Mediana: 8”. Poprawne „Mediana: (5 + 9) / 2 = 7” dostawało 0, bo 7 nie było pierwszą liczbą.
- **Zmiana i dowód:** lokalny evaluator czyta liczbę przy ostatniej etykiecie, odrzuca alternatywę i zaprzeczenie poza nawiasem. Atrybuty `expected`, `kind`, `tolerance` przeniesiono z `has_num` (kontrakt v3 `structured` bez zmian). Przeszło 12 prób karty i regresja `test_0780` („Mediana: 7.”). Qwen: 1 → 1.

### 112. `logika-tabela-prawdy` — sprawdzony

- **Kontrakt:** `Tautologia: tak` (0,5) i poprawne uzasadnienie (0,5): gdy p ∧ q prawdziwe, to p prawdziwe; albo implikacja jest fałszywa tylko przy prawdziwym poprzedniku i fałszywym następniku, co tu niemożliwe; albo wszystkie wiersze tabeli dają 1; albo przekształcenie do ¬p ∨ ¬q ∨ p. Uzasadnienie liczy się tylko przy werdykcie „tak”; „tak lub nie” to brak werdyktu. Wymogu jednego zdania nie egzekwujemy.
- **Błąd:** stary evaluator szukał „tak” w pierwszych 40 znakach i dowolnego z pięciu słów. Dawał 1 za „Tautologia: nie, tak naprawdę dla p = 0 implikacja jest fałszywa” i za „tak, bo p jest zawsze fałszywe”. Dawał 0,6 za „Tak, to tautologia? Nie – Tautologia: nie” i za „tak lub nie”. Poprawne uzasadnienie z tabeli prawdy („wszystkie cztery wiersze dają 1”) dostawało tylko 0,6.
- **Zmiana i dowód:** werdykt jest czytany z ostatniego pola „Tautologia:”; uzasadnienie musi pasować do jednego z czterech poprawnych schematów. Przeszło 10 prób karty. Kontrakt v3 bez zmian (`consistency`). Qwen: 1 → 1.

### 113. `instrukcje-h-liczba-od-tylu` — sprawdzony

- **Kontrakt:** słowa dłuższe niż 6 liter, od końca, małymi literami: dokładnie `werandzie`, `smaczny`. Separator nie jest określony, więc przecinek, spacja, nowa linia i punkty listy są równoważne. Oznaczenia Markdown i etykieta („Słowa:”) nie są treścią. Blok kodu odrzuca istniejąca regresja `test_1234`, co zachowano.
- **Błąd:** `fullmatch` na surowym tekście dawał 0 za „werandzie smaczny”, „werandzie⏎smaczny”, listę punktowaną, „**werandzie, smaczny**” i „Słowa: werandzie, smaczny”.
- **Zmiana i dowód:** porównujemy listę słów po zdjęciu oznaczeń; każde dodatkowe słowo, inna kolejność albo wielka litera daje 0. Przeszło 12 prób karty i regresje `test_1234`, `test_0773`, `test_0607`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 114. `xml-v-xpath-os-pulapka` — sprawdzony

- **Kontrakt:** cztery części po 0,25: a) `//item` zwraca jeden węzeł; b) `//` szuka na dowolnej głębokości, a `/doc/sec/sec/item` tylko pod dokładną ścieżką od korzenia; c) `//` kosztuje, bo przechodzi potomków (całe poddrzewo), i c) jest konieczne przy nieznanej lub zmiennej głębokości. Twierdzenie, że każda implementacja musi wykonać pełny skan, nadal ogranicza wynik do 0,5 (`shard08_contradictions`).
- **Błąd:** nakładka `shard08_semantic` wymagała słowa „indeks”, o które polecenie nie pyta. Poprawna odpowiedź bez niego dostawała 0,67, a odpowiedź Qwen 0,83. Sałatka „jeden item dowolna głębokość ścieżka indeks zależy” dostawała 1, a „a) 2 węzły…” 0,67.
- **Zmiana i dowód:** każda część jest czytana z własnego punktu a)/b)/c) (bez oznaczeń: z całości). Liczba węzłów nie bierze cyfr z wyrażeń XPath, a „nie ma różnicy” odbiera część b). Wpis usunięto z `shard08_semantic.RUBRICS`; nakładka sprzeczności i `literal_requires` zostają, więc rodzaj weryfikatora się nie zmienia. Przeszło 7 prób karty i regresje `test_1444`, `test_1445` oraz modułów nakładek. Kontrakt v3 bez zmian. Qwen: 0,83 → 1 (odpowiedź poprawna: 1 węzeł, dowolna głębokość vs dokładna ścieżka, przeszukanie drzewa, nieznana głębokość).

### 115. `v-top-lcs-python` — sprawdzony

- **Kontrakt:** `lcs(a, b)` zwraca długość najdłuższego wspólnego podciągu (kolejność znaków ma znaczenie) w czasie O(len(a)·len(b)) i wypisuje 4 dla `('AGGTAB', 'GXTXAYB')`.
- **Błąd:** sześć starych asercji przepuszczało `sum((Counter(a) & Counter(b)).values())`, które pomija kolejność. Przepuszczało też rekurencję wykładniczą bez pamięci, choć polecenie wymaga O(len(a)·len(b)).
- **Zmiana i dowód:** doszły `lcs('abc', 'cba') == 1`, `lcs('XMJYAUZ', 'MZJAWXU') == 4` i dwie pary napisów po 240–300 znaków. Wersja wierszowa i rekurencja z `lru_cache` przechodzą, wersja multizbiorowa i najdłuższy wspólny podciąg spójny odpadają. Rekurencja wykładnicza w próbie WSL kończy się `TIMEOUT po 60 s`; tej próby nie wpisano do testów karty, żeby nie wydłużać zestawu. Przeszło 5 prób karty w WSL, bez pominięć, oraz `test_1241`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 116. `mat-obrot` — sprawdzony

- **Kontrakt:** obrót [1, 0] macierzą [[0, −1], [1, 0]] daje `Wynik: [0, 1]`. Skala 0/1. Rozstrzyga pierwszy wektor po ostatniej etykiecie „Wynik:”; nawiasy kwadratowe i okrągłe są równoważne.
- **Błąd:** `seq` szukał oczekiwanego ciągu w całej odpowiedzi i dawał 1 za „Wynik: [0, 1] lub [0, -1]”, „Wynik: [0, 1]. Poprawka: Wynik: [1, 0]” i „Wynik: [0, -1] (nie [0, 1])”.
- **Zmiana i dowód:** lokalny evaluator czyta wektor przy ostatniej etykiecie i odrzuca alternatywę oraz zaprzeczenie przed nim. Rachunek z macierzą w treści nie przeszkadza. Atrybuty `expected_seq`, `expected_seq_flat`, `kind` przeniesiono z `seq` (kontrakt v3 bez zmian). Przeszło 9 prób karty. Qwen: 1 → 1.

### 117. `rozum-procenty` — sprawdzony

- **Kontrakt:** 60% z 30 = 18, jedna trzecia z 18 = 6: `Odpowiedź: 6 uczniów`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za „Odpowiedź: 6 uczniów lub 18” i „Odpowiedź: 6 albo 12 uczniów”: przy etykiecie wystarczała obecność 6.
- **Zmiana i dowód:** nowa wspólna osłona `localbench/tasks/_internal/single_answer.py` (tylko dla kart 117, 121, 123, 124, 125) odrzuca alternatywę „X lub/albo Y” między liczbami. Po ostatniej poprawce („Poprawka:”, „Ostatecznie”, „? Nie,”) ocenia tylko dalszy fragment, jeśli jest w nim liczba. „Czy” nie jest alternatywą, bo pojawia się w pytaniach pomocniczych. `params` zostają, więc `register()` nadal wiąże etykietę. Przeszło 7 prób karty i regresje `test_0297`, `test_0997`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 118. `en-v-modal-perfect` — sprawdzony

- **Kontrakt:** MUST HAVE: przeszłość, wysoka pewność, dedukcja; MUST: teraźniejszość/przyszłość, obowiązek; HAD TO: przeszłość, obowiązek (bez dedukcji). Skala istniejącego evaluatora (pięć grup po 0,2, limit 0,5 bez przeszłości przy MUST HAVE) zostaje.
- **Błąd:** poprawna odpowiedź w formacie z polecenia dostawała 0,6–0,8. Grupa HAD TO wymagała słów „konieczność/musiał”, a nie przyjmowała „obowiązek”. Czas „przeszły” nie pasował do podciągu „przeszło”. Pewność wymagała słowa „pewność”, choć format daje na nią osobne pole („wysoka”). Jednocześnie „niska pewność” przechodziła jako pewność, a MUST opisany jako przeszłość nie tracił punktu.
- **Zmiana i dowód:** przy HAD TO liczy się „obowiązek” i każda forma „przeszł-”, a niezaprzeczona dedukcja odbiera grupę. MUST opisany wyłącznie jako przeszłość traci grupę obowiązku. Pewność czytamy też z drugiego pola linii MUST HAVE; „niska/mała/słaba/umiarkowana” to nie wysoka pewność. Przeszło 8 prób karty i istniejące regresje `test_0841`, `test_2260`, `test_2261`, `test_2262`. Kontrakt v3 bez zmian. Qwen: 0,6 → 1 (odpowiedź poprawna: „przeszły, wysoka, dedukcja / teraźniejszy-przyszły, obowiązek / przeszły, obowiązek”).

### 119. `xml-u-streaming-bardzo-duzy` — sprawdzony

- **Kontrakt:** cztery części po 0,25: zalecenie parsera strumieniowego (SAX/StAX/iterparse/XmlReader), agregat liczony przyrostowo, brak wczytywania całości (a przy samym `iterparse` odłączenie rekordu od rodzica, nie tylko `clear()`; zachowano z regresji `test_1609`) oraz wskazana pułapka (przestrzenie nazw, kodowanie, encje/XXE, rosnące drzewo). Zalecenie wczytania całego pliku do DOM zeruje odpowiedź.
- **Błąd:** `streaming_xml` w `shard08_semantic` szukał podciągów. Dawał 1 za sałatkę „SAX strumieniowo zdarzenia agregat suma nie wczytuj przestrzenie nazw kodowanie pamięć” i 0,8 za „Nie używaj SAX… Wczytaj cały plik do DOM…”. Poprawna lista kroków dostawała 0,8, bo „nie ładuj całego drzewa” nie pasowało do wzorca.
- **Zmiana i dowód:** każda część musi wystąpić w zdaniu jako zalecenie: parser przy czasowniku („użyj”, „czytaj”, „parsuj”…) i nie po „nie używaj/bez/ani”, agregat przy „przyrostowo/na bieżąco/aktualizuj”, pułapka przy „uważaj/obsłuż/uwzględnij/pułapka”. `requires` bez zmian. Przeszło 5 prób karty i regresje `test_1604`–`test_1610`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 120. `mat-h-spread-walutowy` — sprawdzony

- **Kontrakt:** 1000/4,10·3,90 = 951,22 zł, więc strata 48,78 zł (0,5) i 4,88% (0,5). Przybliżenia 48,8 zł i 4,9% są poprawne; 49 zł tylko z „około”. Rozstrzyga ostatnia kwota w złotych spoza danych i wyników pośrednich oraz ostatni procent.
- **Błąd:** `must_have` dawał 1 za „Strata to 4,88 zł, czyli 48,78%” (zamienione wartości), „Strata: 48,78 zł lub 50 zł; 4,88% albo 5%”, „Nie 48,78 zł i nie 4,88%, tylko 51,28 zł, czyli 5,13%” i „…Poprawka: strata 20 zł, czyli 2%”.
- **Zmiana i dowód:** kwota musi stać przy „zł”, procent przy „%”. Alternatywa przy ostatniej wartości odbiera część. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 9 prób karty i regresja `test_1053`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 121. `zagadka-falszywa-moneta` — sprawdzony

- **Kontrakt:** 9 monet, trzy grupy po trzy: `Ważenia: 2`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za „Ważenia: 2 lub 3”.
- **Zmiana i dowód:** osłona `single_answer` (wpis 117). Rachunek z trójkami w treści, pytanie pomocnicze („Czy wystarczy 1 ważenie? Nie, potrzeba 2”) i odpowiedź bez etykiety („Wystarczą 2 ważenia.”) przechodzą. Przeszło 7 prób karty i regresja `test_0762` w części dotyczącej tej karty; test jako całość pada przez `instr-u-kazde-zdanie-inne`, tak samo na czystym `HEAD`. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 122. `prawd-h-niezalezne-nie-rozaczne` — sprawdzony

- **Kontrakt:** wynik P(A ∩ B) = 2/6 = 1/3 (część wspólna {4, 6}) daje 0,5. Każda z trzech części wyjaśnienia daje 1/6: błąd studenta (iloczyn wolno stosować tylko dla niezależnych; 1/3 ≠ 1/4, więc zdarzenia są zależne), zdarzenia nie są rozłączne (mogą zajść jednocześnie) oraz definicje (rozłączne: pusta część wspólna; niezależne: P(A ∩ B) = P(A)·P(B)). Bez poprawnego wyniku najwyżej 0,5, jak w regresji `test_1757`.
- **Błąd:** `probability_with_reason` dawał 1 za sałatkę „{4, 6} rozłączne jednocześnie pusty 1/3”. Poprawna odpowiedź z „P(A∩B) = 2/6 = 1/3 ≠ 1/4” dostawała 0,375, bo „1/4” przy znaku ≠ unieważniało wynik. Odpowiedź Qwen w LaTeX-u (`\cap`) dostawała 0,125.
- **Zmiana i dowód:** wynik jest czytany z łańcuchów przy `P(A ∩ B) =` (do znaku ≠). Pomijamy cytaty rozumowania studenta, wzory z definicji (P(A ∩ B) = 0) i zapis LaTeX (`\cap`, `\varnothing`). Twierdzenie „są rozłączne” albo „to to samo” odbiera część. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 7 prób karty i regresja `test_1757`. Kontrakt v3 bez zmian. Qwen: 0,125 → 1 (odpowiedź poprawna: {4, 6}, 1/3 a nie 1/4, ani rozłączne, ani niezależne, obie definicje).

### 123. `rozum-pulapka-dwa-pociagi` — sprawdzony

- **Kontrakt:** pociągi zbliżają się 120 km/h, zderzenie po 2 h, mucha przeleci 160 km. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za „160 km lub 240 km”, „160 km. Poprawka: 200 km.” i „…= 160 km? Nie, 180 km.”: bez etykiety brał wszystkie liczby konkluzji.
- **Zmiana i dowód:** osłona `single_answer` (wpis 117). Przeszło 6 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 124. `stat-hard-3-wartosc-oczekiwana` — sprawdzony

- **Kontrakt:** E[netto] = 50/6 − 10 = −5/3 ≈ −1,67 zł. Skala 0/1. „Strata 1,67 zł” i „tracisz średnio 1,67 zł” to ten sam wynik ujemny.
- **Błąd:** `number_is` dawał 1 za „−1,67 zł lub 8,33 zł” i „−1,67 zł. Poprawka: +1,67 zł”. Poprawne „strata 1,67 zł na grę” dostawało 0.
- **Zmiana i dowód:** osłona `single_answer` z normalizacją „strata/tracisz X” → „−X”. Przeszło 8 prób karty i regresja `test_0678` (naiwne „wygrana 50 zł” nadal 0). Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 125. `zagadka-slimaki` — sprawdzony

- **Kontrakt:** po 7 dniach ślimak jest na 7 m, ósmego dnia wychodzi: `Dni: 8`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za „Dni: 8 lub 10”.
- **Zmiana i dowód:** osłona `single_answer` (wpis 117). Przeszło 6 prób karty. Kontrakt v3 bez zmian. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

Wykonane po wszystkich 25 kartach na kopii roboczej. Punktem odniesienia jest czysty `9b588cf` (osobny `git worktree`).

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-a47cfb76bf7d`. Względem `9b588cf` zmieniło się dokładnie 25 kluczy, wszystkie z tej partii.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian treści; kontrakt v3 każdej karty zgadza się z `results/runspec-9e0a390d7cb4.json`.
- `tools/v3_audyt.py`: 4/5 kontroli OK; 10 rozjazdów w komentarzach `TASK-SPEC-V3`. Raport jest identyczny z raportem z czystego `9b588cf`.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta `rejestr_set_label` (→ `ts-a47cfb76bf7d`).
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie pięć partii zgodnych.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 57 min): 9146 OK, 249 pominiętych, 1 xfail, 33 FAIL. Każdy z 33 uruchomiono ponownie na kopii roboczej i na czystym `9b588cf`:
  - 27 pada w obu miejscach (m.in. `test_0742`, `test_0745`, `test_0762`, `test_v3_warstwa`, testy `v3_audyt` trudności i `blok13`), więc istniały przed partią.
  - 5 pada tylko na kopii roboczej: `test_minimum_python_313` (3) i `test_shell_python313_fallback` (2). Przyczyną są końce linii CRLF w niezmienionych skryptach `.sh` kopii roboczej (`tools/demo_offline.sh`: 63 × CRLF, w worktree LF), jak w poprzedniej partii.
  - 1 (`test_v3_blok13_audyt_grup_runspec.py::test_cli_niepoprawne_pliki[utf8]`) padł tylko w pełnym przebiegu równoległym i przechodzi przy powtórce.
  - Nowych błędów wywołanych partią nie ma.
