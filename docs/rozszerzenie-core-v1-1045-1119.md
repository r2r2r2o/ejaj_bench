# Rozszerzenie `core-v1`: partia 1045–1119

Kontynuacja [kart 1032–1044](rozszerzenie-core-v1-1032-1044.md). **Postęp: 75/75 wybranych; 75/75 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Poza kandydatami rdzenia, kartami 1–1044 i wcześniejszymi duplikatami rejestr miał 482 zadania: 459 tekstowych z uciętą odpowiedzią (`length`) w `bench-20261211-155835.json` oraz 23 bez generacji (Java 8, Kotlin 7, PostgreSQL 8). Uciętych odpowiedzi nie użyto.

**Narzędzia:** JDK Temurin 21.0.13.1 i `kotlinc` 2.0.21 pobrano do `tools/jdk` i `tools/kotlinc` (poza Git), z sumami SHA-256 zgodnymi z publikowanymi. PostgreSQL działa przez PGlite z `tools/pg`. Wzorce wszystkich 23 zadań przechodzą w izolacji. Izolacja nie podąża za dowiązaniami symbolicznymi, więc katalogi narzędzi muszą być prawdziwe.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją, z klonu `e756b80`. Ustawienia jak w partii 982–1031: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Przed generacją wyznaczono według reguły 10 95 zadań (75 miejsc i 20 rezerw), na podstawie rejestru i poleceń. Pominięto `soap-pulapka-document-literal` i `gh-znajdz-zmienna-srodowiskowa`, bo te same ustawienia ucięły je wcześniej. Dwie wcześniejsze próby przerwano: pierwszą z powodu dowiązań do narzędzi, drugą po zatrzymaniu procesu. Ich wyników nie użyto.

Wynik: `results/core-v1-1045-1119/bench-20261224-151745.json` i `runspec-a2a450626f8d.json`. 93 z 95 odpowiedzi mają zakończenie `stop`, wszystkie 95 mają ocenę `scored`. Ucięte zostały dwie rezerwy: `aws-h-budzet-vs-blokada` i `grpc-u-obserwowalnosc`.

## Dobór

`dobor_rozszerzenia_rdzenia.py --nastepna 15` na powyższym przebiegu: po 15 kart na grupę.

### Reguła doboru 10

