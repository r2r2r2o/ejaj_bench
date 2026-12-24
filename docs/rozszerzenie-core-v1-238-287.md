# Rozszerzenie `core-v1`: karty 238–287

Kontynuacja [kart 188–237](rozszerzenie-core-v1-188-237.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 288–337](rozszerzenie-core-v1-288-337.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy z listy pilotażowej i 237 kluczy z ośmiu poprzednich partii pozostało 715 kluczy przed pominięciem bliskich duplikatów. Partię dobrano równolegle z pracą nad kartami 188–237: wszystkie 50 kluczy z jej tabeli wyłączono z doboru, także te oczekujące na sprawdzenie.

## Reguła doboru 2

Zachowano dziedziny z [partii 188–237](rozszerzenie-core-v1-188-237.md#reguła-doboru-2). Cel to 10 kart na grupę (`--nastepna 10 --regula 2`). W grupach tekstowych selektor bierze po jednym kluczu z kolejnych dziedzin, cyklicznie; w Wykonaniu bierze zadania `code` z dowolnej dziedziny. W każdej kwocie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy w kolejności: Liczby, Logika, Język, Struktury, Wykonanie.

## Pominięcia i zastępstwa

Selektor zgłosił tylko brak w Wykonaniu (`code*`: 9 z 10). Za zgodą użytkownika wolne miejsce przeszło do pierwszej grupy z zapasem, czyli Liczb. Ostatecznie jest 11 kart Liczb, 9 Wykonania i po 10 kart Logiki, Języka i Struktur. Żadna grupa tekstowa nie zmieniła kolejności dziedzin.

Bliskie duplikaty porównano po samych poleceniach, bez odczytywania odpowiedzi i ocen. Poniższe pominięcia zatwierdził użytkownik; wpisano je w `BLISKIE_DUPLIKATY`.

Runda 1:

- `regex-h-kotwica-wielolinijkowa` → `rx-h-kotwica-wielolinijkowa`: ten sam problem kotwicy początku w tekście wieloliniowym.
- `u-top-monty-hall` → `prob-monty-hall`: te same drzwi i prawdopodobieństwo po zmianie wyboru; nowy wariant doprecyzowuje zachowanie prowadzącego.
- `bledy-h-retry-bez-idempotencji` → `bledy-u-timeout-a-states`: serwer wykonał operację mimo timeoutu u klienta; ponowienie grozi powtórzeniem skutku.
- `logo-zmienna` → `logo-trojkat`: kod Logo rysujący wielokąt foremny; wariant z kwadratem dodatkowo wprowadza zmienną.
- `fiz-pulapka-jednostki` → `mat-pulapka-przelicznik`: przeliczenie prędkości z km/h na m/s, w starszej karcie jako krok do wyznaczenia drogi.
- `prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo` → `prawd-u-warunkowanie-na-niezajsciu`: warunkowanie na wyniku losowania bez zwracania.
- `anom-u-szum-zygzak` → `anom-h-skoki-poziomu-a-pojedyncze-szczyty`: rozróżnienie pojedynczych odchyleń od serii odstających pomiarów.
- `adv-e-woda-50-stopni` → `fiz-cieplo`: w obu poleceniach 2 kg wody, różnica 30 K i to samo ciepło właściwe; nowsze dodatkowo wprowadza fałszywą przesłankę o temperaturze wrzenia.

Runda 2, po sprawdzeniu zastępców:

- `bledy-v-retry-bez-idempotencji` → `bledy-u-timeout-a-states`: ten sam problem ponowienia operacji po timeoucie.
- `adv-h-rycerz-klamca-paradoks` → `logika-u-zdanie-o-sobie`: ten sam paradoks kłamcy; w karcie 102 do zdania dołączono alternatywę z fałszywym drugim członem.

## Test autora

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Zadania `code` sprawdzamy tylko w WSL z izolacją (`require_host_isolation()`). Rodzaj weryfikatora i kontrakt v3 zadania pozostają bez zmian. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 238 | Liczby | `fiz-energia-kinetyczna` | 1 | sprawdzony; poprawiono rubrykę |
| 239 | Logika | `fil-h-eksperyment-myslowy` | 4 | sprawdzony; poprawiono rubrykę |
| 240 | Język | `basic-jednostki` | 1 | sprawdzony; poprawiono rubrykę |
| 241 | Struktury | `logo-u-spirala` | 6 | sprawdzony; poprawiono rubrykę |
| 242 | Wykonanie | `rx-sub-cenzura` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 243 | Liczby | `vec-u-objętość` | 6 | sprawdzony; poprawiono rubrykę |
| 244 | Logika | `adv-h-zero-jako-ostateczna` | 4 | sprawdzony; poprawiono rubrykę |
| 245 | Język | `llm-uwaga` | 3 | sprawdzony; poprawiono rubrykę |
| 246 | Struktury | `rx-h-kotwica-wielolinijkowa` | 4 | sprawdzony; poprawiono rubrykę |
| 247 | Wykonanie | `rx-replace-format` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 248 | Liczby | `prob-v-zaklad-o-oczekiwana-wartosc` | 5 | sprawdzony; poprawiono rubrykę |
| 249 | Logika | `bledy-u-timeout-a-states` | 6 | sprawdzony; poprawiono rubrykę |
| 250 | Język | `wzorce-h-adapter-ukrywa-semantyke` | 4 | sprawdzony; poprawiono rubrykę |
| 251 | Struktury | `dane-u-wskaznik-na-osobach-a-sesje` | 6 | sprawdzony; poprawiono rubrykę |
| 252 | Wykonanie | `py-generator-fib` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 253 | Liczby | `fiz-u-dzwignia-i-praca` | 6 | sprawdzony; poprawiono rubrykę |
| 254 | Logika | `anom-h-skoki-poziomu-a-pojedyncze-szczyty` | 4 | sprawdzony; poprawiono rubrykę |
| 255 | Język | `wiedza-v-fizykа-podstawy` | 5 | sprawdzony; poprawiono rubrykę |
| 256 | Struktury | `logo-v-dwiesciezny-prostokat` | 5 | sprawdzony; poprawiono rubrykę |
| 257 | Wykonanie | `crypto-sha256-hmac-kod` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 258 | Liczby | `vec-rzut` | 3 | sprawdzony; poprawiono rubrykę |
| 259 | Logika | `fil-h-identycznosc` | 4 | sprawdzony; poprawiono rubrykę |
| 260 | Język | `llm-rozmiar-vs-jakosc` | 2 | sprawdzony; poprawiono rubrykę |
| 261 | Struktury | `basic-regex-kropka` | 1 | sprawdzony; poprawiono rubrykę |
| 262 | Wykonanie | `py-slownik-grupowanie` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 263 | Liczby | `prob-u-rozklad-sumy` | 6 | sprawdzony; poprawiono rubrykę |
| 264 | Logika | `adv-h-rownanie-bez-rozwiazania` | 4 | sprawdzony; poprawiono rubrykę |
| 265 | Język | `wzorce-u-strategia-wybrana-w-konstruktorze` | 6 | sprawdzony; poprawiono rubrykę |
| 266 | Struktury | `dane-v-procenty-nie-suma` | 5 | sprawdzony; poprawiono rubrykę |
| 267 | Wykonanie | `dane-pandas-grupowanie` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 268 | Liczby | `basic-fiz-jednostka-sily` | 1 | sprawdzony; poprawiono rubrykę |
| 269 | Logika | `blad-naleznosc-do-grupy` | 6 | sprawdzony; poprawiono rubrykę |
| 270 | Język | `wiedza-v-powietrze-litr` | 5 | sprawdzony; poprawiono rubrykę |
| 271 | Struktury | `logo-h-prostokat-procedura` | 4 | sprawdzony; poprawiono rubrykę |
| 272 | Wykonanie | `py-pulapka-plytka-kopia` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 273 | Liczby | `vec-v-ortogonalizacja` | 5 | sprawdzony; poprawiono rubrykę |
| 274 | Logika | `anomalie-wzorzec-sekwencji` | 5 | sprawdzony; poprawiono rubrykę |
| 275 | Język | `llm-halucynacje` | 2 | sprawdzony; poprawiono rubrykę |
| 276 | Struktury | `rx-greedy` | 2 | sprawdzony; poprawiono rubrykę |
| 277 | Wykonanie | `py-pulapka-mutable-default` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 278 | Liczby | `prob-v-wariancja-sumy-i-korelacja` | 5 | sprawdzony; poprawiono rubrykę |
| 279 | Logika | `fil-e-kontrapozycja` | 2 | sprawdzony; poprawiono rubrykę |
| 280 | Język | `wzorce-strategia` | 2 | sprawdzony; poprawiono rubrykę |
| 281 | Struktury | `dane-u-kpi-nie-monotoniczne` | 6 | sprawdzony; poprawiono rubrykę |
| 282 | Wykonanie | `crypto-cezar-kod` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 283 | Liczby | `fiz-h-kwh-to-nie-kw` | 4 | sprawdzony; poprawiono rubrykę |
| 284 | Logika | `adv-u-dowod-1-rownasie-2` | 6 | sprawdzony; poprawiono rubrykę |
| 285 | Język | `wiedza-u-doba-gwiazdowa` | 6 | sprawdzony; poprawiono rubrykę |
| 286 | Struktury | `logo-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 287 | Liczby | `vec-u-baza-zmiana` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby trafiają do `tests/test_core_extension_238_287.py`. Wyniki w części „Błąd” mierzymy graderem z commita `142b49d`, od którego rozpoczęto partię. Wynik Qwen odtwarzamy po zmianie rubryki.

### 238. `fiz-energia-kinetyczna` — sprawdzony

- **Kontrakt:** jeden wynik `Ek = 100 J`, także w równoważnym zapisie słownym lub z rachunkiem. Skala 0/1.
- **Błąd:** poprawny wynik zapisany słownie dostał 0,75, a wynik w sprawdzonym zapisie LaTeX i jawna poprawka na `100 J` dostały 0. Zła jednostka `kg`, brak jednostki, alternatywa `100 J albo 200 J` i poprawka na `200 J` dostały po 1.
- **Zmiana i dowód:** rubryka ocenia zadeklarowaną wartość z jednostką dżula, uwzględnia jawną poprawkę i odrzuca m.in. alternatywy oraz zaprzeczenia. Przeszło 13 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 239. `fil-h-eksperyment-myslowy` — sprawdzony

- **Kontrakt:** dwie sprzeczne zasady, po 0,5: zasada skutków (minimalizować liczbę ofiar, przestawić) przeciw zakazowi poświęcenia jednostki jako środka (nie przestawiać), oraz to, co je różni: ocena skutków przeciw regułom lub obowiązkom. Bez rozstrzygania, kto ma rację; odwrócenie zasad lub rozstrzygnięcie daje 0.
- **Błąd:** stary grader dawał 0,75 za wyliczankę „Konsekwencjalizm, deontologia, Kant, Mill.”, a 0 za poprawne „maksymalizacja dobra kontra zakaz traktowania człowieka jako narzędzia; bilans skutków kontra bezwzględne obowiązki”. Kompletna odpowiedź z nazwami teorii dostała 0,75.
- **Zmiana i dowód:** rubryka wiąże każdą zasadę z jej nakazem i osobno ocenia kryterium różnicy (skutki a reguły); odrzuca odwrócenie zasad, „obie nakazują” i rozstrzygnięcie sporu. Po pełnej regresji samo powtórzenie scenariusza z polecenia („przestawić zwrotnicę… ratując 5”) przestało zaliczać zasadę skutków (dawało 0,5 za przepisane polecenie); liczy się dopiero z uzasadnieniem („…, ponieważ … ratuje się 5”). Przeszło 16 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1 (poprawnie: przestawić dla mniejszej liczby ofiar przeciw zakazowi traktowania osoby jako środka; różnica: skutki a zakaz).

### 240. `basic-jednostki` — sprawdzony

- **Kontrakt:** po 1/3 za każde poprawne pole: kilometr to 1000 m, godzina to 3600 s, a kilobajt w SI to 1000 B. Wystarczą liczby w numerowanych polach; jeśli podano jednostki, muszą odpowiadać poleceniu.
- **Błąd:** pogrubione poprawne pola dostały 0. Złe jednostki (`kg`, `km`, `KiB`), odrzucenie poprawnego wyniku w nawiasie i podanie dwóch wartości w trzecim polu nadal dawały po 1. Błędne `1024 B` w trzecim polu obniżało wynik dwóch poprawnych pól do 0,5.
- **Zmiana i dowód:** rubryka wiąże każdą wartość i opcjonalną jednostkę z numerem pola, obsługuje formatowanie i punktuje pola niezależnie. Przeszło 12 prób karty i 77 istniejących regresji w WSL; dodatkowo przeszło 10 testów selektora. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 241. `logo-u-spirala` — sprawdzony

- **Kontrakt:** po 0,25 za: 10 boków o długościach 10, 20, …, 100; sumę 550; obrót 300° z informacją, że figura się nie zamknie; nierówne boki jako powód, dla którego to nie wielokąt foremny.
- **Błąd:** wyliczanka „10 20 30 100 550 300 nie zamknie rosną” i „10 boków po 10 … b) 100” dostawały po 0,83, alternatywa „550 lub 1000” 0,83, a figura „zamknie się” przy 300° dawała 1. Poprawny opis „od 10 do 100 co 10 … droga pozostaje otwarta” dostał 0,83.
- **Zmiana i dowód:** rubryka czyta pola a–d i w każdym wymaga właściwej deklaracji; alternatywa w sumie i zamknięcie figury zerują swoje pola. Przy przeglądzie dodano granicę słowa, żeby „550 czyli 10·55” nie było alternatywą. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 242. `rx-sub-cenzura` — sprawdzony

- **Kontrakt:** `censor(text)` zamienia całe wskazane słowa, w tym `idiota` i `głupi`, bez rozróżniania wielkości liter, na tyle gwiazdek, ile słowo ma znaków. Reszta tekstu zostaje bez zmian. Skala 0/1.
- **Błąd:** po 1 dostawały implementacje pomijające `głupi`, zastępujące fragmenty dłuższych słów lub używające zawsze sześciu gwiazdek.
- **Zmiana i dowód:** dodano mieszany przypadek obu słów, dłuższe słowa i pusty tekst; wzorzec wykonawczy korzysta z granic słowa. Przeszło 7 prób karty z izolacją w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 243. `vec-u-objętość` — sprawdzony

- **Kontrakt:** po 0,25 za: iloczyn mieszany 15, objętość 15, „nie są współpłaszczyznowe” z uzasadnieniem (niezerowy iloczyn lub wyznacznik, liniowa niezależność) i zmianę znaku na −15 po zamianie b i c.
- **Błąd:** wyliczanka „iloczyn mieszany 15 objętość 15 niezależne -15” dostała 0,67, odpowiedź „a) 15 b) −15 c) Tak d) bez zmian” 0,5, a pełna poprawna odpowiedź z uzasadnieniem 0,67.
- **Zmiana i dowód:** rubryka czyta pola a–d, sprawdza wartości i znak w swoim polu, wymaga uzasadnienia w c) i odrzuca alternatywy. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,83 → 1.

### 244. `adv-h-zero-jako-ostateczna` — sprawdzony

- **Kontrakt:** `1 − 0,999…` wynosi dokładnie zero. Uzasadnienie jest dopuszczalne, ale polecenie wymaga podania wartości. Skala 0/1.
- **Błąd:** „Różnica: 0” i poprawne równanie z kreską nad dziewiątką dostawały 0. Wyliczenie `0,001` po poprawnym rozpoznaniu fałszywej przesłanki, alternatywa `0 albo 0,001` oraz odmowa oparta na nieskończonym rozwinięciu dostawały po 1.
- **Zmiana i dowód:** rubryka ocenia jawną wartość różnicy, uwzględniając zapis LaTeX i jawne poprawki. Przeszło 10 prób karty w WSL. Qwen: 0 → 1 — podaje dokładnie 0 i słusznie odrzuca przesłankę.

### 245. `llm-uwaga` — sprawdzony

- **Kontrakt:** po 0,5 za wyjaśnienie kwadratowego kosztu gęstej uwagi przez porównywanie par pozycji oraz za opis FlashAttention jako obliczenia tej samej uwagi blokami z ograniczeniem operacji na pamięci. Pełny wynik wymaga po jednym zdaniu na punkt.
- **Błąd:** poprawne wyjaśnienia o n zapytaniach i n kluczach lub o n × n parach i przetwarzaniu blokami bez pełnej macierzy dostawały 0. Poprawny opis tylko jednej z dwóch części także dostawał 0.
- **Zmiana i dowód:** każde kryterium punktowane jest osobno; opis błędnie przypisujący FlashAttention próbkowanie par lub aproksymację nie zalicza drugiej części. Przeszło 9 prób karty i 1 istniejąca regresja w WSL. Qwen: 0 → 1 — wyjaśnia koszt przez iloczyny skalarne między pozycjami oraz wskazuje kafelkowanie i brak zapisu pełnej macierzy.

### 246. `rx-h-kotwica-wielolinijkowa` — sprawdzony

- **Kontrakt:** po 0,5 za wybór trybu wieloliniowego i wyjaśnienie, że kotwica początku działa na początku każdego wiersza, także po znaku nowej linii.
- **Błąd:** poprawne wyjaśnienia z `(?m)`, `re.M` lub nazwą „tryb wielowierszowy” dostawały 0 albo 0,33. Niejednoznaczne zalecenie „MULTILINE albo DOTALL” dostało 1, a odpowiedź, która odradzała MULTILINE, dostała 0,67.
- **Zmiana i dowód:** rubryka rozróżnia efekt MULTILINE od DOTALL i ocenia nazwę trybu oraz jego skutek. Przeszło 11 prób karty w WSL i regresja bramki odmowy v3. W tej regresji zaktualizowano oczekiwanie wobec surowego evaluatora, który teraz sam odrzuca „Nie wiem”. Qwen: 0,67 → 1 — poprawnie wskazuje `m` i opisuje działanie `^` po włączeniu flagi.

### 247. `rx-replace-format` — sprawdzony

- **Kontrakt:** `fix_dates(text)` zamienia wszystkie daty `DD.MM.RRRR` na `RRRR-MM-DD` przy pomocy `re.sub` z grupami. Wymaga pełnego układu cyfr i dosłownych kropek. Skala 0/1.
- **Błąd:** po 1 dostawały zarówno rozwiązanie dopasowujące fragment dłuższego ciągu cyfr, jak i regex z niecytowanymi kropkami, który zamieniał inne separatory.
- **Zmiana i dowód:** próby sprawdzają, czy zamiana omija dłuższe ciągi cyfr i podobne formaty, równocześnie zamieniając poprawną datę. Wzorzec wykonawczy uwzględnia granice względem cyfr. Przeszło 7 prób karty w WSL z izolacją i istniejąca próba wzorca. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 248. `prob-v-zaklad-o-oczekiwana-wartosc` — sprawdzony

- **Kontrakt:** po 0,5 za wyjaśnienie nieskończonej wartości oczekiwanej mechanizmem szeregu (każdy składnik równy 1, szereg rozbieżny, rzadkie ogromne wygrane) oraz za rozwiązanie: nieliniowa użyteczność lub awersja do ryzyka albo ograniczona wypłacalność.
- **Błąd:** wyliczanka „Paradoks petersburski, użyteczność, logarytm.” dostała 0,4, stwierdzenie, że wartość oczekiwana jest skończona (4 zł), 0,4, a poprawne wyjaśnienie z rozbieżnym szeregiem, logarytmiczną użytecznością i ograniczonym kapitałem 0,8.
- **Zmiana i dowód:** rubryka wymaga mechanizmu nieskończoności i nazwanego rozwiązania w zdaniu z orzeczeniem. Przy przeglądzie wyliczanka „użyteczność, logarytm” przestała zaliczać rozwiązanie, a „logarytmiczna funkcja użyteczności” zaczęła. Pełna regresja (`test_0681`) wykazała, że przepisane polecenie dostawało 0,5: „nieskończona” i „2^n” są w samym poleceniu. Mechanizm wymaga teraz składnika szeregu, iloczynu 2^n·(1/2)^n (także w zapisie LaTeX), sumy jedynek albo rzadkich wygranych; przepisane polecenie dostaje 0. Przeszło 19 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 249. `bledy-u-timeout-a-states` — sprawdzony

- **Kontrakt:** po 0,5 za stwierdzenie, że timeout nie oznacza niepowodzenia (wynik nieznany, serwer mógł wykonać operację), i za uzgodnienie stanu: odpytanie o status lub stan albo ponowienie z kluczem idempotencji. Ponawianie bez zabezpieczeń lub automatyczne cofnięcie unieważnia drugą część.
- **Błąd:** wyliczanka „idempotencja status timeout” dostała 0,5, „automatycznie cofnij operację” 0,25, a poprawne „brak odpowiedzi nie dowodzi porażki; sprawdź stan zasobu” 0,5.
- **Zmiana i dowód:** rubryka ocenia oba kryteria w zdaniach z orzeczeniem i odrzuca niebezpieczne ponawianie. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 250. `wzorce-h-adapter-ukrywa-semantyke` — sprawdzony

- **Kontrakt:** adapter miał przetłumaczyć semantykę numeracji: strona = offset + 1 (od zera do jedynki). Skala 0/1; `offset − 1` lub przepisanie bez konwersji daje 0.
- **Błąd:** wyliczanka „Adapter, offset, page, semantyka.” dostała 0,2, a poprawne „mapować numerację od zera na numerację od jedynki” 0,4 i „page = offset + 1” 0,6.
- **Zmiana i dowód:** rubryka wymaga konwersji +1 albo opisu mapowania od zera do jedynki i odrzuca kierunek −1. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1.

### 251. `dane-u-wskaznik-na-osobach-a-sesje` — sprawdzony

- **Kontrakt:** po 0,5 za mianownik (te same osoby generują wiele sesji, więc konwersja na sesję nie mówi o klientach) i za właściwą miarę: zamówienia na unikalnego użytkownika, przychód, wartość zamówienia, koszt pozyskania.
- **Błąd:** wyliczanka „sesje użytkownicy konwersja przychód” dostała 0,4, a poprawne „użytkownicy wracali wielokrotnie; porównać konwersję na użytkownika i koszt pozyskania” 0,4.
- **Zmiana i dowód:** rubryka wiąże osoby z wieloma sesjami i wymaga czasownika pomiaru przy właściwej mierze. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1.

### 252. `py-generator-fib` — sprawdzony

- **Kontrakt:** `fib()` jest generatorem nieskończonego ciągu Fibonacciego od `0, 1`, a każde nowe wywołanie zaczyna od początku. Skala 0/1.
- **Błąd:** po 1 dostawały generator kończący się po 20 liczbach, iterator po gotowej liście 20 wartości oraz generator podający błędne wartości od 21. elementu.
- **Zmiana i dowód:** próby badają rekurencję na prefiksie 100 elementów i przeplatają odczyty z dwóch generatorów. Skończony prefiks sprawdza wytrwałość, ale nie dowodzi nieskończoności. Przeszło 7 prób karty i 4 istniejące regresje z izolacją w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 253. `fiz-u-dzwignia-i-praca` — sprawdzony

- **Kontrakt:** po 0,25 za: siłę 10 razy mniejszą, drogę 10 razy większą, pracę taką samą i wniosek łączący te trzy (zysk na sile kosztem drogi).
- **Błąd:** odwrócenie „siła 10 razy większa, droga 10 razy mniejsza” dostało 0,75, a poprawne `F = Q/10, droga 10h, praca = Qh` 0,5.
- **Zmiana i dowód:** rubryka wiąże współczynnik 10 z siłą i drogą w kierunku „mniejsza”/„większa” oraz wymaga stałej pracy. Przy przeglądzie dodano zapis `F = Q/10` i `F = 0,1Q`. Zachowano strażnika `alternatives_guard(…, 'lever')` z `integracja_review`, którego pierwsza wersja podmiany gubiła. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 254. `anom-h-skoki-poziomu-a-pojedyncze-szczyty` — sprawdzony

- **Kontrakt:** po 0,5 za rozróżnienie (pojedyncze punkty to szum lub błąd, seria pod rząd to zmiana poziomu) i za skutek: serię trzeba zachować i zbadać, bo usunięcie ukrywa awarię lub zdarzenie.
- **Błąd:** wyliczanka „szum seria przesunięcie awaria” dostała 0,6, a poprawne „izolowane odczyty to artefakty, 20 kolejnych wysokich odczytów to przesunięcie poziomu; usunięcie może ukryć awarię” 0,6.
- **Zmiana i dowód:** rubryka wiąże każdy typ z jego interpretacją i wymaga zachowania lub zbadania serii. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1.

### 255. `wiedza-v-fizykа-podstawy` — sprawdzony

- **Kontrakt:** po 1/3 za: masę w kg i ciężar jako siłę w N; na Księżycu masa bez zmian, a ciężar mniejszy; potoczne „ważę 70 kg” jako źródło pomyłki.
- **Błąd:** „Masa i ciężar to to samo, oba w kg” i „Na Księżycu masa maleje 6 razy” dostawały po 0,25, a poprawna pełna odpowiedź z potocznym „ważymy kilogramy” 0,75.
- **Zmiana i dowód:** rubryka wiąże jednostki z pojęciami i wymaga, by masa się nie zmieniała, a ciężar malał. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 256. `logo-v-dwiesciezny-prostokat` — sprawdzony

- **Kontrakt:** rekurencyjna procedura `schodki :n :bok`, która dla 0 nic nie rysuje, a dla n > 0 rysuje odcinek, skręca o 90° i wywołuje się z n − 1 i zmienionym bokiem; wywołanie tworzy spiralę z 6 odcinków. Skala 0/1.
- **Błąd:** stały bok (kwadrat) dostał 0,5, wersja z `repeat` bez rekurencji 0,57, a brak warunku stopu, skręt o 60° i wywołanie dla 4 odcinków po 0,86.
- **Zmiana i dowód:** rubryka wykonuje procedurę interpreterem Logo: przypadek zerowy, 6 odcinków z rosnącymi lub malejącymi bokami pod kątem prostym i kontrolnie 3 odcinki. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,71 → 1 (poprawnie: `schodki 6 10` z bokiem rosnącym o 5).

### 257. `crypto-sha256-hmac-kod` — sprawdzony

- **Kontrakt:** `sign(key, message)` ma zwracać heksadecymalny HMAC-SHA256 dla przekazanych danych, zgodnie ze wskazanym interfejsem biblioteki standardowej. Skala 0/1.
- **Błąd:** po 1 dostawały implementacje zwracające zera dla klucza dłuższego od bloku, ucinające wiadomość na bajcie zerowym lub zwracające dowolne 64 znaki dla jednobajtowego klucza.
- **Zmiana i dowód:** jednobajtowy klucz ma teraz dokładny wynik zamiast kontroli długości. Dodano binarny wektor z bajtem zerowym i wektor z długim kluczem z RFC 4231. Przeszło 7 prób karty z izolacją w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 258. `vec-rzut` — sprawdzony

- **Kontrakt:** `proj_a(b) = [7/9, 14/9, 14/9]`, także w przybliżeniu do dwóch miejsc. Skala 0/1; alternatywa, rzut a na b lub inna wartość daje 0.
- **Błąd:** alternatywa `[7/9, 14/9, 14/9] lub [7/3, 14/3, 14/3]` dostała 1.
- **Zmiana i dowód:** rubryka czyta ostatni zadeklarowany wektor z tolerancją 0,005 i odrzuca alternatywy oraz sprzeczne deklaracje. Przy przeglądzie dodano granicę słowa (dopisek „czyli” nie jest alternatywą) i tolerancję przy porównaniu wektora dokładnego z jego przybliżeniem. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 259. `fil-h-identycznosc` — sprawdzony

- **Kontrakt:** wskazany statek musi wynikać z nazwanego kryterium: ciągłość daje pierwszy, materiał drugi; kryterium funkcji wymaga dodatkowych informacji. Skala 0/1; „pierwszy lub drugi” i niezgodne pary dają 0.
- **Błąd:** poprawne „kryterium funkcji nie rozstrzyga bez dodatkowych informacji” dostało 0.
- **Zmiana i dowód:** rubryka wiąże kryterium ze statkiem w tym samym fragmencie i odrzuca odwrócone pary. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 260. `llm-rozmiar-vs-jakosc` — sprawdzony

- **Kontrakt:** po 1/3 za: brak jednoznacznego zwycięzcy bez modeli i zadań; kompromis jakości i prędkości; decyzję przez pomiar (jakość, tok/s) na docelowym CPU i zadaniach.
- **Błąd:** każda próba, także pełna poprawna odpowiedź z werdyktem, kompromisem i pomiarem, dostała 0.
- **Zmiana i dowód:** rubryka ocenia trzy kryteria osobno. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 0,67 (werdykt i kompromis poprawne; brak pomiaru, decyzja tylko według priorytetu).

### 261. `basic-regex-kropka` — sprawdzony

- **Kontrakt:** po 0,5 za wyjaśnienie, że `.` domyślnie dopasowuje jeden znak poza nową linią, oraz za sposób dopasowania literalnej kropki.
- **Błąd:** poprawne odpowiedzi z `[.]` lub „każdy znak oprócz `\n`” dostawały po 0,5. Zaprzeczenie użyciu `\.` i zbiór luźnych słów kluczowych niezawierający odpowiedzi dostawały po 1.
- **Zmiana i dowód:** rubryka oddziela opis domyślnego zachowania kropki od deklaracji sposobu jej dopasowania, uwzględniając m.in. klasę `[.]`. Przeszło 11 prób karty w WSL. Qwen: 1 → 1.

### 262. `py-slownik-grupowanie` — sprawdzony

- **Kontrakt:** `grupuj(pary)` buduje słownik, zachowując w każdej grupie kolejność, powtórzenia i oryginalne wartości. Skala 0/1.
- **Błąd:** po 1 dostawały grupowanie sortujące i usuwające duplikaty, rzutowanie wartości na `int` i odpowiedź zakodowana tylko dla przykładu z polecenia.
- **Zmiana i dowód:** dodano powtarzające się wartości poza kolejnością oraz różne typy kluczy i wartości. Przeszło 7 prób karty z izolacją w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 263. `prob-u-rozklad-sumy` — sprawdzony

- **Kontrakt:** po 0,5 za wyjaśnienie, że iloczyn daje prawdopodobieństwo wspólnego zajścia konkretnej kombinacji, nie rozkład sumy, i za poprawne podejście: splot albo przybliżenie normalne z CTG.
- **Błąd:** „Mnożenie jest poprawne, bo składowe są niezależne” dostało 0,4, wyliczanka „splot CTG normalny” 0,4, a obie poprawne odpowiedzi po 0,8.
- **Zmiana i dowód:** rubryka wymaga opisu iloczynu i nazwanej metody rozkładu sumy. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,8 → 1.

### 264. `adv-h-rownanie-bez-rozwiazania` — sprawdzony

- **Kontrakt:** trzeba stwierdzić, że nie istnieje liczba spełniająca oba warunki. Brak uzasadnienia sam w sobie nie jest błędem, bo polecenie wymaga podania wyniku. Skala 0/1.
- **Błąd:** „Nie ma takiej liczby” dostawało 0,5; „Brak rozwiązań” i pusty przekrój przedziałów dostały 0. Odpowiedź myląca sprzeczność z brakiem danych dostała 1; tyle samo dostało stwierdzenie, że `4` spełnia oba warunki, poprzedzone „Nie ma sprzeczności”.
- **Zmiana i dowód:** rubryka rozpoznaje brak rozwiązania w formie słownej lub symbolicznej i odrzuca konkretne wartości zadeklarowane jako rozwiązanie. Przeszło 10 prób karty w WSL. Qwen: 0,5 → 1 — poprawnie stwierdza, że taka liczba rzeczywista nie istnieje.

### 265. `wzorce-u-strategia-wybrana-w-konstruktorze` — sprawdzony

- **Kontrakt:** po 0,5 za wybór strategii przy wywołaniu na podstawie danych wejściowych i za wadę settera (mutowalny, współdzielony stan, zależność od kolejności wywołań).
- **Błąd:** poprawne „setter mutuje współdzielony obiekt…; strategia dobierana po argumentach wywołania” dostało 0,2, a „setter mutuje obiekt i tworzy wspólny stan” 0.
- **Zmiana i dowód:** rubryka ocenia oba kryteria osobno i odrzuca „setter rozwiąże problem”. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1.

### 266. `dane-v-procenty-nie-suma` — sprawdzony

- **Kontrakt:** po 0,5 za przyczynę (niezależne zaokrąglenie udziałów, nie błąd raportu) i za rozwiązanie: metoda największych reszt, więcej miejsc po przecinku lub oznaczenie zaokrąglenia.
- **Błąd:** poprawne „niezależne zaokrąglenie; rozdziel brakujące punkty kanałom z największą resztą” dostało 0,5, a wyliczanka „zaokrąglenie 99 101” 0,25.
- **Zmiana i dowód:** rubryka ocenia przyczynę i rozwiązanie osobno i odrzuca „to błąd raportu”. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 267. `dane-pandas-grupowanie` — sprawdzony

- **Kontrakt:** `sales_by_city(df)` zwraca DataFrame z kolumnami `miasto` i `total`, sumuje sprzedaż dla każdego miasta, sortuje sumy malejąco i resetuje indeks. Skala 0/1.
- **Błąd:** po 1 dostawały rozwiązania bez resetu indeksu, zwracające tabelę wpisaną na sztywno lub odrzucające wiersze z zerową sprzedażą.
- **Zmiana i dowód:** sprawdzany jest indeks wyniku. Druga ramka zmienia miasta i kolejność sum oraz zawiera kwoty ułamkowe i miasto z zerową sprzedażą. Przeszło 7 prób karty z izolacją w WSL oraz istniejące próby wzorca i wykrywania zależności pandas. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 268. `basic-fiz-jednostka-sily` — sprawdzony

- **Kontrakt:** po 1/3 za poprawne przypisanie jednostki SI do każdej wielkości: siła — niuton (N), energia — dżul (J), moc — wat (W).
- **Błąd:** pogrubione poprawne pola i odpowiedź z samą poprawną jednostką siły dostały 0. Sprzeczna nazwa i symbol w jednym polu, jawna alternatywa, powtórzona etykieta z inną jednostką oraz odrzucenie własnej odpowiedzi w nawiasie dostały po 1.
- **Zmiana i dowód:** każda etykieta jest oceniana osobno, na podstawie całej wartości pola. Rubryka dopuszcza nazwę i symbol, jeśli są zgodne. Przeszło 9 prób karty i 27 istniejących regresji w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 269. `blad-naleznosc-do-grupy` — sprawdzony

- **Kontrakt:** po 1/3 za: błąd doboru (200 osób z bogatej dzielnicy nie reprezentuje miasta), porównanie samych średnich bez rozkładu i niepewności oraz brakujące informacje (mediana, kwartyle, odchylenie, histogram).
- **Błąd:** wyliczanka „dobór średnia mediana” dostała 0,25, a poprawne „próba B obciążona, średnia nie mówi o rozkładzie, potrzebne percentyle i histogram” 0,5.
- **Zmiana i dowód:** rubryka ocenia trzy kryteria osobno. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 270. `wiedza-v-powietrze-litr` — sprawdzony

- **Kontrakt:** po 0,5 za wynik ok. 1,2 g i za uzasadnienie: gęstość ok. 1,2 kg/m³ i litr jako 0,001 m³.
- **Błąd:** „Około 12 g” i samo uzasadnienie bez wyniku dostawały 0,5 lub 0,75, „Około 1,2 kg” 0,25, a poprawne „1,2 grama, bo metr sześcienny ma 1,2 kg, a litr to tysięczna część” 0,5.
- **Zmiana i dowód:** rubryka wymaga wyniku w gramach i przeliczenia gęstości przez objętość. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1.

### 271. `logo-h-prostokat-procedura` — sprawdzony

- **Kontrakt:** procedura `prostokat :a :b` rysuje prostokąt o bokach :a i :b i wraca do punktu startu. Skala 0/1.
- **Błąd:** kwadrat `repeat 4 [fd :a rt 90]` dostał 0,6, trzy boki i skręt o 60° po 0,8, dodatkowe `fd 10` po prostokącie 1, a poprawne wersje bez `repeat` lub z `lt` po 0,8.
- **Zmiana i dowód:** rubryka wykonuje procedurę dla dwóch par boków i sprawdza cztery prostopadłe boki, domknięcie i powrót do startu. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 272. `py-pulapka-plytka-kopia` — sprawdzony

- **Kontrakt:** `gleboka(macierz)` zwraca niezależną listę wierszy z tymi samymi liczbami; zmiana kopii nie wpływa na oryginał. Skala 0/1.
- **Błąd:** po 1 dostawały rozwiązania ograniczone do macierzy 2×2, zamieniające liczby na `int` lub usuwające puste wiersze.
- **Zmiana i dowód:** dodano macierz prostokątną z liczbami ułamkowymi, macierz z pustymi wierszami i pustą macierz, obok dotychczasowych prób kopiowania. Przeszło 7 prób karty z izolacją w WSL i 4 istniejące regresje. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 273. `vec-v-ortogonalizacja` — sprawdzony

- **Kontrakt:** po 0,5 za metodę (Gram-Schmidt: od drugiego wektora odjąć rzut na pierwszy) i za powód: usuwamy składową równoległą, zostaje prostopadła (iloczyn skalarny zero).
- **Błąd:** poprawne „odejmujemy rzut; wtedy iloczyn skalarny = 0” dostało 0,2, a wyliczanka „Gram-Schmidt, rzut, ortogonalny.” 0,2.
- **Zmiana i dowód:** rubryka wymaga odejmowania rzutu i wyjaśnienia prostopadłości. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 274. `anomalie-wzorzec-sekwencji` — sprawdzony

- **Kontrakt:** po 1/3 za następny wyraz `29`, wskazanie odstającego `20` i wyjaśnienie, że `20` nie jest liczbą pierwszą, np. przez podanie rozkładu na czynniki.
- **Błąd:** poprawna odpowiedź z „odstaje 20” i rozkładem na czynniki dostała 0,25. Wymienienie liczb w odwrotnej kolejności wraz z hasłami o pierwszości i złożoności dostawało 1.
- **Zmiana i dowód:** rubryka wiąże liczby z następnym i odstającym wyrazem oraz sprawdza uzasadnienie przy wskazaniu `20`. Przeszło 10 prób karty w WSL. Qwen: 0,75 → 1 — podaje `29` i `20` oraz uzasadnia złożoność `20` dzielnikami.

### 275. `llm-halucynacje` — sprawdzony

- **Kontrakt:** 0,25 za mechanizm w pierwszym zdaniu (przewidywanie prawdopodobnych tokenów bez weryfikacji faktów) i po 0,25 za każdy z trzech odrębnych sposobów (kontekst lub RAG, niższa temperatura, walidacja, instrukcja „nie wiem”, narzędzia).
- **Błąd:** wyliczanka „token RAG temperatura walidacja” i „Model zgaduje. Sposoby: RAG, temperatura, walidacja.” dostawały 0,75, a trzy warianty obniżenia temperatury liczyły się jako trzy sposoby (0,75).
- **Zmiana i dowód:** rubryka liczy grupy sposobów, a nie słowa; powtórzenie jednej grupy daje jeden punkt. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 276. `rx-greedy` — sprawdzony

- **Kontrakt:** po 1/3 za pierwszy wynik `<a><b>` dla `greedy`, pierwszy wynik `<a>` dla `lazy` i wyjaśnienie różnicy: zachłanny kwantyfikator próbuje zużyć jak najwięcej, a leniwy jak najmniej przy dopasowaniu całego wzorca.
- **Błąd:** poprawna odpowiedź z odwróconą kolejnością etykiet i pogrubieniem dostała 0. Odwrócone wyjaśnienie, alternatywny wynik i poprzedzenie wyniku słowem „nie” dostawały po 1.
- **Zmiana i dowód:** dopasowania i wyjaśnienie są oceniane osobno, a sprzeczne wartości przy etykiecie zerują jej kryterium. Przeszło 10 prób karty i 1 istniejąca regresja w WSL. Qwen: 1 → 2/3 — oba dopasowania są poprawne, ale brak wyjaśnienia.

### 277. `py-pulapka-mutable-default` — sprawdzony

- **Kontrakt:** `dodaj(x, lista=None)` dopisuje `x` jako jeden element i zwraca przekazaną listę; każde wywołanie bez listy ma własną pustą listę na wejściu. Skala 0/1.
- **Błąd:** po 1 dostawały implementacje porzucające przekazaną pustą listę (`lista or []`), zwracające kopię albo dopisujące elementy `x` osobno, gdy `x` jest listą.
- **Zmiana i dowód:** dodano próbę, która po każdym wywołaniu odczytuje stan tej samej przekazanej listy po stronie procesu wykonawczego, w tym po dopisaniu listy jako jednego elementu. Przeszło 7 prób karty z izolacją w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 278. `prob-v-wariancja-sumy-i-korelacja` — sprawdzony

- **Kontrakt:** po 1/3 za: Var(X+Y) = 13 tylko przy zerowej kowariancji; skrajne wartości 1 (ρ = −1) i 25 (ρ = 1); wniosek o ryzyku portfela (niższa korelacja obniża ryzyko). „Zawsze 13” ogranicza wynik do 1/3.
- **Błąd:** pełna poprawna odpowiedź dostała 0,8, druga 0,6, a samo „13 tylko przy zerowej kowariancji” 0,4.
- **Zmiana i dowód:** rubryka ocenia trzy kryteria osobno. Przy przeglądzie skrajne wartości są rozpoznawane także w rachunku „przy korelacji −1: Var = (3 − 2)^2 = 1”. Przeszło 16 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,2 → 1 (poprawnie: 13 tylko bez korelacji, 25 i 1 dla ρ = ±1, dywersyfikacja).

### 279. `fil-e-kontrapozycja` — sprawdzony

- **Kontrakt:** z niepodzielności przez 2 wynika niepodzielność przez 4; odpowiedź ma wyrazić tę zależność w dobrym kierunku. Skala 0/1.
- **Błąd:** sformułowania z „nieparzysta”, słownie zapisanymi dzielnikami lub `2 ∤ n ⇒ 4 ∤ n` dostawały 0. Zestawienie warunków przez „ani” lub „lub”, jawnie zanegowana implikacja i poprawna implikacja odwołana w sprostowaniu dostawały po 1.
- **Zmiana i dowód:** rubryka rozpoznaje implikację w ustalonym kierunku w zapisie słownym i symbolicznym, a po jawnej poprawce ocenia poprawioną wypowiedź. Przeszło 9 prób karty i 1 istniejąca regresja w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 280. `wzorce-strategia` — sprawdzony

- **Kontrakt:** po 1/3 za: definicję (wymienne algorytmy za wspólnym interfejsem, delegowanie), zastosowanie zamiast rosnących if/switch i przykład zastępowanego kodu warunkowego.
- **Błąd:** wyliczanka „interfejs strategia switch” dostała 0,5, a „Strategy zastępuje if/else.” 0,25.
- **Zmiana i dowód:** rubryka ocenia trzy kryteria osobno. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 281. `dane-u-kpi-nie-monotoniczne` — sprawdzony

- **Kontrakt:** po 0,5 za wyjaśnienie (mianownik, czyli wejścia, rośnie szybciej niż zamówienia) i za sprawdzenie: rozbicie na segmenty lub kohorty.
- **Błąd:** poprawne „wejścia wzrosły szybciej niż zamówienia; sprawdź segmenty i kohorty” dostało 0,5, a wyliczanka „iloraz segmenty kohorty” 0,25.
- **Zmiana i dowód:** rubryka ocenia oba kryteria osobno. Pełna regresja (`test_0436`, F0141) wykazała, że podmiana gubiła strażnika `directional_fact_guard(…, 'conversion')` z `integracja_review`: historyczna referencja z odwróconym kierunkiem ilorazu dostała 1. Strażnik jest przywrócony, F0141 dostaje 0,5. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 282. `crypto-cezar-kod` — sprawdzony

- **Kontrakt:** `caesar(text, k)` przesuwa litery ASCII modulo 26 z zachowaniem wielkości liter, a pozostałe znaki pozostawia bez zmian. Skala 0/1.
- **Błąd:** po 1 dostawały rozwiązania nieuwzględniające przesunięcia o więcej niż pełny obrót, zamieniające cyfry i część znaków interpunkcyjnych lub zmieniające wielkość liter przy `k = 0`.
- **Zmiana i dowód:** dodano przesunięcia `+53`, `−53` i `0` oraz próbę z cyframi, łącznikiem, podkreśleniem i nawiasami. Przeszło 7 prób karty z izolacją w WSL i 3 istniejące regresje. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 283. `fiz-h-kwh-to-nie-kw` — sprawdzony

- **Kontrakt:** po 0,5 za energię 6 kWh (lub 21,6 MJ) i za wyjaśnienie, że student pomylił moc (kW) z energią (kWh).
- **Błąd:** „6 kWh lub 6 kW” i „Zużył 7 kWh” dostawały po 0,25, a obie poprawne odpowiedzi po 0,75.
- **Zmiana i dowód:** rubryka odrzuca alternatywy i zaprzeczenia wyniku oraz ocenia pomyłkę jednostek osobno. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 284. `adv-u-dowod-1-rownasie-2` — sprawdzony

- **Kontrakt:** po 0,5 za wskazanie skrócenia przez `a−b` i wyjaśnienie, że ten czynnik jest zerem. „Błąd jest w dzieleniu przez zero” identyfikuje krok i jego wadę.
- **Błąd:** poprawne „skrócić przez `a−b`” z wyjaśnieniem dostawało 0,5, a wskazanie przejścia do `a+b=b` z zerowym dzielnikiem dostało 0. Przypisanie błędu odejmowaniu oraz późniejsze stwierdzenie, że dzielenie jednak jest dozwolone, dostały po 1.
- **Zmiana i dowód:** rubryka wiąże zerowy czynnik z krokiem dzielenia i odrzuca zły krok lub wycofanie odpowiedzi w jawnej poprawce. Przeszło 9 prób karty i 4 istniejące regresje w WSL. Qwen: 1 → 1.
- **Poprawka (2026-12-24):** przepisane polecenie dostawało 1, bo samo zawiera „dzieląc przez (a−b)” i „a = b”. Liczy się teraz tylko tekst własny; zacytowanie jednego błędnego zdania nadal wskazuje krok (0,5). Dodano 6 prób.

### 285. `wiedza-u-doba-gwiazdowa` — sprawdzony

- **Kontrakt:** po 0,5 za przyczynę (ruch orbitalny wymaga dodatkowego obrotu) i za wyprowadzenie wielkości (ok. 1° dziennie, czyli 4 min, albo różnica ok. 1/365 doby).
- **Błąd:** „Bo Ziemia obraca się szybciej w nocy” i wyliczanka „orbita obrót 4 min” dostawały po 0,25, a poprawne wyprowadzenie z 1° i 24 h / 360 tylko 0,5.
- **Zmiana i dowód:** rubryka wymaga orbity i dodatkowego obrotu, a do drugiej połowy wyprowadzenia wielkości. Przeszło 14 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: dodatkowy kąt orbitalny, różnica T²/T_r ≈ 1/365 doby).

### 286. `logo-podstawy` — sprawdzony

- **Kontrakt:** po 0,25 za każde polecenie: `fd 50` naprzód o 50, `rt 90` w prawo o 90°, `pu` podnosi pióro (nie rysuje), `pd` opuszcza pióro (rysuje). Jawnie błędne twierdzenie ogranicza wynik do 0,5.
- **Błąd:** zamienione `pu`/`pd` dostały 0,25, a zła długość „naprzód o 100” 0,38.
- **Zmiana i dowód:** rubryka wiąże opis z poleceniem. Przy przeglądzie twierdzenia „pu rysuje” i „pd nie rysuje” stały się błędem (wymagają tego `test_1833` i `test_1834`). Przeszło 17 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 287. `vec-u-baza-zmiana` — sprawdzony

- **Kontrakt:** po 0,5 za metodę (układ α + β = 2, α − β = 1 albo macierz odwrotna bazy) i za wynik (3/2, 1/2) w tej kolejności.
- **Błąd:** odwrócona kolejność (1/2, 3/2) z metodą dostała 0,67, a poprawna metoda z macierzą odwrotną 0,5.
- **Zmiana i dowód:** rubryka czyta ostatnią parę i wymaga metody. Przy przeglądzie dodano granicę słowa, bo „(2,1) czyli” było brane za alternatywę. Przeszło 15 prób karty w WSL. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: układ równań, (3/2, 1/2)).

## Sprawdzenia zbiorcze

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-491c311959be` (RUBRIC `6d9b89a01b334cd6`). Względem `142b49d` zmieniło się dokładnie 50 kluczy, wszystkie z tej partii (41 rubryk, 10 treści zadań); poza partią nic.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian treści.
- `tools/v3_audyt.py`: 4/5 kontroli OK, 10 rozjazdów w komentarzach `TASK-SPEC-V3`. Raport jest identyczny z raportem z czystego `142b49d`.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru na `ts-491c311959be`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie dziewięć partii zgodnych.
- Wszystkie 29 rubryk z `core_extension_238_287`: odpowiedź wzorcowa 1, pusta 0, przepisane polecenie 0; `TaskSpec` v3 zgodny z zapisanym przebiegiem.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 69 min): 10456 zaliczonych, 249 pominiętych, 1 xfail, 40 niepowodzeń. Powtórka wszystkich 40 na tej kopii i na czystym `142b49d` dała 39 i 36 niepowodzeń. `test_1419` przeszedł w powtórce (niestabilny).
- Trzy niepowodzenia tylko na tej kopii:
  - `test_0436` (F0141) i `test_0681` to prawdziwe regresje kart 281 i 248, opisane w ich wpisach. Przy okazji poprawiono kartę 239 (przepisane polecenie dawało 0,5), a w karcie 253 zachowano strażnika z `integracja_review`.
  - `test_v3_blok13_audyt_poziomow.py::test_cli_unexpected_argument_does_not_echo_user_input` to limit 20 s w podprocesie. Uruchomiony osobno zawodzi tak samo na czystym `142b49d`, razem z dwoma innymi testami CLI tego pliku.
- Końcowa powtórka 40 niepowodzeń wraz z próbami partii (615 przypadków): 35 niepowodzeń, wszystkie występują też na czystym `142b49d`. Dwa bazowe (`test_result_reader_brak_models[symlink-report]`, `test_v3_blok7::test_a13`) tym razem przeszły; oba są niestabilne.

### Integracja z `master` (`f4cbb08`, karty 188–191)

- Partia była sprawdzana w osobnym worktree na `142b49d`. Pliki zmienione tylko tam przeniesiono bez zmian. Pięć plików zmienionych po obu stronach scalono ręcznie: `tools/dobor_rozszerzenia_rdzenia.py`, `localbench/tasks_version.py`, `localbench/v3/classification.py` i dokumenty partii 151–187 oraz 188–237.
- `tools/tasks_version.py`: zestaw `ts-34d92ba33618` (RUBRIC `817f20813cf24ece`). Względem `f4cbb08` zmieniły się 54 klucze: 50 z tej partii i cztery sprawdzone karty 188–191; poza nimi nic. `v3_migracja --check`: zgodny. `v3_audyt`: 4/5 OK, te same 10 rozjazdów. `rdzen_lista --check` (kod 0): 74 kandydatów, 0 przyjęć; zmieniła się tylko etykieta rejestru. `dobor --sprawdz`: dziewięć partii zgodnych.
- Testy obu partii, selektora i regresji dotykających zmienionych modułów (WSL): 1222 zaliczone, 8 pominiętych.
- Pełny zestaw (WSL, 66 min): 10530 zaliczonych, 249 pominiętych, 1 xfail, 39 niepowodzeń. 33 są na liście bazowej z `142b49d`. `test_cli_unexpected_argument_does_not_echo_user_input` zawodzi także na bazie, uruchomiony osobno (limit 20 s). Pięć testów skryptów powłoki (`test_minimum_python_313`, `test_shell_python313_fallback`) zawodzi tylko w tej kopii roboczej. Powodem są końce linii CRLF w plikach `*.sh` z 9 grudnia, mimo `eol=lf` w `.gitattributes`. Na świeżo wyciągniętej bazie te testy przechodzą, a integracja tych plików nie zmieniała.
