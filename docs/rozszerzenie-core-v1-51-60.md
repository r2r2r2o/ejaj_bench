# Rozszerzenie `core-v1`: karty 51–60

Kontynuacja [pierwszych 50 kart](rozszerzenie-core-v1-50.md); dalsza kolejka: [karty 61–75](rozszerzenie-core-v1-61-75.md). **Postęp: 10/10 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Z 1013 odpowiedzi spełniających pierwotne kryteria (pełny zapis, `stop`, limit wysłany w żądaniu, zgodne efektywne polecenie) wyłączono 61 z listy pilotażowej, wszystkie 50 z pierwszej partii oraz `instr-u-wieloetapowe` jako wcześniej odnotowany bliski duplikat. Z pozostałych 901 kluczy wybrano po dwa z każdej grupy: po jednym z dwóch najliczniejszych dziedzin według kwot pierwszej partii (przy remisie kolejność z tamtej listy), a w wykonaniu po jednym `code` i `sql` z tych samych dziedzin co poprzednio. W każdej kwocie wybrano pierwszy pozostały klucz według SHA-256 `core-extension-v1:<klucz>`. Przy doborze nie odczytywano odpowiedzi ani ocen.

Każda karta przechodzi ten sam test autora co pierwsza partia: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 51 | Liczby | `mat-hard-1-zakup` | 3 | sprawdzony; poprawiono rubrykę |
| 52 | Logika | `basic-koty-ogon` | 1 | sprawdzony; poprawiono rubrykę |
| 53 | Język | `en-grammar-tense` | 1 | sprawdzony; poprawiono rubrykę |
| 54 | Struktury | `json-u-liczba-a-lancuch` | 6 | sprawdzony; poprawiono rubrykę |
| 55 | Wykonanie | `edge-float-sum` | 5 | sprawdzony; rozszerzono próby wykonawcze |
| 56 | Liczby | `prob-sum-2-kostki` | 1 | sprawdzony; poprawiono rubrykę |
| 57 | Logika | `wniosk-u-regula-prawdziwa-ale-niespojna` | 6 | sprawdzony; poprawiono rubrykę |
| 58 | Język | `pl-czesci-mowy` | 2 | sprawdzony; poprawiono rubrykę |
| 59 | Struktury | `csv-h-quote-escape` | 4 | sprawdzony; poprawiono rubrykę |
| 60 | Wykonanie | `sqlite-u-model-danych-aplikacji` | 6 | sprawdzony; dodano drugą bazę testową |

## Karty i dowody

### 51. `mat-hard-1-zakup` — sprawdzony

- **Kontrakt:** cena po obu rabatach to `240 × 0,8 × 0,85 = 163,20 zł`; jeden wynik z walutą, skala 0/1.
- **Błąd:** dotychczasowa tolerancja przepuszczała błędne grosze, inną walutę, kwotę bez jednostki i poprawną liczbę występującą obok sprzecznej deklaracji.
- **Zmiana i dowód:** wiążemy dokładną kwotę w PLN z deklaracją ceny lub końcem obliczeń. Przeszło 10 prób karty i istniejąca regresja. Qwen: 1 → 1.

### 52. `basic-koty-ogon` — sprawdzony

- **Kontrakt:** odpowiedź `Tak` i jedno zdanie uzasadnienia, które łączy regułę o kotach z tym, że Filemon jest kotem. Po 0,5 za werdykt i za uzasadnienie.
- **Błąd:** grupy z `grupy_ocena` wymagały dosłownych fragmentów wzorca, więc poprawna parafraza dostawała 0.
- **Zmiana i dowód:** werdykt odczytujemy z początku odpowiedzi, a uzasadnienie musi być jednym zdaniem z obiema przesłankami; zaprzeczenie przesłanki je unieważnia. Usunięto wpis z `grupy_ocena`. Przeszło 10 prób karty. Qwen: 0 → 1.

### 53. `en-grammar-tense` — sprawdzony