Jak [reguła 8](rozszerzenie-core-v1-932-981.md#reguła-doboru-8), a Wykonanie bierze też `java`, `kotlin` i `postgres`, bo zadania pozostałych rodzajów się skończyły. Dziedziny grup tekstowych się nie zmieniły.

Reguły od 2 w górę nie sięgają do dziedzin reguły 1. Zostały w nich 104 wolne zadania (logika, polski, statystyka, CSV, YAML i inne); ich włączenie wymaga decyzji użytkownika.

Siedem zadań uznano za bliskie duplikaty po porównaniu samych poleceń, przed odczytaniem odpowiedzi. Po porównaniu pełnych poleceń i wzorców sześć zostaje wykluczonych, a jedno użytkownik zgodził się przywrócić:

- `azure-h-prywatny-punkt` → `azure-h-private-endpoint-a-dns` (karta 628): **przywrócone do następnej partii.** Tu trzeba samodzielnie wskazać prywatny punkt końcowy, a karta 628 podaje go w poleceniu i pyta tylko o DNS. Zadanie jest w `PIERWSZENSTWO`, więc w regule 11 idzie pierwsze w swojej grupie.
- `ts-v-never-wyczerpanie` → `ts-h-wyczerpujaca-unia`: błąd kompilacji przy nieobsłużonym wariancie.
- `grpc-v-deadline-propagacja` → `grpc-v-deadline-przez-posrednika`: termin gubiony przez usługę pośrednią.
- `grpc-h-strumien-wolny-konsument` i `grpc-h-streaming-bez-backpressure` → `grpc-u-backpressure-strumien`: szybki serwer i wolny klient.
- `java-u-poziom-izolacji` → `postgres-v-read-committed-i-niepowtarzalny-odczyt` (karta 1103): niespójna suma i poziom izolacji.
- `java-v-flaga-stopu` → `java-u-watki-a-widocznosc`: wątek nie widzi zmiany flagi.

Najbliższe pary, które zostały: 1100 i 620 (zimny start: tu VPC, dwie zmiany i rola pamięci), 1108 i 545 (deadline w gRPC: tu szybki serwer i kolejki), 1080 i 554 (Storage Queue: tu kolejność), 1059 i 840 (zliczanie znaków w Javie i C++), 1045 i 1110 (dziedziczenie ról w GCP i Azure), 1051 i 1066 (zmiana czasu: termin i harmonogram).

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne. Powstały przed graderem i przed odczytaniem odpowiedzi Mistrala. Próby Javy, Kotlina i PostgreSQL mają znacznik `toolchain` i bez narzędzi są pomijane, więc nie wchodzą do pełnego przebiegu `-m "not toolchain"`.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 1045 | Liczby | `gcp-v-iam-dziedziczenie` | 5 | sprawdzony; poprawiono rubrykę |
| 1046 | Logika | `py-u-domkniecie-petla-pozniej` | 6 | sprawdzony; poprawiono rubrykę |
| 1047 | Język | `prog-czyszczenie-kodu` | 3 | sprawdzony; poprawiono rubrykę |
| 1048 | Struktury | `hurtownia-v-agregaty-vs-szczegol` | 5 | sprawdzony; poprawiono rubrykę |
| 1049 | Wykonanie | `kt-pulapka-listof-var` | 4 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1050 | Liczby | `azure-v-partycja-klucza` | 5 | sprawdzony; poprawiono rubrykę |
| 1051 | Logika | `kod-v-strefy-czasowe-dst` | 5 | sprawdzony; poprawiono rubrykę |
| 1052 | Język | `linux-edge-quoting` | 4 | sprawdzony; poprawiono rubrykę |
| 1053 | Struktury | `grpc-v-metadane-sekret` | 5 | sprawdzony; poprawiono rubrykę |
| 1054 | Wykonanie | `java-pulapka-equals` | 4 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1055 | Liczby | `aws-u-multiaccount-strategia` | 6 | sprawdzony; poprawiono rubrykę |
| 1056 | Logika | `py-h-is-a-rowne` | 4 | sprawdzony; poprawiono rubrykę |
| 1057 | Język | `git-blame-log` | 2 | sprawdzony; poprawiono rubrykę |
| 1058 | Struktury | `postgres-h-autovacuum-blokada` | 4 | sprawdzony; poprawiono rubrykę |
| 1059 | Wykonanie | `java-hashmap-czestosc` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1060 | Liczby | `gcp-u-multi-tenant` | 6 | sprawdzony; poprawiono rubrykę |
| 1061 | Logika | `kod-u-restart-w-srodku-transakcji` | 6 | sprawdzony; poprawiono rubrykę |
| 1062 | Język | `prog-testowanie` | 2 | sprawdzony; poprawiono rubrykę |
| 1063 | Struktury | `hurtownia-u-ładowanie-przyrostowe` | 6 | sprawdzony; poprawiono rubrykę |
| 1064 | Wykonanie | `pg-generate-series` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1065 | Liczby | `azure-blob-upload` | 2 | sprawdzony; poprawiono rubrykę |
| 1066 | Logika | `kod-v-daty-ktorych-nie-ma` | 5 | sprawdzony; poprawiono rubrykę |
| 1067 | Język | `linux-v-uprawnienia-suid` | 5 | sprawdzony; poprawiono rubrykę |
| 1068 | Struktury | `grpc-u-ponowienia-bezpieczne` | 6 | sprawdzony; poprawiono rubrykę |
| 1069 | Wykonanie | `pg-pulapka-count-null` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1070 | Liczby | `aws-u-koszty-nat-gateway` | 6 | sprawdzony; poprawiono rubrykę |
| 1071 | Logika | `c-v-ub-znika-przy-optymalizacji` | 5 | sprawdzony; poprawiono rubrykę |
| 1072 | Język | `git-h-drzewo-niezmienione` | 4 | sprawdzony; poprawiono rubrykę |
| 1073 | Struktury | `pg-u-blokada-a-transakcja` | 6 | sprawdzony; poprawiono rubrykę |
| 1074 | Wykonanie | `kt-dane-dane-klasa` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1075 | Liczby | `gcp-u-potok-danych-idempotentny` | 6 | sprawdzony; poprawiono rubrykę |
| 1076 | Logika | `ts-v-rozpoznanie-unii-funkcja` | 5 | sprawdzony; poprawiono rubrykę |
| 1077 | Język | `linux-v-liczba-otwartych-plikow` | 5 | sprawdzony; poprawiono rubrykę |
| 1078 | Struktury | `hurtownia-h-duplikat-a-klucz` | 4 | sprawdzony; poprawiono rubrykę |
| 1079 | Wykonanie | `kt-null-safety` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1080 | Liczby | `azure-h-kolejka-a-kolejnosc` | 4 | sprawdzony; poprawiono rubrykę |
| 1081 | Logika | `java-v-pauzy-zbieracza` | 5 | sprawdzony; poprawiono rubrykę |
| 1082 | Język | `git-real-ignore` | 2 | sprawdzony; bez zmian w graderze |
| 1083 | Struktury | `grpc-h-wersja-komunikatu` | 3 | sprawdzony; poprawiono rubrykę |
| 1084 | Wykonanie | `pg-window-function` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1085 | Liczby | `aws-lambda-limit` | 2 | sprawdzony; poprawiono rubrykę |
| 1086 | Logika | `c-h-sizeof-tablicy-w-funkcji` | 4 | sprawdzony; poprawiono rubrykę |
| 1087 | Język | `linux-v-ograniczenia-cgroup` | 5 | sprawdzony; poprawiono rubrykę |
| 1088 | Struktury | `postgres-h-jsonb-bez-indeksu` | 4 | sprawdzony; poprawiono rubrykę |
| 1089 | Wykonanie | `kt-pulapka-equals` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1090 | Liczby | `gcp-h-rola-podstawowa` | 4 | sprawdzony; poprawiono rubrykę |
| 1091 | Logika | `ts-v-infer-warunkowy` | 5 | sprawdzony; poprawiono rubrykę |
| 1092 | Język | `git-v-gitignore-juz-sledzone` | 5 | sprawdzony; poprawiono rubrykę |
| 1093 | Struktury | `hurtownia-v-fakt-bez-faktu` | 5 | sprawdzony; poprawiono rubrykę |
| 1094 | Wykonanie | `pg-pulapka-limit-offset` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1095 | Liczby | `azure-u-odtwarzanie-po-awarii` | 6 | sprawdzony; poprawiono rubrykę |
| 1096 | Logika | `java-u-kontekst-ladowania` | 6 | sprawdzony; poprawiono rubrykę |
| 1097 | Język | `linux-u-ogon-potoku` | 6 | sprawdzony; poprawiono rubrykę |
| 1098 | Struktury | `grpc-u-uwierzytelnianie-maszynowe` | 6 | sprawdzony; poprawiono rubrykę |
| 1099 | Wykonanie | `pg-agregacja-having` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1100 | Liczby | `aws-u-lambda-cold-start` | 6 | sprawdzony; poprawiono rubrykę |
| 1101 | Logika | `c-h-przeciek-o-jeden-bajt` | 4 | sprawdzony; poprawiono rubrykę |
| 1102 | Język | `git-u-repozytorium-czesciowe` | 6 | sprawdzony; poprawiono rubrykę |
| 1103 | Struktury | `postgres-v-read-committed-i-niepowtarzalny-odczyt` | 5 | sprawdzony; poprawiono rubrykę |
| 1104 | Wykonanie | `java-hello-main` | 1 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1105 | Liczby | `gcp-v-limity-kwoty` | 5 | sprawdzony; poprawiono rubrykę |
| 1106 | Logika | `ts-u-strukturalne-rownanie` | 6 | sprawdzony; poprawiono rubrykę |
| 1107 | Język | `linux-ps-zabij` | 2 | sprawdzony; poprawiono rubrykę |
| 1108 | Struktury | `grpc-h-deadline-rozpycha-sie` | 4 | sprawdzony; poprawiono rubrykę |
| 1109 | Wykonanie | `kt-mapa-grupowanie` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1110 | Liczby | `azure-h-rola-a-zakres` | 4 | sprawdzony; poprawiono rubrykę |
| 1111 | Logika | `java-v-strumien-nie-startuje` | 5 | sprawdzony; poprawiono rubrykę |
| 1112 | Język | `linux-edge-exit-code` | 2 | sprawdzony; poprawiono rubrykę |
| 1113 | Struktury | `postgres-h-indeks-nieuzywany` | 4 | sprawdzony; poprawiono rubrykę |
| 1114 | Wykonanie | `pg-typ-jsonb` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1115 | Liczby | `aws-cli-cloudwatch` | 3 | sprawdzony; poprawiono rubrykę |
| 1116 | Logika | `c-u-wskaznik-na-wskaznik` | 6 | sprawdzony; poprawiono rubrykę |
| 1117 | Język | `linux-u-przestrzen-nazw` | 6 | sprawdzony; poprawiono rubrykę |
| 1118 | Struktury | `grpc-pulapka-http1` | 4 | sprawdzony; poprawiono rubrykę |
| 1119 | Wykonanie | `java-interface-ksztalt` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |

## Karty i dowody

Próby: `tests/test_core_extension_1045_1119.py`, `JSONdata/test_data/fixtures/core-extension-1045-1119.json` i `core-extension-1045-1119-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_1045_1119.py`.

**Stary grader** to oceny z `e756b80`: najpierw dwie próby autora i dwie kontrolne (poprawne), potem cztery i dwie (błędne). Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (Java, Kotlin i PostgreSQL: 0, poza brakiem komentarza w karcie 1049). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 1045. `gcp-v-iam-dziedziczenie` — sprawdzony

- **Kontrakt:** po ½ za dziedziczenie ról w dół i mechanizm, który odbiera dostęp mimo roli.
- **Stary grader:** poprawne 1; 0,5; 0,75; 0,5; błędne 0; 0,5; 0,5; 0; 0; 0.
- **Zmiana i dowód:** mechanizmem jest polityka deny, warunek, VPC-SC albo brak uprawnienia w roli; teza o nadpisywaniu ról nie zalicza dziedziczenia. Mistral: 0,75 → 1; odpowiedź mówi o Azure DevOps, bo polecenie nie nazywa chmury, ale dziedziczenie i pierwszeństwo odmowy są opisane trafnie.

### 1046. `py-u-domkniecie-petla-pozniej` — sprawdzony

- **Kontrakt:** po ¼ za późne wiązanie, wartość domyślną liczoną przy definicji, wspólną listę `[]` i co najmniej dwa rozwiązania z wadami.
- **Stary grader:** poprawne 0,4; 0,6; 0,6; 0,6; błędne 0; 0,6; 0,2; 0; 0; 0.
- **Zmiana i dowód:** nie trzeba wymieniać wszystkich rozwiązań wzorca. Mistral: 0,6 → 1.

### 1047. `prog-czyszczenie-kodu` — sprawdzony

- **Kontrakt:** po ⅓ za każdy z trzech trafnych problemów: nazwy, `is not None`, pętla po indeksach, lista składana, brak typów lub opisu.
- **Stary grader:** poprawne 1; 0,33; 0,33; 0,67; błędne 0; 1; 0,33; 0,33; 0; 0.
- **Zmiana i dowód:** sama lista haseł dawała 1; wzorzec był taką listą, więc zadanie dostało pełną odpowiedź wzorcową. Mistral: 1 → 1.

### 1048. `hurtownia-v-agregaty-vs-szczegol` — sprawdzony

- **Kontrakt:** po ½ za co najmniej dwie przyczyny i sposób rozstrzygnięcia od szczegółu lub źródła.
- **Stary grader:** poprawne 0,8; 0,4; 0,8; 1; błędne 0; 1; 0,6; 0; 0; 0.
- **Zmiana i dowód:** lista haseł nie przechodzi, a przeliczenie agregatu nie jest wymagane. Mistral: 1 → 1.

### 1049. `kt-pulapka-listof-var` — sprawdzony

- **Kontrakt:** program używa `val b = a` i `b.add(4)`, daje trzy linie także dla innego elementu, a komentarz wyjaśnia wspólny obiekt; bez komentarza najwyżej ½.
- **Stary grader:** poprawne 0; 1; 1; 0; błędne 1; 0; 1; 0; 1; 0.
- **Zmiana i dowód:** dotychczas liczyło się tylko wyjście: przechodził wynik wpisany na sztywno i program bez komentarza. Mistral: 1 → 1.

### 1050. `azure-v-partycja-klucza` — sprawdzony

- **Kontrakt:** po ½ za gorącą partycję i dobór klucza (dwie z cech: liczność, równy rozkład, zgodność z zapytaniami).
- **Stary grader:** poprawne 0,6; 0,6; 0,4; 0,8; błędne 0,2; 0,6; 0,2; 0,4; 0,4; 0,2.
- **Zmiana i dowód:** zapytania międzypartycyjne nie są wymagane. Mistral: 1 → 1; odpowiedź mówi o MongoDB, bo polecenie nie nazywa usługi.
- **Poprawka (2026-12-25):** teza, że zapytania bez klucza trafiają do jednego serwera, odbiera punkt za gorącą partycję: takie zapytania idą do wszystkich partycji. Mistral: 1 → 0,5.

### 1051. `kod-v-strefy-czasowe-dst` — sprawdzony

- **Kontrakt:** po ½ za zmianę czasu i liczenie w strefie lub UTC.
- **Stary grader:** poprawne 0,75; 1; 0,75; 0,75; błędne 0; 0,75; 0; 0; 0; 0.
- **Zmiana i dowód:** osobna diagnoza przesunięcia o dzień nie jest wymagana. Teza „30 dni to zawsze 30 × 24 h” nadal ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1052. `linux-edge-quoting` — sprawdzony

- **Kontrakt:** po ⅓ za podział na słowa, jeden element w cudzysłowie i bezpieczną pętlę.
- **Stary grader:** poprawne 0,67; 1; 1; 0,67; błędne 0,33; 0,67; 0,67; 0; 0; 0,33.
- **Zmiana i dowód:** pętla po wyniku `ls` lub `find` w podstawieniu nie zalicza kodu. Mistral: 1 → 1.

### 1053. `grpc-v-metadane-sekret` — sprawdzony

- **Kontrakt:** po ⅓ za rozdzielenie metadanych, zawężone lub krótkotrwałe poświadczenia i ochronę logów.
- **Stary grader:** poprawne 1; 1; 0,8; 0,4; błędne 0,4; 0,6; 0,4; 0,2; 0,4; 0,2.
- **Zmiana i dowód:** kodowanie Base64 albo przekazywanie tokenu wszystkim usługom daje 0. Mistral: 1 → 1.

### 1054. `java-pulapka-equals` — sprawdzony

- **Kontrakt:** dwa `new String`, porównanie `==` i `equals`; wynik sprawdzany także dla różnych napisów; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany w napisie; Java nie miała dotąd narzędzi w izolacji. Mistral: 1 → 1.

### 1055. `aws-u-multiaccount-strategia` — sprawdzony

- **Kontrakt:** po ¼ za strukturę kont, sieć, dostęp i rozliczanie.
- **Stary grader:** poprawne 1; 0,33; 0,33; 0,67; błędne 0,17; 0,67; 0,5; 0,17; 0,17; 0.
- **Zmiana i dowód:** SCP i nazwa Transit Gateway nie są wymagane. Mistral: 1 → 1.

### 1056. `py-h-is-a-rowne` — sprawdzony

- **Kontrakt:** po ⅓ za tożsamość, buforowanie do 256 i wpływ jednostki kompilacji.
- **Stary grader:** poprawne 1; 0,83; 0,67; 0,5; błędne 0,17; 0,5; 0,33; 0,17; 0; 0.
- **Zmiana i dowód:** wyjaśnienie różnicy wersją Pythona nie zalicza trzeciego punktu. Mistral: 0,83 → 1.

### 1057. `git-blame-log` — sprawdzony

- **Kontrakt:** po ½ za `blame` linii 1 pliku `a.txt` i historię tej linii.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0,75; 1; 1; 0,5; 1.
- **Zmiana i dowód:** grader czyta plik i zakres; poprzednio 1 dostawało polecenie dla `b.txt` albo samo `blame`. Mistral: 1 → 1.

### 1058. `postgres-h-autovacuum-blokada` — sprawdzony

- **Kontrakt:** po ½ za to, kto trzyma blokadę, i sposób na ograniczenie czekania.
- **Stary grader:** poprawne 1; 0,75; 0,75; 0,5; błędne 0; 1; 0,5; 0; 0; 0.
- **Zmiana i dowód:** diagnoza przez `pg_locks` nie jest wymagana, bo polecenie o nią nie pyta. Teza, że autovacuum trzyma blokadę do końca, nadal ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1059. `java-hashmap-czestosc` — sprawdzony

- **Kontrakt:** `HashMap` zlicza znaki napisu, a nie stałe; próba także dla `abbb`; kolejność dowolna; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 1; 0; 0; 1.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany na sztywno i liczniki wstawione przez `put`. Mistral: 1 → 1.

### 1060. `gcp-u-multi-tenant` — sprawdzony

- **Kontrakt:** po ½ za model izolacji i miejsce, w którym izolacja jest pozorna.
- **Stary grader:** poprawne 0,8; 0,8; 0,4; 0,4; błędne 0,2; 0,8; 0,2; 0,2; 0,2; 0.
- **Zmiana i dowód:** przeciekiem może być cache, namespace, wspólne konto usługi, kwoty lub zapomniany filtr. Mistral: 0,8 → 1.

### 1061. `kod-u-restart-w-srodku-transakcji` — sprawdzony

- **Kontrakt:** po ½ za okno między API a COMMIT i projekt z kluczem idempotencji oraz zapisanym stanem.
- **Stary grader:** poprawne 0,6; 0,6; 0,2; 0,6; błędne 0,2; 0,4; 0,2; 0,4; 0; 0,2.
- **Zmiana i dowód:** saga i kompensacja nie są wymagane. Mistral: 0,6 → 1.

### 1062. `prog-testowanie` — sprawdzony

- **Kontrakt:** po ¼ za oba rodzaje testów i oba przypadki HTTP; powyżej 5 zdań najwyżej ¾.
- **Stary grader:** poprawne 1; 0,71; 0,71; 0,71; błędne 0,43; 0,71; 0,57; 0,57; 0,43; 0,14.
- **Zmiana i dowód:** zamienione definicje dają 0, a limit zdań z polecenia nie był dotąd sprawdzany. Mistral: 1 → 1.

### 1063. `hurtownia-u-ładowanie-przyrostowe` — sprawdzony

- **Kontrakt:** po ⅓ za kroki z logiem zmian i zapisem idempotentnym, dwa ryzyka i wykrywanie luk.
- **Stary grader:** poprawne 0,67; 0,83; 0,5; 0,67; błędne 0; 0,67; 0,67; 0,17; 0; 0,17.
- **Zmiana i dowód:** filtr po rosnącym `id` nie zalicza kroków, bo pomija aktualizacje i usunięcia. Mistral: 0,83 → 1.

### 1064. `pg-generate-series` — sprawdzony

- **Kontrakt:** pięć liczb parzystych z `generate_series` w kolumnie `n`, rosnąco; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** wszystkie próby dawały właściwy wynik już wcześniej; reguły zachowano we wspólnym sprawdzeniu. Mistral: 1 → 1.

### 1065. `azure-blob-upload` — sprawdzony

- **Kontrakt:** działające `az storage blob upload` i zgodne z nim źródło poświadczeń.
- **Stary grader:** poprawne 1; 1; 1; 0; błędne 0; 0; 0,75; 0; 0; 0.
- **Zmiana i dowód:** `--connection-string` użyty w poleceniu nie wymaga już `--account-name`; sama wzmianka w objaśnieniu się nie liczy. Pozostałe reguły bez zmian. Mistral: 1 → 1.

### 1066. `kod-v-daty-ktorych-nie-ma` — sprawdzony

- **Kontrakt:** po ½ za godzinę, której wiosną nie ma, i godzinę, która jesienią występuje dwa razy.
- **Stary grader:** poprawne 0,6; 0,4; 0; 0,6; błędne 0; 0,2; 0; 0,2; 0; 0.
- **Zmiana i dowód:** przechowywanie reguły i nazwa bazy stref nie są wymagane; zamienione pory roku dają 0. Mistral: 1 → 1.

### 1067. `linux-v-uprawnienia-suid` — sprawdzony

- **Kontrakt:** po ½ za działanie z prawami właściciela i zagrożenie.
- **Stary grader:** poprawne 0,5; 1; 0,5; 0,75; błędne 0; 0,75; 0,5; 0; 0; 0.
- **Zmiana i dowód:** zalecanie SUID jako najbezpieczniejszego nie zalicza zagrożenia. Mistral: 0,75 → 1.

### 1068. `grpc-u-ponowienia-bezpieczne` — sprawdzony

- **Kontrakt:** po ⅓ za to, co wolno ponawiać, tempo ponowień i miejsce cichego uszkodzenia danych.
- **Stary grader:** poprawne 0,6; 0,8; 0,8; 0,8; błędne 0; 0,4; 0,4; 0; 0; 0.
- **Zmiana i dowód:** nie trzeba nazywać okna deduplikacji. Mistral: 1 → 1.

### 1069. `pg-pulapka-count-null` — sprawdzony

- **Kontrakt:** dwie liczby w nazwanych kolumnach, także na bazie z dwoma NULL i powtórzonym miastem; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 1; 1; 0; 1.
- **Zmiana i dowód:** poprzednio przechodziły stałe, `count(DISTINCT)` i `count(*) - 1`. Mistral: 1 → 1.

### 1070. `aws-u-koszty-nat-gateway` — sprawdzony

- **Kontrakt:** po ½ za opłatę za przetworzone dane i endpoint S3.
- **Stary grader:** poprawne 0,83; 0,67; 0,33; 0,67; błędne 0,17; 0,67; 0,5; 0,5; 0,17; 0.
- **Zmiana i dowód:** Flow Logs i liczba stref nie są wymagane; teza, że endpoint jest droższy, nie zalicza poprawki. Mistral: 0,83 → 1.

### 1071. `c-v-ub-znika-przy-optymalizacji` — sprawdzony

- **Kontrakt:** po ⅓ za regułę aliasingu, skutek optymalizacji i poprawkę.
- **Stary grader:** poprawne 1; 0,8; 0,6; 0,6; błędne 0,2; 0,8; 0,2; 0; 0,2; 0.
- **Zmiana i dowód:** poprawką jest `memcpy`, unia albo typ zgodny; drugie rzutowanie nią nie jest. Mistral: 0,8 → 1.

### 1072. `git-h-drzewo-niezmienione` — sprawdzony

- **Kontrakt:** po ½ za co najmniej dwa pola commita i sytuację, w której to się zdarza.
- **Stary grader:** poprawne 1; 1; 0,75; 0,25; błędne 0; 1; 0; 0,75; 0; 0.
- **Zmiana i dowód:** lista haseł dostawała 1. Mistral: 1 → 1.

### 1073. `pg-u-blokada-a-transakcja` — sprawdzony

- **Kontrakt:** po ⅓ za wskazanie blokującego, dojście do źródła łańcucha i ostrożne przerwanie.
- **Stary grader:** poprawne 0,25; 0,5; 0,25; 0,25; błędne 0,25; 0,25; 0; 0,25; 0,25; 0.
- **Zmiana i dowód:** zabicie wszystkich czekających nie zalicza trzeciego punktu. Mistral: 0 → 1; odpowiedź zakłada SQL Server, bo polecenie nie nazywa bazy.

### 1074. `kt-dane-dane-klasa` — sprawdzony

- **Kontrakt:** `data class`, filtr po cenie, wynik także po zmianie cen; 0/1.
- **Stary grader:** poprawne 1; 0; 0; 1; błędne 1; 0; 1; 1; 0; 1.
- **Zmiana i dowód:** poprzednio przechodził napis wpisany na sztywno i `take(2)`. Mistral: 0 → 1.

### 1075. `gcp-u-potok-danych-idempotentny` — sprawdzony

- **Kontrakt:** po ½ za zapis odporny na powtórzenia i obsługę spóźnionych zdarzeń.
- **Stary grader:** poprawne 0,8; 0,4; 0,8; 0,6; błędne 0,6; 0,8; 0,4; 0,4; 0,2; 0,4.
- **Zmiana i dowód:** checkpoint nie jest wymagany; doliczanie do sumy nie zalicza odporności. Mistral: 1 → 1.

### 1076. `ts-v-rozpoznanie-unii-funkcja` — sprawdzony

- **Kontrakt:** po ½ za powód odmowy i dwie różne poprawki.
- **Stary grader:** poprawne 0,5; 1; 0,67; 0,5; błędne 0,17; 0,5; 0,5; 0; 0,17; 0.
- **Zmiana i dowód:** nie trzeba podawać trzech rozwiązań wzorca. Teza, że wystarczy zawęzić argument, ogranicza ocenę do 0,5, także gdy wynika tylko z kodu. Mistral: 0,83 → 0,5; odpowiedź twierdzi, że po `typeof` na argumencie `fn(value)` się kompiluje, co jest błędem.

### 1077. `linux-v-liczba-otwartych-plikow` — sprawdzony

- **Kontrakt:** po ⅓ za usunięty, ale otwarty plik, drugi mechanizm i co najmniej dwa sprawdzenia.
- **Stary grader:** poprawne 1; 0,8; 0,6; 0,8; błędne 0; 0,8; 0; 0,4; 0; 0,2.
- **Zmiana i dowód:** drugim mechanizmem jest zasłonięty katalog, warstwa kontenera albo bufor. Mistral: 0,8 → 0,67; odpowiedź nie wymienia usuniętego pliku trzymanego przez proces.

### 1078. `hurtownia-h-duplikat-a-klucz` — sprawdzony

- **Kontrakt:** po ½ za klucz techniczny nadawany od nowa i to samo zdarzenie biznesowe.
- **Stary grader:** poprawne 1; 1; 0,25; 1; błędne 0,25; 1; 0; 0,25; 0,25; 0.
- **Zmiana i dowód:** lista haseł dostawała 1; naprawa nie jest wymagana, bo polecenie pyta tylko o przyczynę. Mistral: 1 → 1.

### 1079. `kt-null-safety` — sprawdzony

- **Kontrakt:** `?.` i `?: -1` dla `a`, długość `b` bez wartości zastępczej; próba na innych napisach; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziły dwie stałe wypisane wprost. Mistral: 1 → 1.

### 1080. `azure-h-kolejka-a-kolejnosc` — sprawdzony

- **Kontrakt:** po ½ za brak gwarancji kolejności i Service Bus z sesjami.
- **Stary grader:** poprawne 0,75; 0,75; 0,75; 0,5; błędne 0; 0,5; 0,25; 0; 0; 0.
- **Zmiana i dowód:** idempotencja odbiorcy nie jest wymagana, bo polecenie o nią nie pyta. Mistral: 0,5 → 1.

### 1081. `java-v-pauzy-zbieracza` — sprawdzony

- **Kontrakt:** po ½ za zatrzymania odśmiecania i co najmniej dwa sposoby ograniczenia.
- **Stary grader:** poprawne 0,8; 0,6; 0,6; 0,8; błędne 0; 0,6; 0,2; 0; 0; 0,2.
- **Zmiana i dowód:** wywoływanie `System.gc()` nie zalicza drugiego punktu. Mistral: 1 → 1.

### 1082. `git-real-ignore` — sprawdzony

- **Kontrakt:** polecenia tworzą trzy reguły i dodają `build/keep.txt`; wykonywane w repozytorium testowym.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,5; 0,5; 0,5; 0,5; 0,5; 0,5.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

### 1083. `grpc-h-wersja-komunikatu` — sprawdzony

- **Kontrakt:** po ⅓ za numer jako tożsamość pola, zakaz ponownego użycia i nowy numer dla nowego pola.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,5; błędne 0; 1; 0,25; 0,25; 0; 0,25.
- **Zmiana i dowód:** przejęcie numeru usuniętego pola nie zalicza dwóch ostatnich punktów; lista haseł dostawała 1. Mistral: 0,5 → 1.

### 1084. `pg-window-function` — sprawdzony

- **Kontrakt:** suma narastająca po `id`, także gdy kolejność dat jest inna; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziło `OVER (ORDER BY data)`, bo w bazie z zadania daty rosną razem z `id`. Mistral: 1 → 1.

### 1085. `aws-lambda-limit` — sprawdzony

- **Kontrakt:** po ½ za dwie architektury i wybór właściwej dla API synchronicznego.
- **Stary grader:** poprawne 0,67; 1; 0,33; 0,33; błędne 0,33; 0,5; 0,67; 0; 0,33; 0,33.
- **Zmiana i dowód:** wybór kolejki z odpytywaniem jako rozwiązania synchronicznego nie zalicza drugiego punktu. Mistral: 0,33 → 1.

### 1086. `c-h-sizeof-tablicy-w-funkcji` — sprawdzony

- **Kontrakt:** po ⅓ za wskaźnik zamiast tablicy, rachunek 8 / 4 i dwa sposoby przekazania rozmiaru.
- **Stary grader:** poprawne 0,67; 0,5; 0,5; 0,67; błędne 0; 0,5; 0,33; 0,33; 0; 0,33.
- **Zmiana i dowód:** ostrzeżenia kompilatora nie są wymagane; liczy się też wskaźnik na tablicę i wartownik. Mistral: 0,67 → 1.

### 1087. `linux-v-ograniczenia-cgroup` — sprawdzony

- **Kontrakt:** po ¼ za limit procesu, limit grupy, różnicę zakresu i skutek przekroczenia.
- **Stary grader:** poprawne 0,6; 0,4; 0,6; 0,6; błędne 0; 0,8; 0,2; 0,2; 0; 0.
- **Zmiana i dowód:** swap i RSS nie są wymagane; teza, że `ulimit` obejmuje całą usługę jako jedyny mechanizm, daje 0. Mistral: 0,8 → 1.

### 1088. `postgres-h-jsonb-bez-indeksu` — sprawdzony

- **Kontrakt:** po ½ za operator spoza indeksu GIN i poprawkę (`@>` albo indeks na wyrażeniu).
- **Stary grader:** poprawne 0,8; 0,2; 0,2; 0,4; błędne 0; 0,2; 0,2; 0,2; 0; 0.
- **Zmiana i dowód:** selektywność i `ANALYZE` nie są wymagane; wyłączenie skanu sekwencyjnego nie jest poprawką. Mistral: 0,4 → 1.

### 1089. `kt-pulapka-equals` — sprawdzony

- **Kontrakt:** `==`, `===` i `length` obliczone w programie, także po zmianie znaku; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziły stałe `true`, `false`, `3`. Mistral: 1 → 1.

### 1090. `gcp-h-rola-podstawowa` — sprawdzony

- **Kontrakt:** po ⅓ za zbyt szeroką rolę Editor, inne źródło prawa do zmiany IAM i wąskie role.
- **Stary grader:** poprawne 1; 0,8; 0,4; 0,8; błędne 0,2; 0,8; 0,4; 0; 0,2; 0,2.
- **Zmiana i dowód:** zamiana na Owner nie zalicza poprawki. Zachowano osłonę tezy, że Edytor nadaje rolę właściciela. Mistral: 0,6 → 1.

### 1091. `ts-v-infer-warunkowy` — sprawdzony

- **Kontrakt:** po ⅓ za typ elementu, typ zwracany i rozdzielanie unii.
- **Stary grader:** poprawne 0,6; 0,8; 0,8; 0,6; błędne 0; 1; 0,6; 0,6; 0; 0,6.
- **Zmiana i dowód:** teza, że liczy się tylko pierwszy składnik unii, nie zalicza trzeciego punktu; poprzednio dostawała 0,6. Mistral: 0,8 → 1.

### 1092. `git-v-gitignore-juz-sledzone` — sprawdzony

- **Kontrakt:** po ⅓ za plik już śledzony, `git rm --cached` i commit.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,5; błędne 0; 0,75; 0,25; 0,25; 0; 0.
- **Zmiana i dowód:** przepisywanie historii jako jedyna droga nie zalicza sprzątania. Mistral: 1 → 1.

### 1093. `hurtownia-v-fakt-bez-faktu` — sprawdzony

- **Kontrakt:** po ½ za tabelę bez miar i uwagę na ziarno lub powtórzenia.
- **Stary grader:** poprawne 0,8; 1; 0,4; 0,6; błędne 0; 0,8; 0,4; 0; 0; 0.
- **Zmiana i dowód:** nazwa „factless” nie jest wymagana. Mistral: 0,8 → 1.

### 1094. `pg-pulapka-limit-offset` — sprawdzony

- **Kontrakt:** trzy największe kwoty malejąco, także po dodaniu wiersza; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził filtr `kwota >= 100`, który w bazie z zadania daje trzy wiersze. Mistral: 1 → 1.

### 1095. `azure-u-odtwarzanie-po-awarii` — sprawdzony

- **Kontrakt:** po ½ za próbne odtworzenie z pomiarem i co najmniej dwa miejsca rozjazdu.
- **Stary grader:** poprawne 1; 0,8; 0,6; 0,6; błędne 0,2; 0,8; 0,8; 0,4; 0,2; 0,4.
- **Zmiana i dowód:** nie trzeba podawać obu nazw RTO i RPO. Mistral: 1 → 1.

### 1096. `java-u-kontekst-ladowania` — sprawdzony

- **Kontrakt:** po ½ za dwa classloadery i zabezpieczenie.
- **Stary grader:** poprawne 0,6; 0,4; 0,2; 0,6; błędne 0,2; 0,2; 0,2; 0; 0,2; 0.
- **Zmiana i dowód:** zabezpieczeniem jest jedna kopia biblioteki, wspólny interfejs albo serializacja. Mistral: 0,8 → 1.

### 1097. `linux-u-ogon-potoku` — sprawdzony

- **Kontrakt:** po ½ za SIGPIPE i co najmniej dwa rozwiązania.
- **Stary grader:** poprawne 0,5; 0,67; 0,5; 0,5; błędne 0; 0,5; 0,33; 0; 0; 0.
- **Zmiana i dowód:** buforowanie nie jest wymagane; teza o uszkodzonych danych daje 0. Mistral: 0,67 → 1.

### 1098. `grpc-u-uwierzytelnianie-maszynowe` — sprawdzony

- **Kontrakt:** po ⅓ za tożsamość usługi, tożsamość użytkownika i słabe punkty.
- **Stary grader:** poprawne 0,8; 0,8; 0,8; 1; błędne 0,2; 0,8; 0,4; 0; 0,2; 0,4.
- **Zmiana i dowód:** jedno wspólne konto dla usług daje 0. Mistral: 0,8 → 1.

### 1099. `pg-agregacja-having` — sprawdzony

- **Kontrakt:** suma na klienta powyżej 200, malejąco, z powtórzonym imieniem i sumą równą 200; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 1.
- **Zmiana i dowód:** poprzednio przechodziło `>= 200`. Mistral: 1 → 1.

### 1100. `aws-u-lambda-cold-start` — sprawdzony

- **Kontrakt:** po ¼ za każdy z podpunktów a–d.
- **Stary grader:** poprawne 0,67; 0,67; 0,5; 0,5; błędne 0; 0,5; 0,33; 0; 0; 0.
- **Zmiana i dowód:** nazwa ENI nie jest wymagana; w c) liczą się dwie dowolne trafne zmiany. Mistral: 0,83 → 1.
- **Poprawka (2026-12-25):** teza, że każde nowe środowisko tworzy albo konfiguruje własny ENI, odbiera punkty a) i b). Opis dawnego działania i ENI tworzonego raz z funkcją nadal jest poprawny. Mistral: 1 → 0,5.

