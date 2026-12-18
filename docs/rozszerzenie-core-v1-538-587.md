# Rozszerzenie `core-v1`: karty 538–587

Kontynuacja [kart 488–537](rozszerzenie-core-v1-488-537.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 537 kluczy z poprzednich partii pozostało 415 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `99e8129`.

## Reguła doboru 5

[Reguła 4](rozszerzenie-core-v1-488-537.md#reguła-doboru-4) dawała już tylko 3 karty Liczb, 9 kart Logiki i 9 kart Struktur, a pozostałe miejsca przechodziły na Język (29 kart, z tego 23 z JavaScriptu i C#). Użytkownik zatwierdził czwarty poziom dziedzin (`DZIEDZINY_REGULY_5`) dla grup z brakami: GCP, Azure i AWS dla Liczb; C, TypeScript i Java dla Logiki; Docker, Kubernetes i Terraform dla Struktur. Język ma zapas w JavaScripcie i C#, więc nie dostał nowego poziomu. W obrębie grupy kolejność wynika z liczby pozostałych kluczy tekstowych, z remisem rozstrzyganym alfabetycznie.

Selektor (`--nastepna 10`) wyczerpuje kolejne poziomy `DZIEDZINY_REGULY_2` … `DZIEDZINY_REGULY_5`. W obrębie poziomu bierze po jednej karcie z dostępnych dziedzin w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-538-587.md", 10, 5)`.

## Pominięcia i zastępstwa

Wykonanie nadal nie ma kwalifikujących się zadań, więc jego 10 miejsc przeszło na grupy z zapasem. Poziomy i rzeczywiste kwoty:

- **Liczby: 13 z 10.** Poziom reguły 4 daje ostatnie 2 karty OLAP i 1 Power BI. Nowy poziom daje 4 karty GCP, 3 Azure i 3 AWS.
- **Logika: 13 z 10.** Poziom reguły 4 daje ostatnie 2 karty Pythona, 1 z algorytmiki i 4 z kodu. Nowy poziom daje po 2 karty C, TypeScriptu i Javy.
- **Język: 12 z 10.** Programowanie daje 3 karty, Linux 2, Git 1, a JavaScript i C# po 3.
- **Struktury: 12 z 10.** Poziom reguły 4 daje ostatnie 4 karty hurtowni danych, 3 gRPC i 2 PostgreSQL. Nowy poziom daje po 1 karcie Dockera, Kubernetesa i Terraformu.
- **Wykonanie: 0 z 10.** W puli nie ma kwalifikujących się zadań `code`; C, C++, C# i TypeScript wciąż wymagają kompilatorów spoza izolowanego środowiska prób.

Użytkownik zatwierdził cztery wyłączenia zapisane w `BLISKIE_DUPLIKATY`:

- `py-v-gil-i-watki` → `py-u-gil-a-watki`: karta 537 już pyta o pętlę liczącą w wątkach CPythona z GIL-em, przyczynę i wyjście.
- `python-h-domyslny-argument` → `py-v-domyslny-argument-mutowalny`: karta 513 już wymaga wyjaśnienia mutowalnej listy jako argumentu domyślnego.
- `js-nullish` → `edge-falsy-zero`: obie dotyczą różnicy między `??` i `||` przy wartości 0; zostaje karta wymagająca kodu.
- `cs-h-struktura-vs-klasa` → `cs-h-struct-mutacja`: obie dotyczą semantyki wartości `struct` przy zmianie kopii; zostaje karta z trzema częściami.

Para `azure-v-queue-widocznosc` i `aws-v-sqs-widocznosc` dotyczy tego samego mechanizmu (limit widoczności komunikatu w kolejce), ale użytkownik zdecydował zostawić obie jako karty różnych usług. Selektor uzupełnił partię kluczami nowego poziomu.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 538 | Liczby | `olap-gwiazda-vs-platek` | 2 | sprawdzony; poprawiono rubrykę |
| 539 | Logika | `py-u-rekurencja-i-limit-glebokosci` | 6 | sprawdzony; poprawiono rubrykę |
| 540 | Język | `prog-u-limit-pamieci-i-struktura` | 6 | sprawdzony; poprawiono rubrykę |
| 541 | Struktury | `hurtownia-v-zmiana-wymiaru` | 5 | sprawdzony; poprawiono rubrykę |
| 542 | Liczby | `pbi-pulapka-dax-filtr` | 4 | sprawdzony; poprawiono rubrykę |
| 543 | Logika | `algorytmika-h-dwa-stosy-kolejka` | 4 | sprawdzony; poprawiono rubrykę |
| 544 | Język | `linux-chmod-750` | 2 | sprawdzony; poprawiono rubrykę |
| 545 | Struktury | `grpc-v-deadline-przez-posrednika` | 5 | sprawdzony; poprawiono rubrykę |
| 546 | Liczby | `olap-h-rollup-vs-cube` | 4 | sprawdzony; poprawiono rubrykę |
| 547 | Logika | `kod-u-zegary-nieporownywalne` | 6 | sprawdzony; poprawiono rubrykę |
| 548 | Język | `git-submodule-vs-subtree` | 3 | sprawdzony; poprawiono rubrykę |
| 549 | Struktury | `postgres-v-zakleszczenie-dwoch-transakcji` | 5 | sprawdzony; poprawiono rubrykę |
| 550 | Liczby | `gcp-gcloud-upload` | 2 | sprawdzony; poprawiono rubrykę |
| 551 | Logika | `py-u-asycon-oczekuje-w-petli` | 6 | sprawdzony; poprawiono rubrykę |
| 552 | Język | `basic-http-get` | 1 | sprawdzony; poprawiono rubrykę |
| 553 | Struktury | `hurtownia-u-data-a-strefa` | 6 | sprawdzony; poprawiono rubrykę |
| 554 | Liczby | `azure-v-queue-widocznosc` | 5 | sprawdzony; poprawiono rubrykę |
| 555 | Logika | `kod-u-klucz-a-czas` | 6 | sprawdzony; poprawiono rubrykę |
| 556 | Język | `linux-stderr` | 2 | sprawdzony; poprawiono rubrykę |
| 557 | Struktury | `grpc-proto-definicja` | 2 | sprawdzony; poprawiono rubrykę |
| 558 | Liczby | `aws-iam-role-vs-user` | 2 | sprawdzony; poprawiono rubrykę |
| 559 | Logika | `kod-u-atomowy-zapis-wielu-plikow` | 6 | sprawdzony; poprawiono rubrykę |
| 560 | Język | `solid-srp-refactor` | 3 | sprawdzony; poprawiono rubrykę |
| 561 | Struktury | `postgres-v-transakcja-bez-zakonczenia` | 5 | sprawdzony; poprawiono rubrykę |
| 562 | Liczby | `gcp-h-alert-budzetowy-nie-wylacza` | 4 | sprawdzony; poprawiono rubrykę |
| 563 | Logika | `kod-v-serializacja-nie-zgodna-miedzy-wersjami` | 5 | sprawdzony; poprawiono rubrykę |
| 564 | Język | `js-this` | 3 | sprawdzony; poprawiono rubrykę |
| 565 | Struktury | `hurtownia-h-data-wymiar` | 4 | sprawdzony; poprawiono rubrykę |
| 566 | Liczby | `azure-v-funkcja-zimna` | 5 | sprawdzony; poprawiono rubrykę |
| 567 | Logika | `c-h-brak-zakonczenia-nul` | 4 | sprawdzony; poprawiono rubrykę |
| 568 | Język | `cs-u-pulapka-closure-petli` | 6 | sprawdzony; poprawiono rubrykę |
| 569 | Struktury | `grpc-h-limit-rozmiaru-komunikatu` | 4 | sprawdzony; poprawiono rubrykę |
| 570 | Liczby | `aws-v-s3-spójność` | 5 | sprawdzony; poprawiono rubrykę |
| 571 | Logika | `ts-u-wariancja-tablic` | 6 | sprawdzony; poprawiono rubrykę |
| 572 | Język | `js-array-metody` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 573 | Struktury | `hurtownia-partycjonowanie` | 3 | sprawdzony; poprawiono rubrykę |
| 574 | Liczby | `gcp-bigquery-zapytanie` | 2 | sprawdzony; poprawiono rubrykę |
| 575 | Logika | `java-u-wyciek-pamieci` | 6 | sprawdzony; poprawiono rubrykę |
| 576 | Język | `cs-h-lock-wartosc` | 4 | sprawdzony; poprawiono rubrykę |
| 577 | Struktury | `docker-compose-uslugi` | 2 | sprawdzony; poprawiono rubrykę |
| 578 | Liczby | `azure-u-subskrypcje-governance` | 6 | sprawdzony; poprawiono rubrykę |
| 579 | Logika | `c-u-funkcja-w-obsludze-sygnalu` | 6 | sprawdzony; poprawiono rubrykę |
| 580 | Język | `js-u-petla-zdarzen` | 6 | sprawdzony; poprawiono rubrykę |
| 581 | Struktury | `k8s-u-requests-a-limits` | 6 | sprawdzony; poprawiono rubrykę |
| 582 | Liczby | `aws-v-sqs-widocznosc` | 5 | sprawdzony; poprawiono rubrykę |
| 583 | Logika | `typescript-h-readonly-a-stale` | 4 | sprawdzony; poprawiono rubrykę |
| 584 | Język | `cs-u-wydajnosc-alokacji` | 6 | sprawdzony; poprawiono rubrykę |
| 585 | Struktury | `terraform-h-stan` | 4 | sprawdzony; poprawiono rubrykę |
| 586 | Liczby | `gcp-iam-role` | 3 | sprawdzony; poprawiono rubrykę |
| 587 | Logika | `java-u-watki-a-widocznosc` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_538_587.py`. Wyniki w części „Błąd” pochodzą z graderów z `99e8129`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_538_587.py`.

### 538. `olap-gwiazda-vs-platek` — sprawdzony

- **Kontrakt:** gwiazda ma zdenormalizowane wymiary, a płatek śniegu wymiary znormalizowane w hierarchie; kompromis to mniej złączeń i szybsze zapytania wobec mniejszej redundancji; wybór gwiazdy jako domyślnej z uzasadnieniem. Po ⅓.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zdań wzorca: oba poprawne warianty i poprawna odpowiedź Qwen dostały 0.
- **Zmiana i dowód:** cechy są przypisywane do encji, o której mówi dany fragment, więc zamiana gwiazdy z płatkiem albo wybór „płatka zamiast gwiazdy” nie dostaje punktów. Przeszło 9 prób karty i 2 istniejące regresje (`test_0055`, `test_0757`). Qwen: 0 → 1.

### 539. `py-u-rekurencja-i-limit-glebokosci` — sprawdzony

- **Kontrakt:** memoizacja nie skraca łańcucha wywołań, więc głębokość stosu rośnie z n ponad limit około 1000 ramek; dwie różne poprawki (iteracja, jawny stos, podniesienie limitu, stopniowe wypełnianie pamięci wyników). Po ⅓ za mechanizm i każdą poprawkę.
- **Błąd:** lista słów kluczowych dostała 1; odpowiedź z jedną poprawką dostała 1; poprawny wariant z rozgrzaniem pamięci i jawnym stosem dostał 0,6.
- **Zmiana i dowód:** osobno mechanizm (głębokość, limit, brak skrócenia łańcucha) i liczba różnych poprawek; błędna przyczyna („cache się przepełnia”) zeruje mechanizm, a rekurencja ogonowa i `lru_cache` nie są poprawkami. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 540. `prog-u-limit-pamieci-i-struktura` — sprawdzony

- **Kontrakt:** dwa zjawiska (bufor rośnie bez limitu z liczbą unikalnych kluczy; jądro zabija proces przez OOM/SIGKILL bez szansy na wyjątek) oraz zmiana struktur (limit/LRU, dysk, partycjonowanie, strumień) i obsługi (monitorowanie pamięci, kontrolowane zakończenie, partie, wznawianie). Po ¼.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant z OOM killerem „z zewnątrz” dostał 0,6; poprawna odpowiedź Qwen 0,4.
- **Zmiana i dowód:** każde zjawisko i każda warstwa poprawki ma osobny punkt; twierdzenie, że `MemoryError` albo SIGKILL da się złapać, zeruje punkt OOM i obsługi. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,4 → 1.

### 541. `hurtownia-v-zmiana-wymiaru` — sprawdzony

- **Kontrakt:** raport pokaże adres A, bo klucz faktu wskazuje zachowany wiersz historyczny; raport według aktualnego adresu tylko inaczej grupuje i nie zmienia starych danych. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały 0,8 i 0,6; odpowiedź twierdząca, że raport as-is zmienia stare dane, dostała 0,4.
- **Zmiana i dowód:** adres musi być zadeklarowany i uzasadniony, a „pokaże adres B” w części o raporcie historycznym go unieważnia; druga część wymaga zaprzeczenia zmiany historii. Przeszło 9 prób karty i 3 istniejące regresje z `tests/test_korekta_tresci_bash_scd2.py`; w tym pliku świadomie zmieniono oczekiwania dla hurtowni: odpowiedź bez drugiej części dostaje ½, a lista haseł 0. Qwen: 0,8 → 1.

### 542. `pbi-pulapka-dax-filtr` — sprawdzony

- **Kontrakt:** licznik i mianownik liczą się w tym samym kontekście filtru; poprawna miara `DIVIDE([m], CALCULATE([m], ALL(...)))` lub z `REMOVEFILTERS`; nazwy funkcji `CALCULATE` i `ALL`/`REMOVEFILTERS`. Po ⅓.
- **Błąd:** poprawny wariant z „kontekście filtru” dostał 0,67, bo grader nie znał odmiany; lista haseł bez miary dostała 0,5.
- **Zmiana i dowód:** odmiana kontekstu filtru, miara sprawdzana jako kod; `ALLSELECTED` nie daje udziału w całości, a fałszywe twierdzenie, że ignoruje krajalnicę, zeruje punkt za funkcje. Przeszło 9 prób karty i 6 istniejących regresji (`test_2146`–`test_2149`, dwa przypadki `test_2249`). Qwen: 0,67 → 1.

### 543. `algorytmika-h-dwa-stosy-kolejka` — sprawdzony

- **Kontrakt:** stos wejściowy dla dodawania, wyjściowy dla pobierania i przerzucenie całej zawartości tylko wtedy, gdy wyjściowy jest pusty; pojedyncze pobranie kosztuje O(n); każdy element jest przenoszony najwyżej raz, więc koszt zamortyzowany jest stały. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant ze „stałą liczbą operacji na element” dostał 0,5; błędny projekt z przenoszeniem z powrotem przy każdym pobraniu też dostał 0,5.
- **Zmiana i dowód:** osobno projekt, koszt pojedynczej operacji (nie mylony z łącznym O(n)) i argument amortyzacji; przenoszenie „z powrotem” zeruje wszystkie trzy. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 544. `linux-chmod-750` — sprawdzony

- **Kontrakt:** pole `Uprawnienia:` z dziewięcioma znakami `rwxr-x---`; wartość niepodzielna 0/1. Dziesięcioznakowy zapis z typem pliku nie spełnia formatu.
- **Błąd:** poprawna wartość w backtickach z objaśnieniem w nawiasie zawierającym średnik dostała 0; odpowiedź z późniejszą „Poprawką: Uprawnienia: rwxr-xr-x” dostała 1.
- **Zmiana i dowód:** zadeklarowana wartość i każda nieodrzucona wzmianka dziewięcioznakowego trybu muszą być równe `rwxr-x---`. Przeszło 11 prób karty i regresje z `tests/test_grader_answer_contracts.py` oraz `tests/test_0626_wzorce_nowych_zadan_przechodza_a_negatywy_nie.py`. Qwen: 1 → 1.

### 545. `grpc-v-deadline-przez-posrednika` — sprawdzony

- **Kontrakt:** przyczyna (pośrednik nie przekazuje terminu i czeka według własnego, dłuższego limitu), poprawka (propagacja terminu lub kontekstu z pozostałym czasem) i przerwanie pracy serwera po anulowaniu. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant bez słowa „kontekst” dostał 0,75; błędna rada „wydłuż termin klienta, serwer niech dokończy” dostała 0,25.
- **Zmiana i dowód:** trzy osobne punkty; zaprzeczenie propagacji nie liczy się jako poprawka, a „serwer powinien dokończyć” zeruje punkt za anulowanie. Przeszło 9 prób karty i regresja `tests/test_0773_etap35_piate_h_w_kazdej_dziedzinie.py`. Qwen: 0,75 → 1.

### 546. `olap-h-rollup-vs-cube` — sprawdzony

- **Kontrakt:** ROLLUP(a, b) daje zestawy (a, b), (a), () — 3; CUBE(a, b) daje (a, b), (a), (b), () — 4; ROLLUP dla hierarchii, CUBE dla wszystkich kombinacji. Po ⅓.
- **Błąd:** stary grader (`shard07_domain` z dosłownymi frazami) dał poprawnym wariantom 0,83, poprawnej odpowiedzi Qwen 0,5, a zamienionym zestawom 0,5 i liście fraz wzorca 0,67.
- **Zmiana i dowód:** zestawy są odczytywane z nawiasów i przypisywane do operatora, liczba musi być podana i zgodna, a wybór jest wiązany z operatorem w tym samym członie zdania. Przeszło 10 prób karty i regresje `test_1286`, `test_1300`, `test_1301`. Qwen: 0,5 → 1.

### 547. `kod-u-zegary-nieporownywalne` — sprawdzony

- **Kontrakt:** przy niepewności 50 ms nie da się ustalić kolejności zdarzeń odległych o 5 ms; mimo to można użyć porządku przyczynowego (zegary logiczne, sekwencje, identyfikatory korelacji) i oznaczać takie zdarzenia jako współbieżne. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; odpowiedź z samą granicą dostała 0,6.
- **Zmiana i dowód:** granica wymaga twierdzenia o nieustalalności kolejności powiązanego z niepewnością zegarów; rada „wystarczy lepiej zsynchronizować i posortować” zeruje obie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 548. `git-submodule-vs-subtree` — sprawdzony

- **Kontrakt:** dla każdego mechanizmu przynajmniej jedna zaleta i jedna wada przypisane właściwemu narzędziu (submoduł: osobne repo i przypięta wersja / dodatkowe `init`/`update`, łatwo zapomnieć; subtree: kod w repo i zwykły klon / większa historia, trudniejsza synchronizacja z oryginałem) oraz wybór subtree dla zespołu bez znajomości Gita. Po ⅓.
- **Błąd:** stary grader (`ext.kw`) zaliczał każde wymienienie nazwy jako wybór: odpowiedź z zamienionymi cechami i wyborem submodułu dostała 1, lista słów kluczowych 1; poprawny wariant z „jednym repo” i „prostszym klonem” dostał 0,67.
- **Zmiana i dowód:** cechy są przypisywane według nagłówkowej wzmianki narzędzia (wzmianka w środku zdania nie przełącza kontekstu), a wybór submodułu albo zamiana cech zeruje punkty. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 549. `postgres-v-zakleszczenie-dwoch-transakcji` — sprawdzony

- **Kontrakt:** przyczyna (zakleszczenie, cykl oczekiwania na blokady), reakcja bazy (wykrycie i przerwanie jednej transakcji), działanie aplikacji (ponowienie całej transakcji) i zapobieganie (stała kolejność blokowania, krótkie transakcje). Po ¼.
- **Błąd:** oba poprawne warianty i poprawna odpowiedź Qwen dostały 0,75, bo grader nie rozpoznawał „tej samej” ani „ustalonej kolejności”; lista słów kluczowych dostała 1, a odpowiedź o „timeoucie sieci” i ponawianiu samego `UPDATE` 0,5.
- **Zmiana i dowód:** cztery osobne punkty; ponowienie tylko ostatniego zapytania i „zwiększenie `deadlock_timeout`” nie są poprawne. Przeszło 9 prób karty i regresja `test_1209`. Qwen: 0,75 → 1.

### 550. `gcp-gcloud-upload` — sprawdzony

- **Kontrakt:** polecenie `gcloud storage cp <plik lokalny> gs://…` i uprawnienie `storage.objects.create` (np. `roles/storage.objectCreator`). Po ½.
- **Błąd:** grader poprawnie odrzucał pobieranie z bucketu, rolę tylko do odczytu i zaprzeczone uprawnienie, ale odpowiedź odwołana na końcu („Wycofuję całą odpowiedź…”) dostała 1.
- **Zmiana i dowód:** rubryka polecenia bez zmian; dochodzi wspólne dla partii odrzucenie odwołanej odpowiedzi i powtórzonego polecenia. Przeszło 9 prób karty i 3 istniejące regresje (`test_1151`, `test_1186`, `test_1187`). Qwen: 1 → 1.

### 551. `py-u-asycon-oczekuje-w-petli` — sprawdzony

- **Kontrakt:** `time.sleep` to synchroniczne wywołanie, które blokuje wątek pętli zdarzeń, więc inne zadania stoją; zajęty rdzeń ma osobną przyczynę (synchroniczne obliczenia lub pętla bez oddawania sterowania), bo samo spanie nie zużywa CPU. Po ½. Polecenie nie wymaga poprawek, więc nie są punktowane.
- **Błąd:** stary grader wymagał nazw poprawek (`asyncio.sleep`, `to_thread`, `gather`): poprawne warianty dostały 0,17 i 0,33, poprawna odpowiedź Qwen 0,33, a lista słów kluczowych 1.
- **Zmiana i dowód:** punkt za blokadę pętli przez `time.sleep` i punkt za osobną przyczynę obciążenia CPU; twierdzenie, że `sleep` spala CPU, zeruje drugi punkt. Przeszło 9 prób karty i regresje `test_1703`–`test_1705`; w `test_1705` świadomie zmieniono oczekiwanie z 0,83 na 0,5, bo odpowiedź przypisuje zużycie rdzenia samemu `sleep`. Qwen: 0,33 → 1.

### 552. `basic-http-get` — sprawdzony

- **Kontrakt:** dwie poprawne, różne różnice, każda przypisana właściwej metodzie: cel (pobranie / przetworzenie danych), bezpieczeństwo i idempotentność, miejsce danych (URL / ciało), cache. Po ½ za różnicę; fałszywe twierdzenie (POST idempotentny, szyfrowany, GET z danymi w ciele) odejmuje ½.
- **Błąd:** stary grader akceptował tylko cel i idempotentność: poprawna odpowiedź o URL/ciele i cache dostała 0, poprawna odpowiedź Qwen 0,5, a lista słów kluczowych 1.
- **Zmiana i dowód:** cechy przypisywane do metody, o której mówi fragment; jawnie odrzucone fałszywe twierdzenie („Nieprawda, że POST jest zawsze idempotentny”) nie jest karane. Przeszło 10 prób karty i regresje `test_1444`, `test_1445`. Qwen: 0,5 → 1.

### 553. `hurtownia-u-data-a-strefa` — sprawdzony

- **Kontrakt:** przyczyna to strefa czasowa (czas lokalny wobec UTC albo inna godzina odcięcia doby), która przesuwa transakcje z okolic północy na inny dzień; ujednolicenie to jedna zapisana reguła (np. UTC w przechowywaniu i konwersja do dnia biznesowego w jednym miejscu). Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały 0,83 i 0,5, a poprawna odpowiedź Qwen 0,5, bo grader wymagał słowa „umowa”.
- **Zmiana i dowód:** przyczyna wymaga strefy i przesunięcia doby, a wskazanie kluczy wymiaru jako przyczyny (polecenie je wyklucza) zeruje oba punkty. Lista haseł z „konwersja … w jednym miejscu” nadal dostaje ½ za ujednolicenie. Przeszło 9 prób karty i regresja `test_0773`. Qwen: 0,5 → 1.

### 554. `azure-v-queue-widocznosc` — sprawdzony

- **Kontrakt:** o powrocie decyduje limit niewidoczności (visibility timeout), po którym nieusunięty komunikat znów jest dostępny; naprawa to przedłużanie widoczności w trakcie pracy albo dłuższy limit niż przetwarzanie; przetwarzanie ma być idempotentne, bo dostarczenie jest co najmniej jednokrotne. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant z „odnawianiem” i deduplikacją dostał 0,75.
- **Zmiana i dowód:** trzy osobne punkty z wiązaniem czasownika do widoczności; „dokładnie jedno dostarczenie” zeruje mechanizm i idempotencję, a usuwanie komunikatu od razu po odebraniu nie jest naprawą. Przeszło 9 prób karty i regresje `test_0773`, `test_1095`. Qwen: 1 → 1.

### 555. `kod-u-klucz-a-czas` — sprawdzony

- **Kontrakt:** żądania po dwóch stronach granicy minuty mają różne klucze i trafiają do różnych wpisów; różny wynik wymaga dodatkowego źródła różnicy (wpis obliczony wcześniej i nieaktualny, zmiana danych, zależność od czasu, niedeterminizm). Po ½.
- **Błąd:** stary grader (`historical_claim_guard`) wymagał słów „dane” i „tożsamość” (wskazówka do poprawy klucza, o którą polecenie nie pyta): oba poprawne warianty dostały 0,5, poprawna odpowiedź Qwen 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** punkt za granicę minuty z różnymi kluczami i punkt za źródło różnicy wyników; kolizja haszy jako przyczyna zeruje oba, a TTL wymieniony jako poprawka nie wyjaśnia różnicy wyników (dawny wzorzec F0132 dostaje ½). Przeszło 10 prób karty i regresje `test_0773`, `test_1123`, `test_0430` (F0132). Qwen: 0,75 → 1.

### 556. `linux-stderr` — sprawdzony

- **Kontrakt:** `2>&1` kieruje stderr tam, gdzie w tej chwili wskazuje stdout; kolejność ma znaczenie, bo najpierw `> out.log` ustawia stdout na plik (w odwrotnej kolejności stderr zostałby na terminalu). Po ½.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zdań wzorca: poprawna odpowiedź Qwen i pierwszy poprawny wariant dostały 0, drugi 0,33.
- **Zmiana i dowód:** kierunek przekierowania jest wiązany (stderr → stdout; odwrotne twierdzenie zeruje punkt), a „kolejność nie ma znaczenia” zeruje drugi punkt. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0 → 1.

### 557. `grpc-proto-definicja` — sprawdzony

- **Kontrakt:** poprawna definicja: `message Liczby` z polami `int32 a`, `int32 b`, `message Wynik` z `int32 suma`, unikalne i dozwolone numery pól, `service Kalkulator` z `rpc Dodaj (Liczby) returns (Wynik)`; bez `syntax = "proto3"` pola muszą mieć etykiety. Wartość niepodzielna 0/1.
- **Błąd:** błędne definicje (zduplikowany numer pola, `int64`, `returns (stream Wynik)`) dostały 0,5, a poprawna definicja z pustym blokiem opcji `{}` przy RPC też tylko 0,5.
- **Zmiana i dowód:** bloki są czytane z zagnieżdżonymi klamrami, a każda wiadomość musi mieć dokładnie wymagane pola; każde odstępstwo daje 0. Przeszło 10 prób karty i regresje `test_0546`, `test_0565`, `test_0567` (mutant z powtórzonym numerem pola). Qwen: 1 → 1.

### 558. `aws-iam-role-vs-user` — sprawdzony

- **Kontrakt:** odpowiedź zaczyna się od `Rola`, a uzasadnienie odwołuje się do rotacji: rola (instance profile) daje tymczasowe poświadczenia rotowane automatycznie, bez trwałych kluczy. Po ½; punkt za uzasadnienie tylko przy poprawnej decyzji.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownie „instance profile” i „automatyczna rotacja poświadczeń”: poprawna odpowiedź Qwen i jeden poprawny wariant dostały 0, drugi 0,5, a lista tych dwóch fraz 1.
- **Zmiana i dowód:** decyzja z początku odpowiedzi, odrzucenie „Rola albo Użytkownik”; uzasadnienie musi mówić o automatycznej rotacji lub tymczasowych poświadczeniach. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0 → 1.

### 559. `kod-u-atomowy-zapis-wielu-plikow` — sprawdzony

- **Kontrakt:** dlaczego wyjątek i kasowanie nie wystarczą (awaria zasilania lub zabicie procesu, przerwane kasowanie niszczy stare dane, bufory systemu); protokół odporny na awarię (zapis nowej generacji, `fsync`, jedna atomowa podmiana wskaźnika, manifestu lub symlinku, a nie kolejne `rename` plików); rola katalogu tymczasowego (ten sam system plików, nieopublikowana wersja, sprzątanie po restarcie). Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały po 0,83, a poprawna odpowiedź Qwen 0,5, bo nie użyła słowa „manifest” ani „rollback”.
- **Zmiana i dowód:** wskaźnik, manifest albo symlink liczy się tylko w pobliżu czasownika podmiany i bez zaprzeczenia; kolejne `rename` „zapewniające wszystko albo nic” i „wystarczy try/except” zerują protokół. Przeszło 11 prób karty i 4 istniejące regresje (`test_0011`–`test_0013`, `test_1122`). Qwen: 0,5 → 1.

### 560. `solid-srp-refactor` — sprawdzony

- **Kontrakt:** nazwana zasada SRP, 3–4 nazwane klasy (poza `ReportService`), odpowiedzialności pokrywające pobieranie, statystyki, dokument i wysyłkę oraz sposób łączenia (orkiestrator, wstrzykiwanie przez konstruktor, fasada). Po ¼; ponad 6 zdań ogranicza wynik do ½.
- **Błąd:** stary grader znał tylko ustalone słowa w nazwach klas: poprawne warianty z `ReportDataFetcher` czy `StatsEngine` dostały 0,6 i 0,4, poprawna odpowiedź Qwen 0,8, a lista słów kluczowych 1.
- **Zmiana i dowód:** klasy są liczone jako identyfikatory CamelCase (interfejs `IName` liczy się z klasą); propozycja zostawienia jednej klasy z metodami prywatnymi zeruje trzy części, a nazwanie innej zasady zamiast SRP zeruje zasadę. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 561. `postgres-v-transakcja-bez-zakonczenia` — sprawdzony

- **Kontrakt:** otwarta transakcja (idle in transaction) trzyma blokady, więc inne zapytania czekają; blokuje usuwanie martwych wierszy przez VACUUM, więc baza puchnie; zapobieganie przez zawsze kończenie transakcji (`finally`, `with`, rollback w ścieżce błędu) i limit czasu po stronie serwera (`idle_in_transaction_session_timeout`). Po ¼.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant z „menedżerem kontekstu” dostał 0,8.
- **Zmiana i dowód:** blokady muszą być powiązane z trzymaniem lub czekaniem; diagnoza „wyciek pamięci / REINDEX” zeruje wszystkie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 562. `gcp-h-alert-budzetowy-nie-wylacza` — sprawdzony

- **Kontrakt:** budżet tylko monitoruje i powiadamia, nie jest limitem; maszynowe ograniczenie to powiadomienie Pub/Sub uruchamiające funkcję, która wyłącza rozliczenia lub zatrzymuje zasoby; twarde limity to kwoty (quotas) na zasoby. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały po 0,8, bo grader nie rozpoznawał „quoty” ani „odłącza”.
- **Zmiana i dowód:** kwoty muszą dotyczyć zasobów, automatyzacja wymaga Pub/Sub, funkcji i akcji wyłączenia; twierdzenie, że budżet jest twardym limitem, zeruje wszystkie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 563. `kod-v-serializacja-nie-zgodna-miedzy-wersjami` — sprawdzony

- **Kontrakt:** błąd to pole wymagane, które łamie zgodność wsteczną, gdy obie wersje działają naraz; naprawa to pole opcjonalne z wartością domyślną albo tolerowanie jego braku i nieznanych pól; wdrożenie przez wersjonowanie lub dwa kroki (wymagalność dopiero po migracji producentów). Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały 0,8 i 0,4 (grader nie znał „backward compatibility” ani „nullable”), a poprawna odpowiedź Qwen 0,6.
- **Zmiana i dowód:** opcjonalność i wersja muszą dotyczyć pola lub kontraktu, a nie stać osobno jako hasła; obwinianie formatu JSON zeruje wszystkie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.

### 564. `js-this` — sprawdzony

- **Kontrakt:** `this` zależy od sposobu wywołania, więc `f()` bez obiektu traci `obj`; dwa sposoby: `obj.metoda.bind(obj)` i funkcja strzałkowa (np. `() => obj.metoda()`). Po ⅓ za mechanizm, `bind` i arrow.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zdań wzorca: poprawna odpowiedź Qwen i oba poprawne warianty z kodem dostały 0.
- **Zmiana i dowód:** `bind` sprawdzany w kodzie; arrow w kodzie albo jako opis przechwycenia `this` z otoczenia; „this wiąże się przy przypisaniu” zeruje mechanizm, a metoda-strzałka w literale obiektu (`metoda: () => this.name`) nie jest poprawką. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0 → 1.

### 565. `hurtownia-h-data-wymiar` — sprawdzony

- **Kontrakt:** wymiar daty niesie gotowe atrybuty kalendarza (dzień tygodnia, kwartał, święta, dni robocze, okres fiskalny) do filtrowania i grupowania; klucz daje jedną spójną definicję kalendarza i pozwala jednemu wymiarowi pełnić kilka ról (data zamówienia, wysyłki). Po ½.
- **Błąd:** lista słów kluczowych dostała 1, a odpowiedź „wymiar daty jest zbędny” 0,5.
- **Zmiana i dowód:** wymagane co najmniej dwa atrybuty kalendarza i ich użycie w raportach; rola musi wystąpić jako rola wymiaru, a nie samo słowo; uznanie wymiaru za zbędny zeruje obie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 566. `azure-v-funkcja-zimna` — sprawdzony

- **Kontrakt:** przyczyną jest zimny start (nowa instancja, uruchomienie środowiska, wczytanie zależności); trzy różne sposoby z czterech kategorii: gotowe instancje (plan Premium, provisioned concurrency), podtrzymywanie wywołaniami z harmonogramu, lżejszy start (mniejszy pakiet, mniej zależności, lazy loading), migawka środowiska. Po ¼.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały po 0,8, a poprawna odpowiedź Qwen 0,6.
- **Zmiana i dowód:** sposoby liczone jako różne kategorie i tylko poza zdaniem z przyczyną (słowo „zależności” w opisie przyczyny nie jest sposobem); błędna przyczyna lub „zwiększ timeout” zerują sposoby. Lista haseł nadal dostaje ¼ za nazwany zimny start. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.

### 567. `c-h-brak-zakonczenia-nul` — sprawdzony

- **Kontrakt:** w `buf[5]` nie ma miejsca na bajt `\0`, więc `printf("%s")` czyta dalej poza bufor (zachowanie niezdefiniowane); naprawa to bufor o jeden bajt większy z terminatorem albo wypisanie z jawną długością (`%.5s`, `fwrite`). Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały 0,6 i 0,8, poprawna odpowiedź Qwen 0,4, a błędna rada „zostaw `char buf[5]` i dopisz `buf[5] = '\0'`” 0,2.
- **Zmiana i dowód:** czytanie poza bufor musi być opisane czasownikiem; poprawka sprawdzana w kodzie albo opisie; pozostawienie `char buf[5]` zeruje naprawę. Przeszło 9 prób karty i 3 istniejące regresje (`test_0684`, `test_1730`, `test_1731`). Qwen: 0,4 → 1.

### 568. `cs-u-pulapka-closure-petli` — sprawdzony

- **Kontrakt:** domknięcie przechwytuje zmienną, a nie jej wartość; w `for` jest jedna zmienna na całą pętlę, a `foreach` daje nową zmienną w każdej iteracji; poprawka to kopia lokalna w ciele pętli albo przejście na `foreach`. Po ⅓. Polecenie nie wskazuje języka, więc poprawne jest też wyjaśnienie na przykładzie JavaScriptu (`var`/`let`, `forEach`).
- **Błąd:** poprawne warianty dostały 0,67 i 0,33, poprawna odpowiedź Qwen (w JavaScripcie) 0,33, a lista fraz wzorca 0,83.
- **Zmiana i dowód:** opis pętli przypisany do `for` albo `foreach` według nagłówkowej wzmianki (także „w `for`”); „lambda kopiuje wartość” zeruje mechanizm, a „`foreach` też współdzieli zmienną” zeruje porównanie. Lista haseł dostaje ⅓ za nazwaną kopię lokalną. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,33 → 1.

### 569. `grpc-h-limit-rozmiaru-komunikatu` — sprawdzony

- **Kontrakt:** odpowiedź przekracza limit rozmiaru pojedynczego komunikatu (domyślnie 4 MiB przy odbiorze po stronie klienta); naprawa to paginacja albo strumieniowanie mniejszych komunikatów (doraźnie podniesienie limitu odbioru). Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty dostały 0,8 i 0,6, a poprawna odpowiedź Qwen 0,8, bo grader wymagał słowa „protobuf” lub „serializacja”.
- **Zmiana i dowód:** przyczyna wymaga limitu rozmiaru i jego przekroczenia, naprawa — zalecenia paginacji, strumieniowania albo podniesienia limitu; wydłużenie terminu lub dodanie pamięci nie jest naprawą. Przeszło 9 prób karty i regresje `test_0003`, `test_0565`. Qwen: 0,8 → 1.

### 570. `aws-v-s3-spójność` — sprawdzony

- **Kontrakt:** a) S3 ma silną spójność po udanym `PUT`, także dla `LIST`; b) dwie przyczyny niezwiązane ze spójnością (prefiks, inny bucket lub region, błędny klucz, paginacja, nieudany `PUT`, cache aplikacji); c) `HeadObject`/`GetObject` na dokładnym kluczu. Po ⅓.
- **Błąd:** odpowiedź „S3 jest strongly consistent dla GET, ale LIST jest eventually consistent” dostała 1, a poprawny wariant z nieudanym `PUT` 0,67.
- **Zmiana i dowód:** twierdzenie o opóźnionym lub ostatecznie spójnym `LIST` albo zaprzeczenie silnej spójności zeruje część a); rozszerzono rozpoznawane przyczyny; odpowiedź z listą „brak `ListBucket` daje pustą listę” nadal traci punkt b). Przeszło 10 prób karty i regresje `test_1298`, `test_1300`, `test_1301`. Qwen: 0,67 → 0,67 (jego część a) twierdzi, że `LIST` może być opóźniony).

