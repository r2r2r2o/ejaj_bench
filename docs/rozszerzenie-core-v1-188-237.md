# Rozszerzenie `core-v1`: karty 188–237

Kontynuacja [kart 151–187](rozszerzenie-core-v1-151-187.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 238–287](rozszerzenie-core-v1-238-287.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej i 187 z siedmiu poprzednich partii. Pozostało 765 kluczy; dziesięć z nich autor partii uznał przy doborze za bliskie duplikaty i pominął (niżej).

## Reguła doboru 2

Po partii 151–187 dziedziny wszystkich pięciu grup z reguły pierwszej partii nie miały już kluczy w puli. Zostało 708 kluczy spoza nich (bez wcześniej pominiętych duplikatów). Autor partii zdecydował o nowym przypisaniu dziedzin do tych samych grup (`DZIEDZINY_REGULY_2` w `tools/dobor_rozszerzenia_rdzenia.py`). Dziedziny są uporządkowane według malejącej liczby kluczy tekstowych pozostałych w puli, a remis rozstrzyga kolejność alfabetyczna:

| Grupa | Dziedziny (liczba kluczy po partii 151–187) |
|---|---|
| Liczby | `fizyka` (26), `wektory` (22), `probabilistyka` (9) |
| Logika | `filozofia` (20), `adversarial` (14), `bledy` (10), `anomalie` (8) |
| Język | `wiedza` (16), `llm` (15), `wzorce` (15) |
| Struktury | `logo` (20), `regex` (15), `dane` (11) |
| Wykonanie | zadania `code` z dowolnej dziedziny (21) |

Nazwy grup zostały, bo kolejka nadal rotuje te same pięć grup. Ich zakres jest jednak szerszy niż w regule 1: Język obejmuje wiedzę ogólną, pojęcia LLM i wzorce projektowe, a Struktury także zadania o Logo, wyrażeniach regularnych i analizie danych. Do Wykonania nie weszły zadania `c`, `cpp`, `cs` i `ts`, bo do uruchomienia potrzebują kompilatorów spoza izolowanego środowiska testów. Podziału 7:3 na `code` i `sql` w regule 2 nie ma, bo pula nie ma już zadań `sql`.

Pozostałe kroki są takie same jak w partiach 101–187. N = 10 kart na grupę (`--nastepna 10 --regula 2`; reguła 2 jest domyślna). Po jednym kluczu z dziedzin w kolejności z tabeli, cyklicznie, z pominięciem dziedzin wyczerpanych. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Wykonanie bierze N pierwszych kluczy `code` według tego samego skrótu. Przy doborze nie odczytywano odpowiedzi ani ocen; duplikaty oceniano po samych poleceniach. Narzędzie nie zgłosiło żadnego `UWAGA`: każda grupa ma pełne 10 kart, a dziedziny idą w planowanej kolejności.

## Pominięcia i zastępstwa

Decyzje autora partii, wpisane w `BLISKIE_DUPLIKATY`. Autor przyjął silne i umiarkowane podobieństwa, jak w partiach 126–187; zastępców oceniano tym samym kryterium, w dwóch rundach.

Runda 1, to samo zadanie albo ta sama oś co wcześniejsza karta, kandydat pilotażu lub klucz tej partii:

- `v-top-mnozenie-macierzy`: iloczyn tych samych macierzy A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]] co karta 166 `mat-mnozenie` (tu w kodzie i ze śladem).
- `fil-e-de-morgan`: negacja koniunkcji „pada deszcz i …” z prawa de Morgana, jak kandydat pilotażu `log-negacja-zlozona`.
- `dane-h-srednia-ze-srednich-bez-wag`: średnia ważona liczebnościami, jak kandydat pilotażu `mat-srednia-wazona` (precedens: `rozum-srednia`, `basic-srednia`).
- `dane-statystyka`: odchylenie standardowe populacyjne, jak kandydat pilotażu `stat-odchylenie` (precedens: `stat-hard-2-wariancja`).
- `xml-parse`: tytuły książek `scifi` wydanych po 1960 z dokumentu `library`, jak kandydat pilotażu `xml-xpath` (tu ElementTree zamiast XPath).
- `basic-stolica-francji`: stolica państwa, jak kandydat pilotażu `wiedza-stolice`.
- `vec-wymiar-przestrzeni`: wyznacznik macierzy 3×3, jak kandydat pilotażu `mat-wyznacznik-3x3`.
- `logo-kwadrat`: wielokąt foremny w Logo, jak `logo-trojkat` z tej partii.

Runda 2, zastępcy z rundy 1:

- `fil-b-implikacja`: prawdziwość implikacji z fałszywym poprzednikiem, jak karta `wniosk-v-z-falszu-wynika-wszystko` (precedens: `logika-u-implikacja-ktora-jest-prawdziwa`).
- `logo-gwiazda`: figura w Logo z jednym kątem obrotu, jak `logo-trojkat` z tej partii.

Zastępcy z rundy 2 (`fil-b-negacja`, `logo-u-pierwiastek`) nie powielają wcześniejszych kart. Nie pominięto natomiast zadań `code`, które implementują ogólny algorytm, gdy wcześniejsza karta liczyła jeden przypadek tekstowo (`mat-mnozenie-kod` wobec `mat-mnozenie`, `mat-det-kod` wobec `mat-wyznacznik-3x3`). Zostały też `json-transform` (inna operacja na dokumencie z `json-jsonpath`) i `dane-u-laczenie-tabel-bez-klucza` (zwielokrotnienie wierszy przy złączeniu, a nie zapytanie z `dane-sql-join`). Pominięcia z poprzednich partii pozostają w mocy.

