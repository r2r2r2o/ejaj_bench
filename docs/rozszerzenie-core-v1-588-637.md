# Rozszerzenie `core-v1`: karty 588–637

Kontynuacja [kart 538–587](rozszerzenie-core-v1-538-587.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 587 kluczy z poprzednich partii pozostało 365 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `11db0b8`.

## Reguła doboru

Bez zmian względem [reguły 5](rozszerzenie-core-v1-538-587.md#reguła-doboru-5). Wcześniejsze poziomy (`DZIEDZINY_REGULY_2` … `DZIEDZINY_REGULY_4`) są już wyczerpane we wszystkich grupach, więc cała partia pochodzi z czwartego poziomu dziedzin: GCP, Azure i AWS dla Liczb; C, TypeScript i Java dla Logiki; JavaScript i C# dla Języka; Docker, Kubernetes i Terraform dla Struktur. Selektor (`--nastepna 10`) bierze po jednej karcie z dostępnych dziedzin w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-588-637.md", 10, 5)`.

## Pominięcia i zastępstwa

Wykonanie nadal nie ma kwalifikujących się zadań, więc jego 10 miejsc przeszło na grupy z zapasem. Rzeczywiste kwoty:

- **Liczby: 13 z 10.** 5 kart GCP, 4 Azure i 4 AWS.
- **Logika: 11 z 10.** Po 4 karty C i TypeScriptu, 3 karty Javy; to ostatnie kwalifikujące się klucze Logiki na wszystkich poziomach reguły 5.
- **Język: 13 z 10.** 7 kart JavaScriptu i 6 kart C#.
- **Struktury: 13 z 10.** 5 kart Dockera, po 4 Kubernetesa i Terraformu.
- **Wykonanie: 0 z 10.** W puli nie ma kwalifikujących się zadań `code`; C, C++, C# i TypeScript wciąż wymagają kompilatorów spoza izolowanego środowiska prób.

Użytkownik zatwierdził dwa wyłączenia zapisane w `BLISKIE_DUPLIKATY`:

- `terraform-v-stan-zdalny-blokada` → `terraform-h-stan`: karta 585 już wymaga wspólnego zdalnego stanu z blokadą jako rozwiązania konfliktu dwóch zespołów.
- `azure-h-identity-dostep` → `azure-u-managed-identity`: obie dotyczą tożsamości zarządzanej nadanej zasobowi zamiast klucza w konfiguracji; zostaje karta o zastąpieniu hasła i zmianie uprawnień.

Selektor uzupełnił partię kluczami `azure-h-private-endpoint-a-dns` i `terraform-v-licznik-a-for-each`.

Użytkownik zdecydował zostawić trzy pary podobnych kart:

- `aws-v-lambda-zimny-start` i karta 566 `azure-v-funkcja-zimna`: ten sam mechanizm zimnego startu w różnych usługach, jak wcześniej para kolejek SQS i Azure Queue.
- `azure-v-kolejka-duplikaty` oraz karty 554 `azure-v-queue-widocznosc` i 582 `aws-v-sqs-widocznosc`: nowa karta dotyczy dostawy „co najmniej raz” i idempotencji, a nie limitu widoczności.
- `gcp-h-konto-uslugi-klucz` i `azure-u-managed-identity`: ryzyko ręcznie pobranego klucza konta usługi w GCP wobec migracji z hasła na tożsamość zarządzaną w Azure.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 588 | Liczby | `gcp-h-zwrotny-adres` | 4 | sprawdzony; poprawiono rubrykę |
| 589 | Logika | `c-h-znak-ze-signed-char` | 4 | sprawdzony; poprawiono rubrykę |
| 590 | Język | `js-flatten` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 591 | Struktury | `docker-v-arg-a-env` | 5 | sprawdzony; poprawiono rubrykę |
| 592 | Liczby | `azure-u-managed-identity` | 6 | sprawdzony; poprawiono rubrykę |
| 593 | Logika | `ts-h-wyczerpujaca-unia` | 4 | sprawdzony; poprawiono rubrykę |
| 594 | Język | `cs-v-async-w-petli` | 5 | sprawdzony; poprawiono rubrykę |
| 595 | Struktury | `k8s-deployment-yaml` | 2 | sprawdzony; poprawiono rubrykę |
| 596 | Liczby | `aws-vpc-route` | 3 | sprawdzony; poprawiono rubrykę |
| 597 | Logika | `java-v-equals-hashcode` | 5 | sprawdzony; poprawiono rubrykę |
| 598 | Język | `edge-falsy-zero` | 4 | sprawdzony; poprawiono rubrykę |
| 599 | Struktury | `terraform-h-zaleznosc-cykliczna` | 4 | sprawdzony; poprawiono rubrykę |
| 600 | Liczby | `gcp-u-koszt-pamieci-podrecznej` | 6 | sprawdzony; poprawiono rubrykę |
| 601 | Logika | `c-v-scanf-i-niezainicjalizowana-zmienna` | 5 | sprawdzony; poprawiono rubrykę |
| 602 | Język | `cs-v-record-vs-klasa` | 5 | sprawdzony; poprawiono rubrykę |
| 603 | Struktury | `docker-h-warstwy-cache` | 4 | sprawdzony; poprawiono rubrykę |
| 604 | Liczby | `azure-v-kolejka-duplikaty` | 5 | sprawdzony; poprawiono rubrykę |
| 605 | Logika | `ts-h-type-guard` | 4 | sprawdzony; poprawiono rubrykę |
| 606 | Język | `js-protypy` | 3 | sprawdzony; poprawiono rubrykę |
| 607 | Struktury | `k8s-v-probe-a-ruchu` | 5 | sprawdzony; poprawiono rubrykę |
| 608 | Liczby | `aws-lambda-memory` | 2 | sprawdzony; poprawiono rubrykę |
| 609 | Logika | `java-h-string-w-petli` | 4 | sprawdzony; poprawiono rubrykę |
| 610 | Język | `csharp-h-inicjalizator-a-konstruktor` | 4 | sprawdzony; poprawiono rubrykę |
| 611 | Struktury | `tf-plan-review` | 3 | sprawdzony; poprawiono rubrykę |
| 612 | Liczby | `gcp-u-koszt-bez-etykiet` | 6 | sprawdzony; poprawiono rubrykę |
| 613 | Logika | `c-u-cstring-a-rozmiar` | 6 | sprawdzony; poprawiono rubrykę |
| 614 | Język | `js-u-microtask-a-makrotask` | 6 | sprawdzony; poprawiono rubrykę |
| 615 | Struktury | `docker-pulapka-latest-tag` | 2 | sprawdzony; poprawiono rubrykę |
| 616 | Liczby | `azure-v-ponowienia-burza` | 5 | sprawdzony; poprawiono rubrykę |
| 617 | Logika | `ts-v-any-unknown` | 5 | sprawdzony; poprawiono rubrykę |
| 618 | Język | `cs-u-task-run-synchronizacja` | 6 | sprawdzony; poprawiono rubrykę |
| 619 | Struktury | `kubernetes-h-liveness-a-startup` | 4 | sprawdzony; poprawiono rubrykę |
| 620 | Liczby | `aws-v-lambda-zimny-start` | 5 | sprawdzony; poprawiono rubrykę |
| 621 | Logika | `java-v-usuwanie-w-petli` | 5 | sprawdzony; poprawiono rubrykę |
| 622 | Język | `basic-js-typy` | 1 | sprawdzony; poprawiono rubrykę |
| 623 | Struktury | `terraform-v-import-drift` | 5 | sprawdzony; poprawiono rubrykę |
| 624 | Liczby | `gcp-v-replika-stare-dane` | 5 | sprawdzony; poprawiono rubrykę |
| 625 | Logika | `c-v-modulo-dla-ujemnych` | 5 | sprawdzony; poprawiono rubrykę |
| 626 | Język | `cs-review` | 3 | sprawdzony; poprawiono rubrykę |
| 627 | Struktury | `dockerfile-multistage` | 2 | sprawdzony; poprawiono rubrykę |
| 628 | Liczby | `azure-h-private-endpoint-a-dns` | 4 | sprawdzony; poprawiono rubrykę |
| 629 | Logika | `ts-u-wariancja-funkcji` | 6 | sprawdzony; poprawiono rubrykę |
| 630 | Język | `js-promise-all` | 2 | sprawdzony; poprawiono rubrykę |
| 631 | Struktury | `k8s-v-trwalosc-danych` | 5 | sprawdzony; poprawiono rubrykę |
| 632 | Liczby | `aws-u-iam-rola-a-zaufanie` | 6 | sprawdzony; poprawiono rubrykę |
| 633 | Język | `cs-h-struct-mutacja` | 4 | sprawdzony; poprawiono rubrykę |
| 634 | Struktury | `terraform-v-licznik-a-for-each` | 5 | sprawdzony; poprawiono rubrykę |
| 635 | Liczby | `gcp-h-konto-uslugi-klucz` | 3 | sprawdzony; poprawiono rubrykę |
| 636 | Język | `js-v-null-a-undefined` | 5 | sprawdzony; poprawiono rubrykę |
| 637 | Struktury | `docker-u-warstwy-a-rozmiar` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_588_637.py`. Wyniki w części „Błąd” pochodzą z graderów z `11db0b8`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_588_637.py`.

### 588. `gcp-h-zwrotny-adres` — sprawdzony

- **Kontrakt:** przypisany był efemeryczny (tymczasowy) zewnętrzny adres IP, który GCP zwalnia przy zatrzymaniu maszyny; żeby się nie zmieniał, trzeba zarezerwować adres statyczny (albo awansować obecny na statyczny) i przypisać go do instancji. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne warianty bez słowa „restart” albo „rezerwacja” dostały 0,75, a odpowiedź „adres był statyczny zarezerwowany, zamień go na efemeryczny” 0,75.
- **Zmiana i dowód:** typ adresu musi być stwierdzeniem o adresie, a twierdzenie, że adres był statyczny, je zeruje; naprawą jest rezerwacja lub awans na adres statyczny, a nie zamiana na efemeryczny ani DDNS. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

### 589. `c-h-znak-ze-signed-char` — sprawdzony

- **Kontrakt:** polecenie pyta tylko „dlaczego”: znakowość `char` zależy od implementacji (signed na jednej platformie, unsigned na drugiej), a 200 nie mieści się w zakresie signed char (staje się −56), więc porównanie z 200 jest fałszywe. Po ½; naprawa nie jest wymagana.
- **Błąd:** stary grader wymagał naprawy (`unsigned char`/`uint8_t`), słowa „zakres” i dokładnej frazy „od implementacji” albo −56: poprawne warianty dostały 0,75 i 0,5, a poprawna odpowiedź Qwen 0,75; „char ma 16 bitów” dostało 0,5, a lista słów kluczowych 0,75.
- **Zmiana i dowód:** znakowość liczona jako zależność od implementacji lub platformy; skutek jako −56, wartość ujemna albo przekroczenie zakresu; odwrócenie (−56 przy unsigned) zeruje skutek, a „char zawsze jest unsigned” lub „błąd kompilatora” zerują obie części. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 590. `js-flatten` — sprawdzony

- **Kontrakt:** `export function flatten(arr, depth)` z domyślną głębokością 1, spłaszczająca tylko tablice do podanego poziomu (także 0 i `Infinity`), bez rozbijania napisów i obiektów tablicopodobnych i bez gubienia pustych tablic, `null` i `undefined`. Wartość niepodzielna 0/1.
- **Błąd:** pięć asercji wykonawczych sprawdzało tylko liczby: implementacja rozbijająca napisy i obiekty z `length`, implementacja gubiąca `null` i puste tablice oraz implementacja spłaszczająca tablicę wejściową w miejscu dostały 1.
- **Zmiana i dowód:** dochodzą asercje dla napisów i obiektu tablicopodobnego, pustych tablic, `null` i `undefined` oraz niezmienionej tablicy wejściowej; dochodzi odrzucenie odwołanej odpowiedzi i powtórzonego polecenia. Przeszło 10 prób karty w WSL (wykonane, nie pominięte) i regresje z 7 plików (`test_0810`, `test_1262`, `test_1263`, `test_1300`, `test_1301`, `test_1342`, `test_1526`). Qwen: 1 → 1.

### 591. `docker-v-arg-a-env` — sprawdzony

- **Kontrakt:** `ARG` istnieje tylko podczas budowania obrazu, a `ENV` zostaje w obrazie i jest widoczne w kontenerze; przeniesienie to przypisanie `ENV NAZWA=$NAZWA` po `ARG NAZWA`. Po ½.
- **Błąd:** stary grader wymagał fraz „istnieje tylko”/„tylko w czasie”, „przenieść” i „środowiska uruchomionego”: poprawne warianty dostały 0,25, poprawna odpowiedź Qwen 0,5, a lista tych fraz 1.
- **Zmiana i dowód:** różnica liczona jako stwierdzenie, że `ARG` działa w czasie budowania; przeniesienie jako przypisanie `ENV` z wartości `ARG` (w kodzie lub opisem); „działają tak samo”, `--build-arg` przy `docker run` i drugi `ARG` nie dają punktów. Przeszło 10 prób karty i regresja `test_0773`. Qwen: 0,5 → 1.

### 592. `azure-u-managed-identity` — sprawdzony

- **Kontrakt:** włączenie tożsamości zarządzanej, przez którą aplikacja dostaje token od platformy zamiast hasła (hasło usuwa się z konfiguracji); uprawnienia nadaje się przypisaniem roli RBAC tej tożsamości na docelowym zasobie. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; odpowiedź „tożsamość automatycznie dostaje rolę Owner, nie trzeba nic przypisywać, hasło zostaw” dostała 0,75, a „przenieś hasło do Key Vault — to jest tożsamość zarządzana” 0,5.
- **Zmiana i dowód:** zamiana wymaga tożsamości zarządzanej i tokenu albo usunięcia hasła, a pozostawienie hasła ją zeruje; uprawnienia wymagają przypisania roli, a automatyczny Owner i „uprawnienia się nie zmieniają” je zerują. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 1 → 1.

### 593. `ts-h-wyczerpujaca-unia` — sprawdzony

- **Kontrakt:** w gałęzi `default` (albo w ostatnim `else` łańcucha warunków) wartość trafia do typu `never` — przypisanie `const x: never = s` albo `assertNever(x: never)` — więc po dodaniu czwartego wariantu kompilator zgłasza błąd. Równoważna technika to jawny typ zwracany przy `strictNullChecks`/`noImplicitReturns`. Po ½: technika i błąd przy nowym wariancie.
- **Błąd:** stary grader wymagał słowa `switch` albo łańcucha `if`: poprawny wariant z `assertNever` w `default` dostał 0,75; `assertNever(x: any)`, który nie daje błędu kompilacji, dostał 0,75, a lista słów kluczowych 1; „kompilator sam zgłasza błąd” z `throw` w `default` dostało 0,5.
- **Zmiana i dowód:** technika wymaga `never` w kodzie albo przypisania „do typu never”; parametr `any`/`unknown` i twierdzenie, że kompilator sam wykrywa brak przypadku, zerują odpowiedź. Przeszło 11 prób karty i regresje z 6 plików (`test_1936`–`test_1940`, `test_2248`). Qwen: 1 → 1.

### 594. `cs-v-async-w-petli` — sprawdzony

- **Kontrakt:** polecenie nie wskazuje języka: uruchomić wszystkie pobrania i czekać na nie razem (`Task.WhenAll`, `Parallel.ForEachAsync`, `asyncio.gather`, `Promise.all`); ograniczenia to co najmniej dwa z: limit współbieżności lub zapytań, zasoby (połączenia, pamięć), obsługa wielu błędów, anulowanie i limit czasu, kolejność wyników, bezpieczeństwo współdzielonego stanu. Po ½.
- **Błąd:** stary grader wymagał pięciu grup haseł, w tym `DbContext` i anulowania, o których polecenie nie mówi: poprawne warianty dostały 0,6 i 0,4, poprawna odpowiedź Qwen 0,8, a lista słów kluczowych 1.
- **Zmiana i dowód:** technika wymaga wywołania lub opisu startu wszystkich zadań przed oczekiwaniem; blokujące `.Result`/`.Wait()` w pętli i `Parallel.ForEach` z lambdą `async` jej nie dają; „nie ma ograniczeń” zeruje drugą część. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 595. `k8s-deployment-yaml` — sprawdzony

- **Kontrakt:** manifest `apps/v1` Deployment z 3 replikami, obrazem `app:1.2`, limitami CPU i pamięci oraz sondami gotowości i żywotności `httpGet` na `/health`; opis: nieudana gotowość odcina ruch, nieudana żywotność restartuje kontener. Wartość niepodzielna 0/1.
- **Błąd:** walidator manifestu był poprawny (2 repliki dostają 0), ale opis „readiness: Kubernetes restartuje kontener i odcina ruch” dostał 1, odpowiedź odwołana na końcu 1, a poprawny opis „kubelet zabija kontener i uruchamia go ponownie” 0.
- **Zmiana i dowód:** walidator manifestu bez zmian; opis gotowości nie może przypisywać jej restartu, a opis żywotności odcięcia ruchu; `deployment_review` uznaje „uruchamia go ponownie”; dochodzi odrzucenie odwołanej odpowiedzi i powtórzonego polecenia. Przeszło 10 prób karty i regresje z 6 plików (`test_0248`–`test_0253`). Qwen: 1 → 1.

### 596. `aws-vpc-route` — sprawdzony

- **Kontrakt:** mechanizm to VPC endpoint dla S3 — typu Gateway (konfigurowany w VPC → Endpoints i przypinany do tablic routingu prywatnych podsieci) albo Interface/PrivateLink (podsieci i grupa bezpieczeństwa). Po ½: mechanizm i miejsce konfiguracji.
- **Błąd:** lista słów kluczowych dostała 1; Internet Gateway w tablicy routingu i VPC Peering dostały po 0,67, a poprawny wariant z endpointem typu Interface 0,67.
- **Zmiana i dowód:** mechanizm liczony jako nazwany endpoint VPC; miejsce wymaga opisu konfiguracji (tablice routingu, konsola VPC, podsieci) i liczy się tylko razem z mechanizmem; Internet Gateway, NAT, peering, Transit Gateway i Direct Connect zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 597. `java-v-equals-hashcode` — sprawdzony

- **Kontrakt:** zmienione pole bierze udział w `hashCode`, więc obiekt leży w kubełku starego hasha, a `contains` szuka w innym; złamany kontrakt to spójność `hashCode` z `equals` (równe obiekty — równy hash, hash stabilny, gdy obiekt jest w kolekcji; klucze niemutowalne). Po ½.
- **Błąd:** stary grader wymagał dosłownej frazy „musi być spójny”: poprawne warianty dostały 0,5 i 0,75, poprawna odpowiedź Qwen 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** przyczyna wymaga zmiany hasha po mutacji i skutku (inny kubełek, nieodnaleziony obiekt); kontrakt wymaga zdania o kontrakcie lub równych obiektach razem ze stabilnością hasha albo niemutowalnością; porównanie przez `==`, Comparable, Serializable i „brak equals” jako przyczyna zerują odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

### 598. `edge-falsy-zero` — sprawdzony

- **Kontrakt:** wyjaśnienie, że `||` traktuje 0 jak wartość fałszywą i zwraca 10, oraz kod `getCount` z `??`, który zachowuje 0 i inne zdefiniowane wartości, a dla braku zwraca 0. Po ½.
- **Błąd:** test wykonawczy był poprawny (`?? 10` dostaje 0), ale wyjaśnienie liczono listą fraz: poprawna odpowiedź Qwen („traktuje 0 jako wartość fałszywą”) dostała 0,67, a sam kod bez wyjaśnienia też 0,67; poprawne wyjaśnienie przy kodzie z `|| 0` dostało 0.
- **Zmiana i dowód:** test `getCount` w Node bez zmian i daje połowę za kod; wyjaśnienie liczone jako 0 fałszywe w `||` albo `0 || 10` → 10; „`||` jest w porządku” i `0 || 10` → 0 zerują wyjaśnienie. Przeszło 9 prób karty w WSL (wykonane, nie pominięte) i regresje z 8 plików (`test_1030`, `test_1031`, `test_1300`, `test_1301`, `test_1334`, `test_1335`, `test_1366`, `test_1367`). Qwen: 0,67 → 1.

### 599. `terraform-h-zaleznosc-cykliczna` — sprawdzony

- **Kontrakt:** cykl powstaje, gdy zasoby odwołują się do siebie nawzajem (atrybut A potrzebny do B i odwrotnie), więc graf nie ma kolejności; przerwanie to rozdzielenie powiązania na osobny zasób (np. `aws_security_group_rule`) albo usunięcie jednej referencji na rzecz zmiennej, `data` lub `locals`. Po ½.
- **Błąd:** stary grader wymagał słowa „rozdziel”/„pośredni” i `depends_on`/`data`: poprawne warianty dostały 0,5 i 0,75, a lista słów kluczowych 1; „błąd dostawcy, dodaj `depends_on` w obu zasobach” dostało 0,5.
- **Zmiana i dowód:** przyczyna wymaga wzajemnego odwołania; naprawa wymaga wydzielenia lub usunięcia jednej referencji; `depends_on` jako lekarstwo, `-parallelism` i „błąd dostawcy” nie dają punktów. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 600. `gcp-u-koszt-pamieci-podrecznej` — sprawdzony

- **Kontrakt:** co najmniej dwa źródła kosztu (pojemność i repliki instancji liczone na szczyt, ruch sieciowy między strefami, niska trafność, przy której płaci się za cache i bazę, utrzymanie) oraz ocena przez porównanie kosztu unikniętych odczytów z bazy z kosztem warstwy i transferu. Po ½.
- **Błąd:** stary grader wymagał pięciu grup haseł, w tym TTL, o którym polecenie nie mówi: poprawne warianty dostały 0,8 i 0,4, a lista słów kluczowych 1.
- **Zmiana i dowód:** źródła liczone jako różne kategorie; ocena wymaga zdania porównującego koszt z unikniętymi odczytami lub stanem sprzed wdrożenia; „cache zawsze się opłaca” i „nic nie zmienia w rachunku” zerują odpowiedź. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 601. `c-v-scanf-i-niezainicjalizowana-zmienna` — sprawdzony

- **Kontrakt:** przy tekście `scanf` zwraca 0 i nie zapisuje `n`, a odczyt niezainicjalizowanej zmiennej to niezdefiniowane zachowanie (stąd różne liczby i 0 przy `-O2`); poprawna naprawa to sprawdzenie, że `scanf` zwrócił 1, i nieużywanie `n` po porażce (albo `fgets` + `strtol`). Po ½.
- **Błąd:** stary grader wymagał pięciu grup haseł: poprawne warianty dostały 0,8 i 0,4, a lista słów kluczowych 1; „zainicjalizuj `int n = 0` — to wystarczy” dostało 0,4.
- **Zmiana i dowód:** przyczyna wymaga niezapisania `n` (lub wyniku 0) i niezainicjalizowanej wartości; naprawa wymaga sprawdzenia wyniku; kod ASCII, „-O2 zeruje zmienne” i sama inicjalizacja jako pełna naprawa nie dają punktów. Przeszło 11 prób karty i regresje z 3 plików (`test_1728`, `test_1729`, `test_2248`). Qwen: 1 → 1.

### 602. `cs-v-record-vs-klasa` — sprawdzony

- **Kontrakt:** polecenie nie wskazuje języka: `record` generuje `Equals`/`GetHashCode` z pól, ale pola referencyjne (tablice, listy) porównuje przez referencję, więc te same dane w różnych tablicach dają różne hashe i osobne wpisy. Po ½.
- **Błąd:** stary grader wymagał słowa „wartościowa”/„strukturalna”: poprawne warianty dostały po 0,67, poprawna odpowiedź Qwen (w Javie) 0,67, a lista słów kluczowych 1.
- **Zmiana i dowód:** pierwsza część wymaga równości liczonej z pól, druga — porównania pól tablicowych lub kolekcji przez referencję; „record porównuje się jak klasa” i „pełna (głęboka) równość wszystkich pól” zerują odpowiedź. Przeszło 10 prób karty i regresje z 4 plików (`test_2134`–`test_2137`). Qwen: 0,67 → 1.

### 603. `docker-h-warstwy-cache` — sprawdzony

- **Kontrakt:** polecenie nie wskazuje języka: każda instrukcja to warstwa w cache, a zmiana kopiowanych plików w `COPY . .` unieważnia tę warstwę i wszystkie następne, więc instalacja pakietów rusza od nowa; naprawa to skopiowanie najpierw samych plików zależności (`requirements.txt`, `package.json`, `*.csproj` …), instalacja, a dopiero potem `COPY . .`. Po ½.
- **Błąd:** stary grader wymagał `requirements.txt`: poprawne warianty dla Node i .NET dostały 0,5 i 0,25, a lista słów kluczowych 1; „każda warstwa jest niezależna, przenieś `COPY . .` na początek” dostało 0,5.
- **Zmiana i dowód:** mechanizm wymaga warstwy, unieważnienia i warstw następnych; kolejność liczona z kodu Dockerfile (`COPY` pliku zależności → `RUN` → `COPY . .`) albo z opisu; „Docker nie cache'uje instalacji”, „kolejność nie ma znaczenia”, `--no-cache` i `COPY . .` na początku nie dają punktów. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 604. `azure-v-kolejka-duplikaty` — sprawdzony

- **Kontrakt:** kolejka gwarantuje dostawę co najmniej raz: gdy konsument wykona operację, ale nie potwierdzi lub nie usunie komunikatu (awaria, limit widoczności), komunikat wraca; bezpieczne przetwarzanie to idempotencja (identyfikator komunikatu zapisywany z efektem, warunkowy zapis, unikalny klucz). Po ½.
- **Błąd:** stary grader wymagał słowa „ponownie”/„restart”: poprawny wariant dostał 0,75, poprawna odpowiedź Qwen 0,5, a lista słów kluczowych 1; „włącz tryb dokładnie raz w kolejce” dostało 0,25.
- **Zmiana i dowód:** pierwsza część wymaga zdania o gwarancji co najmniej raz albo opisu powrotu komunikatu po pracy bez potwierdzenia; druga — idempotentnego przetwarzania lub deduplikacji z kluczem; usuwanie komunikatu przed operacją nie jest naprawą, a „wystarczy dokładnie raz” zeruje odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,5 → 1.

### 605. `ts-h-type-guard` — sprawdzony

- **Kontrakt:** a) zawężanie typu (narrowing); b) `length` nie istnieje na `number`, więc `x.length` przy `string | number` jest błędem kompilacji, a nie strażnikiem; c) `x is T` to predykat typu — gdy funkcja zwróci `true`, kompilator traktuje argument jako `T` w miejscu wywołania. Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; sama część a) dostała 0,5, sama część c) 0,25, a poprawna odpowiedź Qwen („`length` nie jest właściwością typu `number`”) 0,5.
- **Zmiana i dowód:** części liczone osobno po etykietach a–c; b) wymaga braku `length` na `number` lub błędu kompilacji; c) wymaga skutku predykatu po stronie wywołującego, a „konwertuje w czasie wykonania” go zeruje; rzutowanie i inferencja nie są nazwą zjawiska. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,5 → 1.

