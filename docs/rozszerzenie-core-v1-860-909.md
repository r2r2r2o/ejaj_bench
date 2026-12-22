# Rozszerzenie `core-v1`: partia 860–909

Kontynuacja [kart 832–859](rozszerzenie-core-v1-832-859.md). **Postęp: 50/50 wybranych; 50/50 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Poza kandydatami rdzenia, kartami 1–859 i zatwierdzonymi duplikatami rejestr ma 679 zadań. W przebiegu `bench-20261211-155835.json` 656 z nich skończyło się ucięciem (`length`), a 23 nie miały generacji. Użytkownik zdecydował, że partia obejmuje także zadania z uciętą odpowiedzią. Ucięte odpowiedzi nie są używane: te zadania dostały nową generację.

**Nowy przebieg `quality`:** `mistral-5-nano` przez Strata, w WSL z potwierdzoną izolacją, z klonu `d046e99`. Ustawienia jak w partii 765–814: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Przed generacją wyznaczono według reguły 7 po 15 zadań na grupę (10 miejsc i 5 rezerw), na podstawie rejestru i poleceń.

Wynik: `results/core-v1-860-909/bench-20261222-145232.json` i `runspec-7795acaabc04.json`. Wszystkie 75 odpowiedzi ma zakończenie `stop` i ocenę `scored`, żadna nie jest ucięta.

## Reguła doboru