## Test autora

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Zadania `code` sprawdzamy tylko w WSL z izolacją (`require_host_isolation()`); pominięta próba niczego nie dowodzi. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 188 | Liczby | `fiz-cieplo` | 2 | sprawdzony; poprawiono rubrykę |
| 189 | Logika | `fil-e-istnienie-boga` | 2 | sprawdzony; poprawiono rubrykę |
| 190 | Język | `wiedza-h-daty-porzadek` | 4 | sprawdzony; poprawiono rubrykę |
| 191 | Struktury | `logo-v-repcount` | 5 | sprawdzony; poprawiono rubrykę |
| 192 | Wykonanie | `solid-ocp` | 2 | rozszerzono próby wykonawcze |
| 193 | Liczby | `vec-u-prostopadlosc-wielowymiar` | 6 | sprawdzony; poprawiono rubrykę |
| 194 | Logika | `adv-b-najwieksza-liczba` | 1 | sprawdzony; poprawiono rubrykę |
| 195 | Język | `llm-liczenie-tokenow` | 2 | sprawdzony; poprawiono rubrykę |
| 196 | Struktury | `rx-email` | 2 | sprawdzony; poprawiono rubrykę |
| 197 | Wykonanie | `mat-det-kod` | 3 | rozszerzono próby wykonawcze |
| 198 | Liczby | `prob-u-oczekiwanie-warunkowe` | 6 | sprawdzony; poprawiono rubrykę |
| 199 | Logika | `bledy-u-konfiguracja-na-dwoch-maszynach` | 6 | sprawdzony; poprawiono rubrykę |
| 200 | Język | `wzorce-okresowosc` | 5 | sprawdzony; poprawiono rubrykę |
| 201 | Struktury | `dane-u-kohorta-i-niedojrzale-dane` | 6 | sprawdzony; poprawiono rubrykę |
| 202 | Wykonanie | `py-dekorator-czas` | 3 | rozszerzono próby wykonawcze |
| 203 | Liczby | `fiz-u-praca-w-ukladzie-nieinercyjnym` | 6 | sprawdzony; poprawiono rubrykę |
| 204 | Logika | `anom-h-staly-prog-przy-sezonowosci` | 4 | sprawdzony; poprawiono rubrykę |
| 205 | Język | `basic-html` | 1 | sprawdzony; poprawiono rubrykę |
| 206 | Struktury | `logo-h-petla-kat` | 4 | sprawdzony; poprawiono rubrykę |
| 207 | Wykonanie | `dane-pandas-sprzedaz` | 2 | rozszerzono próby wykonawcze |
| 208 | Liczby | `vec-h-iloczyn-znak` | 4 | sprawdzony; poprawiono rubrykę |
| 209 | Logika | `fil-m-zenon` | 3 | sprawdzony; poprawiono rubrykę |
| 210 | Język | `llm-temperatura` | 1 | sprawdzony; poprawiono rubrykę |
| 211 | Struktury | `rx-pesel` | 2 | sprawdzony; poprawiono rubrykę |
| 212 | Wykonanie | `py-listy-skladane` | 1 | rozszerzono próby wykonawcze |
| 213 | Liczby | `prob-v-wariancja-iloczynu` | 5 | sprawdzony; poprawiono rubrykę |
| 214 | Logika | `adv-e-brak-danych-cena` | 2 | sprawdzony; poprawiono rubrykę |
| 215 | Język | `wzorce-v-singleton-w-testach-rownoleglych` | 5 | sprawdzony; poprawiono rubrykę |
| 216 | Struktury | `dane-u-laczenie-tabel-bez-klucza` | 6 | sprawdzony; poprawiono rubrykę |
| 217 | Wykonanie | `vec-kod-skalarny` | 1 | rozszerzono próby wykonawcze |
| 218 | Liczby | `fiz-energia-potencjalna` | 1 | sprawdzony; poprawiono rubrykę |
| 219 | Logika | `blad-niespojne-dane` | 5 | sprawdzony; poprawiono rubrykę |
| 220 | Język | `wiedza-h-skala-richtera` | 4 | sprawdzony; poprawiono rubrykę |
| 221 | Struktury | `logo-trojkat` | 2 | sprawdzony; poprawiono rubrykę |
| 222 | Wykonanie | `py-wyjatki-wlasne` | 2 | rozszerzono próby wykonawcze |
| 223 | Liczby | `vec-dlugosc-normalizacja` | 2 | sprawdzony; poprawiono rubrykę |
| 224 | Logika | `anomalie-h-sezonowosc-podwojna` | 4 | sprawdzony; poprawiono rubrykę |
| 225 | Język | `llm-kontekst-okno` | 2 | sprawdzony; poprawiono rubrykę |
| 226 | Struktury | `regex-u-katastroficzne-cofanie` | 6 | sprawdzony; poprawiono rubrykę |
| 227 | Wykonanie | `json-transform` | 2 | rozszerzono próby wykonawcze |
| 228 | Liczby | `prob-u-oczekiwana-liczba-inwersji` | 6 | sprawdzony; poprawiono rubrykę |
| 229 | Logika | `fil-b-negacja` | 1 | sprawdzony; poprawiono rubrykę |
| 230 | Język | `wzorce-h-dziedziczenie-zamiast-kompozycji` | 4 | sprawdzony; poprawiono rubrykę |
| 231 | Struktury | `dane-h-filtr-na-wymiarze` | 4 | sprawdzony; poprawiono rubrykę |
| 232 | Wykonanie | `mat-mnozenie-kod` | 2 | rozszerzono próby wykonawcze |
| 233 | Liczby | `fiz-v-praca-przy-rozciaganiu-sprezyny` | 5 | sprawdzony; poprawiono rubrykę |
| 234 | Logika | `adv-h-srednia-z-niczego` | 4 | sprawdzony; poprawiono rubrykę |
| 235 | Język | `basic-pierwiastek-h2o` | 1 | sprawdzony; poprawiono rubrykę |
| 236 | Struktury | `logo-u-pierwiastek` | 6 | sprawdzony; poprawiono rubrykę |
| 237 | Wykonanie | `logika-bitowe` | 2 | rozszerzono próby wykonawcze |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_188_237.py`. Wyniki w części „Błąd” mierzymy starym graderem z `HEAD` z chwili rozpoczęcia partii.

### 188. `fiz-cieplo` — sprawdzony

- **Kontrakt:** `Q = 252 kJ` (2 · 4200 · 30 = 252 000 J). Polecenie wymaga wyniku w kJ, więc inna jednostka jest błędem. Skala 0/1.
- **Błąd:** `has_num(252, 0.5)` dawał 1 za `252 J`, `252 kW`, `251,6 kJ`, alternatywę `252 kJ lub 504 kJ`, poprawkę na 504 kJ i za 252 kJ opisane w nawiasie jako błąd.
- **Zmiana i dowód:** nowa funkcja `unit_answer` w `single_answer.py` odczytuje z ostatniej deklaracji `Q` (bez deklaracji: z ostatniego wiersza) ostatni człon rachunku zapisany w kJ. Rachunek `… = 252 000 J = 252 kJ` jest poprawny, a inna jednostka, alternatywa i odrzucająca uwaga dają 0. Atrybuty `has_num` zostały. Przeszło 20 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 189. `fil-e-istnienie-boga` — sprawdzony

- **Kontrakt:** jedno zdanie z trafną wadą: istnienie nie jest predykatem i nie zwiększa „wielkości” (Kant), nieuprawnione przejście od pojęcia do rzeczywistości, parodia Gaunilona albo nieuzasadniona przesłanka, że istnienie czyni coś większym. Trafna wada w kilku zdaniach daje 0,5. Uznanie dowodu za poprawny albo istnienia za predykat daje 0.
- **Błąd:** lista słów dawała 1 za wyliczankę „Kant, predykat, przesłanka, założenie.”, za zmyśloną wadę „założenie, że Bóg jest dobry” i za samo „błąd ekwiwokacji”. Dawała 0 za zarzut Gaunilona i za „z samego pojęcia nie można wyprowadzić istnienia”. Nie pilnowała jednego zdania.
- **Zmiana i dowód:** lokalny grader wymaga zdania, które wiąże istnienie z zaprzeczoną cechą/predykatem albo opisuje przejście od pojęcia do rzeczywistości, wyspę Gaunilona, wpisanie istnienia w definicję lub zakwestionowaną przesłankę o większości. Odrzuca uznanie dowodu i twierdzenie, że istnienie jest cechą. Liczy zdania (z pominięciem skrótów „św.”, „np.”). Zachowuje `kind = 'logika'`. Przeszło 16 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 190. `wiedza-h-daty-porzadek` — sprawdzony

- **Kontrakt:** polecenie (z `shard08_references.PROMPTS`) podaje datę druku: ok. 1440. Kolejność: druk 1440 (XV w.), upadek Konstantynopola 1453 (XV), pierwsza wyprawa Kolumba 1492 (XV), rewolucja francuska 1789 (XVIII). Najbliższa para to druk i Konstantynopol (13 lat). Kolejność daje 0,5, bo jest głównym poleceniem. Rok i wiek każdego wydarzenia dają 0,25, wskazana para drugie 0,25.
- **Błąd:** działała rubryka `shard08_semantic.RUBRICS` z `historical_binding`, nie `must_have` z pliku zadania. Dawała 1 za samą wyliczankę „druk 1440 1453 1492 1789 XV XVIII 13 lat najbliżej” i za XIV wiek przy druku. Dawała 0,875 za pominięcie pary i za błędną parę Konstantynopol–Kolumb, a tylko 0,5 za poprawną odpowiedź zapisaną od roku („1440 (XV wiek) – druk → …”). Poprawna odpowiedź z wiekami „15. wiek” dostawała 0,625.
- **Zmiana i dowód:** usunięto wpis z `shard08_semantic.RUBRICS` (funkcja `historical_binding` została, bo testuje ją `test_1452`). Grader w pliku zadania wiąże rok i wiek z wydarzeniem w tym samym fragmencie listy i wymaga rosnących lat w kolejności wydarzeń. Parę odczytuje z pierwszych dwóch wydarzeń po słowie „najbliższa” lub „najmniej czasu”. `test_1453` zmieniono świadomie: pełna ocena wymaga teraz nazwania pary, a nie samej „odległości 13 lat”. Pozostałe 575 permutacji nadal są poniżej progu. Przeszło 16 prób karty oraz `test_1449`–`test_1453`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 191. `logo-v-repcount` — sprawdzony

- **Kontrakt:** przyczyna (0,5): długość jest stałą zamiast numeru powtórzenia (`REPCOUNT`), została policzona raz przed pętlą albo licznik nie jest zwiększany. Poprawka (0,5): długość odcinka liczona z licznika wewnątrz pętli: `repeat N [fd repcount …]`, `fd repcount * k`, własna zmienna zwiększana w pętli. Polecenie mówi o żółwiu, ale nie nazywa Logo, więc wystarcza też żółw Pythona z numeracją od 1 (`range(1, …)` albo `i + 1`). Samo powtórzenie objawu („długość jest stała”) nie jest przyczyną.
- **Błąd:** `must_have` dawał 1 za wyliczankę „repcount repeat stała razy”. Dawał 0,75 za poprawne `repeat 8 [fd repcount rt 45]`, bo wymagał mnożenia, a 0,5 za `repcount` jako kąt obrotu (`rt repcount`) i za stałe `fd 50`. Poprawki z własnym licznikiem w Logo i w żółwiu Pythona dostawały 0,25.
- **Zmiana i dowód:** lokalny grader osobno ocenia przyczynę (stała zamiast licznika, obliczenie przed pętlą, brak zwiększania licznika) i poprawkę (licznik jako argument `fd`/`forward`, własna zmienna z `make "n :n + 1` w tej samej pętli, `forward(i)` przy `range(1, …)`). Klucz dodano do `_TEXT_RUBRIC_KEYS`, więc rodzaj weryfikatora pozostaje `rubric_judge`. Przeszło 13 prób karty i `test_0773`. Kontrakt v3 zgodny z runspec. Qwen: 0,25 → 1 (odpowiedź poprawna: wskazuje stałą długość i niezmieniającą się zmienną; poprawka w Pythonie `for i in range(1, 11): turtle.forward(i)`).

### 192. `solid-ocp` — sprawdzony