- **Kontrakt:** pierwsza linia to `She went to the store yesterday.`, druga zaczyna się od `Rule:` i podaje past simple dla czynności zakończonej w określonym czasie przeszłym. Po 0,5 za każdą linię.
- **Błąd:** ocena 0/1 wymagała obu linii naraz i rozpoznawała tylko wąskie sformułowania reguły. Poprawne „completed actions in the past” dostawało 0, podobnie pogrubione linie.
- **Zmiana i dowód:** zdanie i reguła są oceniane osobno, z dopuszczeniem pogrubienia; reguła zalecająca present perfect lub opisująca teraźniejszość jest odrzucana. `test_0054` przeniesiono na skalę połówkową. Przeszło 10 prób karty i 2 istniejące regresje. Qwen: 0 → 1.

### 54. `json-u-liczba-a-lancuch` — sprawdzony

- **Kontrakt:** błąd jest w implementacji serwera, której walidator nie honoruje gałęzi `string` ze schematu. Kontrakt musi być spójny: jeden typ w schemacie i walidacji albo unia, którą serwer obsługuje w całości. Po 0,5 za diagnozę i kontrakt.
- **Błąd:** pięć grup słów dawało pełny wynik wyliczance „Typ, alternatywa, integer, normalizacja, walidator.”. Poprawna odpowiedź bez słowa „alternatywa” traciła 0,2.
- **Zmiana i dowód:** diagnoza wymaga obwinienia implementacji serwera bez obwiniania klienta lub schematu; kontrakt odrzuca zmiany tylko w dokumentacji i obejścia po stronie klienta. Przeszło 9 prób karty i 4 istniejące regresje. Qwen: 0,8 → 1.

### 55. `edge-float-sum` — sprawdzony

- **Kontrakt:** `sum_money(values)` sumuje kwoty w `Decimal` i zwraca napis z dwoma miejscami po przecinku. Jedna funkcja, skala 0/1.
- **Błąd:** trzy asercje przepuszczały sumę we `float` opakowaną w `Decimal`, przepuszczanie każdej kwoty przez `float` i konwersję wyniku na `float` przed formatowaniem.
- **Zmiana i dowód:** dodano kwoty z jednym miejscem lub bez części ułamkowej, powtórzenia oraz kwotę rzędu 9·10¹³, przy której `float` gubi grosze; sprawdzamy też typ wyniku. Kwoty mają najwyżej dwa miejsca, bo polecenie nie ustala sposobu zaokrąglania. W izolowanym WSL przeszło 9 prób karty i istniejąca regresja `Decimal`. Qwen: 1 → 1.

### 56. `prob-sum-2-kostki` — sprawdzony

- **Kontrakt:** `P = 5/36`, jako równoważny ułamek albo liczba lub procent poprawnie zaokrąglone do co najmniej trzech miejsc; wszystkie deklaracje muszą być zgodne. Skala 0/1.
- **Błąd:** grader przepuszczał alternatywę „5/36 albo 1/6”, późniejszą sprzeczną deklarację, błędne zaokrąglenie `0,1388`, zbyt zgrubne `0,14` (pasuje też do 1/7) i niezgodne przybliżenie `5/36 ≈ 0,15`.
- **Zmiana i dowód:** odczytujemy tylko deklaracje wyniku, także w nawiasie, i każdą sprawdzamy dokładnie lub według podanej precyzji. Przeszło 17 prób karty i 4 istniejące regresje. Qwen: 1 → 1.

### 57. `wniosk-u-regula-prawdziwa-ale-niespojna` — sprawdzony

- **Kontrakt:** wnioskowanie jest poprawne, a błąd tkwi w założeniach. Fakty obalają przesłankę „każdy pracownik ma przełożonego”: prezes jest pracownikiem bez przełożonego. Druga reguła jest z faktami zgodna. Po 0,5 za werdykt i wskazanie przesłanki.
- **Błąd:** grupy słów dawały 1 wyliczance „Przesłanki, fakty, formalnie, sprzeczność, prezes, odrzucić.”, a poprawne odpowiedzi bez słów „sprzeczność” lub „formalnie” dostawały 0,2–0,6.
- **Zmiana i dowód:** werdykt i przesłankę oceniamy osobno. Obwinienie logiki zeruje werdykt, a obwinienie drugiej reguły zeruje część o przesłance. Przeszło 13 prób karty. Qwen: 0,4 → 1.

### 58. `pl-czesci-mowy` — sprawdzony