### 606. `js-protypy` — sprawdzony

- **Kontrakt:** dwa problemy: metoda dodana do `Array.prototype` jest wyliczalna i pojawia się w `for...in` po każdej tablicy; może kolidować z natywną metodą obecną lub przyszłą (albo z inną biblioteką). Po ½; ponad 3 zdania ograniczają wynik do ½.
- **Błąd:** rubryka grup porównywała całe zdania wzorca: poprawne warianty i poprawna odpowiedź Qwen dostały 0, a sklejone dwa zdania wzorca 0,67.
- **Zmiana i dowód:** `for...in` liczony jako zdanie o pojawieniu się metody w pętli, kolizja jako nadpisanie lub konflikt nazw; „to bezpieczne” i „nie ma problemów z kolizjami” nie dają punktów. Przeszło 11 prób karty i regresje modułu grup (`test_0055`, `test_0757`). Qwen: 0 → 1.

### 607. `k8s-v-probe-a-ruchu` — sprawdzony

- **Kontrakt:** o ruchu decyduje gotowość (readiness, warunek Ready), a nie żywotność: niegotowy pod nie trafia do endpointów usługi; sprawdzenie to `kubectl describe pod`, `kubectl get endpoints`/`endpointslices` oraz zgodność selektora, etykiet i portu. Po ½.
- **Błąd:** stary grader wymagał słowa „liveness”: poprawny wariant bez niego dostał 0,75, lista słów kluczowych 1, a „o ruchu decyduje liveness, zrestartuj CoreDNS” 0,25.
- **Zmiana i dowód:** pierwsza część wymaga związku gotowości z endpointami lub ruchem; druga — polecenia `kubectl` albo konkretnego sprawdzenia; twierdzenie, że ruchem steruje żywotność albo że stan poda nie ma znaczenia, zeruje odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 1 → 1.