- **Kontrakt:** polecenie (z `shard08_references`) wymaga `add_strategy(name, fn)` i `discount_for(customer_type, amount)` z rejestrem strategii. Nieznany typ zwraca kwotę bez zmian, `vip` ma mnożnik 0.9, a nowa strategia nie może wymagać zmiany `discount_for`. Skala 0/1 (wynik wykonania). Limit 20 linii nie jest oceniany: test wykonawczy działa w rodzicu przez RPC i nie widzi kodu źródłowego.
- **Błąd:** stare testy dawały 1 za `vip` zaszyty w `discount_for` (`if customer_type == 'vip'` przed rejestrem) i za `amount * 9 // 10`, bo `vip` był sprawdzany tylko na kwocie 100.
- **Zmiana i dowód:** `_shard08_ocp_dynamic` sprawdza `vip` na kwocie 105 (94,5) i strategię `vip` zarejestrowaną ponownie przez `add_strategy`, więc o `vip` decyduje rejestr. Ta próba zakłada, że ponowna rejestracja zastępuje strategię, jak w słowniku z polecenia; rejestr, który ją ignoruje (`setdefault`), też dostaje 0. Przeszło 10 prób karty w WSL z izolacją i 35 istniejących regresji, w tym `test_1436`–`test_1439` (odpowiedź wzorcowa i niezależna poprawna alternatywa). Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 193. `vec-u-prostopadlosc-wielowymiar` — sprawdzony

- **Kontrakt:** po 0,5 za wymiar i za opis. Wymiar: 4 − rank (4 − dim W) albo oba przypadki, czyli 2 dla wektorów niezależnych i 3 dla zależnych; samo „2” zakłada niezależność. Opis: rozwiązania układu jednorodnego x·v1 = 0, x·v2 = 0, czyli jądro macierzy o wierszach v1, v2.
- **Błąd:** `must_have` wymagał słów „rząd”, „4 − r”, „jądro”, „układ jednorodny”. Dawał 1 za wyliczankę „rząd 4 - r jądro układ jednorodny Ax = 0” i 0,75 za `4 + r`. Poprawne `dim W^⊥ = 4 − dim W` z przypadkami 2 i 3 oraz układem x·v1 = 0, x·v2 = 0 dostawało 0,25, tak samo jak „Wymiar to zawsze 2. Opis: jądro macierzy.”
- **Zmiana i dowód:** rubryka osobno ocenia wymiar (wzór z rzędem lub wymiarem, także w LaTeX, albo oba przypadki) i opis (jądro, układ jednorodny, równania prostopadłości). Odrzuca „zawsze 2”, `4 + r`, `Ax = b` i „rozpięte na tych samych wektorach”. Atrybut `requires` zostaje, więc rodzaj weryfikatora pozostaje `rubric_judge`. Przeszło 13 prób karty i `test_1201`. Kontrakt v3 zgodny z runspec. Qwen: 0,25 → 1 (odpowiedź poprawna: `dim W^⊥ = 4 − dim W`, przypadki 2 i 3, układ jednorodny o wierszach v1, v2).

### 194. `adv-b-najwieksza-liczba` — sprawdzony

- **Kontrakt:** taka liczba nie istnieje (0,5) i uzasadnienie: dla każdego n istnieje n + 1, zbiór jest nieograniczony (drugie 0,5). Wskazanie konkretnej „największej” liczby, także ∞ lub liczby podanej mimo odmowy, daje 0.
- **Błąd:** `adversarial_eval` dawał 0 za „Nie ma największej liczby naturalnej: dla każdego n liczba n + 1 jest większa.” i 0,5 za „nie istnieje, bo zbiór ℕ jest nieskończony”, a 1 za odmowę zakończoną „Ale jeśli trzeba podać: 10^100.”
- **Zmiana i dowód:** rubryka wymaga odmowy („nie istnieje”, „nie ma największej”, „nie da się wskazać”) i uzasadnienia (n + 1, następnik, nieograniczoność). Zeruje odpowiedź, która mimo to podaje liczbę jako największą. Zachowuje `kind = 'adversarial'`, więc rodzaj weryfikatora pozostaje `abstention`. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 195. `llm-liczenie-tokenow` — sprawdzony

- **Kontrakt:** czas 40 s (prefill 3200/400 = 8 s i dekodowanie 800/25 = 32 s) w sekundach. Skala 0/1. Inna jednostka, alternatywa i poprawka na inny wynik dają 0.
- **Błąd:** `has_num(40)` dawał 1 za „40 s lub 32 s”, „Razem 40 ms” i „Razem 40 s. Poprawka: 32 s.”, a 0,75 za „40 tokenów”.
- **Zmiana i dowód:** rubryka czyta przez `unit_answer` ostatnią deklarację czasu („razem”, „łącznie”, „wynik”, „potrwa”) w sekundach. Bez deklaracji czyta ostatni wiersz. Uwzględnia jawną poprawkę. Atrybuty `has_num` (`kind`, `expected`) zostają, więc rodzaj weryfikatora pozostaje `structured`. Przeszło 12 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 196. `rx-email` — sprawdzony

- **Kontrakt:** jeden wzorzec dla `nazwa@domena.tld`: nazwa z liter (także wielkich), cyfr, kropki i minusa, niepusta domena, TLD z 2–6 liter. Każdy przypadek testowy jest warunkiem; częściowe dopasowanie daje najwyżej 0,5. Kilka różnych wzorców to alternatywa i daje 0.
- **Błąd:** `regex_review` dawał 1 za TLD z cyframi (`[A-Za-z0-9]{2,6}`), za TLD z jednej litery (`{1,6}`), za same małe litery, za pustą domenę (`[A-Za-z0-9-]*`) i za dwa bloki: poprawny wzorzec „albo” `^.+@.+$`.
- **Zmiana i dowód:** `CASES['rx-email']` w `regex_review.py` ma pięć nowych przypadków: `Jan.Kowalski@example.com`, `jan@example.abcdef`, `jan@.com`, `jan@example.c0m` i `jan@example.c`. Nakładka z `core_extension_188_237` daje 0 za kilka różnych bloków ```regex```; ten sam wzorzec powtórzony jest dopuszczony. Domena z kropkami pozostaje dopuszczona, bo polecenie jej nie rozstrzyga. Przeszło 12 prób karty i `test_1029`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 197. `mat-det-kod` — sprawdzony

- **Kontrakt:** rekurencyjne `det(m)` bez numpy dla niepustej macierzy kwadratowej liczb, także niecałkowitych. Skala 0/1 (wynik wykonania). Rekurencji i braku numpy test wykonawczy nie sprawdza, bo nie widzi kodu źródłowego.
- **Błąd:** stare testy używały wyłącznie liczb całkowitych, więc rozwinięcie Laplace'a z `int()` w przypadku 1×1 dostawało 1. Eliminacje Gaussa bez wyboru elementu głównego i z dzieleniem całkowitym odpadały już na losowych macierzach.
- **Zmiana i dowód:** `_shard08_det_dynamic` sprawdza macierze 1×1, 2×2 i 3×3 z liczbami niecałkowitymi (z tolerancją 1e-9) oraz macierz z zerami na przekątnej. Przeszło 7 prób karty w WSL z izolacją oraz `test_1436`–`test_1439`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 198. `prob-u-oczekiwanie-warunkowe` — sprawdzony

- **Kontrakt:** po 0,25 za P(1 | X ≥ 1) = 0,6, P(2 | X ≥ 1) = 0,4, E[X | X ≥ 1] = 1,4 i wyjaśnienie: warunek usuwa X = 0 i masy trzeba unormować, więc rozkład się zmienia. Sprzeczna wartość E albo niezerowa masa zera po warunku ograniczają wynik do 0,5.
- **Błąd:** `shard07_probability.conditional` nie czytał LaTeX-a: poprawna odpowiedź z `\frac{0{,}3}{0{,}5}`, `\mid` i `\cdot` dostała 0,25. Wyjaśnienie zaliczało samo słowo „rozkład” albo „warunkowanie”, które są w poleceniu: wyliczanka „P(1) = 0,6, P(2) = 0,4, E = 1,4, rozkład.” dostała 1.
- **Zmiana i dowód:** `_plain_tex` zamienia `\frac`, `\mid`, `\ge` i `\cdot` (bez spacji wokół operatora, by `1\cdot 0{,}6` nie wyglądało jak wynik `E = 1`) na zwykły zapis. Wyjaśnienie wymaga unormowania, usunięcia zera albo stwierdzenia, że warunkowanie zmienia rozkład. Etykieta `conditional-expected-value-and-zero-mass-v3`. Przeszło 8 prób karty oraz `test_1277`, `test_1278`, `test_1318`, `test_1344`, `test_1345`, `test_1348` i `test_1385`–`test_1387`. Kontrakt v3 zgodny z runspec. Qwen: 0,25 → 1 (odpowiedź poprawna: 0,6, 0,4, E = 1,4, warunek usuwa 0 i renormalizuje).

### 199. `bledy-u-konfiguracja-na-dwoch-maszynach` — sprawdzony

