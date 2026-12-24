# Rozszerzenie `core-v1`: partia 982–1031

Kontynuacja [kart 932–981](rozszerzenie-core-v1-932-981.md). **Postęp: 50/50 wybranych; 50/50 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Poza kandydatami rdzenia, kartami 1–981 i wcześniej zatwierdzonymi duplikatami rejestr ma 547 zadań. W przebiegu `bench-20261211-155835.json` 524 z nich skończyły się ucięciem (`length`), a 23 nie miały generacji (Java, Kotlin i PostgreSQL, bez narzędzi w izolacji). Ucięte odpowiedzi nie są używane: te zadania dostały nową generację.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją, z klonu `e544159`. Ustawienia jak w partii 932–981: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Przed generacją wyznaczono według reguły 8 75 zadań (50 miejsc i rezerwy), na podstawie rejestru i poleceń. Pominięto `soap-pulapka-document-literal`, bo te same ustawienia ucięły je w poprzednim przebiegu.

Wynik: `results/core-v1-982-1031/bench-20261224-101506.json` i `runspec-8926858777e8.json`. 73 z 74 odpowiedzi mają zakończenie `stop`, wszystkie 74 mają ocenę `scored`. Ucięta została tylko rezerwa `gh-znajdz-zmienna-srodowiskowa` (1212 tokenów).

## Dobór