### 608. `aws-lambda-memory` — sprawdzony

- **Kontrakt:** decyzja „Tak” oraz koszty względne przypisane do wariantów: 512 MB → 0,5 GB × 2,5 s = 1,25 GB-s, 1024 MB → 1 GB × 1,1 s = 1,1 GB-s. Po ⅓.
- **Błąd:** stary grader szukał liczb 1,25 i 1,1 w dowolnym miejscu: zamienione koszty (512 MB: 1,1; 1024 MB: 1,25) dostały 1, czas „1,1 s” z polecenia zaliczał koszt drugiego wariantu (odpowiedź bez wyliczenia dla 1024 MB dostała 1), a błędny wynik 1,4 GB-s przy 1024 MB też 1.
- **Zmiana i dowód:** wynik GB-s liczy się tylko, gdy najbliższy wcześniejszy znacznik wariantu (512/0,5 GB albo 1024/1 GB) jest właściwy, a liczba stoi po `=`/`:` albo przed jednostką GB-s; decyzja wymaga „Tak” na początku i nie może być odwołana. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 609. `java-h-string-w-petli` — sprawdzony

- **Kontrakt:** polecenie nie wskazuje języka: napis jest niezmienny, więc każde `s += "x"` tworzy nowy obiekt i kopiuje dotychczasową treść (łącznie O(n²)); zmiana to budowanie w buforze (`StringBuilder.append`, lista + `join`, `StringIO`). Po ½.
- **Błąd:** stary grader wymagał `StringBuilder`/`StringBuffer`: poprawny wariant z `join` dostał 0,75, poprawna odpowiedź Qwen (Python) 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** mechanizm wymaga tworzenia nowego napisu lub kopiowania razem z niezmiennością albo kosztem kwadratowym; zmiana wymaga zalecenia bufora lub wywołania `append`/`join` w kodzie; garbage collector jako przyczyna, `System.gc()`, `concat` i „konkatenacja jest liniowa” nie dają punktów. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

