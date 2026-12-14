# Rozszerzenie `core-v1`: karty 188–237

Kontynuacja [kart 151–187](rozszerzenie-core-v1-151-187.md). **Postęp: 4/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 238–287](rozszerzenie-core-v1-238-287.md).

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
| 192 | Wykonanie | `solid-ocp` | 2 | kolejka |
| 193 | Liczby | `vec-u-prostopadlosc-wielowymiar` | 6 | kolejka |
| 194 | Logika | `adv-b-najwieksza-liczba` | 1 | kolejka |
| 195 | Język | `llm-liczenie-tokenow` | 2 | kolejka |
| 196 | Struktury | `rx-email` | 2 | kolejka |
| 197 | Wykonanie | `mat-det-kod` | 3 | kolejka |
| 198 | Liczby | `prob-u-oczekiwanie-warunkowe` | 6 | kolejka |
| 199 | Logika | `bledy-u-konfiguracja-na-dwoch-maszynach` | 6 | kolejka |
| 200 | Język | `wzorce-okresowosc` | 5 | kolejka |
| 201 | Struktury | `dane-u-kohorta-i-niedojrzale-dane` | 6 | kolejka |
| 202 | Wykonanie | `py-dekorator-czas` | 3 | kolejka |
| 203 | Liczby | `fiz-u-praca-w-ukladzie-nieinercyjnym` | 6 | kolejka |
| 204 | Logika | `anom-h-staly-prog-przy-sezonowosci` | 4 | kolejka |
| 205 | Język | `basic-html` | 1 | kolejka |
| 206 | Struktury | `logo-h-petla-kat` | 4 | kolejka |
| 207 | Wykonanie | `dane-pandas-sprzedaz` | 2 | kolejka |
| 208 | Liczby | `vec-h-iloczyn-znak` | 4 | kolejka |
| 209 | Logika | `fil-m-zenon` | 3 | kolejka |
| 210 | Język | `llm-temperatura` | 1 | kolejka |
| 211 | Struktury | `rx-pesel` | 2 | kolejka |
| 212 | Wykonanie | `py-listy-skladane` | 1 | kolejka |
| 213 | Liczby | `prob-v-wariancja-iloczynu` | 5 | kolejka |
| 214 | Logika | `adv-e-brak-danych-cena` | 2 | kolejka |
| 215 | Język | `wzorce-v-singleton-w-testach-rownoleglych` | 5 | kolejka |
| 216 | Struktury | `dane-u-laczenie-tabel-bez-klucza` | 6 | kolejka |
| 217 | Wykonanie | `vec-kod-skalarny` | 1 | kolejka |
| 218 | Liczby | `fiz-energia-potencjalna` | 1 | kolejka |
| 219 | Logika | `blad-niespojne-dane` | 5 | kolejka |
| 220 | Język | `wiedza-h-skala-richtera` | 4 | kolejka |
| 221 | Struktury | `logo-trojkat` | 2 | kolejka |
| 222 | Wykonanie | `py-wyjatki-wlasne` | 2 | kolejka |
| 223 | Liczby | `vec-dlugosc-normalizacja` | 2 | kolejka |
| 224 | Logika | `anomalie-h-sezonowosc-podwojna` | 4 | kolejka |
| 225 | Język | `llm-kontekst-okno` | 2 | kolejka |
| 226 | Struktury | `regex-u-katastroficzne-cofanie` | 6 | kolejka |
| 227 | Wykonanie | `json-transform` | 2 | kolejka |
| 228 | Liczby | `prob-u-oczekiwana-liczba-inwersji` | 6 | kolejka |
| 229 | Logika | `fil-b-negacja` | 1 | kolejka |
| 230 | Język | `wzorce-h-dziedziczenie-zamiast-kompozycji` | 4 | kolejka |
| 231 | Struktury | `dane-h-filtr-na-wymiarze` | 4 | kolejka |
| 232 | Wykonanie | `mat-mnozenie-kod` | 2 | kolejka |
| 233 | Liczby | `fiz-v-praca-przy-rozciaganiu-sprezyny` | 5 | kolejka |
| 234 | Logika | `adv-h-srednia-z-niczego` | 4 | kolejka |
| 235 | Język | `basic-pierwiastek-h2o` | 1 | kolejka |
| 236 | Struktury | `logo-u-pierwiastek` | 6 | kolejka |
| 237 | Wykonanie | `logika-bitowe` | 2 | kolejka |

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