`dobor_rozszerzenia_rdzenia.py --nastepna 10` na powyższym przebiegu, bez zmiany [reguły 8](rozszerzenie-core-v1-932-981.md#reguła-doboru-8). W Wykonaniu zostało jedno zadanie, `c-hello-args`. Dziewięć miejsc przeszło zgodnie z regułą na pozostałe grupy: Liczby 13, Logika 12, Język 12, Struktury 12, Wykonanie 1. Następna partia nie ma już zadań do tej grupy bez Javy, Kotlina i PostgreSQL w izolacji.

Trzynaście zadań uznano za bliskie duplikaty po porównaniu samych poleceń, przed odczytaniem odpowiedzi. To decyzje autora, do potwierdzenia przez użytkownika:

- `ds-v-hash-atak-kolizjami` i `prog-u-hash-i-degeneracja` → `alg-v-hash-kolizje`: celowe kolizje i obrona.
- `git-bisect` → `tool-git-bisect`: ta sama sekwencja poleceń.
- `u-top-jozefat-100` → `v-top-jozefat-python`: ta sama odpowiedź dla n = 100, k = 7.
- `linux-awk-suma` → `linux-awk-sum`: suma kolumny w `awk`.
- `linux-xargs` → `linux-h-null-separator`: nazwy ze spacją w potoku.
- `debug-u-wyscig` → `prog-u-wspoldzielony-licznik-watki`: utracone zwiększenia licznika. Zawężone polecenie wraca w [partii 1032–1044](rozszerzenie-core-v1-1032-1044.md).
- `debug-u-pamiec-rosnaca` → `java-u-wyciek-pamieci`: diagnoza wycieku i typowe przyczyny.
- `aws-v-iam-policy-arn` → `aws-u-iam-rola-a-zaufanie`: odmowa mimo poprawnej polityki.
- `hurtownia-u-obrazenia-wolumenowe` → `olap-u-semi-additive`: stan magazynu w czasie.
- `pbi-h-metryka-nie-liczy` → `powerbi-u-context-transition`: ta sama wartość w każdym wierszu.
- `hurtownia-h-scd2` → `hurtownia-v-scd2-a-raport`: przechowywanie historii wymiaru.
- `py-v-domyslny-argument-a-rekurencja` → `py-v-domyslny-argument-mutowalny`: współdzielona lista domyślna.

Najbliższe pary, które zostały: 1024 i 415 (tablica mieszająca: tu błędna funkcja i rachunek), 1012 i 427 (przepełnienie stosu: tu wybór pivota), 1017 i 434 (wymuszony push: tu różnica wariantów), 1025 i 471 (suma kolumny: tu także nagłówek i maksimum), 1003 i 516 (relacje w Power BI).

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne. Powstały przed graderem i przed odczytaniem odpowiedzi Mistrala. C, skrypt Bash i polecenia `gh` wymagają potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 982 | Liczby | `olap-u-semi-additive` | 6 | sprawdzony; poprawiono rubrykę |
| 983 | Logika | `alg-v-planowanie-przerwania` | 5 | sprawdzony; poprawiono rubrykę |
| 984 | Język | `gh-znajdz-konfiguracje` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 985 | Struktury | `ds-h-hash-przebudowa` | 4 | sprawdzony; poprawiono rubrykę |
| 986 | Wykonanie | `c-hello-args` | 1 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 987 | Liczby | `pbi-h-odswiezanie-danych` | 4 | sprawdzony; poprawiono rubrykę |
| 988 | Logika | `debug-u-blad-niedeterministyczny` | 6 | sprawdzony; poprawiono rubrykę |
| 989 | Język | `linux-find` | 2 | sprawdzony; poprawiono rubrykę |
| 990 | Struktury | `soap-h-wersja-kontraktu` | 4 | sprawdzony; poprawiono rubrykę |
| 991 | Liczby | `olap-v-grupowanie-po-null` | 5 | sprawdzony; poprawiono rubrykę |
| 992 | Logika | `alg-binary-search-porownania` | 2 | sprawdzony; poprawiono rubrykę |
| 993 | Język | `git-v-trzy-drzewa` | 5 | sprawdzony; poprawiono rubrykę |
| 994 | Struktury | `rest-h-cache-control` | 4 | sprawdzony; poprawiono rubrykę |
| 995 | Liczby | `pbi-u-model-pod-rozwoj` | 6 | sprawdzony; poprawiono rubrykę |
| 996 | Logika | `debug-v-blokada-zakleszczenie` | 5 | sprawdzony; poprawiono rubrykę |
| 997 | Język | `prog-h-lock-po-await` | 4 | sprawdzony; poprawiono rubrykę |
| 998 | Struktury | `rest-u-narzut-transportu` | 6 | sprawdzony; poprawiono rubrykę |
| 999 | Liczby | `olap-u-kostka-przyrostowa` | 6 | sprawdzony; poprawiono rubrykę |
| 1000 | Logika | `alg-v-lcs-pamiec` | 5 | sprawdzony; poprawiono rubrykę |
| 1001 | Język | `linux-glob-ryzyko` | 2 | sprawdzony; poprawiono rubrykę |
| 1002 | Struktury | `rest-v-problem-details` | 5 | sprawdzony; poprawiono rubrykę |
| 1003 | Liczby | `pbi-v-relacja-wiele-do-wielu` | 5 | sprawdzony; poprawiono rubrykę |
| 1004 | Logika | `debug-v-stan-wspoldzielony` | 5 | sprawdzony; poprawiono rubrykę |
| 1005 | Język | `git-u-odzyskiwanie-usunietych` | 6 | sprawdzony; poprawiono rubrykę |
| 1006 | Struktury | `hurtownia-u-ziarno-faktu` | 6 | sprawdzony; poprawiono rubrykę |
| 1007 | Liczby | `pbi-h-tabela-kalendarza` | 4 | sprawdzony; poprawiono rubrykę |
| 1008 | Logika | `alg-h-tablica-mieszajaca-pamiec` | 4 | sprawdzony; poprawiono rubrykę |
| 1009 | Język | `gh-znajdz-mechanizm-retry` | 3 | sprawdzony; ocena bez zmian; odrzucane jest powtórzone polecenie |
| 1010 | Struktury | `grpc-h-blad-bez-tresci` | 3 | sprawdzony; poprawiono rubrykę |
| 1011 | Liczby | `pbi-u-model-dla-wielu-odbiorcow` | 6 | sprawdzony; poprawiono rubrykę |
| 1012 | Logika | `alg-h-pamiec-quicksort` | 4 | sprawdzony; poprawiono rubrykę |
| 1013 | Język | `linux-u-ulimit-proces` | 6 | sprawdzony; poprawiono rubrykę |
| 1014 | Struktury | `pg-rls-statycznie` | 4 | sprawdzony; poprawiono rubrykę |
| 1015 | Liczby | `pbi-v-kontekst-filtru` | 5 | sprawdzony; poprawiono rubrykę |
| 1016 | Logika | `alg-h-sortowanie-stabilne` | 4 | sprawdzony; poprawiono rubrykę |
| 1017 | Język | `git-u-rebase-push-force` | 6 | sprawdzony; poprawiono rubrykę |
| 1018 | Struktury | `hurtownia-h-mostek-tabela` | 4 | sprawdzony; poprawiono rubrykę |
| 1019 | Liczby | `pbi-h-kolumna-obliczana` | 4 | sprawdzony; poprawiono rubrykę |
| 1020 | Logika | `py-v-obiekt-mutowalny-w-kluczu` | 5 | sprawdzony; poprawiono rubrykę |
| 1021 | Język | `gh-pr-analiza` | 3 | sprawdzony; bez zmian w graderze |
| 1022 | Struktury | `grpc-v-rownowazenie-polaczen` | 5 | sprawdzony; poprawiono rubrykę |
| 1023 | Liczby | `pbi-v-bezpieczenstwo-wierszy` | 5 | sprawdzony; poprawiono rubrykę |
| 1024 | Logika | `algorytmika-h-zla-funkcja-hashujaca` | 4 | sprawdzony; poprawiono rubrykę |
| 1025 | Język | `linux-bash-real-sum` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1026 | Struktury | `pg-v-autovacuum-blokada` | 5 | sprawdzony; poprawiono rubrykę |
| 1027 | Liczby | `gcp-u-sa-impersonacja` | 6 | sprawdzony; poprawiono rubrykę |
| 1028 | Logika | `kod-v-kolejka-i-ponowienia` | 5 | sprawdzony; poprawiono rubrykę |
| 1029 | Język | `git-h-blokada-indeksu` | 4 | sprawdzony; poprawiono rubrykę |
| 1030 | Struktury | `hurtownia-v-late-arriving` | 5 | sprawdzony; poprawiono rubrykę |
| 1031 | Liczby | `azure-h-replikacja-a-odczyt-po-przelaczeniu` | 4 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_982_1031.py`, `JSONdata/test_data/fixtures/core-extension-982-1031.json` i `core-extension-982-1031-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_982_1031.py`.

**Stary grader** to oceny z `e544159`: najpierw dwie próby autora i dwie kontrolne (poprawne), potem cztery i dwie (błędne). Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (C: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 982. `olap-u-semi-additive` — sprawdzony

- **Kontrakt:** po ¼ za powód, nazwę z dwiema agregacjami, SQL ostatniego dnia i różnicę wobec miary addytywnej.
- **Stary grader:** poprawne 0,33; 0,5; 0,17; 0,33; błędne 0,17; 0,5; 0,17; 0,5; 0; 0,17.
- **Zmiana i dowód:** ziarno i braki obserwacji nie są wymagane, bo polecenie o nie nie pyta; liczy się też `MAX(data)` i `LAST_VALUE`. Mistral: 0,67 → 1.

### 983. `alg-v-planowanie-przerwania` — sprawdzony

- **Kontrakt:** po ⅓ za najwcześniejszy koniec i za to, dlaczego zawodzą początek i długość.
- **Stary grader:** poprawne 0,8; 0,6; 0; 0,6; błędne 0,6; 0,6; 0,2; 0,4; 0,2; 0.
- **Zmiana i dowód:** wskazanie początku albo długości jako dobrego kryterium nie zalicza pierwszego punktu. Mistral: 0,6 → 1.

### 984. `gh-znajdz-konfiguracje` — sprawdzony

- **Kontrakt:** dwa polecenia `gh api`, parser TOML i `?ref=`; polecenia działają na atrapie API.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** polecenia z punktów 1 i 2 mogą być w osobnych blokach; dotychczas działał tylko pierwszy blok. Mistral: 0 → 1.

### 985. `ds-h-hash-przebudowa` — sprawdzony

- **Kontrakt:** po ½ za stare pozycje po zmianie rozmiaru i ponowne wstawienie wszystkich elementów.
- **Stary grader:** poprawne 0,75; 0,75; 0,25; 0,75; błędne 0; 0; 0,5; 0,5; 0; 0.
- **Zmiana i dowód:** współczynnik obciążenia nie jest wymagany. Mistral: 0,75 → 0,5; odpowiedź wskazuje ogólny błąd kolizji i nadpisywania, bez pozycji zależnych od rozmiaru.

### 986. `c-hello-args` — sprawdzony

- **Kontrakt:** dokładnie dwie linie wypisane przez `printf`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** wymaganie `printf` z polecenia nie było sprawdzane, więc przechodziło `puts`. Mistral: 1 → 1.

### 987. `pbi-h-odswiezanie-danych` — sprawdzony

- **Kontrakt:** po ⅓ za historię odświeżania, ważne poświadczenia i działającą bramę.
- **Stary grader:** poprawne 0,75; 1; 0,75; 0,5; błędne 0; 1; 0; 0,25; 0; 0.
- **Zmiana i dowód:** lista haseł nie przechodzi, a harmonogram nie jest wymagany. Mistral: 1 → 1.

### 988. `debug-u-blad-niedeterministyczny` — sprawdzony

- **Kontrakt:** po ⅓ za zapis kontekstu żądania, hipotezy i sposób na częstsze wywołanie błędu.
- **Stary grader:** poprawne 0,33; 0,5; 0,33; 0,5; błędne 0; 1; 0,17; 0; 0; 0.
- **Zmiana i dowód:** dotychczas pełną ocenę dostawała lista haseł, a pełne odpowiedzi najwyżej 0,5. Mistral: 0,5 → 1.

### 989. `linux-find` — sprawdzony

- **Kontrakt:** katalog, cytowany wzorzec, `-type f`, wiek i bezpieczne usuwanie po testach; braki najwyżej ½.
- **Stary grader:** poprawne 1; 0,75; 1; 1; błędne 1; 1; 0,75; 1; 0,75; 0,75.
- **Zmiana i dowód:** grader czyta argumenty: poprzednio przechodziło `-delete` przed testami, które usuwa cały katalog, oraz `-mtime -7`. Przyjęte są też `-exec rm` i `-print0` z `xargs -0 -r`. Mistral: 1 → 1.

### 990. `soap-h-wersja-kontraktu` — sprawdzony

- **Kontrakt:** po ½ za wersjonowany kontrakt i odizolowanie wygenerowanego kodu.
- **Stary grader:** poprawne 0,75; 0,5; 0,5; 0,5; błędne 0; 0,5; 0,25; 0,5; 0; 0.
- **Zmiana i dowód:** ręczna zamiana nazw w całym projekcie nie zalicza izolacji. Mistral: 0,75 → 1.

### 991. `olap-v-grupowanie-po-null` — sprawdzony

- **Kontrakt:** po ½ za jedną grupę dla wszystkich NULL i źródło rozjazdu sumy (złączenie, filtr, NULL miary).
- **Stary grader:** poprawne 0,6; 0,4; 0,6; 0,4; błędne 0,4; 0,4; 0,2; 0,4; 0; 0,2.
- **Zmiana i dowód:** teza, że GROUP BY usuwa wiersze z NULL, daje 0. Mistral: 0,8 → 1.

### 992. `alg-binary-search-porownania` — sprawdzony

- **Kontrakt:** ostatnia podana liczba porównań to 10; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 0; błędne 0; 0; 1; 0; 0; 0.
- **Zmiana i dowód:** poprzednio wystarczała liczba 10 w innym miejscu odpowiedzi z błędnym wynikiem. Mistral: 1 → 1.

### 993. `git-v-trzy-drzewa` — sprawdzony

- **Kontrakt:** po ¼ za trzy miejsca i skutek `--soft`, `--mixed` oraz `--hard`.
- **Stary grader:** poprawne 1; 1; 0,83; 0,83; błędne 0; 1; 0,5; 0,5; 0; 1.
- **Zmiana i dowód:** skutek jest sprawdzany osobno dla każdego wariantu, także w tabeli; lista haseł nie przechodzi. Mistral: 1 → 1.

### 994. `rest-h-cache-control` — sprawdzony

- **Kontrakt:** po ⅓ za świeżość, walidację i błąd, który daje nieaktualne dane.
- **Stary grader:** poprawne 1; 1; 0,75; 1; błędne 0,25; 0,75; 0,25; 0,25; 0; 0.
- **Zmiana i dowód:** `private` i `no-store` nie są wymagane; roczny `max-age` jako rada „zawsze aktualne” nie zalicza błędu. Mistral: 0,75 → 1.

### 995. `pbi-u-model-pod-rozwoj` — sprawdzony

- **Kontrakt:** po ⅓ za rejestr miar, kontrolę zmian i usuwanie nieużywanych elementów.
- **Stary grader:** poprawne 1; 1; 0,4; 1; błędne 0; 1; 0; 0,6; 0,2; 0.
- **Zmiana i dowód:** lista haseł nie przechodzi, a publikacja bez sprawdzania nie zalicza kontroli. Mistral: 1 → 1.

### 996. `debug-v-blokada-zakleszczenie` — sprawdzony

- **Kontrakt:** po ½ za co najmniej dwie hipotezy i dwa sposoby potwierdzenia.
- **Stary grader:** poprawne 0,83; 0,83; 0,5; 0,83; błędne 0; 1; 0; 0,5; 0; 0.
- **Zmiana i dowód:** lista haseł dostawała 1; test obciążeniowy nie jest już konieczny. Mistral: 1 → 1.

### 997. `prog-h-lock-po-await` — sprawdzony

- **Kontrakt:** po ½ za przyczynę (zły zakres albo różne blokady) i regułę jednej blokady na cały odczyt–zapis.
- **Stary grader:** poprawne 0,86; 0,71; 0,71; 0,29; błędne 0,57; 0,71; 0,14; 0,29; 0,14; 0,29.
- **Zmiana i dowód:** teza, że `await` zwalnia blokadę, nadal ogranicza ocenę do 0,5. Mistral: 0,86 → 1.

### 998. `rest-u-narzut-transportu` — sprawdzony

- **Kontrakt:** po ½ za dwa mechanizmy i dwie rzeczy, których trzeba pilnować.
- **Stary grader:** poprawne 0,67; 0,67; 0,67; 0,67; błędne 0,17; 0,83; 0; 0,33; 0; 0.
- **Zmiana i dowód:** nie trzeba wymieniać wszystkich mechanizmów wzorca. Teza o braku blokowania w HTTP/2 bez zastrzeżenia o TCP nadal ogranicza ocenę do 0,5. Mistral: 0,67 → 1.

### 999. `olap-u-kostka-przyrostowa` — sprawdzony

- **Kontrakt:** po ⅓ za przyrost na partycjach, spóźnione dane i drugie ryzyko spójności.
- **Stary grader:** poprawne 0,83; 0,67; 0,17; 0,67; błędne 0; 0,83; 0; 0,17; 0,17; 0.
- **Zmiana i dowód:** preagregaty nie są wymagane, a drugie ryzyko może być dowolne (widoczne w połowie dane, podwójne ładowanie, zmiana wymiaru). Mistral: 1 → 1.

### 1000. `alg-v-lcs-pamiec` — sprawdzony

- **Kontrakt:** po ½ za dwa wiersze i brak możliwości odtworzenia podciągu.
- **Stary grader:** poprawne 0,6; 0,4; 0,2; 0,6; błędne 0; 0,6; 0,2; 0,2; 0,4; 0,2.
- **Zmiana i dowód:** Hirschberg nie jest wymagany; teza, że nic się nie traci, nie zalicza drugiego punktu. Mistral: 0,8 → 1.

### 1001. `linux-glob-ryzyko` — sprawdzony

- **Kontrakt:** po ½ za powód (pusta zmienna i katalog główny albo podział na słowa) i zabezpieczone polecenie.
- **Stary grader:** poprawne 0,5; 1; 0,5; 1; błędne 0; 1; 0,5; 0; 0; 0.
- **Zmiana i dowód:** sprawdzane jest samo polecenie: `rm` na niecytowanej zmiennej nie przechodzi, a przechodzą `${DIR:?}`, test zmiennej, `cd … &&` i `find "$DIR"`. Mistral: 1 → 1.

### 1002. `rest-v-problem-details` — sprawdzony

- **Kontrakt:** po ⅓ za stały kształt, listę błędów pól i dobór co najmniej dwóch kodów 4xx.
- **Stary grader:** poprawne 1; 1; 0,6; 0,8; błędne 0; 1; 0; 0,8; 0; 0.
- **Zmiana i dowód:** własny schemat z tymi samymi informacjami jest równoważny `problem+json`. Mistral: 1 → 1.

### 1003. `pbi-v-relacja-wiele-do-wielu` — sprawdzony

- **Kontrakt:** po ½ za wielokrotne liczenie tej samej kwoty i poprawny model.
- **Stary grader:** poprawne 0,6; 0,4; 0,4; 0,4; błędne 0; 0,6; 0,2; 0; 0; 0.
- **Zmiana i dowód:** alokacja i agregacja nie są wymagane. Teza o fizycznym mnożeniu wierszy nadal ogranicza ocenę do 0,5. Mistral: 0,2 → 0,5; odpowiedź tłumaczy zawyżenie mnożeniem wierszy przy JOIN, a nie nakładaniem się grup w relacji.

### 1004. `debug-v-stan-wspoldzielony` — sprawdzony

- **Kontrakt:** po ⅓ za tę samą listę zmienianą w miejscu, sposób szukania i zapobieganie.
- **Stary grader:** poprawne 0,4; 0,6; 0,4; 0,6; błędne 0; 0,8; 0; 0,2; 0; 0.
- **Zmiana i dowód:** szukanie może polegać na podaniu krotki albo porównaniu przed i po; `id()` nie jest wymagane. Mistral: 0,8 → 1.

### 1005. `git-u-odzyskiwanie-usunietych` — sprawdzony

- **Kontrakt:** po ⅓ za reflog, dalsze miejsca i ocenę, czy obiekt jeszcze istnieje.
- **Stary grader:** poprawne 0,83; 0,83; 0,83; 0,67; błędne 0; 0,83; 0,33; 0,33; 0,17; 0.
- **Zmiana i dowód:** dalszym miejscem jest też zdalna gałąź lub klon; teza, że obiekty nigdy nie znikają, nie zalicza oceny. Mistral: 0,83 → 1.

### 1006. `hurtownia-u-ziarno-faktu` — sprawdzony

- **Kontrakt:** po ⅓ za mechanizm, wykrycie na danych i poprawny raport.
- **Stary grader:** poprawne 0,67; 0,83; 0,67; 0,67; błędne 0; 0,5; 0,17; 0,5; 0; 0.
- **Zmiana i dowód:** `SUM(DISTINCT …)` podane jako sposób na każdy przypadek nie zalicza raportu. Mistral: 0,83 → 1.

### 1007. `pbi-h-tabela-kalendarza` — sprawdzony

- **Kontrakt:** po ⅓ za tabelę dat, ciągłość i powiązanie z faktami.
- **Stary grader:** poprawne 0,4; 1; 0,6; 0,8; błędne 0; 0,6; 0,2; 0,2; 0; 0,2.
- **Zmiana i dowód:** nazwa trybu klasycznego nie jest wymagana. Teza, że oznaczenie jest konieczne zawsze, nadal ogranicza ocenę do 0,5. Mistral: 0,8 → 1.

### 1008. `alg-h-tablica-mieszajaca-pamiec` — sprawdzony

- **Kontrakt:** po ½ za co najmniej dwa źródła narzutu i sposób zmniejszenia ze stałym dostępem.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 1; błędne 0; 0,75; 0; 0,25; 0; 0.
- **Zmiana i dowód:** lista haseł nie przechodzi; przyjęte są też typy proste i rozmiar podany z góry. Mistral: 1 → 1.

### 1009. `gh-znajdz-mechanizm-retry` — sprawdzony

- **Kontrakt:** polecenia `gh`, `HTTPAdapter`, `max_retries`, 3 ponowienia i 4 próby.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,4; 0,11; 0,78; 0,4; 0,4; 0,4.
- **Zmiana i dowód:** ocena bez zmian; doszło odrzucenie odpowiedzi, która powtarza polecenie (dotychczas 0,4). Mistral: 1 → 1.

### 1010. `grpc-h-blad-bez-tresci` — sprawdzony

- **Kontrakt:** po ½ za kod statusu ze szczegółami i rozróżnienie błędów trwałych od przejściowych.
- **Stary grader:** poprawne 1; 0,75; 0,75; 1; błędne 0; 0,75; 0; 0,5; 0,25; 0.
- **Zmiana i dowód:** metadane nie są wymagane; ponawianie każdego błędu tak samo nie zalicza drugiego punktu. Mistral: 1 → 1; odpowiedź mówi o HTTP, nie o gRPC, bo polecenie nie nazywa technologii.

### 1011. `pbi-u-model-dla-wielu-odbiorcow` — sprawdzony

- **Kontrakt:** po ½ za wspólny model z definicjami miar i trudność jego utrzymania.
- **Stary grader:** poprawne 0,8; 0,8; 0,8; 0,6; błędne 0,2; 0,6; 0,2; 0,6; 0,2; 0.
- **Zmiana i dowód:** odpowiedź „nie ma trudności” nie zalicza drugiego punktu. Mistral: 1 → 1.

### 1012. `alg-h-pamiec-quicksort` — sprawdzony

- **Kontrakt:** po ½ za przypadek głębokości liniowej i poprawkę.
- **Stary grader:** poprawne 0,8; 0,6; 0,4; 0,4; błędne 0,2; 0,6; 0; 0,4; 0; 0,2.
- **Zmiana i dowód:** poprawką jest rekurencja na mniejszej części albo lepszy wybór pivota; rekurencja najpierw na większej nie zalicza. Mistral: 1 → 1.

### 1013. `linux-u-ulimit-proces` — sprawdzony

- **Kontrakt:** po ½ za limit ustalony przy starcie procesu i zmianę we właściwym miejscu z restartem.
- **Stary grader:** poprawne 0,83; 0,83; 0,67; 0,67; błędne 0,17; 0,67; 0; 0,33; 0; 0.
- **Zmiana i dowód:** weryfikacja nie jest wymagana, bo polecenie o nią nie pyta. Mistral: 1 → 1.

### 1014. `pg-rls-statycznie` — sprawdzony

- **Kontrakt:** włączenie RLS, polityka na właściciela i domyślna odmowa; 0/1.
- **Stary grader:** poprawne 0; 0; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** dotychczas 0 dawały `WITH CHECK` z tym samym warunkiem, `session_user`, `current_user::text` i inne opisy domyślnej odmowy. Mistral: 1 → 1.

### 1015. `pbi-v-kontekst-filtru` — sprawdzony

- **Kontrakt:** po ½ za wpływ kontekstu i jawną kontrolę filtrów.
- **Stary grader:** poprawne 1; 1; 0,75; 0,5; błędne 0; 0,5; 0; 0,5; 0; 0,25.
- **Zmiana i dowód:** KEEPFILTERS nie jest jedyną drogą. Teza, że filtr nigdy nie jest nadpisywany, nadal ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1016. `alg-h-sortowanie-stabilne` — sprawdzony

- **Kontrakt:** po ½ za brak stabilności i nazwę stabilnego algorytmu.
- **Stary grader:** poprawne 0,75; 1; 0,75; 0,75; błędne 0,5; 0,75; 0; 0,5; 0; 0.
- **Zmiana i dowód:** nazwy algorytmów niestabilnych nie są wymagane; heapsort jako stabilny nie przechodzi. Mistral: 1 → 1.

### 1017. `git-u-rebase-push-force` — sprawdzony

- **Kontrakt:** po ⅓ za nową historię na serwerze, `--force` i `--force-with-lease`.
- **Stary grader:** poprawne 1; 0,5; 0,5; 0,75; błędne 0,25; 0,25; 0,5; 0,5; 0,25; 0,25.
- **Zmiana i dowód:** każdy wariant jest oceniany osobno; zamienione opisy nie przechodzą. Zachowano osłonę błędnej tezy o utracie commitów przy pobraniu. Mistral: 1 → 1.

### 1018. `hurtownia-h-mostek-tabela` — sprawdzony

- **Kontrakt:** po ⅓ za tabelę mostkową, historię przypisań i sposób na brak dublowania.
- **Stary grader:** poprawne 0,5; 0,5; 0,25; 0,25; błędne 0; 0,25; 0; 0,25; 0; 0.
- **Zmiana i dowód:** wagi można zastąpić pominięciem mostka w sumach całkowitych. Mistral: 0,75 → 1.

### 1019. `pbi-h-kolumna-obliczana` — sprawdzony

- **Kontrakt:** po ½ za kontekst wiersza i pobranie wartości (`RELATED`, `LOOKUPVALUE`).
- **Stary grader:** poprawne 0,5; 0,5; 0,25; 0,25; błędne 0; 0,5; 0; 0,25; 0; 0.
- **Zmiana i dowód:** nazwa relacji wiele-do-jednego nie jest wymagana. Teza o kierunku zgodnym z relacją nadal ogranicza ocenę do 0,5. Mistral: 0,75 → 1; przykład `MAX(RELATEDTABLE(…))` ma błędną składnię, ale przyczyna i `RELATED` są poprawne.

### 1020. `py-v-obiekt-mutowalny-w-kluczu` — sprawdzony

- **Kontrakt:** ½ za zmieniony hash i po ¼ za dwie strategie.
- **Stary grader:** poprawne 0,8; 1; 0,8; 0,4; błędne 0,2; 0,6; 0,2; 0,6; 0; 0.
- **Zmiana i dowód:** strategią jest też wyjęcie wpisu przed zmianą i ponowne wstawienie. Mistral: 1 → 1.

### 1021. `gh-pr-analiza` — sprawdzony

- **Kontrakt:** filtry `gh pr list`, pliki PR i postępowanie po przekroczeniu limitów.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,5; 0; 0; 0,5; 0; 0,5.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

### 1022. `grpc-v-rownowazenie-polaczen` — sprawdzony

- **Kontrakt:** po ½ za jedno długie połączenie i rozdzielanie pojedynczych wywołań.
- **Stary grader:** poprawne 1; 0,75; 1; 1; błędne 0; 1; 0,5; 0,5; 0; 0,25.
- **Zmiana i dowód:** lista haseł nie przechodzi; ograniczenie wieku połączenia jest przyjmowane. Mistral: 0,5 → 0,5; odpowiedź wskazuje przywiązanie sesji do klucza, a nie jedno długie połączenie.

### 1023. `pbi-v-bezpieczenstwo-wierszy` — sprawdzony

- **Kontrakt:** po ½ za role z tożsamością użytkownika i miejsce, w którym RLS zawodzi.
- **Stary grader:** poprawne 0,75; 0,75; 0,75; 0,75; błędne 0; 0,5; 0; 0,5; 0; 0.
- **Zmiana i dowód:** lukami są też role z prawem edycji i tabele bez relacji. Teza, że każda tabela musi mieć regułę, nadal ogranicza ocenę do 0,5. Mistral: 0,75 → 1; polecenie nie wymienia Power BI i odpowiedź mówi o modelu AI, ale zasady dostępu i luki są poprawne.

### 1024. `algorytmika-h-zla-funkcja-hashujaca` — sprawdzony

- **Kontrakt:** po ½ za skupienie kluczy w kilku kubełkach i średnią ok. 103.
- **Stary grader:** poprawne 0,6; 0,4; 0,2; 0,4; błędne 0; 0,8; 0,2; 0,4; 0,2; 0.
- **Zmiana i dowód:** lawinowość i lepsza funkcja nie są wymagane. Mistral: 1 → 1.

### 1025. `linux-bash-real-sum` — sprawdzony

- **Kontrakt:** skrypt daje właściwą sumę i `id` na trzech zestawach danych.
- **Stary grader:** poprawne 0; 1; 0; 1; błędne 0,5; 0,5; 0,5; 0,5; 0,5; 0,5.
- **Zmiana i dowód:** piaskownica odrzucała `#!/bin/bash` jako ścieżkę absolutną, więc poprawny skrypt dostawał 0; pierwszy wiersz jest teraz pomijany. Mistral: 1 → 1.

### 1026. `pg-v-autovacuum-blokada` — sprawdzony

- **Kontrakt:** po ⅓ za martwe wiersze, rolę autovacuum i odzyskanie miejsca.
- **Stary grader:** poprawne 0,75; 1; 0,5; 1; błędne 0; 1; 0,25; 0,5; 0,25; 0,25.
- **Zmiana i dowód:** lista haseł nie przechodzi; ponowny DELETE nie jest naprawą. Mistral: 0,75 → 1.

### 1027. `gcp-u-sa-impersonacja` — sprawdzony

- **Kontrakt:** po ½ za Token Creator u wywołującego i role konta docelowego do zasobów.
- **Stary grader:** poprawne 0,5; 1; 0,5; 1; błędne 0; 0,5; 0; 0,5; 0; 0.
- **Zmiana i dowód:** role konta docelowego mogą być opisane w dowolnym szyku. Mistral: 0,5 → 1.

### 1028. `kod-v-kolejka-i-ponowienia` — sprawdzony

- **Kontrakt:** po ½ za dostarczenie co najmniej raz i idempotentnego odbiorcę.
- **Stary grader:** poprawne 0,8; 0,6; 0,2; 0,6; błędne 0,2; 0,8; 0; 0,4; 0; 0.
- **Zmiana i dowód:** outbox nie jest wymagany; zwiększenie liczby prób nie zalicza zmiany. Mistral: 0,8 → 1.

### 1029. `git-h-blokada-indeksu` — sprawdzony

- **Kontrakt:** po ½ za sprawdzenie działających procesów i usunięcie pliku dopiero potem.
- **Stary grader:** poprawne 0,75; 0,5; 0,5; 0,5; błędne 0; 0,75; 0,25; 0; 0; 0.
- **Zmiana i dowód:** usunięcie blokady bez sprawdzenia nie zalicza żadnego punktu. Mistral: 1 → 1.

### 1030. `hurtownia-v-late-arriving` — sprawdzony

- **Kontrakt:** po ½ za nieaktualny agregat i dwa elementy projektu (przeliczenie, data zdarzenia, oznaczenie, okno).
- **Stary grader:** poprawne 0,2; 0,2; 0,4; 0,2; błędne 0; 0,4; 0; 0; 0; 0.
- **Zmiana i dowód:** zapis faktu z dzisiejszą datą nie zalicza projektu. Mistral: 0,6 → 1.

### 1031. `azure-h-replikacja-a-odczyt-po-przelaczeniu` — sprawdzony

- **Kontrakt:** po ⅓ za dysk tylko w regionie, asynchroniczne GRS i plan odtworzenia.
- **Stary grader:** poprawne 0,6; 0,6; 0,4; 0,8; błędne 0; 0,6; 0; 0,4; 0; 0.
- **Zmiana i dowód:** Site Recovery można zastąpić kopią lub migawkami w drugim regionie. Zachowano osłonę tezy o dysku z georeplikacją. Mistral: 0,6 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstało 100 poprawnych i 100 błędnych odpowiedzi w innym stylu. Pierwszy wynik, przed poprawkami: 70 ze 100 poprawnych dostało 1, a wszystkie 100 błędnych odrzucono. Stare gradery dały temu zestawowi 21 i 99, a próbom autora 32 ze 100 i 186 z 200. Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem 42 z 50 dostały 1. Pięć z ośmiu pozostałych było błędem gradera (984, 990, 993, 994, 1027); poprawiono je. Teraz pełną ocenę ma 47 z 50. Trzy odpowiedzi (985, 1003, 1022) są błędne albo niepełne.

- Nowe sformułowanie poprawnej odpowiedzi tekstowej może nadal stracić jedno kryterium: na nieznanym zestawie zdarzyło się to w 30 ze 100 przypadków, a u Mistrala w 5 z 50, przed poprawkami.
- Kilka poleceń nie nazywa technologii (985, 990, 1010, 1022, 1023, 1029). Rubryki przyjmują poprawną odpowiedź dla innej niż we wzorcu, a recenzent powinien ocenić, czy polecenie nie wymaga doprecyzowania.
- `find` i `rm` są sprawdzane jako argumenty, bez uruchamiania, a `gh` działa na atrapie API.

## Sprawdzenia zbiorcze

Obie partie, 982–1031 i 1032–1044, sprawdzono razem.

- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 18 287 zaliczonych, 5 porażek, 249 pominiętych, 1 xfail. Na czystym `e544159`: 17 565 zaliczonych i 0 porażek.
- **Porażki:** dwie dotyczą karty 1035 z partii 1032–1044. `test_0819` wykrył, że zdanie „To zależy od kontekstu i od wymagań” dostaje 0,5 w karcie 1015; rubryka wymaga teraz mowy o filtrach. `test_p3` odrzucił nazwę zmiennej zastrzeżoną dla dawnej skali. `test_1378` nie dostał wolnego miejsca w piaskownicy przy pracy równoległej i przeszedł po ponowieniu.
- **Po poprawkach:** próby obu partii, pliki z porażkami i wszystkie testy wymieniające którąś z 63 kart: 1180 zaliczonych, 0 porażek, 15 pominiętych. Pełnego przebiegu po nich nie powtórzono.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 352 zaliczone, 16 porażek, 19 pominiętych; te same 16 porażek występuje na czystym `e544159`.
- **Manifest zadań:** zmieniło się 49 wpisów, wszystkie z partii (bez `gh-pr-analiza`); etykieta `ts-b02dc863d739`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 26/26 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Ciąg dalszy: [karty 1032–1044](rozszerzenie-core-v1-1032-1044.md).
