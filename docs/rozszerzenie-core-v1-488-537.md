# Rozszerzenie `core-v1`: karty 488–537

Kontynuacja [kart 438–487](rozszerzenie-core-v1-438-487.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 487 kluczy z poprzednich partii pozostało 465 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `dae8bf4`.

## Reguła doboru 4

[Reguła 3](rozszerzenie-core-v1-338-387.md#reguła-doboru-3) dawała już tylko 20 kart, wszystkie z Języka. Użytkownik zatwierdził trzeci poziom dziedzin (`DZIEDZINY_REGULY_4`): OLAP i Power BI dla Liczb; Python, algorytmika i tekstowe zadania z kodu dla Logiki; JavaScript i C# dla Języka; hurtownie danych, gRPC i PostgreSQL dla Struktur. W obrębie grupy kolejność wynika z liczby pozostałych kluczy, z remisem rozstrzyganym alfabetycznie.

Selektor (`--nastepna 10`) wyczerpuje kolejne poziomy `DZIEDZINY_REGULY_2`, `DZIEDZINY_REGULY_3` i `DZIEDZINY_REGULY_4`. W obrębie poziomu bierze po jednej karcie z dostępnych dziedzin w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-488-537.md", 10, 4)`.

## Pominięcia i zastępstwa

Użytkownik zatwierdził przeniesienie 10 miejsc Wykonania na grupy z zapasem. Poziomy i rzeczywiste kwoty:

- **Liczby: 13 z 10.** Fizyka, wektory, probabilistyka, kryptografia i ML są wyczerpane. Nowy poziom daje 7 kart OLAP i 6 Power BI.
- **Logika: 13 z 10.** Filozofia, adversarial, błędy, anomalie, algorytmy i debug są wyczerpane. Nowy poziom daje 5 kart Pythona, 4 z algorytmiki i 4 z kodu.
- **Język: 12 z 10.** Wiedza, LLM i wzorce są wyczerpane. Programowanie, Linux i Git nadal dają po 4 karty, więc trzeci poziom w tej grupie nie jest potrzebny.
- **Struktury: 12 z 10.** Logo, regex, dane, struktury danych, SOAP i REST są wyczerpane. Nowy poziom daje po 4 karty z hurtowni danych, gRPC i PostgreSQL.
- **Wykonanie: 0 z 10.** W puli nie ma już kwalifikujących się zadań `code`; C, C++, C# i TypeScript wciąż wymagają kompilatorów spoza izolowanego środowiska prób.

Użytkownik zatwierdził pięć wyłączeń zapisanych w `BLISKIE_DUPLIKATY`:

- `u-top-hanoi-64` → `u-top-python-hanoi`: karta 10 już wymaga liczby ruchów dla 64 krążków.
- `git-v-cherry-pick` → `git-cherry-pick`: obie karty wymagają przeniesienia pojedynczego commita na inną gałąź.
- `git-real-tag` → `git-tag`: karta 398 już wymaga tagu adnotowanego z opisem.
- `algorytmika-h-zachlanne-nie-optymalne` → `alg-greedy-kontrprzyklad`: te same nominały 1, 3 i 4 i kontrprzykład dla zachłannego wydawania reszty.
- `algorytmika-u-koszt-amortyzowany` → `alg-h-zlozonosc-amortyzowana`: obie karty pytają, dlaczego dopisywanie do tablicy dynamicznej ma stały koszt amortyzowany pomimo sporadycznych drogich operacji.

Selektor uzupełnił partię o `algorytmika-v-zachlanne-nie-optymalne` i `git-merge-conflict`.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 488 | Liczby | `olap-v-join-a-gwiazda` | 5 | sprawdzony; poprawiono rubrykę |
| 489 | Logika | `py-h-krotka-z-lista-w-srodku` | 4 | sprawdzony; poprawiono rubrykę |
| 490 | Język | `prog-bezpieczenstwo` | 3 | sprawdzony; poprawiono rubrykę |
| 491 | Struktury | `hurtownia-v-scd2-a-raport` | 5 | sprawdzony; poprawiono rubrykę |
| 492 | Liczby | `pbi-model-gwiazda` | 2 | sprawdzony; poprawiono rubrykę |
| 493 | Logika | `u-top-podzbiory-bez-sasiadow` | 6 | sprawdzony; poprawiono rubrykę |
| 494 | Język | `linux-procesy` | 2 | sprawdzony; poprawiono rubrykę |
| 495 | Struktury | `grpc-rodzaje-wywolan` | 3 | sprawdzony; poprawiono rubrykę |
| 496 | Liczby | `olap-h-drill-through` | 4 | sprawdzony; poprawiono rubrykę |
| 497 | Logika | `kod-h-idempotentny-klucz` | 4 | sprawdzony; poprawiono rubrykę |
| 498 | Język | `git-reflog-ratunek` | 4 | sprawdzony; poprawiono rubrykę |
| 499 | Struktury | `postgres-u-kolejnosc-kolumn-w-indeksie` | 6 | sprawdzony; poprawiono rubrykę |
| 500 | Liczby | `pbi-v-wydajnosc-mode` | 5 | sprawdzony; poprawiono rubrykę |
| 501 | Logika | `py-u-eq-bez-hash` | 6 | sprawdzony; poprawiono rubrykę |
| 502 | Język | `solid-lsp-isp` | 3 | sprawdzony; poprawiono rubrykę |
| 503 | Struktury | `hurtownia-u-konformowanie-wymiarow` | 6 | sprawdzony; poprawiono rubrykę |
| 504 | Liczby | `olap-kostka-agregacja` | 3 | sprawdzony; poprawiono rubrykę |
| 505 | Logika | `algorytmika-u-heurystyka-nie-gwarancja` | 6 | sprawdzony; poprawiono rubrykę |
| 506 | Język | `linux-u-swap-a-oom` | 6 | sprawdzony; poprawiono rubrykę |
| 507 | Struktury | `grpc-u-wersjonowanie-api` | 6 | sprawdzony; poprawiono rubrykę |
| 508 | Liczby | `pbi-u-dostep-i-udostepnianie` | 6 | sprawdzony; poprawiono rubrykę |
| 509 | Logika | `edge-big-int` | 4 | sprawdzony; poprawiono rubrykę |
| 510 | Język | `git-u-haki-lokalne` | 6 | sprawdzony; poprawiono rubrykę |
| 511 | Struktury | `postgres-u-dwa-inserty-i-kolejnosc` | 6 | sprawdzony; poprawiono rubrykę |
| 512 | Liczby | `olap-v-windows-vs-groupby` | 5 | sprawdzony; poprawiono rubrykę |
| 513 | Logika | `py-v-domyslny-argument-mutowalny` | 5 | sprawdzony; poprawiono rubrykę |
| 514 | Język | `prog-big-o` | 2 | sprawdzony; poprawiono rubrykę |
| 515 | Struktury | `hurtownia-h-scd1-vs-scd2` | 4 | sprawdzony; poprawiono rubrykę |
| 516 | Liczby | `powerbi-v-relacja-nieaktywna` | 5 | sprawdzony; poprawiono rubrykę |
| 517 | Logika | `algorytmika-h-zlozonosc-wewnetrznej-petli` | 4 | sprawdzony; poprawiono rubrykę |
| 518 | Język | `linux-grep-rygory` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 519 | Struktury | `grpc-u-backpressure-strumien` | 6 | sprawdzony; poprawiono rubrykę |
| 520 | Liczby | `olap-h-dimension-degenerate` | 4 | sprawdzony; poprawiono rubrykę |
| 521 | Logika | `kod-h-limit-a-strumien` | 4 | sprawdzony; poprawiono rubrykę |
| 522 | Język | `git-h-obsluga-duzych-plikow` | 4 | sprawdzony; poprawiono rubrykę |
| 523 | Struktury | `postgres-h-not-in-z-null` | 4 | sprawdzony; poprawiono rubrykę |
| 524 | Liczby | `pbi-u-dane-w-czasie-rzeczywistym` | 6 | sprawdzony; poprawiono rubrykę |
| 525 | Logika | `py-v-kopiowanie-obiektu` | 5 | sprawdzony; poprawiono rubrykę |
| 526 | Język | `prog-h-usuwanie-z-listy-w-petli` | 4 | sprawdzony; poprawiono rubrykę |
| 527 | Struktury | `hurtownia-etl-vs-elt` | 2 | sprawdzony; poprawiono rubrykę |
| 528 | Liczby | `olap-v-slicing-dicing` | 5 | sprawdzony; poprawiono rubrykę |
| 529 | Logika | `algorytmika-v-zachlanne-nie-optymalne` | 5 | sprawdzony; poprawiono rubrykę |
| 530 | Język | `linux-v-systemd-zaleznosci` | 5 | sprawdzony; poprawiono rubrykę |
| 531 | Struktury | `grpc-v-streaming-vs-unary` | 5 | sprawdzony; poprawiono rubrykę |
| 532 | Liczby | `powerbi-u-context-transition` | 6 | sprawdzony; poprawiono rubrykę |
| 533 | Logika | `kod-u-dwa-zapisy-i-kolejnosc` | 6 | sprawdzony; poprawiono rubrykę |
| 534 | Język | `git-merge-conflict` | 3 | sprawdzony; poprawiono rubrykę |
| 535 | Struktury | `postgres-u-write-skew` | 6 | sprawdzony; poprawiono rubrykę |
| 536 | Liczby | `olap-u-liczba-a-srednia` | 6 | sprawdzony; poprawiono rubrykę |
| 537 | Logika | `py-u-gil-a-watki` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_488_537.py`. Wyniki w części „Błąd” pochodzą z graderów z `dae8bf4`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_488_537.py`. Karta 518 sprawdza wynik polecenia w izolacji.

### 488. `olap-v-join-a-gwiazda` — sprawdzony

- **Kontrakt:** wyjaśnić zwielokrotnienie wierszy i podać agregację każdej tabeli do wspólnego ziarna lub niezależne obliczenie miar. Po ½.
- **Błąd:** poprawne warianty dostały 0,4 i 0,2.
- **Zmiana:** osobne punkty za mechanizm i agregację przed złączeniem.

### 489. `py-h-krotka-z-lista-w-srodku` — sprawdzony

- **Kontrakt:** krotka zachowuje referencje, lista nadal jest mutowalna, a krotka z listą nie nadaje się na klucz słownika. Po ½ za mechanizm i konsekwencję.
- **Błąd:** poprawne warianty dostały 0,8 i 0,4; błędna teza o haszowaniu adresu listy dostała 0,4.
- **Zmiana:** ocena stałości referencji niezależnie od hashowalności.

### 490. `prog-bezpieczenstwo` — sprawdzony

- **Kontrakt:** wskazać konkretne zabezpieczenie przed wstrzyknięciem SQL, przed XSS oraz sposób bezpiecznego przechowywania haseł. Po ⅓.
- **Błąd:** poprawna odpowiedź dostała ⅔; zamiana obrony SQL i XSS dostała ⅓.
- **Zmiana:** przypisanie rekomendacji do właściwego zagrożenia lub hasła.

### 491. `hurtownia-v-scd2-a-raport` — sprawdzony

- **Kontrakt:** rozpoznać wiele wersji klienta i ograniczyć zapytanie do aktualnej wersji. Po ½.
- **Błąd:** dwa poprawne filtry stanu bieżącego dostały po 0,2.
- **Zmiana:** rozpoznanie historii i odrębna ocena filtra bieżącej wersji.

### 492. `pbi-model-gwiazda` — sprawdzony

- **Kontrakt:** nazwać schemat gwiazdy, uzasadnić jego wybór, określić kardynalność i kierunek propagacji filtra. Po ¼.
- **Błąd:** poprawny opis zaczynający od strony wiele dostał 0,6; płatek śniegu z błędną relacją i kierunkiem dostał 0,4.
- **Zmiana:** sprawdzanie czterech punktów; odwrócony filtr nie dostaje punktu za kierunek. W `tests/test_2145_dobry_kierunek_przechodzi.py` uzupełniono odpowiedź o wymagane uzasadnienie.

### 493. `u-top-podzbiory-bez-sasiadow` — sprawdzony

- **Kontrakt:** dokładnie 377 podzbiorów. Skala 0/1.
- **Błąd:** alternatywa z 377 i 378 oraz błędna deklaracja 376 ze wzmianką o 377 dostały po 1.
- **Zmiana:** dokładna, jednoznaczna deklaracja wyniku.

### 494. `linux-procesy` — sprawdzony

- **Kontrakt:** wyjaśnić, kiedy użyć SIGTERM i czym różni się awaryjny SIGKILL, w tym brak możliwości posprzątania. Po ½.
- **Błąd:** poprawny opis SIGTERM i SIGKILL dostał ⅔.
- **Zmiana:** przypisanie skutku i powodu użycia konkretnemu sygnałowi.

### 495. `grpc-rodzaje-wywolan` — sprawdzony

- **Kontrakt:** cztery typy RPC wraz z pasującymi przykładami. Po ¼ za parę.
- **Błąd:** lista samych nazw dostała 1.
- **Zmiana:** powiązanie przykładu z typem wywołania i stroną strumienia.

### 496. `olap-h-drill-through` — sprawdzony

- **Kontrakt:** zejście od agregatu do źródłowych wierszy oraz przyczyna kosztu. Po ½.
- **Błąd:** oba poprawne warianty dostały 0,5.
- **Zmiana:** odrębne punkty za zejście do rekordów oraz koszt pobrania szczegółów.

### 497. `kod-h-idempotentny-klucz` — sprawdzony

- **Kontrakt:** klucz żądania z deduplikacją wyniku oraz wyjaśnienie wyścigu między sprawdzeniem a zapisem. Po ½.
- **Błąd:** poprawne warianty dostały 0,25 i 0,5.
- **Zmiana:** sprawdzanie ochrony przed duplikatem i mechanizmu wyścigu osobno.

### 498. `git-reflog-ratunek` — sprawdzony

- **Kontrakt:** użyć refloga i odtworzyć referencję do wyszukanego commita; wyjaśnić, że obiekty po resecie nadal istnieją. Po ½.
- **Błąd:** poprawne warianty z nową gałęzią dostały 0.
- **Zmiana:** sprawdzanie poleceń przywracających referencję i wyjaśnienia o obiektach.

### 499. `postgres-u-kolejnosc-kolumn-w-indeksie` — sprawdzony

- **Kontrakt:** wyjaśnić znaczenie lewej kolumny indeksu, ocenić koszt lub korzyść drugiego indeksu i wskazać lepsze rozwiązanie. Po ⅓.
- **Błąd:** poprawne oceny z indeksem na samej dacie dostały 0,4 i 0,2.
- **Zmiana:** sprawdzanie lewej kolumny, oceny dodatkowego indeksu oraz alternatywy.

### 500. `pbi-v-wydajnosc-mode` — sprawdzony

- **Kontrakt:** wyjaśnić czynniki wpływające na czas i pamięć oraz podać trzy kierunki optymalizacji. Po ¼.
- **Błąd:** poprawny opis kompresji, agregacji i odświeżania dostał 0,6.
- **Zmiana:** liczenie odrębnych kierunków, bez wielokrotnego nagradzania odchudzenia kolumn.

### 501. `py-u-eq-bez-hash` — sprawdzony

- **Kontrakt:** własne `__eq__` bez `__hash__` wyłącza hashowalność; hash po tożsamości pozwala wstawić klucz, ale może nie odnaleźć równej instancji. Po ½.
- **Błąd:** dwa poprawne wyjaśnienia dostały po 0,4.
- **Zmiana:** osobne sprawdzenie obu mechanizmów.

### 502. `solid-lsp-isp` — sprawdzony

- **Kontrakt:** podać LSP i ISP oraz kod rozdzielający interfejsy pracy i jedzenia, z robotem bez metody `eat`. Po ¼.
- **Błąd:** poprawny podział `Work` i `Eat` dostał 0,75.
- **Zmiana:** rozpoznanie klas i metod według ich roli.

### 503. `hurtownia-u-konformowanie-wymiarow` — sprawdzony

- **Kontrakt:** wspólny wymiar klienta, wspólny albo mapowany klucz i zgodna semantyka atrybutów lub historii. Po ⅓.
- **Błąd:** poprawne warianty dostały 0,67 i 0,33.
- **Zmiana:** oddzielne sprawdzenie wymiaru, klucza i uzgodnionych definicji. W `tests/test_0419_history_and_corrected.py` odpowiedź narzucająca wspólne ziarno faktów dostaje tylko punkty za poprawny wymiar i klucz.

### 504. `olap-kostka-agregacja` — sprawdzony

- **Kontrakt:** roll-up w górę, drill-down w dół oraz przykład zapytania `GROUP BY ROLLUP`. Po ⅓.
- **Błąd:** poprawne rozwiązania z zapytaniem SQL dostały 0,33 i 0.
- **Zmiana:** kierunki przypisane operacjom; odrębna weryfikacja klauzuli SQL.

### 505. `algorytmika-u-heurystyka-nie-gwarancja` — sprawdzony

- **Kontrakt:** ocena empiryczna względem punktu odniesienia oraz przypadek, w którym ryzyko jest akceptowalne. Po ½.
- **Błąd:** poprawne warianty dostały 0,25 i 0.
- **Zmiana:** niezależna ocena pomiaru jakości i zasadności użycia.

### 506. `linux-u-swap-a-oom` — sprawdzony

- **Kontrakt:** podać przyczynę OOM pomimo wolnej pamięci hosta oraz sposób sprawdzenia. Po ½.
- **Błąd:** poprawne odpowiedzi o limicie cgroup dostały 0,5 i 0.
- **Zmiana:** rozpoznanie lokalnego limitu oraz diagnostyki z właściwego poziomu.

### 507. `grpc-u-wersjonowanie-api` — sprawdzony

- **Kontrakt:** równoległe wersje kontraktu oraz trudność wynikająca z ich współistnienia lub migracji. Po ½.
- **Błąd:** oba poprawne warianty dostały 0,6; zastąpienie v1 od razu dostało 0,2.
- **Zmiana:** ocena strategii równoległych wersji oraz kosztu utrzymania lub przejścia.

### 508. `pbi-u-dostep-i-udostepnianie` — sprawdzony

- **Kontrakt:** kontrolowany kanał publikacji oraz ochrona wrażliwych danych. Po ½.
- **Błąd:** poprawny wariant z rolami i ograniczeniami pobrania dostał 0,6.
- **Zmiana:** powiązanie kanału z uprawnieniami i niezależna ocena zabezpieczeń danych.

### 509. `edge-big-int` — sprawdzony

- **Kontrakt:** 2568 cyfr. Skala 0/1.
- **Błąd:** alternatywa `2568 albo 2569` dostała 1; zapis `2 568` dostał 0,75.
- **Zmiana:** sprawdzanie jednego wyniku z obsługą separatora tysięcy.

### 510. `git-u-haki-lokalne` — sprawdzony

- **Kontrakt:** lokalna weryfikacja i jej ograniczenia oraz wymuszona bramka serwera lub CI. Po ½.
- **Błąd:** teza o obowiązkowych kontrolach lokalnych i opcjonalnym CI dostała 0,5.
- **Zmiana:** wymaganie opisania ograniczenia lokalnego i egzekwowania reguły przed scaleniem.

### 511. `postgres-u-dwa-inserty-i-kolejnosc` — sprawdzony

- **Kontrakt:** wyjaśnić lukę przez brak wycofywania numeru sekwencji oraz możliwą przyczynę oczekiwania przy `INSERT`. Po ½.
- **Błąd:** oba poprawne wyjaśnienia dostały 0,6; cofanie sekwencji przy `ROLLBACK` dostało 0,4.
- **Zmiana:** niezależna ocena sekwencji i rzeczywistej blokady zapisu.

### 512. `olap-v-windows-vs-groupby` — sprawdzony

- **Kontrakt:** wskazać utratę szczegółu przez grupowanie oraz wyliczyć udział w sumie kategorii przez okno. Po ½.
- **Błąd:** poprawne odpowiedzi dostały 0,4 i 0,2; globalne okno dostało 0,4.
- **Zmiana:** kontrola grupowania oraz dzielenia przez sumę partycji kategorii.

### 513. `py-v-domyslny-argument-mutowalny` — sprawdzony

- **Kontrakt:** lista domyślna powstaje raz przy definicji i jest współdzielona przez wywołania. Skala 0/1.
- **Błąd:** poprawne warianty dostały 0,67 i 0.
- **Zmiana:** powiązanie chwili utworzenia wartości ze współdzieleniem; sama poprawka nie wystarcza.

### 514. `prog-big-o` — sprawdzony

- **Kontrakt:** odpowiednio `O(log n)`, `O(n)` i średnio `O(1)`. Po ⅓.
- **Błąd:** poprawna lista pozycyjna bez etykiet dostała 0; odwołanie prawidłowej listy zostawiało 1.
- **Zmiana:** dopasowanie wartości do operacji, z odróżnieniem średniego i pesymistycznego kosztu `dict`.

### 515. `hurtownia-h-scd1-vs-scd2` — sprawdzony

- **Kontrakt:** typ 1 nadpisuje, a typ 2 dopisuje wersję i zachowuje historię; podać skutek dla raportów. Po ½ za typ.
- **Błąd:** poprawne porównania dostały 0 i 0,2.
- **Zmiana:** związanie operacji i historii z właściwym typem SCD.

### 516. `powerbi-v-relacja-nieaktywna` — sprawdzony

- **Kontrakt:** podać ustawienie i objaśnić kierunek propagacji filtra. Skala 0/1.
- **Błąd:** poprawna odpowiedź o `Single`, `Both` i nieaktywnej relacji dostała 0,5.
- **Zmiana:** rozpoznanie ustawienia i kierunku działania, także przy etykietach liczbowych.

### 517. `algorytmika-h-zlozonosc-wewnetrznej-petli` — sprawdzony

- **Kontrakt:** złożoność kwadratowa i suma `n(n−1)/2`, czyli 499 999 500 000 iteracji dla miliona. Po ½.
- **Błąd:** poprawne wyniki dostały 0,4 i 0,8.
- **Zmiana:** osobna ocena rzędu i rachunku, z dopuszczeniem zaokrąglenia do ok. 500 mld.

### 518. `linux-grep-rygory` — sprawdzony

- **Kontrakt:** znaleźć całe słowo `ERROR`, wielkość liter ma znaczenie, z dwoma liniami kontekstu z każdej strony, bez numerów. Skala 0/1.
- **Błąd:** dopasowanie dowolnego podciągu `ERROR` dostało 0,5; tyle samo wersja ignorująca wielkość liter.
- **Zmiana:** każde wejście musi dać zgodny wynik w izolacji; dodano log z `_ERROR`, `ERROR_42`, `ERROR2` i `[ERROR]`.

### 519. `grpc-u-backpressure-strumien` — sprawdzony

- **Kontrakt:** kontrola transportowa i obsługa tempa po obu stronach. Po ⅓.
- **Błąd:** zalecenie ignorowania gotowości serwera i nieograniczonego buforowania klienta dostało 0,83.
- **Zmiana:** oddzielna ocena transportu, serwera i klienta.

### 520. `olap-h-dimension-degenerate` — sprawdzony

- **Kontrakt:** nazwać wymiar zdegenerowany i wyjaśnić poprawność trzymania identyfikatora w faktach. Po ½.
- **Błąd:** oba poprawne warianty dostały 0,25.
- **Zmiana:** odrębne punkty za nazwę i ocenę modelu.

### 521. `kod-h-limit-a-strumien` — sprawdzony

- **Kontrakt:** podać przyczynę wzrostu pamięci, następnie zaproponować przyrostowe, ograniczone przetwarzanie. Po ½.
- **Błąd:** poprawne warianty dostały 0 i 0,25.
- **Zmiana:** sprawdzanie akumulacji oraz rozwiązania ograniczającego pamięć.

### 522. `git-h-obsluga-duzych-plikow` — sprawdzony

- **Kontrakt:** wyjaśnić zachowanie starych wersji w historii oraz rozwiązać problem dla przyszłych i istniejących danych. Po ⅓.
- **Błąd:** oba poprawne warianty dostały 0,4.
- **Zmiana:** osobno sprawdzane są trwałość obiektów, zmiana sposobu przechowywania i oczyszczenie historii. W `tests/test_1190_shard04_incorrect_original_reference_not_accepted.py` i `tests/test_0439_original.py` zachowano dwa punkty częściowe za poprawne rozwiązania, mimo błędnej tezy o deltach.

### 523. `postgres-h-not-in-z-null` — sprawdzony

- **Kontrakt:** wyjaśnić rolę `UNKNOWN` i podać dwie odmienne poprawki. Po ⅓.
- **Błąd:** właściwe mechanizmy i poprawki dostały 0,6.
- **Zmiana:** wiązanie `UNKNOWN` z problemem i rozróżnianie wariantów antyzłączenia.

### 524. `pbi-u-dane-w-czasie-rzeczywistym` — sprawdzony

- **Kontrakt:** podać alternatywne tryby dostarczenia danych oraz ich koszt lub ograniczenia. Po ½.
- **Błąd:** poprawne warianty dostały 0,6 i 0,4.
- **Zmiana:** liczenie alternatywnych trybów osobno od ryzyka kosztu, obciążenia i opóźnienia.

### 525. `py-v-kopiowanie-obiektu` — sprawdzony

- **Kontrakt:** wyjaśnić współdzielenie zagnieżdżonych obiektów oraz użycie głębokiej kopii przy niezależnej mutacji. Po ½.
- **Błąd:** oba poprawne warianty dostały 0,5.
- **Zmiana:** ocena płytkiej i głębokiej kopii bez wymogu opisu cykli, którego polecenie nie stawia. `tests/test_1717_answer_without_cycles_loses_memo_group.py` oczekuje pełnego wyniku za odpowiedź obejmującą całość polecenia.

### 526. `prog-h-usuwanie-z-listy-w-petli` — sprawdzony

- **Kontrakt:** opisać przesunięcie indeksów i pominięcie elementu oraz podać poprawne rozwiązanie. Po ½.
- **Błąd:** dobra diagnoza z kodem zachowującym parzyste dostała tyle co pełna odpowiedź: 0,75.
- **Zmiana:** sprawdzanie kierunku filtrowania lub bezpiecznego sposobu iteracji.

### 527. `hurtownia-etl-vs-elt` — sprawdzony

- **Kontrakt:** kolejność transformacji względem ładowania oraz przyczyna popularności ELT w chmurze. Po ½.
- **Błąd:** odwrócenie operacji dostało ⅓, a poprawny drugi wariant też dostał ⅓.
- **Zmiana:** przypisanie kolejności do właściwego skrótu i ocena możliwości chmurowej hurtowni.

### 528. `olap-v-slicing-dicing` — sprawdzony

- **Kontrakt:** wyjaśnić jeden przekrój, podkostkę oraz zastosowanie predykatów SQL. Po ⅓.
- **Błąd:** odwrócenie definicji z błędnym `ORDER BY` dostało 0,6.
- **Zmiana:** związanie opisu z nazwą operacji i sprawdzanie `WHERE`.

### 529. `algorytmika-v-zachlanne-nie-optymalne` — sprawdzony

- **Kontrakt:** wyjaśnić warunek poprawności wyboru zachłannego oraz kiedy rozważyć programowanie dynamiczne. Po ½.
- **Błąd:** poprawne warianty dostały 0,25 i 0,5.
- **Zmiana:** rozpoznanie dowodu bezpiecznego wyboru i struktury podproblemów.

### 530. `linux-v-systemd-zaleznosci` — sprawdzony

- **Kontrakt:** zapewnić kolejność i gotowość przed startem oraz reakcję na późniejszą awarię bazy. Po ½.
- **Błąd:** odpowiedź przypisująca pełną gotowość samemu `Requires=` dostała 0,33.
- **Zmiana:** odróżnienie kolejności od gotowości oraz obsługa awarii.

### 531. `grpc-v-streaming-vs-unary` — sprawdzony

- **Kontrakt:** podać korzyść wielokomunikatowego RPC oraz koszt utrzymywania strumienia. Po ½.
- **Błąd:** poprawne opisy dostały 0,4 i 0,2.
- **Zmiana:** oddzielna ocena korzyści w gRPC i złożoności stanu, wznawiania lub kontroli tempa.

### 532. `powerbi-u-context-transition` — sprawdzony

- **Kontrakt:** rozróżnić kontekst filtra i wiersza oraz wskazać grupowanie, filtr lub przejście kontekstu we właściwej sytuacji. Po ½.
- **Błąd:** poprawne warianty dostały 0,75 i 0,25.
- **Zmiana:** oddzielna ocena kontekstu i sposobu naprawy, z odrzuceniem twierdzenia, że `CALCULATE` jest zawsze obowiązkowe.

### 533. `kod-u-dwa-zapisy-i-kolejnosc` — sprawdzony

- **Kontrakt:** wskazać utraconą aktualizację i dwie poprawki na różnych poziomach. Po ⅓.
- **Błąd:** oba poprawne warianty dostały 0,8.
- **Zmiana:** ocena nadpisania, zapisu właściwych pól i odrębnej kontroli współbieżności.

### 534. `git-merge-conflict` — sprawdzony

- **Kontrakt:** znaleźć konflikt, oznaczyć rozwiązany `a.txt`, dokończyć scalanie albo je anulować. Po ¼.
- **Błąd:** poprawny wariant dostał 0,5; błędne wskazanie `b.txt` także dostało 0,5.
- **Zmiana:** osobne punkty za właściwe polecenia w czterech krokach; `tests/test_0439_original.py` przyznaje ¾ za rozwiązanie bez kroku dokończenia.

### 535. `postgres-u-write-skew` — sprawdzony

- **Kontrakt:** wyjaśnić, że decyzje z tej samej migawki modyfikują różne wiersze i łamią wspólny warunek oraz rozwiązać problem izolacją albo blokadą. Po ½.
- **Błąd:** poprawne rozwiązania dostały 0,8 i 0,6.
- **Zmiana:** sprawdzenie mechanizmu i sposobu utrzymania warunku niezależnie.

### 536. `olap-u-liczba-a-srednia` — sprawdzony

- **Kontrakt:** wyjaśnić błędne wagi i zaproponować przechowywanie sum i liczebności. Po ½.
- **Błąd:** poprawne warianty dostały 0,33 i 0,17.
- **Zmiana:** oddzielne punkty za różne mianowniki i model z addytywnymi składnikami.

### 537. `py-u-gil-a-watki` — sprawdzony

- **Kontrakt:** wyjaśnić ograniczenie CPU przez GIL i podać dwie odrębne drogi wyjścia. Po ⅓.
- **Błąd:** oba poprawne warianty dostały 0,6; recepta dodania wątków i `asyncio` dostała 0,4.
- **Zmiana:** sprawdzanie szeregowego wykonania bajtkodu i dwóch niezależnych dróg równoległego liczenia. Jedno rozwiązanie z poprawnym wyjaśnieniem daje ⅔ w `tests/test_1702_single_remedy_loses_second_path_group.py`.

### Wyniki prób autora i odtworzenia Qwen

28 ocen wzrosło, 4 spadły, 18 pozostało bez zmian. Wzrosty sprawdzono na treści odpowiedzi. Spadki: 503 nie uzgadnia atrybutów wspólnego wymiaru klienta; 511 nie odróżnia przydziału numeru od blokady zapisu; 531 opisuje strumienie operacji kolekcji zamiast gRPC; 532 błędnie wyklucza automatyczne przejście kontekstu dla miary modelu.

| Karta | Zaliczone próby | Qwen: zapis → odtworzenie |
|---:|---:|---:|
| 488 | 8 | 0,8 → 1 |
| 489 | 8 | 0,4 → 1 |
| 490 | 9 | 1 → 1 |
| 491 | 9 | 0,6 → 1 |
| 492 | 9 | 0,8 → 1 |
| 493 | 8 | 1 → 1 |
| 494 | 8 | 1 → 1 |
| 495 | 8 | 1 → 1 |
| 496 | 8 | 0,75 → 1 |
| 497 | 8 | 0,75 → 1 |
| 498 | 8 | 0 → 1 |
| 499 | 8 | 0,4 → 1 |
| 500 | 8 | 1 → 1 |
| 501 | 8 | 1 → 1 |
| 502 | 8 | 0,75 → 1 |
| 503 | 8 | 0,83 → 0,333 |
| 504 | 8 | 0 → 1 |
| 505 | 8 | 0 → 1 |
| 506 | 8 | 0,5 → 0,5 |
| 507 | 8 | 1 → 1 |
| 508 | 8 | 0,8 → 1 |
| 509 | 8 | 1 → 1 |
| 510 | 8 | 0,83 → 1 |
| 511 | 8 | 0,8 → 0,5 |
| 512 | 8 | 0,8 → 1 |
| 513 | 8 | 0 → 0 |
| 514 | 8 | 1 → 1 |
| 515 | 8 | 0 → 1 |
| 516 | 8 | 0,5 → 1 |
| 517 | 8 | 0,8 → 1 |
| 518 | 8 | 1 → 1 |
| 519 | 8 | 1 → 1 |
| 520 | 8 | 0,25 → 1 |
| 521 | 8 | 0,75 → 1 |
| 522 | 8 | 1 → 1 |
| 523 | 9 | 0,8 → 1 |
| 524 | 8 | 0,6 → 1 |
| 525 | 8 | 0,5 → 1 |
| 526 | 9 | 0,75 → 1 |
| 527 | 8 | 0,667 → 1 |
| 528 | 8 | 1 → 1 |
| 529 | 8 | 0,25 → 1 |
| 530 | 8 | 0,5 → 0,5 |
| 531 | 8 | 1 → 0 |
| 532 | 8 | 0,75 → 0,5 |
| 533 | 8 | 1 → 1 |
| 534 | 9 | 1 → 1 |
| 535 | 8 | 0,8 → 1 |
| 536 | 8 | 0,33 → 1 |
| 537 | 8 | 0,8 → 1 |

## Sprawdzenia zbiorcze

- Manifest zadań: 1786 zadań, `CONTENT e560daf3e0b079ac`, `RUBRIC 1c6ab592aa5b21e7`, zestaw `ts-eb7f3f7984cd`. Zmieniło się tylko pole `rubric` w 50 kluczach partii.
- Migracja v3 (`--manifest`, `--check`): zgodna; `manifest/task-spec-v3.json` bez zmian. Wszystkie 50 publicznych kontraktów i schematów kanału A jest zgodnych z zapisanym przebiegiem.
- Audyt v3: cztery z pięciu kontroli OK, 10 rozjazdów komentarzy `TASK-SPEC-V3`; raport identyczny jak na `dae8bf4`.
- Lista rdzenia (`--wpisz`, `--check`): 74 kandydatów i 0 przyjęć. W `manifest/core-v1.json` zmieniła się etykieta rejestru.
- Selektor (`--sprawdz`): wszystkie 14 partii zgodnych.
- WSL: 726 zaliczonych testów (406 prób kart, w tym 50 kontroli polecenia, oraz 320 testów selektora i regresji); 15 starszych testów pominiętych. Wszystkie próby karty 518 uruchomiono bez pominięć.
- Selektor i lista rdzenia: 54 testy zaliczone. Po przeglądzie pełnego przebiegu ponowiono również 18 prób i regresji kart 492, 499, 503, 522 i 534; wszystkie zaliczone.
- Pierwszy pełny przebieg `-m "not toolchain" -n 4 --dist loadscope` (WSL, 1 h 13 min 13 s): 12 925 zaliczonych, 249 pominiętych, 1 xfail i 116 niepowodzeń. Na czystym `dae8bf4` odtworzono 22 z tych niepowodzeń.
- Ponowiono grupy testów obejmujące wszystkie niepowodzenia z pełnego przebiegu: 1004 zaliczone, 39 niepowodzeń, w tym 22 odtworzone na bazie i jeden dodatkowy parametr sprawdzony przy okazji. Z pierwotnych niepowodzeń 78 przypadków przeszło ponowienie. Pozostałe dotyczyły limitów czasu podprocesów oraz uruchamiania skryptów Bash z końcami linii CRLF w drzewie Windows.
- Na `dae8bf4` uruchomionym z dysku Windows w WSL, z tymi samymi końcami linii skryptów, odtworzono 38 z 39 niepowodzeń z ponowienia (w tym dodatkowy parametr). Ostatni test, lokalna instalacja pakietu (`tests/test_0970_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie.py`), przekraczał limit czasu na dysku Windows; przeszedł na końcowym kodzie w drzewie na dysku WSL w 13,42 s. Nie potwierdzono żadnej nowej regresji.

Kontynuacja: [karty 538–587](rozszerzenie-core-v1-538-587.md).
