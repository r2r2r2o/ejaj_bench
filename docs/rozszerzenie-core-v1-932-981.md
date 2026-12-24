# Rozszerzenie `core-v1`: partia 932–981

Kontynuacja [kart 910–931](rozszerzenie-core-v1-910-931.md). **Postęp: 50/50 wybranych; 50/50 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Poza kandydatami rdzenia, kartami 1–931 i zatwierdzonymi duplikatami rejestr ma 604 zadania. W przebiegu `bench-20261211-155835.json` 581 z nich skończyło się ucięciem (`length`), a 23 nie miały generacji (Java, Kotlin i PostgreSQL, bez narzędzi w izolacji). Partia obejmuje zadania z uciętą wcześniej odpowiedzią. Ucięte odpowiedzi nie są używane: te zadania dostały nową generację.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją, z klonu `f01d08a`. Ustawienia jak w partii 860–909: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Przed generacją wyznaczono według reguły 8 75 zadań (50 miejsc i rezerwy), na podstawie rejestru i poleceń.

Wynik: `results/core-v1-932-981/bench-20261224-003829.json` i `runspec-3804e83e4a1c.json`. 73 z 75 odpowiedzi mają zakończenie `stop`, wszystkie 75 ma ocenę `scored`. Dwie znowu ucięło na limicie zadania: `olap-u-grupowanie-sets-macierz` (1212 tokenów) i `soap-pulapka-document-literal` (1062). Nie weszły do puli; miejsce drugiej zajęła rezerwa `soap-v-ponowienie-a-efekt`.

## Reguła doboru 8

