# Rozszerzenie `core-v1`: partia 910–931

Kontynuacja [kart 860–909](rozszerzenie-core-v1-860-909.md). **Postęp: 22/22 wybranych; 22/22 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Partia bierze zapasowe odpowiedzi z przebiegu użytego w kartach 860–909: `mistral-5-nano` przez Strata, `results/core-v1-860-909/bench-20261222-145232.json` i `runspec-7795acaabc04.json`. Z 75 odpowiedzi 50 weszło do poprzedniej partii, a 3 pominięto jako bliskie duplikaty. Zostały 22 i wszystkie są w tej partii. Nowego przebiegu nie było, bo model na Stracie jest teraz niedostępny.

Ta pula jest wyczerpana. Następna partia wymaga nowego przebiegu `quality`.

## Reguła doboru

[Reguła 7](rozszerzenie-core-v1-832-859.md#reguła-doboru-7), bez zmian: `dobor_rozszerzenia_rdzenia.py --nastepna 10` na powyższym przebiegu. Żadna grupa nie wypełniła 10 miejsc: Liczby mają 4 karty, Logika 5, Język 4, Struktury 4, Wykonanie 5. Liczby to sama kryptografia, a Język sam LLM, bo pozostałe dziedziny tych grup są w puli wyczerpane.

Polecenia porównano z wcześniejszymi kartami przed odczytaniem odpowiedzi. Nie pominięto żadnego zadania, bo użytkownik wskazał całe 22. Najbliższe pary do oceny recenzenta:

- 925 i 860: podział kluczy według celu wobec przechowywania i rotacji kluczy.
- 930 i 254: konkretny szereg z datą początku wobec ogólnej różnicy między skokiem poziomu a pojedynczymi szczytami.

## Próby autora

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne. Powstały przed graderem i przed odczytaniem odpowiedzi Mistrala. Python wymaga potwierdzonego trybu `isolated` w WSL.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 910 | Liczby | `crypto-v-wymiana-klucza` | 5 | sprawdzony; poprawiono rubrykę |
| 911 | Logika | `fil-v-kwant-istnienie` | 5 | sprawdzony; bez zmian w graderze |
| 912 | Język | `llm-u-rag-ewaluacja` | 6 | sprawdzony; poprawiono rubrykę |
| 913 | Struktury | `ds-v-lokalnosc-pamieci` | 5 | sprawdzony; poprawiono rubrykę |
| 914 | Wykonanie | `crypto-vigenere-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 915 | Liczby | `crypto-v-tryb-operacji` | 5 | sprawdzony; poprawiono rubrykę |
| 916 | Logika | `adv-v-trzech-rodzicow` | 5 | sprawdzony; poprawiono rubrykę |
| 917 | Język | `llm-v-tool-calling` | 5 | sprawdzony; poprawiono rubrykę |
| 918 | Struktury | `soap-v-styl-kodowania` | 5 | sprawdzony; poprawiono rubrykę |
| 919 | Wykonanie | `log-kod-tabela-prawdy` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 920 | Liczby | `crypto-v-podpis-a-hash` | 5 | sprawdzony; poprawiono rubrykę |
| 921 | Logika | `bledy-v-komenda-na-zlym-obiekcie` | 5 | sprawdzony; poprawiono rubrykę |
| 922 | Język | `llm-ewaluacja` | 3 | sprawdzony; poprawiono rubrykę |
| 923 | Struktury | `rest-h-wersjonowanie` | 4 | sprawdzony; poprawiono rubrykę |
| 924 | Wykonanie | `tf-module-inputs` | 2 | sprawdzony; poprawiono rubrykę |
| 925 | Liczby | `crypto-u-para-kluczy-aplikacji` | 6 | sprawdzony; poprawiono rubrykę |
| 926 | Logika | `anom-u-anomalia-z-agregacji` | 6 | sprawdzony; poprawiono rubrykę |
| 927 | Język | `llm-top-k-nucleus` | 3 | sprawdzony; poprawiono rubrykę |
| 928 | Struktury | `ds-u-wspolbieznosc-struktur` | 6 | sprawdzony; poprawiono rubrykę |
| 929 | Wykonanie | `tf-s3-bucket` | 2 | sprawdzony; poprawiono rubrykę |
| 930 | Logika | `anomalie-skok-poziomu` | 5 | sprawdzony; poprawiono rubrykę |
| 931 | Wykonanie | `clean-bledy` | 2 | sprawdzony; bez zmian w graderze |

## Karty i dowody

Próby: `tests/test_core_extension_910_931.py`, `JSONdata/test_data/fixtures/core-extension-910-931.json` i `core-extension-910-931-kontrola.json`. Gradery: `localbench/tasks/_internal/core_extension_910_931.py`.

**Stary grader** to oceny z `24a72f8`: najpierw dwie próby autora i dwie kontrolne (poprawne), potem cztery i dwie (błędne). Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (Python: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 910. `crypto-v-wymiana-klucza` — sprawdzony

- **Kontrakt:** po ½ za aktywnego pośrednika lub brak potwierdzenia tożsamości i za uwierzytelnienie wymiany.
- **Stary grader:** poprawne 0,5; 1; 0,5; 1; błędne 0,25; 0,75; 0,25; 0,25; 0,5; 0,25.
- **Zmiana i dowód:** trudność logarytmu dyskretnego nie jest wymagana, bo polecenie o nią nie pyta. Mistral: 0,5 → 1.

### 911. `fil-v-kwant-istnienie` — sprawdzony

- **Kontrakt:** po ½ za formułę A i B z właściwą wartością.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0,5; 0,5; 0.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

### 912. `llm-u-rag-ewaluacja` — sprawdzony

- **Kontrakt:** po ⅓ za osobny pomiar retrievera, osobny pomiar generatora i błąd interpretacji.
- **Stary grader:** poprawne 0,33; 0,83; 0,17; 0,33; błędne 0; 0,67; 0,33; 0; 0; 0.
- **Zmiana i dowód:** przyjęty jest dowolny trafny błąd interpretacji, nie tylko „pozorna poprawa”. Uznanie pomiaru generatora za zbędny nie zalicza go. Mistral: 0,83 → 1.

### 913. `ds-v-lokalnosc-pamieci` — sprawdzony

- **Kontrakt:** po ½ za dostęp do pamięci jako przyczynę i warunek, w którym wygrywa druga opcja.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 0,5; błędne 0; 1; 0,5; 0; 0; 0.
- **Zmiana i dowód:** polecenie nie mówi, który wybór jest „mniej oczywisty”, więc liczy się także warunek zależny od ilości danych. Teza „zawsze lepsza” nie zalicza. Mistral: 0,5 → 1.

### 914. `crypto-vigenere-kod` — sprawdzony

- **Kontrakt:** szyfr z kluczem przesuwanym tylko na literach A–Z, zachowana wielkość liter; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** trzy nowe próby: zawijanie za Z, klucz dłuższy od tekstu, cyfry i nowa linia. Wyniki wpisane na sztywno nie przechodzą. Mistral: 1 → 1.

### 915. `crypto-v-tryb-operacji` — sprawdzony

- **Kontrakt:** po ½ za brak integralności i szyfrowanie uwierzytelnione (AEAD albo MAC).
- **Stary grader:** poprawne 1; 1; 0,75; 0,5; błędne 0; 1; 0,75; 0,25; 0,25; 0,25.
- **Zmiana i dowód:** samo CBC i skrót bez klucza nie zaliczają naprawy. Mistral: 1 → 1.

### 916. `adv-v-trzech-rodzicow` — sprawdzony

- **Kontrakt:** ¼ za odrzucenie założenia, ¾ za powód (suma 150% albo dwoje rodziców); przyjęcie założenia daje 0.
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0; 0; 0; 0,5; 0; 0.
- **Zmiana i dowód:** odrzucenie może mieć dowolną formę; wzmianka o dawstwie mitochondriów nie przeszkadza. Mistral: 1 → 1.

### 917. `llm-v-tool-calling` — sprawdzony

- **Kontrakt:** ¼ za diagnozę wyboru narzędzia, po ¼ za trzy różne środki.
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** była ocena 0/1. Środki mogą pochodzić z dziesięciu grup. Zrzucenie winy na opisy ogranicza ocenę do ½, bo polecenie mówi, że są poprawne. Mistral: 1 → 1.

### 918. `soap-v-styl-kodowania` — sprawdzony

- **Kontrakt:** po ½ za to, co decyduje o interpretacji, i wspólny kontrakt lub ustawienie.
- **Stary grader:** poprawne 1; 0,75; 0,5; 0,5; błędne 0; 0,75; 0,5; 0,25; 0; 0.
- **Zmiana i dowód:** polecenie nie wymienia SOAP, więc obok stylu i przestrzeni nazw liczy się też kontrakt, schemat i format serializacji. Wyłączenie walidacji nie zalicza zgodności. Mistral: 0,75 → 1; odpowiedź mówi o Protobuf i JSON Schema.

### 919. `log-kod-tabela-prawdy` — sprawdzony

- **Kontrakt:** cztery wiersze `(bool, bool, bool)` dla dowolnego wyrażenia ONP; 0/1.
- **Stary grader:** poprawne 1; 0; 1; 0; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** polecenie nie ustala, czy ONP jest listą, czy napisem ze spacjami, więc przyjęte są obie postaci. Doszły cztery wyrażenia, w tym zagnieżdżone. Mistral: 0 → 1; program jest poprawny, ale przyjmuje napis.

### 920. `crypto-v-podpis-a-hash` — sprawdzony

- **Kontrakt:** ½ za poprawne elementy (skrót i klucz prywatny), po ¼ za dwa braki.
- **Stary grader:** poprawne 0,5; 0,75; 0,25; 0,25; błędne 0; 0,75; 0; 0; 0; 0.
- **Zmiana i dowód:** braki to schemat z dopełnieniem, odporny skrót, powiązanie klucza z osobą, kontekst, ochrona klucza lub weryfikacja. Mistral: 0,25 → 1.

### 921. `bledy-v-komenda-na-zlym-obiekcie` — sprawdzony

- **Kontrakt:** po ⅓ za zły cel lub usunięty objaw, brak sprawdzenia skutku i bezpieczne wykonanie.
- **Stary grader:** poprawne 0,8; 0,8; 0,8; 0,8; błędne 0; 1; 0,2; 0,2; 0,2; 0.
- **Zmiana i dowód:** podgląd może być zapytaniem SELECT albo próbą na sucho; ponowne uruchomienie bez warunku nie zalicza. Mistral: 0,8 → 1.

### 922. `llm-ewaluacja` — sprawdzony

- **Kontrakt:** po ¼ za trzy zjawiska i ¼ za przeciwdziałanie.
- **Stary grader:** poprawne 0,5; 0,75; 0; 0,75; błędne 0; 1; 0,25; 0; 0; 0,25.
- **Zmiana i dowód:** zjawiska mogą pochodzić z siedmiu grup, np. pobłażliwy sędzia albo zgadywanie w testach wyboru. Mistral: 0,75 → 1.

### 923. `rest-h-wersjonowanie` — sprawdzony

- **Kontrakt:** ¼ za dwa sposoby, ¼ za porównanie, po ¼ za dwa elementy planu.
- **Stary grader:** poprawne 0,5; 0,75; 0,25; 0,5; błędne 0,25; 0,75; 0,5; 0; 0; 0.
- **Zmiana i dowód:** wyłączenie starej wersji w dniu wdrożenia nowej zeruje plan. Mistral: 0,5 → 1; odpowiedź porównuje głównie SemVer z wersją kalendarzową, a ścieżkę i nagłówek tylko wymienia. Recenzent powinien ocenić, czy to wystarcza.

### 924. `tf-module-inputs` — sprawdzony

- **Kontrakt:** zmienna z typem, opisem i jedną walidacją dokładnej listy; braki najwyżej ½.
- **Stary grader:** poprawne 1; 1; 0,5; 1; błędne 0; 0; 0,5; 0; 0; 0.
- **Zmiana i dowód:** `error_message` może zawierać interpolację `${var.environment}`. Mistral: 1 → 1.

### 925. `crypto-u-para-kluczy-aplikacji` — sprawdzony

- **Kontrakt:** ½ za podział według co najmniej dwóch celów, po ¼ za dwa skutki współdzielenia.
- **Stary grader:** poprawne 0,6; 0,6; 0,4; 0,4; błędne 0,2; 0,6; 0,2; 0; 0; 0,2.
- **Zmiana i dowód:** identyfikator klucza przy szyfrogramie nie jest wymagany, bo polecenie o niego nie pyta. Mistral: 0,8 → 1.

### 926. `anom-u-anomalia-z-agregacji` — sprawdzony

- **Kontrakt:** po ½ za artefakt agregacji lub publikacji i sprawdzenie na surowych danych albo innym oknie.
- **Stary grader:** poprawne 0,75; 0,75; 0,25; 0,25; błędne 0; 0,75; 0,5; 0; 0; 0.
- **Zmiana i dowód:** ignorowanie alarmów i podniesienie progu nie zaliczają rozróżnienia. Zachowano dotychczasową osłonę niepełnego okna. Mistral: 1 → 1.

### 927. `llm-top-k-nucleus` — sprawdzony

- **Kontrakt:** ½ za zbiór A, B, C i ½ za sumę 0,8 lub 0,95; inny zbiór daje 0.
- **Stary grader:** poprawne 1; 0; 1; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** była ocena 0/1 z wymogiem wszystkich trzech liczb. Wystarcza jedna z sum. Mistral: 0 → 1.

### 928. `ds-u-wspolbieznosc-struktur` — sprawdzony

- **Kontrakt:** po ¼ za dwa sposoby i po ¼ za dwa opisane koszty.
- **Stary grader:** poprawne 1; 1; 0; 1; błędne 0,33; 1; 0,33; 0; 0,33; 0,33.
- **Zmiana i dowód:** koszt liczy się tylko obok sposobu synchronizacji, więc cena serwera nie zalicza. Mistral: 1 → 1.

### 929. `tf-s3-bucket` — sprawdzony

- **Kontrakt:** nazwa ze zmiennej, wersjonowanie, AES256 i wyjście z nazwą, wszystko dla tego samego bucketu; braki najwyżej ½.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 1; 1; 0,75; 0,75.
- **Zmiana i dowód:** poprzednio wystarczały słowa w dowolnym miejscu, także w komentarzu. Teraz bloki są czytane osobno, a odwołania muszą wskazywać utworzony bucket. Mistral: 1 → 1.

### 930. `anomalie-skok-poziomu` — sprawdzony

- **Kontrakt:** warunkiem jest dzień 9; po ⅓ za typ, powód „nie outlier” i powód „nie trend”.
- **Stary grader:** poprawne 1; 1; 0,75; 0,75; błędne 0,25; 1; 0; 0,5; 0; 0.
- **Zmiana i dowód:** nazwanie zmiany trendem wzrostowym albo pojedynczym outlierem nie zalicza kryterium. Mistral: 1 → 1.

### 931. `clean-bledy` — sprawdzony

- **Kontrakt:** treść UTF-8, `ValueError`, `ConfigError` ze ścieżką i log co najmniej ERROR; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** bez zmian w graderze; wszystkie próby przeszły od razu. Mistral: 1 → 1.

## Zestaw kontrolny i ograniczenia

Po napisaniu graderów powstały 44 poprawne i 44 błędne odpowiedzi w innym stylu. Pierwszy wynik, przed poprawkami: 27 z 44 poprawnych dostało 1, a wszystkie 44 błędne odrzucono. Stare gradery dały temu zestawowi 13 i 44. Braki poprawiono, a zestaw dołączono do testów, więc nie jest już niezależną kontrolą. Oba zestawy napisał autor graderów.

Odpowiedzi Mistrala przeczytano dopiero po poprawkach. Za pierwszym razem 20 z 22 dostało 1. Dwie pozostałe (913 i 918) były zaniżone, bo kryterium wykraczało poza polecenie; poprawiono je. Teraz wszystkie 22 mają pełną ocenę, więc ta partia nie pokazuje różnic w odpowiedziach tego modelu. Czy karty rozróżniają modele, trzeba sprawdzić na innym modelu.

- Nowe sformułowanie poprawnej odpowiedzi tekstowej może nadal stracić jedno kryterium: na nieznanym zestawie zdarzyło się to w 17 z 44 przypadków, przed poprawkami.
- Terraform nie jest uruchamiany; błąd składni poza sprawdzanymi blokami `tf-s3-bucket` może przejść.

## Sprawdzenia zbiorcze

- **Próby partii i testy powiązane:** 5993 zaliczone, 3 pominięte, 1 porażka (`test_0948`, brak `ci.yml`); Python w trybie `isolated`.
- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 16 994 zaliczone, 6 porażek, 249 pominiętych, 1 xfail. Pięć porażek dotyczy usuniętego `.github/workflows/ci.yml` i występuje też na czystym `24a72f8`; po tym przebiegu sprawdzenia workflowu usunięto z testów, a zmienione pliki testów przechodzą. Szósta to `test_2274` (limit czasu workera), niestabilny pod obciążeniem; osobno przeszedł 3 z 3 razy na obu wersjach.
- **Testy z kompilatorami** (`-m toolchain -n 4`): 352 zaliczone, 16 porażek, 19 pominiętych. Na czystym `24a72f8` wynik i lista porażek są takie same.
- **Manifest zadań:** zmieniło się 20 wpisów, wszystkie z partii (bez `fil-v-kwant-istnienie` i `clean-bledy`); etykieta `ts-498db48bfd4e`. W `manifest/core-v1.json` zmieniła się tylko etykieta zestawu, a `manifest/task-spec-v3.json` pozostał bez zmian.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 24/24 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.

Kontynuacja: [partia 932–981](rozszerzenie-core-v1-932-981.md).