### 1101. `c-h-przeciek-o-jeden-bajt` — sprawdzony

- **Kontrakt:** po ⅓ za zapis za buforem, co go ukrywa i skutek.
- **Stary grader:** poprawne 0,6; 0,8; 0,4; 0,4; błędne 0; 0,4; 0,6; 0; 0,2; 0,4.
- **Zmiana i dowód:** teza, że `malloc` zawsze rezerwuje element więcej, nie zalicza dwóch ostatnich punktów. Mistral: 1 → 1.

### 1102. `git-u-repozytorium-czesciowe` — sprawdzony

- **Kontrakt:** po ⅓ za mniej pobieranych obiektów, wybrane ścieżki i skutki.
- **Stary grader:** poprawne 0,67; 0,83; 0,67; 0,67; błędne 0; 0,5; 0,33; 0,17; 0; 0.
- **Zmiana i dowód:** sam sparse checkout nie zalicza ograniczenia pobierania. Mistral: 0,83 → 1.

### 1103. `postgres-v-read-committed-i-niepowtarzalny-odczyt` — sprawdzony

- **Kontrakt:** po ½ za migawkę na polecenie i sposób na zgodne sumy.
- **Stary grader:** poprawne 0,8; 0,2; 0,4; 0,6; błędne 0,2; 0,4; 0,6; 0; 0; 0.
- **Zmiana i dowód:** blokada tabeli nie jest wymagana. Zachowano osłonę tezy o `SELECT … FOR SHARE`. Mistral: 0,8 → 1.