### 610. `csharp-h-inicjalizator-a-konstruktor` — sprawdzony

- **Kontrakt:** `new K().X` zwraca 10; najpierw wykonuje się inicjalizator właściwości (5), potem ciało konstruktora nadpisuje wartość na 10. Po ½.
- **Błąd:** stary grader wymagał fraz „zwróci 10” i „tylko w konstruktorze” (o której polecenie nie pyta): poprawne warianty dostały 0,5 i 0,25, poprawna odpowiedź Qwen 0,5, a lista fraz 1.
- **Zmiana i dowód:** wartość wymaga zadeklarowanego 10 bez deklaracji 5; kolejność wymaga inicjalizatora przed konstruktorem i konstruktora potem; odwrócona kolejność nie daje punktów, a „to się nie skompiluje” zeruje odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,5 → 1.

### 611. `tf-plan-review` — sprawdzony

- **Kontrakt:** wymiana instancji (`-/+`, `must be replaced` przez `storage_type`) oznacza przestój i ryzyko utraty danych (aktualizacja wersji głównej też przerywa dostęp); przed zastosowaniem snapshot lub backup oraz okno serwisowe (albo blue/green, test na kopii). Po ⅓ z zaokrągleniem do 0,01 jak w dotychczasowej rubryce; ponad 3 zdania ograniczają wynik do ½.
- **Błąd:** rubryka grup sprawdzała tylko obecność słów: „żadna zmiana nie wymaga downtime, snapshot i okno są niepotrzebne” dostało 1, „wymiana instancji dzieje się bez przerwy” 1, lista słów kluczowych 1, a odpowiedź z sześciu zdań 1; poprawny wariant z blue/green zamiast okna dostał 0,67.
- **Zmiana i dowód:** przestój musi być powiązany z wymianą instancji w jednym zdaniu; kopia musi być zrobiona przed zmianą; zaprzeczenie przestoju przy wymianie albo zbędności zabezpieczeń zeruje odpowiedź. Przeszło 11 prób karty i regresje z 4 plików (`test_1616`, `test_1618`, `test_1620`, `test_1622`) oraz modułu grup (`test_0055`, `test_0757`). Qwen: 1 → 1.