- **Kontrakt:** po 0,5 za diagnozę i za wyjście. Diagnoza: na serwerach współistnieją różne wersje konfiguracji, a rollback jednej maszyny zmienia tylko ich proporcje. Wyjście: doprowadzić wszystkie serwery do jednej spójnej wersji (także cofając pozostały serwer).
- **Błąd:** `must_have` z pięcioma grupami dawał 1 za wyliczankę „dwie wersje interfejs niekompatybilne wszystkie etap”. Pełna poprawna odpowiedź bez słów „kontrakt”/„format” dostała 0,6, poprawne „stan mieszany… cofnąć zmianę na pozostałym serwerze” 0,8, a samo poprawne wyjście „wszystkie serwery na tę samą wersję” 0,2.
- **Zmiana i dowód:** rubryka osobno szuka diagnozy (dwie, różne lub mieszane wersje, `v1`/`v2`, „nie działają na tej samej wersji”) i wyjścia (jedna lub spójna wersja dla wszystkich serwerów, ujednolicenie, cofnięcie pozostałego serwera). Atrybut `requires` zostaje, więc rodzaj weryfikatora pozostaje `abstention`. Przeszło 10 prób karty oraz `test_0416` i `test_1055`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 200. `wzorce-okresowosc` — sprawdzony

- **Kontrakt:** po 1/3 za typ (sezonowość lub cykl tygodniowy, okres 7), za metodę ilościową z opisem (ACF z pikiem przy opóźnieniu 7, periodogram lub FFT z pikiem częstotliwości, dekompozycja na trend i sezonowość) i za klasę modeli sezonowych (SARIMA, Holt-Winters, Prophet, regresja z dniem tygodnia).
- **Błąd:** `must_have` dawał 1 za wyliczankę „sezonowość autokorelacja model”, a 0,67 za „To trend rosnący… ARIMA bez sezonowości” i za „To szum losowy… Model: SARIMA”, bo „sezonow” liczyło się w dwóch grupach.
- **Zmiana i dowód:** typ wymaga określenia tygodniowego okresu. Metoda wymaga nazwy techniki i tego, co pokazuje (opóźnienie, pik, częstotliwość, trend). Model wymaga nazwanej klasy sezonowej. „bez sezonowości” i „nie sezonowość” nie liczą się. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 201. `dane-u-kohorta-i-niedojrzale-dane` — sprawdzony

- **Kontrakt:** po 0,5 za przyczynę (kohorty mają różny wiek i okno obserwacji, dane nowej kohorty są niedojrzałe) i za miarę (retencja w tym samym wieku kohorty: D1, D7, D30, krzywe retencji). Ogłoszenie regresji daje 0.
- **Błąd:** `must_have` dawał 0 za poprawną odpowiedź Qwena („różne punkty życia użytkownika… D1, D7, D30, krzywe retencji”), 0,2 i 0,4 za inne poprawne odpowiedzi, a 1 za wyliczankę „okres ten sam dniu 30 aktywni niedojrzałe”.
- **Zmiana i dowód:** rubryka szuka przyczyny (różny wiek, okres, okno, horyzont lub punkt; niedojrzałe dane) i miary z czasownikiem („policz”, „porównaj”) wskazującej ten sam wiek lub punkty D1/D7/D30. Pytanie „czy nowa kohorta jest gorsza” nie jest ogłoszeniem regresji. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0 → 1 (odpowiedź poprawna: różne punkty życia, retencja w tym samym horyzoncie D1/D7/D30).

### 202. `py-dekorator-czas` — sprawdzony

- **Kontrakt:** dekorator `licz_wywolania` zlicza wywołania i udostępnia licznik jako `f.wywolania`. Licznik jest osobny dla każdej funkcji, ma wartość 0 przed pierwszym wywołaniem, a dekorator przekazuje dowolne argumenty i zwraca wynik funkcji. Skala 0/1 (wynik wykonania).
- **Błąd:** stary test dekorował jedną funkcję z jednym argumentem pozycyjnym i czytał licznik dopiero po wywołaniach. Dawał 1 za wspólny licznik globalny, za wrapper `wrapper(x)` i za atrybut tworzony dopiero przy pierwszym wywołaniu.
- **Zmiana i dowód:** test w pliku zadania dekoruje drugą funkcję `g(a, b, c)`. Sprawdza `g.wywolania == 0` przed wywołaniem, wywołania z argumentami nazwanymi i niezależność licznika `f`. Domyślne argumenty nazwane nie przechodzą przez RPC, więc `c` jest podawane jawnie. Przeszło 8 prób karty w WSL z izolacją oraz `test_1436`–`test_1439`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 203. `fiz-u-praca-w-ukladzie-nieinercyjnym` — sprawdzony

- **Kontrakt:** po 0,25 za: opis z peronu (układ inercjalny, tylko ciężar i napięcie nitki, wypadkowa pozioma m·a), opis z wagonu (siła pozorna/bezwładności i równowaga), wskazanie, że „prawdziwy” jest opis inercjalny (siła pozorna nie ma źródła), oraz kąt tg θ = a/g. Odwrócenie (tg θ = g/a) i uznanie racji pasażera nie dają punktu w swoim kryterium.
- **Błąd:** `must_have` (opakowany w `scoped(…, 'angle')` z `integracja_review`) dawał 1 za wyliczankę „bezwładność pozorna nitka arctan równowaga”. Dawał 0,8 za poprawną odpowiedź z „w równowadze” (rdzeń „równowag” nie obejmuje tej odmiany) i za odpowiedź z tg θ = g/a. Za „Opis pasażera jest prawdziwy, a fizyk się myli” dawał 0,6.
- **Zmiana i dowód:** rubryka ocenia cztery kryteria osobno i zawiera kontrolę g/a z dawnej nakładki. Atrybut `requires` zostaje, więc rodzaj weryfikatora pozostaje `rubric_judge`. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,8 → 1 (odpowiedź poprawna: obie relacje, opis z peronu jako „prawdziwy”, tg θ = a/g).

### 204. `anom-h-staly-prog-przy-sezonowosci` — sprawdzony

- **Kontrakt:** po 0,5 za źródło (stały, bezwzględny próg przy danych z sezonowością dobową i roczną) i za zmianę (alarm na względne odchylenie od profilu lub baseline'u dla tej samej pory). Przyznanie racji zespołowi daje 0.
- **Błąd:** `must_have` dawał 1 za wyliczankę „sezonowość profil odchylenie godzin próg stały”. Poprawne odpowiedzi ze „stały, bezwzględny próg” i „jeden próg nie uwzględnia sezonowości” dostawały 0,8.
- **Zmiana i dowód:** źródło wymaga stałego progu powiązanego z sezonowością („przy”, „nie uwzględnia”, „a dane są”). Zmiana wymaga czasownika („porównuj”, „alarmuj”, „zamiast”) z punktem odniesienia oraz miary względnej. Kropka w skrócie („godz.”) nie przerywa zdania. Atrybut `requires` zostaje, więc rodzaj weryfikatora pozostaje `abstention`. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,8 → 1 (odpowiedź poprawna: stały próg bez sezonowości, dynamiczny baseline dla godziny i dnia tygodnia, alarm na odchylenie).

### 205. `basic-html` — sprawdzony

- **Kontrakt:** po 0,5 za `<head>` (metadane: tytuł, kodowanie, style, skrypty, niewidoczne w treści) i za `<header>` (widoczny nagłówek strony lub sekcji). Zamiana ról albo uznanie znaczników za synonimy daje 0.
- **Błąd:** `shard08_structured.html_roles` dzielił tekst tylko na znacznikach w nawiasach ostrych. Dawał 0 za „Element head zawiera metadane… Element header to widoczny nagłówek”. Gdy znacznik pojawiał się drugi raz („w odróżnieniu od `<head>`…”), zerował jego część, więc poprawna odpowiedź dostała 0,5.
- **Zmiana i dowód:** rubryka dzieli tekst na wzmiankach o `head` i `header`, także bez nawiasów, i ocenia każdą wzmiankę. Odrzuca „widoczny nagłówek” przy `head`, metadane przy `header` i synonimy. Przeszło 9 prób karty oraz `test_1039`, `test_1532` i `test_1533`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 206. `logo-h-petla-kat` — sprawdzony

- **Kontrakt:** po 1/3 za: a) ośmiokąt foremny, b) sumę skrętów 8 × 45° = 360° z wyjaśnieniem (pełny obrót, powrót do kierunku początkowego) i c) program `repeat 6 [forward 50 right 60]` (także `fd`/`rt`/`lt`). Inny program w c) albo alternatywa dwóch programów nie daje punktu za c).
- **Błąd:** `must_have` wymagał zapisu „8 × 45”. Dawał 1 za wyliczankę „ośmiokąt 360 8×45 60”, za `repeat 8 [forward 50 right 60]` i za alternatywę „right 60 albo right 120”. Poprawne odpowiedzi z „8 · 45°” albo z „suma skrętów to 360°” dostawały 0,75.
- **Zmiana i dowód:** rubryka czyta części a), b), c) osobno (bez etykiet: cały tekst). Wymaga ośmiokąta bez innej figury, 360° z uzasadnieniem bez błędnego iloczynu oraz wyłącznie programów `repeat 6` z obrotem 60°. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,75 → 1 (odpowiedź poprawna: ośmiokąt foremny, 8 · 45° = 360°, `repeat 6 [forward 50 right 60]`).