### 1104. `java-hello-main` — sprawdzony

- **Kontrakt:** dokładnie jedna linia `Java dziala` z klasy `Main`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** dodatkowa linia wyniku nie przechodzi. Mistral: 1 → 1.

### 1105. `gcp-v-limity-kwoty` — sprawdzony

- **Kontrakt:** po ⅓ za limit platformy, miejsce sprawdzenia i bezpieczne podniesienie.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,25; 1; 0,25; 0,5; 0; 0.
- **Zmiana i dowód:** lista haseł dostawała 1. Teza, że kwoty regionalne sumują się między strefami, nadal ogranicza ocenę do 0,5. Mistral: 0,75 → 1.

### 1106. `ts-u-strukturalne-rownanie` — sprawdzony

- **Kontrakt:** po ⅓ za regułę kształtu, wyjątek składowych prywatnych i skutek dla dublerów.
- **Stary grader:** poprawne 0,67; 0,5; 0,67; 0,5; błędne 0,33; 0,67; 0,17; 0,17; 0,17; 0.
- **Zmiana i dowód:** porównywanie po nazwie albo ignorowanie pól prywatnych nie zalicza wyjątku. Mistral: 1 → 1.

### 1107. `linux-ps-zabij` — sprawdzony

- **Kontrakt:** po ½ za znalezienie procesu z linią polecenia i grzeczny sygnał.
- **Stary grader:** poprawne 1; 1; 0,5; 1; błędne 1; 1; 0; 1; 1; 0.
- **Zmiana i dowód:** poprzednio 1 dostawały `kill -9`, polecenie dla innego procesu i lista haseł. Mistral: 1 → 1.