### 612. `gcp-u-koszt-bez-etykiet` — sprawdzony

- **Kontrakt:** plan z trzech elementów, które zarazem tłumaczą, czemu same etykiety nie wystarczą: wymuszanie etykiet (polityka odrzucająca zasoby bez nich, walidacja w IaC), klucz podziału kosztów wspólnych i nieoznaczonych oraz właściciele z cyklicznym przeglądem (FinOps). Po ⅓.
- **Błąd:** stary grader wymagał pięciu grup haseł: poprawny wariant dostał 0,8, lista słów kluczowych 1, a „podziel rachunek równo, etykiety i polityki są niepotrzebne” 0,4.
- **Zmiana i dowód:** wymuszanie wymaga czasownika lub mechanizmu blokady; koszty wspólne wymagają metody podziału; proces wymaga cyklicznego przeglądu, FinOps albo wyznaczenia właściciela; „wystarczy dodać etykiety” i równy podział zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 613. `c-u-cstring-a-rozmiar` — sprawdzony

- **Kontrakt:** parametr tablicowy jest dostosowywany do wskaźnika (`int t[]` ≡ `int *t`), więc `sizeof` w funkcji daje rozmiar wskaźnika; dwa różne poprawne rozwiązania: jawny rozmiar jako parametr, struktura z rozmiarem, wskaźnik lub referencja do tablicy `(*t)[N]`, znacznik końca (dla napisów `strlen`), kontener znający rozmiar (`std::array`, `std::span`). Po ½.
- **Błąd:** stary grader wymagał fraz „int *t”/„w formie wskaźnik” i „przekazać rozmiar”: poprawne warianty dostały 0,5 i 0,25, poprawna odpowiedź Qwen (decay + rozmiar osobno + `std::span`/szablon) 0,25, a lista słów kluczowych 1.
- **Zmiana i dowód:** mechanizm wymaga zaniku do wskaźnika i rozmiaru wskaźnika w `sizeof`; rozwiązania liczone jako dwie różne kategorie; `sizeof(t)/sizeof(t[0])` w funkcji i `strlen` dla tablicy `int` nie są rozwiązaniami, a „sizeof zwraca liczbę elementów” i „tablica jest kopiowana” zerują mechanizm. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,25 → 1.

### 614. `js-u-microtask-a-makrotask` — sprawdzony

- **Kontrakt:** callback obietnicy trafia do kolejki mikrozadań, `setTimeout` do kolejki zadań (makrozadań), a pętla zdarzeń opróżnia wszystkie mikrozadania przed następnym makrozadaniem; przykład psucia logiki: wartość ustawiana w `setTimeout` czytana w `then` albo zagłodzenie timerów i renderowania przez łańcuch mikrozadań. Po ½.
- **Błąd:** lista słów kluczowych dostała 1; poprawne wyjaśnienie bez żadnego przykładu też 1, a poprawny wariant z angielskimi nazwami kolejek 0,5.
- **Zmiana i dowód:** kolejność wymaga obu kolejek i opróżniania mikrozadań przed makrozadaniem; przykład wymaga scenariusza z `setTimeout` i `then`/`await` oraz skutku albo opisu zagłodzenia; „setTimeout 0 wykonuje się synchronicznie”, „obietnice są synchroniczne” i „nie ma takiego przypadku” zerują odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 1 → 1.

### 615. `docker-pulapka-latest-tag` — sprawdzony

- **Kontrakt:** `latest` to ruchomy tag, więc za pół roku `docker build` pobierze inny obraz i build nie będzie powtarzalny; naprawa to przypięcie konkretnej wersji oraz digestu `@sha256:…`, który zawsze wskazuje te same bajty. Po ⅓.
- **Błąd:** stary grader wymagał fraz „inny obraz”/„zależy od dnia” oraz „konkretną wersję”/„przypnij”: poprawne warianty i poprawna odpowiedź Qwen dostały po 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** przesunięcie liczone jako ruchomy tag lub inny obraz; wersja wymaga zalecenia przypięcia albo tagu z numerem; digest wymaga niezmienności; „latest zawsze oznacza tę samą wersję”, „build da identyczny obraz” i „digest zmienia się przy każdym buildzie” nie dają punktów. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 616. `azure-v-ponowienia-burza` — sprawdzony

- **Kontrakt:** burza ponowień: klienci dostają błąd jednocześnie i ponawiają naraz (często na kilku warstwach), więc ruch po awarii przekracza normalny; klient: wykładniczy backoff z jitterem albo limitem prób; brama: rate limiting z 429/`Retry-After`, odrzucanie nadmiaru, kolejka buforująca szczyt albo bezpiecznik na bramie. Po ⅓.
- **Błąd:** stary grader wymagał pięciu grup haseł: poprawny wariant dostał 0,6, lista słów kluczowych 1, a sam poprawny mechanizm 0,2.
- **Zmiana i dowód:** mechanizm wymaga zdania o wielu klientach ponawiających jednocześnie; klient wymaga backoffu z jitterem lub limitem; brama wymaga ograniczania albo buforowania ruchu; zalecenie częstszych ponowień, „brama przepuszcza wszystko” i przyczyny niezwiązane z ponowieniami zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 617. `ts-v-any-unknown` — sprawdzony

