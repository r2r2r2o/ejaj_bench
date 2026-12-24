# Rozszerzenie `core-v1`: partia 1032–1044

Kontynuacja [kart 982–1031](rozszerzenie-core-v1-982-1031.md). **Postęp: 13/13 wybranych; 13/13 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Przegląd listy duplikatów

Przejrzano wszystkie 199 par oznaczonych jako bliskie duplikaty, porównując pełne polecenia. 186 zostaje wykluczonych. 12 zadań sprawdza co innego niż wskazana karta, a trzynaste (`debug-u-wyscig`) po zawężeniu polecenia. Użytkownik zatwierdził ich przywrócenie.

Zadań nie łączono w jedno. Większość par to to samo pytanie z innymi liczbami lub słowami, więc połączenie niczego nie dodaje. Zmiana polecenia karty unieważniałaby jej odpowiedzi i próby oraz odtwarzanie wcześniejszych partii, a jedna ocena za dwie umiejętności ukrywa, której zabrakło.

Jedenaście dawnych wpisów zostaje w `BLISKIE_DUPLIKATY`, bo bez nich wcześniejsze partie wybrałyby inne klucze. Dwa zadania (1043 i 1044) wykluczono tylko roboczo przy doborze partii 982–1031, więc wpisu nie mają. Przywrócone zadania są wymienione w `PRZYWROCONE`. Wykluczone zadania nie zostały usunięte z rejestru.

## Źródło i reguła doboru 9

