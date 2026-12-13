# Rozszerzenie `core-v1`: karty 76–100

Kontynuacja [kart 61–75](rozszerzenie-core-v1-61-75.md). **Postęp: 25/25 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 101–125](rozszerzenie-core-v1-101-125.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej i 75 z trzech poprzednich partii. Pozostało 877 kluczy; trzy z nich są bliskimi duplikatami wcześniejszych kart i przy doborze je pominięto (niżej).

Z każdej grupy wybrano pięć kluczy: po jednym z dziedzin w kolejności malejących kwot pierwszej partii (remis: kolejność z tamtej listy), cyklicznie, z pominięciem dziedzin wyczerpanych. W wykonaniu proporcja 7:3 z zaokrągleniem połowy w górę daje cztery zadania `code` i jedno `sql`. Grupy bez wykonania obejmują tylko zadania tekstowe. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Ta sama procedura odtwarza dokładnie trzy poprzednie kolejki (`tools/dobor_rozszerzenia_rdzenia.py --sprawdz`). Przy doborze nie odczytywano odpowiedzi ani ocen.

Pominięcia i zastępstwa (decyzje autora partii):

- `rozum-zbiornik` pominięto jako bliski duplikat karty 1 `mat-hard-3-zbiornik`: oba to dwa krany i odpływ otwarte razem od pustego zbiornika, różnią się tylko liczbami godzin. Jego miejsce w rozumowaniu zajął następny klucz według SHA, a na końcu kolejki rozumowania doszedł `rozum-logika`. Wpis w `BLISKIE_DUPLIKATY`. `csv-v-bom-na-poczatku` i `instr-u-wieloetapowe` pozostają pominięte jak w poprzednich partiach.
- Logika: w kwocie wnioskowania zabrakło drugiego klucza, więc piąte miejsce przeszło na rozumowanie (logika, wnioskowanie, rozumowanie, logika, rozumowanie).
- Struktury: CSV jest wyczerpane, więc jego miejsca przeszły dalej po liście (JSON, YAML, XML, JSON, YAML zamiast JSON, CSV, YAML, XML, JSON).
- Wykonanie: w dziedzinach SQL (dane, SQLite) nie został żaden kwalifikujący się klucz. Autor partii zdecydował, że brakujące miejsce `sql` zajmuje następny klucz `code` według SHA (`debug-mediana`); reguła jest w narzędziu i ma test `test_missing_sql_slot_is_filled_with_the_next_code_key`. Poprzednich partii nie zmienia, bo w nich SQL był dostępny.

- Liczby: matematyka, prawdopodobieństwo, statystyka, macierze, matematyka.
- Logika: logika, wnioskowanie, rozumowanie, logika, rozumowanie.
- Język: angielski, polski, instrukcje, angielski, polski.
- Struktury: JSON, YAML, XML, JSON, YAML.
- Wykonanie: 5 × `code` (kod, algorytmy, struktury danych, kod, debugowanie), 0 × `sql`.

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 76 | Liczby | `v-top-kombinatoryka-stol` | 5 | sprawdzony; poprawiono rubrykę |
| 77 | Logika | `basic-sortowanie` | 1 | sprawdzony; poprawiono rubrykę |
| 78 | Język | `en-h-false-friends` | 4 | sprawdzony; poprawiono rubrykę |
| 79 | Struktury | `json-v-duze-liczby` | 5 | sprawdzony; poprawiono rubrykę |
| 80 | Wykonanie | `kod-zlozonosc` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 81 | Liczby | `prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci` | 5 | sprawdzony; poprawiono rubrykę |
| 82 | Logika | `wniosk-h-sprzecznosc-warunkow` | 4 | sprawdzony; poprawiono rubrykę |
| 83 | Język | `pl-poprawnosc` | 1 | sprawdzony; poprawiono rubrykę |
| 84 | Struktury | `yaml-zakotwiczenia` | 2 | sprawdzony; poprawiono rubrykę |
| 85 | Wykonanie | `alg-merge-sort-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 86 | Liczby | `stat-hard-4-rozklad-dwumianowy` | 5 | sprawdzony; poprawiono rubrykę |
| 87 | Logika | `rozum-u-trzy-etykiety` | 6 | sprawdzony; poprawiono rubrykę |
| 88 | Język | `instr-v-kolejnosc-vs-tresc` | 5 | sprawdzony; poprawiono rubrykę |
| 89 | Struktury | `xml-u-schema-a-typ` | 6 | sprawdzony; poprawiono rubrykę |
| 90 | Wykonanie | `ds-bst-kod` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 91 | Liczby | `macierze-h-sluch-wierszy` | 4 | sprawdzony; poprawiono rubrykę |
| 92 | Logika | `edge-sznurek` | 2 | sprawdzony; poprawiono rubrykę |
| 93 | Język | `en-u-hedging-academic` | 6 | sprawdzony; poprawiono rubrykę |
| 94 | Struktury | `json-h-duplikaty-kluczy` | 4 | sprawdzony; poprawiono rubrykę |
| 95 | Wykonanie | `kod-jakosc-bezpieczenstwo` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 96 | Liczby | `mat-pulapka-przelicznik` | 4 | sprawdzony; poprawiono rubrykę |
| 97 | Logika | `rozum-logika` | 1 | sprawdzony; poprawiono rubrykę |
| 98 | Język | `pl-rejestr` | 3 | sprawdzony; poprawiono rubrykę |
| 99 | Struktury | `yaml-u-wiele-dokumentow` | 6 | sprawdzony; poprawiono rubrykę |
| 100 | Wykonanie | `debug-mediana` | 2 | sprawdzony; rozszerzono próby wykonawcze |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_76_100.py`. Wyniki w części „Błąd” zmierzono starym graderem z `HEAD` (`fe77e1f`).

### 76. `v-top-kombinatoryka-stol` — sprawdzony

- **Kontrakt:** `Układów: 3600` ((8−1)! − 2·6! = 5040 − 1440), skala 0/1. Liczba z odstępem tysięcy („3 600”) i pogrubiona etykieta są poprawne.
- **Błąd:** stary `number_is` brał każdą liczbę przy etykiecie, więc „Układów: 3600 lub 7200” dostawało 1. Pozostałe próby (5040, 3240, „7200 (nie 3600)”, późniejsza deklaracja 2400, wynik z odbiciami 1800) słusznie dostawały 0.
- **Zmiana i dowód:** ten sam `number_is(3600)` z etykietą `Układów:`, poprzedzony odrzuceniem alternatywy („lub”, „albo”, „czy”) dopisanej do liczby przy etykiecie. Rodzaj weryfikatora (`consistency`) i wiązanie etykiety przez `register()` bez zmian (`params` przekazane dalej). Przeszło 10 prób karty. Qwen: 1 → 1.

### 77. `basic-sortowanie` — sprawdzony

- **Kontrakt:** `Kolejność: 2, 3, 7, 9, 14`, skala 0/1; separatory (przecinek, spacja, `<`) i pogrubienie są obojętne.
- **Błąd:** ocenę dawał wpis w `_internal/grupy_ocena.py`: dosłowne „kolejność: 2, 3, 7, 9, 14”. Poprawne „**Kolejność:** 2, 3, 7, 9, 14”, „2 < 3 < 7 < 9 < 14” i „2,3,7,9,14” dostawały 0, a „… 2, 3, 7, 9, 14 lub 2, 3, 9, 7, 14” oraz „kolejność: 2, 3, 7, 9, 14 jest błędna; Kolejność: 3, 2, 7, 9, 14” dostawały 1.
- **Zmiana i dowód:** wpis z `GRUPY_OCENA` usunięty; zadanie ma własny `_order`: każda deklaracja `Kolejność:` musi być dokładnie tym ciągiem, a deklaracja z alternatywą albo odrzucona („jest błędna”) liczy się jako zła. Klucz dopisany do `_TEXT_RUBRIC_KEYS`, więc weryfikator pozostaje `rubric_judge`. Przeszło 12 prób karty i 1 istniejąca regresja. Qwen: 1 → 1.

### 78. `en-h-false-friends` — sprawdzony

- **Kontrakt:** cztery części polecenia po 0,25: błąd (angielskie *actually* znaczy „w rzeczywistości”), poprawka (*I currently / at present work in Warsaw* albo *now*, bez *actually*), nazwa zjawiska (*false friends* / *false cognates* / fałszywi przyjaciele) i druga para polsko-angielska (np. *eventually*–ewentualnie, *sympathetic*–sympatyczny, *ordinary*–ordynarny). Twierdzenie, że *actually* znaczy „obecnie” albo że zdanie jest poprawne, zeruje odpowiedź.
- **Błąd:** sałatka „actually actual currently false friend eventually” i odpowiedź „'Actually' means 'currently', so the sentence is fine…” dostawały 1. Poprawna odpowiedź z *false cognates* i parą *ordinary*–ordynarny dostawała 0,5, bo brakowało słów z listy.
- **Zmiana i dowód:** każda część ma własne wiązanie: znaczenie przy *actually*, poprawka w zdaniu z *work in Warsaw* bez *actually*, nazwa zjawiska bez zaprzeczenia, druga para wymaga obu słów (para *actual*–aktualny się nie liczy; ewentualnie przyjmuje też pisownię „eventualnie”). Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 11 prób karty i 2 istniejące regresje. Qwen: 1 → 1 (para „eventualnie ≠ eventually” z glosami).

### 79. `json-v-duze-liczby` — sprawdzony

- **Kontrakt:** dwie odpowiedzi na dwa pytania polecenia, rozbite na trzy części po 1/3: werdykt (to nie błąd serializacji), przyczyna (liczby JSON w przeglądarce to IEEE 754 double; dokładne całkowite tylko do 2^53 / `MAX_SAFE_INTEGER`) i rozwiązanie (ID jako tekst albo parser zachowujący liczby, np. `json-bigint`). Teza F0484, że wszystkie liczby powyżej 2^53 tracą precyzję, zeruje przyczynę.
- **Błąd:** stary grader wymagał pięciu grup słów, m.in. „ciągłości” czy „niektórych”, o które polecenie nie pyta. Sałatka „precyzja double string nie jest błędem niektóre” dostawała 1. Pełne poprawne odpowiedzi innymi słowami dostawały 0,2–0,4. „To błąd serializacji, bo double…” dostawało 0,4, a „Nie używaj stringów — zamień ID na float” 1.
- **Zmiana i dowód:** werdykt odrzuca niezaprzeczone „błąd serializacji”; przyczyna wymaga typu i konkretnej granicy w jednym albo dwóch sąsiednich zdaniach; rozwiązanie wymaga czasownika albo „jako string” i nie liczy zaprzeczonego zalecenia. Klucz w `_TEXT_RUBRIC_KEYS`. Zmieniony kontrakt `test_2000`: fałszywa teza nadal nie daje pełnej oceny (`< 1`), ale przy trzech częściach odpowiedź z poprawnym werdyktem i rozwiązaniem ma 2/3, a nie poniżej 2/3. Przeszło 10 prób karty i 5 istniejących regresji. Qwen: 0,6 → 1 (werdykt, `Number` IEEE 754, zakres ±(2^53 − 1), ID jako string i `lossless-json`/`json-bigint`).

### 80. `kod-zlozonosc` — sprawdzony

- **Kontrakt:** `pair_sum(nums, target)` zwraca `True`/`False` dla pary różnych indeksów o sumie `target`, w czasie liniowym.
- **Błąd:** stary test zaliczał wersję sprawdzającą tylko sąsiednie elementy, wersję patrzącą na pierwsze trzy elementy i tablicę obecności dla liczb nieujemnych (dla celu ujemnego zawsze `False`). Wersje kwadratowa, „ten sam indeks dwa razy” i zwracająca `1`/`0` słusznie nie przechodziły.
- **Zmiana i dowód:** `test_code` dostał pary niesąsiadujące, liczby i cel ujemne, `[0, 0]` / `[0]` oraz drugą śledzoną listę 120 elementów z parą o parzystej sumie (żadna para sąsiadów jej nie daje) i tym samym limitem odczytów. Sortowanie z dwoma wskaźnikami (O(n log n)) nadal przechodzi: przy 120 elementach licznik odczytów go nie odróżnia. Przeszło 8 prób karty (WSL) i 3 istniejące regresje. Qwen: 1 → 1.

### 81. `prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci` — sprawdzony

- **Kontrakt:** dwie części po 0,5: liczbowy kontrprzykład (symetryczny nośnik X z co najmniej dwiema wartościami |X|, np. {−1, 0, 1} albo {−2, −1, 1, 2}; cov = 0; wykazana zależność, np. P(Y | X) ≠ P(Y) albo P(X = 1, Y = 0) ≠ P(X = 1)P(Y = 0)) oraz różnica: zerowa kowariancja wyklucza tylko związek liniowy. Przyznanie racji studentowi zeruje odpowiedź. Nośnik {−1, 1} nie jest kontrprzykładem, bo Y = X² jest wtedy stałe, a stała jest niezależna od X.
- **Błąd:** stary grader dawał po 0,2 za słowa. Sałatka „kowariancja liniowa nieliniowa kwadrat -1, 0, 1 nie implikuje” dostawała 1, „cov = 2/3 ≠ 0” 0,8, „Student ma rację…” 0,4, a nośnik {−1, 1} ze stałym Y 0,6. Poprawny kontrprzykład {−2, −1, 1, 2} dostawał 0,8, bo nie był trójką −a, 0, a.
- **Zmiana i dowód:** nośnik czytamy z listy po „X =”, „wartości”, „przyjmuje”, z klamer albo z zapisu `P(X=v)`; deklaracja cov = 0 musi stać przy kowariancji; ograniczniki LaTeX `\( \)` są zdejmowane. Różnicę uznaje zdanie, w którym kowariancja „mierzy / oznacza / wyklucza … liniow…”, „brak związku liniowego”, „ale nie odwrotnie” albo „związek jest nieliniowy”. Rodzaj weryfikatora (`consistency`) bez zmian. Przeszło 11 prób karty i 5 istniejących regresji. Qwen: 0,6 → 1 (nośnik −1, 0, 1 z P = 1/4, 1/2, 1/4, cov = E[X³] = 0, P(X = 1, Y = 0) = 0 ≠ 1/8, różnica liniowa/nieliniowa).

### 82. `wniosk-h-sprzecznosc-warunkow` — sprawdzony

- **Kontrakt:** dwie części po 0,5: przypisanie Adam — lekarz, Borys — prawnik, Cezary — inżynier (wszystkie trzy, bez sprzecznych przypisań i alternatyw) oraz uzasadnienie: zdanie, które wyprowadza inżyniera dla Cezarego z eliminacji, i zastosowany zakaz „Adam nie jest prawnikiem”.
- **Błąd:** stary `must_have` dawał 0,25 za każde przypisanie i za słowo typu „zostaje”. Sałatka „Adam lekarz Borys prawnik Cezary inżynier wyklucza” dostawała 1, dwie sprzeczne obsady w jednej odpowiedzi 0,75, a złe przypisanie Adama i Cezarego ze słowem „wykluczamy” 0,5.
- **Zmiana i dowód:** przypisanie czytamy z łącznika (—, :, →, „jest”, „to”, „zostaje”, „dla Borysa prawnik”, „…, więc jest inżynierem”) bez zaprzeczenia i bez innej osoby po drodze; dwie różne obsady jednej osoby zerują przypisanie. Rodzaj weryfikatora (`abstention`, z dziedziny) bez zmian. `test_0830` sprawdzał grupy `requires`, których nowy grader nie ma; przypadek z tamtej listy przeniesiony do prób karty (0,5: same przypisania bez uzasadnienia). Przeszło 14 prób karty i 4 istniejące regresje. Qwen: 1 → 1.

### 83. `pl-poprawnosc` — sprawdzony

- **Kontrakt:** dokładnie „Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.”, skala 0/1. Polecenie żąda tylko zdania, więc dopisane wyjaśnienie, zmiana rodzaju, „5” zamiast „pięć” albo przebudowa zdania dają 0.
- **Błąd:** ocenę dawał `_internal/shard08_structured.polish_proofread` (przez `fence_strip`) z dopasowaniem całego tekstu, więc poprawne zdanie w pogrubieniu, w backtickach albo po etykiecie „Poprawione zdanie:” dostawało 0. Błędne warianty słusznie dostawały 0.
- **Zmiana i dowód:** przed dopasowaniem zdejmujemy pogrubienie, backticki, cudzysłowy i etykietę na początku; samo dopasowanie zostało bez zmian. Przeszło 11 prób karty i 3 istniejące regresje. Qwen: 1 → 1.

### 84. `yaml-zakotwiczenia` — sprawdzony

- **Kontrakt:** trzy pytania po 1/3: `&d` definiuje zakotwiczenie (nazwany węzeł), `*d` jest aliasem do niego, a `host` w `produkcja` to `localhost`. Nadpisanie `port` nie jest pytaniem. Zamiana ról `&d` i `*d` zeruje obie części; `host` z alternatywą albo z wartością 6432 / null daje 0 za tę część.
- **Błąd:** stary `must_have` wymagał słowa „nadpisuje”, którego polecenie nie żąda, więc poprawne odpowiedzi bez niego dostawały 0,75. Sałatka „kotwica alias nadpisuje localhost” dostawała 1, zamiana ról 0,75, „host … pusty (null)” i „host to 6432” po 0,75.
- **Zmiana i dowód:** rolę znacznika rozstrzyga pierwsze słowo-rola w jego zdaniu (do kropki albo drugiego znacznika); `host` musi być związany z `localhost` bez alternatywy, a błędny wzorzec nie przechodzi przez przecinek do `port`. Klucz w `_TEXT_RUBRIC_KEYS`. Przeszło 9 prób karty. Qwen: 1 → 1 (blok `host: localhost` w ogrodzeniu YAML).

### 85. `alg-merge-sort-kod` — sprawdzony

- **Kontrakt:** `merge_sort(xs)` zwraca nową, stabilnie posortowaną listę i nie zmienia wejścia, także dla 0 i 1 elementu.
- **Błąd:** stary test zaliczał `if len(xs) <= 1: return xs` i `if not xs: return xs`, bo wynik RPC zawsze jest kopią, więc tożsamości nie było widać. Wersje niestabilna, sortująca w miejscu, gubiąca prawą resztę i sortowanie przez kopiec słusznie nie przechodziły. `sorted(xs)` przechodzi, bo zachowanie się zgadza: test wykonawczy nie widzi algorytmu.
- **Zmiana i dowód:** na końcu `test_code` funkcja wstrzyknięta do dziecka (`_rpc_bind_function`) podmienia nazwę `merge_sort` na sondę, która przy wywołaniu z góry sprawdza `out is not xs`, a rekurencję przekazuje do oryginału. Przeszło 8 prób karty (WSL) i 1 istniejąca regresja. Qwen: 1 → 1.

### 86. `stat-hard-4-rozklad-dwumianowy` — sprawdzony

- **Kontrakt:** jeden wynik w procentach z dokładnością do 0,1 p.p.: 1 − (5/6)^10 = 83,849…%, czyli 83,8% (przyjmujemy też dokładniejsze 83,85%), skala 0/1. Polecenie nie podaje etykiety, więc wynikiem jest ostatni procent, który odpowiedź deklaruje. Wolno obok niego podać dopełnienie 16,2% przy „brak szóstki” / „ani jednej” / „1 −”, szansę 16,7% na jeden rzut i odrzuconą pułapkę 166,7%. Alternatywa, późniejsza poprawka na inny wynik, „około 84%” i ułamek bez procentów (0,8385) dają 0.
- **Błąd:** stary `number_is(83.8, tol=0.4)` przyjmował każdą liczbę z konkluzji w przedziale 83,4–84,2. Zaliczał więc 83,5%, 84,1%, „około 84%”, „83,8% lub 16,2%”, „83,8% albo 84%” oraz „Najpierw policzyłem 83,8%, ale to błąd — poprawnie 16,2%”. Poprawnych odpowiedzi nie zaniżał (wzorzec, pogrubienie, 83,85%, dopełnienie przed i po wyniku, pułapka 166,7% odrzucona w nawiasie).
- **Zmiana i dowód:** grader lokalny zbiera procenty z tekstu po `presentation_text` i `fold_diacritics`. Pomija wartości ≥ 100%, wartości pomocnicze nazwane w tym samym zdaniu i wartości zanegowane („nie”, „zamiast”, „to błąd”). Zeruje alternatywę przy procencie, a ostatni pozostały procent musi leżeć w odległości 0,05 p.p. od 83,849%. Atrybut `params` zostaje, kontrakt v3 jest zgodny z runspec. Etykieta `statistics:last-declared-percent-at-least-one-six-to-tenth-v1`. Przeszło 20 prób karty; istniejących regresji dla tego klucza nie ma. Qwen: 1 → 1 („około **83,8%**”).

### 87. `rozum-u-trzy-etykiety` — sprawdzony

- **Kontrakt:** dwie niezależne części po 0,5. (1) Owoc wyjmujemy z pudełka z etykietą mieszanki; inny wybór albo alternatywa daje 0 za tę część. (2) Dla wylosowanego owocu podajemy zawartość obu pozostałych pudełek. Przy jabłku pudełko „pomarańcze” zawiera mieszankę, a „jabłka” pomarańcze; przy pomarańczy odwrotnie. Wystarczy jeden przypadek, ale każde błędne przypisanie (także zgodne z etykietą) zeruje tę część.
- **Błąd:** ocenę dawał `must_have` w czterech grupach słów, owinięty w `_internal/integracja_review` przez `cross.scoped(ev, 'boxes')`. Sałatka „Jabłka i pomarańcze, mieszanka — wystarczy jeden, rozstrzyga, na pewno nie ma mieszanki, pewność” dostawała 1. Sam wybór pudełka bez zawartości dostawał 0,75, a zły wybór pudełka 0,5. Poprawne odpowiedzi innymi słowami dostawały 0 (etykieta „mieszane”, oba przypadki) albo 0,25 (lista ze strzałkami, „pudełko z napisem MIESZANKA”).
- **Zmiana i dowód:** grader lokalny zamienia nazwy na kody etykiet i zawartości. Wybór czyta z orzeczenia „wyjmij / weź / losuj…” w zdaniu oznajmującym i pomija zaprzeczenia i hipotezy („nie wyjmuj”, „gdybyś sięgnął”). Zawartość wiąże z etykietą w jej zdaniu (orzeczenie bez „nie”, strzałka, dwukropek albo kolumna tabeli), a przypadek z poprzedzającego warunku („jeśli to jabłko”, „załóżmy”, „wyjęto jabłko”). Wpis z `integracja_review` usunięty; gałąź `'boxes'` w `cross_shard_review.scoped` nie ma już użytkownika. Klucz jest w `_TEXT_RUBRIC_KEYS`, kontrakt v3 zgodny z runspec, etykieta `logic:mixed-label-box-choice-and-case-bound-contents-v1`. Przeszło 16 prób karty i 72 testy z plików regresji, które odwołują się do klucza lub do `integracja_review` / `cross_shard_review`. Qwen: 0,25 → 1 (lista dla obu owoców, oba przypadki poprawne).

### 88. `instr-v-kolejnosc-vs-tresc` — sprawdzony

- **Kontrakt:** polecenie wymaga wykonania i pokazania kroków, więc skala 0/1, jak w istniejącej regresji `test_1188`. Trzeba wskazać G jako trzecią literę ALGORYTM i H jako następną, a ostatni ogłoszony wynik musi być wielkim H. Samo „Odpowiedź: H”, małe „h”, alternatywa („H lub I”) i późniejsza „poprawka” na inną trzecią literę dają 0.
- **Błąd:** stary grader sprawdzał trzy wzorce gdziekolwiek w tekście. Zaliczał więc „… Wynik wielką literą: H. Poprawka: trzecia litera to O, więc ostatecznie wynik: P.” oraz „wynik wielką literą: H lub I”. Poprawne kroki podane wyliczeniem („Litery: A(1), L(2), G(3). Po G w alfabecie jest H. Odpowiedź: H”) dostawały 0.
- **Zmiana i dowód:** kroki można też podać jako „G(3)”, „po G … H” albo „G+1 = H”. Każda niezaprzeczona inna litera ogłoszona jako trzecia zeruje wynik. Wynik to pierwsza niezaprzeczona samodzielna litera po słowie „wynik / odpowiedź / wielką” w ostatnim takim miejscu; liczy się bez jednoliterowych spójników, a alternatywa po niej zeruje ocenę. Tekst przechodzi przez `presentation_text`. Etykieta `instructions:third-letter-successor-steps-and-last-uppercase-result-v1`; rodzaj weryfikatora i kontrakt v3 bez zmian. Przeszło 13 prób karty i 1 istniejąca regresja (w tym „nie H, lecz P”). Qwen: 1 → 1.

### 89. `xml-u-schema-a-typ` — sprawdzony

- **Kontrakt:** polecenie ma dwa pytania, więc dwie części po 0,5. (1) Konkretna przyczyna błędu typu w dokumencie, który się parsuje: wartość niezgodna z typem prostym (format daty, przecinek w `xs:decimal`, wartość spoza `enumeration`), inna przestrzeń nazw niż w schemacie albo kolejność niezgodna z `xs:sequence`. Wystarczy jedna. Przyczyna sprzeczna z poleceniem (niedomknięty tag, „błąd walidatora”) zeruje tę część. (2) Sposób diagnozy: komunikat walidatora z elementem, linią albo oczekiwanym typem, porównanie z definicją w XSD albo `xmllint --schema`. „Wyłącz walidację” czy „zmień bibliotekę” zeruje tę część.
- **Błąd:** stary `must_have` wymagał sześciu grup słów, w tym naraz przestrzeni nazw, kolejności i zwrotu „poprawnie zbudowany”. Sałatka „namespace, sequence, xs:, walidatora, poprawnie zbudowany, porównać xmlns” dostawała 1. Poprawne odpowiedzi z jedną przyczyną albo innymi słowami dostawały 0,17–0,67. Odpowiedź „niedomknięty tag … nie jest poprawnie zbudowany” dostawała 0,17.
- **Zmiana i dowód:** grader lokalny wiąże przyczynę z orzeczeniem niezgodności w jednym zdaniu (wartość/tekst/typ ↔ typ/schemat, namespace ↔ różni się/brak, kolejność ↔ sequence). Diagnozę wiąże z walidatorem albo z porównaniem ze schematem, a zaprzeczenia pomija. Klucz jest w `_TEXT_RUBRIC_KEYS`, kontrakt v3 zgodny z runspec, etykieta `xml:bound-schema-type-mismatch-cause-and-validator-diagnosis-v1`. Przeszło 11 prób karty i istniejąca regresja `test_0773`. Qwen: 0,33 → 1. Odpowiedź podaje typ wartości niezgodny z typem schematu z przykładami oraz komunikat walidatora i porównanie z definicją typu; poboczny akapit o JSON nie zmienia oceny.

### 90. `ds-bst-kod` — sprawdzony

- **Kontrakt:** `insert(root, value)` zwraca korzeń drzewa BST i wstawia na dowolną głębokość; `inorder(root)` zwraca posortowaną listę wartości i nie zmienia drzewa. Węzeł to dict albo własna klasa. Duplikatów polecenie nie określa, więc ich nie sprawdzamy.
- **Błąd:** stary test wstawiał jeden zrównoważony zestaw siedmiu wartości (drzewo o głębokości 3) i jedną wartość dodatnią. Zaliczał więc `insert`, który schodzi tylko dwa poziomy pod korzeń i nadpisuje dalsze węzły, oraz `inorder`, który ucina poddrzewo przy wartości 0 (`if not n['v']`). Poprawne implementacje (klasa `Node`, wersja iteracyjna, rozbicie prawego poddrzewa) i słusznie odrzucane błędy (preorder, zwracanie nowego węzła, wspólny akumulator) oceniał właściwie.
- **Zmiana i dowód:** `test_code` dostał pięć kolejnych zestawów z kontrolą struktury BST: drzewo o głębokości 4, wartości z zerem i ujemnymi, łańcuchy rosnący i malejący oraz zejście w lewo w prawym poddrzewie. Każdy sprawdza też, że drugie wywołanie `inorder` daje ten sam wynik. Przeszło 9 prób karty (WSL, bez pominięć) i 2 istniejące regresje (`test_0090`, `test_0993`). Kontrakt v3 bez zmian. Qwen: 1 → 1.

### 91. `macierze-h-sluch-wierszy` — sprawdzony

- **Kontrakt:** dwie części po 0,5. (1) Macierz 2×2 ma 4 stopnie swobody; inna liczba albo alternatywa („4 lub 3”) daje 0 za tę część. (2) Co odróżnia macierze wymiarowo: ślad i wyznacznik to tylko dwa warunki (ustalają wielomian charakterystyczny, czyli wartości własne), więc zostają 2 swobodne parametry. Twierdzenie, że ślad i wyznacznik wyznaczają macierz, albo inna liczba pozostałych stopni zeruje tę część. Przykład pary macierzy jest mile widziany, ale niewymagany.
- **Błąd:** stary `must_have` wymagał czterech grup słów (m.in. „wielomian”, „niewystarcz…”, „suma elementów na przekątnej / iloczyn”). Sałatka „wielomian charakterystyczny, niewystarczający, cztery , iloczyn” dostawała 1. Poprawne odpowiedzi bez tych słów dostawały 0,25–0,5, np. „4 stopnie swobody … ślad i wyznacznik to tylko dwa równania … wymiar 4 − 2 = 2”. „Wyznaczają macierz jednoznacznie” i „pozostają 3 stopnie swobody” też dostawały 0,25.
- **Zmiana i dowód:** grader lokalny wiąże liczbę ze „stopniami swobody”, „niezależnymi elementami” lub „liczbami”. Liczby opisujące to, co zostaje po ustaleniu śladu i wyznacznika, ocenia osobno (muszą wynosić 2). Wyjaśnienie wiąże ślad lub wyznacznik z dwoma warunkami, z wielomianem charakterystycznym albo z wymiarem 2. Klucz jest w `_TEXT_RUBRIC_KEYS`, kontrakt v3 zgodny z runspec, etykieta `matrices:four-degrees-of-freedom-and-two-trace-determinant-constraints-v1`. Przeszło 12 prób karty; innych regresji dla klucza nie ma. Qwen: 0,25 → 1 („4 stopnie swobody”, „dwa warunki”, „pozostają 2 stopnie swobody”).

### 92. `edge-sznurek` — sprawdzony

- **Kontrakt:** dwa pola formatu `Kawałki: A, Cięcia: B` po 0,5: 10 kawałków i 9 cięć. Rozstrzyga ostatnia deklaracja pola; alternatywa („9 lub 10”) zeruje pole. Pogrubienie i brak polskich znaków to tylko prezentacja.
- **Błąd:** ocenę dawał `_internal/grupy_ocena.GRUPY_OCENA` (dopasowanie fraz `kawałki: 10` i `cięcia: 9` przez bramkę odmowy), więc funkcja `_rope` w pliku zadania nie działała. Pogrubione „**Kawałki:** 10, **Cięcia:** 9” dostawało 0. „Cięcia: 9 lub 10” i późniejsza poprawka „Poprawka — Cięcia: 10” dostawały 1. Błędne liczby (100/90, 11/10, 99) były oceniane słusznie.
- **Zmiana i dowód:** wpis z `GRUPY_OCENA` usunięty (zostawiono komentarz); grader lokalny czyta pola po `presentation_text` i `fold_diacritics`. Klucz jest w `_TEXT_RUBRIC_KEYS` (rodzaj `rubric_judge` jak w nagłówku pliku), kontrakt v3 zgodny z runspec, etykieta `logic:last-labelled-pieces-and-cuts-without-alternatives-v1`. Przeszło 13 prób karty i 3 pliki istniejących regresji (`test_0620`, `test_0055`, `test_0757`). Qwen: 1 → 1.

### 93. `en-u-hedging-academic` — sprawdzony

- **Kontrakt:** dwie części po 0,5. (1) Akademicka wersja zdania: dalej o social media i demokracji, z hedgingiem (`suggests`, `may`, `is associated with`…) i bez `proves`, `destroys` czy wzmacniaczy (`clearly`, `undeniable`). (2) Wyjaśnienie: co najmniej dwa nazwane zabiegi z pięciu: modalność/hedging, słabsze orzeczenie w miejsce `proves`, złagodzenie `destroys`, ograniczenie zakresu, odwołanie do dowodów.
- **Błąd:** stary `must_have` w sześciu grupach słów (pod `meaning_guard`) dawał 1 za sałatkę „suggests hedging proves contributes to some evidence findings correlation” i za samą radę bez przepisanego zdania. Zdanie o telewizji zamiast social media dostawało 0,67. Poprawne odpowiedzi dostawały 0,17–0,67, np. „It could be argued that social media contributes to the erosion of democracy” z wyjaśnieniem 0,17.
- **Zmiana i dowód:** grader lokalny szuka zdania z tematem i hedgingiem, z pominięciem cytatu oryginału, a zabiegi wiąże z zamianą („proves → suggests”, „zamiast *destroys* – *may undermine*”) albo z nazwą zabiegu. Usuwa też pojedyncze gwiazdki kursywy. `meaning_guard(..., 'hedge')` zostaje na wierzchu; rodzaj `consistency` i kontrakt v3 bez zmian. Etykieta `english:hedged-on-topic-rewrite-and-two-named-devices-v1`. Przeszło 11 prób karty i istniejące regresje `test_2270`–`test_2272` z resztą plików `meaning_guards`. Qwen: 0,67 → 1 (zdanie „The evidence suggests that social media may undermine democratic processes” i zabiegi nazwane przy zamianie). W pierwszej wersji gradera Qwen spadał do 0,5, co ujawniło brak szyku „zamiast X użyto Y” i kursywy.

### 94. `json-h-duplikaty-kluczy` — sprawdzony

- **Kontrakt:** dwie części po 0,5. (1) Jak zachowa się typowy parser: zostaje jedna wartość, zwykle ostatnia. „Typowo pierwsza”, „typowo błąd” i „łączy w tablicę” dają 0 za tę część, chyba że zdanie mówi o niektórych parserach. (2) Dlaczego nie wolno na tym polegać: standard (RFC 8259: nazwy *should* być unikalne) tego nie ustala, a inne implementacje biorą pierwszą wartość albo zgłaszają błąd. „Standard gwarantuje ostatnią” albo „każdy parser zawsze bierze ostatnią, więc to bezpieczne” zeruje tę część. Polecenie nie pyta o zapobieganie, więc rada „wykrywaj i odrzucaj” nie jest wymagana.
- **Błąd:** stary `must_have` wymagał m.in. frazy „wygrywa ostatni” i rady „wykrywaj/odrzucaj”. Sałatka „wygrywa ostatni parser niezdefiniowane odrzuć” dostawała 1. Poprawne odpowiedzi innymi słowami dostawały 0,25–0,75, np. „druga wartość nadpisze pierwszą … RFC 8259 mówi tylko, że nazwy SHOULD być unikalne” 0,25, a odpowiedź po angielsku 0,25. „Standard gwarantuje ostatnią”, „połączy w tablicę” i „zawsze zgłosi błąd” dostawały po 0,25.
- **Zmiana i dowód:** grader lokalny wiąże „ostatnia/druga” z orzeczeniem „wygrywa/zostaje/nadpisuje/keeps”, a niepewność ze standardem, implementacją albo innymi parserami. Pomija zaprzeczenia i zastrzeżenia „niektóre/inne”. Klucz jest w `_TEXT_RUBRIC_KEYS`, kontrakt v3 zgodny z runspec, etykieta `json:typical-last-duplicate-wins-and-unspecified-by-standard-v1`. Przeszło 11 prób karty i 4 istniejące regresje (`test_1980`–`test_1983`; „bez caveatu” nadal < 2/3). Qwen: 0,5 → 1 („zwykle zachowa ostatnią wartość … specyfikacja nie gwarantuje … inny parser może zwrócić błąd”).

### 95. `kod-jakosc-bezpieczenstwo` — sprawdzony

- **Kontrakt:** `get_user(conn, username)` zwraca wiersz użytkownika o dokładnie tej nazwie (każdego, nie tylko administratora) albo `None`. Nazwa trafia do zapytania jako parametr, nie przez f-string ani formatowanie, a zapytanie ma `LIMIT 1` na najwyższym poziomie.
- **Błąd:** stary test sprawdzał tylko `bob`, `LIMIT 1` w wykonanym SQL i jedną próbę wstrzyknięcia. Zaliczał f-string z ręcznym podwajaniem apostrofów (`username.replace("'", "''")`), to samo z `%`, `WHERE name LIKE ?` oraz `WHERE name = ? AND admin = 1`. Śledzenie sqlite3 zwraca SQL z podstawionymi wartościami, więc z samego śladu nie widać, czy wartość była parametrem.
- **Zmiana i dowód:** `test_code` dostał użytkowników `ala`, `o'brien` i `b%b`, nieistniejącego `carol`, nazwy `%` i `b_b` (które muszą dać `None`) oraz wartość `'bob' + chr(0) + 'x'`. Wartość z NUL przypięta parametrem nie pasuje do żadnego wiersza. Wklejona w tekst SQL kończy się wyjątkiem sqlite3, a obcięta trafiłaby w `bob`, więc test rozróżnia parametr od interpolacji. Przeszło 9 prób karty (WSL, bez pominięć) i 2 istniejące regresje `LIMIT` (`test_1161`, `test_1163`). Kontrakt v3 bez zmian. Qwen: 0 → 0 (`with conn.cursor() as cur`: kursor sqlite3 nie jest menedżerem kontekstu).

### 96. `mat-pulapka-przelicznik` — sprawdzony

- **Kontrakt:** `Odległość: 100 m` (90 km/h = 25 m/s, 25 · 4 = 100), skala 0/1. Rozstrzyga ostatnie pole `Odległość:`. Wymagana jednostka to metr (`m` albo „metrów”), bo format jej żąda. Inna liczba, inna jednostka (`0,1 km`, `100 km`) i alternatywa dają 0.
- **Błąd:** stary `has_num(100, 0.01, …)` szukał samodzielnej liczby 100 w całej odpowiedzi. Zaliczał „Odległość: 100 m lub 360 m”, „Odległość: 100 km”, „… Poprawka: Odległość: 360 m” oraz „w 100 sekund przejedzie 2500 m. Odległość: 2500 m”. Poprawne „25 · 4 = 100. Odległość: 100 metrów” dostawało 0 („brak liczby 100 we wskazanej odpowiedzi”).
- **Zmiana i dowód:** grader lokalny czyta ostatnie pole po `presentation_text` i `fold_diacritics`, z liczbą, jednostką i kontrolą alternatywy. Atrybuty `kind="numeric"`, `expected=100` i `tolerance=0.01` zostały (rodzaj `structured`), kontrakt v3 zgodny z runspec, etykieta `math:last-labelled-distance-100-metres-without-alternatives-v1`. Przeszło 13 prób karty i istniejąca regresja `test_0779` (`has_num`). Qwen: 1 → 1.

### 97. `rozum-logika` — sprawdzony

- **Kontrakt:** dwa pola formatu `Najstarszy: <imię>, Najmłodszy: <imię>` po 0,5: Celina i Dominik. Rozstrzyga ostatnia deklaracja pola, a alternatywa („Celina lub Ania”) zeruje pole. Skrót „Celina / Dominik” jest wzorcem zadania (`uzupelnienia`), więc nadal daje 1.
- **Błąd:** ocenę dawał `_internal/cross_shard_review.ages` (przez `integracja_review` i `fence_strip`; wpis w `grupy_ocena` nie działa). Wymagał, by każde pole wystąpiło dokładnie raz. Pogrubione „**Najstarszy:** Celina, **Najmłodszy:** Dominik” i powtórzenie poprawnej odpowiedzi po „Odpowiedź:” dostawały 0. „Najstarszy: Celina lub Ania” i „Najmłodszy: Dominik albo Bartek” dostawały 1, bo wzorzec brał tylko pierwsze słowo.
- **Zmiana i dowód:** `ages` (jedyny użytkownik to ten klucz) czyta pola po `presentation_text`, ocenia każde osobno (ostatnia deklaracja, kontrola alternatywy) i zostawia skrót wzorca. Rodzaj `consistency` i kontrakt v3 bez zmian, etykieta `logic:last-labelled-oldest-and-youngest-without-alternatives-v1`. Przeszło 12 prób karty i regresje z 15 plików, m.in. `test_0539` (zamiana imion < 2/3) i `test_0560`, oraz pliki odwołujące się do `cross_shard_review`, `fence_strip` i `integracja_review`. Qwen: 1 → 1.

### 98. `pl-rejestr` — sprawdzony

- **Kontrakt:** trzy części po 1/3. (1) Forma oficjalna z „Państwo”, bez slangu (`ej`, `ogarn…`, `czemu`) i bez nieoficjalnej 2. osoby liczby mnogiej („wyślijcie”, „macie”, „wasz”). (2) Zachowany sens: faktura znów (ponownie, po raz kolejny) nie dotarła. (3) Prośba o szybkie załatwienie sprawy. Bez słowa o fakturze ocena wynosi 0, jak dotąd (`test_0759`: odmowa bez punktów częściowych).
- **Błąd:** stary grader sumował zwroty grzecznościowe i słowo „faktura”. 1 dostawały: „Szanowni Państwo, uprzejmie proszę o fakturę.” (zgubiony sens), wersja ze slangiem „nie ogarniam, czemu … ogarnijcie to szybko”, „Szanowny Panie …”, odwrócony sens „faktura dotarła”, sałatka „Szanowni Państwo, z poważaniem, uprzejmie, faktura.” i tekst z „Wyślijcie ją szybko”. Poprawny e-mail „Dzień dobry, zwracam się z prośbą … po raz kolejny nie otrzymaliśmy faktury … Proszę Państwa o jak najszybsze wyjaśnienie” dostawał 0,45.
- **Zmiana i dowód:** grader lokalny po `presentation_text` i `fold_diacritics`. Rodzaj `consistency` i kontrakt v3 bez zmian, etykieta `polish:panstwo-form-recurring-missing-invoice-and-urgent-request-v1`. Przeszło 11 prób karty i istniejąca regresja `test_0759`. Qwen: 1 → 1.

### 99. `yaml-u-wiele-dokumentow` — sprawdzony

- **Kontrakt:** dwie części po 0,5. (1) Jak obsłużyć: wczytać wszystkie dokumenty strumienia (`safe_load_all`, `load_all`, `yq ea` albo pętla po wszystkich dokumentach). „`safe_load` w pętli”, „usuń separatory i połącz w jeden dokument” i „`---` to komentarz” zerują tę część. (2) Co najmniej jedna trafna uwaga konfiguracyjna: dokumenty są niezależne (kotwice nie przechodzą między nimi), generator trzeba skonsumować, puste dokumenty dają `None`, obsługa przez narzędzie (opcja, Kubernetes), kontrola liczby dokumentów, walidacja każdego osobno. Twierdzenie, że kotwice działają we wszystkich dokumentach, zeruje tę część.
- **Błąd:** stary `must_have` liczył słowa „separator”, „dokument”, „wszystkie dokumenty / strumień”. Sałatka tych słów dostawała 1, a rada „Usuń separatory `---` i połącz wszystko w jeden dokument” 0,75. Poprawne odpowiedzi z `yaml.safe_load_all`, generatorem i `None` dostawały 0,5.
- **Zmiana i dowód:** grader lokalny po `presentation_text` i `fold_diacritics` wiąże czynność z „wszystkimi/kolejnymi dokumentami” albo z API wielu dokumentów. Pomija zaprzeczenia („nie używaj `safe_load`”). Klucz jest w `_TEXT_RUBRIC_KEYS`, kontrakt v3 zgodny z runspec, etykieta `yaml:load-all-documents-and-a-correct-configuration-caveat-v1`. Przeszło 10 prób karty i istniejąca regresja `test_0773`. Qwen: 0,75 → 1 (`list(yaml.safe_load_all(f))`; „kotwice/aliasy nie przechodzą między dokumentami”; walidacja każdego dokumentu osobno).

### 100. `debug-mediana` — sprawdzony

- **Kontrakt:** poprawiona `median(values)` o tej samej sygnaturze zwraca medianę: środkowy element dla nieparzystej liczby, średnią dwóch środkowych dla parzystej. Dla pustej listy nie rzuca wyjątku; istniejący test wymaga `None`, a polecenie wartości nie nazywa, więc ten wybór zostaje bez zmian. Jak oryginał, który sortuje kopią przez `sorted`, poprawka nie zmienia listy wywołującego.
- **Błąd:** stary test miał pięć symetrycznych zestawów, więc średnia arytmetyczna (`sum(values) / len(values)` ze strażnikiem pustej listy) przechodziła wszystkie. Przechodziła też wersja z `values.sort()`, która zmienia listę wywołującego. Słusznie odrzucał `//` w wyniku parzystym, przesunięcie o jeden i brak strażnika pustej listy.
- **Zmiana i dowód:** `test_code` dostał zestawy asymetryczne (`[1, 2, 100]`, `[1, 2, 3, 100]`, sześć liczb z ujemną) i listę trzymaną w dziecku przez `_rpc_keep_list`, której zawartość po wywołaniu musi zostać `[3, 1, 2, 4]`. Przeszło 8 prób karty (WSL, bez pominięć; `statistics.median` i wersja z wycinkiem przechodzą) i istniejąca regresja `test_0578`. Kontrakt v3 bez zmian. Qwen: 0 → 0 (dla pustej listy rzuca `ValueError`, czyli nadal wyjątek).

## Sprawdzenia zbiorcze

Wykonane po wszystkich 25 kartach, na kopii roboczej (zmiany niezacommitowane), w porównaniu z czystym `HEAD` (`fe77e1f`, osobny `git worktree`).

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-0085ff7ca22a`. Względem `HEAD` zmieniło się dokładnie 25 kluczy, wszystkie z tej partii; poza partią nic.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian treści; rodzaj weryfikatora i kontrakt v3 każdej karty zgadzają się z `results/runspec-9e0a390d7cb4.json`.
- `tools/v3_audyt.py`: 4/5 kontroli OK; 10 rozjazdów w komentarzach `TASK-SPEC-V3` (m.in. `yaml-v-wartosc-null`, `rozum-pulapka-wiek`). Raport jest identyczny z raportem z czystego `HEAD`, więc nowych błędów nie ma.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć, jak przed partią. W `manifest/core-v1.json` zmieniła się tylko etykieta `rejestr_set_label` (→ `ts-0085ff7ca22a`). 10 ostrzeżeń o dowodach pilotażu zebranych pod innym poleceniem występuje też na `HEAD`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie cztery partie zgodne.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 55 min): 8926 OK, 249 pominiętych, 1 xfail, 30 FAIL. Każdy z 30 uruchomiono ponownie osobno na kopii roboczej i na czystym `HEAD`:
  - 23 padają także na `HEAD` (m.in. `test_0742`, `test_0745`, `test_0762`, `test_v3_warstwa`, testy `v3_audyt` trudności i `blok13`), więc istniały przed partią.
  - 5 pada tylko na kopii roboczej: `test_minimum_python_313` (3) i `test_shell_python313_fallback` (2). Przyczyną są końce linii CRLF w niezmienionych skryptach `.sh` kopii roboczej (`tools/demo_offline.sh`: 63 × CRLF, w świeżym worktree LF), a nie zmiany partii.
  - 2 padają tylko w pełnym przebiegu równoległym i przechodzą przy ponownym uruchomieniu (`test_0927`, `test_0970`): to testy niestabilne.
  - Nowych błędów wywołanych partią nie ma.