- **Kontrakt:** a) `unknown` nie pozwala na operacje bez sprawdzenia typu; b) wymaga zawężenia (`typeof`, `instanceof`, `in`, predykat, asercja); c) operacje na `any` dają `any`, a `any` jest przypisywalne do wszystkiego, więc brak typów się rozlewa; d) granica z nieotypowanym JS, migracja, biblioteki bez typów, tymczasowo. Po ¼.
- **Błąd:** stary grader wymagał haseł „nie pozwala”/„wymaga zawężenia” i „propaguj”/„zaraża”: poprawne warianty dostały po 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** każda część wymaga zdania o swoim mechanizmie; „synonim any”, „rzutowanie na any”, „nie zaraża” i „nigdy nie jest uzasadnione” zerują swoje części. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 618. `cs-u-task-run-synchronizacja` — sprawdzony

- **Kontrakt:** `Task.Run` nie czyni kodu asynchronicznym, tylko przenosi blokującą pracę na wątek z puli; pod obciążeniem wątki puli są zajęte i pula się wyczerpuje; naprawa to prawdziwie asynchroniczne API z `await` (Task.Run tylko dla pracy CPU). Po ½.
- **Błąd:** stary grader wymagał fraz „przenosi pracę”/„nie czyni” i „puli wątków”: poprawne warianty dostały po 0,5, poprawna odpowiedź Qwen 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** diagnoza wymaga przeniesienia na wątek puli (albo „fake async”) i wyczerpania lub blokowania; naprawa wymaga przejścia na asynchroniczne API; zalecenie `.Result` i „Task.Run jest w porządku, wystarczy ConfigureAwait” zerują odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,75 → 1.

### 619. `kubernetes-h-liveness-a-startup` — sprawdzony

- **Kontrakt:** sonda żywotności zaczyna sprawdzać przed końcem 90-sekundowego startu, więc kubelet zabija i restartuje kontener w pętli; naprawia to `startupProbe`, która wstrzymuje liveness do udanego startu. Po ½.
- **Błąd:** stary grader wymagał słowa „readiness” i progów sondy, o które polecenie nie pyta: poprawne warianty dostały 0,75 i 0,5, lista słów kluczowych 1, a „readiness restartuje pod, dodaj drugą readinessProbe” 0,25.
- **Zmiana i dowód:** przyczyna wymaga związku liveness z restartem lub zabiciem; sonda wymaga `startupProbe` (nie samego słowa „startup”); przypisanie restartu sondzie gotowości zeruje odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 1 → 1.

### 620. `aws-v-lambda-zimny-start` — sprawdzony

- **Kontrakt:** zimny start: przy skalowaniu lub po bezczynności powstaje nowe środowisko, które inicjalizuje runtime, importy i klientów (w VPC także ENI), a testy trafiają w ciepłe instancje; co najmniej dwa różne sposoby ograniczenia: provisioned concurrency/SnapStart, inicjalizacja poza handlerem lub mniejsza paczka, więcej pamięci, unikanie VPC, cykliczne rozgrzewanie. Po ½.
- **Błąd:** stary grader wymagał pięciu grup haseł, w tym VPC i pamięci: poprawne warianty dostały 0,8 i 0,6, a lista słów kluczowych 1.
- **Zmiana i dowód:** przyczyna wymaga zimnego startu i inicjalizacji nowego środowiska; ograniczenie wymaga dwóch kategorii; zwiększanie timeoutu, zmiana regionu i obwinianie API Gateway zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 621. `java-v-usuwanie-w-petli` — sprawdzony

- **Kontrakt:** iterator jest fail-fast: porównuje licznik modyfikacji listy (`modCount`) z zapamiętaną wartością i rzuca wyjątek po zmianie poza nim; dwa różne poprawne sposoby: `iterator.remove()`, `removeIf`, iteracja po kopii lub nowa lista, zebranie i `removeAll`, indeks od końca, `CopyOnWriteArrayList`. Po ½.
- **Błąd:** stary grader wymagał `removeIf`/kopii: poprawny wariant (zebranie + `removeAll`, indeks od końca) dostał 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** mechanizm wymaga licznika modyfikacji (lub fail-fast) i iteratora; sposoby liczone jako dwie kategorie; `synchronized` nie jest sposobem, a przyczyna przypisana wątkom lub JVM i łapanie wyjątku zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 622. `basic-js-typy` — sprawdzony

- **Kontrakt:** pięć powiązań `typeof`: `42` → `number`, `'abc'` → `string`, `true` → `boolean`, `undefined` → `undefined`, `null` → `object`. Po ⅕ za każde.
- **Błąd:** stary grader szukał pięciu słów w dowolnym miejscu: lista słów bez literałów dostała 1, zamienione typy (`42: string`, `'abc': number`, `null: undefined`) 1, a „`null: null` (to nie jest object)” też 1.
- **Zmiana i dowód:** każdy literał liczy się tylko z zadeklarowanym przy nim typem, a sprzeczne deklaracje tego samego literału go zerują. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 623. `terraform-v-import-drift` — sprawdzony

- **Kontrakt:** a) `terraform import <adres> <id>` (albo blok `import`); b) import wpisuje zasób tylko do stanu, więc `apply` przy różnicy zmieni lub odtworzy zasób zgodnie z kodem; c) drift to rozjazd rzeczywistości ze stanem lub kodem po zmianach poza Terraformem, wykrywany przez `terraform plan` (`-refresh-only`, `-detailed-exitcode`). Po ⅓.
- **Błąd:** lista słów kluczowych dostała 1; „`terraform init`, apply nic nie zmieni, drift wykrywa `terraform fmt`” dostało 0,6, a odpowiedź bez komendy importu (tylko b i c) 0,8.
- **Zmiana i dowód:** b) wymaga dostosowania zasobu do kodu, a odwrotny kierunek i „nic się nie stanie” go zerują; c) wymaga definicji i wykrycia przez `plan`. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 624. `gcp-v-replika-stare-dane` — sprawdzony

- **Kontrakt:** odczyt trafia do repliki, która przez asynchroniczną replikację jeszcze nie ma zapisu (lag, spójność ostateczna); odczyt własnych zapisów: czytanie z instancji głównej po zapisie, token lub numer wersji, na który replika musi zaczekać, albo spójność sesyjna lub silna. Po ½.
- **Błąd:** stary grader wymagał słowa „poziom”/„silniejsza”: poprawne warianty i poprawna odpowiedź Qwen dostały po 0,8, a lista słów kluczowych 1; „zapis się nie udał, wyłącz replikację” dostało 0,4.
- **Zmiana i dowód:** mechanizm wymaga repliki i opóźnienia; odczyt własnych zapisów wymaga kierowania do instancji głównej, tokenu wersji albo trybu spójności; `sleep` po zapisie nie jest rozwiązaniem, a cache przeglądarki i nieudany zapis jako przyczyna zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 625. `c-v-modulo-dla-ujemnych` — sprawdzony

