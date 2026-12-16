# Rozszerzenie `core-v1`: karty 388–437

Kontynuacja [kart 338–387](rozszerzenie-core-v1-338-387.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Następna partia: [karty 438–487](rozszerzenie-core-v1-438-487.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy z listy pilotażowej i 387 kluczy z poprzednich partii pozostało 565 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `cbd9db1`.

## Reguła doboru 3

Selektor (`--nastepna 10`) stosuje tę samą [regułę 3](rozszerzenie-core-v1-338-387.md#reguła-doboru-3): najpierw `DZIEDZINY_REGULY_2`, po ich wyczerpaniu `DZIEDZINY_REGULY_3`. Z każdej dostępnej dziedziny bierze po jednym kluczu w rotacji; w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-388-437.md", 10, 3)`.

## Pominięcia i zastępstwa

Użytkownik zatwierdził zgłoszone przez selektor zastępstwa:

- **Wykonanie: 0 z 10.** Nie zostały zadania `code` kwalifikujące się do izolowanych prób. C, C++, C# i TypeScript są nadal wyłączone ze względu na wymagane kompilatory. Dziesięć miejsc rozdzielono cyklicznie pomiędzy grupy z zapasem.
- **Liczby: 13.** Fizyka, wektory i probabilistyka są wyczerpane; rotują kryptografia (7) i ML (6).
- **Logika: 13.** Filozofia, adversarial, błędy i anomalie są wyczerpane; rotują algorytmy (7) i debug (6).
- **Język: 12.** Wiedza, LLM i wzorce są wyczerpane; rotują programowanie, Linux i Git (po 4).
- **Struktury: 12.** Logo, regex i dane są wyczerpane; rotują struktury danych, SOAP i REST (po 4).

Bliskie duplikaty porównano po poleceniach. Użytkownik zatwierdził dwa wyłączenia zapisane w `BLISKIE_DUPLIKATY`:

- `crypto-hash-sol` → `crypto-v-hash-do-hasel` (404): dlaczego zwykły szybki skrót nie nadaje się do przechowywania haseł. Na pozycję 428 przesunął się `crypto-h-losowosc-klucza`.
- `crypto-rsa-pulapka-phi` → `crypto-rsa-wykladniki` (412): obliczanie φ(n) i prywatnego wykładnika d w RSA. Na pozycję 436 wszedł `crypto-cezar`: stałe przekształcenie jednego słowa; wcześniejsze zadanie `crypto-cezar-kod` sprawdza ogólną implementację.

## Test autora

Dla każdej karty: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy (w tym odwołanie odpowiedzi) i próby punktów częściowych tam, gdzie polecenie ma niezależne kryteria. Przy niepodzielnej poprawności skala wynosi 0/1. Rubryki przyjmują wzorce starszych kart również wtedy, gdy podają poprawną treść w uproszczonym formacie, np. polecenia Git bez ogrodzenia. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 388 | Liczby | `crypto-euler-phi` | 2 | sprawdzony; poprawiono rubrykę |
| 389 | Logika | `alg-schody-kroki` | 2 | sprawdzony; poprawiono rubrykę |
| 390 | Język | `prog-v-wyscig-przy-tworzeniu-pliku` | 5 | sprawdzony; poprawiono rubrykę |
| 391 | Struktury | `ds-u-wybor-struktury-do-zadania` | 6 | sprawdzony; poprawiono rubrykę |
| 392 | Liczby | `ml-przeuczenie` | 2 | sprawdzony; poprawiono rubrykę |
| 393 | Logika | `debug-h-zero-jako-falsz` | 4 | sprawdzony; poprawiono rubrykę |
| 394 | Język | `linux-chmod` | 1 | sprawdzony; poprawiono rubrykę |
| 395 | Struktury | `soap-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 396 | Liczby | `crypto-u-hash-a-mac` | 6 | sprawdzony; poprawiono rubrykę |
| 397 | Logika | `alg-plecak-has_num` | 3 | sprawdzony; poprawiono rubrykę |
| 398 | Język | `git-tag` | 1 | sprawdzony; poprawiono rubrykę |
| 399 | Struktury | `rest-h-idempotencja-patch` | 4 | sprawdzony; poprawiono rubrykę |
| 400 | Liczby | `ml-h-rozklad-trening-test` | 4 | sprawdzony; poprawiono rubrykę |
| 401 | Logika | `debug-h-mutacja-listy` | 4 | sprawdzony; poprawiono rubrykę |
| 402 | Język | `edge-timezone` | 4 | sprawdzony; poprawiono rubrykę |
| 403 | Struktury | `ds-avl-rotacja` | 3 | sprawdzony; poprawiono rubrykę |
| 404 | Liczby | `crypto-v-hash-do-hasel` | 5 | sprawdzony; poprawiono rubrykę |
| 405 | Logika | `alg-v-hash-kolizje` | 5 | sprawdzony; poprawiono rubrykę |
| 406 | Język | `linux-cron` | 2 | sprawdzony; poprawiono rubrykę |
| 407 | Struktury | `soap-h-namespace-a-wersja` | 4 | sprawdzony; poprawiono rubrykę |
| 408 | Liczby | `ml-walidacja-krzyzowa` | 3 | sprawdzony; poprawiono rubrykę |
| 409 | Logika | `debug-v-referencja-wspoldzielona` | 5 | sprawdzony; poprawiono rubrykę |
| 410 | Język | `git-worktree` | 3 | sprawdzony; poprawiono rubrykę |
| 411 | Struktury | `rest-v-429-retry-after` | 5 | sprawdzony; poprawiono rubrykę |
| 412 | Liczby | `crypto-rsa-wykladniki` | 2 | sprawdzony; poprawiono rubrykę |
| 413 | Logika | `alg-u-union-find` | 6 | sprawdzony; poprawiono rubrykę |
| 414 | Język | `basic-zmienne` | 1 | sprawdzony; poprawiono rubrykę |
| 415 | Struktury | `ds-h-tablica-mieszajaca-kolizje` | 4 | sprawdzony; poprawiono rubrykę |
| 416 | Liczby | `ml-u-niezbalansowane-klasy` | 6 | sprawdzony; poprawiono rubrykę |
| 417 | Logika | `debug-u-dwa-objawy-jedna-przyczyna` | 6 | sprawdzony; poprawiono rubrykę |
| 418 | Język | `linux-edge-pusty-glob` | 4 | sprawdzony; poprawiono rubrykę |
| 419 | Struktury | `soap-v-bezpieczenstwo-podpis` | 5 | sprawdzony; poprawiono rubrykę |
| 420 | Liczby | `crypto-xor` | 2 | sprawdzony; poprawiono rubrykę |
| 421 | Logika | `alg-master-theorem` | 3 | sprawdzony; poprawiono rubrykę |
| 422 | Język | `basic-git-init` | 1 | sprawdzony; poprawiono rubrykę |
| 423 | Struktury | `rest-paginacja` | 2 | sprawdzony; poprawiono rubrykę |
| 424 | Liczby | `ml-precision-recall` | 3 | sprawdzony; poprawiono rubrykę |
| 425 | Logika | `debug-v-cache-przy-obciazeniu` | 5 | sprawdzony; poprawiono rubrykę |
| 426 | Język | `prog-debug-strategia` | 2 | sprawdzony; poprawiono rubrykę |
| 427 | Struktury | `ds-v-stos-a-rekurencja` | 5 | sprawdzony; poprawiono rubrykę |
| 428 | Liczby | `crypto-h-losowosc-klucza` | 4 | sprawdzony; poprawiono rubrykę |
| 429 | Logika | `alg-u-pamiec-a-czas` | 6 | sprawdzony; poprawiono rubrykę |
| 430 | Język | `linux-h-null-separator` | 4 | sprawdzony; poprawiono rubrykę |
| 431 | Struktury | `soap-u-korelacja-i-diagnostyka` | 6 | sprawdzony; poprawiono rubrykę |
| 432 | Liczby | `ml-u-dryf-a-progi` | 6 | sprawdzony; poprawiono rubrykę |
| 433 | Logika | `debug-h-blad-tylko-po-restarcie` | 4 | sprawdzony; poprawiono rubrykę |
| 434 | Język | `git-pulapka-force-push` | 4 | sprawdzony; poprawiono rubrykę |
| 435 | Struktury | `rest-u-idempotencja-put` | 6 | sprawdzony; poprawiono rubrykę |
| 436 | Liczby | `crypto-cezar` | 1 | sprawdzony; poprawiono rubrykę |
| 437 | Logika | `alg-greedy-kontrprzyklad` | 4 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_388_437.py`. Rubryki: `localbench/tasks/_internal/core_extension_388_437.py` oraz parser paginacji w `localbench/tasks/cloud/0371_rest-paginacja_E.py`. Wyniki w części „Błąd” zmierzono na graderach z `cbd9db1`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

### 388. `crypto-euler-phi` — sprawdzony

- **Kontrakt:** jeden wynik φ(36) = 12; 0/1.
- **Błąd:** rachunek kończący się na 12 dostał 0; „12 lub 18” i „Poprawka: 18” dostały 1.
- **Zmiana i dowód:** odczyt deklaracji i końca rachunku, z uwzględnieniem korekty. 7 prób; Qwen 1 → 1.

### 389. `alg-schody-kroki` — sprawdzony

- **Kontrakt:** 89 sposobów; 0/1.
- **Błąd:** „89 albo 55” i „55 (89 to błąd)” dostały po 1.
- **Zmiana i dowód:** liczba przy deklaracji wyniku; alternatywa lub błędna korekta nie przechodzi. 7 prób; Qwen 1 → 1.

### 390. `prog-v-wyscig-przy-tworzeniu-pliku` — sprawdzony

- **Kontrakt:** przeplot sprawdzenia z utworzeniem oraz atomowe utworzenie bez nadpisania; po ½.
- **Błąd:** lista haseł dostała 1, a odpowiedź z atomowym `os.open` 0,6.
- **Zmiana i dowód:** sprawdzenie opisu wyścigu i poprawnej operacji wyłącznego utworzenia. 8 prób; Qwen 1 → 1.

### 391. `ds-u-wybor-struktury-do-zadania` — sprawdzony

- **Kontrakt:** rozwiązania dla przynależności, priorytetów i kolejności otwarć oraz kryteria doboru; po ¼.
- **Błąd:** lista nazw bez przypisania dostała 1; poprawna propozycja ze słownikiem zachowującym kolejność dostała 0,6.
- **Zmiana i dowód:** przypisanie propozycji do potrzeb i ocena uzasadnienia. Jawnymi argumentami wywołania zachowano zgodność z kontrolą sygnatur `test_0865`. 7 prób; Qwen 0,8 → 1 (trzy dobrane struktury i kryteria).

### 392. `ml-przeuczenie` — sprawdzony

- **Kontrakt:** nadmierne dopasowanie, rozjazd metryk treningu i walidacji oraz sposób zapobiegania; po ⅓.
- **Błąd:** lista terminów bez odpowiedzi dostała 1; poprawny opis rozjazdu accuracy i regularyzacji dostał 0,67.
- **Zmiana i dowód:** osobne sprawdzenie definicji, kierunku metryk i profilaktyki. 7 prób; Qwen 1 → 1.

### 393. `debug-h-zero-jako-falsz` — sprawdzony

- **Kontrakt:** fałszywość zera w warunku i rozróżnienie poprawnego wyniku od błędu; po ½.
- **Błąd:** poprawny wariant z wyjątkiem dostał 0,25; same słowa kluczowe 1.
- **Zmiana i dowód:** punkt za objaśnienie i punkt za jawny sygnał błędu; test graniczny nie jest obowiązkowy. 7 prób; Qwen 0,5 → 1 (wyjaśnienie i konkretne warunki).

### 394. `linux-chmod` — sprawdzony

- **Kontrakt:** trzy role z uprawnieniami i reprezentacjami cyfr maski; po ⅓.
- **Błąd:** poprawny zapis „6 = 110 (rw-)” i analogiczne pola dla pozostałych ról dostały 0.
- **Zmiana i dowód:** łączenie praw i cyfr z rolą; zachowano ograniczenie oceny przy jawnej sprzeczności w pełnym zapisie maski. 7 prób; Qwen 0,25 → 1 (zgodne prawa wszystkich ról i oba zapisy).

### 395. `soap-podstawy` — sprawdzony

- **Kontrakt:** elementy koperty i typowy transport po ¼, różnica SOAP–REST ½.
- **Błąd:** ciąg „Envelope header body xml http rest” dostał 0,5, a pełna odpowiedź odwołana na końcu 1.
- **Zmiana i dowód:** rozpoznanie opisanej koperty, transportu i odrębnej charakterystyki REST. 7 prób; Qwen 1 → 1.

### 396. `crypto-u-hash-a-mac` — sprawdzony

- **Kontrakt:** wyjaśnienie właściwości słabej konstrukcji i wskazanie HMAC; po ½.
- **Błąd:** lista terminów dostała 1, a poprawny opis właściwości bez nazwy rodziny funkcji 0,5.
- **Zmiana i dowód:** ocena związku skrótu ze stanem konstrukcji i rozpoznanie zalecanego MAC. 7 prób; Qwen 0,75 → 0,5.

### 397. `alg-plecak-has_num` — sprawdzony

- **Kontrakt:** maksymalna wartość 9 i dokładnie drugi oraz trzeci przedmiot; po ½.
- **Błąd:** poprawna wartość przy złym zestawie, jak i poprawny zestaw przy złej wartości dostały po 0.
- **Zmiana i dowód:** rozdzielono wartość i wybór; wybór akceptuje indeksy i pary. 7 prób; Qwen 1 → 1.

### 398. `git-tag` — sprawdzony

- **Kontrakt:** tag adnotowany z podaną wiadomością, publikacja w `origin`, różnica względem lekkiego; po ⅓.
- **Błąd:** poprawny wariant z `refs/tags/` dostał ⅔; odwołana odpowiedź dostała 1.
- **Zmiana i dowód:** parser argumentów poleceń wiąże nazwę taga i dokładną wiadomość; różnica wymaga opisu obu form. 7 prób; Qwen 1 → 1.

### 399. `rest-h-idempotencja-patch` — sprawdzony

- **Kontrakt:** efekt ponowienia PUT, deduplikacja POST z kluczem i skutek utraty rejestru; po ⅓.
- **Błąd:** „Nadpisanie duplikat rejestr 409” dostało 1, poprawna odpowiedź bez narzuconego 409 dostała 0,75.
- **Zmiana i dowód:** ocena trzech skutków; 409 nie jest wymagany. 7 prób; Qwen 0,5 → 1 (opisuje także utratę klucza).

### 400. `ml-h-rozklad-trening-test` — sprawdzony

- **Kontrakt:** rozpoznanie przecieku przez dopasowanie standaryzacji z użyciem testu; 0/1.
- **Błąd:** wyjaśnienie zależności średniej i odchylenia od testu dostało 0,25; lista terminów 0,75.
- **Zmiana i dowód:** rubryka sprawdza źródło przecieku, a nie obowiązkowy opis procedury naprawczej. 7 prób; Qwen 0,5 → 1 (wskazuje skalowanie przed podziałem).

### 401. `debug-h-mutacja-listy` — sprawdzony

- **Kontrakt:** przesunięcie indeksów, dwa sposoby naprawy i wyjaśnienie zachowania interpretera; po ¼.
- **Błąd:** jeden opis mechanizmu dostał 0,5; lista pojęć dostała 1.
- **Zmiana i dowód:** dwa niezależne rozwiązania mają własne kryteria, oddzielone od mechanizmu. 7 prób; Qwen 1 → 1.

### 402. `edge-timezone` — sprawdzony

- **Kontrakt:** wiosenna luka w czasie lokalnym i bezpieczny zapis chwili; po ½.
- **Błąd:** poprawny wariant z czasem Unix dostał ⅔, a lista „gap, fold, UTC, aware, DST” 0,5.
- **Zmiana i dowód:** rozpoznanie luki i praktyki zapisu bez wymagania wzmianki o jesiennym fold. 7 prób; Qwen 1 → 1.

### 403. `ds-avl-rotacja` — sprawdzony

- **Kontrakt:** korzeń 20 i pojedyncza rotacja w prawo; po ½.
- **Błąd:** „Korzeniem jest 20; wykonano prawą rotację LL” i odpowiedzi z jednym poprawnym polem dostały 0.
- **Zmiana i dowód:** osobne pola, alternatywy nie zaliczają pola. W `tests/test_0563_jednostki_i_rotacja.py` błędna rotacja przy poprawnym korzeniu daje ½. 7 prób; Qwen 1 → 1.

### 404. `crypto-v-hash-do-hasel` — sprawdzony

- **Kontrakt:** cel skrótów plików oraz znaczenie kosztu zgadywania hasła; po ½.
- **Błąd:** zestaw słów „GPU, słownik, iteracje, integralność” dostał 1; poprawna odpowiedź z Argon2id 0,75.
- **Zmiana i dowód:** rozdzielono cele i powiązano koszt obliczeń z przechowywaniem haseł. 7 prób; Qwen 0,75 → 1 (uzasadnia różnicę i proponuje właściwe funkcje).

### 405. `alg-v-hash-kolizje` — sprawdzony

- **Kontrakt:** liniowy koszt grupujących się kolizji oraz dwie obrony; po ⅓.
- **Błąd:** lista terminów dostała 0,8; oba poprawne warianty także 0,8.
- **Zmiana i dowód:** rozpoznanie mechanizmu oraz osobna ocena losowania haszowania i ograniczenia kosztu kubełków. 7 prób; Qwen 1 → ⅔.

### 406. `linux-cron` — sprawdzony

- **Kontrakt:** harmonogram co pięć minut i dokładna ścieżka; 0/1.
- **Błąd:** właściwa częstotliwość z `job-old` dostała 1; jawna lista minut dostała 0.
- **Zmiana i dowód:** sprawdzane są pola harmonogramu i pełna ścieżka. 7 prób; Qwen 1 → 1.

### 407. `soap-h-namespace-a-wersja` — sprawdzony

- **Kontrakt:** niezgodność URI przestrzeni nazw między wersjami; 0/1.
- **Błąd:** poprawne wyjaśnienie QName dostało 0,5, a lista „Namespace, koperta, kontrakt, WSDL” 0,75.
- **Zmiana i dowód:** wymagany związek wersji i przestrzeni nazw, bez wymogu wymienienia WSDL. 7 prób; Qwen 0,75 → 1 (wskazuje URI obu wersji).

### 408. `ml-walidacja-krzyzowa` — sprawdzony

- **Kontrakt:** rotacja foldów oraz przyszłość jako źródło przecieku przy losowym podziale szeregu; po ½.
- **Błąd:** oba poprawne warianty dostały 0.
- **Zmiana i dowód:** osobno sprawdzono foldy i chronologię; w `tests/test_0559_explicit_disclaimer.py` użyto pełnego wyjaśnienia z zachowaną zaprzeczoną sprzecznością. 7 prób; Qwen 0 → 1 (wyjaśnia rotację i przeciek).

### 409. `debug-v-referencja-wspoldzielona` — sprawdzony

- **Kontrakt:** aliasowanie wierszy, poprawna konstrukcja, metoda wykrycia przed wykonaniem i uzasadnienie wariantu z `for`; po ¼.
- **Błąd:** lista słów dostała 1; drugi poprawny wariant 0,6.
- **Zmiana i dowód:** osobne sprawdzenie czterech punktów, w tym przeglądu statycznego i tworzenia osobnego wiersza. 7 prób; Qwen 0,8 → 1 (odpowiada na wszystkie podpunkty).

### 410. `git-worktree` — sprawdzony

- **Kontrakt:** polecenie dodające drzewo robocze i ograniczenie równoczesnej pracy na tej samej gałęzi; po ½.
- **Błąd:** oba poprawne warianty dostały ⅔; `git worktree list` z błędną regułą dostało ⅓.
- **Zmiana i dowód:** sprawdzane jest `add` i znaczenie ograniczenia. 7 prób; Qwen 1 → 1.

### 411. `rest-v-429-retry-after` — sprawdzony

- **Kontrakt:** oczekiwanie zgodnie z nagłówkiem, rozłożony w czasie fallback i ograniczenie prób; po ⅓.
- **Błąd:** lista haseł dostała 1; oba poprawne projekty ponawiania po 0,5.
- **Zmiana i dowód:** rozdzielono czas z nagłówka, backoff i budżet. 7 prób; Qwen 0,75 → 1 (określa wszystkie trzy mechanizmy).

### 412. `crypto-rsa-wykladniki` — sprawdzony

- **Kontrakt:** `n = 3233`, `φ(n) = 3120`, `d = 2753` w konwencji wzorca; po ⅓.
- **Błąd:** wariant z dwiema wartościami d dostał 1; poprawne liczby ze spacjami dostały 0.
- **Zmiana i dowód:** niezależny od kolejności odczyt etykiet i liczb, z odrzucaniem alternatyw w polu. 7 prób; Qwen 1 → 1.

### 413. `alg-u-union-find` — sprawdzony

- **Kontrakt:** zbiory rozłączne, kompresja ścieżek, łączenie według rangi lub rozmiaru oraz amortyzowana odwrotność funkcji Ackermanna; po ¼.
- **Błąd:** lista haseł dostała 1, podobnie poprawne optymalizacje z błędnym O(n).
- **Zmiana i dowód:** każdy element ma osobne kryterium; samo „prawie stały” nie zastępuje nazwanej funkcji. 7 prób; Qwen 1 → 1.

### 414. `basic-zmienne` — sprawdzony

- **Kontrakt:** `let`/`var` dopuszczają ponowne przypisanie, `const` go zabrania; 0/1.
- **Błąd:** odpowiedź przypisująca `const` zamrażanie obiektu dostała 1; trafna krótka odpowiedź dostała 0,5.
- **Zmiana i dowód:** śledzenie ponownego przypisania wiązania i jawnego błędu o mutowalności obiektu. 7 prób; Qwen 0,5 → 1 (poprawna odpowiedź w jednym zdaniu).

### 415. `ds-h-tablica-mieszajaca-kolizje` — sprawdzony

- **Kontrakt:** współczynnik obciążenia i przebudowa do większej tablicy; po ½.
- **Błąd:** lista haseł dostała 1; poprawna odpowiedź z obliczeniem 11 i przebudową dostała 0,5.
- **Zmiana i dowód:** rozpoznanie stosunku i kierunku przebudowy; regresja dawnego błędnego stanu po dodaniu 100 000 przechodzi. 7 prób; Qwen 0,75 → 0,5 (podano 10 zamiast 11).

### 416. `ml-u-niezbalansowane-klasy` — sprawdzony

- **Kontrakt:** 99% dla klasyfikatora większościowego, interpretacja porównania i właściwa miara; po ⅓.
- **Błąd:** lista terminów i 99% dostała 1 bez wyjaśnienia, do czego należy liczba.
- **Zmiana i dowód:** powiązanie liczby z bazą oraz rozdzielenie wniosku i alternatywnej miary. Zachowano ograniczenie do ½ za nieuprawniony wniosek o bezużyteczności modelu (`test_0491`, F0272): stary grader 0,5, pierwsza wersja ⅔, po poprawce 0,5. 8 prób; Qwen 1 → 1.

### 417. `debug-u-dwa-objawy-jedna-przyczyna` — sprawdzony

- **Kontrakt:** jedna zmiana, która usuwa wkład części danych i zwiększa koszt; po ½ za oba skutki tej hipotezy.
- **Błąd:** sama utrata indeksu dostała 0,25; poprawna hipoteza o kosztownym INNER JOIN 0,5.
- **Zmiana i dowód:** powiązanie mniejszego wejścia i kosztu z jedną zmianą. 7 prób; Qwen 0,75 → 1 (filtr zakresu i koszt planu).

### 418. `linux-edge-pusty-glob` — sprawdzony

- **Kontrakt:** zachowanie literalnego wzorca, włączenie `nullglob` i sprawdzenie `-e`; po ⅓.
- **Błąd:** oba poprawne warianty i odpowiedź Qwen dostały 0.
- **Zmiana i dowód:** rozpoznanie semantyki globu i osobne zaliczenie obu idiomów Basha. 7 prób; Qwen 0 → 1 (wyjaśnia glob i daje obie poprawki).

### 419. `soap-v-bezpieczenstwo-podpis` — sprawdzony

- **Kontrakt:** zakres podpisanej treści i weryfikacja tożsamości nadawcy; po ½.
- **Błąd:** lista terminów dostała 1; samo szyfrowanie kluczem odbiorcy 0,75.
- **Zmiana i dowód:** zakres musi wiązać się z podpisem, a klucz użyty do weryfikacji z nadawcą. Zamienione role kluczy nie zaliczają uwierzytelnienia (`test_0491`, F0276): stary grader 0,5, pierwsza wersja 1, po poprawce 0,5. 8 prób; Qwen 1 → 1.

### 420. `crypto-xor` — sprawdzony

- **Kontrakt:** bajt `0x61` i poprawny skutek ponownego użycia klucza jednorazowego; po ½.
- **Błąd:** odpowiedź z błędnym uzasadnieniem wielokrotnego użycia dostała 1; poprawnie wytłumaczony wynik dostał 0,5.
- **Zmiana i dowód:** deklaracja bajtu i sens uzasadnienia są oceniane niezależnie. 7 prób; Qwen 1 → 1.

### 421. `alg-master-theorem` — sprawdzony

- **Kontrakt:** ścisła klasa wzrostu n log n, w notacji O zgodnie z poleceniem lub równoważnej Θ; 0/1.
- **Błąd:** dobra odpowiedź w LaTeX dostała 0, a n log² n zapisane jako `n log n log n` dostało 1.
- **Zmiana i dowód:** sprawdzane jest całe wyrażenie i odrzucane są sprzeczne klasy. 7 prób; Qwen 1 → 1.

### 422. `basic-git-init` — sprawdzony

- **Kontrakt:** inicjalizacja, dodanie wszystkich plików i pierwszy commit `init`, w kolejności; po ⅓ za polecenia.
- **Błąd:** odwrócona kolejność dostała 1, poprawna postać z `git add --all` i `--message` 0,5.
- **Zmiana i dowód:** parser argumentów rozpoznaje równoważne polecenia i sprawdza kolejność. 7 prób; Qwen 1 → 1.

### 423. `rest-paginacja` — sprawdzony

- **Kontrakt:** metoda odporna na przesuwanie pozycji z uzasadnieniem oraz nazwany kontrakt wejścia i odpowiedzi; po ½.
- **Błąd:** oba poprawne projekty z innymi etykietami dostały 0,5; tekst polecający offset z nieuzasadnioną gwarancją też dostał 0,5.
- **Zmiana i dowód:** zachowano rozróżnienie parametrów i pól; rozpoznawane są deklaracje bez dwukropka oraz „w ciele”. 7 prób; Qwen 1 → 1.

### 424. `ml-precision-recall` — sprawdzony

- **Kontrakt:** dwie definicje i po jednym właściwie przypisanym przykładzie; po ¼. Przykłady nie kompensują zamiany definicji.
- **Błąd:** poprawny opis słowny obu miar i dwa właściwe przykłady dostały 0.
- **Zmiana i dowód:** weryfikacja ilorazów lub definicji słownych oraz przypisania przypadków. W `tests/test_0559_explicit_disclaimer.py` dopisano przypisanie przykładów i zachowano test negacji. 7 prób; Qwen 0 → 1 (poprawne wzory i rozróżnione zastosowania).

### 425. `debug-v-cache-przy-obciazeniu` — sprawdzony

- **Kontrakt:** współdzielony stan lub niewłaściwy klucz oraz próba rozróżniająca użytkowników; po ½.
- **Błąd:** lista słów dostała 1; wariant z nadpisywanym buforem i równoległą próbą 0,75.
- **Zmiana i dowód:** próba musi obejmować różne tożsamości albo parametry i wykonywanie współbieżne. 7 prób; Qwen 0,75 → 1 (wskazuje stan i test na wielu użytkownikach).

### 426. `prog-debug-strategia` — sprawdzony

- **Kontrakt:** cztery różne kroki diagnostyczne w użytecznej kolejności, osadzone w opisanym przypadku; 0/1.
- **Błąd:** poprawny czteroetapowy plan dostał 0,75, a same etykiety „Logi, Test, Diagnoza, Naprawa” 0,5.
- **Zmiana i dowód:** sprawdzenie liczby, konkretności i sekwencji od danych przez odtworzenie do weryfikacji. 7 prób; Qwen 1 → 1.

### 427. `ds-v-stos-a-rekurencja` — sprawdzony

- **Kontrakt:** ograniczenie stosu aktywnych wywołań i równoważna zmiana wykonania; po ½.
- **Błąd:** lista terminów dostała 1; poprawny opis przepełnienia i zamiany na pętlę dostał 0,25.
- **Zmiana i dowód:** sprawdzono mechanizm ramek oraz pętlę, jawny stos lub warunkowo optymalizację ogonową. 7 prób; Qwen 0,75 → 1 (ramki i iteracja z jawnym stosem).

### 428. `crypto-h-losowosc-klucza` — sprawdzony

- **Kontrakt:** źródło przewidywalności zwykłego generatora i właściwość bezpiecznego generatora; po ½.
- **Błąd:** wariant z odtworzeniem stanu i entropią dostał 0,5; błędna deklaracja identycznych gwarancji też 0,5.
- **Zmiana i dowód:** związanie deterministycznego wyniku z generatorem zwykłym, a nieprzewidywalności i entropii z CSPRNG. 7 prób; Qwen 1 → 1.

### 429. `alg-u-pamiec-a-czas` — sprawdzony

- **Kontrakt:** warunki wyboru wersji liniowej i odwrócenia wyboru przy małym n lub barierze pamięci; po ½.
- **Błąd:** oba poprawne uzasadnienia dostały 0,25, a lista haseł 0,75.
- **Zmiana i dowód:** powiązanie kosztu obliczeń z dostępną pamięcią i skalą. 7 prób; Qwen 0,5 → 1 (porównuje budżety i próg zmiany decyzji).

### 430. `linux-h-null-separator` — sprawdzony

- **Kontrakt:** przyczyna rozcięcia nazw i zgodny separator NUL po obu stronach potoku; po ½.
- **Błąd:** poprawny potok z `-print0` i `-0` dostał 0,5; lista nazw narzędzi dostała 0,75.
- **Zmiana i dowód:** odrębna ocena przyczyny i kompatybilnego producenta z konsumentem. 7 prób; Qwen 1 → 1.

### 431. `soap-u-korelacja-i-diagnostyka` — sprawdzony

- **Kontrakt:** propagacja identyfikatora oraz powiązana diagnostyka zdarzeń; po ½.
- **Błąd:** poprawny przykład z propagowanym identyfikatorem i spanami dostał 0,6; osobne niepropagowane numery dostały 0,4.
- **Zmiana i dowód:** punkt za wspólny identyfikator w łańcuchu, drugi za użyteczne logi lub ślad. 7 prób; Qwen 0,8 → 1 (propagacja i logowanie statusów w usługach).

### 432. `ml-u-dryf-a-progi` — sprawdzony

- **Kontrakt:** zmiana populacji lub zależności cech od wyniku oraz metoda śledzenia jakości lub rozkładu; po ½.
- **Błąd:** lista słów o dryfie, monitoringu i oknach dostała 1.
- **Zmiana i dowód:** wymagany opis zmiany i powiązanie monitoringu z próbką, okresem odniesienia lub metodą porównania. 7 prób; Qwen 1 → 1.

### 433. `debug-h-blad-tylko-po-restarcie` — sprawdzony

- **Kontrakt:** hipoteza dotycząca inicjalizacji lub stanu i sposób sprawdzenia na restarcie; po ½.
- **Błąd:** poprawna odpowiedź o cieple startowym i pustym cache dostała 0,5, a lista haseł 0,75.
- **Zmiana i dowód:** wymagany mechanizm błędu i konkretna diagnostyka zimnego startu. 7 prób; Qwen 0,75 → 1 (hipoteza o stanie i porównanie startów).

### 434. `git-pulapka-force-push` — sprawdzony

- **Kontrakt:** odzyskanie brakujących commitów i zabezpieczenie gałęzi głównej; po ½.
- **Błąd:** lista „reflog force-with-lease branch protection” dostała 1; pełna propozycja z gałęzią ratunkową i PR 0,33.
- **Zmiana i dowód:** rozpoznanie odnalezienia starego stanu i sposobu przywrócenia zmian oraz ochrony przed wymuszonym pushem. 7 prób; Qwen 0,67 → 0,5 (zwykły push starszego SHA na `main` może zostać odrzucony jako non-fast-forward).

### 435. `rest-u-idempotencja-put` — sprawdzony

- **Kontrakt:** powtórzenie nie tworzy drugiego zasobu, a serwer wiąże zapis ze stabilnym URI lub kluczem; po ½.
- **Błąd:** „PUT idempotencja identyfikator POST ponownie” dostało 1; poprawna odpowiedź z upsertem 0,5.
- **Zmiana i dowód:** oceniane są skutek ponowienia i serwerowa implementacja. 7 prób; Qwen 1 → 1.

### 436. `crypto-cezar` — sprawdzony

- **Kontrakt:** jeden szyfrogram `NRPSXWHU`; 0/1.
- **Błąd:** szyfrogram z dopisaną literą i odpowiedź z alternatywą dostały po 1.
- **Zmiana i dowód:** sprawdzenie całego szyfrogramu w polu odpowiedzi, bez przeszukiwania tekstu w poszukiwaniu podciągu. 7 prób; Qwen 1 → 1.

### 437. `alg-greedy-kontrprzyklad` — sprawdzony

- **Kontrakt:** zachłanny zużywa 3 monety, optimum 2; po ½.
- **Błąd:** poprawna odpowiedź z obliczeniami w nawiasach dostała 0, a wariant z alternatywą w polu zachłannym 1.
- **Zmiana i dowód:** niezależne pola rozpoznają objaśnienia, ale alternatywa w polu go nie zalicza. 7 prób; Qwen 1 → 1.

## Sprawdzenia zbiorcze

- Manifest zadań: 1786 zadań, `CONTENT e560daf3e0b079ac`, `RUBRIC f6aa8cd89b0c95a4`, zestaw `ts-9a8fc8a851bb`. Zmieniło się tylko pole `rubric` we wszystkich 50 kluczach partii.
- Migracja v3 (`--manifest`, `--check`): zgodna; `manifest/task-spec-v3.json` bez zmian. Każdy z 50 kontraktów porównano również z zapisanym przebiegiem.
- Audyt v3: 4 z 5 kontroli OK, 10 rozjazdów komentarzy `TASK-SPEC-V3`; raport jak na bazowym kodzie.
- Lista rdzenia (`--wpisz`, `--check`): 74 kandydatów i 0 przyjęć; zmieniła się etykieta rejestru.
- Selektor (`--sprawdz`): 12 partii zgodnych. Wspólny przebieg testów selektora i listy rdzenia: 53 zaliczone, w tym 13 testów selektora.
- WSL: 353 próby autora zaliczone. Istniejące pliki regresji wymieniające klucze partii lub wcześniejsze gradery: 906 zaliczonych, 16 pominiętych, 2 niepowodzenia w `tests/test_v3_warstwa.py` dotyczące liczników typów weryfikatora i kształtów odpowiedzi. Oba niepowodzenia odtworzono na `cbd9db1`.
- Zaliczono m.in. 12 regresji paginacji (2025–2036), 7 prób `chmod` i po 3 próby dla DST i rotacji AVL. Nowe próby każdej karty są policzone osobno przy jej wpisie.
- Odtworzenie Qwen: 19 ocen wzrosło, 4 spadły, 27 zostało bez zmian. Każdy wzrost zweryfikowano na treści odpowiedzi. Wyniki obejmują ograniczenia reguł tekstowych w rozpoznawaniu parafraz.
- Pełny przebieg `-m "not toolchain" -n 4 --dist loadscope` (WSL, 36 min): 12 208 zaliczonych, 249 pominiętych, 1 xfail, 26 niepowodzeń.
- Powtórzenie tych 26 na czystym `cbd9db1`: 22 niepowodzenia bazowe. Spośród czterech pozostałych trzy były regresjami tej partii (`test_0491`: F0272 i F0276 oraz `test_0865`); czwarta, `test_1421`, zgłosiła brak wolnego slotu workera i przeszła przy powtórzeniu na obu kopiach.
- Po naprawie trzech regresji przebieg prób autora, testów F0272–F0286 i kontroli sygnatur dał 376 zaliczonych. W końcowym powtórzeniu 26 niepowodzeń cztery testy przeszły, a pozostałe 22 to dokładnie te same niepowodzenia co na bazie. Nie odtworzono żadnej nowej regresji.