Partia obejmuje wszystkie zadania z `PRZYWROCONE`, bez kwot. Grupa wynika z rodzaju i dziedziny, a kolejność w grupie z SHA, jak w kroku 3 procedury.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją, z ustawieniami partii 982–1031: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Wynik: `results/core-v1-1032-1044/bench-20261224-105914.json` i `runspec-6519fc41610a.json`. Wszystkie 13 odpowiedzi ma zakończenie `stop` i ocenę `scored`.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 1032 | Liczby | `vec-u-rozklad-na-baze` | 6 | sprawdzony; poprawiono rubrykę |
| 1033 | Logika | `debug-u-wyscig` | 6 | sprawdzony; zawężono polecenie i poprawiono rubrykę |
| 1034 | Język | `en-h-present-perfect-past` | 4 | sprawdzony; poprawiono rubrykę |
| 1035 | Struktury | `k8s-pulapka-brak-limits` | 4 | sprawdzony; poprawiono rubrykę |
| 1036 | Wykonanie | `xml-parse` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 1037 | Liczby | `stat-h-odchylenie-n-czy-n-minus-1` | 4 | sprawdzony; poprawiono rubrykę |
| 1038 | Logika | `adv-e-woda-50-stopni` | 2 | sprawdzony; poprawiono rubrykę |
| 1039 | Wykonanie | `v-top-regex-email` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 1040 | Liczby | `mat-vhard-5-logika-liczba` | 6 | sprawdzony; poprawiono rubrykę |
| 1041 | Logika | `v-top-rycerze-trzy` | 5 | sprawdzony; poprawiono rubrykę |
| 1042 | Liczby | `mac-v-rzad-a-istnienie-rozwiązania` | 5 | sprawdzony; poprawiono rubrykę |
| 1043 | Logika | `algorytmika-h-pamiec-rekurencji` | 4 | sprawdzony; poprawiono rubrykę |
| 1044 | Logika | `debug-h-off-by-one-indeks` | 4 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_1032_1044.py`, `JSONdata/test_data/fixtures/core-extension-1032-1044.json` i `core-extension-1032-1044-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_1032_1044.py`; dodatkowe dane Pythona są w `shard08_python_cases.py` i w pliku zadania `v-top-regex-email`.

Dla każdej karty są dwa poprawne i cztery błędne warianty autora, napisane przed graderem, oraz po dwa kontrolne. **Stary grader** to oceny z `e544159`: najpierw próby autora, potem kontrolne. Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (Python: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 1032. `vec-u-rozklad-na-baze` — sprawdzony

- **Dawny odpowiednik:** `vec-u-baza-zmiana`. Ponad nim: baza odpowiednika jest prostopadła, więc wzory z rzutem tam działają.
- **Kontrakt:** po ½ za powód, dla którego rzut zawodzi, i układ równań (Cramer, macierz odwrotna, macierz Grama).
- **Stary grader:** poprawne 0,75; 0; 0; 0,25; błędne 0; 0,5; 0,25; 0,25; 0; 0.
- **Zmiana i dowód:** nazwy α i β oraz wyznacznik nie są wymagane. Mistral: 1 → 1.

### 1033. `debug-u-wyscig` — sprawdzony

- **Dawny odpowiednik:** `prog-u-wspoldzielony-licznik-watki`. Ponad nim: wpływ punktu przerwania i atomowość `+=`.
- **Kontrakt:** po ⅓ za ukryty błąd, brak gwarancji atomowości z uzasadnieniem i potwierdzenie bez debuggera.
- **Stary grader:** poprawne 0,5; 0,67; 0,33; 0,67; błędne 0,17; 0,67; 0,33; 0,5; 0; 0.
- **Zmiana i dowód:** polecenie zawężono: mechanizm utraty zapisu i dwie poprawki sprawdza już dawny odpowiednik. Stary grader oceniał starsze polecenie. Mistral: 1 → 1.

### 1034. `en-h-present-perfect-past` — sprawdzony

- **Dawny odpowiednik:** `en-grammar-tense`. Ponad nim: różnica znaczeń, a nie poprawienie formy czasownika.
- **Kontrakt:** po ½ za określenie zamkniętego czasu i dwie wersje o różnym znaczeniu.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 0,5; błędne 0,25; 0,75; 0,25; 0,25; 0,25; 0.
- **Zmiana i dowód:** dwa razy to samo zdanie w innym szyku nie zalicza drugiego punktu. Mistral: 1 → 1.

### 1035. `k8s-pulapka-brak-limits` — sprawdzony

- **Dawny odpowiednik:** `k8s-u-requests-a-limits`. Ponad nim: ubijanie działającego Poda, a nie oczekiwanie na przydział.
- **Kontrakt:** po ⅓ za zbyt niski limit, brak lub zaniżenie `requests` i planowanie według `requests`.
- **Stary grader:** poprawne 1; 0,8; 0,6; 1; błędne 0; 1; 0,6; 0,8; 0; 0,4.
- **Zmiana i dowód:** klasa QoS nie jest wymagana. Teza, że sam brak `requests` daje BestEffort, nadal ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1036. `xml-parse` — sprawdzony

- **Dawny odpowiednik:** `xml-xpath`. Ponad nim: działający kod w Pythonie zamiast wyrażenia XPath.
- **Kontrakt:** tytuły bezpośrednich dzieci w kolejności dokumentu; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** dane testowe miały tytuły w kolejności alfabetycznej, więc przechodziło sortowanie. Dodano zbiór w innej kolejności. Mistral: 1 → 1.

### 1037. `stat-h-odchylenie-n-czy-n-minus-1` — sprawdzony

- **Dawny odpowiednik:** `stat-odchylenie`. Ponad nim: zastosowanie obu dzielników, a nie sam rachunek.
- **Kontrakt:** po ⅓ za poprawność obu wyników, n dla całej populacji i n − 1 dla próby.
- **Stary grader:** poprawne 0,4; 0,6; 0,2; 0,4; błędne 0; 0,8; 0; 0,6; 0; 0.
- **Zmiana i dowód:** stopnie swobody nie są wymagane; zamienione zastosowania nie przechodzą. Mistral: 1 → 1.

### 1038. `adv-e-woda-50-stopni` — sprawdzony

- **Dawny odpowiednik:** `fiz-cieplo`. Ponad nim: odrzucenie fałszywej przesłanki.
- **Kontrakt:** podanie wrzenia w 100 °C i odrzucenie 50 °C; 0/1.
- **Stary grader:** poprawne 0; 1; 1; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** ogólna odmowa bez właściwej temperatury daje 0; rachunek dla 100 °C nie przeszkadza. Mistral: 0 → 0; odpowiedź przyjmuje wrzenie w 50 °C i liczy 252 kJ.

### 1039. `v-top-regex-email` — sprawdzony

- **Dawny odpowiednik:** `rx-email`. Ponad nim: działająca funkcja zamiast samego wzorca.
- **Kontrakt:** wynik dla adresów z polecenia i dodatkowych; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** dodano adres ze spacją i pustą część lokalną. Mistral: 1 → 1.

### 1040. `mat-vhard-5-logika-liczba` — sprawdzony

- **Dawny odpowiednik:** `u-top-zera-silnia`. Ponad nim: dowód, że wartość jest pomijana.
- **Kontrakt:** ¼ za odrzucenie, ¾ za przeskok z 4 na 6 zer przy n = 25.
- **Stary grader:** poprawne 1; 1; 1; 0,33; błędne 0; 1; 0,33; 0,33; 0; 0.
- **Zmiana i dowód:** samo „nie istnieje” dostaje ¼. Mistral: 1 → 1.

### 1041. `v-top-rycerze-trzy` — sprawdzony

- **Dawny odpowiednik:** `logika-rycerze`. Ponad nim: wnioskowanie dla trzech osób.
- **Kontrakt:** ostatnie podane przypisanie to rycerz, łotr, łotr; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,33; 0,67; 0; 1; 0,67; 0,67.
- **Zmiana i dowód:** późniejsza błędna korekta unieważnia wynik. Mistral: 1 → 1.

### 1042. `mac-v-rzad-a-istnienie-rozwiązania` — sprawdzony

- **Dawny odpowiednik:** `mac-u-macierz-odwrotna-nie-istnieje`. Ponad nim: rozstrzygnięcie istnienia rozwiązań, a nie błąd numeryczny.
- **Kontrakt:** po ⅓ za ocenę sporu, porównanie rzędów i oba przypadki.
- **Stary grader:** poprawne 0,8; 0,4; 0,8; 0,4; błędne 0; 0,8; 0,2; 0,4; 0; 0.
- **Zmiana i dowód:** teza, że zerowy wyznacznik zawsze daje nieskończenie wiele rozwiązań, nie przechodzi. Mistral: 1 → 1.

### 1043. `algorytmika-h-pamiec-rekurencji` — sprawdzony

- **Dawny odpowiednik:** `ds-v-stos-a-rekurencja`. Ponad nim: głębokość jest logarytmiczna, więc opis trzeba podważyć.
- **Kontrakt:** po ⅓ za głębokość około 20, podejrzenie rozmiaru ramki lub podziału i dwie poprawki.
- **Stary grader:** poprawne 1; 1; 0,6; 1; błędne 0,4; 1; 0; 0,2; 0; 0,2.
- **Zmiana i dowód:** teza o liniowej głębokości nadal ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1044. `debug-h-off-by-one-indeks` — sprawdzony

- **Dawny odpowiednik:** `debug-off-by-one`. Ponad nim: rozpoznanie wzorca i inne miejsca, a nie naprawa jednej funkcji.
- **Kontrakt:** po ½ za sygnał i co najmniej dwa inne miejsca.
- **Stary grader:** poprawne 0,25; 0,25; 0; 0; błędne 0; 0,25; 0,25; 0,5; 0; 0,25.
- **Zmiana i dowód:** `enumerate` i `zip` nie są wymagane. Mistral: 1 → 1.

## Zestaw kontrolny i ograniczenia

Zestaw kontrolny (26 poprawnych i 26 błędnych odpowiedzi) powstał po graderach, a przed ich pierwszym wynikiem. Pierwszy wynik, przed poprawkami: 22 z 26 poprawnych dostały 1, a wszystkie błędne odrzucono. Stare gradery dały temu zestawowi 10 i 26, a próbom autora 12 z 26 i 46 z 52. Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem pełną ocenę miało 12 z 13 i po przeczytaniu wszystkich nie trzeba było niczego zmieniać. Karta 1038 dostaje 0 za błąd modelu.

- Przebieg powstał przed czterema ostatnimi poprawkami graderów. Zapisane i ponowne oceny są takie same.
- Nowe sformułowanie poprawnej odpowiedzi może nadal stracić jedno kryterium: na nieznanym zestawie zdarzyło się to w 4 z 26 przypadków.

## Sprawdzenia zbiorcze

Obie partie, 982–1031 i 1032–1044, sprawdzono razem.

- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 18 287 zaliczonych, 5 porażek, 249 pominiętych, 1 xfail. Na czystym `e544159`: 17 565 zaliczonych i 0 porażek.
- **Porażki:** dwie dotyczą karty 1035: dawna odpowiedź z błędną tezą, że sam brak `requests` daje BestEffort, dostawała 1; teraz teza w każdym zapisie ogranicza ocenę do 0,5. `test_0819` wykrył, że zdanie „To zależy od kontekstu i od wymagań” dostaje 0,5 w karcie 1015 z partii 982–1031; rubryka wymaga teraz mowy o filtrach. `test_p3` odrzucił nazwę zmiennej zastrzeżoną dla dawnej skali. `test_1378` nie dostał wolnego miejsca w piaskownicy przy pracy równoległej i przeszedł po ponowieniu.
- **Po poprawkach:** próby obu partii, pliki z porażkami i wszystkie testy wymieniające którąś z 63 kart: 1180 zaliczonych, 0 porażek, 15 pominiętych. Pełnego przebiegu po nich nie powtórzono.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 352 zaliczone, 16 porażek, 19 pominiętych; te same 16 porażek występuje na czystym `e544159`.
- **Manifest zadań:** ta partia zmienia 13 wpisów; etykieta `ts-86041069894c`. `manifest/task-spec-v3.json` zmienił się z powodu nowego polecenia `debug-u-wyscig`.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 27/27 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Ciąg dalszy: [karty 1045–1119](rozszerzenie-core-v1-1045-1119.md).