- **Kontrakt:** `szybki: przymiotnik`, `wczoraj: przysłówek`, `dwa: liczebnik` przy etykietach z formatu. Po 1/3 za pole; dopuszczalne doprecyzowanie, np. „liczebnik główny”, i nawias bez alternatywy.
- **Błąd:** pogrubione etykiety dawały 0, „przymiotnik nie” był zaliczany, a alternatywa w jednym polu obcinała cały wynik do 0,5.
- **Zmiana i dowód:** pola odczytujemy wspólnym parserem etykiet i oceniamy niezależnie; powtórzona etykieta ze sprzeczną wartością zeruje tylko swoje pole. Przeszło 12 prób karty i istniejąca regresja alternatywy. Qwen: 1 → 1.

### 59. `csv-h-quote-escape` — sprawdzony

- **Kontrakt:** dokładny zapis `"Mówi ""cześć"" i wychodzi"` oraz reguła: całe pole w cudzysłowach, a każdy wewnętrzny cudzysłów podwojony. Po 0,5 za zapis i za regułę.
- **Błąd:** bez dokładnego zapisu poprawna reguła nie dawała punktów, a opis z „podwoić” lub `"` → `""` dostawał tylko 0,5. Zapis oznaczony jako zły obok błędnego „dobrego” i reguła „cudzysłowy usuwamy” dostawały 1.
- **Zmiana i dowód:** zapis musi wystąpić bez oznaczenia jako błędny i bez sprzecznego drugiego zapisu; przytoczenie wartości z polecenia nie jest zapisem. Reguła wymaga obu operacji i odrzuca ukośnik, usuwanie i zaniechanie podwajania. Przeszło 14 prób karty i istniejąca regresja. Qwen: 0,5 → 1.

### 60. `sqlite-u-model-danych-aplikacji` — sprawdzony

- **Kontrakt:** dla każdej operacji `konto`, `ts` i `stan`, czyli suma narastająca w koncie według `ts`; wiersze rosnąco po koncie i `ts`. Zapytanie ma ocenę 0/1.
- **Błąd:** w pierwotnej bazie kolejność `id` pokrywała się z `ts`, a kwoty w koncie się nie powtarzały, więc przechodziło sumowanie według `id` i `SUM(DISTINCT ...)`.
- **Zmiana i dowód:** druga izolowana baza ma `id` niezgodne z `ts`, nazwy kont niezgodne z kolejnością wstawiania, powtórzone i ułamkowe kwoty, saldo zerowe oraz konto z jedną operacją. Nie zawiera remisów `ts` w koncie, bo polecenie nie ustala ich kolejności. Przeszło 12 prób karty. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

### Po dziesięciu kartach

W izolowanym WSL przeszło wszystkich 116 prób z `tests/test_core_extension_51_60.py`. Pełny zestaw bez testów `toolchain` (`-n 4`): 8470 przeszło, 41 nie przeszło. 35 z nich zawodzi również na czystym `HEAD`; pięć wynika z końców linii CRLF w kopii roboczej `run_all.sh` i `tools/demo_offline.sh` (świeży checkout ma LF i te testy przechodzą), a jeden przeszedł przy powtórce. Żadna porażka nie wynika ze zmian kart. Rejestr `ts-4c86394b1dd1` obejmuje 1786 zadań; kontrola TaskSpec v3 jest zgodna, a `manifest/task-spec-v3.json` się nie zmienił, bo rodzaj weryfikatora i kontrakt v3 kart pozostały takie same. W `manifest/tasks-manifest.json` zmieniły się wyłącznie wpisy dziesięciu kart: osiem rubryk i dwa odciski testów wykonawczych. Polecenia systemowe, polecenia użytkownika i kontrakty v3 wszystkich dziesięciu kart zgadzają się z `results/runspec-9e0a390d7cb4.json`.

Pomiar i kontrola `core-v1` potwierdziły etykietę `ts-4c86394b1dd1`, 74 dotychczasowych kandydatów i 0 przyjęć; pozostało 10 znanych ostrzeżeń o poleceniach z pilotażu. `tools/v3_audyt.py` zgłasza te same 10 rozjazdów nagłówków TaskSpec w plikach pierwszej partii co `HEAD`.