### 1108. `grpc-h-deadline-rozpycha-sie` — sprawdzony

- **Kontrakt:** po ½ za co najmniej dwie przyczyny i sposób ich rozdzielenia pomiarem.
- **Stary grader:** poprawne 0,8; 0,8; 0,8; 0,6; błędne 0,2; 0,8; 0,8; 0,2; 0,2; 0.
- **Zmiana i dowód:** budżet czasu na etapy nie jest wymagany. Mistral: 1 → 1.

### 1109. `kt-mapa-grupowanie` — sprawdzony

- **Kontrakt:** pary posortowane po liczbie, a przy remisie po słowie; próba na słowach z remisami; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 1; 0; 0; 1.
- **Zmiana i dowód:** dane z zadania nie mają remisu, więc dotychczas przechodziło sortowanie bez drugiego kryterium. Polecenie nie prosi o program, więc przyjęty jest też fragment bez `fun main`. Mistral: 0 → 1.

### 1110. `azure-h-rola-a-zakres` — sprawdzony

- **Kontrakt:** po ⅓ za sumowanie ról, dziedziczenie zakresów i co najmniej dwa kroki diagnostyczne.
- **Stary grader:** poprawne 1; 0,5; 0,5; 0,5; błędne 0,25; 0,25; 0,5; 0; 0; 0.
- **Zmiana i dowód:** odpowiedź „tak” nie zalicza pierwszego punktu. Mistral: 1 → 1.

