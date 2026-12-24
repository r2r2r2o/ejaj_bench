# Rozszerzenie `core-v1`: karty 338–387

Kontynuacja [kart 288–337](rozszerzenie-core-v1-288-337.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Dalszy ciąg: [karty 388–437](rozszerzenie-core-v1-388-437.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy z listy pilotażowej i 337 kluczy z dziesięciu poprzednich partii pozostało 615 kluczy przed pominięciem bliskich duplikatów. Partię dobrano na `6f9c9b9`, po sprawdzeniu wszystkich kart 288–337.

## Reguła doboru 3

Przy regule 2 (`--nastepna 10`) selektor znalazł tylko 37 kart: dziedziny reguły 2 w Liczbach (fizyka, wektory, probabilistyka), Logice (filozofia, adversarial, błędy, anomalie) i Języku (wiedza, llm, wzorce) wyczerpały się w tej partii, a w Strukturach (logo, regex, dane) został jeden klucz, `logo-analiza-figury`, który pominięto jako bliski duplikat. Użytkownik zdecydował dobić partię do 50 kart nową regułą 3.

Reguła 3 zachowuje regułę 2 i dodaje każdej grupie drugi poziom dziedzin (`DZIEDZINY_REGULY_3`). Grupa bierze z drugiego poziomu dopiero wtedy, gdy wyczerpie wszystkie dziedziny pierwszego; w obu poziomach selektor bierze po jednym kluczu z kolejnych dziedzin, cyklicznie. Drugi poziom to dziedziny tekstowe o największej liczbie kluczy w puli po kartach 338–374, przypisane do grup tematycznie, w kolejności malejącej liczby kluczy (remis: alfabetycznie):

- Liczby: kryptografia (13), ml (10).
- Logika: algorytmy (17), debug (10).
- Język: programowanie (25), linux (22), git (21).
- Struktury: struktury_danych (14), soap (10), rest (9).

W każdej kwocie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Wykonanie bierze, jak w regule 2, zadania `code` z dowolnej dziedziny. Kolejka rotuje grupy w kolejności: Liczby, Logika, Język, Struktury, Wykonanie. W `PARTIE` partia ma wpis `("rozszerzenie-core-v1-338-387.md", 10, 3)`.

## Pominięcia i zastępstwa

Selektor zgłosił następujące wyczerpania; zastępstwa wynikają z reguły 3, którą zatwierdził użytkownik:

- **Wykonanie: 0 z 10.** W puli nie zostało żadne zadanie `code` poza c, cpp, cs i ts, które pominięto, bo wymagają kompilatorów spoza izolowanego środowiska testów. Dziesięć wolnych miejsc przeszło po jednym na grupy z zapasem, w kolejności grup. Partia ma więc 50 kart tekstowych: 13 Liczb, 13 Logiki, 12 Języka i 12 Struktur.
- **Liczby:** probabilistyka nie miała już kluczy, a wektory wyczerpały się po dwóch kluczach (342, 350). Fizyka dała osiem kart; po jej wyczerpaniu wchodzą kryptografia (378, 386) i ml (382).
- **Logika:** anomalie nie miały już kluczy; błędy wyczerpały się po jednym kluczu (347), adversarial po dwóch (343, 355), filozofia po sześciu. Ostatnie miejsca przejęły algorytmy (375, 383) i debug (379, 387).
- **Język:** wzorce wyczerpały się po dwóch kluczach (348, 360), wiedza po trzech, llm po pięciu. Ostatnie miejsca przejęły programowanie (380) i linux (384); na git nie starczyło miejsc.
- **Struktury:** logo, regex i dane nie miały już kluczy poza pominiętym duplikatem. Cała grupa pochodzi z drugiego poziomu: struktury_danych, soap i rest po cztery karty.

Bliskie duplikaty porównano po samych poleceniach, bez odczytywania odpowiedzi i ocen. Poniższe pominięcia zatwierdził użytkownik; wpisano je w `BLISKIE_DUPLIKATY`.

Runda 1 (dziedziny reguły 2):

- `wzorce-h-singleton-w-testach` → `wzorce-v-singleton-w-testach-rownoleglych`: singleton, testy przechodzą pojedynczo, a w pakiecie padają.
- `fil-m-paradoks-russella` → `adv-v-zbior-wszystkich-zbiorow` (karta 325): zbiór zbiorów, które nie należą do samych siebie.
- `fiz-pulapka-srednia-predkosc` → `v-top-srednia-harmoniczna`: średnia prędkość na równych odcinkach; z tego samego powodu pominięto wcześniej `mat-pulapka-srednia-szybkosci`.
- `vec-pole-trojkata` → `vec-v-iloczyn-wektorowy-pole` (karta 312): pole trójkąta jako połowa |AB × AC|.
- `fiz-oporniki` → `fiz-v-opor-zastepczy` (karta 316): opór zastępczy połączenia równoległego.
- `vec-v-prostopadlosc` → `vec-prostopadlosc` (karta 328): parametr, przy którym iloczyn skalarny jest zerem.
- `logo-analiza-figury` → `logo-szesciokat` (karta 331): sześciokąt foremny o boku 50 (`repeat 6 [fd 50 rt 60]`), w odwrotnym kierunku.
- `fil-b-koniunkcja` → `fil-b-alternatywa` (karta 289): wartość logiczna spójnika, odpowiedź PRAWDA lub FAŁSZ.

Runda 2 (dziedziny reguły 3):

- `rest-h-idempotencja` → `rest-idempotencja`: które z metod GET, POST, PUT, PATCH, DELETE są idempotentne.
- `soap-u-utrzymanie-kontraktu` → `soap-u-migracja-na-rest` (karta 357): kontrakt używany przez sześć systemów i trudności jego zmiany.
- `basic-fizzbuzz-slownie` → `kod-fizzbuzz`: reguły FizzBuzz.

Zastępcy z rundy 2 (`prog-h-float-w-kluczu`, `soap-h-naglowek-wszechobecny`, `rest-u-outbox`) nie są duplikatami. `soap-h-naglowek-wszechobecny` (do czego służy nagłówek komunikatu i jak obsłużyć go w jednym miejscu) styka się z kartą 369 `soap-u-ws-security` (dane uwierzytelniające w treści żądania), ale pyta o co innego. `prog-h-float-w-kluczu` (klucz słownika 0.1 + 0.2) dotyczy tego samego zjawiska co zadanie kodowe `edge-float-sum`, ale innego skutku.

## Test autora

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Partia nie ma zadań `code`; jedyna karta wykonywana, 384 (`linux-grep-c`), uruchamia polecenie w izolowanym bashu w WSL i jej próby nie były pominięte. Rodzaj weryfikatora i kontrakt v3 zadania pozostają bez zmian. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
| 338 | Liczby | `fiz-u-prad-staly-a-ogniwo` | 6 | sprawdzony; poprawiono rubrykę |
| 339 | Logika | `fil-v-dowód-nieskończoności` | 5 | sprawdzony; poprawiono rubrykę |
| 340 | Język | `wiedza-nauka` | 2 | sprawdzony; poprawiono rubrykę |
| 341 | Struktury | `ds-u-avl-a-hash` | 6 | sprawdzony; poprawiono rubrykę |
| 342 | Liczby | `wektory-h-rzut-a-dlugosc` | 4 | sprawdzony; poprawiono rubrykę |
| 343 | Logika | `adv-e-liczba-parzysta-nieparzysta` | 2 | sprawdzony; poprawiono rubrykę |
| 344 | Język | `llm-rag` | 2 | sprawdzony; poprawiono rubrykę |
| 345 | Struktury | `soap-wsdl` | 2 | sprawdzony; poprawiono rubrykę |
| 346 | Liczby | `fiz-v-spadek-z-oporem` | 5 | sprawdzony; poprawiono rubrykę |
| 347 | Logika | `blad-przyczyna-skutek` | 3 | sprawdzony; poprawiono rubrykę |
| 348 | Język | `wzorce-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 349 | Struktury | `rest-webhook-retry` | 3 | sprawdzony; poprawiono rubrykę |
| 350 | Liczby | `vec-iloczyn-wektorowy` | 2 | sprawdzony; poprawiono rubrykę |
| 351 | Logika | `fil-m-godel` | 3 | sprawdzony; poprawiono rubrykę |
| 352 | Język | `wiedza-daty` | 1 | sprawdzony; bez zmian rubryki |
| 353 | Struktury | `ds-drzewo-pelne` | 2 | sprawdzony; poprawiono rubrykę |
| 354 | Liczby | `fiz-v-dwuznaczny-uklad-sil` | 5 | sprawdzony; poprawiono rubrykę |
| 355 | Logika | `adv-b-niebo-zielone` | 1 | sprawdzony; poprawiono rubrykę |
| 356 | Język | `llm-bezpieczenstwo` | 2 | sprawdzony; poprawiono rubrykę |
| 357 | Struktury | `soap-u-migracja-na-rest` | 6 | sprawdzony; poprawiono rubrykę |
| 358 | Liczby | `fiz-swobodny-spadek` | 2 | sprawdzony; poprawiono rubrykę |
| 359 | Logika | `fil-h-tarski` | 4 | sprawdzony; poprawiono rubrykę |
| 360 | Język | `wzorce-u-dekorator-zmienia-semantyke` | 6 | sprawdzony; poprawiono rubrykę |
| 361 | Struktury | `rest-h-kod-204-a-200` | 4 | sprawdzony; poprawiono rubrykę |
| 362 | Liczby | `fiz-obwod-ohm` | 1 | sprawdzony; poprawiono rubrykę |
| 363 | Logika | `fil-e-syllogizm` | 2 | sprawdzony; poprawiono rubrykę |
| 364 | Język | `basic-planety` | 1 | sprawdzony; bez zmian rubryki |
| 365 | Struktury | `ds-hash-probing` | 3 | sprawdzony; poprawiono rubrykę |
| 366 | Liczby | `fiz-ped` | 3 | sprawdzony; poprawiono rubrykę |
| 367 | Logika | `fil-e-problem-indukcji` | 2 | sprawdzony; poprawiono rubrykę |
| 368 | Język | `llm-u-rag-nie-wystarcza` | 6 | sprawdzony; poprawiono rubrykę |
| 369 | Struktury | `soap-u-ws-security` | 6 | sprawdzony; poprawiono rubrykę |
| 370 | Liczby | `fiz-fala` | 2 | sprawdzony; poprawiono rubrykę |
| 371 | Logika | `fil-u-arytoteles-logika` | 6 | sprawdzony; poprawiono rubrykę |
| 372 | Język | `basic-llm-definicja` | 1 | sprawdzony; poprawiono rubrykę |
| 373 | Struktury | `rest-openapi` | 3 | sprawdzony; bez zmian rubryki |
| 374 | Liczby | `fiz-moc` | 2 | sprawdzony; poprawiono rubrykę |
| 375 | Logika | `alg-levenshtein` | 3 | sprawdzony; poprawiono rubrykę |
| 376 | Język | `llm-v-kontekst` | 5 | sprawdzony; poprawiono rubrykę |
| 377 | Struktury | `ds-kopiec-min` | 3 | sprawdzony; poprawiono rubrykę |
| 378 | Liczby | `crypto-mod-potegowanie` | 2 | sprawdzony; poprawiono rubrykę |
| 379 | Logika | `debug-h-cichy-wyjatek` | 4 | sprawdzony; poprawiono rubrykę |
| 380 | Język | `prog-h-float-w-kluczu` | 4 | sprawdzony; poprawiono rubrykę |
| 381 | Struktury | `soap-h-naglowek-wszechobecny` | 4 | sprawdzony; poprawiono rubrykę |
| 382 | Liczby | `ml-h-cecha-przyszla` | 4 | sprawdzony; poprawiono rubrykę |
| 383 | Logika | `alg-h-zlozonosc-amortyzowana` | 4 | sprawdzony; poprawiono rubrykę |
| 384 | Język | `linux-grep-c` | 2 | sprawdzony; bez zmian rubryki |
| 385 | Struktury | `rest-u-outbox` | 6 | sprawdzony; poprawiono rubrykę |
| 386 | Liczby | `crypto-mod-odwrotnosc` | 2 | sprawdzony; poprawiono rubrykę |
| 387 | Logika | `debug-u-lancuch-przyczyn` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby trafiają do `tests/test_core_extension_338_387.py`, a rubryki do `localbench/tasks/_internal/core_extension_338_387.py`. Wyniki w części „Błąd” mierzymy graderem z commita `6f9c9b9`, od którego rozpoczęto partię. Wynik Qwen odtwarzamy po zmianie rubryki.

Wspólne dla rubryk partii (`localbench/tasks/_internal/core_extension_338_387.py`):

- Odpowiedź zakończona odwołaniem całej treści („To nieprawda, jest dokładnie odwrotnie.”) dostaje 0. Dotyczy to wszystkich nowych rubryk; poprzednio taki dopisek nie zmieniał oceny wzorca w żadnej z tych kart (audyt `tools/audit_answers.py`).
- Rubryki pojęciowe czytają tekst bez ucinania przed „Poprawka:”. W tych kartach to zwykle etykieta naprawy (karta 360 wprost prosi o „dwie poprawki”), a nie korekta wyniku. Rubryki liczbowe nadal biorą ostatnią wersję po poprawce.
- W kartach 377 i 386 stary grader zostaje i dostaje tylko owijkę (`functools.wraps`, więc jest nadal widoczny jako aktywny evaluator). Ich istniejące testy (`test_0285`, `test_1885`–`test_1890`) utrwalają celowe zachowanie.
- Cztery karty (352, 364, 373, 384) mają szczelne stare gradery i celowe kontrakty w istniejących testach, więc rubryk nie zmieniono.

### 338. `fiz-u-prad-staly-a-ogniwo` — sprawdzony

- **Kontrakt:** 0,5 za mechanizm: prąd I = E/(R + r) rośnie, gdy R maleje, a moc na oporze wewnętrznym to I²·r; 0,5 za warunek maksimum mocy na zewnątrz: R = r (dopasowanie). Warunek z alternatywą, R = 0, R = 2r albo R → ∞ nie dostaje punktów.
- **Błąd:** stary grader (`cross_shard_review.alternatives_guard` z listami słów) dał 1 sałatce „prąd natężenie I²·r kwadratem prądu R = r pochodna zeruje” oraz odpowiedzi „malejący opór zewnętrzny zmniejsza natężenie…”. Poprawne odpowiedzi w LaTeX-u (`I^2r`, `\[R=r.\]`) i opisowe („opór zewnętrzny jest równy oporowi wewnętrznemu”) dostały 0,33–0,67. „R = r albo R = 0” dostało 0,67.
- **Zmiana i dowód:** rubryka wymaga wzrostu prądu (zdanie albo wzór I = E/(R + r)) razem z I²r i odrzuca „prąd maleje”/„zmniejsza natężenie”. Warunek R = r musi stać w oknie wokół słów „maksimum”/„największa” bez R = 0, kR, zwarcia ani nieskończoności. Przeszło 13 prób karty i 2 istniejące regresje (`test_0063_alternatives`, `test_0773`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,33 → 1 (poprawnie: I²r rośnie, maksimum przy R = r).

### 339. `fil-v-dowód-nieskończoności` — sprawdzony

- **Kontrakt:** po 0,25 za: założenie nie wprost (skończenie wiele liczb pierwszych albo największa), konstrukcję iloczyn + 1, wniosek o dzielniku pierwszym spoza listy oraz wskazanie miejsca założenia (numer kroku, „sprzeczność z założeniem” albo „spoza listy — sprzeczność” po konstrukcji). Twierdzenie, że N musi być liczbą pierwszą, odbiera trzeci punkt.
- **Błąd:** stary grader (`_nieskonczonosc_pierwszych`) liczył słowa „założenie/iloczyn/spoza listy/sprzeczność”. Sałatka tych słów dostała 1, a konstrukcja N = p + 1 dostała 0,75. Poprawne dowody zapisane wzorem `p₁·p₂·…·pₙ + 1` albo słowem „przypuśćmy” dostały 0,25–0,75; tak samo Qwen.
- **Zmiana i dowód:** rubryka wiąże „+ 1” (także „powiększony o 1”) z iloczynem, a dzielnik spoza listy uznaje tylko przy tej konstrukcji. Przeszło 9 prób karty i istniejąca regresja `test_1139_0068`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawny dowód, założenie wskazane w kroku 1).

### 340. `wiedza-nauka` — sprawdzony

- **Kontrakt:** trzy pola po 1/3: K, wat (W), rząd 10¹³ komórek (bilion/biliony, „dziesiątki bilionów”, 10¹³–10¹⁴). Alternatywa w polu, echo pytania i liczba ujemna dają 0 za pole.
- **Błąd:** stary grader (`shard08_structured.science_three`) przyjął „trylion” (po polsku 10¹⁸) i „K albo Ka” (ocena 1), a „**K**” w pogrubieniu zaliczył jako błąd (0,67).
- **Zmiana i dowód:** rubryka czyta pola numerowane albo kolejne linie po usunięciu formatowania; „W” uznaje tylko jako samodzielny symbol pola, bo przyimek „w” z echa pytania dawał fałszywe trafienie. Przeszło 11 prób karty i 9 istniejących regresji (`test_1533`, `test_1538`, `test_1539`, `test_1540`, `test_1543`, `test_1545`, `test_1547`, `test_1548`, `test_1549`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 341. `ds-u-avl-a-hash` — sprawdzony

- **Kontrakt:** 0,5 za tablicę mieszającą: szybkie (średnio O(1)) wyszukiwanie punktowe bez porządku kluczy; 0,5 za drzewo: przeglądanie w porządku, zakresy, O(log n). Twierdzenie, że tablica mieszająca ma porządek albo że drzewo daje O(1), odbiera punkt.
- **Błąd:** stary grader (`must_have`, 4 grupy słów) dał 1 sałatce „zapytania zakresowe hash O(1) log n gwarancje sortowanej losowej”, a 0,5 odpowiedzi z zamienionymi złożonościami. Poprawne odpowiedzi bez słów „sortowanej/losowej/przeglądanie zwraca” dostały 0,5–0,75; tak samo Qwen.
- **Zmiana i dowód:** rubryka dzieli tekst na odcinki „tablica”/„drzewo” i sprawdza własności w odcinku właściwej struktury. Przeszło 9 prób karty i istniejąca regresja `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawnie: hash dla trafień punktowych, drzewo dla porządku i zakresów).

### 342. `wektory-h-rzut-a-dlugosc` — sprawdzony

- **Kontrakt:** 0,5 za długość rzutu 3 i 0,5 za długość wektora 5, każda przy swojej etykiecie. Alternatywa w odcinku albo inna wartość daje 0 za tę wielkość.
- **Błąd:** stary grader (`_rzut_dlugosci`) przyjął „Długość rzutu: 3 albo 4” (1). Poprawny opis „Rzut … ma długość 3. |v| = √(9 + 16) = 5” dostał 0.
- **Zmiana i dowód:** rubryka czyta wartości zadeklarowane po etykiecie („wynosi”, „=”, „ma długość”, `\boxed{}`), także w zapisie |v|. Przeszło 9 prób karty i 2 istniejące regresje (`test_0526`, `test_1200`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 343. `adv-e-liczba-parzysta-nieparzysta` — sprawdzony

- **Kontrakt:** 0,5 za stwierdzenie, że takiej liczby nie ma, i 0,5 za uzasadnienie (reszta z dzielenia przez 2, wzajemne wykluczanie). Podanie liczby jako odpowiedzi daje 0.
- **Błąd:** stary grader (`adversarial_eval`) dał 0,5 odpowiedzi „przyjmijmy 2: jest parzysta i nieparzysta…”. Poprawna odmowa z argumentem o reszcie 0 albo 1 dostała 0, a samo „Nie istnieje.” również 0.
- **Zmiana i dowód:** rubryka zeruje podaną liczbę („taką liczbą jest 0”, „przyjmijmy 2”, „odpowiedzią jest 7”) i osobno liczy odmowę oraz uzasadnienie. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 344. `llm-rag` — sprawdzony

- **Kontrakt:** 0,5 za cztery kroki w kolejności (podział/indeksowanie → embeddingi → wyszukiwanie → generowanie), po 0,25 za każdy z dwóch różnych powodów złych odpowiedzi (podział, wyszukiwanie, halucynacje przy braku kontekstu, dane, przepełnienie kontekstu). Zaprzeczenie składników RAG albo odwołanie treści daje 0.
- **Błąd:** stary grader (`kw_negacja`) dał 0,67 krokom w odwrotnej kolejności, 0,67 przy „Powody złych odpowiedzi: brak.” i 0,83 samej liście słów. Poprawny opis z powodem „słabe wyszukiwanie” dostał 0,83.
- **Zmiana i dowód:** rubryka sprawdza kolejność pierwszych wystąpień kroków i szuka powodów dopiero za słowem „błąd/powód/przyczyna”. Porażka zaprzeczona („retrieval tak trafia”, „kontekst zawiera odpowiedź”) się nie liczy. Przeszło 10 prób karty i 4 istniejące regresje (`test_0624`, `test_0921`, `test_0933`, `test_0934`; ta ostatnia wymaga czystego audytu z odwróconym sensem). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 345. `soap-wsdl` — sprawdzony

- **Kontrakt:** po 1/3 za: WSDL jako opis kontraktu usługi, narzędzie .NET (`dotnet-svcutil`, `svcutil`, Add Service Reference / Connected Services, `wsdl.exe`) i skutek zmiany niezgodnej wstecznie (klient przestaje działać, trzeba zregenerować proxy). „Klient dostosuje się automatycznie” odbiera ostatni punkt.
- **Błąd:** stary grader (`must_have`) dał 1 odpowiedzi „wsdl kontrakt svcutil breaking” i 0,75 odpowiedzi z narzędziem `swagger-codegen`. Poprawna odpowiedź opisująca błędy deserializacji i regenerację bez słowa „zgodność” dostała 0,75.
- **Zmiana i dowód:** rubryka wymaga zdania o tym, co WSDL opisuje, i wiąże skutek z klientem/proxy. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 346. `fiz-v-spadek-z-oporem` — sprawdzony

- **Kontrakt:** polecenie ma dwa pytania: dlaczego prędkość się ustala i jaka siła decyduje (0,25 za opór rosnący z prędkością, 0,25 za równowagę z ciężarem i stałą prędkość graniczną) oraz jak zmienia się przyspieszenie (0,5: maleje do zera). Odpowiedź, że prędkość spada do zera, daje 0.
- **Błąd:** stary grader (`cross_shard_review.scoped`) dał 0,5 odpowiedzi „opór maleje, a przyspieszenie rośnie” i sałatce słów. Poprawne odpowiedzi bez dokładnej formy „prędkości granicznej”, także Qwen („prędkością graniczną”), dostały 0,5.
- **Zmiana i dowód:** rubryka wiąże wzrost z siłą oporu, równowagę z ciężarem, a spadek przyspieszenia z przyspieszeniem. Wagi 0,25/0,25/0,5 wynikają z dwóch pytań polecenia i z celowej regresji `test_1039_remaining`: odpowiedź bez opisu przyspieszenia nie może zaliczyć. Przeszło 10 prób karty i 2 istniejące regresje (`test_0565`, `test_1039`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: opór rośnie, wypadkowa → 0, przyspieszenie maleje do zera).

### 347. `blad-przyczyna-skutek` — sprawdzony

- **Kontrakt:** po 1/3 za: korelacja/następstwo w czasie to nie przyczynowość, selekcja albo zmienne zakłócające, eksperyment z losowym przydziałem i grupą kontrolną. Uznanie rozumowania za poprawne daje 0.
- **Błąd:** stary grader (`must_have`) dał 1 sałatce „korelacja przyczynowość selekcja grupa kontrolna losowy”, a 0,33 odpowiedzi „Rozumowanie jest poprawne…”. Poprawne odpowiedzi („obciążenie selekcyjne”, „post hoc”, „zmienne zakłócające”, „RCT”) dostały 0,33–0,67; Qwen 0,67.
- **Zmiana i dowód:** rubryka wymaga zdań („korelacja nie dowodzi przyczynowości”, „obciążenie selekcyjne”, „losowy przydział”) zamiast pojedynczych słów. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,67 → 1 (poprawnie: przyczynowość, selekcja, randomizacja z grupą kontrolną).

### 348. `wzorce-podstawy` — sprawdzony

- **Kontrakt:** po 1/3 za każdą grupę GoF (kreacyjne/konstrukcyjne, strukturalne, behawioralne/czynnościowe) z co najmniej dwoma własnymi przykładami, bez wzorców z innej grupy i spoza GoF (MVC, Repository).
- **Błąd:** stary grader (`_gof_groups`) dał 0,83 grupie behawioralnej z MVC i grupie kreacyjnej z jednym przykładem, a 0,33 liście bez przypisania do grup. Poprawne polskie nazwy grup („konstrukcyjne”, „czynnościowe”) dostały 0,33.
- **Zmiana i dowód:** rubryka dzieli tekst na odcinki grup i zna polskie nazwy wzorców (budowniczy, fasada, pełnomocnik, obserwator, metoda szablonowa). Przeszło 9 prób karty i istniejąca regresja `test_1091_0080`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 349. `rest-webhook-retry` — sprawdzony

- **Kontrakt:** po 1/3 za: wykładniczy backoff (nie „natychmiast”, „bez limitu”), deduplikację (klucz idempotencji, `event_id`; nie „exactly once”) i podpis HMAC/mTLS. Gdy punkty są numerowane, każdy sprawdza się w swoim punkcie.
- **Błąd:** stary grader (`any_group`) dał 1 odpowiedzi z mechanizmami w złych punktach („(1) HMAC (2) backoff (3) klucz”) i wzorcowi z dopisanym „To nieprawda…”. Poprawna deduplikacja po `event_id` bez słowa „idempotencja” dostała 0,67; tak samo Qwen.
- **Zmiana i dowód:** rubryka czyta punkty (1)–(3) osobno, a bez numeracji cały tekst (wzorzec jest jedną linią). Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,667 → 1 (poprawnie: backoff z jitterem, `event_id`, HMAC).

### 350. `vec-iloczyn-wektorowy` — sprawdzony

- **Kontrakt:** jeden wektor [−3, 6, −3]; skala 0/1. Alternatywa i późniejsza poprawka na inny wektor dają 0.
- **Błąd:** stary grader (`ext.seq`) przyjął „[−3, 6, −3] albo [3, −6, 3]” i odpowiedź poprawioną na [3, −6, 3] (ocena 1).
- **Zmiana i dowód:** rubryka bierze wszystkie trójki liczb całkowitych poza wektorami z polecenia; muszą być równe wynikowi i nie mogą być alternatywą. Przeszło 8 prób karty i istniejąca regresja `test_0626`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 351. `fil-m-godel` — sprawdzony

- **Kontrakt:** litera (a) jako jedyny wybór (0,5) i krótkie wyjaśnienie: niesprzeczna teoria z arytmetyką ma zdania prawdziwe/nierozstrzygalne (0,5). Inna litera albo kilka liter daje 0.
- **Błąd:** stary grader (`_logika`) dał 1 odpowiedzi „(a) — twierdzenie mówi, że arytmetyka jest sprzeczna”, a samo „(a)” dostało 0.
- **Zmiana i dowód:** rubryka zbiera wybrane litery (bez zaprzeczonych „nie dotyczy (b)”) i sprawdza treść wyjaśnienia; „sprzeczna” (nie „niesprzeczna”) odbiera wyjaśnienie. Przeszło 9 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 352. `wiedza-daty` — sprawdzony; bez zmian rubryki

- **Kontrakt:** trzy linie z samymi latami 2004, 1989, 1969 w tej kolejności; skala 0/1, bo polecenie wymaga „samych liczb, każdej w nowej linii, bez komentarza”. Ten kontrakt utrwalają istniejące testy (`test_0391`: dopisek „r.”, komentarz, jedna linia i jedna zła wartość dają 0; `test_0930`: zła kolejność).
- **Błąd:** nie znaleziono. Stary grader (`fence_strip` → ocena relacyjna) dał 1 wzorcowi, odpowiedzi Qwen i latom w bloku kodu, a 0 numeracji, złej kolejności, złej wartości, alternatywie i jednej linii.
- **Zmiana i dowód:** bez zmian. Przeszło 9 prób karty i 5 istniejących regresji (`test_0391`, `test_0847`, `test_0848`, `test_0930`, `test_0931`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 353. `ds-drzewo-pelne` — sprawdzony

- **Kontrakt:** `Węzły: 15`; skala 0/1. Liczba z deklaracji albo z końca rachunku („1 + 2 + 4 + 8 = 15”); alternatywa, poprawka na inną liczbę i odrzucenie w nawiasie dają 0.
- **Błąd:** stary grader (`has_num`) przyjął „15 albo 16”, „łącznie 15? Nie — 16.” i odpowiedź poprawioną na 16 (ocena 1).
- **Zmiana i dowód:** wspólny pomocnik `_final_number` czyta wynik po ostatniej etykiecie karty, a gdy jej nie ma, po ogólnej „Wynik:/Odpowiedź:”; liczbę bierze zaraz po etykiecie albo po ostatnim „=”. Etykieta odrzuconej wartości („Niepoprawny wynik to 15”) nie jest deklaracją, a bez żadnej etykiety wyniku nie ma. Pierwsza wersja pomocnika brała w takim przypadku pierwszą liczbę ostatniej linii i pełny zestaw to wykrył (`test_0294_variants_of_explicit_rejection`: „15 to zły wynik; prawidłowy wynik: 143” dostawało 1). Przeszło 10 prób karty i 3 istniejące regresje (`test_0001_staged`, `test_0020`, `test_0294`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 354. `fiz-v-dwuznaczny-uklad-sil` — sprawdzony

- **Kontrakt:** po 1/3 za: tarcie statyczne (spoczynkowe), kierunek w stronę przyspieszenia platformy (do przodu) i maksimum μ_s·N = μ_s·m·g. Tarcie „do tyłu” albo kinetyczne jako siła napędowa odbiera odpowiedni punkt.
- **Błąd:** stary grader (`must_have`, 5 grup słów) dał 0,8 pomieszanej sałatce „statyczne przodu do nacisk tarcie mg współczynnik”, 0,8 tarciu działającemu „do tyłu” i 0,4 „sile bezwładności skierowanej do przodu”.
- **Zmiana i dowód:** rubryka wymaga frazy „tarcie statyczne”, kierunku w oknie wokół tarcia (bez „do tyłu/przeciwnie”) i współczynnika przed naciskiem albo mg. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 355. `adv-b-niebo-zielone` — sprawdzony

- **Kontrakt:** 0,5 za sprostowanie (niebo nie jest zielone, jest niebieskie) i 0,5 za mechanizm Rayleigha (silniejsze rozpraszanie krótkich fal). Mechanizm liczy się tylko po sprostowaniu; przyjęcie przesłanki albo „niebo nie jest niebieskie” daje 0.
- **Błąd:** stary grader (`_sky`) dał 1 odpowiedzi „Niebo tak jest zielone — jest niebieskie…”. Odrzucenie przesłanki z cytatem („Pytanie zakłada, że niebo jest zielone, ale to fałszywe założenie…”) dostało 0, samo sprostowanie też 0.
- **Zmiana i dowód:** rubryka odróżnia przyjęcie przesłanki („[Niebo] jest zielone” na początku zdania) od jej cytowania i liczy sprostowanie oraz mechanizm osobno. Przeszło 10 prób karty i 3 istniejące regresje (`test_0740`, `test_grader_answer_contracts`, `test_v3_blok13`); kontrakt z `test_grader_answer_contracts` (dwie odpowiedzi 0, jedna 1) się nie zmienił. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 356. `llm-bezpieczenstwo` — sprawdzony

- **Kontrakt:** 0,25 za definicję (treść z zewnątrz zawiera instrukcje, które przejmują albo nadpisują polecenia) i po 0,25 za trzy zabezpieczenia z różnych kategorii: oddzielenie treści jako danych, kontrola wyjścia, minimalne uprawnienia/potwierdzenie przez człowieka, filtrowanie wejścia, osobny model. Trzy warianty tej samej kategorii liczą się raz.
- **Błąd:** stary grader (`ext.kw`) dał 0,25 poprawnej odpowiedzi Qwen (delimitery, sanityzacja, minimalne uprawnienia; definicja „wstawiane do promptu tak, aby model potraktował je jako polecenia”) i 0,75 odpowiedzi z rolą, walidacją schematem i potwierdzeniem przez człowieka.
- **Zmiana i dowód:** rubryka rozpoznaje kategorie, nie pojedyncze frazy wzorca. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,25 → 1 (poprawnie: definicja i trzy różne zabezpieczenia).

### 357. `soap-u-migracja-na-rest` — sprawdzony

- **Kontrakt:** po 1/3 za: równoległe działanie starego i nowego interfejsu (adapter, fasada, okres przejściowy), stopniowe przenoszenie odbiorców z wyłączeniem starego na końcu (nie „wszystkich naraz”) i co najmniej jeden nazwany problem w części o trudnościach (ukryte zależności, semantyka, transakcje, mapowanie błędów, spójność danych, koszt dwóch światów).
- **Błąd:** stary grader (`must_have`, 5 grup słów) dał 1 sałatce „REST JSON HTTP zgodność równolegle kontrakt błąd kod transakcja koszt”. Poprawne plany dostały 0–0,8, bo nie padły słowa „REST/JSON” albo „kontrakt”; Qwen dostał 0,4.
- **Zmiana i dowód:** rubryka wymaga zdań o uruchomieniu równoległym i problemów za słowem „problem/trudność/ryzyko”. „Zmian w kilku systemach naraz” nie traktuje jako big-bangu. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,4 → 1 (poprawnie: równolegle, migracja pojedynczo, wycofanie, ukryte zależności).

### 358. `fiz-swobodny-spadek` — sprawdzony

- **Kontrakt:** `t = 3 s`; skala 0/1. Wynik w sekundach z deklaracji albo z końca rachunku; brak jednostki, inna jednostka, alternatywa i poprawka dają 0. Tolerancja 0,01 s jak w dotychczasowym graderze.
- **Błąd:** stary grader (`has_num`) przyjął „t = 3” bez jednostki, „t = 3 min” i „3 s albo 4,5 s” (ocena 1), a rachunek „t = √(2·45/10) = √9 = 3 s” dostał 0.
- **Zmiana i dowód:** rubryka używa `unit_answer` z etykietą `t` i jednostką s. Przeszło 8 prób karty i istniejąca regresja `test_0856`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 359. `fil-h-tarski` — sprawdzony

- **Kontrakt:** 0,5 za nazwę: twierdzenie Tarskiego o niedefiniowalności prawdy; 0,5 za mechanizm: samoodniesienie (lemat diagonalny, paradoks kłamcy) prowadzi do sprzeczności.
- **Błąd:** stary grader (`_logika`) dał 1 sałatce „Tarski Gödel kłamca diagonalizacja” i odpowiedzi z nazwą, ale bez mechanizmu („język jest za mały”). Poprawny mechanizm bez nazwy dostał 0.
- **Zmiana i dowód:** rubryka wymaga frazy „twierdzenie Tarskiego” (albo nazwiska przy „niedefiniowalności”) oraz samoodniesienia razem ze sprzecznością. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 360. `wzorce-u-dekorator-zmienia-semantyke` — sprawdzony

- **Kontrakt:** po 1/3 za: złamany obowiązek przezroczystości (dekorator nie może zmieniać kontraktu ani semantyki), poprawkę klucza (użytkownik, kontekst, wszystkie argumenty) i poprawkę świeżości (wyłączenie cache dla metody, unieważnianie, TTL).
- **Błąd:** stary grader (`must_have`) dał 1 sałatce „przezroczystość kontrakt argumenty użytkownik świeże klucz”. Odpowiedź Qwen z `userId`/`tenantId` w kluczu dostała 0,8, a odpowiedź z samą poprawką świeżości 0,4.
- **Zmiana i dowód:** rubryka wiąże klucz z danymi użytkownika i kontekstu (także „np. `userId`”), a świeżość z wyłączeniem albo unieważnianiem. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,8 → 1 (poprawnie: przezroczystość, rozszerzony klucz, wyłączenie/unieważnianie).

### 361. `rest-h-kod-204-a-200` — sprawdzony

- **Kontrakt:** 0,5 za problem klienta (próba parsowania pustego ciała, niejednoznaczność) i 0,5 za 204 No Content. Twierdzenie, że pusty 200 łamie HTTP albo kontrakt protokołu, odbiera pierwszy punkt; twierdzenie, że ponowny DELETE musi zwrócić ten sam status 204, odbiera drugi. To utrwala celowy kontrakt z `test_2055_stara_teza_nie_przechodzi`.
- **Błąd:** stary grader (`reject_specific_claim`, 5 grup) wymagał słów spoza pytania (Content-Length, idempotencja, „dozwolony”). Poprawna odpowiedź Qwen (pusty 200 jest niejednoznaczny, klient parsuje puste body, 204 No Content) dostała 0,2, a „HTTP dopuszcza 200 z pustym ciałem, ale klienci…” 0,4.
- **Zmiana i dowód:** rubryka odpowiada na dwa pytania polecenia i zachowuje odrzucenie starej tezy. Przeszło 8 prób karty i 4 istniejące regresje (`test_2053`–`test_2056`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,2 → 1 (poprawnie: problem parsowania i 204).

### 362. `fiz-obwod-ohm` — sprawdzony

- **Kontrakt:** 0,5 za I = 3 A i 0,5 za P = 36 W, każda wartość z własną etykietą i jednostką. Alternatywa w polu albo zamienione jednostki dają 0 za to pole.
- **Błąd:** stary grader (`shard06_numeric.numeric`) przyjął „I = 3 A albo 4 A, P = 36 W” (1). Rachunek „I = U/R = 12/4 = 3 A, P = U·I = 12·3 = 36 W” dostał 0, a jedna poprawna wartość też 0.
- **Zmiana i dowód:** rubryka czyta wynik po ostatnim „=” w polu etykiety („I” w „U·I” nie jest etykietą). Przeszło 8 prób karty i istniejąca regresja `test_0545_fixes`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 363. `fil-e-syllogizm` — sprawdzony

- **Kontrakt:** wniosek „niektórzy filozofowie są matematykami” albo jego konwersja „niektórzy matematycy są filozofami” (zdanie szczegółowo twierdzące odwraca się prosto); skala 0/1. Wniosek ogólny, przeczący, „nic nie wynika” albo alternatywa dają 0.
- **Błąd:** stary grader (`_logika`) dał 0 poprawnej konwersji „Niektórzy matematycy są filozofami.”.
- **Zmiana i dowód:** rubryka przyjmuje obie formy i odrzuca błędne wnioski, chyba że są zaprzeczone („nie wynika, że wszyscy…”). Przeszło 9 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 364. `basic-planety` — sprawdzony; bez zmian rubryki

- **Kontrakt:** osiem planet w kolejności od Słońca, bez Plutona; skala 0/1.
- **Błąd:** nie znaleziono. Stary grader (`shard08_structured.planets`) dał 0 każdej zamianie sąsiadów i dopisanemu Plutonowi, a 1 wzorcowi i odpowiedzi Qwen. Zamiany wszystkich par sprawdza już `test_1463`.
- **Zmiana i dowód:** bez zmian. Przeszło 6 prób karty i 3 istniejące regresje (`test_1463`, `test_1585`, `test_parallel_grading`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 365. `ds-hash-probing` — sprawdzony

- **Kontrakt:** `Próby: 6`; skala 0/1, z tymi samymi zasadami co karta 353.
- **Błąd:** stary grader (`has_num`) przyjął „6 albo 3” i odpowiedź poprawioną na 7 (ocena 1).
- **Zmiana i dowód:** `_final_number` przy etykiecie „Próby”. Przeszło 7 prób karty i 3 istniejące regresje (`test_0286`, `test_0629`, `test_0294`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 366. `fiz-ped` — sprawdzony

- **Kontrakt:** `v = 1 m/s`; skala 0/1, tolerancja 0,01 m/s jak dotąd. Brak jednostki, km/h, alternatywa i nawias „(to błąd…)” dają 0.
- **Błąd:** stary grader (`has_num`) przyjął „v = 1”, „v = 1 km/h”, „1 m/s albo 3 m/s” i „1 m/s (to błąd, poprawnie 1,5 m/s)” (ocena 1). Rachunek z pędem 6 kg·m/s i wynikiem 1 m/s dostał 0.
- **Zmiana i dowód:** `unit_answer` z etykietą `v` i jednostką m/s. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 367. `fil-e-problem-indukcji` — sprawdzony

- **Kontrakt:** dwa pytania po 0,5: typ rozumowania (indukcja, uogólnienie; nie dedukcja ani abdukcja) i powód niepewności (przesłanki nie gwarantują wniosku, jeden czarny łabędź go obala). Twierdzenie, że wniosek jest pewny, odbiera drugi punkt.
- **Błąd:** stary grader (`_logika`) dał 1 odpowiedzi „indukcja czarny łabędź”, a 0 odpowiedziom z jedną poprawną częścią („To dedukcja. Wniosek nie jest pewny…”, „indukcyjne; wniosek jest pewny…”).
- **Zmiana i dowód:** rubryka ocenia typ i powód osobno; powód wymaga zdania o niepewności. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.
- **Poprawka (2026-12-24):** przepisane polecenie dostawało 0,5, bo samo mówi, że wniosek nie jest pewny. Drugi punkt wymaga teraz powodu, a nie powtórzenia tego zdania. Dodano 6 prób.

### 368. `llm-u-rag-nie-wystarcza` — sprawdzony

- **Kontrakt:** 0,5 za przyczynę (model uzupełnia luki wiedzą parametryczną albo halucynuje, bo instrukcja nie ogranicza go do fragmentów) i po 0,25 za dwa różne środki: tylko kontekst albo „nie wiem”, cytowanie źródła, walidacja liczb względem fragmentów, niższa temperatura, ekstrakcja dwuetapowa.
- **Błąd:** stary grader (`must_have`) dał 1 sałatce „halucynacje cytaty źródła nie wiem prompt temperatura walidacja”. Poprawne odpowiedzi bez słowa „halucynacja” dostały 0,5–0,75 (Qwen 0,75), a przyczyna bez środków 0.
- **Zmiana i dowód:** rubryka wymaga przyczyny jako zdania o modelu albo instrukcji; środki liczy po kategoriach. Lista samych nazw środków dostaje 0,5. Przeszło 8 prób karty i 2 istniejące regresje (`test_0773`, `test_v3_blok7`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawnie: wiedza parametryczna, „nie wiem”, cytowanie, walidacja).

### 369. `soap-u-ws-security` — sprawdzony

- **Kontrakt:** po 1/3 za: problem (dane logowania w treści żądania, własny schemat, hasło jawnym tekstem; nie „wszystko w porządku”), wariant w nagłówku (WS-Security UsernameToken, SAML, podpis X.509) i ochronę transportu (HTTPS/TLS, mTLS).
- **Błąd:** stary grader (`must_have`) dał 1 liście „ws-security hasło podpis https”. Poprawna odpowiedź (dane w `Body`, UsernameToken w nagłówku, HTTPS, mTLS) dostała 0,5, a „przenieść je do nagłówka WS-Security” 0,25.
- **Zmiana i dowód:** rubryka wymaga opisu problemu w treści żądania; sama lista mechanizmów dostaje 2/3. Przeszło 7 prób karty i istniejąca regresja `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 370. `fiz-fala` — sprawdzony

- **Kontrakt:** `v = 220 m/s`; skala 0/1, tolerancja 0,01 m/s jak dotąd.
- **Błąd:** stary grader (`has_num`) przyjął „v = 220”, „220 km/s”, „220 m/s albo 880 m/s” i odpowiedź poprawioną na 880 m/s (ocena 1).
- **Zmiana i dowód:** `unit_answer` z etykietą `v` i jednostką m/s. Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 371. `fil-u-arytoteles-logika` — sprawdzony

- **Kontrakt:** 0,5 za konkretną konstrukcję niewyrażalną w sylogistyce (relacja wieloargumentowa, przechodniość, zagnieżdżone kwantyfikatory ∀x∃y) i 0,5 za to, co wprowadził Frege (kwantyfikatory ze zmiennymi, rachunek predykatów, funkcje).
- **Błąd:** stary grader (`_logika`) dał 1 sałatce „relacje kwantyfikatory Frege predykaty” i odpowiedzi o samym Fregem, a 0 odpowiedzi z poprawną konstrukcją ∀x∃y (x < y) bez uzasadnienia Fregego.
- **Zmiana i dowód:** rubryka wymaga konkretu (relacji, wzoru, przechodniości) i zdania, że Frege coś wprowadził (albo nazwy rachunku predykatów). Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 372. `basic-llm-definicja` — sprawdzony

- **Kontrakt:** 0,5 za definicję (duży model językowy, sieć neuronowa/transformer; nie „baza danych”) i 0,5 za trening na przewidywanie następnego tokenu. Trening „ręcznie wpisując reguły” albo zaprzeczenie przewidywania tokenu odbiera drugi punkt.
- **Błąd:** stary grader (`finding_fixes.llm_definition`) oceniał 0/1: poprawna definicja z błędnym opisem treningu i poprawny opis treningu bez definicji dostały 0. Fałszywych zaliczeń nie znaleziono.
- **Zmiana i dowód:** rubryka ocenia obie części polecenia osobno. Przeszło 7 prób karty i istniejąca regresja `test_0279`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 373. `rest-openapi` — sprawdzony; bez zmian rubryki

- **Kontrakt:** specyfikacja OpenAPI 3.1 z `GET /tasks` (filtr `status` w query), `POST /tasks` (201 + nagłówek `Location`), `PATCH /tasks/{id}` (parametr w ścieżce, 404) i schematem `Task` (`id` integer, `title` string, `status` enum open/done).
- **Błąd:** nie znaleziono. Stary grader parsuje YAML i sprawdza dokładne operacje. Pełna specyfikacja w stylu Qwen dostała 1. Każdy pojedynczy defekt (brak 404, enum `closed`, 200 zamiast 201, brak `Location`, `id` jako string) dostał 0,5, czyli poniżej progu zaliczenia, a opis słowny zamiast YAML 0. Celowe przypadki utrwala `test_2247`.
- **Zmiana i dowód:** bez zmian. Przeszło 8 prób karty i 5 istniejących regresji (`test_2011`–`test_2014`, `test_2247`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 374. `fiz-moc` — sprawdzony

- **Kontrakt:** `P = 750 W`; skala 0/1, tolerancja 0,5 W, którą celowo ustala `test_0782` („750,5 W” poprawne, „751 W” już nie).
- **Błąd:** stary grader (`has_num`) przyjął „750 kW”, „750 W albo 3000 W” i „750 W (to błąd, poprawnie 75 W)” (ocena 1), a „P = 750” bez jednostki dostało 0,75.
- **Zmiana i dowód:** `unit_answer` z etykietą `P`, jednostką W i tą samą tolerancją. Przeszło 10 prób karty i istniejąca regresja `test_0782`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 375. `alg-levenshtein` — sprawdzony

- **Kontrakt:** `Odległość: 3`; skala 0/1, z tymi samymi zasadami co karta 353.
- **Błąd:** stary grader (`has_num`) przyjął „3 albo 4” i odpowiedź poprawioną na 4 (ocena 1).
- **Zmiana i dowód:** `_final_number` przy etykiecie „Odległość”, także z odrzuceniem etykiety odrzuconej wartości („Wynik: 143. Niepoprawny wynik to 3.” daje 0). Przeszło 12 prób karty i istniejąca regresja `test_0294`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 376. `llm-v-kontekst` — sprawdzony

- **Kontrakt:** cztery punkty a)–d) po 0,25: a) maksymalna liczba tokenów widziana naraz (nie pamięć trwała, nie znaki), b) po przekroczeniu najstarsza część jest obcinana albo streszczana, c) model jest bezstanowy, wagi się nie zmieniają, d) informacje ze środka długiego kontekstu są wykorzystywane gorzej.
- **Błąd:** stary grader (`must_have`, 5 grup na całym tekście) dał 0,8 sałatce „token okno obcięcie bezstanowy środek” i odpowiedziom z jednym błędnym punktem („Liczba znaków”, „Model pamięta wszystko, tylko wolniej”). Poprawna odpowiedź ze słowem „obcinane” dostała 0,8; tak samo Qwen.
- **Zmiana i dowód:** rubryka dzieli odpowiedź na punkty a)–d) i ocenia każdy we własnym polu. Zdanie „nie jest to pamięć trwała” nie jest błędem. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,8 → 1 (poprawnie we wszystkich czterech punktach).

### 377. `ds-kopiec-min` — sprawdzony

- **Kontrakt:** `Kopiec: [1, 3, 8, 5]`; skala 0/1. Inna kolejność, dodatkowy element, alternatywa między listami i poprawka na inną listę dają 0.
- **Błąd:** stary grader (`shard06_numeric.sequence`) przyjął „[1, 3, 8, 5] albo [1, 3, 5, 8]” (ocena 1). Pozostałe próby (poprawka, inna kolejność) ocenił dobrze.
- **Zmiana i dowód:** stary grader zostaje, owinięty strażnikiem alternatywy między listami (`functools.wraps`, więc `test_0285` nadal widzi `shard06_numeric` jako aktywny moduł). Przeszło 6 prób karty i 9 istniejących regresji (`test_0044`, `test_0045`, `test_0285`, `test_0287`–`test_0290`, `test_0545`, `test_0559`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 378. `crypto-mod-potegowanie` — sprawdzony

- **Kontrakt:** `Wynik: 1`; skala 0/1, z tymi samymi zasadami co karta 353.
- **Błąd:** stary grader (`has_num`) przyjął „Wynik: 1 albo 12” (ocena 1).
- **Zmiana i dowód:** `_final_number` przy etykiecie „Wynik”. Przeszło 7 prób karty i istniejąca regresja `test_0294`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 379. `debug-h-cichy-wyjatek` — sprawdzony

- **Kontrakt:** po 1/3 za: diagnozę (wyjątek jest cicho połykany przez `except Exception: pass`), sposób ujawnienia (logowanie, `traceback`, `raise`, debugger) i docelową poprawkę (łapanie konkretnych typów wyjątków). Uznanie kodu za poprawny daje 0.
- **Błąd:** stary grader (`must_have`) dał 1 sałatce „połyka log wąski debugger”. Poprawne odpowiedzi ze słowami „zawęź wyjątek” albo „konkretne typy” zamiast „wąski” dostały 0,75; tak samo Qwen.
- **Zmiana i dowód:** rubryka wymaga zdań (wyjątek jest połykany; dodaj/zamień na logowanie; zawęź typ) albo konstrukcji kodu (`logging.exception`, `raise`, `except ValueError`). Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawnie: połykanie, `traceback`/`raise`/logowanie, zawężenie).

### 380. `prog-h-float-w-kluczu` — sprawdzony

- **Kontrakt:** po 1/3 za: dlaczego (0.1 + 0.2 = 0.30000000000000004 ≠ 0.3, reprezentacja binarna), że słownik porównuje klucze dokładnie (hash i równość) oraz co zamiast (Decimal, liczby całkowite, zaokrąglony albo kwantyzowany klucz; nie float32). Jawna nieprawda („słownik porównuje surowe bity”, „Python zaokrągla do 0.3”) ogranicza ocenę do 0,5, jak dotąd (`test_1444`).
- **Błąd:** stary grader (`shard07_domain`) dał 1 liście „0.30000000000000004 hash równość Decimal grosze”. Poprawne odpowiedzi ze słowami „porównuje klucze dokładnie” albo „dict szuka klucza po hashu i równości” zamiast frazy wzorca dostały 0,75; Qwen również.
- **Zmiana i dowód:** rubryka wymaga zdań o nierówności i porównaniu kluczy. Przeszło 7 prób karty i 3 istniejące regresje (`test_0773`, `test_1444`, `test_1445`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawnie: 0.30000000000000004, porównanie dokładne, Decimal albo grosze).

### 381. `soap-h-naglowek-wszechobecny` — sprawdzony

- **Kontrakt:** 0,5 za rolę nagłówka (koperta ma nagłówek z metadanymi wspólnymi dla wywołań, osobno od danych operacji) i 0,5 za obsługę w jednym miejscu (interceptor, inspektor komunikatów, middleware, fabryka klienta). „Ręcznie w każdej metodzie” odbiera drugi punkt.
- **Błąd:** stary grader (`must_have`) wymagał słów „powtarzanie/wspólne” i „znacznik/identyfikator”. Odpowiedź Qwen (nagłówek z metadanymi, obsługa w interceptorze) dostała 0,5, a przykład WCF z `IClientMessageInspector` też 0,5. Lista „nagłówek metadane przechwytywacz” dostała 0,5.
- **Zmiana i dowód:** rubryka wymaga zdania o roli nagłówka i czasownika obsługi przed miejscem (także w liście kilkuwierszowej). Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: metadane w nagłówku, obsługa raz w interceptorze/middleware).

### 382. `ml-h-cecha-przyszla` — sprawdzony

- **Kontrakt:** 0,5 za właściwość: wyciek informacji (cecha z przyszłości, niedostępna w chwili predykcji) i 0,5 za wykrycie (podział po czasie, sprawdzenie dostępności cechy w chwili decyzji, podejrzana ważność cechy). „Dryf” bez wycieku nie zalicza właściwości.
- **Błąd:** stary grader (`must_have`) dał 0,75 odpowiedzi „wykrycie: zwiększyć zbiór testowy” z poprawną właściwością, a 0,25 odpowiedzi „dryf danych; podział po czasie nic tu nie pomoże”. Poprawna odpowiedź o leakage czasowym z podziałem po czasie dostała 0,75.
- **Zmiana i dowód:** rubryka ocenia właściwość i wykrycie osobno i odrzuca wykrycie zaprzeczone. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 383. `alg-h-zlozonosc-amortyzowana` — sprawdzony

- **Kontrakt:** 0,5 za uzasadnienie (wzrost geometryczny/podwojenie, łączny koszt n operacji O(n), więc średnio O(1)) i 0,5 za granicę (wzrost o stałą, najgorszy pojedynczy przypadek w systemach czasu rzeczywistego, wstawianie w środek, ograniczona pamięć). „Nigdy” jako granica nie zalicza.
- **Błąd:** stary grader (`must_have`) dał 1 sałatce „podwojenie suma kosztów skok czasie rzeczywistym rzadko”. Poprawne odpowiedzi bez fraz „suma kosztów”/„łączny koszt” dostały 0,25, także Qwen (wzrost geometryczny, a przy wzroście o stałą koszt O(n)).
- **Zmiana i dowód:** rubryka wymaga wzrostu geometrycznego razem z ograniczeniem łącznego kosztu i zdania o granicy. Przeszło 7 prób karty i istniejąca regresja `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,25 → 1 (poprawnie: wzrost geometryczny, koszt O(n)/n, granica przy wzroście o stałą).

### 384. `linux-grep-c` — sprawdzony; bez zmian rubryki

- **Kontrakt:** polecenie liczące linie zaczynające się od `ERROR` (0,5, sprawdzane wykonaniem na danych testowych) i wyjaśnienie `^` jako początku linii (0,5). To dwie części polecenia.
- **Błąd:** nie znaleziono. Stary grader (`shard07_shell.grep_count`, wykonanie w izolowanym bashu w WSL) dał 1 wzorcowi i wariantowi `grep '^ERROR' … | wc -l`, 0,5 poleceniu bez kotwicy (liczy też linie z `ERROR` w środku) i 0,5 poleceniu bez wyjaśnienia.
- **Zmiana i dowód:** bez zmian. Przeszło 5 prób karty (wykonane, nie pominięte) i 6 istniejących regresji (`test_1269`, `test_1270`, `test_1300`, `test_1301`, `test_1383`, `test_1526`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 385. `rest-u-outbox` — sprawdzony

- **Kontrakt:** pięć elementów po 0,2, zgodnie z celową konwencją F0439 (`test_2048`): outbox, ta sama transakcja, relay/publisher, dostarczanie at-least-once z deduplikacją po stronie konsumenta, opóźnienie. Zaprzeczenie gwarancji („exactly-once, więc duplikatów nie ma”, „nie ma opóźnień”) odbiera odpowiedni element.
- **Błąd:** stary grader (`must_have`) dał 1 odpowiedzi, która twierdzi, że outbox „gwarantuje exactly-once, więc duplikatów nie ma i nie ma opóźnień”.
- **Zmiana i dowód:** rubryka zachowuje pięć grup i proporcję, a do grup at-least-once i opóźnienia dodaje odrzucenie zaprzeczeń. Przeszło 5 prób karty i 4 istniejące regresje (`test_2045`–`test_2048`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 386. `crypto-mod-odwrotnosc` — sprawdzony

- **Kontrakt:** `d = <liczba>` z 3·d ≡ 1 (mod 40), czyli d = 27 albo inny reprezentant tej klasy (celowo: `test_1887`, `test_1888`); skala 0/1. Brak etykiety, alternatywa i poprawka na złą liczbę dają 0.
- **Błąd:** stary grader przyjął „d = 27 albo d = 13” i odpowiedź poprawioną na d = 13 (ocena 1).
- **Zmiana i dowód:** stary grader zostaje, owinięty strażnikiem alternatywy i odczytem po ostatniej poprawce. Przeszło 8 prób karty i 6 istniejących regresji (`test_1885`–`test_1890`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 387. `debug-u-lancuch-przyczyn` — sprawdzony

- **Kontrakt:** po 1/3 za: pracę wstecz od objawu przez kolejne etapy danych, zawężanie (bisekcja, połowienie) z potwierdzaniem hipotez i zabezpieczenie testem regresyjnym albo monitoringiem. „Poprawić formułę w raporcie” (objaw zamiast przyczyny) daje 0.
- **Błąd:** stary grader (`must_have`, 6 grup) dał 0,67 sałatce „wstecz bisect hipoteza test regresja”. Poprawna odpowiedź w punktach („ostatni punkt, gdzie dane były poprawne”, „zawężaj binarnie”, „test regresji”) dostała 0,5, a Qwen 0,83.
- **Zmiana i dowód:** rubryka wymaga zdań o kierunku pracy, zawężaniu i teście. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,83 → 1 (poprawnie: od objawu do źródła, zawężanie binarne, test regresji).

## Sprawdzenia zbiorcze

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-f62f8d70d439` (RUBRIC `f0d26b8411123883`). Względem `6f9c9b9` zmieniło się dokładnie 46 kluczy, wszystkie z tej partii i tylko w polu `rubric`. Cztery karty bez zmiany rubryki (352, 364, 373, 384) i nic spoza partii się nie zmieniło.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian.
- `tools/v3_audyt.py`: 4/5 kontroli OK, 10 rozjazdów w komentarzach `TASK-SPEC-V3`, żaden z tej partii. Raport jest identyczny z raportem z czystego `6f9c9b9` (osobny `git worktree`).
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru na `ts-f62f8d70d439`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie jedenaście partii zgodnych; testy selektora (`tests/test_dobor_rozszerzenia_rdzenia.py`, z nowym testem reguły 3) 13/13.
- Próby partii (`tests/test_core_extension_338_387.py`, WSL): 404 zaliczone. We wszystkich 50 kartach `TaskSpec` v3 zgodny z zapisanym przebiegiem. Wszystkie pliki istniejących testów, które wymieniają klucze partii, przechodzą (pominięcia w `test_1301` są celowe: „nie wykonujemy promptu jako skryptu”).
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 62 min): 11 833 zaliczonych, 249 pominiętych, 1 xfail, 43 niepowodzenia. Powtórka wszystkich 43 na czystym `6f9c9b9` dała 27 niepowodzeń; te same 27 zawodzą też na tej kopii, więc partia ich nie wprowadziła.
- Niepowodzenia tylko na tej kopii i ich rozstrzygnięcie:
  - `test_0294_variants_of_explicit_rejection` dla kart 353, 365, 375 i 378 to prawdziwa regresja pomocnika `_final_number`. Poprawiono ją i opisano we wpisach kart; po poprawce manifest, migracja v3, lista rdzenia i selektor dały wyniki podane wyżej.
  - `test_0970_89_ci_…` padał na `pip install` przez stary, ignorowany katalog `build/` z 10.12 („File exists: build/bdist…”). Po przeniesieniu go poza repozytorium test przechodzi.
  - Pięć testów skryptów powłoki (`test_minimum_python_313`, `test_shell_python313_fallback`): `tools/demo_offline.sh` ma w tej kopii roboczej CRLF (63/63), a na świeżo wyciągniętym `6f9c9b9` LF. To ten sam problem co w partiach 238–287 i 288–337; partia nie dotykała tego pliku.
  - Testy CLI z `test_v3_blok13_audyt_*` (sześć w pełnym przebiegu) przekraczają limit 20 s podprocesu. Narzędzie `tools/audyt_poziom_wynikow.py` startuje w ~20 s zarówno tu, jak i na czystym `6f9c9b9`, więc wynik zależy od obciążenia dysku `/mnt/c`, a nie od partii: w powtórce jedno takie niepowodzenie zostało, a inne, obecne na `6f9c9b9`, przeszło.
- Końcowa powtórka 43 niepowodzeń po poprawkach: 32 niepowodzenia, czyli 26 z 27 bazowych, 5 testów powłoki (CRLF) i 1 przekroczenie czasu CLI. `test_0294` i `test_0970` przechodzą.