### 571. `ts-u-wariancja-tablic` — sprawdzony

- **Kontrakt:** tablice są kowariantne, więc przypisanie tablicy pochodnej do bazowej jest dozwolone, ale zapis przez referencję bazową może wstawić element innego podtypu (dziura w typach w TS, wyjątek w czasie działania w Javie i C#); obejście to widok tylko do odczytu (`readonly`, `IReadOnlyList`) albo kolekcja inwariantna lub kopia. Po ½. Polecenie nie wskazuje języka.
- **Błąd:** stary grader był napisany pod TypeScript (`strictFunctionTypes`, „generyk”) i nie znał formy „kowariantne”: poprawne warianty dostały 0,33 i 0,5, poprawna odpowiedź Qwen (C#/Java) 0,33, a lista słów kluczowych 1.
- **Zmiana i dowód:** reguła wymaga kowariancji i opisu niebezpiecznego zapisu; `readonly` liczy się jako zalecenie, a nie samo hasło; twierdzenie, że tablice są inwariantne, zeruje obie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,33 → 1.

### 572. `js-array-metody` — sprawdzony

- **Kontrakt:** `export function groupBy` z `reduce` na tablicy wejściowej, zwracający tylko własne grupy z właściwymi elementami, także dla kluczy `__proto__`, `constructor` i `toString`. Wartość niepodzielna 0/1.
- **Błąd:** testy wykonawcze były poprawne (pętla `forEach` i akumulator `{}` z kluczami prototypu dostają 0), ale odpowiedź odwołana na końcu dostała 1.
- **Zmiana i dowód:** testy wykonawcze bez zmian; dochodzi odrzucenie odwołanej odpowiedzi i powtórzonego polecenia. Przeszło 8 prób karty w WSL (wykonane, nie pominięte) i regresje z 9 plików (`test_1262`, `test_1263`, `test_1300`, `test_1301`, `test_1342`, `test_1391`–`test_1393`, `test_1526`). Qwen: 0 → 0 (akumulator `{}` nie obsługuje klucza `constructor`).

### 573. `hurtownia-partycjonowanie` — sprawdzony

- **Kontrakt:** partycjonowanie pozwala pomijać partycje spoza zakresu (partition pruning); kluczem jest data lub czas zdarzenia; pułapki to m.in. zbyt drobne partycje, zapytania bez filtra po kluczu lub z funkcją na kolumnie, partycjonowanie po dacie ładowania albo po kolumnie o wysokiej kardynalności. Po ⅓; bez właściwego klucza wynik najwyżej ½.
- **Błąd:** rada „partycjonuj po ID klienta, bo ma wysoką kardynalność; pułapek nie ma” dostała ⅓ (słowa „wysoka kardynalność” liczyły się jako pułapka), a lista słów kluczowych 0,67.
- **Zmiana i dowód:** pułapka musi być nazwana jako problem z partycjami, a zalecenie partycjonowania po ID lub dacie ładowania zeruje klucz i korzyść. Przeszło 9 prób karty i regresje z `tests/test_grader_answer_contracts.py`. Qwen: 1 → 1.

### 574. `gcp-bigquery-zapytanie` — sprawdzony

- **Kontrakt:** zapytanie `SELECT kraj, COUNT(*) FROM projekt.dataset.tabela GROUP BY kraj` (kolejność kolumn, alias i `COUNT(1)` dowolne) oraz rozliczanie za przeskanowane lub przetworzone bajty. Po ½.
- **Błąd:** stary grader sprawdzał tylko słowa `select`, `count`, `group by`: zapytanie z `COUNT(DISTINCT kraj)` i `GROUP BY miasto` oraz rozliczaniem „za zwrócone wiersze” dostało 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** zapytanie sprawdzane jako całość (tabela, grupowanie po `kraj`, liczenie wierszy bez `DISTINCT`); rozliczanie za wiersze zeruje drugi punkt. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 575. `java-u-wyciek-pamieci` — sprawdzony

- **Kontrakt:** metoda to zrzut sterty i analiza ścieżek retencji od korzeni GC (albo porównanie zrzutów w czasie); trzy różne wzorce, np. statyczna mapa lub cache bez limitu, niewyrejestrowane listenery i subskrypcje, `ThreadLocal` w puli wątków, wyciek classloadera, niezamknięte zasoby. Po ¼.
- **Błąd:** poprawny wariant z zasobami, subskrypcjami i classloaderem dostał 0,6, odpowiedź z jednym wzorcem 0,8, a lista słów kluczowych 1.
- **Zmiana i dowód:** wzorce liczone jako różne kategorie i opisane, a nie tylko nazwane (listener wymaga braku wyrejestrowania); „GC sam posprząta, wystarczy zwiększyć `-Xmx`” zeruje wszystko. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 576. `cs-h-lock-wartosc` — sprawdzony

- **Kontrakt:** `lock (this)` blokuje obiekt dostępny dla zewnętrznego kodu, który może zablokować go również i wywołać zakleszczenie; `lock (typeof(X))` blokuje obiekt `Type` współdzielony w całym procesie; poprawnie: prywatny, dedykowany obiekt (`private readonly object`, `System.Threading.Lock`). Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1, a poprawna odpowiedź Qwen 0,75.
- **Zmiana i dowód:** opis ryzyka przypisany do właściwej konstrukcji; twierdzenie, że `lock (this)` jest bezpieczny, i blokowanie na stałym napisie zerują odpowiednie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 577. `docker-compose-uslugi` — sprawdzony

- **Kontrakt:** poprawny artefakt `compose.yaml` (aplikacja z `depends_on` i `condition: service_healthy`, PostgreSQL z healthcheckiem, nazwany wolumen na katalogu danych, hasło z `.env`, host bazy w konfiguracji aplikacji) oraz wyjaśnienie, że w sieci Compose nazwa usługi jest nazwą hosta w DNS. Po ½.
- **Błąd:** po poprawnej walidacji artefaktu stary grader wymagał fraz „nazwa serwisu” i „nazwany wolumen”: poprawne odpowiedzi dostały 0,75 i 0,5, a poprawna odpowiedź Qwen 0,5.
- **Zmiana i dowód:** artefakt nadal sprawdza dotychczasowy walidator compose; wyjaśnienie wymaga powiązania nazwy usługi z hostem lub aliasem DNS, a „łączy się z localhost” je zeruje. Przeszło 9 prób karty i 2 istniejące regresje (`test_1133`, `test_1171`). Qwen: 0,5 → 1.

### 578. `azure-u-subskrypcje-governance` — sprawdzony

- **Kontrakt:** hierarchia grup zarządzania nad subskrypcjami; polityki (inicjatywy Azure Policy) egzekwujące wymagania takie jak diagnostyka i brak publicznego dostępu; dla istniejących zasobów działanie: remediacja, ręczna naprawa albo udokumentowane wyjątki, bo polityka sama ich nie naprawi. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; odpowiedź „każdy zespół pilnuje sam, polityki same naprawią istniejące zasoby” dostała 0,4.
- **Zmiana i dowód:** część o istniejących zasobach wymaga działania (wyjątki muszą być zapisane lub nadane, a nie tylko wymienione), a twierdzenie o samoczynnej naprawie zeruje ją. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 579. `c-u-funkcja-w-obsludze-sygnalu` — sprawdzony

- **Kontrakt:** sygnał przerywa program w dowolnym miejscu, także w `malloc`/`printf` trzymających wewnętrzną blokadę; ponowne wywołanie w handlerze czeka na tę blokadę i zakleszcza proces; reguła: w handlerze tylko funkcje async-signal-safe, najlepiej ustawienie flagi `volatile sig_atomic_t` (albo `write()`) i obsługa w pętli głównej. Po ½.
- **Błąd:** lista słów kluczowych dostała 1, a poprawny wariant bez słowa „przerywa” 0,8.
- **Zmiana i dowód:** mechanizm wymaga blokady, zakleszczenia i przerwania; twierdzenie, że `printf` jest async-signal-safe albo że SIGINT jest ignorowany, zeruje obie części. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 580. `js-u-petla-zdarzen` — sprawdzony

- **Kontrakt:** jeden wątek główny wykonuje zadania z kolejki po kolei, a długie zadanie synchroniczne blokuje renderowanie; podział to porcje z oddaniem sterowania przez makrozadanie (`setTimeout`, `requestAnimationFrame`, `scheduler.yield`) albo przeniesienie obliczeń do Web Workera. Po ½.
- **Błąd:** lista słów kluczowych dostała 1, poprawny wariant z „głównym wątkiem” 0,8, a poprawna odpowiedź Qwen 0,8.
- **Zmiana i dowód:** oddanie sterowania samym `await Promise.resolve()` nie daje klatki, więc nie liczy się jako podział; „async działa równolegle w wielu wątkach” zeruje obie części. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 581. `k8s-u-requests-a-limits` — sprawdzony

- **Kontrakt:** scheduler przydziela pod według `requests` (rezerwacji), a nie bieżącego zużycia, więc wolna pamięć może być zarezerwowana; poprawka to urealnienie `requests`, dodanie węzłów albo autoskalowanie. Po ½.
- **Błąd:** poprawny wariant bez słowa „limit” dostał 0,5, poprawna odpowiedź Qwen 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** mechanizm wymaga `requests` i rozróżnienia rezerwacji od zużycia; twierdzenie, że decydują `limits`, i rada „zwiększ limit” zerują odpowiednie części. Przeszło 9 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

### 582. `aws-v-sqs-widocznosc` — sprawdzony

- **Kontrakt:** jak w karcie 554: powrót wynika z visibility timeout (10 s przy pracy 30 s); naprawa to dłuższy timeout albo przedłużanie przez `ChangeMessageVisibility` i usuwanie po sukcesie; przetwarzanie ma być idempotentne. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 0,75; odpowiedź z mechanizmem i dłuższym timeoutem, bez idempotencji, dostała 0,5.
- **Zmiana i dowód:** ta sama rubryka co w karcie 554, rozszerzona o `ChangeMessageVisibility` i „wydłużanie” widoczności (karta 554 przeszła ponownie wszystkie próby). Przeszło 9 prób karty i regresje `test_0773`, `test_1287`, `test_1300`, `test_1301`. Qwen: 0,75 → 1.

### 583. `typescript-h-readonly-a-stale` — sprawdzony

- **Kontrakt:** `readonly` przy polu chroni tylko przypisanie referencji, a tablica pozostaje mutowalna (`push`, `splice`, przypisanie po indeksie); realną ochronę daje typ `readonly string[]` / `ReadonlyArray<string>`, a w czasie działania `Object.freeze` lub kopia. Po ½.
- **Błąd:** lista słów kluczowych dostała 1.
- **Zmiana i dowód:** ochrona sprawdzana jako typ tablicy tylko do odczytu albo `Object.freeze` (sama „kopia” czy `const` nie wystarczą); twierdzenie, że `readonly` chroni zawartość i to błąd kompilatora, zeruje obie części. Przeszło 9 prób karty i regresja `test_0773`. Qwen: 1 → 1.

### 584. `cs-u-wydajnosc-alokacji` — sprawdzony

- **Kontrakt:** dwie różne techniki ograniczenia alokacji w gorącej ścieżce (pule `ArrayPool`/`ObjectPool`, `Span<T>`/`stackalloc`, `struct` i unikanie boxingu, `StringBuilder` zamiast konkatenacji, prealokacja pojemności, unikanie LINQ i domknięć) oraz kompromis (czytelność, utrzymanie, ryzyko użycia po zwrocie do puli, pamięć trzymana przez pule). Po ⅓.
- **Błąd:** stary grader wymagał sześciu grup haseł, w tym LOH i pokoleń GC: poprawne warianty dostały 0,83 i 0,33, a lista słów kluczowych 1; rada „wywołuj `GC.Collect()` po każdym żądaniu” dostała 0,33.
- **Zmiana i dowód:** techniki liczone jako różne kategorie i tylko w zdaniach z zaleceniem lub działaniem; wymuszanie `GC.Collect()` i „nie ma kompromisu” zerują wszystko. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,83 → 1.

### 585. `terraform-h-stan` — sprawdzony

- **Kontrakt:** stan to mapowanie zasobów z kodu na rzeczywiste obiekty (identyfikatory, atrybuty), więc osobne lokalne stany nie wiedzą o sobie; rozwiązaniem jest wspólny zdalny backend (S3 z DynamoDB, Terraform Cloud, gcs, azurerm), najlepiej z blokadą i importem istniejących zasobów. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant bez słowa „blokada” dostał 0,75, poprawna odpowiedź Qwen 0,75, a rada „commitujcie `terraform.tfstate` do gita” 0,25.
- **Zmiana i dowód:** rola stanu wymaga zdania o tym, czym stan jest; trzymanie stanu w gicie nie jest rozwiązaniem, a „stan jest tylko cache” zeruje pierwszą część. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 586. `gcp-iam-role` — sprawdzony

- **Kontrakt:** `gcloud storage buckets add-iam-policy-binding gs://… --member=user:… --role=roles/storage.objectViewer` w jednym poleceniu na poziomie bucketu; zadeklarowana rola nie może być inna. Wartość niepodzielna 0/1.
- **Błąd:** walidator polecenia był poprawny (rola na projekcie i `objectAdmin` dostają 0), ale odpowiedź odwołana na końcu i odpowiedź z deklaracją „Rola: roles/storage.admin” obok poprawnego polecenia dostały 1.
- **Zmiana i dowód:** dotychczasowy walidator polecenia bez zmian; każda zadeklarowana rola musi być `objectViewer`, a odwołanie i powtórzone polecenie dają 0. Przeszło 9 prób karty i 2 istniejące regresje (`test_1151`, `test_1162`). Qwen: 1 → 1.

### 587. `java-u-watki-a-widocznosc` — sprawdzony

- **Kontrakt:** to nie błąd kompilatora, lecz widoczność zapisu między wątkami w modelu pamięci (odczyt z rejestru lub cache, wyniesienie odczytu z pętli przez JIT); naprawa: `volatile`, `AtomicBoolean` albo synchronizacja. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawny wariant z `AtomicBoolean` i „happens-before” dostał 0,5, a poprawna odpowiedź Qwen 0,75.
- **Zmiana i dowód:** diagnoza wymaga zaprzeczenia błędu kompilatora i przyczyny; „tak, to błąd kompilatora” zeruje ją, a `Thread.sleep` nie jest naprawą. Przeszło 9 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

## Sprawdzenia zbiorcze

- Manifest zadań: 1786 zadań, `CONTENT e560daf3e0b079ac`, `RUBRIC 9f79f6cf98d7bad9`, zestaw `ts-090193fe41a6`. Zmieniło się tylko pole `rubric` w 50 kluczach partii.
- Migracja v3 (`--manifest`, `--check`): zgodna; `manifest/task-spec-v3.json` bez zmian. Wszystkie 50 publicznych kontraktów i schematów kanału A jest zgodnych z zapisanym przebiegiem.
- Audyt v3: cztery z pięciu kontroli OK, 10 rozjazdów komentarzy `TASK-SPEC-V3`; raport identyczny jak na `99e8129`.
- Lista rdzenia (`--wpisz`, `--check`): 74 kandydatów i 0 przyjęć. W `manifest/core-v1.json` zmieniła się etykieta rejestru.
- Selektor (`--sprawdz`): wszystkie 15 partii zgodnych; 15 testów selektora zaliczonych (w tym nowy test reguły 5).
- Próby kart: 456 testów w `tests/test_core_extension_538_587.py`, w tym próby wykonawcze karty 572 uruchomione w WSL bez pominięć.
- Pełny przebieg `-m "not toolchain" -n 4 --dist loadscope` (WSL, 1 h 7 min 5 s): 13 461 zaliczonych, 249 pominiętych, 1 xfail i 42 niepowodzenia.
- Na czystym worktree `99e8129` odtworzono 35 z 42 niepowodzeń. Z pozostałych siedmiu: pięć testów skryptów Bash (`test_minimum_python_313`, `test_shell_python313_fallback`) pada tylko w kopii roboczej, w której pliki `.sh` mają końce linii CRLF (czysty worktree ma LF, a partia nie zmienia żadnego `.sh`); `test_1378` przekroczył limit czasu pod obciążeniem i przeszedł uruchomiony osobno; `test_0430` (F0132) był rzeczywistą regresją karty 555 — rubryka liczyła wzmiankę o TTL jako źródło różnicy wyników. Po poprawce test przechodzi, próby karty uzupełniono o ten przypadek, a manifest zadań się nie zmienił.

Kontynuacja: [karty 588–637](rozszerzenie-core-v1-588-637.md).
