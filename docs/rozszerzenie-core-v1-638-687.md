# Rozszerzenie `core-v1`: karty 638–687

Kontynuacja [kart 588–637](rozszerzenie-core-v1-588-637.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 637 kluczy z poprzednich partii pozostało 315 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `884468d`.

## Reguła doboru 6

[Reguła 5](rozszerzenie-core-v1-538-587.md#reguła-doboru-5) dawała już tylko 24 karty: Logika i Wykonanie nie miały kwalifikujących się kluczy, Liczbom zostało 6, a Językowi 7. Pozostałe klucze tekstowe należą do dziedzin spoza wcześniejszych poziomów. Użytkownik zatwierdził piąty poziom dziedzin (`DZIEDZINY_REGULY_6`), przypisanych grupom tematycznie:

- **Liczby:** narzedzia, msbuild, nuget (narzędzia budowania i operacji, obok chmury z poziomu 4).
- **Logika:** android, androidsdk, vbnet, cpp, windbg, kotlin (semantyka języków i diagnostyka, obok C, TypeScriptu i Javy).
- **Język:** bash, powershell (języki powłoki, obok JavaScriptu i C#).
- **Struktury:** mvvm, winforms, wpf, entityframework, webforms, orm, nhibernate, wcf, sqlite (architektura aplikacji i warstwa danych).

W obrębie grupy kolejność wynika z liczby pozostałych kluczy tekstowych, z remisem rozstrzyganym alfabetycznie. Selektor (`--nastepna 10`) wyczerpuje kolejne poziomy `DZIEDZINY_REGULY_2` … `DZIEDZINY_REGULY_6`. W obrębie poziomu bierze po jednej karcie z dostępnych dziedzin w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-638-687.md", 10, 6)`.

## Pominięcia i zastępstwa

Wykonanie nadal nie ma kwalifikujących się zadań, więc jego 10 miejsc przeszło na pozostałe grupy w kolejności grup. Rzeczywiste kwoty:

- **Liczby: 13 z 10.** Ostatnie klucze poziomu 4 (1 GCP, 1 Azure, 2 AWS), potem po 3 karty narzędzi, MSBuild i NuGet.
- **Logika: 13 z 10.** Wyłącznie poziom 6: po 3 karty Androida i Android SDK, po 2 karty VB.NET, C++ i WinDbg, 1 karta Kotlina.
- **Język: 12 z 10.** Ostatnie 4 karty JavaScriptu i ostatnia karta C#, potem 4 karty Basha i 3 PowerShella.
- **Struktury: 12 z 10.** Ostatnie klucze poziomu 4 (3 Dockera, 2 Kubernetesa, 1 Terraformu), potem po 1 karcie MVVM, WinForms, WPF, Entity Framework, WebForms i ORM.
- **Wykonanie: 0 z 10.** W puli nie ma kwalifikujących się zadań `code`; C, C++, C# i TypeScript wciąż wymagają kompilatorów spoza izolowanego środowiska prób.

Po tej partii poziomy 2–5 są wyczerpane we wszystkich grupach.

Użytkownik zatwierdził piętnaście wyłączeń zapisanych w `BLISKIE_DUPLIKATY`:

- `docker-h-env-arg` → `docker-v-arg-a-env` (karta 591): ta sama różnica `ARG`/`ENV` i to, co zostaje w obrazie.
- `docker-build-cache`, `docker-h-kopiowanie-a-cache` → `docker-h-warstwy-cache` (karta 603): kopiowanie całego kontekstu przed instalacją zależności unieważnia cache.
- `docker-podstawy` → `docker-h-warstwy-cache` (karta 603): obraz a kontener i warstwy; część o kolejności instrukcji a cache powtarza kartę 603.
- `js-async-await` → `js-u-microtask-a-makrotask` (karta 614): `Promise.then` przed `setTimeout(…, 0)`.
- `js-h-petla-zamkniecie` → `js-closure` (karta 652): to samo domknięcie zmiennej pętli; zostaje karta z konkretnym kodem i wynikiem.
- `gcp-h-klucz-konta-serwisowego` → `gcp-h-konto-uslugi-klucz` (karta 635): ręcznie wgrany klucz konta usługi zamiast tożsamości maszyny.
- `azure-pulapka-klucz-w-kodzie` → `azure-u-managed-identity` (karta 592): sekret w kodzie zastąpiony Key Vault lub tożsamością zarządzaną.
- `k8s-pulapka-brak-limits` → `k8s-u-requests-a-limits` (karta 581): `requests` a rozmieszczanie podów.
- `kt-u-singleton-stan-globalny` → `wzorce-v-singleton-w-testach-rownoleglych` (karta 215): testy przechodzą pojedynczo, a w zestawie zawodzą przez singleton.
- `vb-u-struktura-kopia` → `cs-h-struct-mutacja` (karta 633): ten sam mechanizm kopii struktury w CLR.
- `bash-h-ifs-i-spacje` → `linux-h-null-separator` (karta 430): pliki ze spacją w nazwie gubione przy przetwarzaniu listy.
- `windbg-pulapka-symbole` → `windbg-v-symbole-prywatne` (karta 655): obie o symbolach PDB w analizie zrzutów.
- `ef-u-async-w-petli` → `orm-n-plus-one` (karta 685): zapytanie po jednej encji w pętli zamiast jednego zapytania zbiorowego.
- `msbuild-h-konfiguracja-warunkowa` → `msbuild-config` (karta 670): warunkowe `PropertyGroup` dla `$(Configuration)`.

Selektor uzupełnił partię kolejnymi kluczami w rotacji dziedzin, m.in. `ef-u-dlugo-zyjacy-kontekst` i `msbuild-csproj`.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 638 | Liczby | `gcp-v-prywatne-polaczenie` | 5 | sprawdzony; poprawiono rubrykę |
| 639 | Logika | `android-pulapka-ui-watku` | 4 | sprawdzony; poprawiono rubrykę |
| 640 | Język | `js-debounce` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 641 | Struktury | `docker-h-zdrowie-kontenera` | 4 | sprawdzony; poprawiono rubrykę |
| 642 | Liczby | `azure-u-migracja-hybrydowa` | 6 | sprawdzony; poprawiono rubrykę |
| 643 | Logika | `androidsdk-h-build-wolny` | 4 | sprawdzony; poprawiono rubrykę |
| 644 | Język | `asp-ef-migration` | 3 | sprawdzony; poprawiono rubrykę |
| 645 | Struktury | `k8s-u-wielosrodowiskowa-konfiguracja` | 6 | sprawdzony; poprawiono rubrykę |
| 646 | Liczby | `aws-h-s3-vs-ebs` | 4 | sprawdzony; poprawiono rubrykę |
| 647 | Logika | `vb-procedury-zdarzenia` | 2 | sprawdzony; poprawiono rubrykę |
| 648 | Język | `js-json-clone` | 3 | sprawdzony; poprawiono rubrykę |
| 649 | Struktury | `terraform-u-modul-a-stan` | 6 | sprawdzony; poprawiono rubrykę |
| 650 | Liczby | `aws-h-region-vs-az` | 4 | sprawdzony; poprawiono rubrykę |
| 651 | Logika | `cpp-v-const-i-wskaznik-do-elementu` | 5 | sprawdzony; poprawiono rubrykę |
| 652 | Język | `js-closure` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 653 | Struktury | `docker-u-multiarch` | 6 | sprawdzony; poprawiono rubrykę |
| 654 | Liczby | `tool-umask` | 4 | sprawdzony; poprawiono rubrykę |
| 655 | Logika | `windbg-v-symbole-prywatne` | 5 | sprawdzony; poprawiono rubrykę |
| 656 | Język | `js-moduly` | 2 | sprawdzony; poprawiono rubrykę |
| 657 | Struktury | `k8s-svc-typ-clusterip` | 2 | sprawdzony; poprawiono rubrykę |
| 658 | Liczby | `msbuild-pulapka-copy` | 4 | sprawdzony; poprawiono rubrykę |
| 659 | Logika | `kt-u-synchronized-a-korutyny` | 6 | sprawdzony; poprawiono rubrykę |
| 660 | Język | `bash-v-pulapka-cd-w-skrypcie` | 5 | sprawdzony; poprawiono rubrykę |
| 661 | Struktury | `docker-v-siec-kontenerow` | 5 | sprawdzony; poprawiono rubrykę |
| 662 | Liczby | `nuget-pakowanie` | 2 | sprawdzony; poprawiono rubrykę |
| 663 | Logika | `android-cykl-zycia` | 1 | sprawdzony; poprawiono rubrykę |
| 664 | Język | `ps-u-moduly-wspoldzielone` | 6 | sprawdzony; poprawiono rubrykę |
| 665 | Struktury | `mvvm-h-wlasciwosc-wyliczana` | 4 | sprawdzony; poprawiono rubrykę |
| 666 | Liczby | `tool-u-tar-przyrostowy` | 6 | sprawdzony; poprawiono rubrykę |
| 667 | Logika | `androidsdk-u-aktualizacja-sdk` | 6 | sprawdzony; poprawiono rubrykę |
| 668 | Język | `pwsh-pliki` | 2 | sprawdzony; poprawiono rubrykę |
| 669 | Struktury | `winforms-u-doublebuffer` | 6 | sprawdzony; poprawiono rubrykę |
| 670 | Liczby | `msbuild-config` | 2 | sprawdzony; dodano strażnik odwołania |
| 671 | Logika | `vb-u-watki-a-forma` | 6 | sprawdzony; poprawiono rubrykę |
| 672 | Język | `powershell-h-pipeline-a-zmienna` | 4 | sprawdzony; poprawiono rubrykę |
| 673 | Struktury | `wpf-v-styl-i-zasoby` | 5 | sprawdzony; poprawiono rubrykę |
| 674 | Liczby | `nuget-v-wersjonowanie-semantyczne` | 5 | sprawdzony; poprawiono rubrykę |
| 675 | Logika | `cpp-h-wirtualny-destruktor` | 4 | sprawdzony; poprawiono rubrykę |
| 676 | Język | `bash-v-cytowanie-w-find-exec` | 5 | sprawdzony; poprawiono rubrykę |
| 677 | Struktury | `ef-u-dlugo-zyjacy-kontekst` | 6 | sprawdzony; poprawiono rubrykę |
| 678 | Liczby | `tool-kubectl` | 2 | sprawdzony; poprawiono rubrykę |
| 679 | Logika | `windbg-u-heap-nie-usunieta` | 6 | sprawdzony; poprawiono rubrykę |
| 680 | Język | `ps-blad-terminating` | 3 | sprawdzony; poprawiono rubrykę |
| 681 | Struktury | `webforms-viewstate` | 2 | sprawdzony; poprawiono rubrykę |
| 682 | Liczby | `msbuild-csproj` | 1 | sprawdzony; poprawiono rubrykę |
| 683 | Logika | `android-recyclerview` | 2 | sprawdzony; poprawiono rubrykę |
| 684 | Język | `bash-u-while-read-podpowloka` | 6 | sprawdzony; poprawiono rubrykę |
| 685 | Struktury | `orm-n-plus-one` | 2 | sprawdzony; poprawiono rubrykę |
| 686 | Liczby | `nuget-restore` | 1 | sprawdzony; poprawiono rubrykę |
| 687 | Logika | `androidsdk-struktura` | 2 | sprawdzony; dodano strażnik odwołania |

## Karty i dowody

Próby: `tests/test_core_extension_638_687.py`. Wyniki w części „Błąd” pochodzą z graderów z `884468d`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_638_687.py`.

### 638. `gcp-v-prywatne-polaczenie` — sprawdzony

- **Kontrakt:** pobieranie pakietów bez publicznego adresu to ruch wychodzący przez NAT (Cloud NAT, NAT Gateway), który nie przyjmuje połączeń z internetu; usługi osiąga się prywatnie (Private Google Access, Private Service Connect, PrivateLink lub punkt końcowy VPC), więc ruch zostaje w sieci dostawcy; oba mechanizmy działają jednocześnie. Polecenie nie nazywa dostawcy, więc odpowiedź w terminach AWS jest poprawna. Po ½.
- **Błąd:** stary grader wymagał czterech grup słów (NAT, prywatne, adres, trasa): poprawne warianty bez słowa o trasie dostały po 0,75, lista słów kluczowych 1, odwołana odpowiedź 0,75, trasa z next hopem na Cloud NAT (w GCP błędna) 0,75, a „nadaj publiczne adresy IP” 0,25.
- **Zmiana i dowód:** NAT musi być powiązany z ruchem wychodzącym lub pobieraniem; „NAT przyjmuje połączenia z internetu” i Cloud NAT jako next hop trasy zerują tę część; dotychczasowy strażnik `main_cloud_end_review` (F0038: „brama NAT wraz z trasą domyślną wskazującą na nią” najwyżej 0,5) owija nową rubrykę — wychwyciła go dopiero regresja `test_0419` w pełnym przebiegu; prywatny dostęp wymaga mechanizmu powiązanego z usługą lub ruchem, a „Private Google Access daje dostęp do internetu” go zeruje. Przeszło 13 prób karty i regresje z 3 plików (`test_0419`, `test_1060`, `test_1061`). Qwen: 1 → 1.

### 639. `android-pulapka-ui-watku` — sprawdzony

- **Kontrakt:** wątek główny rysuje interfejs i obsługuje zdarzenia, więc blokujące I/O go zamraża i prowadzi do ANR; dwa różne podejścia, każde z mechanizmem pracy w tle i przekazania wyniku do wątku UI (korutyny z `Dispatchers.IO` i powrotem na Main/`viewModelScope`; Executor lub wątek z `Handler`/`runOnUiThread`/`post`; RxJava z `subscribeOn`/`observeOn(mainThread)`; WorkManager z obserwacją). Po ½; dwa podejścia są niepodzielne, jak w regresji `test_0119` (jedno podejście < ⅔).
- **Błąd:** stary grader wymagał dosłownie `Dispatchers.Main` oraz pary Executor + Handler: poprawny wariant z `withContext` i `viewModelScope` dostał 0,5, wariant RxJava + wątek z `runOnUiThread` 0, poprawna odpowiedź Qwen (korutyny z `viewModelScope` i StateFlow) 0,5, lista słów kluczowych 1, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** powód wymaga roli wątku UI i skutku (ANR, zamrożenie), a „brak uprawnień INTERNET” go zeruje; rodzina podejścia liczy się tylko z mechanizmem tła i dostarczeniem do UI, więc aktualizacja widoku z wątku w tle i AsyncTask (wycofany) nie wystarczają; `permitAll`/wyłączenie StrictMode zeruje odpowiedź. Lista słów z nazwami obu mechanizmów dostaje 0,5. Przeszło 12 prób karty i regresja `test_1112`. Qwen: 0,5 → 1.

### 640. `js-debounce` — sprawdzony

- **Kontrakt:** `fn` wywołuje się raz, `ms` po ostatnim wywołaniu serii, z argumentami ostatniego wywołania; każda funkcja zwrócona przez `debounce` ma własny timer. 0/1 przez wykonanie.
- **Błąd:** wirtualny zegar podmieniał tylko `setTimeout`/`clearTimeout`: poprawna implementacja odmierzająca ciszę przez `Date.now()` dostała 0, a implementacja z jednym timerem na poziomie modułu (wspólnym dla wszystkich instancji) 1.
- **Zmiana i dowód:** zegar podmienia też `Date.now` i `performance.now`; nowy test przeplata dwie instancje i wymaga wywołań w 50 i 70 ms. Leading edge, brak anulowania timera i zgubione argumenty dają 0. Przeszło 11 prób karty (WSL, node) i regresje z 8 plików (`test_0619`, `test_1262`, `test_1263`, `test_1296`, `test_1300`, `test_1301`, `test_1342`, `test_1526`). Qwen: 1 → 1.

### 641. `docker-h-zdrowie-kontenera` — sprawdzony

- **Kontrakt:** zawodzi samo polecenie HEALTHCHECK, nie aplikacja: brak `curl`/`wget` w obrazie, zły port lub ścieżka (sonda działa wewnątrz kontenera), zbyt krótkie `start-period`/`timeout`/`retries` albo sonda wymagająca uwierzytelnienia; poprawka dopasowana do przyczyny (narzędzie obecne w obrazie, właściwy endpoint, dłuższe parametry). Po ½.
- **Błąd:** stary grader wymagał słów o parametrach czasu i rozruchu: poprawny wariant (brak `curl`, zły port) dostał 0,5, lista słów kluczowych 1, „usuń HEALTHCHECK” jako poprawka 1, odwołana odpowiedź 1, a „aplikacja się wywróciła, zwiększ pamięć” 0,25.
- **Zmiana i dowód:** przyczyna wymaga jednej z czterech kategorii wyrażonej zdaniem; poprawka — instalacji lub zamiany narzędzia, poprawy endpointu albo wydłużenia parametrów; port opublikowany na hoście w sondzie zeruje obie części, „aplikacja padła/Docker restartuje” zeruje przyczynę, a usunięcie sondy i zwiększenie pamięci zerują poprawkę. Przeszło 12 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 642. `azure-u-migracja-hybrydowa` — sprawdzony

- **Kontrakt:** architektura to chronione łącze między środowiskami (VPN site-to-site, ExpressRoute, łącze dedykowane) i wspólna tożsamość (synchronizowany katalog, SSO); najgroźniejsze konsekwencje to co najmniej dwie z: opóźnienie wywołań między środowiskami, spójność i konflikty danych przy replikacji, rozwiązywanie nazw i trasowanie, koszt ruchu, awaria łącza. Po ⅓.
- **Błąd:** stary grader liczył pięć grup słów: poprawny wariant z „latency” i „chatty API” dostał 0,8, poprawna odpowiedź Qwen 0,8, lista słów kluczowych 1, odwołana odpowiedź 1, a „publiczny internet bez tunelu, konta osobno” 0,6.
- **Zmiana i dowód:** łącze bez tunelu przez publiczny internet i osobne konta zerują swoje części; konsekwencje liczone jako kategorie powiązane z przyczyną (samo słowo „replikacja” nie wystarcza). Lista słów dostaje ⅓ (za VPN). Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 643. `androidsdk-h-build-wolny` — sprawdzony

- **Kontrakt:** najpierw pomiar wskazujący dominujące zadania (build scan, `--profile`, Build Analyzer), potem co najmniej dwa mechanizmy skracające budowanie (cache budowania lub konfiguracji, kompilacja inkrementalna/KSP, daemon i heap JVM, równoległość, modularyzacja, mniej wariantów). Polecenie nie wymaga słownictwa Gradle. Po ½.
- **Błąd:** stary grader wymagał pięciu grup słów: poprawny wariant (profil, modularyzacja, warianty, zdalny cache) dostał 0,6, poprawna odpowiedź Qwen 0,4, sam pomiar 0,2, lista słów kluczowych 1, odwołana odpowiedź 1, a „clean przed każdym buildem i wyłącz daemon” 0,2.
- **Zmiana i dowód:** pomiar musi być powiązany z zadaniami lub czasem; mechanizmy liczone jako kategorie; zalecenie wyłączenia cache/daemona albo stałego `clean` zeruje mechanizmy. Lista słów dostaje 0,5. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,4 → 1.

### 644. `asp-ef-migration` — sprawdzony

- **Kontrakt:** model (`Invoice` z `CustomerId`, `DbSet<Invoice>` w kontekście) ¼; relacja jeden-do-wielu skonfigurowana z dowolnej strony (`HasMany(c => c.Invoices).WithOne(...)` albo `HasOne(i => i.Customer).WithMany(...)`, także w `IEntityTypeConfiguration`, lub `[ForeignKey]`) ¼; pełne `dotnet ef migrations add <Nazwa>` i `dotnet ef database update` ½ (razem, bo polecenie wymaga komend `dotnet ef`). Odwrócona relacja zeruje model i relację.
- **Błąd:** stary grader uznawał tylko łańcuch od strony `Customer`: poprawna odpowiedź Qwen i wariant z `HasOne(...).WithMany(...)` dostały 0,5; wariant z `IEntityTypeConfiguration` i opisem „klasa `Invoice`” 0,857; same dwie komendy 0,286, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** obie strony konfiguracji są równoważne; odwrócenie (`Entity<Invoice>().HasMany`, `HasOne(c => c.Invoice)`) zeruje model i relację; gołe sufiksy bez `dotnet ef` nie dają punktów za komendy (regresja `test_2117` nadal < ⅔). Etykieta `-v1`, bo zadanie nie miało wcześniej etykiety rubryki. Przeszło 10 prób karty i regresje z 4 plików (`test_2114`–`test_2117`). Qwen: 0,5 → 1.

### 645. `k8s-u-wielosrodowiskowa-konfiguracja` — sprawdzony

- **Kontrakt:** wspólna baza (szablon, chart, `base`) i cienkie nakładki lub wartości per środowisko; jedno źródło w repozytorium z przeglądem zmian lub synchronizacją GitOps; co najmniej dwie trudności (dryf przez ręczne zmiany, puchnące wyjątki w nakładkach, sekrety, promocja wersji obrazów, scalenie istniejących kopii, konflikty). Po ⅓.
- **Błąd:** stary grader liczył pięć grup słów: poprawny wariant z Helmem bez słowa o sekretach i dryfie dostał 0,6, lista słów kluczowych 1, odwołana odpowiedź 1, a „trzy pełne kopie i `kubectl edit` na klastrze” 0,4.
- **Zmiana i dowód:** nakładka musi być powiązana ze środowiskiem lub różnicami, repozytorium ze zmianami, przeglądem albo synchronizacją; pełne kopie i zmiany bezpośrednio na klastrze zerują strukturę i źródło; trudności liczone jako kategorie. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 646. `aws-h-s3-vs-ebs` — sprawdzony

- **Kontrakt:** wolumen EBS żyje w jednej strefie dostępności i zwykle podłącza się go do jednej instancji (Multi-Attach działa tylko w tej samej strefie); rozwiązanie to współdzielony magazyn między strefami: EFS/FSx albo S3, ewentualnie pliki w AMI. Po ½.
- **Błąd:** stary grader wymagał słów „przywiązany/jednej strefy” i „współdzielony”: poprawny wariant („przypisany do jednej AZ”, S3) dostał 0,5, lista słów kluczowych 1, odwołana odpowiedź 1, a „włącz Multi-Attach w wielu strefach” 0,25.
- **Zmiana i dowód:** ograniczenie musi dotyczyć EBS lub wolumenu; Multi-Attach przedstawiony jako rozwiązanie w wielu strefach zeruje część o magazynie. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 647. `vb-procedury-zdarzenia` — sprawdzony

- **Kontrakt:** `WithEvents` przy deklaracji pola, `Handles obiekt.Zdarzenie` przy metodzie, odpowiednik w C# to subskrypcja `obiekt.Zdarzenie += handler` (bez `Handles`). Po ⅓.
- **Błąd:** stary grader (`shard08_semantic`) szukał pięciu słów: lista słów kluczowych dostała 1, zamienione role („metoda WithEvents, pole Handles, w C# też Handles”) 0,8, `AddHandler` jako odpowiednik C# 0,8, a odwołana odpowiedź 1.
- **Zmiana i dowód:** `WithEvents` musi być przy polu, a `Handles` przy metodzie; zamiana ról zeruje obie części; odpowiednik C# wymaga `+=` na zdarzeniu, a „w C# też Handles” i `AddHandler` go zerują. Przeszło 10 prób karty i regresja `test_1563` (zwięzła odpowiedź nadal 1). Qwen: 1 → 1.

### 648. `js-json-clone` — sprawdzony

- **Kontrakt:** trzy rzeczy gubione lub psute przez JSON (np. `undefined`, funkcje, `Date` → napis, `Map`/`Set`, `BigInt`, cykle, `NaN`/`Infinity`, prototyp) i `structuredClone` jako lepsze rozwiązanie. Po ¼; bez kompletu najwyżej 0,5 (regresja `test_1374`).
- **Błąd:** stary grader liczył typy w całej odpowiedzi, także w zdaniu o tym, co `structuredClone` obsługuje: „JSON gubi tylko komentarze; structuredClone obsługuje undefined, Date i Map” dostało 1, „structuredClone gubi undefined, funkcje i Date, więc lepszy jest JSON” 1, lista słów kluczowych 1; poprawny wariant kończący się „kopiuje Date, Map, Set i cykle (ale nie funkcje)” dostał 0,5 jako rzekoma sprzeczność.
- **Zmiana i dowód:** straty liczone tylko poza zdaniami o `structuredClone`; „(ale) nie funkcje” po czasowniku nie jest już twierdzeniem o kopiowaniu funkcji; „JSON jest lepszy” zeruje punkt za `structuredClone`; dochodzą prototyp i symbole jako straty. Przeszło 10 prób karty i regresje z 9 plików (`test_1273`, `test_1275`, `test_1300`, `test_1301`, `test_1328`, `test_1331`, `test_1372`–`test_1374`). Qwen: 1 → 1.

### 649. `terraform-u-modul-a-stan` — sprawdzony

- **Kontrakt:** Terraform wiąże zasób z adresem w stanie, a przeniesienie do modułu zmienia adres (prefiks `module.`), więc plan widzi usunięcie i nowy zasób; przeniesienie bez zniszczenia: blok `moved { from, to }` albo `terraform state mv` (ewentualnie import pod nowy adres razem z `state rm`). Po ½.
- **Błąd:** stary grader wymagał słów „pusty” i „zachowany”: poprawny wariant z blokiem `moved` i poprawna odpowiedź Qwen dostały 0,5, wariant z `terraform state mv` 0,25, lista słów kluczowych 1, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** przyczyna wymaga zmiany adresu; przeniesienie wymaga bloku `moved` z `from`/`to`, nazwanej instrukcji `moved` albo `state mv` na adres `module.`; `taint`, `prevent_destroy` i `-replace` zerują tę część, a sam `terraform import` jej nie spełnia. Przeszło 11 prób karty i regresja `test_0773`. Qwen: 0,5 → 1.

### 650. `aws-h-region-vs-az` — sprawdzony

- **Kontrakt:** strefy dostępności leżą w jednym regionie, więc replikacja między nimi chroni przed awarią strefy, nie regionu; przetrwanie awarii regionu wymaga replikacji do innego regionu. Po ½.
- **Błąd:** stary grader wymagał frazy „awaria regionu/cały region”: poprawna odpowiedź Qwen („awarią całego regionu”) dostała 0,75, wariant „Multi-AZ to nie multi-region” 0,5, lista słów kluczowych 1, odwołana odpowiedź 0,75, a „strefy to osobne regiony, rozumowanie jest poprawne” 0,75.
- **Zmiana i dowód:** pierwsza część wymaga przynależności stref do jednego regionu albo upadku wszystkich stref przy awarii regionu; „strefy to osobne regiony” ją zeruje, a uznanie rozumowania za poprawne zeruje odpowiedź; druga część wymaga innego regionu powiązanego z replikacją lub przełączeniem. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 651. `cpp-v-const-i-wskaznik-do-elementu` — sprawdzony

- **Kontrakt:** `const` na referencji zabrania modyfikacji tylko przez tę referencję i nie czyni obiektu niezmiennym (wywołujący ma zwykły dostęp); dodanie elementu może wymusić realokację bufora, więc zapamiętany wskaźnik staje się wiszący (zachowanie niezdefiniowane, niewidoczne dla kompilatora). Po ½.
- **Błąd:** stary grader wymagał słów „realokacja”, „wiszący” i poprawki (`reserve`, indeks): poprawna odpowiedź Qwen („realokować”, „dangling pointer”) dostała 0,6, oba poprawne warianty 0,8, lista słów kluczowych 1, a odwołana odpowiedź 0,8.
- **Zmiana i dowód:** gwarancja wymaga zakresu „tylko przez tę referencję” lub braku gwarancji niezmienności; realokacja wymaga przeniesienia bufora i unieważnienia wskaźnika; „const gwarantuje niezmienność”, „const kopiuje wektor” i „błąd kompilatora” zerują obie części. Lista słów dostaje 0,5. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.

### 652. `js-closure` — sprawdzony

- **Kontrakt:** wynik 3, 3, 3; przyczyna: wszystkie callbacki odczytują jedną zmienną `var` po zakończeniu pętli; poprawka z `let` uruchomiona daje 0, 1, 2. Po ⅓, a niepełna odpowiedź najwyżej 0,5 (regresje `test_1381`, `test_1382`).
- **Błąd:** stary grader szukał „3, 3, 3” tylko jako gołych cyfr: poprawne warianty z `` `3`, `3`, `3` `` i „trzy razy liczbę 3” dostały 0,5; „z let też wypisze 3, 3, 3” przy działającym kodzie dostało 1, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** wynik rozpoznaje zapis w backtickach i „trzy razy 3”, także w bloku tekstowym poza kodem JS; deklaracja, że wersja z `let` też da 3, 3, 3, zeruje poprawkę mimo działającego kodu. Przeszło 9 prób karty (WSL, node) i regresje z 7 plików (`test_1273`, `test_1300`, `test_1301`, `test_1381`, `test_1382`, `test_1384`, `test_1526`). Qwen: 1 → 1.

### 653. `docker-u-multiarch` — sprawdzony

- **Kontrakt:** a) binaria arm64 na jądrze x86_64 (niezgodna architektura); b) emulacja QEMU/binfmt; c) obraz wieloarchitekturowy: `buildx build --platform linux/amd64,linux/arm64` albo `docker manifest create` (lista manifestów); d) `manifest inspect`, `imagetools inspect`, `image inspect` lub `skopeo inspect` bez uruchamiania. Po ¼.
- **Błąd:** stary grader wymagał sześciu grup słów w całej odpowiedzi: lista słów kluczowych dostała 1, odwołana odpowiedź 1, a odpowiedź z `docker run … uname -m` w części d) 0,83.
- **Zmiana i dowód:** części oceniane w swoich etykietach a–d; `chmod`, „obraz większy”, ręczny wybór tagu i `docker run` zerują swoje części. Lista słów dostaje 0,5 (emulacja i `manifest inspect`). Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 654. `tool-umask` — sprawdzony

- **Kontrakt:** `plik: 644, katalog: 755` w wymaganym formacie (zera wiodące dopuszczalne); 0/1.
- **Błąd:** stary grader brał pierwsze przypisanie: odpowiedź poprawiona na „plik: 622, katalog: 755” dostała 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** każde przypisanie w formacie musi wynosić 644 i 755; brak formatu daje 0. Przeszło 10 prób karty i regresje z 3 plików (`test_0022`, `test_0023`, `test_0626`). Qwen: 1 → 1.

### 655. `windbg-v-symbole-prywatne` — sprawdzony

- **Kontrakt:** „pliki diagnostyczne” to symbole: na zewnątrz (dostawca, serwer symboli) idą publiczne/okrojone PDB z nazwami funkcji i stosem, pełne prywatne zostają w firmie, gdzie trwa pełna analiza; traci się typy, zmienne lokalne, pola struktur i numery linii w analizie zewnętrznej. Po ½.
- **Błąd:** stary grader wymagał czterech grup słów: lista słów kluczowych dostała 1, odwołana odpowiedź 1, „udostępnij pełne PDB, nic się nie traci” 0,5, zamienione role symboli publicznych i prywatnych 0,75, a odpowiedź o anonimizacji zrzutów bez słowa o symbolach 0,75.
- **Zmiana i dowód:** rozdział wymaga publicznych symboli na zewnątrz i prywatnych wewnątrz; udostępnienie pełnych PDB i zamiana ról zerują obie części; strata wymaga braku typów, zmiennych lokalnych, struktur lub linii. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 0 — odpowiedź dotyczy anonimizacji i trzymania zrzutów w firmie, nie symboli; to interpretacja „plików diagnostycznych” do potwierdzenia w recenzji.

### 656. `js-moduly` — sprawdzony

- **Kontrakt:** różnica (default: jeden na moduł, importowany pod dowolną nazwą bez klamer; nazwany: w klamrach pod tą samą nazwą), przykłady `import X from …` i `import { foo } …`, refaktor utrudniony, bo nazwy importów są dowolne i nie śledzą definicji. Po ⅓.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zdań wzorca: poprawna odpowiedź Qwen i oba poprawne warianty dostały 0, a odwołana odpowiedź też 0 (każda parafraza była odrzucana).
- **Zmiana i dowód:** części rozpoznają parafrazy; zamienione składnie („default w klamrach, const pod dowolną nazwą”) i „default ułatwia refaktor” zerują odpowiedź; refaktor wymaga zdania łączącego utrudnienie z dowolną nazwą. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0 → 1.

### 657. `k8s-svc-typ-clusterip` — sprawdzony

- **Kontrakt:** ClusterIP tylko w klastrze, NodePort port na każdym węźle, LoadBalancer zewnętrzny balanser (trzy przypisania razem); Ingress jako routing HTTP po hoście/ścieżce; jedno wejście (kontroler za jednym balanserem) obsługuje wiele usług. Po ⅓.
- **Błąd:** stary grader szukał nazw typów i jednego słowa o HTTP: zamienione opisy typów z „Ingress to baza danych konfiguracji” dostały 0,8, same typy 0,6, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** każdy typ sprawdzany w swoim fragmencie odpowiedzi; routing wymaga hosta lub ścieżki i kierowania ruchu w opisie Ingress; współdzielenie wymaga jednego wejścia dla wielu usług. Lista słów dostaje ⅓. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 658. `msbuild-pulapka-copy` — sprawdzony

- **Kontrakt:** plik nie trafia do katalogu wyjściowego ani publikacji (w IDE katalog roboczy to katalog projektu); dwa rozwiązania w XML: kopiowanie (`CopyToOutputDirectory`/`CopyToPublishDirectory` = `PreserveNewest` lub `Always` na `None` lub `Content`) i zasób osadzony (`EmbeddedResource`), albo kopiowanie przez oba elementy. Po ⅓.
- **Błąd:** stary grader (`kw`) szukał słów: lista słów kluczowych dostała 0,667, XML z `CopyToOutputDirectory="Never"` i `EmbeddedResource` 0,667, samo polecenie 0,333, a odwołana odpowiedź 1.
- **Zmiana i dowód:** kopiowanie wymaga wartości `PreserveNewest` lub `Always` w atrybucie albo elemencie; drugie rozwiązanie to zasób osadzony albo drugi element (`Content` obok `None`); „publikuj w Debug” zeruje przyczynę. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 659. `kt-u-synchronized-a-korutyny` — sprawdzony

- **Kontrakt:** blokada z I/O blokuje wątek zamiast zawiesić korutynę; wątek dispatchera obsługuje wiele korutyn, więc pozostałe stoją (na `Main` zamarza UI, na małej puli dochodzi do wyczerpania puli lub zakleszczenia). Polecenie pyta tylko „dlaczego”, więc poprawka nie jest wymagana. Po ½.
- **Błąd:** stary grader wymagał dosłownych fraz („blokuje wątek”, `Mutex`, „zawęzić sekcję”, „niweczy”): poprawna odpowiedź Qwen dostała 0, poprawne warianty 0,5 i 0, częściowa 0, lista słów kluczowych 1, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** blokada wątku i skutek dla innych korutyn rozpoznawane opisowo; „każda korutyna ma własny wątek”, „suspend sam przenosi kod do tła” i „to bezpieczne” zerują odpowiedź. Lista słów dostaje 0,5. Przeszło 10 prób karty i regresja `test_0773`. Qwen: 0 → 1.

### 660. `bash-v-pulapka-cd-w-skrypcie` — sprawdzony

- **Kontrakt:** `source` wykonuje skrypt w bieżącej powłoce (bez procesu potomnego), więc `cd` i `export` zostają w sesji; naprawa: uruchomienie jako osobny proces (`bash skrypt.sh`, `./skrypt.sh`), podpowłoka `( … )`, `pushd`/`popd` albo `local` w funkcji. Po ½.
- **Błąd:** stary grader liczył pięć grup słów: poprawny wariant z `./skrypt.sh` dostał 0,6, lista słów kluczowych 1, odwołana odpowiedź 1, „source działa w podpowłoce, dodaj exit” 0,4, a samo „uruchom przez bash skrypt.sh” 0.
- **Zmiana i dowód:** „source uruchamia w podpowłoce” zeruje przyczynę, `exit` jako naprawa zeruje naprawę (w sourced skrypcie zamyka sesję); `local` liczy się tylko w przypisaniu. Przeszło 11 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 661. `docker-v-siec-kontenerow` — sprawdzony

- **Kontrakt:** `localhost` w kontenerze to ten sam kontener (własny stos sieciowy); poprawny adres to nazwa usługi z compose (np. `DB_HOST=db`) rozwiązywana przez wbudowany DNS; dla usługi na hoście `host.docker.internal`. Po ½.
- **Błąd:** stary grader wymagał pięciu grup słów: poprawna odpowiedź Qwen dostała 0,2, wariant z `DB_HOST=postgres` 0,6, sama przyczyna 0, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** adres wymaga `DB_HOST` z nazwą lub opisu nazwy usługi; „localhost to host Dockera” zeruje obie części; IP kontenera z `docker inspect` nie spełnia adresu. Lista słów dostaje 0,5. Grupy `requires` zostają (regresja `test_0830`). Przeszło 10 prób karty i regresje z 2 plików (`test_0830`, `test_0831`). Qwen: 0,2 → 1.

### 662. `nuget-pakowanie` — sprawdzony

- **Kontrakt:** polecenie `dotnet pack` (albo `nuget pack` z `.nuspec`); metadane (wersja, autor) w pliku `.csproj` (`<Version>`, `<Authors>`, `<PackageId>`) lub `.nuspec`. Po ½.
- **Błąd:** stary grader szukał trzech słów: lista słów kluczowych dostała 1, odwołana odpowiedź 1, „dotnet build, metadane w appsettings.json” 0,33, a „dotnet pack, metadane w AssemblyInfo.cs” 0,67.
- **Zmiana i dowód:** metadane wymagają tagów albo miejsca „w pliku .csproj/.nuspec”; `AssemblyInfo`, `appsettings` i `packages.config` zerują tę część; `dotnet build` jako sposób na pakiet zeruje polecenie. Lista słów dostaje 0,5. Przeszło 10 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 663. `android-cykl-zycia` — sprawdzony

- **Kontrakt:** `onCreate` → `onStart` → `onResume`; stan po obrocie odtwarza się w `onCreate(savedInstanceState)` albo `onRestoreInstanceState` (ewentualnie trzyma w `ViewModel`). Po ½; zła kolejność daje 0, jak w regresji `test_0118`.
- **Błąd:** stary grader uznawał samo słowo `Bundle`: „zapisz stan w Bundle w onPause i odczytaj w onResume” dostało 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** odtworzenie wymaga `onCreate` z `savedInstanceState`, `onRestoreInstanceState` albo `ViewModel`; odczyt w `onDestroy`/`onPause`/`onResume`/`onStop` zeruje tę część. Przeszło 9 prób karty i regresja `test_1111`. Qwen: 1 → 1.

### 664. `ps-u-moduly-wspoldzielone` — sprawdzony

- **Kontrakt:** wspólny moduł publikowany w wewnętrznym repozytorium lub galerii i importowany; co najmniej dwa zabezpieczenia (wersjonowanie i przypięcie wersji, podpis, testy/CI/przegląd); co najmniej dwa zagrożenia (zmiana łamiąca zgodność u wszystkich, wąskie gardło, rozjazd wersji, podmieniony pakiet, brak właściciela, dalsze kopiowanie). Po ⅓.
- **Błąd:** stary grader wymagał pięciu grup słów: poprawna odpowiedź Qwen bez słowa o podpisie dostała 0,8, sam moduł 0,2, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** zabezpieczenia i zagrożenia liczone jako kategorie; kopiowanie funkcji i „nic nie może pójść nie tak” zerują odpowiedź. Lista słów dostaje ⅓. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,8 → 1.

### 665. `mvvm-h-wlasciwosc-wyliczana` — sprawdzony

- **Kontrakt:** wartość zależna wyliczana z pól źródłowych (getter, computed), nie przechowywana osobno; brakuje powiadomienia (PropertyChanged, mechanizmu reaktywnego) dla sumy przy zmianie każdego składnika. Polecenie nie nazywa frameworka. Po ½.
- **Błąd:** stary grader wymagał słów o powiadomieniu i setterze: poprawna odpowiedź Qwen (obliczanie z pól źródłowych, brak reaktywności) dostała 0,5, sama część o wyliczaniu 0,25, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** wyliczanie wymaga powiązania ze składnikami; powiadomienie wymaga stwierdzenia braku lub konieczności zgłoszenia zmiany; „zapisz sumę raz w konstruktorze” i „powiadomienia niepotrzebne” zerują odpowiedź. Lista słów dostaje 0,5. Przeszło 9 prób karty i regresja `test_0835`. Qwen: 0,5 → 1.

### 666. `tool-u-tar-przyrostowy` — sprawdzony

- **Kontrakt:** mechanizm: plik stanu (`--listed-incremental`, `-g`); bez niego powstaje kopia pełna (poziom 0), kolejne przebiegi archiwizują tylko zmiany od zapisanego stanu; co najmniej dwie pułapki (kolejność odtwarzania, usuwanie plików przy odtwarzaniu przyrostowym, nadpisywany lub zgubiony snapshot, zmiana urządzenia/inode, `ctime`/`mtime`, spójne ścieżki i uprawnienia, przerwany przebieg). Po ½.
- **Błąd:** stary grader wymagał sześciu grup słów, w tym o uprawnieniach, których polecenie nie wymaga: poprawna odpowiedź Qwen dostała 0,83, poprawne warianty 0,67 i 0,5, lista słów kluczowych 1, a odwołana odpowiedź 0,67.
- **Zmiana i dowód:** mechanizm wymaga pliku stanu, kopii pełnej i samych zmian; „tar porównuje sumy MD5 bez pliku stanu” zeruje odpowiedź; strażnik `tools_review` (teza, że usunięte pliki nie znikają przy odtwarzaniu przyrostowym) owija nową rubrykę. Przeszło 9 prób karty i regresje z 6 plików (`test_0005`, `test_0451`, `test_0460`, `test_0461`, `test_0565`, `test_0566`). Qwen: 0,83 → 1.

### 667. `androidsdk-u-aktualizacja-sdk` — sprawdzony

- **Kontrakt:** diagnoza: ustalić, co się zmieniło (porównanie wersji, logi, changelog, macierz zgodności, bisect); zabezpieczenie: przypięte wersje narzędzi (wrapper, lockfile, wersje bez `+`) zamiast „latest”. Polecenie nie wymaga słownictwa Gradle. Po ½.
- **Błąd:** stary grader wymagał słów AGP, wrapper, macierz i rollback: poprawna odpowiedź Qwen dostała 0,6, poprawne warianty 0,8 i 0,6, częściowa 0,2, lista słów kluczowych 1, a odwołana odpowiedź 0,8.
- **Zmiana i dowód:** diagnoza wymaga czynności powiązanej z wersjami, logiem lub zgodnością; zalecenie „zawsze latest” zeruje zabezpieczenie (słowa sprawdzane z granicą wyrazu, bo „potrzeby” zawiera „zeby”). Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.

### 668. `pwsh-pliki` — sprawdzony

- **Kontrakt:** `Get-ChildItem` w `C:\logs` z plikami `.log` (także ukrytymi, jak ustaliły regresje `test_1551` i `test_1554`), `Where-Object` z `LastWriteTime -lt (Get-Date).AddDays(-30)`, wynik z nazwą i rozmiarem (`Length`).
- **Błąd:** stary grader (`shard08_semantic` z celowanymi strażnikami PS) dawał 0,889 poleceniu bez rozmiaru w wyniku, 0,5 odwróconemu warunkowi `-gt` (pliki nowsze niż 30 dni), a odwołanej odpowiedzi 1.
- **Zmiana i dowód:** dotychczasowy grader zostaje; nakładka zeruje odwrócony warunek wieku i ogranicza do 0,5 wynik bez `Length`. Przeszło 8 prób karty i regresje z 3 plików (`test_1551`, `test_1552`, `test_1554`). Qwen: 0,5 → 0,5 — brak `-Force`, więc pomija ukryte pliki; strażnik zostaje zgodnie z regresją.

### 669. `winforms-u-doublebuffer` — sprawdzony

- **Kontrakt:** przyczyna: czyszczenie tła i rysowanie etapami bezpośrednio na ekran (widoczne stany pośrednie); trzy poziomy: wbudowane podwójne buforowanie (`DoubleBuffered`, `OptimizedDoubleBuffer`), własny bufor (`Bitmap`/`BufferedGraphics`), mniejszy obszar odświeżania i lżejszy `OnPaint`. Po ¼.
- **Błąd:** stary grader wymagał sześciu grup słów: poprawne warianty dostały 0,83 i 0,67, przyczyna z pierwszym poziomem 0,17, lista słów kluczowych 1, odwołana odpowiedź 0,83, a „Refresh w pętli i DoEvents” 0,33.
- **Zmiana i dowód:** poziomy liczone osobno; częstsze odświeżanie i `DoEvents` zerują odpowiedź. Lista słów dostaje 0,5. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 670. `msbuild-config` — sprawdzony

- **Kontrakt:** cztery właściwości: Debug `DEBUG` i `Optimize=false`, Release `Optimize=true` i `DebugType=none` pod warunkami `$(Configuration)`; bez kompletu najwyżej 0,5 (regresja `test_1347`).
- **Błąd:** próby potwierdziły dotychczasowy grader (odwrócony warunek, `Choose`, zamienione wartości i brak `DebugType` oceniane zgodnie z kontraktem), ale odwołana odpowiedź dostała 1.
- **Zmiana i dowód:** grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia. Przeszło 8 prób karty i regresje z 27 plików (`test_1002`–`test_1009`, `test_1269`, `test_1271`, `test_1279`, `test_1300`, `test_1301`, `test_1305`, `test_1312`–`test_1315`, `test_1340`, `test_1341`, `test_1347`, `test_1351`, `test_1357`, `test_1361`–`test_1365`; próby z prawdziwym MSBuild w `test_1009`, `test_1351`, `test_1357`, `test_1361`–`test_1365` pominięte, bo w WSL brak SDK dotnet, więc ich wynik niczego tu nie dowodzi). Qwen: 1 → 1.

### 671. `vb-u-watki-a-forma` — sprawdzony

- **Kontrakt:** aktualizację przekazać do wątku UI (`Invoke`/`BeginInvoke`, `SynchronizationContext`, `Progress<T>`, `await` wracający do kontekstu); samo `InvokeRequired` nie wystarcza: zwraca False przed utworzeniem uchwytu, a kontrolka może zostać zamknięta lub usunięta między sprawdzeniem a wywołaniem (wyścig). Po ½.
- **Błąd:** stary grader (`shard08_semantic`) liczył sześć słów: poprawny wariant z `Me.BeginInvoke` i wyścigiem z `Dispose` dostał 0,667, poprawna odpowiedź Qwen 0,833, lista słów kluczowych 1, odwołana odpowiedź 1, a `CheckForIllegalCrossThreadCalls = False` 0,333.
- **Zmiana i dowód:** przekazanie wymaga czynności lub wywołania `.Invoke(`/`.BeginInvoke(`; wyłączenie kontroli wywołań zeruje odpowiedź; strażnik jawnych fałszywych tez z `shard08_contradictions` owija nową rubrykę (odrzucona teza nie jest karana). Przeszło 10 prób karty i regresje z 6 plików (`test_0773`, `test_1444`–`test_1448`). Qwen: 0,833 → 1.

### 672. `powershell-h-pipeline-a-zmienna` — sprawdzony

- **Kontrakt:** zero wyników → `$null`, jeden → pojedynczy obiekt (skalar), wiele → `Object[]`; tablicę zapewnia `@(...)` (albo `[array]$x`). Po ½.
- **Błąd:** stary grader wymagał zdań o `Count` i `foreach`: poprawna odpowiedź Qwen dostała 0,5, wariant z `[array]` 0,25, sam kształt 0,25, lista słów kluczowych 0,75, a odwołana odpowiedź 0,5.
- **Zmiana i dowód:** kształt wymaga trzech przypadków; „zawsze tablica”, „`$x[0]` już się nie uda” (zachowany sens strażnika `main_runtime_end_review`) i „`Count` nie działa” zerują tę część. Lista słów dostaje 0,5. Przeszło 10 prób karty i regresja `test_1094`. Qwen: 0,5 → 1.

### 673. `wpf-v-styl-i-zasoby` — sprawdzony

- **Kontrakt:** kolory i style w wspólnym `ResourceDictionary` (np. dołączonym w `App.xaml` przez `MergedDictionaries`); o wyborze decyduje wyszukiwanie od elementu w górę drzewa do aplikacji i motywu (wygrywa najbliższy) oraz klucz: styl jawny przed domyślnym dla `TargetType`. Po ½.
- **Błąd:** stary grader wymagał słów „wspólny/globalny” i „zakres”: poprawna odpowiedź Qwen dostała 0,75, poprawny wariant bez słowa „zakres” 0,75, lista słów kluczowych 1, odwołana odpowiedź 0,75, a „kopiuj style do każdego widoku, lokalne są ignorowane” 0,25.
- **Zmiana i dowód:** wybór wymaga kierunku wyszukiwania i roli klucza lub `TargetType`; kopiowanie do każdego widoku i ignorowanie lokalnych zasobów zerują odpowiedź. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 674. `nuget-v-wersjonowanie-semantyczne` — sprawdzony

- **Kontrakt:** MAJOR — zmiany niezgodne, MINOR — zgodne nowe funkcje, PATCH — poprawki (łatka, która psuje, łamie umowę); deklaracja: zakres z górną granicą albo przypięta wersja lub plik blokady. Po ½.
- **Błąd:** stary grader liczył cztery grupy słów: wariant z przypiętą dokładną wersją bez słowa „zakres” dostał 0,75, lista słów kluczowych 1, odwołana odpowiedź 1, a „deklaruj `*`, najnowsza wersja jest najbezpieczniejsza” 0,25.
- **Zmiana i dowód:** znaczenie wymaga MAJOR jako zmiany niezgodnej i PATCH jako poprawek; zakres musi mieć górną granicę albo zapis zakresu; `*` jako zalecenie zeruje odpowiedź. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 675. `cpp-h-wirtualny-destruktor` — sprawdzony

- **Kontrakt:** zachowanie niezdefiniowane; typowo destruktor pochodnej się nie wykona i jej zasoby wyciekną; poprawka: wirtualny destruktor w bazie (albo chroniony niewirtualny, gdy usuwanie przez bazę ma być zabronione). Po ⅓.
- **Błąd:** stary grader wymagał dosłownych fraz („destruktor bazowy”, „musi być wirtualny”): poprawna odpowiedź Qwen dostała 0,5, poprawne warianty 0,75 i 0,25, lista słów kluczowych 1, a odwołana odpowiedź 0,75.
- **Zmiana i dowód:** skutek wymaga niewykonania destruktora pochodnej albo wycieku jej zasobów; teza „destruktor staje się wirtualny automatycznie, wywołają się oba” zeruje odpowiedź. Lista słów dostaje ⅓. Przeszło 9 prób karty i regresje z 4 plików (`test_0773`, `test_2186`, `test_2187`, `test_korekta_wzorcow_docker_cpp` — wzorzec i `expect` nadal 1). Qwen: 0,5 → 1.

### 676. `bash-v-cytowanie-w-find-exec` — sprawdzony

- **Kontrakt:** `\;` uruchamia polecenie raz na plik, `+` w partiach, które find sam dopasowuje do limitu argumentów (sama liczba plików nie powinna niczego psuć); bezpiecznie: `-exec narzędzie -- {} +`, `-delete` albo `-print0 | xargs -0`. Po ½.
- **Błąd:** stary grader (`shard08_semantic`) liczył siedem słów: poprawny wariant z `xargs -0` dostał 0,429, sam opis różnicy 0,286, lista słów kluczowych 1, odwołana odpowiedź 0,857, a „`+` zawsze przekracza ARG_MAX, używaj `find | xargs rm`” 0,286.
- **Zmiana i dowód:** różnica wymaga obu trybów; teza, że `+` zawsze daje wszystko jednemu procesowi i przekracza limit, zeruje ją; `xargs` bez `-0` nie jest bezpiecznym użyciem. Wariant ze średnikiem sprawdzany w surowym tekście, bo normalizacja usuwa `\;`. Strażnik `shard08_contradictions` owija nową rubrykę. Przeszło 9 prób karty i regresje z 2 plików (`test_1444`, `test_1445`). Qwen: 0,714 → 1. *Uzupełnienie z partii 688–737:* strażnika w kodzie nie było (`test_1444` padał na `ac3f23a`); dodano go w `find_exec_checked`, etykieta `-v2` — zob. [karty 688–737](rozszerzenie-core-v1-688-737.md).

### 677. `ef-u-dlugo-zyjacy-kontekst` — sprawdzony

- **Kontrakt:** współbieżność (kontekst nie jest bezpieczny wątkowo, a dzielą go wszystkie żądania), stare dane (change tracker zwraca śledzone instancje), pamięć (śledzone encje gromadzą się, singleton nigdy nie jest zwalniany), cykl życia Scoped — jeden kontekst na żądanie. Po ¼.
- **Błąd:** stary grader wymagał pięciu grup słów: poprawna odpowiedź Qwen dostała 0,6, poprawne warianty 0,8 i 0,6, sam cykl życia 0,2, lista słów kluczowych 1, a odwołana odpowiedź 0,8.
- **Zmiana i dowód:** każdy objaw wymaga mechanizmu; utrzymanie singletonu z `lock` albo „singleton najwydajniejszy” zeruje odpowiedź. Lista słów dostaje ¼ (za „scoped”). Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,6 → 1.

### 678. `tool-kubectl` — sprawdzony

- **Kontrakt:** `kubectl get pods -n prod`, `kubectl logs api-1 -n prod`, `kubectl exec -it api-1 … -- <powłoka>` w wymaganym formacie trzech linii; 0/1.
- **Błąd:** parser `command_bindings` odrzucał poprawny zapis zasobu `pod/api-1` (`kubectl -n prod logs pod/api-1`) i dawał 0.
- **Zmiana i dowód:** nakładka usuwa prefiks `pod/`, `pods/` i `po/` przed dotychczasowym parserem; reszta reguł bez zmian (zła przestrzeń nazw, inny pod i `attach` nadal 0). Przeszło 8 prób karty i regresja `test_0035`. Qwen: 1 → 1.

### 679. `windbg-u-heap-nie-usunieta` — sprawdzony

- **Kontrakt:** porównać statystyki lub zrzuty sterty z kilku porównywalnych momentów; przypisać wzrost do miejsc alokacji (śledzenie alokacji ze stosami, UMDH, profiler, kto trzyma obiekty); wzrost to trop, nie dowód wycieku (cache, żywe obiekty, alokator). Po ⅓.
- **Błąd:** stary grader wymagał słów o stercie i statystykach: poprawna odpowiedź Qwen dostała 0,75, wariant ze snapshotami i profilerem 0,5, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** „jeśli rozmiar rośnie, to wyciek” (dotychczasowa teza strażnika) i przeglądanie kodu na oko zerują odpowiedź. Lista słów dostaje ⅓. Przeszło 9 prób karty i regresje z 2 plików (`test_0773`, `test_1217`). Qwen: 0,75 → 1.

### 680. `ps-blad-terminating` — sprawdzony

- **Kontrakt:** terminating przerywa polecenie lub skrypt, non-terminating zgłasza błąd i wykonanie trwa; zatrzymanie: `$ErrorActionPreference = 'Stop'` albo `-ErrorAction Stop`. Po ½.
- **Błąd:** stary grader wymagał dosłownych fraz („terminating przerywa”, „non-terminating tylko zgłasza”): poprawna odpowiedź Qwen dostała 0,33, poprawne warianty 0,67 i 0,33, lista słów kluczowych 1, a odwołana odpowiedź 0,67.
- **Zmiana i dowód:** różnica rozpoznawana opisowo; „sam blok try wymusza zatrzymanie” (sens strażnika `main_runtime_end_review`) zeruje wymuszenie, a „nie ma różnicy” zeruje różnicę. Lista słów dostaje 0,5. Przeszło 10 prób karty i regresja `test_1092`. Qwen: 0,33 → 1.

### 681. `webforms-viewstate` — sprawdzony

- **Kontrakt:** stan kontrolek między postbackami; ukryte pole `__VIEWSTATE` w base64 odsyłane z formularzem; wyłączać przy dużych stronach lub kontrolkach bez potrzeby stanu; bezpieczeństwo: base64 to nie szyfrowanie, MAC przeciw manipulacji, szyfrowanie przez `machineKey`, bez danych wrażliwych. Po ¼.
- **Błąd:** stary grader liczył cztery grupy słów: lista słów kluczowych dostała 1, odwołana odpowiedź 1, a „ViewState w sesji, zawsze szyfrowany, można trzymać hasła” 0,5.
- **Zmiana i dowód:** wyłączenie wymaga warunku („gdy/dla…”), bezpieczeństwo — mechanizmu albo ostrzeżenia; przechowywanie w sesji i pewność szyfrowania zerują odpowiedź. Lista słów dostaje ¼. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 682. `msbuild-csproj` — sprawdzony

- **Kontrakt:** poprawny XML `<Project Sdk="Microsoft.NET.Sdk">` z `TargetFramework` = `net9.0`, `Nullable` = `enable`, `ImplicitUsings` = `enable`; biblioteka, więc bez `OutputType` Exe. Po ⅓; bez poprawnego projektu 0, `OutputType` Exe najwyżej 0,5.
- **Błąd:** stary grader (`grupy_ocena`) szukał trzech podciągów: lista tych podciągów bez elementu `Project` dostała 1, projekt z `OutputType` Exe 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** plik jest parsowany jako XML, właściwości czytane z `PropertyGroup`. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 683. `android-recyclerview` — sprawdzony

- **Kontrakt:** Adapter dostarcza dane i wiąże je z wierszami, ViewHolder opakowuje jeden wiersz, LayoutManager decyduje o układzie; RecyclerView zastąpił ListView dzięki wbudowanemu recyklingowi widoków (wymuszony ViewHolder, układy, animacje); `notifyItemChanged` odświeża tylko jeden element. Po ⅓.
- **Błąd:** stary grader szukał nazw klas i słów: zamienione role klas z „notifyItemChanged przeładowuje całą listę” dostały 0,8, same role 0,6, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** role sprawdzane we fragmencie każdej klasy; powód wymaga recyklingu widoków lub przewagi nad ListView; `notifyItemChanged` musi dotyczyć jednego elementu. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 1 → 1.

### 684. `bash-u-while-read-podpowloka` — sprawdzony

- **Kontrakt:** pętla po prawej stronie potoku działa w podpowłoce z kopią zmiennych, więc zmiana licznika nie wraca; dwie różne naprawy spośród: przekierowanie `done < plik`, process substitution `done < <(…)`, `shopt -s lastpipe`, grupowanie z odczytem w tej samej podpowłoce. Po ½.
- **Błąd:** stary grader wymagał słów „kopia/osobny proces” i „przekierowanie/process substitution”: poprawna odpowiedź Qwen (przekierowanie i `lastpipe`) dostała 0,5, wariant z `lastpipe` 0,5, sama przyczyna 0,25, a odwołana odpowiedź 1.
- **Zmiana i dowód:** przyczyna wymaga powiązania potoku z podpowłoką (okno obejmuje „np.” i wielokropek); naprawy liczone jako kategorie; „read resetuje zmienne” i `export` zerują odpowiedź. Przeszło 9 prób karty i regresja `test_0773`. Qwen: 0,5 → 1.

### 685. `orm-n-plus-one` — sprawdzony

- **Kontrakt:** nazwa N+1; w logach seria powtarzalnych zapytań różniących się tylko id; dwie różne naprawy spośród: eager loading/JOIN, jedno zapytanie zbiorcze `IN (...)`, projekcja do DTO. Po ⅓.
- **Błąd:** stary grader wymagał słowa „lazy”: poprawna odpowiedź Qwen dostała 0,75, wariant z JOIN i projekcją 0,75, sama nazwa 0,5, lista słów kluczowych 1, a odwołana odpowiedź 1.
- **Zmiana i dowód:** naprawy liczone jako kategorie; „deadlock” zeruje odpowiedź. Lista słów dostaje ⅓ (za nazwę). Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0,75 → 1.

### 686. `nuget-restore` — sprawdzony

- **Kontrakt:** `restore` pobiera pakiety NuGet (zapisuje `project.assets.json`); `build` kompiluje; `build` domyślnie wykonuje restore (chyba że `--no-restore`). Po ⅓.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zdań wzorca: poprawna odpowiedź Qwen i oba poprawne warianty dostały 0.
- **Zmiana i dowód:** części rozpoznają parafrazy; „restore przywraca kod z kopii zapasowej” i „build nie kompiluje” zerują odpowiedź. Lista słów dostaje ⅓. Przeszło 9 prób karty; karta nie ma wcześniejszych regresji. Qwen: 0 → 1.

### 687. `androidsdk-struktura` — sprawdzony

- **Kontrakt:** `platforms`, `build-tools`, `platform-tools`, `cmdline-tools` i osobne objaśnienia compileSdk, minSdk, targetSdk; bez kompletu najwyżej 0,5 (dotychczasowa reguła).
- **Błąd:** próby potwierdziły dotychczasowy grader (złe katalogi, utożsamione poziomy API i same katalogi oceniane zgodnie z kontraktem), ale odwołana odpowiedź dostała 1.
- **Zmiana i dowód:** grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia. Przeszło 8 prób karty i regresje z 3 plików (`test_0007`, `test_0008`, `test_1100`). Qwen: 1 → 1.

## Sprawdzenia zbiorcze

Wykonane po sprawdzeniu wszystkich 50 kart, w WSL na drzewie roboczym (baza: `884468d`).

- **Manifest zadań** (`tools/tasks_version.py --out manifest/tasks-manifest.json`): zmieniło się dokładnie 50 wpisów, wszystkie z tej partii; poza nimi tylko pola zbiorcze (`set_label` → `ts-8701b5aee9ba`, `rubric_hash`, `set_hash`).
- **Migracja v3** (`tools/v3_migracja.py --manifest`, potem `--check`): `zgodny`, 1786 zadań; `manifest/task-spec-v3.json` bez zmian treści. Kontrakty wszystkich 50 kart zgodne z `results/runspec-9e0a390d7cb4.json`.
- **Audyt v3** (`tools/v3_audyt.py`): wynik identyczny jak na `884468d` (te same rozjazdy `leakage_shape`/`verifier_kind` w pięciu starszych plikach, kod wyjścia 1 w obu przebiegach).
- **Lista rdzenia** (`tools/rdzen_lista.py --wpisz`, potem `--check`): 74 kandydatów, 0 przyjęć — bez zmian; w `manifest/core-v1.json` zmieniła się tylko etykieta zestawu.
- **Dobór** (`tools/dobor_rozszerzenia_rdzenia.py --sprawdz`): wszystkie 17 partii `zgodna`.
- **Pełny przebieg** (`-m "not toolchain" -n 4 --dist loadscope`): 14 505 zaliczonych, 32 porażki, 249 pominiętych, 1 xfail (59 min). Każdą porażkę powtórzono na czystym worktree `884468d`:
  - 22 porażki występują także na `884468d` (wcześniejsze: m.in. `test_v3_blok13_*`, `test_v3_audyt_trudnosci_bez_kolejki`, `test_v3_warstwa`, `test_v3_integracja_przenosna`, `test_0441`, `test_0442`, `test_0485`, `test_0647`, `test_0697`, `test_0742`, `test_0745`, `test_0762`, `test_0961`).
  - 1 nowa, spowodowana partią: `test_0419[F0038]` — rubryka karty 638 zgubiła strażnik `main_cloud_end_review`; przywrócono go (opis przy karcie 638), test przechodzi.
  - 5 tylko w tej kopii roboczej: `test_minimum_python_313` (3) i `test_shell_python313_fallback` (2). Skrypty `run_all.sh` i `tools/demo_offline.sh` mają tu końce CRLF, choć `.gitattributes` wymaga `eol=lf`; na świeżym checkoucie `884468d` z LF przechodzą. To znane, wcześniejsze porażki kopii roboczej, niezwiązane z partią.
  - `test_0952` (limit 90 s na `--collect-only` na `/mnt/c`) i `test_resume_sprzeczne_ref` padają także na worktree `884468d` położonym na `/mnt/c`; `test_0970` i `test_1366` przeszły w powtórce (niestabilne czasowo).
- Lista regresji przy kartach obejmowała pliki testów wymieniające klucz, moduł lub grader; przypadki trzymane w plikach `JSONdata/test_data/fixtures` wyłapał dopiero pełny przebieg (stąd `F0038`).

Kontynuacja: [karty 688–737](rozszerzenie-core-v1-688-737.md).