- **Kontrakt:** sprawdzenie na liczbach: w C `%` obcina ku zeru i reszta ma znak dzielnej (np. `-7 % 4 = -3`, `-1 % 10 = -1`), więc teza studenta jest fałszywa; poprawka: `if (r < 0) r += rozmiar`, rzutowanie na typ bez znaku, maska przy potędze dwójki, `((h % n) + n) % n`, `floorMod` albo `abs` z reszty. Po ½.
- **Błąd:** stary grader wymagał dokładnie „-3” i fraz o znaku dzielnej: poprawny kontrprzykład `-1 % 10 == -1` z rzutowaniem na `unsigned` dostał 0,2, poprawna odpowiedź Qwen (`-7 % 5 = -2`) 0,2, a lista słów kluczowych 1.
- **Zmiana i dowód:** każde wyrażenie `-a % b = wynik` w odpowiedzi jest przeliczane według semantyki C i wszystkie muszą być poprawne; poprawka rozpoznawana w kodzie lub opisie warunkowego dodania rozmiaru; potwierdzenie tezy studenta zeruje odpowiedź. Przeszło 11 prób karty i regresje z 2 plików (`test_1732`, `test_1735`). Qwen: 0,2 → 1.

### 626. `cs-review` — sprawdzony

- **Kontrakt:** trzy różne problemy z poprawką w tym samym punkcie: filtr po `ToList()` (przenieść `Where` do zapytania), ręcznie tworzony i niezwalniany `DbContext` (`using` lub DI), śledzenie encji (`AsNoTracking`); równie poprawne są synchroniczne I/O (`ToListAsync`) i brak projekcji. Po ⅓ za parę.
- **Błąd:** pary liczono w całej odpowiedzi: lista słów kluczowych dostała 0,67, a poprawne odpowiedzi z asynchronicznością zamiast trackingu (w tym Qwen) też 0,67; poprawny wariant z „przenieś `Where` przed `ToList()`” dostał 0,67, bo fraza nie pasowała dosłownie.
- **Zmiana i dowód:** problem i poprawka muszą stać w tym samym punkcie listy; każdy punkt daje najwyżej jedną kategorię; rady odwrotne zerują swój punkt. Przeszło 11 prób karty i regresje z 5 plików (`test_2090`–`test_2093`, `test_2244`). Qwen: 0,67 → 1.

### 627. `dockerfile-multistage` — sprawdzony

- **Kontrakt:** Dockerfile z co najmniej dwoma etapami, `COPY --from` z wcześniejszego etapu, finalnym małym obrazem (slim, alpine, distroless) zgodnym ze środowiskiem polecenia `CMD`, nierootowym `USER` i `CMD`; wyjaśnienie: `--from` przenosi tylko artefakty bez narzędzi budowania, `USER` uruchamia proces bez uprawnień roota. Struktura ½, każde wyjaśnienie ¼.
- **Błąd:** stary grader wymagał haseł „niezmienny szablon”/„read-only”, o które polecenie nie pyta: poprawne warianty dostały po 0,25, a poprawny Dockerfile bez wyjaśnień 0; Dockerfile z finalnym obrazem `python:3.12-slim` uruchamiającym `node` (także odpowiedź Qwen) dostał 0,5 jak każda odpowiedź z wadą struktury.
- **Zmiana i dowód:** kontrola etapów, `--from`, `USER` i `CMD` jak dotąd, a do tego mały finalny obraz i zgodność `node`/`python` w `CMD` z obrazem; wyjaśnienia liczone poza blokiem kodu. Przeszło 11 prób karty i regresje z 3 plików (`test_1133`, `test_1165`, `test_1172`). Qwen: 0,5 → 0,5 (finalny obraz Pythona nie uruchomi `node`).

### 628. `azure-h-private-endpoint-a-dns` — sprawdzony

- **Kontrakt:** brakuje części DNS: prywatny punkt końcowy sam nie zmienia rozwiązywania nazwy, więc potrzebna jest prywatna strefa `privatelink.*` z rekordem A na adres punktu końcowego, połączona z siecią aplikacji (albo przekazywanie warunkowe z własnego DNS). Po ½: diagnoza DNS oraz strefa z powiązaniem.
- **Błąd:** stary grader wymagał fraz w rodzaju „nie ma wpisu”/„nie podłączono”: poprawne warianty dostały po 0,6, poprawna odpowiedź Qwen 0,6, a lista słów kluczowych 1.
- **Zmiana i dowód:** diagnoza wymaga DNS lub rozwiązywania nazw i braku albo nadal publicznego adresu; druga część wymaga strefy prywatnej razem z połączeniem z siecią, rekordem A lub przekazywaniem warunkowym; NSG lub firewall jako przyczyna i przywrócenie dostępu publicznego zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.
- **Poprawka (2026-12-24):** odpowiedzi z „podpiąć strefę” albo z celem „żeby nazwa wskazywała adres prywatny” dostawały 0 lub 0,5, choć były poprawne. Rubryka przyjmuje teraz te czasowniki, brak zapisany przeczeniem („nie podpięto”) i cel naprawy. Sama naprawa bez wskazania braku nadal daje 0,5. Dodano 6 prób.

### 629. `ts-u-wariancja-funkcji` — sprawdzony

- **Kontrakt:** przypisanie jest bezpieczne, bo parametry funkcji są kontrawariantne (funkcja dla każdego `Animal` obsłuży każdego `Dog`); zawodzi kierunek odwrotny, który TypeScript przepuszcza dla metod (bivariancja metod) albo przy wyłączonym `strictFunctionTypes` — wtedy funkcja oczekująca `Dog` dostaje `Cat`. Po ½.
- **Błąd:** stary grader wymagał fraz „typowo bezpieczne”, „dostanie kota” i `strictFunctionTypes`: poprawne warianty dostały 0,6 i 0,4, poprawna odpowiedź Qwen 0,6, a lista słów kluczowych 1; „bezpieczne zawsze, TS ściśle sprawdza wszystko” dostało 0,6.
- **Zmiana i dowód:** pierwsza część wymaga stwierdzenia bezpieczeństwa z uzasadnieniem kontrawariancją; druga wymaga bivariancji metod albo wyłączonej flagi; twierdzenie o bivariancji właściwości funkcyjnych bez wyłączonej flagi oraz „nic nie może zawieść” zerują drugą część, a „to niebezpieczne” całą odpowiedź. Przeszło 11 prób karty i regresje z 5 plików (`test_0773`, `test_1961`–`test_1964`). Qwen: 0,6 → 1.

### 630. `js-promise-all` — sprawdzony

- **Kontrakt:** `Promise.all` odrzuca się przy pierwszym odrzuceniu i nie daje pozostałych wyników; `Promise.allSettled` czeka na wszystkie i zwraca status każdej obietnicy. Po ½; ponad 3 zdania ograniczają wynik do ½.
- **Błąd:** rubryka grup porównywała całe zdania wzorca: poprawne warianty, poprawna odpowiedź Qwen i lista fraz dostały 0, a samo zdanie o `Promise.all` 0,33.
- **Zmiana i dowód:** `all` wymaga odrzucenia przy pierwszej lub jednej porażce (albo „fail-fast”); `allSettled` wymaga oczekiwania na wszystkie i statusu każdej; zamienione zachowanie i „nie ma różnicy” zerują odpowiedź. Przeszło 11 prób karty i regresje modułu grup (`test_0055`, `test_0757`). Qwen: 0 → 1.

### 631. `k8s-v-trwalosc-danych` — sprawdzony

- **Kontrakt:** system plików kontenera (i dysk węzła) jest ulotny, a pod po restarcie trafia na inny węzeł, więc lokalne pliki przepadają; dwa różne sposoby trwałości: wolumen trwały (PV/PVC, StatefulSet), magazyn obiektowy, baza danych, współdzielony system plików (NFS, RWX). Po ½.
- **Błąd:** stary grader wymagał haseł o współdzieleniu lub trybie dostępu: poprawne warianty dostały po 0,75, a lista słów kluczowych 1.
- **Zmiana i dowód:** przyczyna wymaga ulotności lub lokalności danych i przeniesienia na inny węzeł; sposoby liczone jako dwie kategorie; `restartPolicy`, brak uprawnień oraz `emptyDir`/`hostPath` jako trwałość zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 632. `aws-u-iam-rola-a-zaufanie` — sprawdzony

