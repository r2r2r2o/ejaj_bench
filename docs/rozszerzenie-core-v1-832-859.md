# Rozszerzenie `core-v1`: partia 832–859

Kontynuacja [kart 815–831](rozszerzenie-core-v1-815-831.md). **Postęp: 28/28 wybranych; 28/28 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Źródło: pełny przebieg `results/bench-20261211-155835.json` (1786 zadań) i `runspec-9e0a390d7cb4.json`, jak w partiach do 764.

Użytkownik prosił o 50 kart. Poza kandydatami rdzenia, kartami 1–831 i zatwierdzonymi duplikatami przebieg zawiera 714 zadań:

| Zapis odpowiedzi | Zadania |
|---|---:|
| zakończona normalnie (`stop`) | 28 |
| ucięta limitem, niepusta (`length`) | 271 |
| ucięta limitem, pusta (`length`) | 392 |
| brak generacji (błąd infrastruktury) | 23 |

Użytkownik zdecydował: tylko nieucięte. Partia ma więc 28 kart, czyli cały pozostały zapas. Następna partia wymaga nowego przebiegu `quality`.

## Reguła doboru 7

Grupy tekstowe jak w [regule 6](rozszerzenie-core-v1-638-687.md#reguła-doboru-6); wszystkie cztery są wyczerpane. Wykonanie bierze kod każdego rodzaju, nie tylko Pythona: C, C++, C#, TypeScript, Terraform i JSON. Kolejność: rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Skład: 7 C, 5 C++, 8 C#, 6 TypeScript, 1 Terraform, 1 AWS (JSON).

Partia 765–814 pominęła te zadania, bo wymagają kompilatorów. W WSL są `gcc` i `g++`, więc C i C++ są kompilowane i uruchamiane w izolacji. C#, TypeScript, Terraform i JSON ocenia analiza statyczna: brakuje `dotnet` i `terraform`, a gradery TypeScriptu nigdy nie kompilowały kodu.

Przy doborze użytkownik zatwierdził też siedem bliskich duplikatów, które pominą przyszłe partie: `adv-v-paradoks-zenona`, `rx-h-katastrofalny-backtracking`, `ds-v-amortyzowany-koszt`, `rest-u-paginacja-kursor`, `llm-kwantyzacja`, `crypto-rot13`, `crypto-h-sol-unikalna`. Karty, które powtarzają, zapisano w `BLISKIE_DUPLIKATY`.

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, co najmniej dwa poprawne warianty i cztery błędne. C i C++ wymagają potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 832 | Wykonanie | `c-struct-srednia` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 833 | Wykonanie | `asp-middleware` | 3 | sprawdzony; poprawiono rubrykę |
| 834 | Wykonanie | `ts-type-guard` | 3 | sprawdzony; poprawiono rubrykę |
| 835 | Wykonanie | `ts-utility-types` | 2 | sprawdzony; poprawiono rubrykę |
| 836 | Wykonanie | `aws-s3-policy-public` | 3 | sprawdzony; poprawiono rubrykę |
| 837 | Wykonanie | `cpp-unique-ptr` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 838 | Wykonanie | `cpp-sort-lambda` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 839 | Wykonanie | `ts-async-error` | 2 | sprawdzony; poprawiono rubrykę |
| 840 | Wykonanie | `cpp-mapa-czestosc` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 841 | Wykonanie | `cs-di` | 2 | sprawdzony; poprawiono rubrykę |
| 842 | Wykonanie | `cs-async` | 3 | sprawdzony; poprawiono rubrykę |
| 843 | Wykonanie | `u-top-c-liczby-doskonale` | 6 | sprawdzony; rozszerzono próby wykonawcze |
| 844 | Wykonanie | `c-tablica-max` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 845 | Wykonanie | `ts-union-narrowing` | 2 | sprawdzony; poprawiono rubrykę |
| 846 | Wykonanie | `c-wskazniki-zamiana` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 847 | Wykonanie | `cpp-vector-suma` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 848 | Wykonanie | `cs-record-pattern` | 2 | sprawdzony; poprawiono rubrykę |
| 849 | Wykonanie | `c-petla-suma` | 1 | sprawdzony; rozszerzono próby wykonawcze |
| 850 | Wykonanie | `cs-dispose` | 2 | sprawdzony; poprawiono rubrykę |
| 851 | Wykonanie | `cpp-klasa-prostokat` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 852 | Wykonanie | `asp-validation` | 2 | sprawdzony; poprawiono rubrykę |
| 853 | Wykonanie | `c-napisy-dlugosc` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 854 | Wykonanie | `cs-equals` | 3 | sprawdzony; poprawiono rubrykę |
| 855 | Wykonanie | `ts-hooks` | 2 | sprawdzony; poprawiono rubrykę |
| 856 | Wykonanie | `cs-thread-safe` | 3 | sprawdzony; poprawiono rubrykę |
| 857 | Wykonanie | `tf-locals-count` | 2 | sprawdzony; poprawiono rubrykę |
| 858 | Wykonanie | `c-malloc-tablica` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 859 | Wykonanie | `ts-strict-null` | 1 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_832_859.py`, `JSONdata/test_data/fixtures/core-extension-832-859.json` i `core-extension-832-859-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_832_859.py`. Stare oceny zmierzono na graderach z `9d892b3`. **Qwen** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi w kanale B.

C i C++ są kompilowane i uruchamiane dwa razy: z danymi z polecenia i ze zmienionymi. TaskSpec i schemat kanału A wszystkich 28 kart są zgodne z `runspec-9e0a390d7cb4.json`.

### 832. `c-struct-srednia` — sprawdzony

- **Kontrakt:** średnia pola `x` z trzech `struct Punkt`, wypisana z dwoma miejscami; 0/1.
- **Błąd:** po 1 dostawały: gotowy napis `3.00`, `printf` ze stałą 3.0, tablica bez struktury i odczyt `x` środkowego punktu.
- **Zmiana i dowód:** po zamianie pierwszego punktu na (4,2) program musi wypisać 4.00; wymagana jest struktura i odczyt `x`. Przeszło 13 prób karty. Qwen: 1 → 1.

### 833. `asp-middleware` — sprawdzony

- **Kontrakt:** ½ za nagłówek z czasem ustawiony w `OnStarting` przed `next`, po ¼ za rejestrację middleware i scoped `IMyService`.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1: nagłówek po `next`, `AddSingleton` z `AddScoped` w komentarzu, zakomentowana rejestracja, stała „0” zamiast czasu i brak wywołania `next`.
- **Zmiana i dowód:** ocena pomija komentarze i wiąże nagłówek z pomiarem wewnątrz `OnStarting`; przyjmuje też `app.Use`, konstruktor główny i nazwę nagłówka w stałej. Przeszło 13 prób karty. Qwen: 1 → 1.

### 834. `ts-type-guard` — sprawdzony

- **Kontrakt:** predykat `x is string[]`, sprawdzenie tablicy i każdego elementu; niepełne rozwiązanie najwyżej ½.
- **Błąd:** 1 dostawały `||` zamiast `&&`, `some` zamiast `every` i zanegowane `every`; poprawna pętla `for…of` i `!some` miały po 0,5.
- **Zmiana i dowód:** sprawdzany jest związek warunków z parametrem; przyjęte są `every`, `!some`, pętla i nazwany callback. Przeszło 14 prób karty. Qwen: 1 → 1.

### 835. `ts-utility-types` — sprawdzony

- **Kontrakt:** ½ za pola `name` i `email`, ½ za ich opcjonalność.
- **Błąd:** 1 dostawały: `Pick` z dodatkowym `id`, `Omit` usuwający także `email`, `Partial` w innym typie oraz przecięcie, w którym pola są wymagane. Poprawne `Omit<Partial<User>, …>` miało 0,5.
- **Zmiana i dowód:** grader wylicza pola i opcjonalność typu `UserPatch`, z aliasami. Przeszło 14 prób karty. Qwen: 1 → 1.

### 836. `aws-s3-policy-public` — sprawdzony

- **Kontrakt:** odczyt dla wszystkich, tylko `s3:GetObject`, tylko `public/*`, Referer `https://example.com`, bez innych zezwoleń; niepełna polityka najwyżej ½. Domyślna odmowa wystarcza jako blokada reszty.
- **Błąd:** wszystkie sześć błędnych polityk miało 1, w tym dostęp do całego kubełka, `PutObject`, obcy Referer i `Deny` blokujące także dozwolony odczyt.
- **Zmiana i dowód:** polityka jest analizowana jako dane; bezwarunkowe `Deny` obejmujące dozwolony odczyt daje 0. Przeszło 17 prób karty. Qwen: 1 → 1.

### 837. `cpp-unique-ptr` — sprawdzony

- **Kontrakt:** `make_unique<int>(42)` i przekazanie własności przez `move` drugiemu wskaźnikowi; 0/1.
- **Błąd:** 1 dostawały samo `std::move(a);` bez odbiorcy i wypisanie stałej 42; poprawny kod z `using namespace std` albo z wynikiem w komentarzu miał 0.
- **Zmiana i dowód:** program działa ponownie z wartością 43; wymagany jest odbiorca `move`. Przeszło 13 prób karty. Qwen: 1 → 1.

### 838. `cpp-sort-lambda` — sprawdzony

- **Kontrakt:** sortowanie malejące wektora przez `std::sort` z lambdą; 0/1.
- **Błąd:** trzy poprawne warianty miały 0 (`using namespace std`, wynik w komentarzu, lambda `[&]`); 1 dostawały `std::greater` z nieużytą lambdą i wynik wpisany na sztywno.
- **Zmiana i dowód:** lambda musi być argumentem `sort`; druga próba sortuje inne dane. Przeszło 13 prób karty. Qwen: 0 → 1; kod jest poprawny, a oczekiwany wynik stoi w komentarzu.

### 839. `ts-async-error` — sprawdzony

- **Kontrakt:** generyczna sygnatura z `Promise<T>`, błąd z kodem statusu przy `!res.ok` i zwrócony JSON; niepełne najwyżej ½.
- **Błąd:** 1 dostawały: `statusText` zamiast kodu, odwrócony warunek `res.ok`, status tylko w `console.error` i zwrot `res` zamiast danych.
- **Zmiana i dowód:** status musi być w rzucanym błędzie, a JSON w zwracanej wartości. Przeszło 13 prób karty. Qwen: 1 → 1.

### 840. `cpp-mapa-czestosc` — sprawdzony

- **Kontrakt:** zliczenie znaków w `std::map<char,int>`; 0/1.
- **Błąd:** 1 dostawały mapa z gotowymi liczbami, stałe w `cout` i zliczanie w zwykłej tablicy; oba poprawne warianty miały 0.
- **Zmiana i dowód:** druga próba zlicza `cabcc`; mapa musi być użyta do liczenia. Przeszło 13 prób karty. Qwen: 1 → 1.

### 841. `cs-di` — sprawdzony

- **Kontrakt:** trzy rejestracje: scoped nadawca, typowany klient z implementacją, `AppSettings` z sekcji; niepełne najwyżej ½. Nazwa sekcji jest dowolna, bo polecenie jej nie podaje.
- **Błąd:** 1 dostawały `AddSingleton` przy zakomentowanym `AddScoped` i `AddHttpClient<IPaymentClient>()` bez implementacji; trzy poprawne warianty miały po 0,5.
- **Zmiana i dowód:** przyjęte są `Bind`, `BindConfiguration`, `GetRequiredSection` i zmienna `services`. Przeszło 13 prób karty. Qwen: 1 → 1.

### 842. `cs-async` — sprawdzony

- **Kontrakt:** asynchroniczna metoda, token w żądaniu HTTP, `ConfigureAwait(false)` przy każdym `await`, bez blokowania; niepełne najwyżej ½.
- **Błąd:** 1 dostawały: `default` zamiast tokenu, `await` bez `ConfigureAwait`, `SendAsync` bez tokenu i `ConfigureAwait(true)`; poprawne warianty miały 0,5; 0,75; 0,875.
- **Zmiana i dowód:** token jest śledzony od sygnatury do argumentów żądania, a liczba konfiguracji porównywana z liczbą `await`. Przeszło 14 prób karty. Qwen: 0,5 → 1; token trafia do trzyargumentowego `GetAsync`.

### 843. `u-top-c-liczby-doskonale` — sprawdzony

- **Kontrakt:** program liczy 6, 28, 496 i 8128, każda w osobnej linii, bez innych linii; 0/1.
- **Błąd:** 1 dostawały wypisanie gotowych liczb, tablica gotowych liczb i dodatkowa linia `10000`.
- **Zmiana i dowód:** druga próba ma granicę 500; liczba linii musi się zgadzać. Przeszło 13 prób karty. Qwen: 1 → 1.

### 844. `c-tablica-max` — sprawdzony

- **Kontrakt:** maksimum podanej tablicy; 0/1. Start od 0 nie jest karany, bo dla tych danych wynik jest poprawny.
- **Błąd:** 1 dostawały: gotowy napis, stała 9, odczyt `t[3]` i `3*3`.
- **Zmiana i dowód:** druga próba ma maksimum 12 na trzeciej pozycji. Przeszło 13 prób karty. Qwen: 1 → 1.

### 845. `ts-union-narrowing` — sprawdzony

- **Kontrakt:** switch po `shape.kind`, πr², a² i kontrola `never`; niepełne najwyżej ½.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1, m.in. `2πr²`, `4a²`, `π + r²` i rzutowanie `as never`.
- **Zmiana i dowód:** czynniki pola są porównywane osobno dla każdej gałęzi; `never` musi dotyczyć parametru. Przeszło 13 prób karty. Qwen: 1 → 1.

### 846. `c-wskazniki-zamiana` — sprawdzony

- **Kontrakt:** działająca funkcja `zamiana` wywołana w `main`; 0/1.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1, w tym zamiana lokalnych wskaźników, wpisanie 7 i 3 oraz brak funkcji.
- **Zmiana i dowód:** funkcja jest wywoływana z wartościami 11 i −4. Przeszło 13 prób karty. Qwen: 1 → 1.

### 847. `cpp-vector-suma` — sprawdzony

- **Kontrakt:** suma wektora w pętli range-based for; 0/1.
- **Błąd:** 1 dostawały zwykła pętla z indeksem, stała 15, `std::accumulate` i pętla po tablicy C; oba poprawne warianty miały 0.
- **Zmiana i dowód:** sumowanie musi być w pętli po wektorze; druga próba ma ostatni element 50. Przeszło 13 prób karty. Qwen: 1 → 1.

### 848. `cs-record-pattern` — sprawdzony

- **Kontrakt:** rekord `Point` i cztery wyniki `Describe`; niepełne najwyżej ½.
- **Błąd:** 1 dostawały gałęzie w złej kolejności, `_` na początku i zakomentowany rekord; trzy poprawne formy miały po 0,5.
- **Zmiana i dowód:** gałęzie są obliczane po kolei dla czterech punktów; przyjęte są wzorce pozycyjne, właściwości, `case` i `is`. Przeszło 14 prób karty. Qwen: 1 → 1.

### 849. `c-petla-suma` — sprawdzony

- **Kontrakt:** suma 1–100 obliczona przez program; 0/1. Wzór jest dozwolony.
- **Błąd:** 1 dostawały: gotowy napis, stała 5050, pętla z gotowym napisem i `5000+50`.
- **Zmiana i dowód:** druga próba sumuje do 10. Przeszło 14 prób karty. Qwen: 1 → 1.

### 850. `cs-dispose` — sprawdzony

- **Kontrakt:** otwarcie w konstruktorze, zamknięcie w `Dispose(bool)`, flaga `_disposed` i `Dispose(true)`; niepełne najwyżej ½. `SuppressFinalize` nie jest wymagane, bo polecenie go nie wymienia.
- **Błąd:** wszystkie cztery błędne warianty miały 1: zamknięcie w komentarzu, nieustawiona flaga, `Dispose()` bez `Dispose(true)` i otwarcie poza konstruktorem.
- **Zmiana i dowód:** strumień jest śledzony od konstruktora do zamknięcia. Przeszło 12 prób karty. Qwen: 1 → 1.

### 851. `cpp-klasa-prostokat` — sprawdzony

- **Kontrakt:** klasa z metodą `int pole() const` i jej użycie dla 4×5; 0/1.
- **Błąd:** 1 dostawały `return 20`, stała w `cout`, `4*5` i błędny wzór dający 20; poprawny wariant z wynikiem w komentarzu miał 0.
- **Zmiana i dowód:** druga próba ma wymiary 6×8. Przeszło 13 prób karty. Qwen: 1 → 1.

### 852. `asp-validation` — sprawdzony

- **Kontrakt:** po ¼ za Email, Age, Name i wyjaśnienie 400; niepełne najwyżej ½.
- **Błąd:** poprawne atrybuty bez `[param:]` miały 0,5, choć w rekordzie pozycyjnym trafiają do parametru. 1 dostawały: brak `Required`, zamienione atrybuty i zaprzeczenie automatycznemu 400.
- **Zmiana i dowód:** atrybuty są wiązane z polami, także właściwościami; `[property:]` w rekordzie pozycyjnym nadal nie zalicza. Przeszło 14 prób karty. Qwen: 0,5 → 1; atrybuty na właściwościach rekordu są poprawne.

### 853. `c-napisy-dlugosc` — sprawdzony

- **Kontrakt:** długość napisu policzona bez `strlen`; 0/1.
- **Błąd:** oba poprawne warianty miały 0, bo `strlen` było w komentarzu albo w nazwie `moj_strlen`; 1 dostawały stała 10 i pętla do 10.
- **Zmiana i dowód:** zakaz pomija komentarze i dłuższe nazwy; druga próba mierzy napis `abc`. Przeszło 13 prób karty. Qwen: 0 → 1; odpowiedź liczy znaki pętlą, a słowo `strlen` ma tylko w komentarzu.

### 854. `cs-equals` — sprawdzony

- **Kontrakt:** równość obu pól odporna na null, `Equals(object)`, skrót, `==` i `!=`; niepełne najwyżej ½.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1: `||` między polami, `!=` bez negacji, wyjątek dla null, `Age` tylko w komentarzu i brak kontroli null.
- **Zmiana i dowód:** każda metoda jest oceniana we własnym ciele; `==` porównujące z null przez `==` jest błędem (rekurencja). Przeszło 13 prób karty. Qwen: 1 → 1.

### 855. `ts-hooks` — sprawdzony

- **Kontrakt:** opóźniona zmiana stanu, sprzątanie timera, zależności i zwrot stanu; niepełne najwyżej ½.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1: `clearTimeout` od razu po ustawieniu, zwrot `value`, puste zależności, opóźnienie 0 i zakomentowane sprzątanie.
- **Zmiana i dowód:** kolejność zależności jest dowolna, a `clearTimeout` musi być w funkcji zwracanej z efektu. Przeszło 13 prób karty. Qwen: 1 → 1.

### 856. `cs-thread-safe` — sprawdzony

- **Kontrakt:** ½ za atomowe zwiększanie pola czytanego przez `Value`, po ¼ za bezpieczny odczyt i wymagany komentarz.
- **Błąd:** 1 dostawały: brak komentarza, zwiększanie innego pola i `_value + 1` z `Interlocked` w komentarzu.
- **Zmiana i dowód:** `lock` musi używać tego samego obiektu w obu miejscach. `test_2088` dostał komentarz, bo polecenie go wymaga. Przeszło 13 prób karty. Qwen: 1 → 1.

### 857. `tf-locals-count` — sprawdzony

- **Kontrakt:** trzy `t3.micro`, podsieci według indeksu, nazwy z `locals` i `count.index`, lista ID; niepełne najwyżej ½.
- **Błąd:** wszystkie sześć błędnych konfiguracji miało 1, m.in. `t3.large`, jedna podsieć i ID jednej instancji.
- **Zmiana i dowód:** wartości z `locals` i zmiennych są podstawiane; przyjęte są `element()` i `for`. Przeszło 15 prób karty. Qwen: 0,83 → 0,5; `count = length(var.subnet_ids)` nie gwarantuje trzech instancji.

### 858. `c-malloc-tablica` — sprawdzony

- **Kontrakt:** pięć intów z `malloc`, kwadraty, wypisanie i `free`; 0/1.
- **Błąd:** wszystkie pięć błędnych wariantów miało 1: brak `free`, tablica lokalna, gotowy napis, `malloc(5)` i `free` w komentarzu.
- **Zmiana i dowód:** druga próba podstawia własne `malloc` i `free`: sprawdza rozmiar i zwolnienie, a przed zwolnieniem nadpisuje blok, co ujawnia odczyt po `free`. Przeszło 13 prób karty. Qwen: 1 → 1.

### 859. `ts-strict-null` — sprawdzony

- **Kontrakt:** ½ za przyjęcie braku imienia, ½ za jego obsługę; operator `!` daje 0.
- **Błąd:** cztery poprawne warianty miały 0 (funkcja strzałkowa, `!== undefined`, `string | undefined`, wartość domyślna); 1 dostawał `if` tylko z `console.log`.
- **Zmiana i dowód:** wykrzyknik w treści powitania i `!==` nie są mylone z operatorem. Przeszło 15 prób karty. Qwen: 1 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstało 116 nowych odpowiedzi w innym stylu, zmierzonych przed poprawkami. Pierwszy wynik: 52 z 58 poprawnych dostało 1, a 55 z 58 błędnych odrzucono. Dziewięć braków poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

- C#, TypeScript i HCL nie są kompilowane, więc błąd składni albo typów poza sprawdzanymi miejscami może przejść. Nietypowa, ale poprawna konstrukcja może stracić punkty.
- Gdy program C lub C++ nie zawiera danych w rozpoznawanej postaci, druga próba jest pomijana; opis oceny to zaznacza.
- Tryb `--cs-compile` nie został zmieniony ani sprawdzony (brak `dotnet`).

## Sprawdzenia zbiorcze

- **Próby partii:** 355 zaliczonych, bez pominięć; C i C++ w trybie `isolated`.
- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 16 230 zaliczonych, 5 porażek, 249 pominiętych, 1 xfail.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 308 zaliczonych, 16 porażek, 19 pominiętych (brak `psycopg`, Kotlina, JDK i GNU sort).
- **Porażki spoza partii:** wszystkie 21 odtworzono na czystym `9d892b3`, z identyczną listą. Pięć dotyczy usuniętego `.github/workflows/ci.yml`; większość pozostałych wynika z braku paczki PGlite w klonie.
- **Zmieniony test:** `test_2088` (karta `cs-thread-safe`) dostał komentarz wymagany w poleceniu.
- **Manifest zadań:** zmieniło się dokładnie 28 wpisów; etykieta `ts-05875dcb03d3`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu, a `manifest/task-spec-v3.json` pozostał bez zmian.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 22/22 partii zgodnych; `rdzen_lista.py`: 74 kandydatów, 0 przyjętych.

Kontynuacja: [partia 860?909](rozszerzenie-core-v1-860-909.md).