### 1111. `java-v-strumien-nie-startuje` — sprawdzony

- **Kontrakt:** po ⅓ za leniwość, przyczynę podwójnego liczenia i świadome użycie.
- **Stary grader:** poprawne 0,75; 0,5; 0,5; 1; błędne 0; 0,5; 0,75; 0; 0; 0.
- **Zmiana i dowód:** teza, że strumienia można używać wielokrotnie, nie zalicza trzeciego punktu. Mistral: 0,5 → 1; odpowiedź mówi o LINQ, bo polecenie nie nazywa języka.

### 1112. `linux-edge-exit-code` — sprawdzony

- **Kontrakt:** status ostatniego polecenia i status z `pipefail` w najwyżej trzech zdaniach; 0/1.
- **Stary grader:** poprawne 1; 1; 0; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** przyjęte jest też „bez tej opcji” i „bez niego”. Mistral: 1 → 1.

### 1113. `postgres-h-indeks-nieuzywany` — sprawdzony

- **Kontrakt:** po ⅓ za każdy z trzech trafnych powodów.
- **Stary grader:** poprawne 1; 0,6; 0,8; 0,4; błędne 0; 1; 0,2; 0; 0; 0,2.
- **Zmiana i dowód:** lista haseł dostawała 1. Zachowano osłonę tezy o rzutowaniu `varchar` na `text`. Mistral: 1 → 1.