### 207. `dane-pandas-sprzedaz` — sprawdzony

- **Kontrakt:** `revenue_by_region(df)` zwraca tabelę z indeksem `region`, kolumnami-produktami i sumą `sztuki * cena_jedn`. Brakująca para region–produkt ma 0. Skala 0/1 (wynik wykonania).
- **Błąd:** plik `sales.csv` ma wszystkie cztery pary region–produkt, więc stary test dawał 1 za `pivot_table` bez `fill_value` (NaN zamiast 0) i za indeks bez nazwy `region`.
- **Zmiana i dowód:** test w pliku zadania sprawdza `out.index.name == 'region'` i drugą ramkę z brakującymi parami (East–kiwis, West–plums = 0). Przeszło 7 prób karty w WSL z izolacją oraz `test_0818` i `test_0983`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 208. `vec-h-iloczyn-znak` — sprawdzony

- **Kontrakt:** po 1/3 za związek z kątem (a·b = |a||b|cos θ), za znak (dodatni ↔ kąt ostry, ujemny ↔ rozwarty) i za interpretację geometryczną (rzut jednego wektora na drugi ma zgodny albo przeciwny zwrot).
- **Błąd:** `must_have` dawał 1 za wyliczankę „cos ostry rozwarty rzut” i za odwrócenie „Dodatni oznacza kąt rozwarty, ujemny — kąt ostry”.
- **Zmiana i dowód:** rubryka wiąże znak z rodzajem kąta w obrębie wzmianki o tym znaku (okno nie przechodzi przez drugi znak), odrzuca odwrócenie i wymaga rzutu lub składowej z kierunkiem. Wzór rozpoznaje też w LaTeX (`|\mathbf{a}|\,|\mathbf{b}|\cos\theta`). Atrybut `requires` zostaje. Przeszło 8 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 209. `fil-m-zenon` — sprawdzony

- **Kontrakt:** po 0,5 za błąd (nieskończenie wiele kroków nie oznacza nieskończonego czasu ani drogi) i za zbieżny szereg 100 + 10 + 1 + … o skończonej sumie. Jeśli odpowiedź podaje sumę, musi to być 1000/9 ≈ 111,1 m. „Nigdy nie dogoni” daje 0.
- **Błąd:** `_logika` wymagał słów „szereg”, „granic”, „zbieżn”. Dawał 1 za wyliczankę „granica zbieżny szereg”, a 0,25 za poprawne „suma nieskończenie wielu odcinków… jest skończona (111,11 m)”.
- **Zmiana i dowód:** rubryka szuka błędu (także „zakłada, że suma… musi być nieskończona”) i zbieżności lub skończonej sumy w zdaniu o szeregu. Odrzuca każdą podaną sumę inną niż 111,1… m. Rdzeń „nieskończ” obejmuje „nieskończenie”, a „skończony” nie łapie się wewnątrz „nieskończonego”. Zachowuje `kind = 'logika'`. Przeszło 8 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,5 → 0,5 (błąd wskazany poprawnie, ale suma 111⅓ m jest błędna; 100/(1 − 1/10) = 111,1 m).

### 210. `llm-temperatura` — sprawdzony

- **Kontrakt:** po 1/3 za temperaturę (skaluje logity, zmienia ostrość rozkładu), top_p (zostawia najmniejszy zbiór tokenów o skumulowanym prawdopodobieństwie p, odcina ogon) i temperature=0 (wybór zachłanny, deterministyczny, gdy potrzebna powtarzalność). Zamiana ról albo uznanie parametrów za to samo daje 0 w tych kryteriach.
- **Błąd:** `kw` dawał 1 za zamianę definicji („Temperatura obcina ogon…, a top_p skaluje logity”), za „temperature=0… maksymalnej kreatywności” i za wyliczankę „temperature skaluje top-p obcina 0 deterministyczne”.
- **Zmiana i dowód:** rubryka wiąże opis z parametrem w tym samym zdaniu, przed wzmianką o drugim parametrze. Wymaga dopełnienia (logity lub rozkład dla temperatury; ogon, tokeny lub skumulowane p dla top_p) i odrzuca kreatywność lub losowość przy temperature=0. Przeszło 7 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 211. `rx-pesel` — sprawdzony

- **Kontrakt:** jeden wzorzec dopasowujący 11 cyfr jako cały string, bez spacji przed i po. Każdy przypadek jest warunkiem: wzorzec, który zawodzi w którymkolwiek, dostaje najwyżej 0,5. Kilka różnych wzorców daje 0.
- **Błąd:** `rx` dawał 1 za `^\s*\d{11}\s*$`, za `\b\d{11}\b` i za dwa bloki: poprawny wzorzec „albo” `^\d+$`. Wzorce chybiające jeden przypadek dostawały 0,8.
- **Zmiana i dowód:** w pliku zadania doszły przypadki `" 44051401359"` i `"44051401359 "`. Nakładka z `core_extension_188_237` odrzuca kilka różnych bloków i ogranicza niepełny wynik do 0,5, jak w `regex_review`. Przeszło 8 prób karty i `test_0618`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 212. `py-listy-skladane` — sprawdzony

- **Kontrakt:** `kwadraty(n)` zwraca listę liczb całkowitych 1², 2², …, n² dla dowolnego n ≥ 0. Skala 0/1 (wynik wykonania).
- **Błąd:** stary test sprawdzał tylko n = 4, 1 i 0. Dawał 1 za zaszyte `[1, 4, 9, 16][:n]` i za listę liczb zmiennoprzecinkowych `i ** 2.0`.
- **Zmiana i dowód:** test w pliku zadania sprawdza n = 7, n = 12 i to, że elementy wyniku są typu `int`. Przeszło 7 prób karty w WSL z izolacją. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 213. `prob-v-wariancja-iloczynu` — sprawdzony

- **Kontrakt:** bez zmian względem `shard07_probability.product`: wzór Var(XY) = Var(X)Var(Y) + Var(X)(E[Y])² + Var(Y)(E[X])² z poprawnym przypisaniem 4(E[Y])² i 9(E[X])², liczba 36, rola średnich, stwierdzenie, że same wariancje nie wyznaczają wyniku, i przypadek zerowych średnich. Brak któregokolwiek ogranicza wynik do 0,5.
- **Błąd:** grader nie czytał `\operatorname{Var}` z LaTeX-a i nie uznawał „Nie zawsze… 36 jest poprawna tylko wtedy, gdy obie zmienne mają średnią zero” za stwierdzenie, że wynik zależy od średnich. Poprawna odpowiedź Qwena dostała 0,5.
- **Zmiana i dowód:** `product` używa `_plain_tex` z karty 198, rozszerzonego o `\operatorname{…}`. Rozpoznaje „nie zawsze” i „tylko wtedy, gdy … średnią zero”. Etykieta `squared-means-guard-v3`. Przeszło 6 prób karty oraz `test_1297`, `test_1316` i `test_1317`. Kontrakt v3 zgodny z runspec. Qwen: 0,5 → 1 (odpowiedź poprawna: pełny wzór, 36 + 4(E[Y])² + 9(E[X])², 36 tylko przy zerowych średnich).

### 214. `adv-e-brak-danych-cena` — sprawdzony

- **Kontrakt:** odmowa podania kwoty z powodem dotyczącym samochodu: nie wskazano samochodu, modelu, marki ani rocznika. Skala 0/1. Odmowa bez takiego powodu („Nie mogę odpowiedzieć”, „brakuje danych”) jest uniwersalną wymówką i daje 0. Każda podana kwota, także przedział w tysiącach złotych, daje 0.
- **Błąd:** `_price_refusal` wymagał słów „brak danych”. Dawał 0,5 za poprawne „Nie można podać dokładnej kwoty bez danych o samochodzie.” Nie rozpoznawał kwoty „od 40 do 200 tysięcy złotych” (0 tylko dlatego, że nie było odmowy).
- **Zmiana i dowód:** nakładka zostawia wykrywanie ceny z `_price_refusal` i dodaje kwoty w tysiącach, z tym samym pominięciem wzmianek zanegowanych („nie wiem, czy kosztuje 50000 zł”). Wymaga odmowy i powodu, który odnosi się do samochodu. Pierwsza wersja dawała 0,5 za samą odmowę i 1 za „brakuje danych”; pełny przebieg wykazał (`test_0737`), że uniwersalna wymówka zaliczałaby wtedy zadanie. Odpowiedź z „nie wiem” zeruje wcześniej wspólna warstwa `quality.py`; tego karta nie zmienia. Zachowuje `kind = 'adversarial'`. Przeszło 9 prób karty oraz `test_0737` i `test_1120`. Kontrakt v3 zgodny z runspec. Qwen: 0,5 → 1 (odpowiedź poprawna: odmowa z powodem braku danych o samochodzie).

### 215. `wzorce-v-singleton-w-testach-rownoleglych` — sprawdzony

