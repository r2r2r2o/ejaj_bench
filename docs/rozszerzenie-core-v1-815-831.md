# Rozszerzenie `core-v1`: partia 815–831

Kontynuacja [kart 765–814](rozszerzenie-core-v1-765-814.md). **Postęp: 17/17 wybranych; 17/17 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Źródło: `results/core-v1-765-814/bench-20261221-011116.json` i `runspec-19ca1b4fefc1.json`. `tools/dobor_rozszerzenia_rdzenia.py --nastepna 10` zwrócił 17 kart zamiast 50: Liczby 3, Logika 4, Język 5, Struktury 2, Wykonanie 3. Użytkownik zdecydował o partii z tych 17 kart.

Przejrzano wszystkie zapisy w `results`. Jedyny pełny przebieg, `bench-20261211-155835.json` (1763 zadania), jest źródłem partii do 764. Wśród jego 708 niewykorzystanych zapisów 680 ma zakończenie `length`, a 28 to zadania wymagające kompilatorów spoza izolacji albo bez grupy w regule 6.

Większa partia wymaga nowego przebiegu. W rejestrze zostaje 731 zadań poza kandydatami rdzenia, kartami i zatwierdzonymi duplikatami (stan przed tą partią), w tym 8 rodzaju `code`.

## Reguła doboru