### 1114. `pg-typ-jsonb` — sprawdzony

- **Kontrakt:** tekst i liczba całkowita w nazwanych kolumnach, także po zmianie dokumentu; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziły stałe `login` i `12`; typy kolumn są nadal sprawdzane. Mistral: 1 → 1.

### 1115. `aws-cli-cloudwatch` — sprawdzony

- **Kontrakt:** start zapytania, okno 15 minut, filtr z grupowaniem, oczekiwanie i obsługa błędu.
- **Stary grader:** poprawne 1; 0,5; 1; 1; błędne 0; 0,5; 0; 0,5; 0; 0.
- **Zmiana i dowód:** `count()` jest równoważne `count(*)`, a grupa logów może być w zmiennej; `jq` szukający nieistniejącej kolumny ogranicza ocenę do 0,5. Mistral: 0,5 → 0,5; `jq` szuka kolumny `count`, której wynik nie ma, więc skrypt wypisze same zera.

### 1116. `c-u-wskaznik-na-wskaznik` — sprawdzony

- **Kontrakt:** po ⅓ za kopię argumentu, zapis pod adres i przypadek, w którym druga wersja zawiedzie.
- **Stary grader:** poprawne 0,6; 0,6; 0,6; 0,2; błędne 0; 0,6; 0,4; 0; 0; 0.
- **Zmiana i dowód:** przypadkiem jest adres innej zmiennej, NULL albo nieudany `malloc`. Mistral: 0,6 → 1.