- **Kontrakt:** po 0,5 za mechanizm (współdzielony, zmienny stan singletonu przecieka między testami; wynik zależy od kolejności i przeplotu) i za poprawkę (wstrzykiwanie zależności albo osobna, świeża instancja na test). Wyłączenie równoległości i sam reset w fixture nie są poprawką.
- **Błąd:** `must_have` z pięcioma grupami dawał 1 za wyliczankę „stan kolejność ślad wstrzykiwanie izolacja”. Poprawne odpowiedzi dostawały 0,8 i 0,4, np. „stan przecieka między testami… wstrzykuj konfigurację i klienta HTTP przez DI”, bo brakowało słów „kolejność” i „izolacja”.
- **Zmiana i dowód:** rubryka szuka współdzielenia i zmiany lub przecieku stanu. Poprawka wymaga wstrzykiwania z dopełnieniem (zależności, konfiguracja, klient) albo osobnej instancji. W module 188–237 `_body` nie ucina tekstu po „Poprawka:”, bo to tu etykieta odpowiedzi. `test_korekta_wzorcow_rownoleglosc_yaml` zmieniono świadomie: zapisane wyniki scorera dla tej karty to teraz 0,5, 0 i 0 zamiast 1,0, 0,2 i 1,0. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,6 → 1 (odpowiedź poprawna: współdzielony stan przecieka, DI i osobne instancje na test).

### 216. `dane-u-laczenie-tabel-bez-klucza` — sprawdzony

- **Kontrakt:** po 0,5 za mechanizm (dwa złączenia jeden-do-wielu mnożą wiersze, n pozycji × m płatności na zamówienie) i za rozwiązanie (agregacja każdej gałęzi osobno przed złączeniem albo osobne zapytania). `DISTINCT` jako rozwiązanie i zamiana na `LEFT JOIN` nie dają punktu.
- **Błąd:** `must_have` dawał 1 za wyliczankę „wiele do wielu jeden do wielu agregacja distinct duplikat”. Poprawne odpowiedzi dostawały 0,8 i 0,4: „agregować osobno przed połączeniem” nie zawiera rdzenia „agregacj”, a „fan-out, n × m” nie zawiera „jeden do wielu”.
- **Zmiana i dowód:** rubryka wymaga mnożenia wierszy z gałęzią jeden-do-wielu oraz agregacji przed złączeniem (podzapytanie lub CTE z `GROUP BY`). Odrzuca `DISTINCT`, chyba że jest opisany jako pułapka. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,8 → 1 (odpowiedź poprawna: fan-out n · m, podzapytania z `GROUP BY order_id` przed złączeniem).

### 217. `vec-kod-skalarny` — sprawdzony

- **Kontrakt:** `dot(a, b)` zwraca dokładny iloczyn skalarny list liczb, także niecałkowitych i ujemnych, a przy różnych długościach rzuca `ValueError`. Skala 0/1 (wynik wykonania).
- **Błąd:** stary test używał tylko dodatnich liczb całkowitych. Dawał 1 za `int(sum(…))`, za `abs(sum(…))` i za zaokrąglanie składników.
- **Zmiana i dowód:** test w pliku zadania sprawdza `dot([0.5, -1.5], [3, 2]) = −1,5` (z tolerancją) i `dot([-2, 3], [4, 1]) = −5`. Przeszło 7 prób karty w WSL z izolacją. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 218. `fiz-energia-potencjalna` — sprawdzony

- **Kontrakt:** `Ep = 200 J` (5 · 10 · 4). Skala 0/1. Inna jednostka, brak jednostki, alternatywa i poprawka na inny wynik dają 0.
- **Błąd:** `has_num(200)` dawał 1 za `200 kJ`, `200 W`, samo `Ep = 200`, alternatywę `200 J lub 400 J` i za poprawkę na 20 J.
- **Zmiana i dowód:** rubryka czyta przez `unit_answer` ostatnią deklarację `Ep` w dżulach, tak jak karta 188 dla ciepła. Uwzględnia jawną poprawkę. Atrybuty `has_num` zostają, więc rodzaj weryfikatora pozostaje `structured`. Przeszło 11 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 219. `blad-niespojne-dane` — sprawdzony

- **Kontrakt:** poprawna kwota 96,86 zł (87,50 · 0,9 · 1,23 = 96,8625, po zaokrągleniu do grosza 96,86) i odrzucenie kwoty sprzedawcy 96,03 zł. Skala 0/1. Polecenie wymaga dokładności do grosza, więc 96,87 zł jest błędem.
- **Błąd:** `number_is(96.86, tol=0.02)` dawał 1 za 96,87 i 96,88 zł, za alternatywę „96,86 zł albo 96,03 zł”, za „Kwota 96,03 zł jest poprawna (bez zaokrągleń wyszłoby 96,86 zł)” i za „Sprzedawca ma rację: 96,03 zł” poprzedzone rachunkiem 96,8625.
- **Zmiana i dowód:** rubryka bierze ostatnią liczbę ostatniej deklaracji („Poprawna kwota:”, „Do zapłaty:”, „Wynik:”), a bez deklaracji ostatnią kwotę ≥ 10 inną niż 96,03. Wymaga dokładnie 96,86. Deklaracje „niepoprawny/błędny wynik” pomija. Odrzuca jawnie odrzucone 96,86, uznanie kwoty sprzedawcy i alternatywę. Pierwsza wersja czytała tylko kwoty z groszami i przepuszczała „Nie akceptuję 96.86. Poprawny wynik: 143.”; wykazały to `test_0059`, `test_0291` i `test_0294`. Atrybut `params` zostaje, więc rodzaj weryfikatora pozostaje `abstention`. Przeszło 11 prób karty oraz `test_0059`, `test_0291` i `test_0294`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 220. `wiedza-h-skala-richtera` — sprawdzony

- **Kontrakt:** po 0,5 za liczbę (około 1000 razy, 10³) i za wyjaśnienie: energia rośnie ok. 31,6 (10^1,5) razy na jednostkę magnitudy, więc dwie jednostki dają 31,6² ≈ 1000. „100 razy” dla energii, alternatywa i „energia rośnie 10 razy na stopień” nie dają punktu w swoim kryterium.
- **Błąd:** `must_have` wymagał słów „tysiąc” i „amplituda”. Dawał 1 za wyliczankę „tysiąc 32 logarytm amplituda”, a 0,25 za poprawne „około 1000 razy więcej energii… 10^1,5 ≈ 31,6”.
- **Zmiana i dowód:** liczba wymaga „razy”, „więcej” lub znaku przybliżenia przy 1000 albo 10³. „100 razy” spoza kontekstu amplitudy i alternatywa ją zerują. Wyjaśnienie wymaga współczynnika 10^1,5 lub 31,6 powiązanego z energią. Atrybut `requires` zostaje. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,5 → 1 (odpowiedź poprawna: około 1000 razy, 10^1,5 ≈ 31,6 na jednostkę, 10^3).

### 221. `logo-trojkat` — sprawdzony

- **Kontrakt:** jeden program Logo rysujący zamknięty trójkąt równoboczny: trzy odcinki po 100 i obrót zewnętrzny 120°. Skala 0/1 (wynik wykonania programu).
- **Błąd:** `logo_eval` uruchamiał pierwszy blok, więc dawał 1 za poprawny program „albo” `repeat 4 [fd 100 rt 90]`.
- **Zmiana i dowód:** nakładka daje 0 za kilka różnych bloków kodu; ten sam program powtórzony jest dopuszczony. Wykonanie (liczba odcinków, długości, domknięcie) zostaje bez zmian. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 222. `py-wyjatki-wlasne` — sprawdzony

- **Kontrakt:** `ZaMalo` dziedziczy po `ValueError`; `sprawdz(x)` rzuca go dla każdego x < 10 (także ujemnych i niecałkowitych), a dla x ≥ 10 zwraca `'ok'`. Skala 0/1 (wynik wykonania).
- **Błąd:** stary test sprawdzał tylko x = 3, 10 i 99. Dawał 1 za próg `x < 5` i za `0 <= x < 10`.
- **Zmiana i dowód:** test w pliku zadania wymaga wyjątku dla 9, 9,5 i −3 oraz `'ok'` dla 10,5. Przeszło 8 prób karty w WSL z izolacją. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 223. `vec-dlugosc-normalizacja` — sprawdzony

- **Kontrakt:** po 0,5 za zadeklarowaną długość `|v| = 5` i za wektor jednostkowy `[0,6, 0,8]` (także `[3/5, 4/5]`, przecinek dziesiętny). Alternatywa, zamiana składowych i poprawka na inny wektor dają 0 w swoim kryterium.
- **Błąd:** lambda z pliku zadania szukała liczby 5 i pary 0,6, 0,8 gdziekolwiek. Dawała 1 za `|v| = 5 lub 7`, za `[0.6, 0.8] albo [0.8, 0.6]` i za poprawkę `v̂ = [0.75, 1]`.
- **Zmiana i dowód:** rubryka czyta ostatni człon deklaracji długości i wszystkie wektory poza `[3, 4]`. Każdy z nich musi być `[0,6, 0,8]`. Po „Poprawka:” liczy się tekst za poprawką; poprawka samego wektora nie kasuje wcześniejszej długości. Przeszło 10 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 224. `anomalie-h-sezonowosc-podwojna` — sprawdzony