- **Kontrakt:** diagnozę zaczyna się od komunikatu odmowy, CloudTrail lub symulatora polityk (kto i która polityka odmówiła); warstwy do sprawdzenia, co najmniej trzy: polityka zaufania roli, warunki polityki tożsamości, polityka zasobu, KMS, granice uprawnień, SCP, jawne Deny, polityka sesji lub endpointu. Po ½.
- **Błąd:** stary grader wymagał dosłownych fraz („warstwy uprawnień”, „symulacji uprawnień”): poprawna odpowiedź Qwen (komplet warstw, CloudTrail, Policy Simulator) dostała 0,25, poprawne warianty 0,5 i 0,25, a lista fraz 1.
- **Zmiana i dowód:** punkt startowy wymaga konkretnego narzędzia lub komunikatu; warstwy liczone jako różne kategorie; dodanie `AdministratorAccess` i „IAM nie ma znaczenia” zerują odpowiedź. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,25 → 1.

### 633. `cs-h-struct-mutacja` — sprawdzony

- **Kontrakt:** a) `Point` to typ wartościowy, więc `list[0]` zwraca kopię i `p.X = 5` zmienia tylko ją; b) zapisać element z powrotem (`list[0] = p`, `list[0] = new Point(5, …)`) albo zmienić go w miejscu przez `CollectionsMarshal.AsSpan`; c) dla `class` `list[0]` zwraca referencję do tego samego obiektu, więc zmiana byłaby widoczna. Po ⅓.
- **Błąd:** stary grader wymagał hasła „niemutowalna”/„readonly”/„pułapka”: poprawne warianty dostały 0,75 i 0,5, a lista słów kluczowych 1; „kompilator ma błąd, oznacz X jako readonly” dostało 0,75; nieprawidłowe `ref var p = ref list[0]` (indeksator `List<T>` nie zwraca przez referencję) przechodziło razem z resztą odpowiedzi.
- **Zmiana i dowód:** a) wymaga zdania o zwracanej lub modyfikowanej kopii; b) wymaga zapisu przez indeks albo `AsSpan`, a `ref … = ref list[0]` i `readonly` ją zerują; c) wymaga tego samego obiektu lub widocznej zmiany. Przeszło 11 prób karty i regresje z 4 plików (`test_2118`–`test_2121`). Qwen: 0,75 → 0,67 (podał `ref var p = ref list[0]`, który się nie kompiluje).

### 634. `terraform-v-licznik-a-for-each` — sprawdzony

- **Kontrakt:** `count` wiąże zasoby z indeksem, więc usunięcie lub wstawienie elementu w środku listy przesuwa indeksy; zasoby pod istniejącymi adresami dostają atrybuty sąsiada (aktualizacja w miejscu albo wymiana, zależnie od atrybutu); reguła: `count` do warunkowego 0/1 lub identycznych kopii, `for_each` z mapą lub zbiorem dla elementów z kluczem. Po ⅓.
- **Błąd:** stary grader liczył siedem grup haseł: poprawne warianty dostały 0,71 i 0,86, lista słów kluczowych 1, a „count jest zawsze lepszy, for_each nie obsługuje list” 0,14.
- **Zmiana i dowód:** indeks wymaga przesunięcia przy zmianie listy; skutek wymaga zmiany atrybutów (samo „przebudowa sąsiadów” nie wystarcza, jak w dotychczasowym rozróżnieniu ForceNew); reguła wymaga obu stron wyboru; odpowiedź o `COUNT` z SQL i „count zawsze lepszy” zerują wynik. Przeszło 11 prób karty i regresje z 3 plików (`test_1648`–`test_1650`); w `test_1650` stary wzorzec tej karty ma teraz 2/3 zamiast 0,86, bo skala celowo zmieniła się z siedmiu grup na trzy części (nadal poniżej 1). Qwen: 0 → 0 (odpowiedź o `COUNT` w SQL).

### 635. `gcp-h-konto-uslugi-klucz` — sprawdzony

- **Kontrakt:** ręcznie pobrany klucz to statyczny sekret, który nie wygasa, dopóki ktoś go nie usunie, i łatwo go skopiować lub ujawnić (repozytorium, dysk); tożsamość maszyny nie ma pliku — platforma wydaje krótkotrwałe tokeny przez serwer metadanych i sama je odnawia. Po ½.
- **Błąd:** stary grader wymagał haseł o szerokim zakresie uprawnień i krótkotrwałości: poprawne warianty dostały po 0,75, poprawna odpowiedź Qwen 0,5, a lista słów kluczowych 1.
- **Zmiana i dowód:** ryzyko wymaga trwałości klucza i możliwości wycieku; różnica wymaga krótkotrwałego tokenu i wydawania go przez platformę bez pliku; „klucz jest bezpieczniejszy”, „tożsamość maszyny też wymaga pliku” i „ryzyko tylko kosztowe” zerują odpowiedź. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,5 → 1.

### 636. `js-v-null-a-undefined` — sprawdzony

- **Kontrakt:** `x == null` jest prawdą tylko dla `null` i `undefined` (w porównaniu luźnym równe sobie nawzajem i niczemu innemu); `"" == 0`, bo przy porównaniu napisu z liczbą napis przechodzi przez ToNumber, a pusty daje 0 (bez uniwersalnej konwersji obu stron na liczby). Po ½.
- **Błąd:** stary grader sprawdzał obecność słów `undefined`, `null`, „konwersja” i `===`: lista tych słów dostała 1, a poprawna odpowiedź bez słowa „konwersja” (ToNumber) też tylko 0,5 jak odpowiedź błędna.
- **Zmiana i dowód:** pierwsza część wymaga, by `== null` obejmowało dokładnie `null` i `undefined`; druga — konwersji napisu na liczbę; „== null obejmuje wszystkie wartości fałszywe”, „null == 0” i uniwersalna konwersja obu stron do liczb zerują swoje części. Przeszło 11 prób karty i regresje z 4 plików (`test_0773`, `test_1289`, `test_1300`, `test_1301`). Qwen: 1 → 1.

### 637. `docker-u-warstwy-a-rozmiar` — sprawdzony

- **Kontrakt:** obraz to suma warstw: plik usunięty w tej samej instrukcji nie trafia do warstwy, a usunięty w późniejszej tylko się zasłania; skoro czyszczenie było w tej samej instrukcji, o gigabajtach decydują co najmniej dwa inne źródła: obraz bazowy, pakiety, artefakty budowania, wcześniejsze warstwy (`COPY . .`), sprawdzane `docker history` i ograniczane buildem wieloetapowym. Po ½.
- **Błąd:** stary grader wymagał fraz „nie zmniejsza obrazu”/„zasłania” i „jednej instrukcji”: poprawne warianty dostały 0,75 i 0,5, poprawna odpowiedź Qwen 0,5, a lista słów kluczowych 1.
- **Zmiana i dowód:** warstwy wymagają sumy lub zawartości warstw i zachowania plików między warstwami; źródła liczone jako kategorie; „czyszczenie w tej samej instrukcji nie działa” i stały koszt instrukcji zerują odpowiedź. Przeszło 11 prób karty i regresje z 2 plików (`test_0773`, `test_1129`). Qwen: 0,5 → 1.

Kontynuacja: [karty 638–687](rozszerzenie-core-v1-638-687.md).