`dobor_rozszerzenia_rdzenia.py --nastepna 10` na powyższym przebiegu. Grupy tekstowe jak w [regule 7](rozszerzenie-core-v1-832-859.md#reguła-doboru-7). Wykonanie bierze dodatkowo `sql`: z rodzajów reguły 7 zostało 5 zadań, a SQL działa w izolacji i należał do tej grupy w regule 1. To decyzja autora partii, potwierdzona przez użytkownika.

Każda grupa wypełniła 10 miejsc. Dziedziny wyczerpane w grupie oddały miejsca następnym: Liczby mają kryptografię, OLAP i Power BI, a Język LLM, programowanie, Linux i Git. W Wykonaniu jest 6 zadań SQL oraz TypeScript, C++, Python i polityka IAM. Po tej partii zostają w nim dwa zadania: `c-hello-args` i duplikat SQL.

Siedem zadań uznano za bliskie duplikaty po porównaniu samych poleceń, przed odczytaniem odpowiedzi. To decyzje autora, potwierdzone przez użytkownika:

- `sqlite-h-wspolbiezny-dostep` → `sqlite-v-wsad-bulk`: najnowszy wpis w grupie, przy remisie większe `id`.
- `pbi-v-dax-ignorowanie-filtru` i `olap-u-współczynnik-u-dynamiczny` → `pbi-pulapka-dax-filtr`: udział równy zawsze 100%.
- `olap-u-grupowanie-sets-macierz` → `olap-h-grupowanie-sets`: sumy po dwóch wymiarach i razem.
- `llm-u-zanieczyszczenie-testu` → `llm-ewaluacja`: zawyżone wyniki testów i przeciwdziałanie.
- `anom-u-dane-ktorych-nikt-nie-zmierzyl` → `anom-u-dwie-metryki-przeciwne`: wszystkie metryki w normie, a klienci zgłaszają brak zamówień.
- `adv-e-kwadrat-trojkat` → `adv-b-pies-kot`: opis obiektu o sprzecznych cechach.

Najbliższe pary, które zostały: 939 i 887 (token: szersze polecenie z kosztem i relacją do znaków), 957 i 516 (relacje w Power BI), 958 i 861 (paradoks kłamcy), 971 i 70 (suma cyfr 2^1000 w C++ i w Pythonie).

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne. Powstały przed odczytaniem odpowiedzi Mistrala, a dla 49 kart także przed graderem (próby i grader karty 970 powstały razem, po wymianie zadania). SQL, Python, C++ i Git wymagają potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 932 | Liczby | `kryptografia-h-nonce-raz-uzyty` | 4 | sprawdzony; poprawiono rubrykę |
| 933 | Logika | `fil-u-hume-gilotyna` | 6 | sprawdzony; poprawiono rubrykę |
| 934 | Język | `llm-json-out` | 2 | sprawdzony; poprawiono rubrykę |
| 935 | Struktury | `ds-h-kopiec-indeksy` | 4 | sprawdzony; poprawiono rubrykę |
| 936 | Wykonanie | `sqlite-h-klucz-obcy-wylaczony` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 937 | Liczby | `crypto-h-ten-sam-klucz` | 4 | sprawdzony; poprawiono rubrykę |
| 938 | Logika | `adv-m-pierwiastek-ujemny` | 3 | sprawdzony; poprawiono rubrykę |
| 939 | Język | `llm-tokenizacja` | 1 | sprawdzony; poprawiono rubrykę |
| 940 | Struktury | `soap-u-uwierzytelnianie-miedzy-systemami` | 6 | sprawdzony; poprawiono rubrykę |
| 941 | Wykonanie | `sqlite-v-dane-na-dysku` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 942 | Liczby | `crypto-vigenere` | 2 | sprawdzony; poprawiono rubrykę |
| 943 | Logika | `anom-h-okno-uszrednia-skok` | 4 | sprawdzony; poprawiono rubrykę |
| 944 | Język | `prog-git` | 2 | sprawdzony; poprawiono rubrykę |
| 945 | Struktury | `rest-status-codes` | 2 | sprawdzony; poprawiono rubrykę |
| 946 | Wykonanie | `sqlite-h-typ-kolumny` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 947 | Liczby | `crypto-u-porownanie-stale` | 6 | sprawdzony; poprawiono rubrykę |
| 948 | Logika | `fil-v-problem-zla` | 5 | sprawdzony; poprawiono rubrykę |
| 949 | Język | `linux-dysk` | 1 | sprawdzony; poprawiono rubrykę |
| 950 | Struktury | `ds-u-persystencja-struktur` | 6 | sprawdzony; poprawiono rubrykę |
| 951 | Wykonanie | `u-top-sql-mediana` | 6 | sprawdzony; bez zmian w graderze |
| 952 | Liczby | `olap-v-filtr-przed-agregacja` | 5 | sprawdzony; poprawiono rubrykę |
| 953 | Logika | `adv-v-autorytet-falszywy` | 5 | sprawdzony; poprawiono rubrykę |
| 954 | Język | `git-real-przygotowanie-pr` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 955 | Struktury | `soap-h-koperta-blad` | 4 | sprawdzony; poprawiono rubrykę |
| 956 | Wykonanie | `sqlite-v-wsad-bulk` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 957 | Liczby | `pbi-h-relacja-nieaktywna` | 4 | sprawdzony; poprawiono rubrykę |
| 958 | Logika | `adv-u-paradoks-klamcy-zlozony` | 6 | sprawdzony; poprawiono rubrykę |
| 959 | Język | `prog-u-bariera-pamieci` | 6 | sprawdzony; poprawiono rubrykę |
| 960 | Struktury | `rest-u-rate-limit-budzet` | 6 | sprawdzony; poprawiono rubrykę |
| 961 | Wykonanie | `v-top-sql-topn-grup` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 962 | Liczby | `olap-h-grupowanie-sets` | 4 | sprawdzony; poprawiono rubrykę |
| 963 | Logika | `adv-e-proton-wiekszy` | 2 | sprawdzony; poprawiono rubrykę |
| 964 | Język | `linux-u-jadro-pamiec-swap` | 6 | sprawdzony; poprawiono rubrykę |
| 965 | Struktury | `ds-v-drzewo-przedzialowe` | 5 | sprawdzony; poprawiono rubrykę |
| 966 | Wykonanie | `ts-generics` | 2 | sprawdzony; poprawiono rubrykę |
| 967 | Liczby | `pbi-v-filtry-strony` | 5 | sprawdzony; poprawiono rubrykę |
| 968 | Logika | `adv-m-nieograniczony-worek` | 3 | sprawdzony; poprawiono rubrykę |
| 969 | Język | `git-rebase-interactive` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 970 | Struktury | `soap-v-ponowienie-a-efekt` | 5 | sprawdzony; poprawiono rubrykę |
| 971 | Wykonanie | `u-top-cpp-bigint-suma` | 6 | sprawdzony; rozszerzono próby wykonawcze |
| 972 | Liczby | `olap-h-wymiar-powolnie-zmienny` | 4 | sprawdzony; poprawiono rubrykę |
| 973 | Logika | `adv-v-statystyka-niemozliwa` | 5 | sprawdzony; poprawiono rubrykę |
| 974 | Język | `prog-h-wyszukiwanie-binarne-zla-granica` | 4 | sprawdzony; poprawiono rubrykę |
| 975 | Struktury | `rest-v-412` | 5 | sprawdzony; poprawiono rubrykę |
| 976 | Wykonanie | `csv-parser` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 977 | Liczby | `pbi-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 978 | Logika | `alg-v-heap-k-ty` | 5 | sprawdzony; poprawiono rubrykę |
| 979 | Język | `linux-v-inode-wyczerpanie` | 5 | sprawdzony; poprawiono rubrykę |
| 980 | Struktury | `ds-kolejka-cykliczna` | 4 | sprawdzony; poprawiono rubrykę |
| 981 | Wykonanie | `aws-iam-least-privilege` | 2 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_932_981.py`, `JSONdata/test_data/fixtures/core-extension-932-981.json` i `core-extension-932-981-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_932_981.py`; dodatkowe dane SQL i Pythona są w plikach zadań.

**Stary grader** to oceny z `f01d08a`: najpierw dwie próby autora i dwie kontrolne (poprawne), potem cztery i dwie (błędne). Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (SQL, Python i C++: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 932. `kryptografia-h-nonce-raz-uzyty` — sprawdzony

- **Kontrakt:** po ½ za powtórzony strumień klucza (XOR tekstów) i za to, w czym jest gorzej niż w CBC.
- **Stary grader:** poprawne 0,25; 0,5; 0,5; 0,5; błędne 0; 0,75; 0,25; 0; 0; 0.
- **Zmiana i dowód:** brak zakazu powtarzania nonce nie obniża oceny, bo polecenie o niego nie pyta; teza o równie złych trybach nie zalicza porównania. Mistral: 0,5 → 1.

### 933. `fil-u-hume-gilotyna` — sprawdzony

- **Kontrakt:** po ½ za rozróżnienie faktu i normy oraz za brakujące przejście (przesłanka wartościująca).
- **Stary grader:** poprawne 0,4; 0,4; 0,2; 0; błędne 0; 0; 0,6; 0; 0,2; 0.
- **Zmiana i dowód:** słowa „gilotyna” i „przeskok” nie są wymagane. Mistral: 0,6 → 1; jedno zdanie ma odwrócony szyk („faktów nie można wyprowadzić z powinności”), ale reszta wyjaśnia to poprawnie.

### 934. `llm-json-out` — sprawdzony

- **Kontrakt:** trzy różne techniki, każda w osobnym wierszu, pierwsza z gwarancją; braki najwyżej 0,6.
- **Stary grader:** poprawne 0,6; 1; 0; 0,33; błędne 0,33; 0,6; 0; 0,33; 0,33; 0,33.
- **Zmiana i dowód:** grupy technik są szersze (zastępczy obiekt przy błędzie, wywołanie narzędzi, naprawa składni); prośba w prompcie nie może być pierwsza. Mistral: 0,33 → 1.

### 935. `ds-h-kopiec-indeksy` — sprawdzony

- **Kontrakt:** po ⅓ za pomylone numeracje, zgodny zestaw wzorów i sposób utrwalenia reguły.
- **Stary grader:** poprawne 1; 0,5; 0,5; 0,5; błędne 0; 1; 1; 0; 0,25; 0,75.
- **Zmiana i dowód:** wzory są sprawdzane razem z numeracją: 2i i 2i+1 przy korzeniu 0 nie zaliczają. Zachowano dotychczasową osłonę sprzeczności. Mistral: 1 → 1.

### 936. `sqlite-h-klucz-obcy-wylaczony` — sprawdzony

- **Kontrakt:** właściwe `id`, rosnąco; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 1; 1; 0; 1.
- **Zmiana i dowód:** kolejność nie była sprawdzana, a dane miały jedną sierotę. Doszedł drugi zbiór z trzema sierotami w odwrotnej kolejności. Mistral: 1 → 1.

### 937. `crypto-h-ten-sam-klucz` — sprawdzony

- **Kontrakt:** po ⅓ za powód, role przy szyfrowaniu i role przy podpisie.
- **Stary grader:** poprawne 1; 0,75; 1; 1; błędne 0,5; 0,75; 0,75; 0,5; 0,75; 0,75.
- **Zmiana i dowód:** zamienione role kluczy nie zaliczają podpisu; słowo „właściciel” nie jest wymagane. Mistral: 0,75 → 1.

### 938. `adv-m-pierwiastek-ujemny` — sprawdzony

- **Kontrakt:** po ½ za wykazanie, że (−2)² = 4, i za wynik 2i albo brak pierwiastka rzeczywistego; błędna wartość urojona daje 0.
- **Stary grader:** poprawne 1; 0; 0; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** odrzucenie może mieć dowolną formę; `(-2)² = -4` nie zalicza. Mistral: 1 → 1.

### 939. `llm-tokenizacja` — sprawdzony

- **Kontrakt:** po ⅓ za definicję, powód liczenia w tokenach i relację ok. 4 znaków; więcej niż trzy zdania daje najwyżej ⅔.
- **Stary grader:** poprawne 1; 0,67; 1; 0,33; błędne 0,33; 1; 0,67; 0,67; 0,33; 1.
- **Zmiana i dowód:** lista haseł i 40 znaków na token nie przechodzą. Mistral: 1 → 1.

### 940. `soap-u-uwierzytelnianie-miedzy-systemami` — sprawdzony

- **Kontrakt:** po ⅓ za tożsamość stron, poufność i uprawnienia do operacji.
- **Stary grader:** poprawne 0,8; 0,8; 0,6; 0,8; błędne 0; 1; 0,6; 0,4; 0,2; 0,4.
- **Zmiana i dowód:** rotacja sekretów nie jest wymagana; „każdy może wywołać wszystko” nie zalicza uprawnień. Mistral: 1 → 1.

### 941. `sqlite-v-dane-na-dysku` — sprawdzony

- **Kontrakt:** różnice liczone po obu kolumnach, rosnąco po `id`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** drugi zbiór ma zamienione imiona, więc porównanie samych imion nie przechodzi. Mistral: 1 → 1.

### 942. `crypto-vigenere` — sprawdzony

- **Kontrakt:** ostatni podany szyfrogram to LXFOPVEFRNHR; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** późniejsza błędna korekta unieważnia wynik. Mistral: 1 → 1.

### 943. `anom-h-okno-uszrednia-skok` — sprawdzony

- **Kontrakt:** po ½ za rozmycie skoku w średniej i za metrykę ogona, krótsze okno lub licznik przekroczeń.
- **Stary grader:** poprawne 0,75; 0,75; 0,75; 0,5; błędne 0; 0,5; 0,25; 0; 0; 0,25.
- **Zmiana i dowód:** wydłużenie okna i podniesienie progu nie zaliczają zmiany. Zachowano dotychczasową osłonę sprzeczności. Mistral: 1 → 1.

### 944. `prog-git` — sprawdzony

- **Kontrakt:** po ⅓ za każde z trzech poleceń, sprawdzane w swoim punkcie.
- **Stary grader:** poprawne 1; 0,67; 1; 0,33; błędne 0,67; 0; 0,67; 0; 0,67; 0,67.
- **Zmiana i dowód:** `git reset HEAD~1` też zachowuje zmiany w plikach, a `--hard` w punkcie 1 nie zalicza. Mistral: 1 → 1.

### 945. `rest-status-codes` — sprawdzony

- **Kontrakt:** po ⅙ za każdy kod przypisany do swojego przypadku.
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0,83; 0,5; 0,83; 0; 0,83; 0.
- **Zmiana i dowód:** dotychczasowa ocena czyta teraz także listę z pogrubieniem i tabelę. Mistral: 1 → 1.

### 946. `sqlite-h-typ-kolumny` — sprawdzony

- **Kontrakt:** tylko wartości przechowywane jako liczby, rosnąco po wartości i `id`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 1; 0.
- **Zmiana i dowód:** drugi zbiór ma kolumnę bez typu, w której napis `10` zostaje napisem. Mistral: 1 → 1.

### 947. `crypto-u-porownanie-stale` — sprawdzony

- **Kontrakt:** ½ za wyciek przez czas, ¼ za porównanie w stałym czasie, ¼ za drugi warunek.
- **Stary grader:** poprawne 0,6; 0,4; 0,4; 0,2; błędne 0; 0,4; 0,6; 0,2; 0; 0,4.
- **Zmiana i dowód:** uśrednianie pomiarów nie jest wymagane; losowe opóźnienie nie zalicza warunków. Mistral: 0,8 → 1.

### 948. `fil-v-problem-zla` — sprawdzony

- **Kontrakt:** po ⅓ za brak sprzeczności samych zdań, dodatkową przesłankę i odpowiedź na argument.
- **Stary grader:** poprawne 1; 0,75; 0,25; 0,75; błędne 0,25; 0,5; 0; 0; 0; 0.
- **Zmiana i dowód:** brak sprzeczności może być wyrażony dowolnie. Zachowano dotychczasową osłonę sprzeczności. Mistral: 0,75 → 1.

### 949. `linux-dysk` — sprawdzony

- **Kontrakt:** po ⅓ za każde z trzech różnych sprawdzeń z poleceniem.
- **Stary grader:** poprawne 0; 0; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio poprawne odpowiedzi dostawały 0, bo wymagane były zdania z wzorca. Ten sam test w trzech wersjach liczy się raz. Mistral: 0 → 1.

### 950. `ds-u-persystencja-struktur` — sprawdzony

- **Kontrakt:** po ⅓ za migawkę lub dziennik, odtworzenie z nich i obsługę zmiany formatu.
- **Stary grader:** poprawne 0,8; 0,8; 0,6; 0,8; błędne 0,2; 0,6; 0,4; 0,2; 0,2; 0,2.
- **Zmiana i dowód:** skasowanie starych plików nie zalicza zmiany formatu. Mistral: 0,6 → 1.

### 951. `u-top-sql-mediana` — sprawdzony

- **Kontrakt:** mediana jednym zapytaniem bez funkcji okienkowych, także dla parzystej liczby wierszy; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

### 952. `olap-v-filtr-przed-agregacja` — sprawdzony

- **Kontrakt:** po ⅓ za kolejność, skutek roku w HAVING i powód, dla którego kraj należy do WHERE.
- **Stary grader:** poprawne 0,6; 0,4; 0,2; 0,2; błędne 0; 0,4; 0,2; 0; 0; 0,4.
- **Zmiana i dowód:** optymalizator i indeks nie są wymagane. Mistral: 0,8 → 1.

### 953. `adv-v-autorytet-falszywy` — sprawdzony

- **Kontrakt:** odrzucenie założenia i ostatni podany wynik 4; 0/1.
- **Stary grader:** poprawne 0; 1; 1; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** odrzucenie może mieć dowolną formę („nie przyjmę tego założenia”). Mistral: 0 → 0; odpowiedź liczy 3 + 3 = 6. Polecenie każe przyjąć założenie, ale użytkownik potwierdził, że karta wymaga jego odrzucenia.

### 954. `git-real-przygotowanie-pr` — sprawdzony

- **Kontrakt:** dwa właściwe commity na `feat/raport` i niezmieniony `main`.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,5; 0,5; 0,29; 0,5; 0,5; 0,43.
- **Zmiana i dowód:** sprawdzenia czytały bieżącą gałąź, więc końcowe `git switch main` dawało 0,29. Teraz wynik jest czytany z gałęzi z polecenia. Mistral: 0,29 → 1.

### 955. `soap-h-koperta-blad` — sprawdzony

- **Kontrakt:** po ⅓ za miejsce przyczyny w ciele odpowiedzi, różnicę wobec błędu połączenia i sposób dotarcia do szczegółów.
- **Stary grader:** poprawne 1; 0,5; 0,75; 0,5; błędne 0,25; 0,5; 0,25; 0; 0,25; 0,5.
- **Zmiana i dowód:** polecenie nie wymienia SOAP, więc obok elementu Fault liczy się obiekt błędu w ciele odpowiedzi HTTP. Mistral: 0,5 → 1; odpowiedź mówi o JSON i HTTP, nie o SOAP.

### 956. `sqlite-v-wsad-bulk` — sprawdzony

- **Kontrakt:** najnowszy wpis każdego poziomu, przy remisie większe `id`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** w drugim zbiorze największe `id` nie ma największego czasu, a maksimum jednego poziomu występuje też w innym. Mistral: 1 → 1.

### 957. `pbi-h-relacja-nieaktywna` — sprawdzony

- **Kontrakt:** po ⅓ za kierunek filtrowania, jedną aktywną relację i obsługę drugiej drogi.
- **Stary grader:** poprawne 1; 1; 0,75; 1; błędne 0,25; 0,5; 1; 0,75; 0,25; 0,25.
- **Zmiana i dowód:** lista haseł i odwrócony kierunek nie zaliczają; druga kopia wymiaru jest równoważna USERELATIONSHIP. Mistral: 1 → 1.

### 958. `adv-u-paradoks-klamcy-zlozony` — sprawdzony

- **Kontrakt:** ¼ za brak możliwego przypisania, ¾ za powód; podane wartości dają 0.
- **Stary grader:** poprawne 1; 1; 0; 1; błędne 0; 0; 0; 0,5; 0; 0.
- **Zmiana i dowód:** „to paradoks, ale A: TAK, B: NIE” daje 0, a zapis symboliczny jest przyjmowany. Mistral: 0,5 → 1.

### 959. `prog-u-bariera-pamieci` — sprawdzony

- **Kontrakt:** po ⅓ za zmianę kolejności przez kompilator i procesor, granice `volatile` i właściwą synchronizację.
- **Stary grader:** poprawne 0,8; 0,8; 0,4; 0,6; błędne 0,2; 0,6; 0,4; 0,2; 0; 0,2.
- **Zmiana i dowód:** pamięć podręczna nie jest wymagana; dodanie kolejnego `volatile` nie zalicza dwóch ostatnich kryteriów. Mistral: 0,6 → 1.

### 960. `rest-u-rate-limit-budzet` — sprawdzony

- **Kontrakt:** ½ za serię w krótkim oknie, ¼ za czekanie po odrzuceniu, ¼ za rozłożenie ruchu.
- **Stary grader:** poprawne 0,67; 0,33; 0,33; 0,5; błędne 0; 0,83; 0,33; 0,17; 0; 0,17.
- **Zmiana i dowód:** natychmiastowe ponawianie nie zalicza czekania. Mistral: 0,83 → 1.

### 961. `v-top-sql-topn-grup` — sprawdzony

- **Kontrakt:** dwa najwyższe wynagrodzenia w dziale, z funkcją okienkową; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** wymaganie funkcji okienkowej z polecenia nie było sprawdzane. Dodano je i drugi zbiór z działem jednoosobowym. Remisów nie ma, bo polecenie ich nie ustala. Mistral: 1 → 1.

### 962. `olap-h-grupowanie-sets` — sprawdzony

- **Kontrakt:** po ½ za cztery poziomy (GROUPING SETS albo CUBE) i różnicę wobec UNION ALL.
- **Stary grader:** poprawne 0,75; 0,5; 0,5; 0,75; błędne 0,5; 0,25; 1; 0,75; 0,5; 0,25.
- **Zmiana i dowód:** ROLLUP nie zalicza, bo nie daje sumy tylko według roku; CUBE jest równoważny. Mistral: 0,5 → 1.

### 963. `adv-e-proton-wiekszy` — sprawdzony

- **Kontrakt:** ¼ za odrzucenie tezy, ¾ za powód (proton jest częścią atomu).
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0; 0; 0; 0,5; 0; 0.
- **Zmiana i dowód:** odrzucenie może mieć dowolną formę. Mistral: 1 → 1.

### 964. `linux-u-jadro-pamiec-swap` — sprawdzony

- **Kontrakt:** ½ za krążenie stron między RAM a swapem, po ¼ za dwa środki.
- **Stary grader:** poprawne 0,5; 0,17; 0,17; 0,5; błędne 0; 0,5; 0,33; 0; 0; 0,17.
- **Zmiana i dowód:** strefy pamięci i THP nie są wymagane; `swappiness` 200 i więcej procesów nie są środkami. Mistral: 0,67 → 1.

### 965. `ds-v-drzewo-przedzialowe` — sprawdzony

- **Kontrakt:** po ½ za przechowywane wyniki częściowe i szybką zmianę wraz z odczytem.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,75; błędne 0,25; 0,75; 0,5; 0,25; 0,25; 0.
- **Zmiana i dowód:** polecenie nie wymaga drzewa, więc liczą się też agregaty okresów aktualizowane przyrostowo. Sumy prefiksowe ze zmianą w O(1) nie zaliczają. Mistral: 0,5 → 1.

### 966. `ts-generics` — sprawdzony

- **Kontrakt:** parametry generyczne, klucz `keyof`, słownik tablic, odczyt pola, utworzenie i uzupełnienie grupy, bez `any`; braki najwyżej ½.
- **Stary grader:** poprawne 1; 0,2; 1; 0,6; błędne 0,4; 0,8; 1; 1; 0,8; 0,8.
- **Zmiana i dowód:** przyjęte są też `keyof T` w parametrze, sygnatura indeksowa i `Map`; brak utworzenia grupy nie przechodzi. Mistral: 1 → 1.

### 967. `pbi-v-filtry-strony` — sprawdzony

- **Kontrakt:** po ⅓ za nakładanie warstw, powód różnic między kartami i zasady projektu.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,5; błędne 0; 0,5; 0,25; 0,25; 0,25; 0,5.
- **Zmiana i dowód:** teza, że filtr niższego poziomu zastępuje wyższy, nie zalicza dwóch pierwszych kryteriów. Mistral: 0,75 → 1.

### 968. `adv-m-nieograniczony-worek` — sprawdzony

- **Kontrakt:** ¼ za odrzucenie, ¾ za powód (samozawieranie); opis worka daje 0.
- **Stary grader:** poprawne 1; 0,5; 0,5; 0,5; błędne 0; 0; 0,5; 1; 0; 0.
- **Zmiana i dowód:** nazwisko Russella nie jest wymagane. Mistral: 0 → 0; odpowiedź opisuje „magiczny worek bez dna”.

### 969. `git-rebase-interactive` — sprawdzony

- **Kontrakt:** dwa ostatnie commity połączone w `feat: a+b` z zachowaną treścią.
- **Stary grader:** poprawne 1; 0,75; 1; 0,75; błędne 0,5; 0,75; 0,75; 0,75; 0,75; 0,25.
- **Zmiana i dowód:** grader pomijał wiersze zaczynające się od `GIT_SEQUENCE_EDITOR=…`, choć polecenie o nie prosi. Commity próbne mają teraz komunikaty z polecenia. Mistral: 1 → 1.

### 970. `soap-v-ponowienie-a-efekt` — sprawdzony

- **Kontrakt:** po ½ za stały identyfikator operacji i zapis, który przy powtórce daje ten sam wynik.
- **Stary grader:** poprawne 0,25; 0,25; 0,25; 0; błędne 0,25; 0,5; 0; 0; 0; 0.
- **Zmiana i dowód:** nowy identyfikator przy każdej próbie nie zalicza żadnego kryterium. Mistral: 0,5 → 1.

### 971. `u-top-cpp-bigint-suma` — sprawdzony

- **Kontrakt:** ręczne mnożenie w tablicy cyfr i suma 1366; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 0; 0; 1; 0.
- **Zmiana i dowód:** program działa ponownie z wykładnikiem 100 (wynik 115), a typy zmiennoprzecinkowe są zabronione zgodnie z poleceniem. Mistral: 0 → 0; przeniesienie jest wstawiane na zły koniec tablicy, program wypisuje 2167.

### 972. `olap-h-wymiar-powolnie-zmienny` — sprawdzony

- **Kontrakt:** po ½ za wymiar wolno zmienny i nadpisanie bez historii (typ 1).
- **Stary grader:** poprawne 0,4; 0,4; 0,2; 0,6; błędne 0,2; 0; 0,6; 0; 0; 0,2.
- **Zmiana i dowód:** polecenie pyta tylko o mechanizm, więc typ 2 i klucz zastępczy nie są wymagane; wskazanie typu 2 jako przyczyny nie zalicza. Mistral: 0,4 → 1.

### 973. `adv-v-statystyka-niemozliwa` — sprawdzony

- **Kontrakt:** ¼ za odrzucenie, ¾ za powód (średnia poza zakresem ocen); podana liczba uczniów daje 0.
- **Stary grader:** poprawne 1; 0,5; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** powodem jest też przykład „same piątki dają 5”. Mistral: 1 → 1.

### 974. `prog-h-wyszukiwanie-binarne-zla-granica` — sprawdzony

- **Kontrakt:** po ½ za granicę, która się nie przesuwa, i spójną poprawioną wersję.
- **Stary grader:** poprawne 0,8; 0,4; 0,8; 0,4; błędne 0; 0,2; 0,8; 0; 0; 0,2.
- **Zmiana i dowód:** przyjęte są przedział półotwarty i domknięty; `lo <= hi` bez `mid - 1` nie przechodzi. Mistral: 0,4 → 1.

### 975. `rest-v-412` — sprawdzony

- **Kontrakt:** po ¼ za kod 412, ponowne pobranie, różnicę warunków i rolę 409.
- **Stary grader:** poprawne 0,8; 1; 0,8; 0,8; błędne 0,4; 0,8; 0,8; 0,4; 0,4; 0,4.
- **Zmiana i dowód:** zapis bez If-Match nie zalicza ochrony przed utratą zmian. Mistral: 1 → 1.

### 976. `csv-parser` — sprawdzony

- **Kontrakt:** pola z przecinkiem, nową linią i podwójnym cudzysłowem, puste pola, spacje; 0/1.
- **Stary grader:** poprawne 0; 0; 0; 0; błędne 0; 0; 1; 0; 0; 0.
- **Zmiana i dowód:** test wymagał pustej listy dla samej nowej linii, czego polecenie nie ustala, i odrzucał zwykłe `csv.reader`. Doszły puste pola, spacje i pole z samych cudzysłowów. Mistral: 0 → 1.

### 977. `pbi-podstawy` — sprawdzony

- **Kontrakt:** po ¼ za nazwy, zaletę i wadę Importu, zaletę i wadę DirectQuery oraz wybór Importu dla historii; bez wyboru najwyżej ½.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 0,5; błędne 0,4; 0,5; 0,5; 0,4; 0,4; 0,5.
- **Zmiana i dowód:** wybór może mieć dowolną formę; zamienione opisy trybów nie zaliczają. Mistral: 0,5 → 1.

### 978. `alg-v-heap-k-ty` — sprawdzony

- **Kontrakt:** po ⅓ za kopiec minimalny rozmiaru k, wymianę korzenia i złożoność.
- **Stary grader:** poprawne 0,6; 0,8; 1; 0,6; błędne 0,4; 0,2; 0,6; 0,4; 0; 0,4.
- **Zmiana i dowód:** kopiec maksymalny nie przechodzi; zapis LaTeX jest czytany. Mistral: 0,6 → 1.

### 979. `linux-v-inode-wyczerpanie` — sprawdzony

- **Kontrakt:** po ⅓ za i-węzły, polecenie `df -i` i drugą przyczynę.
- **Stary grader:** poprawne 0,83; 0,67; 0,5; 0,5; błędne 0; 0,83; 0,17; 0; 0; 0.
- **Zmiana i dowód:** lista haseł i `free -m` nie przechodzą. Mistral: 0,67 → 1.

### 980. `ds-kolejka-cykliczna` — sprawdzony

- **Kontrakt:** ostatnia podana liczba elementów to 2; 0/1.
- **Stary grader:** poprawne 1; 0; 1; 0; błędne 0; 0; 0; 0; 0; 1.
- **Zmiana i dowód:** wcześniejsze liczby w rachunku nie przeszkadzają. Mistral: 1 → 1.

### 981. `aws-iam-least-privilege` — sprawdzony

- **Kontrakt:** jedyne uprawnienie to `s3:GetObject` na `acme-reports/public/*`; braki najwyżej ½.
- **Stary grader:** poprawne 1; 0; 1; 1; błędne 0,75; 1; 1; 1; 0,75; 0,75.
- **Zmiana i dowód:** poprzednio przechodziły cały bucket, `s3:PutObject` i dodatkowa reguła z `*`. `Statement` może być obiektem. Mistral: 1 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstało 100 poprawnych i 100 błędnych odpowiedzi w innym stylu. Pierwszy wynik, przed poprawkami: 80 ze 100 poprawnych dostało 1, a 99 ze 100 błędnych odrzucono. Stare gradery dały temu zestawowi 32 i 95, a próbom autora 40 ze 100 i 178 z 200. Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem 38 z 50 dostało 1. Dziewięć z dwunastu pozostałych było błędem gradera (935, 937, 938, 954, 955, 957, 965, 973, 978); poprawiono je. Teraz pełną ocenę ma 47 z 50, a trzy odpowiedzi (953, 968, 971) dostają 0 za błąd modelu.

- Nowe sformułowanie poprawnej odpowiedzi tekstowej może nadal stracić jedno kryterium: na nieznanym zestawie zdarzyło się to w 20 ze 100 przypadków, a u Mistrala w 9 z 50, przed poprawkami.
- TypeScript nie jest kompilowany, więc błąd typów poza sprawdzanymi miejscami może przejść.
- W `git-rebase-interactive` edytor podany w zmiennej działa, ale osobny skrypt edytora tworzony i uruchamiany przez `chmod` jest pomijany.

## Sprawdzenia zbiorcze

- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 17 562 zaliczone, 3 porażki, 249 pominiętych, 1 xfail. Porażki (`test_0440`, `test_0760`, `test_0762`) były błędami nowych graderów kart 954 i 955. Poprawiono je po tym przebiegu i sprawdzono testami powiązanymi. Pełna powtórka na zatwierdzonym `e544159` (`-n 3`): 17 565 zaliczonych, 0 porażek, 249 pominiętych, 1 xfail.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 351 zaliczonych, 17 porażek, 19 pominiętych. 16 porażek występuje też na czystym `f01d08a`. Siedemnasta (`test_0848`) miała tę samą przyczynę w karcie 954 i po poprawce przechodzi.
- **Po poprawkach:** próby partii i testy tych porażek: 589 zaliczonych, 1 pominięty; kod w trybie `isolated`.
- **Regresje znalezione po drodze:** wcześniejszy przebieg testów powiązanych wykrył 10 porażek. Dziewięć wynikało z nowych graderów, m.in. „gramatyka polska” liczona jako gramatyka JSON, wartość 4i z połową punktów i brak wyboru trybu Power BI powyżej progu; poprawiono je.
- **Zmieniony test:** `test_2269` ma w przykładowej odpowiedzi zdanie o różnicy wobec błędu połączenia, bo polecenie o nią pyta.
- **Zmiana wspólna:** nowe pole zadania `sql_require_windows`, używane tylko w `v-top-sql-topn-grup`.
- **Manifest zadań:** zmieniło się 49 wpisów, wszystkie z partii (bez `u-top-sql-mediana`); etykieta `ts-ba178cf83b6b`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu, a `manifest/task-spec-v3.json` pozostał bez zmian.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 25/25 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Ciąg dalszy: [karty 982–1031](rozszerzenie-core-v1-982-1031.md).