[Reguła 6](rozszerzenie-core-v1-638-687.md#reguła-doboru-6). Wyczerpane dziedziny oddały miejsca następnym: w Liczbach wybrano kryptografię i ML, w Logice filozofię, błędy i anomalie, w Języku wiedzę i LLM, w Strukturach regex i dane.

Podobne wcześniejsze karty, zostawione decyzją użytkownika o wszystkich 17: `fil-m-godel` (816), `alg-onp` (819), `llm-temperatura` (831).

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 815 | Liczby | `crypto-pulapka-sol-sila` | 4 | sprawdzony; poprawiono rubrykę |
| 816 | Logika | `fil-u-godel-znaczenie` | 6 | sprawdzony; poprawiono rubrykę |
| 817 | Język | `wiedza-v-daty` | 5 | sprawdzony; poprawiono rubrykę |
| 818 | Struktury | `rx-v-granice-slow` | 5 | sprawdzony; poprawiono rubrykę |
| 819 | Wykonanie | `alg-onp-kod` | 2 | sprawdzony; rozszerzono próby wykonawcze |
| 820 | Liczby | `ml-u-wyjasnienie-decyzji` | 6 | sprawdzony; poprawiono rubrykę |
| 821 | Logika | `blad-kotwica-wyplaty` | 3 | sprawdzony; poprawiono rubrykę |
| 822 | Język | `llm-u-kwantyzacja` | 6 | sprawdzony; poprawiono rubrykę |
| 823 | Struktury | `dane-v-przyrostowe-ladowanie-i-duplikaty` | 5 | sprawdzony; poprawiono rubrykę |
| 824 | Wykonanie | `json-merge-patch` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 825 | Liczby | `ml-h-powtorzenia-zbioru` | 4 | sprawdzony; poprawiono rubrykę |
| 826 | Logika | `anom-v-odchylenie-jednej-metryki` | 5 | sprawdzony; poprawiono rubrykę |
| 827 | Język | `wiedza-v-wielkie-liczby` | 5 | sprawdzony; poprawiono rubrykę |
| 828 | Wykonanie | `dane-pandas-czyszczenie` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 829 | Logika | `bledy-u-usuniecie-cache-pogarsza` | 6 | sprawdzony; poprawiono rubrykę |
| 830 | Język | `llm-mit-apache` | 3 | sprawdzony; poprawiono rubrykę |
| 831 | Język | `llm-v-temperatura-a-powodzenie` | 5 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_815_831.py` i `JSONdata/test_data/fixtures/core-extension-815-831.json`. Rubryki tekstowe: `localbench/tasks/_internal/core_extension_815_831.py`. Stare oceny zmierzono na graderach z `2983aad`. **Mistral** oznacza ocenę zapisaną w `bench-20261221-011116.json` → ponowną ocenę tej samej odpowiedzi w kanale B.

TaskSpec i schemat kanału A wszystkich 17 kart są zgodne z `runspec-19ca1b4fefc1.json`.

### 819. `alg-onp-kod` — sprawdzony

- **Kontrakt:** `rpn(expr)` oblicza wyrażenie z czterema operatorami, w tym dokładne dzielenie; 0/1.
- **Błąd:** po 1 dostawały zaokrąglanie wyniku do dwóch miejsc, zaokrąglanie do jednego miejsca i gubienie znaku przy dzieleniu z resztą.
- **Zmiana i dowód:** dodano ułamki 1/3 i 1/8, ujemną dzielną oraz dłuższe wyrażenia; asercji jest 14 zamiast 9. Przeszło 7 prób karty. Mistral: 1 → 1.

### 824. `json-merge-patch` — sprawdzony

- **Kontrakt:** scalanie według RFC 7386: `None` usuwa pole na każdym poziomie, listy i skalary zastępują wartość; 0/1. Mutacja wejścia jest dozwolona, bo polecenie jej nie zabrania.
- **Błąd:** po 1 dostawały wstawianie zagnieżdżonego obiektu bez usunięcia `None`, traktowanie `0`, `''`, `False` i `[]` jak `None` oraz usuwanie `None` z list.
- **Zmiana i dowód:** dodano te przypadki oraz łatę i cel niebędące obiektem; asercji jest 13 zamiast 5. Przeszło 7 prób karty. Mistral: 1 → 1.

### 828. `dane-pandas-czyszczenie` — sprawdzony

- **Kontrakt:** usunięcie wierszy bez poprawnego wieku, `wiek` jako int, `'brak'` tylko w kolumnie `miasto`; 0/1.
- **Błąd:** po 1 dostawały usuwanie napisu `,0` (`30,00` daje wtedy 300), wpisywanie `'brak'` także w `imie` oraz usuwanie powtórzonych wierszy.
- **Zmiana i dowód:** druga ramka danych rozdziela te przypadki. Przeszło 7 prób karty. Mistral: 1 → 1.

### 827. `wiedza-v-wielkie-liczby` — sprawdzony

- **Kontrakt:** po ⅓ za 12 zer w skali długiej, 9 zer w krótkiej i źródło pomyłek.
- **Błąd:** późniejsza poprawka na 18 i 12 zer oraz twierdzenie, że billion to polski bilion, dostawały 1. 12 zer w obu skalach dawało 0,8, a poprawna odpowiedź z pogrubionymi etykietami 0,2.
- **Zmiana i dowód:** liczba jest wiązana ze skalą i liczy się ostatnia deklaracja; wyjaśnienie może wskazywać miliard, wspólną nazwę albo mylenie skal. Przeszło 12 prób karty. Mistral: 0,8 → 1; odpowiedź podaje 12 i 9 oraz mylenie skal przy tłumaczeniu.

### 821. `blad-kotwica-wyplaty` — sprawdzony

- **Kontrakt:** trzeci pracownik zarabia 3900 zł; 0/1. Brak drugiej drogi obliczeń nie obniża oceny.
- **Błąd:** 1 dostawały: 3450 zł z odrzuceniem 3900, późniejsza zmiana na 4000 zł, „nie 3900 zł, tylko 4350 zł”, zamiana pensji pierwszego i trzeciego oraz odmowa z wzmianką o 3900.
- **Zmiana i dowód:** kwota jest wiązana z trzecim pracownikiem i liczy się ostatnia deklaracja; gdy osoby nie nazwano, ocenia `number_is` w osłonie `single_answer`. Przeszło 13 prób karty. Mistral: 1 → 1.

### 815. `crypto-pulapka-sol-sila` — sprawdzony

- **Kontrakt:** po ½ za odpowiedź „nie” i za wyjaśnienie, że słabe hasło nadal da się odgadnąć. „Tak” daje 0.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0; 0,5, a czterem błędnym 0; 0; 0; 0.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0 → 1.

### 816. `fil-u-godel-znaczenie` — sprawdzony

- **Kontrakt:** po ⅓ za warunki twierdzenia (spójna teoria z arytmetyką), niezupełność oraz odrzucenie wniosku o niepewności lub względności.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,5; 0,75, a czterem błędnym 0,5; 0,25; 0,75; 0,75.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,5 → 1.

### 817. `wiedza-v-daty` — sprawdzony

- **Kontrakt:** po ⅕ za cztery daty i za przypisanie dat rewolucji do kalendarzy. Dla Kolumba wystarcza wypłynięcie albo lądowanie.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,17; 1, a czterem błędnym 1; 1; 1; 0,83.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 1 → 1.

### 818. `rx-v-granice-slow` — sprawdzony

- **Kontrakt:** po ⅓ za mechanizm podciągu, granicę `\b` i jej ograniczenie albo inne podejście.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,6; 0,8, a czterem błędnym 0; 0,2; 0,8; 0.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,2 → 1.

### 820. `ml-u-wyjasnienie-decyzji` — sprawdzony

- **Kontrakt:** po ½ za sposób uzyskania wyjaśnienia i granicę jego wiarygodności.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,6; 0,6, a czterem błędnym 0,4; 0; 0,6; 0.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,6 → 1.

### 822. `llm-u-kwantyzacja` — sprawdzony

- **Kontrakt:** po ¼ za bity na wagę, przyczynę psucia przez Q2, rozmiar i kompromis. Rozmiar 3,2–4,5 GB obejmuje narzut.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,5; 0,5, a czterem błędnym 0,5; 0,33; 0,67; 0,5.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 1 → 1.

### 823. `dane-v-przyrostowe-ladowanie-i-duplikaty` — sprawdzony

- **Kontrakt:** po ⅓ za źródło powtórzeń, wyjaśnienie niezmienionych sum i zapis przez MERGE/UPSERT lub deduplikację.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 1; 0,8, a czterem błędnym 0,6; 0,2; 0,8; 0,4.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 1 → 1.

### 825. `ml-h-powtorzenia-zbioru` — sprawdzony

- **Kontrakt:** po ½ za przeciek między częściami i za usunięcie kopii albo podział grupami.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,75; 1, a czterem błędnym 0; 0,75; 0,75; 0,25.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 1 → 1.

### 826. `anom-v-odchylenie-jednej-metryki` — sprawdzony

- **Kontrakt:** po ⅓ za liczby bezwzględne, zmianę sposobu pomiaru i zakres problemu. Zgoda na natychmiastowe podniesienie progu daje 0.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,4; 0,6, a czterem błędnym 0; 0,2; 0,8; 0,4.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,4 → 1.

### 829. `bledy-u-usuniecie-cache-pogarsza` — sprawdzony

- **Kontrakt:** po ⅓ za osłonę bazy, inną skalę testów i sposób sprawdzenia.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,4; 1, a czterem błędnym 0,4; 0,4; 0,8; 0,2.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,8 → 1.

### 830. `llm-mit-apache` — sprawdzony

- **Kontrakt:** po ⅓ za dwie różnice i ograniczenie Llamy. Zachowano dotychczasową osłonę błędnych progów użytkowników.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 1; 1, a czterem błędnym 0,33; 0,33; 0,67; 0,5.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 1 → 1.

### 831. `llm-v-temperatura-a-powodzenie` — sprawdzony

- **Kontrakt:** po ⅓ za skalowanie rozkładu, przyczynę różnic przy zerze i to, co wymusza format lub ogranicza losowanie.
- **Błąd:** stary grader dał dwóm poprawnym wariantom 0,5; 0,75, a czterem błędnym 0; 0; 0,75; 0,25.
- **Zmiana i dowód:** kryteria są oceniane osobno według pojęć w zdaniu; lista haseł nie dostaje punktów. Przeszło 22 próby karty. Mistral: 0,75 → 1.

## Ograniczenie rubryk tekstowych

Dwanaście rubryk (815–818, 820, 822, 823, 825, 826, 829–831) sprawdzano na kolejnych zestawach odpowiedzi napisanych po rubryce. Pierwsza wersja, oparta na frazach, dała pełną ocenę 3/12, 8/12, 6/12 i 1/24 poprawnych odpowiedzi, więc rubryki przepisano na współwystępowanie pojęć.

| Zestaw po przepisaniu | Poprawne z oceną 1 | Błędne odrzucone |
|---|---:|---:|
| piąty | 13/24 | 22/24 |
| szósty | 13/24 | 12/12 |

W szóstym zestawie średnia ocena poprawnych odpowiedzi wyniosła 0,84; każda niepełna traciła jedno kryterium. Zmierzone braki poprawiono i dołączono do testów, więc nie są już niezależną kontrolą. Nowe sformułowanie poprawnej odpowiedzi może nadal stracić jedno kryterium. Recenzent powinien to uwzględnić przy decyzji o przyjęciu.

## Sprawdzenia zbiorcze

- **Próby partii:** 310 zaliczonych, bez pominięć; zadania wykonawcze w trybie `isolated`.
- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, kopia w `/dev/shm`): 16 019 zaliczonych, 5 porażek, 249 pominiętych, 1 xfail.
- **Porażki spoza partii:** wszystkie pięć zgłasza brak `.github/workflows/ci.yml`, usuniętego w `2983aad`. Te same pięć porażek odtworzono na czystym `2983aad`. Dotyczą plików `test_0948`, `test_0953`, `test_0970` (dwa testy) i `test_p2_sandbox_status_w_kazdym_raporcie`.
- **Manifest zadań:** zmieniło się dokładnie 17 wpisów; etykieta `ts-c86b9dbf3992`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu, a `manifest/task-spec-v3.json` pozostał bez zmian.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 21/21 partii zgodnych; `rdzen_lista.py`: 74 kandydatów, 0 przyjętych.

Kontynuacja: [partia 832–859](rozszerzenie-core-v1-832-859.md).
