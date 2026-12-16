# Rozszerzenie `core-v1`: karty 438–487

Kontynuacja [kart 388–437](rozszerzenie-core-v1-388-437.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy z listy pilotażowej i 437 kluczy z poprzednich partii pozostało 515 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `1b235d5`.

## Reguła doboru 3

Selektor (`--nastepna 10`) stosuje [regułę 3](rozszerzenie-core-v1-338-387.md#reguła-doboru-3): najpierw `DZIEDZINY_REGULY_2`, po ich wyczerpaniu `DZIEDZINY_REGULY_3`. Z każdej dostępnej dziedziny bierze po jednym kluczu w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-438-487.md", 10, 3)`.

## Pominięcia i zastępstwa

Użytkownik zatwierdził zgłoszone przez selektor zastępstwa:

- **Liczby: 3 z 10.** Fizyka, wektory i probabilistyka są wyczerpane; zostały dwa klucze z kryptografii i jeden z ML.
- **Logika: 10 z 10.** Filozofia, adversarial, błędy i anomalie są wyczerpane; algorytmy dają osiem kart, debug dwie.
- **Język: 30 z 10.** Wiedza, LLM i wzorce są wyczerpane; programowanie, Linux i Git dają po 10 kart, w tym łącznie 20 miejsc po grupach bez zapasu.
- **Struktury: 7 z 10.** Logo, regex, dane i REST są wyczerpane; zostało sześć kart ze struktur danych i jedna z SOAP.
- **Wykonanie: 0 z 10.** Nie zostały kwalifikujące się zadania `code`. C, C++, C# i TypeScript są nadal wyłączone ze względu na wymagane kompilatory.

Użytkownik zatwierdził również pięć wyłączeń porównanych po poleceniach i zapisanych w `BLISKIE_DUPLIKATY`:

- `ml-v-wyciek-z-przyszlosci` → `ml-h-cecha-przyszla`: wykrywanie cechy dostępnej dopiero po chwili predykcji.
- `ml-h-dokladnosc-mylaca` → `ml-u-niezbalansowane-klasy`: pozorna skuteczność przy rzadkim zdarzeniu i wybór lepszej metryki.
- `edge-regex-catastrophic` → `regex-u-katastroficzne-cofanie`: zagnieżdżone kwantyfikatory, koszt cofania i poprawka.
- `prog-v-timeout-nie-przerywa` → `bledy-u-timeout-a-states`: klient zgłasza timeout, choć operacja po stronie serwera się wykonała.
- `linux-sed-zamiana` → `linux-sed`: ta sama zamiana w miejscu; wybrana karta dodatkowo wymaga kopii `.bak`.

Selektor uzupełnił partię o `clean-naming`, `basic-ls-find`, `prog-wzorce`, `linux-tar` i `git-u-strategia-scalania`.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 438 | Liczby | `crypto-pulapka-szyfrowanie` | 2 | sprawdzony; poprawiono rubrykę |
| 439 | Logika | `alg-dijkstra-wynik` | 3 | sprawdzony; poprawiono rubrykę |
| 440 | Język | `prog-v-akumulacja-bledu-zmiennoprzecinkowego` | 5 | sprawdzony; poprawiono rubrykę |
| 441 | Struktury | `ds-zlozonosc-operacji` | 2 | sprawdzony; poprawiono rubrykę |
| 442 | Liczby | `ml-pulapka-wyciek-danych` | 4 | sprawdzony; poprawiono rubrykę |
| 443 | Logika | `debug-h-blad-w-warunku` | 4 | sprawdzony; poprawiono rubrykę |
| 444 | Język | `linux-h-priorytet-przekierowan` | 4 | sprawdzony; poprawiono rubrykę |
| 445 | Struktury | `soap-v-wsdl-niezgodny` | 5 | sprawdzony; poprawiono rubrykę |
| 446 | Liczby | `crypto-crt` | 3 | sprawdzony; poprawiono rubrykę |
| 447 | Logika | `alg-u-plecak-ulamkowy-calkowity` | 6 | sprawdzony; poprawiono rubrykę |
| 448 | Język | `git-commit-amend` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 449 | Struktury | `ds-trie` | 2 | sprawdzony; poprawiono rubrykę |
| 450 | Logika | `debug-v-blad-tylko-na-produkcji` | 5 | sprawdzony; poprawiono rubrykę |
| 451 | Język | `prog-u-lock-a-await` | 6 | sprawdzony; poprawiono rubrykę |
| 452 | Struktury | `ds-bst-przejscie` | 2 | sprawdzony; poprawiono rubrykę |
| 453 | Logika | `alg-notacja-o` | 2 | sprawdzony; poprawiono rubrykę |
| 454 | Język | `linux-suid` | 4 | sprawdzony; poprawiono rubrykę |
| 455 | Struktury | `ds-h-bst-degeneracja` | 4 | sprawdzony; poprawiono rubrykę |
| 456 | Logika | `alg-u-znajdowanie-wzorcow` | 6 | sprawdzony; poprawiono rubrykę |
| 457 | Język | `git-real-merge-branch` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 458 | Struktury | `ds-u-indeks-a-zapytania` | 6 | sprawdzony; poprawiono rubrykę |
| 459 | Logika | `alg-v-dijkstra-ujemne` | 5 | sprawdzony; poprawiono rubrykę |
| 460 | Język | `prog-api-design` | 3 | sprawdzony; poprawiono rubrykę |
| 461 | Struktury | `ds-stos-kolejka` | 1 | sprawdzony; poprawiono rubrykę |
| 462 | Logika | `alg-u-sparametryzowany` | 6 | sprawdzony; poprawiono rubrykę |
| 463 | Język | `linux-ps-stdout` | 1 | sprawdzony; poprawiono rubrykę |
| 464 | Logika | `alg-lis-dlugosc` | 3 | sprawdzony; poprawiono rubrykę |
| 465 | Język | `git-cherry-pick` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 466 | Logika | `alg-onp` | 2 | sprawdzony; poprawiono rubrykę |
| 467 | Język | `prog-solid` | 2 | sprawdzony; poprawiono rubrykę |
| 468 | Język | `linux-df-du` | 1 | sprawdzony; poprawiono rubrykę |
| 469 | Język | `git-stash` | 2 | sprawdzony; poprawiono rubrykę |
| 470 | Język | `prog-baza-danych` | 3 | sprawdzony; poprawiono rubrykę |
| 471 | Język | `linux-awk-sum` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 472 | Język | `git-v-praca-rownolegla` | 5 | sprawdzony; poprawiono rubrykę |
| 473 | Język | `prog-u-wspoldzielony-licznik-watki` | 6 | sprawdzony; poprawiono rubrykę |
| 474 | Język | `linux-systemd` | 3 | sprawdzony; poprawiono rubrykę |
| 475 | Język | `git-revert-reset` | 3 | sprawdzony; poprawiono rubrykę |
| 476 | Język | `prog-h-porownanie-float` | 4 | sprawdzony; poprawiono rubrykę |
| 477 | Język | `linux-potok` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 478 | Język | `git-v-rebase-czy-merge` | 5 | sprawdzony; poprawiono rubrykę |
| 479 | Język | `prog-v-kolejnosc-blokad` | 5 | sprawdzony; poprawiono rubrykę |
| 480 | Język | `linux-sed` | 2 | sprawdzony; poprawiono rubrykę |
| 481 | Język | `git-remote-fetch` | 2 | sprawdzony; poprawiono rubrykę |
| 482 | Język | `clean-naming` | 2 | sprawdzony; poprawiono rubrykę |
| 483 | Język | `basic-ls-find` | 1 | sprawdzony; poprawiono rubrykę |
| 484 | Język | `basic-git-status` | 1 | sprawdzony; poprawiono rubrykę |
| 485 | Język | `prog-wzorce` | 2 | sprawdzony; poprawiono rubrykę |
| 486 | Język | `linux-tar` | 2 | sprawdzony; poprawiono rubrykę |
| 487 | Język | `git-u-strategia-scalania` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_438_487.py`. Wyniki w części „Błąd” pochodzą z graderów z `1b235d5`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_438_487.py`; dodatkowe dane wejściowe w `shard07_shell.py` i warunki końcowe w plikach zadań Git.

### 438. `crypto-pulapka-szyfrowanie` — sprawdzony

- **Kontrakt:** AES-GCM do szyfrowania, BCrypt do haseł, Base64 do kodowania; po ⅓.
- **Błąd:** odwołanie poprawnej odpowiedzi zostawiało 1. Alternatywa w pierwszym polu zerowała też pozostałe poprawne pola.
- **Zmiana:** dopasowanie każdej technologii do jej zastosowania, odrzucenie alternatywy w danym polu i całkowitego odwołania.

### 439. `alg-dijkstra-wynik` — sprawdzony

- **Kontrakt:** A=0, B=3, C=1, D=4, E=7; po ⅕ za odległość właściwego wierzchołka.
- **Błąd:** `B: 3 albo 4` przy pozostałych poprawnych polach dostawało 1.
- **Zmiana:** każda odległość musi być jednoznaczną deklaracją; rachunek w nawiasie może wyjaśniać wynik.

### 440. `prog-v-akumulacja-bledu-zmiennoprzecinkowego` — sprawdzony

- **Kontrakt:** związek zaokrągleń z kolejnością sumowania i poprawna metoda ograniczająca błąd; po ½.
- **Błąd:** poprawne wyjaśnienie z Kahanem dostało 0,6, a teza o dokładnym dodawaniu i losowej kolejności 0,4.
- **Zmiana:** oddzielne rozpoznanie mechanizmu i rozwiązania, w tym sumowania kompensacyjnego lub parami.

### 441. `ds-zlozonosc-operacji` — sprawdzony

- **Kontrakt:** średnio O(1) dla tablicy mieszającej, w najgorszym razie O(log n) dla wstawiania do kopca i O(n) dla wyszukiwania w niezrównoważonym BST; po ⅓.
- **Błąd:** oba poprawne zapisy autora dostały 0; alternatywa w polu kopca dostała 1.
- **Zmiana:** normalizacja zapisu logarytmu i niezależne sprawdzanie pól. Regresje `test_0042_0246.py`, `test_0484_original_samples.py` (F0246) i `test_0562_zlozonosc_bledne.py` uwzględniają punkty za poprawne pola.

### 442. `ml-pulapka-wyciek-danych` — sprawdzony

- **Kontrakt:** dwie przyczyny związane z danymi: wyciek do walidacji lub uczenia oraz zmiana populacji/rozkładu między walidacją i produkcją; po ½.
- **Błąd:** poprawna para z wyciekiem etykiety dostała 0,33, a z dopasowaniem skalera przed podziałem 0.
- **Zmiana:** rozpoznanie konkretnych źródeł wycieku i przesunięcia danych jako osobnych powodów.

### 443. `debug-h-blad-w-warunku` — sprawdzony

- **Kontrakt:** alternatywa jest tautologią i potrzebna jest koniunkcja z oboma krańcami włącznie; po ½.
- **Błąd:** wyjaśnienie z `0 <= x <= 10` oraz wariant z `&&` dostały po 0,25.
- **Zmiana:** uznanie poprawnych zapisów koniunkcji i wyjaśnienia, że co najmniej jedna nierówność zawsze zachodzi.

### 444. `linux-h-priorytet-przekierowan` — sprawdzony

- **Kontrakt:** `>plik 2>&1` daje oba strumienie w pliku, `2>&1 >plik` zostawia stderr w dotychczasowym celu stdout; po ½.
- **Błąd:** dwa poprawne opisy dostały 0,5 i 0,75; zamiana skutków także dostała 0,5.
- **Zmiana:** skutki są przypisane do konkretnych zapisów i sprawdzane niezależnie.

### 445. `soap-v-wsdl-niezgodny` — sprawdzony

- **Kontrakt:** konkretna rozbieżność żądania z kontraktem oraz sposób jej rozpoznania z WSDL, bindingiem lub XSD; po ½.
- **Błąd:** odpowiedź o nieaktualnym SOAPAction i porównaniu żądania z bindingiem dostała 0,25.
- **Zmiana:** ocena rozbieżności pola/operacji i sposobu sprawdzenia rzeczywistego komunikatu.

### 446. `crypto-crt` — sprawdzony

- **Kontrakt:** najmniejsze nieujemne rozwiązanie x=23; 0/1.
- **Błąd:** `x = 23 lub 128` dostało 1.
- **Zmiana:** odczyt jednego wyniku z deklaracji lub końca rachunku.

### 447. `alg-u-plecak-ulamkowy-calkowity` — sprawdzony

- **Kontrakt:** wariant ułamkowy: podzielność, zachłannie wg wartości/wagi w O(n log n); wariant 0/1: DP O(nW) i NP-zupełność decyzji; po ½.
- **Błąd:** poprawne skrócone porównanie dostało 0,6, a zamiana wariantów 0,8.
- **Zmiana:** ocena kosztu i metody przy właściwym wariancie.

### 448. `git-commit-amend` — sprawdzony

- **Kontrakt:** zawartość `b.txt` i żądany komunikat w poprawionym ostatnim commicie, z zachowaniem innych danych i liczby commitów; 0/1.
- **Błąd:** dodatkowy commit po poprawnym `git add` dostał 0,8, samo `--amend` bez pliku 0,5, a komunikat z dodatkowym prefiksem `fix:` dostał 1.
- **Zmiana:** stan początkowy odpowiada poleceniu; izolowany Git sprawdza dokładny komunikat, pliki w drzewie commita i długość historii.

### 449. `ds-trie` — sprawdzony

- **Kontrakt:** O(d) oraz zastosowanie, np. wyszukiwanie słów lub autouzupełnianie po prefiksie; po ½.
- **Błąd:** `O(d) albo O(log d)` oraz wzmianka o słowniku dostały 1.
- **Zmiana:** niejednoznaczna złożoność zeruje jej część, zastosowanie punktowane osobno.

### 450. `debug-v-blad-tylko-na-produkcji` — sprawdzony

- **Kontrakt:** użyteczne klasy hipotez oraz kolejność ich diagnozowania; po ½.
- **Błąd:** lista samych haseł dostała 0,67, tyle samo co poprawna procedura zaczynająca się od porównania konfiguracji.
- **Zmiana:** ocena czynności diagnostycznych, klas przyczyn i jawnej kolejności.

### 451. `prog-u-lock-a-await` — sprawdzony

- **Kontrakt:** blokada trzymana podczas I/O oraz przeniesienie oczekiwania poza nią z ochroną krótkiego dostępu do stanu; po ½.
- **Błąd:** poprawny opis z mutexem i I/O dostał 0; fałszywa teza, że `await` zwalnia mutex, 0,25.
- **Zmiana:** sprawdzenie czasu trzymania blokady i miejsca wykonania operacji sieciowej.

### 452. `ds-bst-przejscie` — sprawdzony

- **Kontrakt:** pełny porządek korzeń–lewe–prawe: 50, 30, 20, 40, 70, 60, 80; 0/1.
- **Błąd:** pogrubiona etykieta dostała 0, a późniejsza korekta na błędną kolejność dostała 1.
- **Zmiana:** normalizacja Markdownu przed istniejącym parserem całej sekwencji i ocena deklarowanej korekty.

### 453. `alg-notacja-o` — sprawdzony

- **Kontrakt:** bąbelkowe O(n²), scalanie O(n log n), wyszukiwanie liniowe O(n); po ⅓.
- **Błąd:** poprawne warianty zapisu dostały po 0, a alternatywa w ostatnim polu 1.
- **Zmiana:** niezależna ocena etykiet a–c. Oczekiwania `test_1228_0147_complexity_bound_to_label.py` uwzględniają poprawne pola w mieszanej odpowiedzi.

### 454. `linux-suid` — sprawdzony

- **Kontrakt:** efektywny UID właściciela, ryzyko wynikające z wykonywania z wyższymi uprawnieniami i legalny przykład `passwd`; po ⅓.
- **Błąd:** oba poprawne trzyzdaniowe opisy dostały 0.
- **Zmiana:** jawne kryteria skutku, ryzyka i legalnego użycia bitu.

### 455. `ds-h-bst-degeneracja` — sprawdzony

- **Kontrakt:** uporządkowane wstawienia tworzą łańcuch, a równoważenie lub losowanie kolejności usuwa tę przyczynę; po ½.
- **Błąd:** poprawny opis prawego łańcucha i losowania dostał 0,5, a fałszywe twierdzenie o zawsze logarytmicznej wysokości 0,25.
- **Zmiana:** wiązanie kolejności z kształtem oraz osobne rozpoznanie naprawy.

### 456. `alg-u-znajdowanie-wzorcow` — sprawdzony

- **Kontrakt:** KMP, tablica najdłuższych właściwych prefiksów będących sufiksami i czas O(n+m); po ⅓.
- **Błąd:** dwa poprawne opisy dostały 0,6 i 0,4.
- **Zmiana:** oddzielne sprawdzenie algorytmu, roli tablicy i granicy czasu.

### 457. `git-real-merge-branch` — sprawdzony

- **Kontrakt:** commit `feat: f` na `feature`, plik `f.txt` o treści `x` i scalenie na `main`, z dopuszczeniem fast-forward i commita scalającego; 0/1.
- **Błąd:** wariant z `--no-ff` dostał ⅔. Commit wykonany na `main`, po którym dopiero utworzono `feature`, dostał 1.
- **Zmiana:** izolowany Git sprawdza pochodzenie i obecność commita, treść na obu gałęziach i końcową gałąź bez wymuszania identycznej historii obu trybów.

### 458. `ds-u-indeks-a-zapytania` — sprawdzony

- **Kontrakt:** uporządkowany indeks wspiera zakresy i zgodne sortowanie, indeks mieszający służy równości; po ½.
- **Błąd:** poprawne porównania dostały 0,6 i 0,8, a zamiana ról 0,4.
- **Zmiana:** związanie możliwości przeszukiwania z konkretną strukturą indeksu.

### 459. `alg-v-dijkstra-ujemne` — sprawdzony

- **Kontrakt:** Dijkstra przedwcześnie zatwierdza odległość możliwą do poprawienia ujemną krawędzią; Bellman–Ford jest poprawny; po ½ za mechanizm i właściwą parę nazw.
- **Błąd:** poprawne opisy i odwrócone przypisanie algorytmów dostały po 0,5.
- **Zmiana:** ocena odpowiedniej roli nazw i mechanizmu zatwierdzenia odległości.

### 460. `prog-api-design` — sprawdzony

- **Kontrakt:** metoda, ścieżka i kod powodzenia osobno dla filtrowanej listy, utworzenia i zmiany statusu; po ⅓.
- **Błąd:** `500` jako wynik zmiany statusu nie obniżał oceny, a poprawne `/zadania` dawało 0,45.
- **Zmiana:** ocena kompletnych deklaracji endpointów, z obsługą `200` i `204` dla aktualizacji.

### 461. `ds-stos-kolejka` — sprawdzony

- **Kontrakt:** LIFO z przykładem użycia stosu oraz FIFO z przykładem użycia kolejki; po ½.
- **Błąd:** poprawny opis po polsku, od kolejki do stosu, dostał 0.
- **Zmiana:** wiązanie porządku i przykładu z odpowiednią strukturą; dopuszczony opis LIFO bez skrótu.

### 462. `alg-u-sparametryzowany` — sprawdzony

- **Kontrakt:** dodatkowy parametr k obok n i dwa przykłady; porównanie FPT ze stałą potęgą n i XP z potęgą zależną od k; po ½.
- **Błąd:** poprawne warianty dostały po 0,83, a zamiana FPT i XP 0,33.
- **Zmiana:** rozpoznanie dwóch przykładów i formuł związanych z właściwą klasą.

### 463. `linux-ps-stdout` — sprawdzony

- **Kontrakt:** po ⅕ za poprawną definicję każdego z pięciu symboli; jawne odwrócenie kierunku `2>&1` ogranicza ocenę zgodnie z istniejącą regresją.
- **Błąd:** prawidłowe „kopiuje bieżący cel stdout do stderr” dostało tylko 0,5.
- **Zmiana:** pola dla operatorów, z rozróżnieniem celu deskryptora od kierunku przepływu.

### 464. `alg-lis-dlugosc` — sprawdzony

- **Kontrakt:** jedna długość 4; 0/1.
- **Błąd:** `Długość: 3 (4 to błąd)` i `Długość: 4 lub 5` dostały 1.
- **Zmiana:** ocena jednej zadeklarowanej długości zamiast liczby znalezionej w tekście.

### 465. `git-cherry-pick` — sprawdzony

- **Kontrakt:** przełączenie na `main` i przeniesienie tylko „fix: literówka”; 0/1.
- **Błąd:** poprawne polecenie z `<hash>` dostało 0,2, a scalenie całej gałęzi 0,5.
- **Zmiana:** izolowana walidacja od `feature` do `main`; `<hash>` oznacza wskazany w poleceniu commit fixture.

### 466. `alg-onp` — sprawdzony

- **Kontrakt:** 35 dla pierwszego i 6 dla drugiego wyrażenia; po ½.
- **Błąd:** poprawne warianty z Markdownem lub odwróconą kolejnością dostały 0, alternatywa w drugim polu 1.
- **Zmiana:** liczbowe pola przy obu etykietach, z dopuszczeniem równoważnych zapisów.

### 467. `prog-solid` — sprawdzony

- **Kontrakt:** jedna odpowiedzialność, otwartość na rozszerzenia, podstawialność, segregacja interfejsów, zależność od abstrakcji; po ⅕, przypisane do liter.
- **Błąd:** dwie poprawne odpowiedzi dostały 0,8 i 0,6, a zamiana zasad 0,6.
- **Zmiana:** przypisanie każdej zasady do właściwej litery.

### 468. `linux-df-du` — sprawdzony

- **Kontrakt:** `df` raportuje miejsce w systemie plików, `du` zajętość wskazanych ścieżek; po ½.
- **Błąd:** poprawna odpowiedź z rozmiarami katalogów i plików dostała 0,5.
- **Zmiana:** niezależna ocena tego, czego dotyczą wartości obu poleceń.

### 469. `git-stash` — sprawdzony

- **Kontrakt:** schowanie zmian wraz z nieśledzonymi plikami oraz przejście na `hotfix`, powrót i odtworzenie; po ½.
- **Błąd:** `checkout hotfix` i `stash drop` dostały 0,5 mimo braku odtworzenia.
- **Zmiana:** kolejność rozpoznawanych poleceń i uwzględnienie `apply` lub `pop`.

### 470. `prog-baza-danych` — sprawdzony

- **Kontrakt:** mechanizm N+1 z rozwiązaniem i semantyka READ COMMITTED z przykładem nadal możliwej anomalii; po ½.
- **Błąd:** prawidłowe wyjaśnienia obu zjawisk dostały po 0,6, błędna teza o brudnych odczytach 0,4.
- **Zmiana:** odrębne kryteria dla obu zjawisk; afirmacja brudnych odczytów nie zalicza izolacji.

### 471. `linux-awk-sum` — sprawdzony

- **Kontrakt:** `awk` sumuje trzecią kolumnę z separatorem `;` i zwraca `SUMA: ...` z dwoma miejscami; 0/1.
- **Błąd:** `ls sales.csv` i wypisanie stałej sumy dostały po 0,5, a sumowanie najwyżej trzech wierszy danych dostało 1.
- **Zmiana:** wynik polecenia musi być dokładny we wszystkich izolowanych danych próbnych, również przy powtórzonych kwotach i więcej niż trzech wierszach.

### 472. `git-v-praca-rownolegla` — sprawdzony

- **Kontrakt:** znaczenie wspólnej gałęzi i rozbieżnych commitów, poprawna synchronizacja z obsługą ewentualnego konfliktu, sposób unikania problemu; po ⅓.
- **Błąd:** dwa poprawne scenariusze dostały 0,5, a polecenie nadpisania cudzej pracy 0,4.
- **Zmiana:** odrębna ocena skutku, rozwiązania i zapobiegania.

### 473. `prog-u-wspoldzielony-licznik-watki` — sprawdzony

- **Kontrakt:** utracona inkrementacja przez przeplot odczytu i zapisu oraz dwie różne naprawy; po ⅓.
- **Błąd:** poprawna odpowiedź z mutexem i licznikami lokalnymi dostała 0,6.
- **Zmiana:** osobna ocena przyczyny i dwóch rozwiązań (mutex, atomowy przyrost lub lokalna agregacja).

### 474. `linux-systemd` — sprawdzony

- **Kontrakt:** ExecStart, użytkownik, restart na błędzie, 512 MiB; sprzeczna lub blokująca konfiguracja ogranicza wynik.
- **Błąd:** poprawna jednostka zakończona odwołaniem nadal dostawała 1.
- **Zmiana:** strażnik odwołania przed istniejącym parserem dyrektyw, także dla starszego wzorca w ogrodzeniu `bash`.

### 475. `git-revert-reset` — sprawdzony

- **Kontrakt:** nowy commit odwracający, przesunięcie wskaźnika i aktualizacja indeksu/pliku roboczego przez `reset --hard`, wybór `revert` na wspólnej gałęzi z uzasadnieniem; po ⅓.
- **Błąd:** całkowicie odwrócone znaczenia i rekomendacja `reset` dostały 1.
- **Zmiana:** role poleceń są punktowane oddzielnie i związane z konkretnymi skutkami.

### 476. `prog-h-porownanie-float` — sprawdzony

- **Kontrakt:** przybliżony zapis binarny i różnice obliczeń oraz porównanie z właściwą tolerancją; po ½.
- **Błąd:** poprawne wyjaśnienia z tolerancją dostały po 0,6.
- **Zmiana:** kryteria reprezentacji i porównania, w tym `math.isclose`.

### 477. `linux-potok` — sprawdzony

- **Kontrakt:** wymagany potok zwraca do pięciu par `IP liczba` uporządkowanych liczbowo malejąco; 0/1.
- **Błąd:** samo `cat` oraz potok z kolumnami w odwrotnym porządku dostały po 0,5. Leksykograficzne sortowanie liczności dostało 1.
- **Zmiana:** opcje `-n` i `-r` muszą wystąpić przy sortowaniu liczności za `uniq -c`; punkt wymaga pełnego wyniku. Izolowana próba obejmuje przeplatane wpisy, dwucyfrową liczność i mniej niż pięć adresów, także IPv6.

### 478. `git-v-rebase-czy-merge` — sprawdzony

- **Kontrakt:** skutki merge i rebase dla historii oraz zasada wyboru na gałęzi prywatnej lub wspólnej; po ⅓.
- **Błąd:** poprawne porównania dostały po 0,6, a zamiana skutków 0,2.
- **Zmiana:** sprawdzenie historii obu operacji i decyzji dotyczącej współdzielenia.

### 479. `prog-v-kolejnosc-blokad` — sprawdzony

- **Kontrakt:** cykl oczekiwania, rzadki przeplot i usunięcie możliwości cyklu, np. przez globalny porządek; po ⅓.
- **Błąd:** pełny opis blokad A i B dostał 0.
- **Zmiana:** ocena cyklu, okna przeplotu i polityki pobierania blokad.

### 480. `linux-sed` — sprawdzony

- **Kontrakt:** globalna zamiana w `conf.ini` z kopią `.bak` i znaczenie `-i`; po ½.
- **Błąd:** normalny blok Bash z opisem na zewnątrz dostał 0,33, odmienny separator z kopią 0.
- **Zmiana:** argumenty polecenia i wyjaśnienie ocenia się odrębnie.

### 481. `git-remote-fetch` — sprawdzony

- **Kontrakt:** zaktualizowanie zdalnych referencji i pokazanie commitów `origin/main` nieobecnych lokalnie oraz różnica między fetch i pull; po ½.
- **Błąd:** oba poprawne zapisy dostały 0.
- **Zmiana:** rozpoznanie kierunku zakresu `HEAD..origin/main` i różnicy między pobraniem a integracją.

### 482. `clean-naming` — sprawdzony

- **Kontrakt:** trzy konkretne, odrębne poprawki czytelności wskazanego kodu; po ⅓.
- **Błąd:** nazwy, usunięcie zbędnego komentarza i wydzielenie predykatu dostały ⅔.
- **Zmiana:** identyfikacja konkretnej poprawki symboli, komentarzy oraz stałych lub złożonego warunku.

### 483. `basic-ls-find` — sprawdzony

- **Kontrakt:** lista z rozmiarami, katalog nadrzędny oraz pełne `log.txt`; po ⅓.
- **Błąd:** długie flagi `ls` i `cat -- log.txt` dostały ⅔.
- **Zmiana:** rozpoznanie argumentów trzech poleceń zamiast surowego dopasowania tekstu.

### 484. `basic-git-status` — sprawdzony

- **Kontrakt:** stan zmian roboczych/indeksu i skrócona historia commitów; po ½.
- **Błąd:** zamiana ról statusu i logu dostała 0,5.
- **Zmiana:** przypisanie opisu do wymienionego polecenia.

### 485. `prog-wzorce` — sprawdzony

- **Kontrakt:** 1-C, 2-B, 3-A; po ⅓.
- **Błąd:** poprawne etykiety w innej kolejności z nazwami wzorców dostały 0; deklaracja odwołana dostała 1.
- **Zmiana:** niezależna ocena jednoznacznych dopasowań.

### 486. `linux-tar` — sprawdzony

- **Kontrakt:** utworzenie `proj.tar.gz` z `proj`, wyświetlenie zawartości bez ekstrakcji i rozpakowanie do `out`; po ⅓.
- **Błąd:** poprawne długie opcje dostały 0; rozpakowanie bez katalogu `out` dostało 1.
- **Zmiana:** kontrola operacji, argumentu archiwum i katalogu docelowego.

### 487. `git-u-strategia-scalania` — sprawdzony

- **Kontrakt:** polityka śledzenia plików generowanych i odtwarzanie ich z ustalonych źródeł; po ½.
- **Błąd:** usunięcie artefaktów z indeksu, wykluczenie i generowanie w CI dostały 0,33.
- **Zmiana:** wiązanie decyzji o śledzeniu ze strategią regenerowania po scaleniu.

### Wyniki prób autora i odtworzenia Qwen

Próby uruchomiono w WSL. Liczba prób obejmuje kontrolę polecenia. Karty 448, 457, 465, 471 i 477 korzystają z izolowanego wykonania poleceń.

| Karta | Zaliczone próby | Qwen: zapis → odtworzenie |
|---:|---:|---:|
| 438 | 8 | 1 → 1 |
| 439 | 8 | 1 → 1 |
| 440 | 8 | 1 → 1 |
| 441 | 8 | 1 → 1 |
| 442 | 8 | 0,5 → 1 |
| 443 | 8 | 0,75 → 1 |
| 444 | 8 | 1 → 1 |
| 445 | 8 | 1 → 1 |
| 446 | 8 | 1 → 1 |
| 447 | 8 | 1 → 1 |
| 448 | 9 | 1 → 1 |
| 449 | 8 | 1 → 1 |
| 450 | 8 | 0,83 → 1 |
| 451 | 8 | 0,75 → 1 |
| 452 | 8 | 1 → 1 |
| 453 | 8 | 1 → 1 |
| 454 | 8 | 0 → 1 |
| 455 | 8 | 1 → 1 |
| 456 | 8 | 0,6 → 1 |
| 457 | 9 | 1 → 1 |
| 458 | 8 | 0,6 → 1 |
| 459 | 8 | 0,83 → 1 |
| 460 | 8 | 1 → 1 |
| 461 | 8 | 0 → 1 |
| 462 | 8 | 0,83 → 1 |
| 463 | 8 | 0,5 → 1 |
| 464 | 8 | 1 → 1 |
| 465 | 8 | 0,2 → 1 |
| 466 | 8 | 1 → 1 |
| 467 | 8 | 0,8 → 1 |
| 468 | 8 | 1 → 1 |
| 469 | 8 | 1 → 1 |
| 470 | 8 | 0,8 → 1 |
| 471 | 9 | 1 → 1 |
| 472 | 8 | 0,5 → 1 |
| 473 | 8 | 0,8 → 1 |
| 474 | 8 | 1 → 1 |
| 475 | 8 | 0,667 → 1 |
| 476 | 8 | 0,8 → 1 |
| 477 | 9 | 1 → 1 |
| 478 | 8 | 1 → 1 |
| 479 | 8 | 0,75 → 1 |
| 480 | 8 | 0,33 → 1 |
| 481 | 8 | 0 → 1 |
| 482 | 8 | 1 → 1 |
| 483 | 8 | 1 → 1 |
| 484 | 8 | 1 → 1 |
| 485 | 8 | 1 → 1 |
| 486 | 8 | 1 → 1 |
| 487 | 8 | 0,67 → 1 |

## Sprawdzenia zbiorcze

- Manifest zadań: 1786 zadań, `CONTENT e560daf3e0b079ac`, `RUBRIC 23f65c49d2023987`, zestaw `ts-a7f298068022`. Zmieniło się tylko pole `rubric` we wszystkich 50 kluczach partii.
- Migracja v3 (`--manifest`, `--check`): zgodna; `manifest/task-spec-v3.json` bez zmian. Wszystkie 50 publicznych kontraktów i schematów kanału A jest zgodnych z zapisanym przebiegiem.
- Audyt v3: cztery z pięciu kontroli OK, 10 rozjazdów komentarzy `TASK-SPEC-V3`; raport identyczny jak na `1b235d5`.
- Lista rdzenia (`--wpisz`, `--check`): 74 kandydatów i 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru.
- Selektor (`--sprawdz`): wszystkie 13 partii zgodnych. Testy selektora i listy rdzenia: 53 zaliczone. Testy selektora i pięciu regresji potoku: 18 zaliczonych.
- Próby autora w WSL: 354 próby odpowiedzi i 50 kontroli polecenia. Odtworzenie Qwen: 22 oceny wzrosły, 28 bez zmian. Każdy wzrost zweryfikowano na treści zapisanej odpowiedzi.
- Pierwszy pełny przebieg `-m "not toolchain" -n 4 --dist loadscope` (WSL, 41 min 42 s): 12 534 zaliczone, 249 pominiętych, 1 xfail, 52 niepowodzenia. 22 z nich odtworzono na czystym `1b235d5`.
- Po poprawkach ponowiono wszystkie pozostałe niepowodzenia z pełnego przebiegu, w tym przypadek przerwany brakiem slotu workera. Przeszło 429 testów: 404 próby autora i 25 regresji. Nie odtworzono nowej regresji.

Kontynuacja: [karty 488–537](rozszerzenie-core-v1-488-537.md).
