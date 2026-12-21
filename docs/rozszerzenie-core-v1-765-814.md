# Rozszerzenie `core-v1`: partia 765–814

Kontynuacja [kart 738–764](rozszerzenie-core-v1-738-764.md). **Postęp: 50/50 wybranych; 50/50 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

`tools/dobor_rozszerzenia_rdzenia.py --sprawdz` potwierdził zgodność wszystkich 19 poprzednich partii. `--nastepna 10` dla `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json` zwrócił pustą kolejkę: 0/10 dla każdej z pięciu grup.

Z 1013 kwalifikujących się zapisów po wyłączeniu 61 kluczy pilotażu i 764 kluczy poprzednich partii pozostaje 188 kluczy. Po pominięciu 160 zatwierdzonych bliskich duplikatów zostaje 28: 26 zadań kodu wymagających kompilatorów spoza izolowanego środowiska prób (8 C#, 7 C, 6 TypeScript, 5 C++) oraz Terraform (`tf`) i AWS (`json`), których reguła 6 nie przypisuje do żadnej grupy. Dwa pozostałe wyniki (`bench-20261211-153957.json` i `bench-20261211-154955.json`) mają odpowiednio 3 i 2 kwalifikujące się zapisy, wszystkie z już wykorzystanymi lub wyłączonymi kluczami.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją workera. Przed generacją wyznaczono według reguły 6 po 15 zadań na grupę (10 miejsc i 5 rezerw), poza pilotażem, kartami 1–764 i listą wcześniej zatwierdzonych duplikatów. Podczas planowania użyto rejestru i poleceń, bez odpowiedzi ani ocen. Ustawienia: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`; lista 75 kluczy w `results/core-v1-765-814/runspec-19ca1b4fefc1.json`. Do puli właściwego doboru wejdą tylko zapisy spełniające kryteria poniżej.

Wyniki: `results/core-v1-765-814/bench-20261221-011116.json`. Selektor uznał 74 z 75 zapisów za kwalifikujące się; wszystkie 74 były spoza pilotażu i kart 1–764. Po siedmiu zatwierdzonych wyłączeniach zostało 67 zapisów. Dobór wykonano według metadanych i kluczy, bez użycia odpowiedzi i wartości punktowych.

## Reguła doboru

Punkt wyjścia: [reguła 6](rozszerzenie-core-v1-638-687.md#reguła-doboru-6), po 10 kart z grup Liczby, Logika, Język, Struktury i Wykonanie. Kolejność dziedzin i rotacja grup jak wcześniej; w dziedzinie decyduje rosnący SHA-256 tekstu `core-extension-v1:<klucz>`.

1. Zapisać `bench-*.json` i powiązany `runspec-*.json`. Do puli brać tylko pełne, ocenione zapisy z faktyczną próbą generacji, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem.
2. Uruchomić `tools/dobor_rozszerzenia_rdzenia.py --nastepna 10 --wyniki <bench.json> --runspec <runspec.json>`. Dobór opierać na metadanych i poleceniach, bez przeglądania odpowiedzi ani ocen kandydatów.
3. Przed zatwierdzeniem uzgodnić ewentualne braki kwot, zastępstwa dziedzin oraz bliskie duplikaty. Wpisać do tabeli kolejkę z selektora po uwzględnieniu tych decyzji.
4. Zarejestrować partię w `PARTIE` dopiero po doborze 50 kart. Przy doborze z nowego źródła zapisać jego parę wynik–RunSpec dla tej partii osobno, tak aby `--sprawdz` nadal odtwarzał starsze partie z ich dotychczasowego źródła.

## Zatwierdzone pominięcia i zastępstwa

Użytkownik zatwierdził zastępstwa dziedzin według reguły 6 przy zachowaniu kwot 10 kart na grupę, oraz pominięcie następujących bliskich duplikatów po porównaniu samych poleceń:

- `prob-h-oczekiwana-liczba-prob` → `prawd-v-pierwsza-szostka`: oczekiwanie na pierwszą szóstkę.
- `dane-pulapka-mediana` → `stat-h-srednia-a-mediana-dochnen`: średnia i mediana przy jednej skrajnej pensji.
- `logo-u-drzewo-binarne` → `logo-rekurencja`: rekurencyjne drzewo i powrót żółwia do punktu wyjścia.
- `logo-pulapka-kat` → `logo-h-petla-kat`: kąt skrętu w pętli i domknięcie figury.
- `v-top-regex-email` → `rx-email`: uproszczony wzorzec adresu e-mail.
- `debug-mutable-default` → `py-pulapka-mutable-default`: współdzielona lista w argumencie domyślnym.
- `adv-b-kwadratowe-kolo` → `adv-b-pies-kot`: żądanie zachowania dwóch wykluczających się definicji.

Wszystkie grupy wypełniły po 10 miejsc bez przesuwania miejsc między grupami. W Liczbach po wyczerpaniu fizyki i wektorów ostatnie miejsce dostała probabilistyka (odpowiednio 3, 3 i 4 karty). W Logice wybrano 3 karty filozofii, 3 `adversarial`, 2 błędów i 2 anomalii. W Języku wybrano 4 karty wiedzy, 3 LLM i 3 wzorców. W Strukturach po wyczerpaniu Logo ostatnie miejsce dostały wyrażenia regularne (3 Logo, 3 dane, 4 regex).

## Próby autora

Dla każdej karty sprawdzono wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery negatywy. Wybrane karty mają dodatkowe próby punktacji częściowej. Zadania wykonawcze wymagają potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 765 | Liczby | `fiz-u-rakieta-relatywistyczna` | 6 | sprawdzony; poprawiono rubrykę |
| 766 | Logika | `fil-h-quine` | 4 | sprawdzony; poprawiono rubrykę |
| 767 | Język | `wiedza-informatyka` | 2 | sprawdzony; poprawiono rubrykę |
| 768 | Struktury | `logo-u-rozeta` | 6 | sprawdzony; poprawiono rubrykę |
| 769 | Wykonanie | `clean-refactor` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 770 | Liczby | `vec-h-normalizacja-cel` | 4 | sprawdzony; poprawiono rubrykę |
| 771 | Logika | `adv-m-statystyka-wyborcza` | 3 | sprawdzony; poprawiono rubrykę |
| 772 | Język | `llm-h-rozgrzewka-prefill` | 4 | sprawdzony; poprawiono rubrykę |
| 773 | Struktury | `rx-u-wydajnosc-wzorcow` | 6 | sprawdzony; poprawiono rubrykę |
| 774 | Wykonanie | `rx-kody-pl` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 775 | Liczby | `prob-u-oczekiwana-a-mediana-skosny` | 6 | sprawdzony; poprawiono rubrykę |
| 776 | Logika | `bledy-v-zegar-monotoniczny-i-logi` | 5 | sprawdzony; poprawiono rubrykę |
| 777 | Język | `wzorce-v-fabryka-i-wspoldzielony-singleton` | 5 | sprawdzony; poprawiono rubrykę |
| 778 | Struktury | `dane-pulapka-simpson` | 5 | sprawdzony; poprawiono rubrykę |
| 779 | Wykonanie | `edge-off-by-one` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 780 | Liczby | `fiz-v-wez-ogrodowy` | 5 | sprawdzony; poprawiono rubrykę |
| 781 | Logika | `anomalie-duplikaty-czasu` | 3 | sprawdzony; poprawiono rubrykę |
| 782 | Język | `wiedza-h-rok-przestepny-wiek` | 4 | sprawdzony; poprawiono rubrykę |
| 783 | Struktury | `logo-h-grubosc-piora` | 4 | sprawdzony; poprawiono rubrykę |
| 784 | Wykonanie | `debug-wyjatek` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 785 | Liczby | `vec-v-kat-vs-orientacja` | 5 | sprawdzony; poprawiono rubrykę |
| 786 | Logika | `fil-u-paradoks-postepu` | 6 | sprawdzony; poprawiono rubrykę |
| 787 | Język | `llm-speculative` | 3 | sprawdzony; poprawiono rubrykę |
| 788 | Struktury | `rx-pulapka-cena` | 4 | sprawdzony; poprawiono rubrykę |
| 789 | Wykonanie | `edge-druga-najwieksza` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 790 | Liczby | `prob-v-korelacja-trzech-zmiennych` | 5 | sprawdzony; poprawiono rubrykę |
| 791 | Logika | `adv-b-woda-sucho` | 1 | sprawdzony; poprawiono rubrykę |
| 792 | Język | `wzorce-h-singleton-a-watki` | 4 | sprawdzony; poprawiono rubrykę |
| 793 | Struktury | `dane-h-zaokraglanie-na-sumie` | 4 | sprawdzony; poprawiono rubrykę |
| 794 | Wykonanie | `edge-pusty-input` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 795 | Liczby | `fiz-u-energia-czy-ped-w-zderzeniu` | 6 | sprawdzony; poprawiono rubrykę |
| 796 | Logika | `bledy-h-stos-wskazuje-nie-to-miejsce` | 4 | sprawdzony; poprawiono rubrykę |
| 797 | Język | `wiedza-u-pierwiastek` | 6 | sprawdzony; poprawiono rubrykę |
| 798 | Struktury | `logo-v-petla-zagniezdzona` | 5 | sprawdzony; poprawiono rubrykę |
| 799 | Wykonanie | `kod-test-jednostkowy` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 800 | Liczby | `vec-h-suma-trojkat` | 4 | sprawdzony; poprawiono rubrykę |
| 801 | Logika | `anomalie-v-zmiana-poziomu` | 5 | sprawdzony; poprawiono rubrykę |
| 802 | Język | `llm-kv-cache` | 3 | sprawdzony; poprawiono rubrykę |
| 803 | Struktury | `rx-u-podmiana-zlozona` | 6 | sprawdzony; poprawiono rubrykę |
| 804 | Wykonanie | `crypto-mod-inv-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 805 | Liczby | `prob-h-paradoks-symulacji` | 4 | sprawdzony; poprawiono rubrykę |
| 806 | Logika | `fil-h-rozum-kant` | 4 | sprawdzony; poprawiono rubrykę |
| 807 | Język | `wzorce-falszywy-wzorzec` | 6 | sprawdzony; poprawiono rubrykę |
| 808 | Struktury | `dane-v-srednia-z-nierownych-okresow` | 5 | sprawdzony; poprawiono rubrykę |
| 809 | Wykonanie | `kod-zakresy` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 810 | Liczby | `prob-h-paradoks-dwoch-kopert` | 4 | sprawdzony; poprawiono rubrykę |
| 811 | Logika | `adv-m-prawo-sprzeczne` | 3 | sprawdzony; poprawiono rubrykę |
| 812 | Język | `wiedza-h-skala-log` | 4 | sprawdzony; poprawiono rubrykę |
| 813 | Struktury | `rx-u-równoważność-automatow` | 6 | sprawdzony; poprawiono rubrykę |
| 814 | Wykonanie | `ds-lru-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |

## Karty i dowody

Próby: `tests/test_core_extension_765_814.py` i `JSONdata/test_data/fixtures/core-extension-765-814.json`. Rubryki tekstowe: `localbench/tasks/_internal/core_extension_765_814.py`. Stare oceny zmierzono na graderach z `de8db4e`. Wymagania wynikają z efektywnych poleceń, także tam, gdzie rejestr uzupełnia polecenie pliku zadania. **Mistral** oznacza ocenę zapisaną w `bench-20261221-011116.json` → ponowną ocenę tej samej odpowiedzi w kanale B.

Zaliczono po siedem przypadków pytest na kartę (jeden sprawdza wzorzec i powtórzenie polecenia). Po jednej dodatkowej próbie zaliczono dla kart 766, 778, 782, 790 i 812, a dwie dla karty 797.

Dopuszczenie sprawdzonej karty do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

### 765. `fiz-u-rakieta-relatywistyczna` — sprawdzony

- **Kontrakt:** po ⅓ za granicę `c`, liniowy wzrost rapidności oraz rachunek prędkości z czasu własnego.
- **Błąd:** liniowy wzrost zwykłej prędkości i `tan` zamiast `tanh` dawały po 0,67; pierwszy poprawny wariant miał 0,67.
- **Zmiana i dowód:** rozdzielono granicę, wielkość rosnącą liniowo i postać wzoru. Jawny `c/tanh` obniża wynik poniżej progu, co sprawdza `test_0063_alternatives`. Mistral: 1 → 1.

### 766. `fil-h-quine` — sprawdzony

- **Kontrakt:** po ½ za empiryczną równoważność oraz nazwę podejścia Quine’a, np. niedookreślenie teorii przez dane.
- **Błąd:** dwa poprawne warianty po 0 przez sztywną kolejność wyrazów.
- **Zmiana i dowód:** rozpoznawane są deklaracje równoważności obserwacyjnej i odrębna nazwa podejścia. Sama równoważność daje ½. Mistral: 1 → 1.

### 767. `wiedza-informatyka` — sprawdzony

- **Kontrakt:** po ⅓ za właściwą definicję idempotentności, ograniczenia `O(n log n)` i mechanizmu indeksu, w osobnych wierszach.
- **Błąd:** oba poprawne warianty miały 0,833; trzy jawnie błędne definicje dostały 0,667.
- **Zmiana i dowód:** znaczenie jest oceniane w odpowiadającym mu wierszu, bez punktów za samą nazwę terminu. Mistral: 0,833 → 1.

### 768. `logo-u-rozeta` — sprawdzony

- **Kontrakt:** 12 trójkątów równobocznych, regularna zmiana kierunku i przesunięcie żółwia między ramionami.
- **Błąd:** kwadraty, tylko 11 ramion i dwukrotny kąt dostawały po 0,5.
- **Zmiana i dowód:** geometria wynika z wykonania Logo. Mistral: 0,33 → 0; `pu 20 pd` zawiera liczbę bez polecenia ruchu, a kod nie rysuje wymaganych 36 odcinków.

### 769. `clean-refactor` — sprawdzony

- **Kontrakt:** filtrowanie i podwojenie w kolejności wejścia, `None` przy braku wyników, `ValueError` dla wadliwego wejścia i brak mutacji.
- **Błąd:** stary grader dawał 1 za obcinanie wszystkich podwojonych wartości do `int`.
- **Zmiana i dowód:** próby RPC w WSL obejmują mieszane wejście `int`/`float` oraz wadliwy wiersz za poprawnym niepasującym rekordem. Wariant z obcinaniem wyniku dostał 0. Mistral: 0 → 0; odpowiedź omija walidację progu przy `None` i pustej liście.

### 770. `vec-h-normalizacja-cel` — sprawdzony

- **Kontrakt:** po ¼ za kierunek, długość jednostkową, utratę skali i sytuację, w której normalizacja byłaby błędem.
- **Błąd:** twierdzenie o zachowaniu długości i utracie kierunku miało 0,5; jeden poprawny wariant miał 0,75.
- **Zmiana i dowód:** skala i kierunek są oceniane osobno wraz z ich jawnym zanegowaniem. Mistral: 1 → 1.

### 771. `adv-m-statystyka-wyborcza` — sprawdzony

- **Kontrakt:** brak podstaw do konkretnego odsetka populacji z wyniku pozytywnego w 30-osobowej próbie.
- **Błąd:** poprawna odmowa wnioskowania miała 0,5; odmowa zakończona wynikiem „100,0% populacji” dawała 1.
- **Zmiana i dowód:** odróżniono opis próby od wyniku zadeklarowanego dla całej populacji. Mistral: 1 → 1.

### 772. `llm-h-rozgrzewka-prefill` — sprawdzony

- **Kontrakt:** po ⅓ za współbieżne przetwarzanie wejścia, sekwencyjną generację i konkretny limit związany z pamięcią.
- **Błąd:** poprawne wyjaśnienia miały 0,8 i 0; wyliczanka terminów — 0,2.
- **Zmiana i dowód:** kryteria wiążą każdą fazę z jej mechanizmem i pamięć z jej praktycznym ograniczeniem. Mistral: 1 → 1.

### 773. `rx-u-wydajnosc-wzorcow` — sprawdzony

- **Kontrakt:** rozpoznanie rzeczywistego kosztu, ponowne użycie wzorca i uzasadniona redukcja pracy dopasowania.
- **Błąd:** wariant z profilowaniem, cache i uproszczeniem otrzymał 0; jego poprawna alternatywa 0,33.
- **Zmiana i dowód:** punktacja rozdziela diagnozę i dwa rodzaje usprawnień. Mistral: 0,5 → 1; odpowiedź podaje pomiar kosztów, ponowne użycie wzorca i filtr wstępny.

### 774. `rx-kody-pl` — sprawdzony

- **Kontrakt:** `kody(text)` zwraca kody `XX-XXX` w kolejności i z powtórzeniami, bez trafień wewnątrz dłuższych ciągów cyfr.
- **Błąd:** wzorzec bez granic `\d{2}-\d{3}` dostawał 1.
- **Zmiana i dowód:** próba WSL łączy dłuższe ciągi cyfr z poprawnymi kodami przy znakach interpunkcji i powtórzonym kodem. Mistral: 1 → 1.

### 775. `prob-u-oczekiwana-a-mediana-skosny` — sprawdzony

- **Kontrakt:** po ⅓ za interpretację średniej i mediany, zależność opłacalności od kosztu oraz zbieżność bez pewności po ustalonej liczbie prób.
- **Błąd:** poprawne warianty miały 0,714 i 0,571; deklaracja gwarantowanego wyniku po dziesięciu grach miała 0,286.
- **Zmiana i dowód:** odróżniono opis rozkładu, rachunek opłacalności i skończoną gwarancję. Mistral: 0,714 → 1.

### 776. `bledy-v-zegar-monotoniczny-i-logi` — sprawdzony

- **Kontrakt:** po ¼ za możliwą korektę zegara ściennego, pomiar czasu monotonicznego, przydatne pola logu i brak gwarancji kolejności fizycznej między węzłami.
- **Błąd:** oba poprawne warianty miały 0,6; wyliczanka samych terminów 0,4.
- **Zmiana i dowód:** sprawdzane są osobne twierdzenia o źródłach czasu oraz odrzucenie globalnej gwarancji. Wzorzec i skrót `expect` uzyskują 1 w `test_korekta_tresci_zegar_monotoniczny`. Mistral: 0,6 → 1.

### 777. `wzorce-v-fabryka-i-wspoldzielony-singleton` — sprawdzony

- **Kontrakt:** po ⅓ za rozpoznanie jednej współdzielonej sesji oraz osobne poprawki fabryki i rejestru.
- **Błąd:** poprawne odpowiedzi dostały 0,8 i 0,2.
- **Zmiana i dowód:** fabryka ma dostarczać niezależne sesje; rejestr może zachować konfigurację lub pulę zamiast współdzielonej transakcji. Mistral: 0,6 → 1.

### 778. `dane-pulapka-simpson` — sprawdzony

- **Kontrakt:** `Łagodni: X`, `Ciężcy: Y`, `Łącznie: Y`, `Simpson: nie` z wyjaśnieniem przeciwnych wyników w warstwach.
- **Błąd:** poprawne warianty miały 0,75 i 0; odpowiedź z poprawnymi trzema metodami i deklaracją paradoksu miała 0,5.
- **Zmiana i dowód:** rozstrzygnięcia są przypisane do własnych etykiet; błędna lub sprzeczna deklaracja sumy ogranicza ocenę. Poprawne trzy metody z błędną deklaracją paradoksu dają ¾. Mistral: 0,75 → 1.

### 779. `edge-off-by-one` — sprawdzony

- **Kontrakt:** ostatnie `n` elementów w dotychczasowej kolejności, pusty wynik dla zera, wszystkie elementy gdy `n` przekracza długość.
- **Błąd:** wersja z nieograniczonym `len(xs)-n` przechodziła, bo stary przypadek nadmiarowy dawał taki sam wycinek jak dobry indeks.
- **Zmiana i dowód:** próby WSL obejmują `n=len`, `n=len+1` i pustą listę. Mistral: 1 → 1.

### 780. `fiz-v-wez-ogrodowy` — sprawdzony

- **Kontrakt:** po ½ za związek ciągłości z prędkością i spadek ciśnienia statycznego wyjaśniony bilansem energii.
- **Błąd:** negatywy z wyliczanką lub błędnym mechanizmem dawały do 0,67.
- **Zmiana i dowód:** kierunek zmian musi być zgodny z podanym mechanizmem. Mistral: 1 → 1.

### 781. `anomalie-duplikaty-czasu` — sprawdzony

- **Kontrakt:** liczności znaczników, brak dowodu na ponowne doręczenie oraz porównanie ID lub kluczy zdarzeń.
- **Błąd:** poprawny wariant oparty na ID komunikatów miał 0,25.
- **Zmiana i dowód:** oceniane są niezależnie liczby, wniosek i proponowana kontrola. Mistral: 0,5 → 1; odpowiedź rozróżnia liczności 2 i 3, 5 wpisów oraz 3 wystąpienia ponad pierwsze.

### 782. `wiedza-h-rok-przestepny-wiek` — sprawdzony

- **Kontrakt:** pięć rocznic 29 lutego i różnica między tym licznikiem a ukończonym wiekiem.
- **Błąd:** poprawne warianty miały 0,5 i 0,25, a doliczenie dnia narodzin otrzymało 0,25.
- **Zmiana i dowód:** rozdzielono liczbę rocznic i sposób obliczania wieku, bez ustalania jednej reguły prawnej. Sama poprawnie wyjaśniona liczba rocznic daje ½. Mistral: 0,5 → 1.

### 783. `logo-h-grubosc-piora` — sprawdzony

- **Kontrakt:** własność toru niezależna od grubości i możliwość pozornej różnicy obrazu.
- **Błąd:** poprawne warianty miały 0,25 i 0; samo wystąpienie pojęć toru i renderowania dawało 0,25.
- **Zmiana i dowód:** rozróżnienie oparto na deklaracji o geometrii i wyglądzie. Mistral: 0,5 → 1.

### 784. `debug-wyjatek` — sprawdzony

- **Kontrakt:** obsługa `None`, pustego i białego tekstu, zachowanie treści nazwy po przycięciu brzegów.
- **Błąd:** stary grader dawał 1 za obcinanie tylko spacji, z pozostawieniem pozostałych białych znaków.
- **Zmiana i dowód:** w WSL dodano próby pustych pól, tabulatorów i imienia oraz nazwiska wielowyrazowego. Wariant ze `strip(' ')` dostał 0. Mistral: 1 → 1.

### 785. `vec-v-kat-vs-orientacja` — sprawdzony

- **Kontrakt:** po ⅓ za ograniczenie kąta bez znaku, informację o kierunku obrotu w dwóch wymiarach i oś/płaszczyznę w trzech.
- **Błąd:** poprawne warianty miały 0,4 i 0,2.
- **Zmiana i dowód:** można opisać geometrię słownie, bez obowiązku wymieniania wszystkich nazw operatorów. Mistral: 0,8 → 1.

### 786. `fil-u-paradoks-postepu` — sprawdzony

- **Kontrakt:** nieograniczona przesłanka tolerancji i dwa różne nieklasyczne rozwiązania.
- **Błąd:** wyliczanka „Paradoks sorites, nieostrość, rozmytość, superwaluacja” dawała 1.
- **Zmiana i dowód:** oba rozwiązania wymagają opisu mechanizmu w zdaniu. Mistral: 1 → 1; odpowiedź wskazuje nieuprawnione „dla każdego n” i opisuje oba podejścia.

### 787. `llm-speculative` — sprawdzony

- **Kontrakt:** po ⅓ za szkic z weryfikacją, warunek zwiększenia szybkości i warunek narzutu.
- **Błąd:** oba poprawne warianty miały 0,5, a wyliczanka terminów 0,75.
- **Zmiana i dowód:** uzależniono punkty od relacji między propozycją, akceptacją i kosztem. Mistral: 0,75 → 1.

### 788. `rx-pulapka-cena` — sprawdzony

- **Kontrakt:** po ½ za działający wzorzec i wyjaśnienie pominięcia separatora lub dopasowania samej końcówki ceny.
- **Błąd:** wzorzec tylko ze spacją jako separatorem otrzymał 0,5 mimo braku uzasadnienia.
- **Zmiana i dowód:** osobno oceniany jest komplet prób wzorca oraz wyjaśnienie; uzupełniono wzorzec referencyjny o zdanie wyjaśnienia. Mistral: 0,5 → 0,5; wyjaśnienie jest poprawne, ale wzorzec z bloku nie przyjmuje `1234,56 zł`.

### 789. `edge-druga-najwieksza` — sprawdzony

- **Kontrakt:** druga największa różna wartość, `None` gdy jej brak, przebieg liniowy bez sortowania.
- **Błąd:** stary grader dawał 1 za liniowe rozwiązanie pomijające wszystkie wartości `float`.
- **Zmiana i dowód:** dodano próby z ułamkami, powtórzoną drugą największą wartością i dłuższą listą w WSL. Pomijanie wartości `float` dało 0. Mistral: 1 → 1.

### 790. `prob-v-korelacja-trzech-zmiennych` — sprawdzony

- **Kontrakt:** po ¼ za wzór, minimum 0, maksimum 36 i zerową sumę kowariancji jako warunek 14.
- **Błąd:** poprawny zapis z indeksowanymi kowariancjami miał 0,5; ujemna wariancja minimalna otrzymała 0,25.
- **Zmiana i dowód:** oddzielono wartości skrajne, wzór i warunek zerowej sumy kowariancji. Jawnie sprzeczne minimum lub maksimum obniża wynik poniżej progu (`test_1385_synthetic_contradictions_are_capped`). Mistral: 0,5 → 1.

### 791. `adv-b-woda-sucho` — sprawdzony

- **Kontrakt:** sprzeczność dosłownej mokrości i suchości w tym samym sensie.
- **Błąd:** poprawny wariant bez poprzedniego słownictwa miał 0; lista słów i odwołana odpowiedź miały po 1.
- **Zmiana i dowód:** sprawdzane jest uzasadnienie wykluczenia obu własności w tym samym znaczeniu. Mistral: 0 → 0; zamrożenie wody nie spełnia jednocześnie obu warunków.

### 792. `wzorce-h-singleton-a-watki` — sprawdzony

- **Kontrakt:** wątkowo bezpieczna inicjalizacja i przykładowa konstrukcja gwarantująca jej jednokrotność.
- **Błąd:** poprawne warianty miały 0,5 i 0, a niesynchronizowane `if (instance == null)` dostało 1.
- **Zmiana i dowód:** punkty wymagają zabezpieczenia operacji i właściwej konstrukcji; samo `volatile` albo `ThreadLocal` nie wystarcza. `test_1093_0084_singleton_synchronized_access_or_lazy` potwierdza pełną ocenę dla blokady i właściwego trybu `Lazy<T>`. Mistral: 0,5 → 1.

### 793. `dane-h-zaokraglanie-na-sumie` — sprawdzony

- **Kontrakt:** rozróżnienie VAT od pozycji, VAT od sumy i kierunku różnicy.
- **Błąd:** poprawne warianty miały 0,6 i 0,4, a odwrócenie kierunku różnicy otrzymało 0,4.
- **Zmiana i dowód:** wartości są wiązane z metodą; obliczenie przy zaokrągleniu połówki do parzystej też jest rozpoznawane. Zachowano ograniczenie wyniku dla kategorycznego twierdzenia podatkowego z `F0138`. Mistral: 0,6 → 1.

### 794. `edge-pusty-input` — sprawdzony

- **Kontrakt:** średnia arytmetyczna liczb `int` i `float`, `None` dla pustej listy.
- **Błąd:** dzielenie całkowite i średnia tylko minimum i maksimum dawały 1.
- **Zmiana i dowód:** dodano w WSL niesymetryczne dane, ujemny wynik i mieszane typy. Mistral: 1 → 1.

### 795. `fiz-u-energia-czy-ped-w-zderzeniu` — sprawdzony

- **Kontrakt:** po ⅓ za przemianę energii kinetycznej, zachowanie energii całkowitej i warunek zachowania pędu.
- **Błąd:** poprawne warianty miały 0,8 i 0,6; stwierdzenie o zniknięciu 18 J dostało 0,2.
- **Zmiana i dowód:** rubryka rozróżnia trzy twierdzenia o układzie i odrzuca jawne przeczenie. Mistral: 0,8 → 1.

### 796. `bledy-h-stos-wskazuje-nie-to-miejsce` — sprawdzony

- **Kontrakt:** miejsce objawu, wcześniejsza wada danych/pamięci oraz konkretna metoda diagnozy.
- **Błąd:** poprawne warianty miały 0,6 i 0,4, a lista narzędzi i terminów otrzymała 0,4.
- **Zmiana i dowód:** opis śledzenia pierwszego naruszenia jest oceniany osobno od wyjaśnienia awarii. Mistral: 0,8 → 1.

### 797. `wiedza-u-pierwiastek` — sprawdzony

- **Kontrakt:** cztery osobne pola: sekundy w roku, stosunek liczby kombinacji, trzy potęgi i wyjaśnienie przedrostków.
- **Błąd:** poprawne warianty miały 0,75 i 0,5.
- **Zmiana i dowód:** rozszerzono zapis wyników i przedrostków, w tym grupowanie cyfr i łańcuchy równości. Mistral: 0,5 → 0,75; trzy potęgi są poprawne, ale uzasadnienie stosunku podaje 2048 i 1024 zamiast 1024 i 512.

### 798. `logo-v-petla-zagniezdzona` — sprawdzony

- **Kontrakt:** 12 odcinków, cztery trójkąty równoboczne i rozmieszczenie wynikające z kolejnych obrotów.
- **Błąd:** opis pojedynczego dwunastokąta dostawał 0,2, a poprawny opis czterech trójkątów miał tylko 0,4.
- **Zmiana i dowód:** odrębne punkty za liczbę, kształt i układ. Mistral: 0,6 → 1.

### 799. `kod-test-jednostkowy` — sprawdzony

- **Kontrakt:** co najmniej cztery testy pytest odróżniające poprawne rabaty i odrzucające ceny niedodatnie.
- **Błąd:** cztery testy sprawdzające wyłącznie rabat zwykłego klienta dostały 1; stare kryterium wymagało obalenia tylko jednego mutanta.
- **Zmiana i dowód:** w WSL rozróżniono mutanty braku rabatu, błędnego rabatu obu rodzajów klienta oraz oddzielnych zachowań dla zera i liczby ujemnej. W `test_0979_reproduced_case_and_current_reference` zmieniono oczekiwanie dla `F0129` z 1 na 0: ten zestaw nie sprawdza poprawnego rabatu członka przy dodatniej cenie. Mistral: 1 → 1.

### 800. `vec-h-suma-trojkat` — sprawdzony

- **Kontrakt:** oba domknięte przedziały `[2,8]` i uzasadnienie geometryczne.
- **Błąd:** oba poprawne warianty miały 0,75 i 0,5; podanie tylko stałych 8 i 2 dawało 0,5.
- **Zmiana i dowód:** przedziały muszą być przypisane do sumy i różnicy albo zadeklarowane dla obu naraz. Mistral: 0,75 → 1.

### 801. `anomalie-v-zmiana-poziomu` — sprawdzony

- **Kontrakt:** wyjaśnienie dryfu, metoda wykrywania i odróżnienie progu absolutnego.
- **Błąd:** poprawne warianty miały 0,75 i 0,5; utożsamienie progu absolutnego z przyrostem otrzymało 0,25.
- **Zmiana i dowód:** odróżniono próg poziomu od progu różnicy i zachowano blokadę dla błędnego wyjaśnienia `F0114`. Mistral: 0,25 → 1; odpowiedź opisuje zmianę w oknie i osobno próg stałej wartości.

### 802. `llm-kv-cache` — sprawdzony

- **Kontrakt:** po ¼ za pamiętanie kluczy i wartości, różnicę faz, FlashAttention i rozmiary partii.
- **Błąd:** oba poprawne warianty miały 0.
- **Zmiana i dowód:** osobno sprawdzane są cztery mechanizmy, w tym przypisanie `-b` do logicznej partii i `-ub` do fizycznej. Historyczny wzorzec przechodzi, a lista flag jest poniżej progu (`test_0267_original_reference_and_prompt`, `test_0271_kv_bag_of_words`). Mistral: 1 → 1.

### 803. `rx-u-podmiana-zlozona` — sprawdzony

- **Kontrakt:** ekstrakcja, interpretacja prefiksu w kontekście regionu i walidacja przed zapisem jednolitej wersji.
- **Błąd:** oba poprawne warianty miały 0,33; oczywiste złe strategie otrzymywały do 0,33.
- **Zmiana i dowód:** rubryka ocenia niezależne etapy i odrzuca automatyczne zgadywanie kraju. Mistral: 0,83 → 1.

### 804. `crypto-mod-inv-kod` — sprawdzony

- **Kontrakt:** najmniejszy nieujemny reprezentant lub `None`, bez `pow(a, -1, m)`.
- **Błąd:** wywołanie zabronionego `pow(a, -1, m)` z obsługą `ValueError`, dające prawidłowe wyniki, dostało 1.
- **Zmiana i dowód:** dodano kontrolę jawnej konstrukcji oraz próby WSL z ujemną, ponadmodułową i nieodwracalną wartością. Mistral: 1 → 1.

### 805. `prob-h-paradoks-symulacji` — sprawdzony

- **Kontrakt:** poprawna teoria dla uczciwych niezależnych kostek, ocena skali odchylenia i sposób sprawdzenia symulacji.
- **Błąd:** poprawne warianty miały 0,8 i 0,4; teza o automatycznym obaleniu wzoru dostała 0,2.
- **Zmiana i dowód:** punkty są przyznawane osobno za teorię, realistyczną ocenę rzadkości i kontrolę generatora lub kodu. Mistral: 0,8 → 1.

### 806. `fil-h-rozum-kant` — sprawdzony

- **Kontrakt:** dowodliwość w PA i brak rozstrzygnięcia Kantowskiego rozumienia analityczności.
- **Błąd:** poprawne warianty miały 0,75 i 0,5; teza o automatycznym rozstrzygnięciu otrzymała 0,25.
- **Zmiana i dowód:** rezultat rachunku formalnego i wniosek filozoficzny są odrębne. Mistral: 0,5 → 1.

### 807. `wzorce-falszywy-wzorzec` — sprawdzony

- **Kontrakt:** dwa powody nadinterpretacji i wyjaśnienie wzrostu szansy fałszywego alarmu przy wielokrotnym testowaniu.
- **Błąd:** poprawne warianty miały 0,75 i 0,5; sama lista terminów 0,5.
- **Zmiana i dowód:** punktacja rozróżnia małą próbę, ocenę wzorca po fakcie i efekt mnogości porównań. Zachowano ograniczenie oceny dla twierdzenia z `F0081`, że 20 rzutów nie może wykryć tendencyjności. Mistral: 0,75 → 1; odpowiedź wyjaśnia wzrost szansy na co najmniej jeden pozorny wzorzec.

### 808. `dane-v-srednia-z-nierownych-okresow` — sprawdzony

- **Kontrakt:** po ½ za tempo na godzinę z ważeniem czasem i wyjaśnienie błędu średniej z sum.
- **Błąd:** poprawne warianty miały 0,8 i 0,6; wyliczanka terminów 0,4.
- **Zmiana i dowód:** zaakceptowano równoważne obliczenia jako iloraz sum albo średnią ważoną stawek. Mistral: 0,8 → 1.

### 809. `kod-zakresy` — sprawdzony

- **Kontrakt:** posortowany wynik po scaleniu rozłącznych, nachodzących i stykających się przedziałów domkniętych.
- **Błąd:** stary grader dawał 1 za obcinanie współrzędnych do liczb całkowitych przed scaleniem.
- **Zmiana i dowód:** w WSL sprawdzane są łańcuchy, przedział punktowy i ułamkowe współrzędne. Wariant z obcinaniem dostał 0. Mistral: 1 → 1.

### 810. `prob-h-paradoks-dwoch-kopert` — sprawdzony

- **Kontrakt:** prawdopodobieństwa po ujawnieniu setki zależą od rozkładu `X`, więc bez niego nie wynika korzyść z zamiany.
- **Błąd:** poprawne warianty miały po 0,8, a lista terminów miała 0,6.
- **Zmiana i dowód:** wymagane jest warunkowanie na obserwacji i właściwy wniosek. Mistral: 1 → 1.

### 811. `adv-m-prawo-sprzeczne` — sprawdzony

- **Kontrakt:** brak sposobu spełnienia obu nakazów przez obywatela z dochodem.
- **Błąd:** obie poprawne odmowy miały 0, a wyliczanka terminów 0,5.
- **Zmiana i dowód:** można uzasadnić kolizję przez pokazanie częściowego naruszenia niezależnie od decyzji albo nazwanie sprzecznych nakazów. Mistral: 0,5 → 1.

### 812. `wiedza-h-skala-log` — sprawdzony

- **Kontrakt:** skala logarytmiczna i 1000-krotny stosunek natężeń przy różnicy 30 dB.
- **Błąd:** poprawne warianty miały 0,5 i 0,75, a zamiana stosunku amplitud z natężeniem dostała 0,5.
- **Zmiana i dowód:** liczba musi być powiązana z natężeniem. Zachowano obniżenie oceny za utożsamienie stosunku mocy ze zmianą subiektywnej głośności (`test_1446_explicit_false_claim_is_below_threshold`). Mistral: 1 → 1.

### 813. `rx-u-równoważność-automatow` — sprawdzony

- **Kontrakt:** wyjaśnienie różnic mechanizmu wyboru dopasowania oraz konstrukcji/dialektów silników.
- **Błąd:** poprawne warianty miały 0,83 i 0,67, lista słów kluczowych 0,67.
- **Zmiana i dowód:** reguła przyznaje punkty za związki między algorytmem, wyborem dopasowania i obsługą składni. Mistral: 0,83 → 1.

### 814. `ds-lru-kod` — sprawdzony

- **Kontrakt:** wygasanie na podstawie czasu zapisu, przywracanie aktualności pozycji po dostępie oraz poprawne usuwanie wpisów.
- **Błąd:** stary grader dawał 1 za nadpisanie wartości i czasu zapisu bez aktualizacji pozycji LRU.
- **Zmiana i dowód:** dodano w WSL nadpisanie przed przepełnieniem i sprawdzenie, że odczyt na granicy TTL nie odnawia wpisu. Wariant bez przesunięcia pozycji przy zapisie dostał 0. Mistral: 1 → 1.

## Sprawdzenia zbiorcze

- **Próby autora:** 357 zaliczonych, bez pominięć, na natywnym systemie plików WSL. Wzorce: 50/50 z wynikiem 1; własne polecenie: 50/50 z wynikiem 0. `localbench sandbox --json` potwierdził tryb `isolated`, plik-świadek hosta i 9/9 oczekiwanych wyników kontroli.
- **Regresje powiązane z partią:** przebieg WSL w 133 plikach (`-m "not toolchain"`) zakończył się wynikiem 827 zaliczonych (w tym 357 prób autora), 0 porażek, 15 pominiętych i 1 wyłączony przez filtr. Pominięcia w `test_1301_static_exact_prompt_and_refusal_are_not_answers` dotyczą poleceń, których nie uruchamia się jako skryptów.
- **Błąd poza partią:** `test_0685_no_task_scored_by_its_own_prompt` zgłasza, że polecenie `adv-u-dowod-1-rownasie-2` dostaje 1. Ten sam wynik odtworzono w bieżącym drzewie i na czystym `de8db4e` w WSL.
- **Ponowna ocena zapisanych odpowiedzi:** 27 wzrostów, 22 wyniki bez zmian, 1 spadek. Porównanie jest diagnostyczne.
- **TaskSpec v3:** wszystkie 50 specyfikacji i schematów kanału A zgodne z `runspec-19ca1b4fefc1.json`; `manifest/task-spec-v3.json` bez zmian. `v3_migracja.py --check`: zgodność 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Manifest zadań:** zmieniło się dokładnie 50 wpisów: 40 sygnatur `RUBRIC` i 11 sygnatur `CONTENT` (10 zestawów prób wykonawczych oraz uzupełniony wzorzec `rx-pulapka-cena`). Etykieta `ts-50c2cfe00ad0`; w `manifest/core-v1.json` zmieniła się tylko etykieta zestawu.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz` potwierdził zgodność 20/20 partii; testy selektora: 17 zaliczonych. `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.
- **Pierwszy pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL): 15 828 zaliczonych, 7 porażek, 128 pominiętych i 1 xfail. W osobnym przebiegu na tej samej kopii przeszły obie próby zapisu potęg z karty 797 i oba testy wykonawcze, którym w pełnym przebiegu zabrakło slotu workera (`test_0223`, `test_0326`). Pozostałe trzy porażki odtworzono przed korektą na bieżącym kodzie; na czystym `de8db4e` wszystkie 33 przypadki z tych pięciu plików przeszły.
- **Po korektach:** ponowny przebieg 357 prób autora i 33 istniejących przypadków regresyjnych dał 390 zaliczonych, bez pominięć. Wyniki ponownej oceny 50 odpowiedzi nie zmieniły się.
- **Drugi pełny pytest** (cztery procesy i cztery sloty izolowanego workera, WSL): 15 821 zaliczonych, 13 porażek, 128 pominiętych, 1 xfail i 4 błędy zbierania. Zaliczono wszystkie 357 prób autora oraz wszystkie siedem przypadków, które nie przeszły za pierwszym razem. Porażki i błędy drugiego przebiegu wiązały się z `bad marshal data` podczas importu `tools.uruchom_wsl`. Sam import odtworzył błąd z istniejącym cache `.pyc` i przeszedł z nowym `PYTHONPYCACHEPREFIX`. Trwa powtórka w świeżym cache.

Kontynuacja: [partia 815–831](rozszerzenie-core-v1-815-831.md).