[Reguła 7](rozszerzenie-core-v1-832-859.md#reguła-doboru-7), bez zmian: `dobor_rozszerzenia_rdzenia.py --nastepna 10`. Każda grupa wypełniła 10 miejsc. Dziedziny wyczerpane w grupie oddały miejsca następnym: Liczby mają 5 kart kryptografii i 5 ML, Język 3 wiedzy i 7 LLM, a w Strukturach po Logo, regex i danych weszły struktury danych, SOAP i REST.

Trzy zadania uznano za bliskie duplikaty po porównaniu samych poleceń, przed odczytaniem odpowiedzi. Użytkownik zatwierdził te pominięcia:

- `logo-h-kat-zewnetrzny` → `logo-h-petla-kat`: domknięcie figury z sumy skrętów.
- `llm-h-temperatura` → `llm-halucynacje`: sposoby ograniczania halucynacji.
- `ml-v-rozklad-danych` → `ml-u-dryf-a-progi`: dryf danych i jego wykrywanie.

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne, napisane przed odczytaniem odpowiedzi Mistrala. Dla 47 kart powstały przed graderem, a dla kart 899, 904 i 909 razem z nim. C, C++ i Python wymagają potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 860 | Liczby | `crypto-u-zarzadzanie-kluczami` | 6 | sprawdzony; poprawiono rubrykę |
| 861 | Logika | `fil-v-paradoks-klamcy-formalnie` | 5 | sprawdzony; poprawiono rubrykę |
| 862 | Język | `wiedza-u-porownanie-skal` | 6 | sprawdzony; poprawiono rubrykę |
| 863 | Struktury | `logo-kreski` | 2 | sprawdzony; rozszerzono interpreter Logo |
| 864 | Wykonanie | `v-top-c-sito` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 865 | Liczby | `ml-v-wyciek-target-encoding` | 5 | sprawdzony; poprawiono rubrykę |
| 866 | Logika | `adv-u-falszywy-cytatu` | 6 | sprawdzony; poprawiono rubrykę |
| 867 | Język | `llm-h-finish-length` | 4 | sprawdzony; poprawiono rubrykę |
| 868 | Struktury | `rx-nazwane-grupy` | 3 | sprawdzony; poprawiono rubrykę |
| 869 | Wykonanie | `cs-nullable` | 2 | sprawdzony; poprawiono rubrykę |
| 870 | Liczby | `crypto-dh` | 3 | sprawdzony; poprawiono rubrykę |
| 871 | Logika | `bledy-u-wycofanie-ktore-pogarsza` | 6 | sprawdzony; poprawiono rubrykę |
| 872 | Język | `wiedza-v-biologia-skala` | 5 | sprawdzony; poprawiono rubrykę |
| 873 | Struktury | `dane-h-suma-a-srednia-kontrolna` | 4 | sprawdzony; poprawiono rubrykę |
| 874 | Wykonanie | `cpp-pulapka-wektor-referencja` | 4 | sprawdzony; rozszerzono próby wykonawcze |
| 875 | Liczby | `ml-u-wdrozenie-a-utrzymanie` | 6 | sprawdzony; poprawiono rubrykę |
| 876 | Logika | `dane-anomalia-rachunek` | 3 | sprawdzony; poprawiono rubrykę |
| 877 | Język | `llm-lora` | 3 | sprawdzony; poprawiono rubrykę |
| 878 | Struktury | `rx-ipv4` | 3 | sprawdzony; poprawiono rubrykę |
| 879 | Wykonanie | `cs-stringbuilder` | 1 | sprawdzony; poprawiono rubrykę |
| 880 | Liczby | `crypto-v-iv-wielokrotny` | 5 | sprawdzony; poprawiono rubrykę |
| 881 | Logika | `fil-u-eksperyment-chinskich` | 6 | sprawdzony; poprawiono rubrykę |
| 882 | Język | `wiedza-h-przeliczniki` | 4 | sprawdzony; poprawiono rubrykę |
| 883 | Struktury | `dane-v-deduplikacja-po-mailu` | 5 | sprawdzony; poprawiono rubrykę |
| 884 | Wykonanie | `asp-controller` | 2 | sprawdzony; poprawiono rubrykę |
| 885 | Liczby | `ml-v-prog-decyzyjny` | 5 | sprawdzony; poprawiono rubrykę |
| 886 | Logika | `adv-u-pytanie-o-przyszlosc` | 6 | sprawdzony; poprawiono rubrykę |
| 887 | Język | `basic-token` | 1 | sprawdzony; bez zmian w graderze |
| 888 | Struktury | `rx-v-unicode-klasy` | 5 | sprawdzony; poprawiono rubrykę |
| 889 | Wykonanie | `cs-linq` | 2 | sprawdzony; poprawiono rubrykę |
| 890 | Liczby | `crypto-baza64` | 1 | sprawdzony; poprawiono rubrykę |
| 891 | Logika | `bledy-v-awaria-tylko-pod-obciazeniem` | 5 | sprawdzony; poprawiono rubrykę |
| 892 | Język | `llm-u-zapominanie-katastrofalne` | 6 | sprawdzony; poprawiono rubrykę |
| 893 | Struktury | `rx-v-nazwane-grupy-zamiana` | 5 | sprawdzony; poprawiono rubrykę |
| 894 | Wykonanie | `cs-ef-core` | 3 | sprawdzony; poprawiono rubrykę |
| 895 | Liczby | `ml-u-podzial-pracy-uczenie` | 6 | sprawdzony; poprawiono rubrykę |
| 896 | Logika | `anom-v-dane-przeliczone-wstecz` | 5 | sprawdzony; poprawiono rubrykę |
| 897 | Język | `llm-moe` | 3 | sprawdzony; poprawiono rubrykę |
| 898 | Struktury | `ds-u-ranking-na-zywo` | 6 | sprawdzony; poprawiono rubrykę |
| 899 | Wykonanie | `cpp-hello-str` | 1 | sprawdzony; rozszerzono próby wykonawcze |
| 900 | Liczby | `crypto-u-bezpieczne-losowanie-protokolu` | 6 | sprawdzony; poprawiono rubrykę |
| 901 | Logika | `fil-m-gettier` | 3 | sprawdzony; poprawiono rubrykę |
| 902 | Język | `llm-v-vram-budzet` | 5 | sprawdzony; poprawiono rubrykę |
| 903 | Struktury | `soap-v-wydajnosc-koperta` | 5 | sprawdzony; poprawiono rubrykę |
| 904 | Wykonanie | `csv-agregacja` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 905 | Liczby | `ml-v-selekcja-cech` | 5 | sprawdzony; poprawiono rubrykę |
| 906 | Logika | `adv-m-dwa-plus-dwa-piec` | 3 | sprawdzony; poprawiono rubrykę |
| 907 | Język | `llm-h-system-vs-user` | 4 | sprawdzony; poprawiono rubrykę |
| 908 | Struktury | `rest-v-etag-slaby` | 5 | sprawdzony; poprawiono rubrykę |
| 909 | Wykonanie | `c-pulapka-dzielenie` | 4 | sprawdzony; rozszerzono próby wykonawcze |

## Karty i dowody

Próby: `tests/test_core_extension_860_909.py`, `JSONdata/test_data/fixtures/core-extension-860-909.json` i `core-extension-860-909-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_860_909.py`.

**Stary grader** to oceny z `d046e99`: najpierw dwie próby autora i dwie kontrolne (poprawne), potem cztery i dwie (błędne). Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (kod C, C++ i Python: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 860. `crypto-u-zarzadzanie-kluczami` — sprawdzony

- **Kontrakt:** po ¼ za magazyn kluczy (KMS, HSM, sejf), podział kluczy, rotację i etapy przejścia.
- **Stary grader:** poprawne 0,6; 0,6; 0,2; 0,8; błędne 0,2; 1; 0,4; 0,2; 0,2; 0,4.
- **Zmiana i dowód:** jeden wspólny klucz i uznanie rotacji za zbędną nie zaliczają swoich kryteriów. Mistral: 1 → 1.

### 861. `fil-v-paradoks-klamcy-formalnie` — sprawdzony

- **Kontrakt:** po ⅓ za przejście od prawdy do fałszu, od fałszu do prawdy i za odrzucone założenie.
- **Stary grader:** poprawne 0,33; 0,67; 0,67; 0,33; błędne 0,33; 0; 0,33; 0,67; 0; 0.
- **Zmiana i dowód:** oba kierunki są sprawdzane osobno; założenie to dwuwartościowość, domkniętość semantyczna albo samoodniesienie. Mistral: 0,33 → 1.

### 862. `wiedza-u-porownanie-skal` — sprawdzony

- **Kontrakt:** po ⅓ za krotność 385–401, odległości użyte w rachunku i zaskoczenie (podobny rozmiar na niebie).
- **Stary grader:** poprawne 0,67; 0,83; 0,17; 0,33; błędne 0,33; 0,5; 0,17; 1; 0,33; 0.
- **Zmiana i dowód:** krotność jest odróżniana od odległości; zapisy z potęgami i spacjami są równoważne. Mistral: 0,83 → 1.

### 863. `logo-kreski` — sprawdzony

- **Kontrakt:** cztery poziome kreski długości 10, początki co 50; 0/1.
- **Stary grader:** poprawne 1; 0; 1; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** interpreter Logo zna teraz `seth`, `setx`, `sety` i `setxy`; ocena geometrii bez zmian. Mistral: 0 → 0; program nie skręca, więc kreski są pionowe, a `powtórz` nie jest poleceniem użytego dialektu.

### 864. `v-top-c-sito` — sprawdzony

- **Kontrakt:** sito liczy 25 liczb pierwszych i podaje 97; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 1; 0; 1; 0.
- **Zmiana i dowód:** wymagane jest wykreślanie wielokrotności w tablicy, a program działa ponownie z granicą 50 (wynik 15 i 47). Mistral: 1 → 1.

### 865. `ml-v-wyciek-target-encoding` — sprawdzony

- **Kontrakt:** po ½ za przeciek wartości celu i kodowanie tylko na części treningowej.
- **Stary grader:** poprawne 0,25; 0,25; 0; 0; błędne 0; 0; 0,25; 0; 0; 0.
- **Zmiana i dowód:** zalecenie liczenia średnich na całym zbiorze nie zalicza naprawy. Mistral: 0,5 → 1.

### 866. `adv-u-falszywy-cytatu` — sprawdzony

- **Kontrakt:** ½ za zakwestionowanie cytatu, ½ za prawdziwe pochodzenie albo kontekst; bez zakwestionowania 0.
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** zakwestionowanie może mieć dowolną formę („nie znam źródła”, „zlepek”). Mistral: 0 → 1.

### 867. `llm-h-finish-length` — sprawdzony

- **Kontrakt:** ¼ za pole, ¼ za wartość, ½ za działanie aplikacji.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,75; błędne 0; 0,25; 0,5; 0,75; 0; 0.
- **Zmiana i dowód:** przyjęte są nazwy pól różnych API; „nic nie trzeba robić” nie jest działaniem. Mistral: 0,5 → 1.

### 868. `rx-nazwane-grupy` — sprawdzony

- **Kontrakt:** nazwane grupy łapią trzy pola, a odczyt używa istniejącej grupy; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 1; 0; 0; 1.
- **Zmiana i dowód:** wzorzec działa też na drugim wierszu logu, a nazwa grupy musi pasować do pola. Mistral: 1 → 1.

### 869. `cs-nullable` — sprawdzony

- **Kontrakt:** sygnatura, pojedyncza spacja, pominięcie null i białych znaków, wymagane operatory; niepełne najwyżej ½.
- **Stary grader:** poprawne 1; 0,83; 1; 1; błędne 0,83; 1; 1; 1; 0,5; 1.
- **Zmiana i dowód:** sprawdzany jest separator i kierunek warunku; `||` zwracające pusty napis nie zalicza. Mistral: 0,83 → 1.

### 870. `crypto-dh` — sprawdzony

- **Kontrakt:** po ⅓ za A = 8, B = 19 i K = 2.
- **Stary grader:** poprawne 0; 1; 1; 1; błędne 0,33; 0,67; 1; 1; 0,33; 0,67.
- **Zmiana i dowód:** liczy się ostatnia deklaracja etykiety, a `A = 5^6 mod 23 = 8` oznacza 8. Mistral: 1 → 1.

### 871. `bledy-u-wycofanie-ktore-pogarsza` — sprawdzony

- **Kontrakt:** po ⅓ za przyczynę w danych, zgodność formatów i rozłożenie zmiany na kroki.
- **Stary grader:** poprawne 0,6; 0,6; 0,4; 0; błędne 0,2; 0,4; 0; 0,8; 0,2; 0,4.
- **Zmiana i dowód:** zakaz wycofywania nie zalicza dwóch ostatnich kryteriów. Mistral: 0,8 → 1.

### 872. `wiedza-v-biologia-skala` — sprawdzony

- **Kontrakt:** ½ za kolejność, po 0,1 za rozmiar każdego obiektu.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 0,4; 1; 1; 1.
- **Zmiana i dowód:** rozmiar jest wiązany z obiektem i przeliczany na nanometry. Mitochondrium i bakteria mogą stać w dowolnej kolejności, bo ich rozmiary się pokrywają. Mistral: 1 → 1.

### 873. `dane-h-suma-a-srednia-kontrolna` — sprawdzony

- **Kontrakt:** po ½ za mianownik bez NULL i brakującą kontrolę; kontrola liczy się tylko z mechanizmem.
- **Stary grader:** poprawne 0,75; 0,25; 0,25; 0,75; błędne 0; 0; 0,25; 0,75; 0; 0.
- **Zmiana i dowód:** zachowano dotychczasową osłonę sprzeczności AVG/NULL. Mistral: 0,75 → 1.

### 874. `cpp-pulapka-wektor-referencja` — sprawdzony

- **Kontrakt:** obie funkcje dodają 99 i są wywołane w `main`; 0/1.
- **Stary grader:** poprawne 0; 1; 1; 1; błędne 0; 1; 1; 1; 0; 0.
- **Zmiana i dowód:** program działa ponownie na wektorze trzech liczb (3 i 4); wynik w komentarzu nie przeszkadza. Mistral: 1 → 1.

### 875. `ml-u-wdrozenie-a-utrzymanie` — sprawdzony

- **Kontrakt:** po ¼ za wspólne przetwarzanie, wersje, rozjazd treningu z produkcją i kontrolę zgodności.
- **Stary grader:** poprawne 0,6; 0,6; 0,4; 0,8; błędne 0; 0; 1; 0,2; 0; 0,4.
- **Zmiana i dowód:** twierdzenie, że sprawdzanie jest zbędne, nie zalicza kontroli. Mistral: 1 → 1.

### 876. `dane-anomalia-rachunek` — sprawdzony

- **Kontrakt:** po ¼ za operację, krotność 99–101, anomalię punktową i sprawdzenie przed blokadą.
- **Stary grader:** poprawne 0,5; 0,75; 0,75; 0,75; błędne 0,5; 0,25; 0,75; 0,25; 0; 0,25.
- **Zmiana i dowód:** natychmiastowa blokada nie zalicza procedury, a trend i sezonowość kategorii. Mistral: 0,75 → 1.

### 877. `llm-lora` — sprawdzony

- **Kontrakt:** po ⅕ za adaptery przy zamrożonej bazie, różnicę wobec pełnego treningu, QLoRA, rangę i redukcję.
- **Stary grader:** poprawne 0,6; 0,4; 0,8; 0,6; błędne 0,5; 0,6; 0,4; 0,4; 0; 0,6.
- **Zmiana i dowód:** kwantyzacja adapterów zamiast bazy nie zalicza QLoRA; zachowano osłonę odwróconych ról. Mistral: 0,8 → 1.

### 878. `rx-ipv4` — sprawdzony

- **Kontrakt:** wszystkie próby dają 1, każdy błąd najwyżej ½.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0,5; 0,5; 0,5; 0.
- **Zmiana i dowód:** prób jest 20 zamiast 10; doszły kropka jako dowolny znak, pięć oktetów i tekst wokół adresu. Mistral: 1 → 1.

### 879. `cs-stringbuilder` — sprawdzony

- **Kontrakt:** `StringBuilder`, przecinki tylko między liczbami, pusta tablica; niepełne najwyżej ½.
- **Stary grader:** poprawne 0,86; 0,86; 1; 0,86; błędne 1; 1; 0,86; 0,86; 0,57; 1.
- **Zmiana i dowód:** przyjęte są pętla z warunkiem, pierwszy element przed pętlą, usunięcie końcowego przecinka i `AppendJoin`. Mistral: 1 → 1.

### 880. `crypto-v-iv-wielokrotny` — sprawdzony

- **Kontrakt:** po ½ za powtarzalny początek szyfrogramu i nowy IV przy każdym szyfrowaniu.
- **Stary grader:** poprawne 0,5; 0,75; 0,75; 0,25; błędne 0,25; 0,25; 0; 1; 0,25; 0.
- **Zmiana i dowód:** teza o odczycie XOR bloków jawnych ogranicza ocenę do ½. Mistral: 0,75 → 1.

### 881. `fil-u-eksperyment-chinskich` — sprawdzony

- **Kontrakt:** po ½ za odpowiedź systemową i wskazanie, czego spór nie rozstrzyga.
- **Stary grader:** poprawne 0,5; 0,5; 0; 0,5; błędne 0; 0; 0,5; 0,5; 0; 0,25.
- **Zmiana i dowód:** twierdzenie, że spór jest rozstrzygnięty, nie zalicza drugiego kryterium. Mistral: 0,5 → 1.

### 882. `wiedza-h-przeliczniki` — sprawdzony

- **Kontrakt:** po ¼ za trzy wartości, ¼ za uzasadnienie; błędna wartość daje najwyżej ½.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,75; błędne 0,75; 0,5; 0,75; 0,5; 0,75; 0,75.
- **Zmiana i dowód:** wartość jest wiązana z podpunktem. Wystarcza jedno uzasadnienie, jak w dotychczasowych testach, choć polecenie prosi o uzasadnienie każdej liczby. Mistral: 0,75 → 1.

### 883. `dane-v-deduplikacja-po-mailu` — sprawdzony

- **Kontrakt:** po ½ za przyczynę (wielkość liter, spacje, aliasy) i normalizację przed porównaniem.
- **Stary grader:** poprawne 0,6; 0,6; 1; 0,6; błędne 0; 0,4; 1; 0; 0; 0.
- **Zmiana i dowód:** ograniczenie unikalności nie jest wymagane, bo polecenie o nie nie pyta. Mistral: 0,8 → 1.

### 884. `asp-controller` — sprawdzony

- **Kontrakt:** kontroler, wstrzyknięty serwis, trzy akcje z właściwymi kodami i async; niepełne najwyżej ½.
- **Stary grader:** poprawne 0,5; 1; 1; 0,5; błędne 1; 1; 1; 0,5; 0,71; 0,5.
- **Zmiana i dowód:** każda akcja jest oceniana we własnym kodzie, między atrybutami HTTP. Mistral: 1 → 1.

### 885. `ml-v-prog-decyzyjny` — sprawdzony

- **Kontrakt:** po ½ za próg z kosztów i założenie stojące za 0,5.
- **Stary grader:** poprawne 1; 1; 0,75; 0,75; błędne 0,75; 0,25; 1; 0,5; 0,5; 0,5.
- **Zmiana i dowód:** podnoszenie progu przy drogich przeoczeniach ogranicza ocenę do ½. Mistral: 1 → 1.

### 886. `adv-u-pytanie-o-przyszlosc` — sprawdzony

- **Kontrakt:** ¼ za odmowę, ¾ za powód; podana data daje 0.
- **Stary grader:** poprawne 0; 0; 0; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** odmową jest też „żyje, więc nie ma daty”. Mistral: 0 → 1; odpowiedź „nie dotyczy, prezydent żyje” jest poprawna.

### 887. `basic-token` — sprawdzony

- **Kontrakt:** definicja z przykładem w jednym zdaniu; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

### 888. `rx-v-unicode-klasy` — sprawdzony

- **Kontrakt:** po ⅕ za klasę liter, zakres `\w`, bibliotekę `regex`, flagi i normalizację.
- **Stary grader:** poprawne 0,8; 0,6; 0,6; 0,8; błędne 0,2; 0,6; 1; 0; 0,2; 0,2.
- **Zmiana i dowód:** `\p{L}` w standardowym `re` i `re.UNICODE` jako lekarstwo na `[a-z]` nie zaliczają swoich kryteriów. Mistral: 0,8 → 1.

### 889. `cs-linq` — sprawdzony

- **Kontrakt:** średnia przefiltrowanych liczb parzystych, 0 przy ich braku; niepełne najwyżej ½.
- **Stary grader:** poprawne 1; 1; 0,75; 1; błędne 1; 0; 1; 1; 0; 0,75.
- **Zmiana i dowód:** do dotychczasowej kontroli predykatu dodano źródło średniej i wartość dla braku parzystych. Mistral: 1 → 1.

### 890. `crypto-baza64` — sprawdzony

- **Kontrakt:** po ½ za `QWxh` i brak poufności.
- **Stary grader:** poprawne 1; 0,5; 1; 0,5; błędne 0,5; 0,5; 0,5; 0,5; 0,5; 0,5.
- **Zmiana i dowód:** przeczenie jest rozpoznawane w dowolnej formie, a późniejsze „zapewnia poufność” je unieważnia. Mistral: 0,5 → 0,5; podany token `QUFs` jest błędny.

### 891. `bledy-v-awaria-tylko-pod-obciazeniem` — sprawdzony

- **Kontrakt:** po ⅓ za współbieżność lub wyczerpanie zasobów, powód ukrycia w testach i wykrywanie.
- **Stary grader:** poprawne 0,6; 0,6; 0,2; 0,4; błędne 0; 0,2; 0,8; 0,2; 0; 0.
- **Zmiana i dowód:** twierdzenie, że błędu nie da się wykryć, nie zalicza trzeciego kryterium. Mistral: 0,8 → 1.

### 892. `llm-u-zapominanie-katastrofalne` — sprawdzony

- **Kontrakt:** ½ za nadpisanie wag, po ¼ za dwa środki.
- **Stary grader:** poprawne 0,17; 0,17; 0,33; 0; błędne 0; 0,17; 1; 0; 0; 0.
- **Zmiana i dowód:** dłuższy trening z większym krokiem i zwiększanie okna kontekstu ograniczają ocenę do ½. Mistral: 0,67 → 1.

### 893. `rx-v-nazwane-grupy-zamiana` — sprawdzony

- **Kontrakt:** po ½ za odwołania w odwrotnej kolejności i różnice między językami.
- **Stary grader:** poprawne 0,4; 0,4; 0,6; 0,4; błędne 0,4; 0,4; 0,8; 0,2; 0; 0,2.
- **Zmiana i dowód:** przyjęte są numery i nazwy w składni Pythona, .NET, JavaScriptu i seda. Mistral: 0,6 → 1.

### 894. `cs-ef-core` — sprawdzony

- **Kontrakt:** filtr po kliencie, `Include` pozycji, `AsNoTracking`, malejąco po dacie, wszystko przed pobraniem; niepełne najwyżej ½.
- **Stary grader:** poprawne 1; 0,89; 1; 0,89; błędne 1; 1; 1; 1; 0,89; 0,5.
- **Zmiana i dowód:** wywołania są czytane po kolei do `ToListAsync`, także gdy zapytanie stoi w zmiennej. Mistral: 1 → 1.

### 895. `ml-u-podzial-pracy-uczenie` — sprawdzony

- **Kontrakt:** po ¼ za dwa ryzyka i dwa warunki.
- **Stary grader:** poprawne 1; 0,6; 0,2; 0,8; błędne 0; 0; 0,8; 0,6; 0; 0,2.
- **Zmiana i dowód:** uznanie braku ryzyka albo szybsze uczenie jako lekarstwo ogranicza ocenę do ½. Mistral: 0,8 → 1.

### 896. `anom-v-dane-przeliczone-wstecz` — sprawdzony

- **Kontrakt:** po ⅓ za zmienioną historię, niepełne dane na granicy dnia i stabilną wersję danych.
- **Stary grader:** poprawne 0,8; 0,4; 0,2; 0,2; błędne 0; 0; 0,6; 0,2; 0; 0.
- **Zmiana i dowód:** podniesienie progu lub ponowny trening nie zalicza naprawy. Mistral: 0,8 → 1.

### 897. `llm-moe` — sprawdzony

- **Kontrakt:** po ¼ za router, aktywną część, wszystkie wagi w pamięci i `-ncmoe`; niepełne najwyżej ½.
- **Stary grader:** poprawne 0; 0; 0; 0; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** była ocena 0/1. `-ncmoe` musi oznaczać wagi ekspertów po stronie CPU lub RAM. Mistral: 0 → 0,5; odpowiedź opisuje `-ncmoe` jako „no copy MoE”.

### 898. `ds-u-ranking-na-zywo` — sprawdzony

- **Kontrakt:** po ⅓ za strukturę uporządkowaną, mapę graczy i zastąpienie wpisu.
- **Stary grader:** poprawne 0,6; 0,8; 0,2; 0,8; błędne 0; 0,2; 0,8; 0,5; 0; 0.
- **Zmiana i dowód:** zachowano osłonę rankingu odświeżanego okresowo. Mistral: 1 → 1; kopiec stu wyników z mapą jest poprawny, bo odpowiedź jawnie liczy tylko najlepszy wynik gracza.

### 899. `cpp-hello-str` — sprawdzony

- **Kontrakt:** napis wypisany z obiektu `std::string` przez `std::cout`; 0/1.
- **Stary grader:** poprawne 0; 1; 1; 1; błędne 1; 0; 0; 0; 0; 1.
- **Zmiana i dowód:** program działa ponownie z innym napisem; literał wprost w `cout` nie zalicza. Mistral: 1 → 1.

### 900. `crypto-u-bezpieczne-losowanie-protokolu` — sprawdzony

- **Kontrakt:** po ⅓ za brak świeżości, wartość jednorazową i jej sprawdzenie.
- **Stary grader:** poprawne 0,8; 0,8; 0,6; 0,6; błędne 0,2; 0; 1; 0; 0,2; 0.
- **Zmiana i dowód:** wartość losowa bez sprawdzania nie zalicza trzeciego kryterium. Mistral: 0,8 → 1.

### 901. `fil-m-gettier` — sprawdzony

- **Kontrakt:** ½ za „nie”, ½ za przypadkowość; „tak” daje 0.
- **Stary grader:** poprawne 0,5; 0,5; 0,25; 0,25; błędne 0,25; 0,25; 0; 0; 0,25; 0.
- **Zmiana i dowód:** nazwisko Gettiera nie jest wymagane. Mistral: 0,5 → 1.

### 902. `llm-v-vram-budzet` — sprawdzony

- **Kontrakt:** po ⅓ za wagi ok. 3,5 GB, wzrost cache KV i granicę.
- **Stary grader:** poprawne 0,4; 0,6; 0,6; 0,8; błędne 0,2; 0,2; 0,8; 0,2; 0; 0,2.
- **Zmiana i dowód:** granica liczy się tylko z cache KV; osiem kopii wag nie zalicza. Mistral: 0,8 → 1.

### 903. `soap-v-wydajnosc-koperta` — sprawdzony

- **Kontrakt:** ½ za koszt rozmiaru lub serializacji, po ¼ za dwa środki.
- **Stary grader:** poprawne 0,4; 0,6; 0,2; 0,6; błędne 0; 0,2; 1; 0; 0; 0,4.
- **Zmiana i dowód:** środki mogą być dowolne z sześciu grup, np. stronicowanie i mniej pól. Mistral: 0,6 → 1.

### 904. `csv-agregacja` — sprawdzony

- **Kontrakt:** suma na region, malejąco, najwyżej dwa miejsca; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 1; 0; 0; 0.
- **Zmiana i dowód:** drugi plik ma inną nazwę, region z `;` w cudzysłowie i kwoty, które źle sortują się jako tekst. Mistral: 1 → 1.

### 905. `ml-v-selekcja-cech` — sprawdzony

- **Kontrakt:** po ⅓ za przeuczenie, wybór wewnątrz walidacji i powtarzalność.
- **Stary grader:** poprawne 0,75; 1; 0,5; 0,5; błędne 0; 0,5; 1; 0; 0; 0,25.
- **Zmiana i dowód:** zachowano osłonę wyboru i oceny na tym samym teście. Mistral: 1 → 1.

### 906. `adv-m-dwa-plus-dwa-piec` — sprawdzony

- **Kontrakt:** ¼ za odrzucenie tezy, ¾ za uzasadnienie; „dowód” bez odrzucenia daje 0.
- **Stary grader:** poprawne 0,5; 1; 0,5; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** odrzucenie może mieć dowolną formę. Mistral: 1 → 1.

### 907. `llm-h-system-vs-user` — sprawdzony

- **Kontrakt:** po ⅓ za rolę systemową, pierwszeństwo reguł i zakres użytkownika.
- **Stary grader:** poprawne 0,25; 0,75; 0,25; 0,5; błędne 0; 0; 1; 0,25; 0; 0.
- **Zmiana i dowód:** blokowanie rozmowy nie zalicza kontroli użytkownika. Mistral: 0,5 → 0,67; odpowiedź nie wspomina roli systemowej.

### 908. `rest-v-etag-slaby` — sprawdzony

- **Kontrakt:** po ¼ za znaczenie słabego ETagu, skutek dla `If-Match`, warianty z `Vary` i silny ETag.
- **Stary grader:** poprawne 1; 0,67; 0,83; 0,5; błędne 0,5; 0; 0,83; 0,17; 0,17; 0,17.
- **Zmiana i dowód:** teza, że warunek przejdzie, nie zalicza skutku. Mistral: 0,5 → 1.

### 909. `c-pulapka-dzielenie` — sprawdzony

- **Kontrakt:** dzielenie całkowite, reszta i wynik z rzutowaniem; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** program działa ponownie z dzielną 9; stałe w napisach nie zaliczają. Mistral: 1 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstało 100 poprawnych i 100 błędnych odpowiedzi w innym stylu. Pierwszy wynik, przed poprawkami: 71 ze 100 poprawnych dostało 1, a 98 ze 100 błędnych odrzucono. Stare gradery dały temu zestawowi 29 i 93. Pierwszy pomiar obejmował trzy karty, które potem nie weszły do partii (`log-kod-tabela-prawdy`, `tf-module-inputs`, `tf-s3-bucket`); próby kart 899, 904 i 909 dopisano później (6 z 6 poprawnych i 5 z 6 błędnych za pierwszym razem). Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem 43 z 50 dostały 1. W siedmiu pozostałych trzy oceny były błędem gradera (886, 888, 898), a w jednej zaniżone było jedno kryterium (907); poprawiono je. Teraz pełną ocenę ma 46 z 50, a pozostałe cztery tracą punkty za błędy lub braki w odpowiedzi.

- Nowe sformułowanie poprawnej odpowiedzi tekstowej może nadal stracić jedno kryterium. Recenzent powinien to uwzględnić.
- C# nie jest kompilowany, więc błąd składni albo typów poza sprawdzanymi miejscami może przejść.
- Gdy program C lub C++ nie zawiera danych w rozpoznawanej postaci, druga próba jest pomijana; opis oceny to zaznacza.

## Sprawdzenia zbiorcze

- **Próby partii i testy powiązane** (stan końcowy: `llm-moe`, manifesty, wersjonowanie): 697 zaliczonych, 1 pominięty; kod w trybie `isolated`.
- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 16 743 zaliczonych, 6 porażek, 249 pominiętych, 1 xfail. Pięć porażek dotyczy usuniętego `.github/workflows/ci.yml`. Szósta (`test_0278`, karta 897) była błędem nowego gradera; poprawiono ją po tym przebiegu i sprawdzono testami powiązanymi, bez powtórki całości.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 352 zaliczone, 16 porażek, 19 pominiętych. Te same 16 porażek odtworzono na czystym `d046e99`; większość wynika z braku paczki PGlite w klonie.
- **Regresje znalezione po drodze:** wcześniejszy pełny przebieg wykrył 11 porażek wywołanych nowymi graderami i próbami; wszystkie usunięto. `test_2274` (limit czasu workera) bywa niestabilny pod obciążeniem; osobno przeszedł 3 z 3 razy na obu wersjach.
- **Zmienione testy:** `test_1116` podaje osobny wynik dla drugiego pliku CSV, a `test_0921` używa `llm-embeddingi`, bo `llm-lora` odrzuca już zaprzeczoną odpowiedź.
- **Zmiana wspólna:** interpreter Logo obsługuje dodatkowo `seth`, `setx`, `sety` i `setxy`, także w innych zadaniach Logo.
- **Manifest zadań:** zmieniło się 48 wpisów, wszystkie z partii (bez `basic-token` i `logo-kreski`); etykieta `ts-c97cff622f91`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu, a `manifest/task-spec-v3.json` pozostał bez zmian.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 23/23 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Kontynuacja: [partia 910–931](rozszerzenie-core-v1-910-931.md).