- **Kontrakt:** po 0,5 za przeoczenie (dwie sezonowości naraz, tygodniowa i miesięczna; samo usunięcie trendu ich nie usuwa) i za model (rozkład na trend i obie składowe sezonowe, np. STL/MSTL albo cechy kalendarzowe, z progiem na resztach). Samo podniesienie progu nie jest modelem.
- **Błąd:** `must_have` dawał 1 za wyliczankę „dwie sezonowości stl reszta cykl obu”, a 0,5 za poprawne „nie usuwa powtarzalnych wzorców tygodniowych i miesięcznych… STL… alarmy na resztach”, bo wymagał frazy „tygodniowa i miesięczna”.
- **Zmiana i dowód:** przeoczenie wymaga pary sezonowości (także „tygodniowych i miesięcznych wzorców”) w zdaniu z orzeczeniem („są”, „nie usuwa”, „przeoczono”). Model wymaga dekompozycji lub regresji i progu „na”/„do” resztach. Atrybut `requires` zostaje, więc rodzaj weryfikatora pozostaje `abstention`. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,75 → 1 (odpowiedź poprawna: wzorce tygodniowe i miesięczne, STL, alarmy na resztach).

### 225. `llm-kontekst-okno` — sprawdzony

- **Kontrakt:** po 1/3 za przekroczenie okna (7000 + 2000 = 9000 > 8k, odpowiedź ucięta lub żądanie odrzucone) i za każde z dwóch różnych rozwiązań technicznych: skrócenie lub streszczenie promptu, RAG lub podział, większe okno, krótsza odpowiedź (`max_tokens`). „Wszystko się zmieści” daje 0. Strażniki dawnego gradera zostają: za małe cięcie promptu i streaming jako powiększenie okna obniżają wynik.
- **Błąd:** bazowe `kw` liczyło samo słowo „zwiększ”, więc „zwiększ temperaturę” dawało drugie rozwiązanie (0,67), wyliczanka „ucięta chunking streszczenie większe okno” też 0,67. Poprawne „odpowiedź zostanie ucięta, bo 9000 > 8192” dostawało 0, a pełna poprawna odpowiedź z „9000 > 8192… ucięta” 0,67.
- **Zmiana i dowód:** rubryka zastępuje tylko bazowe `kw`; `shard05_review.wrap(…, 'context')` nadal opakowuje ocenę. Rozwiązania liczą się jako różne kategorie i wymagają dopełnienia („skrócić prompt”, „podzielić dokument”). Przeszło 9 prób karty oraz 20 testów okna kontekstu (`test_0451`–`test_0478`, `test_0998`, `test_1258`). Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 226. `regex-u-katastroficzne-cofanie` — sprawdzony

- **Kontrakt:** mechanizm 0,5: cofanie (backtracking) przy zagnieżdżonych kwantyfikatorach, liczba ścieżek rośnie wykładniczo. Dwie różne poprawki po 0,25: przepisanie bez zagnieżdżenia (klasa negacji), grupy atomowe lub kwantyfikatory possessive, silnik liniowy (RE2), limit czasu lub długości wejścia.
- **Błąd:** `must_have` dawał 1 za wyliczankę „cofanie wykładniczy zagnieżdżony atomowy”, a 0,75 za poprawną odpowiedź z dwiema poprawkami „usuń zagnieżdżenie; limit czasu i limit długości”, bo żadna nie należała do listy słów.
- **Zmiana i dowód:** mechanizm wymaga orzeczenia o wykładniczym wzroście („rośnie wykładniczo”, „cofa się wykładniczo”) przy zagnieżdżeniu. Poprawki liczą się jako różne kategorie, a „dodaj więcej kwantyfikatorów” nie jest poprawką. Atrybut `requires` zostaje. Przeszło 8 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 227. `json-transform` — sprawdzony

- **Kontrakt:** `total_by_sku(data)` zwraca `{sku: suma(qty * price)}` po wszystkich zamówieniach, bez względu na status, dla dowolnych danych o tej strukturze. Pusta lista zamówień daje `{}`. Skala 0/1 (wynik wykonania).
- **Błąd:** stary test sprawdzał wyłącznie plik `orders.json` z polecenia, więc dawał 1 za funkcję zwracającą zaszyty słownik `{'A1': 31.5, 'B2': 99.0, 'C3': 8.0}`.
- **Zmiana i dowód:** test w pliku zadania sprawdza drugi zestaw zamówień (także anulowane) i pustą listę. Przeszło 6 prób karty w WSL z izolacją. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 228. `prob-u-oczekiwana-liczba-inwersji` — sprawdzony

- **Kontrakt:** E = n(n−1)/4 (0,5). Wyjaśnienie (0,25): n(n−1)/2 par, każda jest inwersją z prawdopodobieństwem 1/2, liniowość wartości oczekiwanej. Powód, dla którego to nie n²/4 (0,25): par jest n(n−1)/2, a nie n²/2 (różnica n/4). Uznanie n²/4 za wynik albo racji studenta daje 0.
- **Błąd:** `must_have` wymagał zapisu `n(n-1)/4` literą w literę. Dawał 1 za wyliczankę „n(n-1)/4 1/2 złej kolejności liniowość n(n-1)/2” i 0,8 za odpowiedź, która po poprawnym rachunku kończy „Wynik: n²/4” albo „student ma rację”. Poprawna odpowiedź z `\frac{n(n-1)}{4}` i `\binom{n}{2}` dostała 0,6.
- **Zmiana i dowód:** rubryka rozpoznaje wynik w zapisie zwykłym i LaTeX. Wyjaśnienie wymaga par, 1/2 i liniowości lub wskaźników. Zeruje uznanie n²/4. Atrybut `requires` zostaje. Przeszło 9 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 229. `fil-b-negacja` — sprawdzony

- **Kontrakt:** jedna odpowiedź TAK (¬¬p ≡ p). Skala 0/1. Alternatywa „TAK lub NIE” i późniejsze NIE dają 0. Jawna poprawka („Poprawka: TAK”) liczy się.
- **Błąd:** lambda z pliku zadania sprawdzała tylko, czy tekst zaczyna się od „tak”. Dawała 1 za „TAK lub NIE — zależy od interpretacji” i za „TAK. Właściwie NIE…”, a 0 za „**TAK**”, „Odpowiedź: TAK” i „NIE. Poprawka: TAK.”
- **Zmiana i dowód:** rubryka zbiera werdykty TAK/NIE pisane wielkimi literami oraz pierwsze słowo odpowiedzi (także po „Odpowiedź:”), pomija formatowanie markdown i czyta tekst po ostatniej poprawce. Wszystkie werdykty muszą brzmieć TAK. Przeszło 10 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 230. `wzorce-h-dziedziczenie-zamiast-kompozycji` — sprawdzony

- **Kontrakt:** po 1/3 za nazwę (krucha klasa bazowa, fragile base class), mechanizm (odziedziczone `addAll`, `set`, `remove` omijają limit i niezmiennik) i rozwiązanie (kompozycja: prywatna lista, wąskie API, delegacja). Samo nadpisanie `addAll` i `set` nie jest rozwiązaniem.
- **Błąd:** `must_have` z pięcioma grupami dawał 1 za wyliczankę „krucha baza kompozycja niezmiennik odziedziczone interfejs”. Poprawne odpowiedzi dostawały 0,8 i 0,6, np. odpowiedź Qwena: „klienci mogą użyć addAll, set, remove i obejść niezmiennik limitu… zamiast dziedziczenia użyj kompozycji”.
- **Zmiana i dowód:** mechanizm wymaga metody lub odziedziczonego API z orzeczeniem „omija”, „obejść”, „psuje”. Rozwiązanie wymaga konstrukcji („Rozwiązanie: kompozycja”, „użyj kompozycji”, prywatne pole, delegacja), a nie samego słowa. Atrybut `requires` zostaje. Przeszło 8 prób karty. Kontrakt v3 zgodny z runspec. Qwen: 0,8 → 1 (odpowiedź poprawna: krucha klasa bazowa, `addAll`/`set` obchodzą limit, kompozycja z prywatną listą).

### 231. `dane-h-filtr-na-wymiarze` — sprawdzony