### 1117. `linux-u-przestrzen-nazw` — sprawdzony

- **Kontrakt:** po ⅓ za przestrzeń nazw montowań, drugi mechanizm i sposób sprawdzenia.
- **Stary grader:** poprawne 0,83; 0,83; 0,83; 0,5; błędne 0; 0,67; 0,33; 0; 0; 0.
- **Zmiana i dowód:** nie trzeba wymieniać wszystkich mechanizmów wzorca. Mistral: 0,83 → 1.

### 1118. `grpc-pulapka-http1` — sprawdzony

- **Kontrakt:** brak HTTP/2 na odcinku przez proxy i jego włączenie; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** ocena bez zmian; doszło odrzucenie listy haseł. Mistral: 1 → 1.
- **Poprawka (2026-12-25):** schemat adresu inny niż `grpc://` i `grpcs://` (np. `grpcpss://`) ogranicza ocenę do 0,5. Mistral: 1 → 0,5.

### 1119. `java-interface-ksztalt` — sprawdzony

- **Kontrakt:** interfejs, klasa `Kwadrat implements Ksztalt` i wywołanie `pole()`, także dla boku 5; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 1; 0; 0; 1.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany w napisie i obwód zamiast pola. Mistral: 1 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstało 150 poprawnych i 150 błędnych odpowiedzi w innym stylu. Pierwszy wynik, przed poprawkami: 119 ze 150 poprawnych dostało 1, a wszystkie 150 błędnych odrzucono. Stare gradery dały temu zestawowi 46 i 141, a próbom autora 67 ze 150 i 261 z 300. Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem 65 z 75 dostało 1. Osiem z dziesięciu pozostałych było błędem gradera (1047, 1072, 1073, 1085, 1098, 1109, 1111, 1117), a jedna pełna ocena była niezasłużona (1076); poprawiono je. Po tych poprawkach pełną ocenę miało 72 z 75, a po poprawkach z 2026-12-25 ma 69. Sześć odpowiedzi (1050, 1076, 1077, 1100, 1115, 1118) jest błędnych albo niepełnych.

Karta 1109 nie prosi o program, więc przyjęty jest też fragment Kotlina bez `fun main`.

**Zmienione starsze testy:** `test_1697`, `test_1698`, `test_1709` i `test_1726` oczekiwały dokładnych ułamków dawnej skali (0,8 i 0,83). Wymagają teraz oceny poniżej 1, zgodnie z ich celem.

- Nowe sformułowanie poprawnej odpowiedzi tekstowej może nadal stracić jedno kryterium: na nieznanym zestawie zdarzyło się to w 29 ze 118 przypadków, a u Mistrala w 7 z 60, przed poprawkami.
- Kilka poleceń nie nazywa technologii (m.in. 1045, 1050, 1067, 1073, 1105, 1111). Mistral odpowiadał wtedy o Azure DevOps, MongoDB, SQL Server albo LINQ. Rubryki przyjmują poprawną odpowiedź dla innej technologii, a recenzent powinien ocenić, czy polecenie nie wymaga doprecyzowania.
- Polecenia `az`, `aws`, `git blame` i `kill` są sprawdzane jako tekst, bez uruchamiania. Typów TypeScript nie kompilowano.
- Zadanie 1047 miało jako wzorzec listę haseł; dostało pełną odpowiedź wzorcową. Polecenie się nie zmieniło.

**Druga opinia (sędzia Qwen):** trzy karty tej partii miały niesłusznie pełną ocenę, poprawioną 2026-12-25: `grpc-pulapka-http1` (1118), `azure-v-partycja-klucza` (1050) i `aws-u-lambda-cold-start` (1100). Szczegóły w [dokumencie 1120–1194](rozszerzenie-core-v1-1120-1194.md#sędzia-qwen-na-odpowiedziach-modelu).

## Sprawdzenia zbiorcze

- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 19 101 zaliczonych, 3 porażki, 120 pominiętych, 1 xfail.
- **Porażki:** `test_0427` (F0076) wykrył błąd nowego gradera karty 1065: wzmianka o `--connection-string` w objaśnieniu wyłączała wymaganie `--auth-mode login`. Teraz liczy się tylko opcja użyta w samym poleceniu. `test_1161` i `test_1419` nie dostały wolnego miejsca w piaskownicy przy pracy równoległej. Po poprawce wszystkie trzy przeszły uruchomione pojedynczo.
- **Po poprawce:** testy wymieniające którąś z 75 kart, próby partii i testy manifestu (204 pliki): 2691 zaliczonych, 1 porażka, 27 pominiętych. Porażka to `test_0342`, także brak miejsca w piaskownicy; przeszedł po ponowieniu. Pełnego przebiegu po poprawce nie powtórzono.
- **Testy z kompilatorami** (`-m toolchain -n 3`), z JDK i Kotlinem: 541 zaliczonych, 6 porażek, 13 pominiętych; w tym 173 próby tej partii, wszystkie zaliczone. Na czystym `e756b80` z tymi samymi narzędziami: 368 zaliczonych i te same 6 porażek z tymi samymi komunikatami.
- **Porażki sprzed tej partii, nienaprawione:** powtórzone polecenie dostaje 1 w `adv-u-dowod-1-rownasie-2` i 0,5 w `fil-e-problem-indukcji`; `log-sylogizm-1` nie ma wzorca ani testu; oceny `kod-test-jednostkowy`, `alg-binary-search-kod` i `u-top-python-hanoi` różnią się od zapisanych w dawnym audycie.
- **Manifest zadań:** ta partia zmienia 74 wpisy (bez `git-real-ignore`); etykieta `ts-2acc31d527a0`.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 28/28 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Ciąg dalszy: [karty 1120–1194](rozszerzenie-core-v1-1120-1194.md).