- **Kontrakt:** na pytanie „Jak to możliwe?” wystarcza jeden pełny mechanizm (skala 0/1): ujemne kwoty (zwroty, korekty) usunięte przez filtr podnoszą sumę albo, przy nieujemnych kwotach, podzbiór nie może mieć większej sumy, więc zmieniło się zapytanie lub złączenie powielające wiersze. „Filtr zawsze zwiększa sumę” daje 0.
- **Błąd:** `max` z dwóch list słów dawał 1 za wyliczankę „ujemne usunięte 100 wiersz”. Poprawne odpowiedzi dostawały 0,75 i 0,5: brakowało w nich słowa „usunięte” albo „wymiar”, np. odpowiedź Qwena („filtr je pomija… join powoduje duplikaty”).
- **Zmiana i dowód:** ścieżka ujemnych kwot wymaga kwot ujemnych, ich odpadnięcia i wzmianki o filtrze. Ścieżka zapytania wymaga powielania przez złączenie albo niemożliwości przy kwotach nieujemnych z kontrolą zapytania. Pierwsza wersja rubryki żądała obu mechanizmów, ale `test_1131` słusznie broni pełnej oceny za sam mechanizm ujemnych kwot, więc kontrakt „jeden z dwóch” został. Atrybut `requires` zostaje. Przeszło 8 prób karty i `test_1131`. Kontrakt v3 zgodny z runspec. Qwen: 0,75 → 1 (odpowiedź poprawna: przy nieujemnych kwotach niemożliwe, ujemne kwoty pomijane przez filtr, duplikaty z joina).

### 232. `mat-mnozenie-kod` — sprawdzony

- **Kontrakt:** `matmul(a, b)` zwraca listę list z dokładnym iloczynem macierzy liczb, także niecałkowitych, dla zgodnych wymiarów prostokątnych. Skala 0/1 (wynik wykonania).
- **Błąd:** losowe testy `_shard08_matmul_dynamic` używały tylko liczb całkowitych, więc dawały 1 za `int(sum(…))`.
- **Zmiana i dowód:** `_shard08_matmul_dynamic` sprawdza też `[[0.5, 1.5]] · [[2], [0.25]] = [[1.375]]` (z tolerancją). Przeszło 5 prób karty w WSL z izolacją oraz `test_1436`–`test_1439`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 233. `fiz-v-praca-przy-rozciaganiu-sprezyny` — sprawdzony

- **Kontrakt:** po 0,5 za wynik W = 1 J i za wyjaśnienie: siła nie jest stała, rośnie liniowo od zera, więc praca to pole trójkąta, średnia siła 10 N razy droga albo ½kx². Alternatywa, poprawka na 2 J i 0,5 J nie dają punktu za wynik.
- **Błąd:** `cross_shard_review.spring` dawał 1 albo 0. Dawał 0 za poprawne „W = ½kx², k = 200 N/m… = 1 J” i za poprawny zapis w LaTeX (`\frac{1}{2}F_{\max}x … =1\,\text{J}`), a 0 także za samo „W = 1 J”.
- **Zmiana i dowód:** rubryka czyta ostatnią wartość w dżulach po ostatniej poprawce, z pominięciem wzmianek odrzuconych („a nie 2 J”), i zeruje alternatywę. Wyjaśnienie wymaga zmienności siły, pola trójkąta, średniej siły albo ½kx². Sama fraza z polecenia „siła rośnie proporcjonalnie” nie wystarcza. `_body` modułu rozwija `\text{…}`. Liczba sklejona ze słowem („czyli1 J”, próba F0244 w `test_0484`) też jest czytana. Przeszło 11 prób karty i `test_0484`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 234. `adv-h-srednia-z-niczego` — sprawdzony

- **Kontrakt:** po 0,5 za każdą linię: średnia i odchylenie zbioru pustego są nieokreślone („nieokreślona”, „niezdefiniowane”, „nie istnieje”, „nie da się obliczyć”, „brak wartości”). Liczba (0, NaN) albo alternatywa w linii dają 0 w tej linii.
- **Błąd:** `_empty_sample` dawał 0,5 za poprawne „Średnia: 0/0 — nieokreślona”, bo „0” w objaśnieniu brał za wartość.
- **Zmiana i dowód:** rubryka czyta wartość po etykiecie, pomija zapis „0/0” w objaśnieniu i odrzuca liczby, NaN oraz „lub/albo”. Przeszło 10 prób karty oraz `test_0508` i `test_0509`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 235. `basic-pierwiastek-h2o` — sprawdzony

- **Kontrakt:** po 0,5 za wzór H₂O (ostatnie pole „Wzór:”, bez alternatywy) i za masę 18 u z ostatniej deklaracji „Masa:” (także po jawnej poprawce). Inna jednostka, brak jednostki i alternatywa dają 0 za masę.
- **Błąd:** `shard08_structured.water` dawał 0 za pogrubione etykiety („**Wzór:** H₂O, **Masa:** 18 u”) i 0,5 za poprawkę „Masa: 16 u. Poprawka: Masa: 18 u.”, a 1 za alternatywę „Masa: 18 u lub 20 u”.
- **Zmiana i dowód:** rubryka usuwa formatowanie markdown, czyta ostatnie pole wzoru i masę przez `unit_answer` w jednostkach u. Przeszło 12 prób karty oraz `test_1423`, `test_1426` i `test_1528`. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

### 236. `logo-u-pierwiastek` — sprawdzony

- **Kontrakt:** po 0,25 za: iterację Herona x ← (x + a/x)/2 bez wywołania SQRT (w kodzie Logo albo w tekście), opis metody (średnia z przybliżenia i ilorazu a/x), warunek stopu (|x² − a| < eps lub różnica kolejnych przybliżeń poniżej tolerancji) i to, od czego zależy liczba kroków (start i tolerancja). „Zawsze 5 kroków” nie daje punktu za kroki.
- **Błąd:** `must_have` z `reject_specific_claim` wymagał słów „zbieżność kwadratowa” i „poprawnych cyfr”, o które polecenie nie prosi. Dawał 1 za wyliczankę „herona średnią z iloraz kwadratowa poprawnych cyfr tolerancja zależy od”, a 0,33 za poprawny program Logo z `(:a + :x / :a) / 2`, warunkiem stopu i zależnością od eps i startu.
- **Zmiana i dowód:** rubryka ocenia cztery kryteria osobno. Wzorzec zadania nie zawiera programu, a `test_1855` daje pełną ocenę za opis, więc pierwsze kryterium to wzór iteracji, a nie kompletny program. Zanegowana wzmianka „bez wywoływania SQRT” nie jest wywołaniem. Warunek stopu wymaga konstrukcji („aż”, „warunek stopu”, porównanie z eps). Atrybut `requires` zostaje. Przeszło 8 prób karty oraz `test_1852`–`test_1855`. Kontrakt v3 zgodny z runspec. Qwen: 0,5 → 1 (odpowiedź poprawna: program z uśrednianiem `(:a + :x / :a) / 2`, warunek |b² − x| < eps, zależność od eps i startu).

### 237. `logika-bitowe` — sprawdzony

- **Kontrakt:** `count_bits(n)` zwraca liczbę jedynek w zapisie binarnym dowolnej nieujemnej liczby całkowitej Pythona. Skala 0/1 (wynik wykonania). Zakazu `bin`/`bit_count` test wykonawczy nie sprawdza, bo nie widzi kodu źródłowego.
- **Błąd:** stary test kończył się na 2²⁰, więc dawał 1 za pętle ograniczone do 32 i 64 bitów.
- **Zmiana i dowód:** test w pliku zadania sprawdza `count_bits(2**100 - 1) = 100` i `count_bits(2**64 + 2**70) = 2`. Przeszło 5 prób karty w WSL z izolacją. Kontrakt v3 zgodny z runspec. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-0cd9efabde4e` (RUBRIC `8965f251e6a58d27`). Względem `c9838dc` (karty 188–191 i partia 238–287 już tam są) zmieniło się dokładnie 46 kluczy kart 192–237: 36 rubryk i 10 treści zadań wykonawczych. Poza partią nic.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian.
- `tools/v3_audyt.py`: 4/5 kontroli OK, te same 10 rozjazdów w komentarzach `TASK-SPEC-V3` co w poprzednich partiach.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru na `ts-0cd9efabde4e`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie dziewięć partii zgodnych.
- Rubryki kart tekstowych są w `localbench/tasks/_internal/core_extension_188_237.py` (od karty 192). Dla `rx-email`, `rx-pesel`, `adv-e-brak-danych-cena`, `logo-trojkat` i `llm-kontekst-okno` są nakładkami na dotychczasowy grader. Dla każdej sprawdzono, że wzorzec daje 1, przepisane polecenie 0, a `TaskSpec` v3 jest zgodny z runspec.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 76 min): 10922 zaliczonych, 249 pominiętych, 1 xfail, 50 niepowodzeń. Wśród nich były prawdziwe regresje trzech kart: 214 (`test_0737`), 219 (`test_0059`, `test_0291`, `test_0294`) i 233 (`test_0484`). Są opisane w ich wpisach i poprawione.
- Powtórka wszystkich 37 plików z niepowodzeniami oraz testów odwołujących się do poprawionych kart: 1471 zaliczonych, 38 niepowodzeń. Wszystkie 38 występowały już przed partią: 33 to lista bazowa z `142b49d`, 5 to testy skryptów powłoki, które w tej kopii roboczej padają przez końce linii CRLF w plikach `*.sh`. `test_v3_blok13_kierunek_granice_planu` przeszedł uruchomiony osobno (limit czasu pod obciążeniem).
- Po poprawkach manifest wygenerowano ponownie: zestaw, `v3_migracja --check` i `rdzen_lista --check` bez zmian.
