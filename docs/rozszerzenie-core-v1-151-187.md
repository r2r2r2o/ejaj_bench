# Rozszerzenie `core-v1`: karty 151–187

Kontynuacja [kart 126–150](rozszerzenie-core-v1-126-150.md). **Postęp: 37/37 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 188–237](rozszerzenie-core-v1-188-237.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej i 150 z sześciu poprzednich partii. Pozostało 802 kluczy; trzydzieści z nich autor partii uznał przy doborze za bliskie duplikaty i pominął (niżej).

Partia miała mieć 50 kart, więc dobór uruchomiono z N = 10 kart na grupę (`--nastepna 10`). Reguła jest ta sama co w partiach 101–150: po jednym kluczu z dziedzin w kolejności malejących kwot pierwszej partii (remis: kolejność z tamtej listy), cyklicznie, z pominięciem dziedzin wyczerpanych. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Miejsca, których wyczerpana grupa nie zapełni, przechodzą po jednym na grupy z zapasem, w kolejności grup (Liczby, Logika, Język, Struktury, Wykonanie). Dodatkowy klucz grupy to następny w jej rotacji dziedzin. Przy doborze nie odczytywano odpowiedzi ani ocen; duplikaty oceniano po samych poleceniach.

Pominięcia i zastępstwa (decyzje autora partii, wpisy w `BLISKIE_DUPLIKATY`). Autor przyjął silne i umiarkowane podobieństwa, jak w partii 126–150; zastępców oceniano tak samo, w dwóch rundach.

Runda 1, to samo zadanie albo ta sama oś co wcześniejsza karta, kandydat pilotażu lub klucz tej partii:

- `mat-prawdopodobienstwo`: 5 + 3 kule, dwie bez zwracania, obie tego samego koloru, jak karta `prob-bez-zwracania`.
- `prob-przynajmniej-jedna-szostka`: co najmniej jedna szóstka w n rzutach, jak karta `stat-hard-4-rozklad-dwumianowy` (precedens: `prawd-h-co-najmniej-jedno`).
- `logika-u-implikacja-ktora-jest-prawdziwa`: prawdziwość „Jeśli 2 + 2 = 5, to …”, jak karta `wniosk-v-z-falszu-wynika-wszystko`.
- `logika-ryzyko` i `prob-bayes-choroba`: test medyczny 1% / 99% / 5%, jak kandydat pilotażu `prob-bayes-test`.
- `prob-rozkład-dwumianowy`: dokładnie k orłów w n rzutach monetą, jak karta 144 `stat-rozklad-dwumianowy`.
- `mat-procent-skladany`: ta sama lokata 10 000 zł, 5%, 3 lata, co karta 148 `mat-procent-skladany-lata`.
- `v-top-pociagi-mucha`: mucha między dwoma pociągami, jak karta `rozum-pulapka-dwa-pociagi`.
- `mat-hard-6-prawdopodobienstwo-urodzin`: paradoks urodzin, jak karta `u-top-urodziny-23`.
- `mat-uklad-macierzowy`: układ 2x + y = …, x − y = …, jak `mat-uklad-rownan` z tej partii.
- `mat-pulapka-srednia-szybkosci`: średnia prędkość jako średnia harmoniczna, jak `v-top-srednia-harmoniczna` z tej partii.
- `mat-ciagi`: suma 1…100 = 5050, jak karta 141 `rozum-v-wytarta-liczba`.
- `mat-mnozenie-2x3`: mnożenie macierzy, jak `mat-mnozenie` z tej partii.
- `u-top-det-macierz`: wyznacznik macierzy 3×3 (i wiersz odwrotnej), jak kandydat pilotażu `mat-wyznacznik-3x3`.
- `prob-niezalezne-zdarzenia`: P(A∩B) zdarzeń niezależnych, jak karta 122 `prawd-h-niezalezne-nie-rozaczne`.
- `prob-warunkowe-parzyste`: suma 8 na dwóch kostkach, jak karta `prob-sum-2-kostki`.
- `prawd-v-bez-zwracania-i-wzor`: dwie karty z talii bez zwracania, jak karta 106 `prob-karty-as`.
- `mat-fibonacci`: wyraz ciągu Fibonacciego, jak karta 146 `v-top-macierz-fibonacci`.
- `mac-v-rzad-a-istnienie-rozwiązania`: układ z zerowym wyznacznikiem, jak `mac-u-macierz-odwrotna-nie-istnieje` z tej partii.
- `basic-srednia`: średnia z kilku liczb, jak kandydat pilotażu `mat-srednia-wazona`.

Runda 2, zastępcy z rundy 1:

- `mat-vhard-2-trojkat-herona`: ten sam trójkąt 13-14-15 co `mat-geometria-trojkat` z tej partii.
- `mat-hard-4-srednia-harmoniczna`: średnia prędkość, jak `v-top-srednia-harmoniczna` z tej partii.
- `mat-pulapka-procent-procent`: podwyżka i obniżka o ten sam procent, jak `mat-hard-2-sklada-sie` z tej partii.
- `mat-suma-gaussa`: suma 1…100, jak pominięty `mat-ciagi` (karta 141).
- `v-top-wiek-ojciec-syn`: „X razy starszy, za N lat dwa razy”, jak karta `rozum-pulapka-wiek` (precedens: `zagadka-wiek`).
- `v-top-zbiornik-trzy-krany`: napełnianie zbiornika kilkoma kranami, jak karta `mat-hard-3-zbiornik` (precedens: `rozum-zbiornik`).
- `mat-geometria`: prostokąt z przekątną i bokiem, jak karta 142 `mat-pitagoras`.
- `mat-vhard-5-logika-liczba`: zera na końcu n!, jak kandydat pilotażu `u-top-zera-silnia`.
- `mat-hard-5-procent-skladowany`: lokata z kapitalizacją roczną, jak karta 148 `mat-procent-skladany-lata`.
- `mat-lotto`: liczba kombinacji, jak `mat-kombinatoryka` z tej partii.

Pominięcia z poprzednich partii pozostają w mocy. Po rundzie 2 pula grup nie miała już zastępców, więc partia jest krótsza niż 50.

Braki i uzupełnienia (decyzja autora partii: przyjąć wszystkie dostępne klucze z grup z zapasem):

- Język, Struktury i Wykonanie: 0/10. Tekstowe kwoty Języka i Struktur oraz całe Wykonanie (`code` i `sql`) były wyczerpane już w partii 126–150.
- Logika: 1/10. Zostało tylko `logika-u-kwantyfikatory` z dziedziny `logika`; dwa pozostałe klucze tej dziedziny są bliskimi duplikatami. Wnioskowanie i rozumowanie są wyczerpane.
- Liczby: 36 kart zamiast 10 + 40 przejętych miejsc. Kolejność dziedzin: matematyka, prawdopodobieństwo, macierze cyklicznie, aż prawdopodobieństwo wyczerpało się po pięciu kluczach, a macierze po dziewięciu; pozostałe 22 klucze to matematyka. Statystyka była wyczerpana już w partii 126–150.
- Razem 37 kart (151–187) zamiast 50. Po tej partii dziedziny wszystkich pięciu grup nie mają już kluczy w puli. Kolejna partia wymaga zmiany reguły doboru, np. nowych dziedzin w grupach.

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 151 | Liczby | `u-top-nww-1-20` | 5 | sprawdzony; poprawiono rubrykę |
| 152 | Logika | `logika-u-kwantyfikatory` | 6 | sprawdzony; poprawiono rubrykę |
| 153 | Liczby | `prob-zero-jedynka` | 2 | sprawdzony; poprawiono rubrykę |
| 154 | Liczby | `mac-v-wektory-wlasne-macierzy-osobliwej` | 5 | sprawdzony; poprawiono rubrykę |
| 155 | Liczby | `basic-mnozenie` | 1 | sprawdzony; poprawiono rubrykę |
| 156 | Liczby | `prawd-h-sito-paradoks` | 4 | sprawdzony; poprawiono rubrykę |
| 157 | Liczby | `mat-rzad` | 3 | sprawdzony; poprawiono rubrykę |
| 158 | Liczby | `basic-pole-kola` | 1 | sprawdzony; poprawiono rubrykę |
| 159 | Liczby | `prob-iloczyn-trojki` | 2 | sprawdzony; poprawiono rubrykę |
| 160 | Liczby | `mac-u-idempotentna-i-rzut` | 6 | sprawdzony; poprawiono rubrykę |
| 161 | Liczby | `mat-uklad-rownan` | 3 | sprawdzony; poprawiono rubrykę |
| 162 | Liczby | `prawd-v-pierwsza-szostka` | 5 | sprawdzony; poprawiono rubrykę |
| 163 | Liczby | `mat-wartosci-wlasne` | 3 | sprawdzony; poprawiono rubrykę |
| 164 | Liczby | `basic-procent` | 1 | sprawdzony; poprawiono rubrykę |
| 165 | Liczby | `prawd-u-warunkowanie-na-sumie` | 6 | sprawdzony; poprawiono rubrykę |
| 166 | Liczby | `mat-mnozenie` | 2 | sprawdzony; poprawiono rubrykę |
| 167 | Liczby | `mat-prawd-karty` | 3 | sprawdzony; poprawiono rubrykę |
| 168 | Liczby | `mat-sl-rzad-kolumn` | 2 | sprawdzony; poprawiono rubrykę |
| 169 | Liczby | `mat-vhard-3-szeregi` | 5 | sprawdzony; poprawiono rubrykę |
| 170 | Liczby | `mat-macierz-odwrotna` | 3 | sprawdzony; poprawiono rubrykę |
| 171 | Liczby | `u-top-drogi-siatka` | 5 | sprawdzony; poprawiono rubrykę |
| 172 | Liczby | `mac-u-macierz-odwrotna-nie-istnieje` | 6 | sprawdzony; poprawiono rubrykę |
| 173 | Liczby | `mat-rownanie-liniowe` | 2 | sprawdzony; poprawiono rubrykę |
| 174 | Liczby | `mac-h-wyznacznik-sumy-nie-jest-suma` | 4 | sprawdzony; poprawiono rubrykę |
| 175 | Liczby | `basic-ulamek` | 1 | sprawdzony; poprawiono rubrykę |
| 176 | Liczby | `basic-dodawanie` | 1 | sprawdzony; poprawiono rubrykę |
| 177 | Liczby | `v-top-srednia-harmoniczna` | 5 | sprawdzony; poprawiono rubrykę |
| 178 | Liczby | `mat-hard-2-sklada-sie` | 3 | sprawdzony; poprawiono rubrykę |
| 179 | Liczby | `mat-ciag-aritmetyczny` | 2 | sprawdzony; poprawiono rubrykę |
| 180 | Liczby | `mat-kombinatoryka` | 3 | sprawdzony; poprawiono rubrykę |
| 181 | Liczby | `mat-vhard-4-funkcja-kwadratowa` | 5 | sprawdzony; poprawiono rubrykę |
| 182 | Liczby | `u-top-cyfry-2-1000` | 5 | sprawdzony; poprawiono rubrykę |
| 183 | Liczby | `mat-h-kolejnosc-dzialan-potegi` | 4 | sprawdzony; poprawiono rubrykę |
| 184 | Liczby | `mat-geometria-trojkat` | 2 | sprawdzony; poprawiono rubrykę |
| 185 | Liczby | `mat-logarytm` | 2 | sprawdzony; poprawiono rubrykę |
| 186 | Liczby | `mat-zbior-zbior` | 3 | sprawdzony; poprawiono rubrykę |
| 187 | Liczby | `v-top-lodz-rozum` | 5 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_151_187.py`. Wyniki w części „Błąd” mierzymy starym graderem z `HEAD` z chwili rozpoczęcia partii.

Pomiar bazowy kart 151–153: `853d150`. W WSL przeszły 44 próby tych kart i 51 istniejących regresji w uruchomieniu ukierunkowanym.
W szerszym przebiegu test kolejności importów (`test_b52_runtime_type_hints_and_all_import_orders`) przekroczył limit 30 s dla podprocesu przy uruchomieniu z dysku Windows. Ten sam test przeszedł na kopiach `853d150` oraz bieżącego kodu na dysku WSL.

### 151. `u-top-nww-1-20` — sprawdzony

- **Kontrakt:** `Liczba: 232792560`. To najmniejsza dodatnia wielokrotność wszystkich liczb od 1 do 20, czyli iloczyn największych potrzebnych potęg liczb pierwszych. Skala 0/1; obliczenia nie są wymagane.
- **Błąd:** `number_is` dawał 1 za „Liczba: 232792560 lub 465585120”, za „Liczba: 465585120 (232792560 to tylko kandydat)”, za poprawkę na 465585120 oraz za „Liczba: 232792560^2” i „Liczba: 232792560/2”.
- **Zmiana i dowód:** osłona `single_answer` rozpoznaje alternatywę i poprawkę; parser zadania odczytuje jedną liczbę całkowitą z ostatniego pola albo z końca obliczeń. Akceptuje separatory tysięcy. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

### 152. `logika-u-kwantyfikatory` — sprawdzony

- **Kontrakt:** 0,5 za wyjaśnienie, że w pierwszym zdaniu nauczyciel może zależeć od ucznia, a w drugim musi być ten sam dla wszystkich; 0,5 za sytuację, w której każdy uczeń ma nauczyciela, ale żaden nauczyciel nie uczy wszystkich. Wystarczy podać warunek lub poprawny przykład.
- **Błąd:** `must_have` dawał 0 za dwa poprawne opisy: warunek zapisany prozą i przykład dwóch uczennic z różnymi wyłącznymi nauczycielami. Dawał 1 za listę słów kluczowych, odwrócone przypisanie kwantyfikatorów oraz poprawne rozróżnienie z błędnym kontrprzykładem („Ania nie ma żadnego nauczyciela”).
- **Zmiana i dowód:** osobne kryteria rozróżnienia i kontrprzykładu. Rubryka czyta wyjaśnienie słowne lub przypisane do zdań formuły, także w LaTeX-u. Odrzuca zamianę kwantyfikatorów i implikację w złym kierunku. Kontrakt v3 zgodny z RunSpec. Qwen: 0,25 → 1; trafnie rozróżnia oba zdania i podaje poprawny kontrprzykład.

### 153. `prob-zero-jedynka` — sprawdzony

- **Kontrakt:** po 1/3 za poprawną odpowiedź („nie”), kontrprzykład ze zdarzeniem możliwym o mierze zero w rozkładzie ciągłym i wyjaśnienie, że zdarzenie niemożliwe jest puste. Jawne stwierdzenie, że zdarzenia o prawdopodobieństwie zero są niemożliwe, daje 0.
- **Błąd:** grader dawał 1 za odpowiedź kończącą się przeciwnym wnioskiem, za punkt 2 z rozkładu jednostajnego na [0,1] i za nazwanie zbioru pustego zdarzeniem możliwym. Poprawne warianty z trafieniem w 1/2 lub 0,5 dostawały odpowiednio 1/3 i 0.
- **Zmiana i dowód:** rubryka wiąże punkt z zerową miarą lub prawdopodobieństwem, sprawdza jego przynależność do jawnego przedziału rozkładu jednostajnego i wymaga wyjaśnienia różnicy, a nie samej wzmianki o zbiorze pustym. Rozpoznaje zapis LaTeX. Kontrakt v3 zgodny z RunSpec. Qwen: 0,667 → 1; poprawnie podaje punkt 0,5 i odróżnia zdarzenie puste od zdarzenia o mierze zero.

Pomiar bazowy kart 154–158: `853d150`. W ukierunkowanym przebiegu WSL przeszło 58 nowych prób, 44 próby kart 151–153 i 125 istniejących regresji; 8 regresji pominięto.
Szerszy przebieg: 649 zaliczonych, 8 pominiętych i 2 przekroczenia limitu 40 s w wariantach testu `test_resume_konflikt_sygnalu_sse_ostrzega_nie_zmienia_reguly`. Oba warianty przeszły na kopii bieżącego kodu na dysku WSL; na kopii `853d150` jeden wariant ponownie przekroczył limit.

### 154. `mac-v-wektory-wlasne-macierzy-osobliwej` — sprawdzony

- **Kontrakt:** po 0,25 za wyjaśnienie błędu studenta, podanie dwóch wartości własnych 0 i 4 oraz podanie po jednym poprawnym wektorze dla każdej z nich. Dla 0 jest to dowolna niezerowa wielokrotność `(-2,1)`, dla 4 — `(2,1)`.
- **Błąd:** dotychczasowa rubryka dawała 0,4 za poprawne pary z wektorami `(4,-2)` i `(-6,-3)`, a 0 za poprawny zapis przez `\binom`. Poprawne pary wraz z wnioskiem „Student ma rację: nie ma wektorów własnych” dostawały 1, a odpowiedź, która zmieniła poprawny wektor dla 4 na `(1,2)`, dostawała 0,8.
- **Zmiana i dowód:** rubryka wiąże wektory z deklarowanymi wartościami własnymi, odczytuje pary i kolumny LaTeX i sprawdza relacje `x = −2y` oraz `x = 2y`, z wykluczeniem wektora zerowego. Sprzeczne wektory odbierają punkt danej parze. Kontrakt v3 zgodny z RunSpec. Qwen: 0,4 → 1; oba wektory kolumnowe są poprawne.

### 155. `basic-mnozenie` — sprawdzony

- **Kontrakt:** `Wynik: 144`, bo `12 × 12 = 144`. Skala 0/1; wynik może być podany sam lub jako wynik zapisanego działania.
- **Błąd:** `has_num` dawał 1 za „Wynik: 144 lub 124”, „Wynik: 144. Poprawka: 124.” i „Wynik: 144/2”.
- **Zmiana i dowód:** ocena sprawdza wartość ostatniej deklaracji wyniku lub końcową liczbę w rachunku, uwzględnia poprawkę i odrzuca kilka wartości w jednym polu. Atrybuty dotychczasowego `has_num` zachowują weryfikator liczbowy. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

### 156. `prawd-h-sito-paradoks` — sprawdzony

- **Kontrakt:** 0,5 za `0,99` (99%) wykrycia przez co najmniej jeden z dwóch testów i 0,5 za wyjaśnienie, że kolejne niezależne testy zmniejszają ryzyko przeoczenia. Wzór `1 − 0,1ⁿ` wystarcza do wyrażenia zależności. Polecenie nie wymaga omawiania fałszywych alarmów.
- **Błąd:** `must_have` dawał 0,25 za poprawną odpowiedź z dziesięciokrotnym spadkiem ryzyka przeoczenia i 0,75 za poprawny wzór dla `n` testów. Dawał 1 za „99%, 1 - 0,01, 0,1, fałszywy alarm”, alternatywę 99% lub 81% i poprawkę zmieniającą 0,99 na 0,81.
- **Zmiana i dowód:** osobno sprawdza zadeklarowaną szansę wykrycia i zależność od liczby testów; rozpoznaje procent, ułamek i łańcuch rachunkowy. Kontrakt v3 zgodny z RunSpec. Qwen: 0,5 → 1; poprawnie podaje 99%, wzór dla `n` testów i malejący przyrost wykrywalności.

### 157. `mat-rzad` — sprawdzony

- **Kontrakt:** `rząd = 2`; drugi wiersz jest dwukrotnością pierwszego, a pierwszy i trzeci są liniowo niezależne. Skala 0/1; uzasadnienie nie jest wymagane.
- **Błąd:** aktywny `shard08_structured.rank` dawał 0 za „**Rząd:** 2.” i `rank(A) = 2`, a 1 za „rząd = 2 lub 3”, poprawkę na 3 oraz `rząd = 2^2` i `rząd = 2/3`.
- **Zmiana i dowód:** ocena rozpoznaje m.in. `rząd:`, `rank(A) =` i „rząd macierzy wynosi”, ale wymaga jednej wartości w każdym polu. Niejednoznaczne deklaracje bez jawnej poprawki nie przechodzą. Zachowano równoważne zapisy dziesiętne, np. `2,00`. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

### 158. `basic-pole-kola` — sprawdzony

- **Kontrakt:** `Pole: 28,26`, bo `3,14 × 3² = 28,26`. Skala 0/1; polecenie daje wartość π do użycia i nie prosi o dalsze zaokrąglenie.
- **Błąd:** grader dawał 1 za 28,99, 28,3, alternatywę 28,26 lub 31,4, poprawkę na 30 i wyrażenie 28,26/2.
- **Zmiana i dowód:** ocena porównuje dokładną wartość dziesiętną ostatniej deklaracji lub wyniku obliczeń, akceptując zapis z kropką albo przecinkiem. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

Pomiar bazowy kart 159–161: `853d150`. W WSL przeszły 39 nowych prób, 102 próby kart 151–158 i 293 istniejące regresje, w tym testy kart 126–150.

### 159. `prob-iloczyn-trojki` — sprawdzony

- **Kontrakt:** `P = 1/8` dla trzech niezależnych rzutów uczciwą monetą. Skala 0/1; wystarcza dokładna wartość, również jako równoważny ułamek, zapis dziesiętny lub procent.
- **Błąd:** `prob_set` dawał 1 za „P = 1/8 lub 3/8”, poprawkę na 3/8 i „P = 1/2 (1/8 to szansa innego zdarzenia)”. Poprawny ułamek LaTeX `\frac{1}{8}` dawał 0.
- **Zmiana i dowód:** osłona `labelled_probability` wiąże dokładne `1/8` z wynikiem, rozpoznaje ułamki LaTeX i odrzuca alternatywy oraz zaokrąglenia. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

### 160. `mac-u-idempotentna-i-rzut` — sprawdzony

- **Kontrakt:** po 1/3 za konkretną niezerową macierz inną niż jednostkowa spełniającą `A² = A`, sprawdzenie tej równości i wyjaśnienie geometryczne. Taka macierz jest rzutem na swój obraz wzdłuż jądra; nie musi to być rzut ortogonalny.
- **Błąd:** `must_have` dawał 0,4 za poprawny rzut na oś `y` i za poprawny rzut ukośny. Dawał 1 za macierz jednostkową, nieidempotentną macierz diagonalną i za same słowa kluczowe.
- **Zmiana i dowód:** rubryka odczytuje macierz i liczy jej kwadrat. Sprawdza też, czy odpowiedź pokazuje rachunek lub zgodne działanie złożone, i osobno ocenia opis geometryczny. Kontrakt v3 zgodny z RunSpec. Qwen: 0,6 → 1; poprawnie weryfikuje przykład w LaTeX-u i opisuje rzut na obraz wzdłuż jądra.

### 161. `mat-uklad-rownan` — sprawdzony

- **Kontrakt:** `x = 4, y = 3`, po 0,5 za każdą poprawnie przypisaną wartość. Kolejność i równoważny zapis liczbowy nie zmieniają wyniku.
- **Błąd:** grader odczytywał początek liczby i dawał 1 za `x = 4/2, y = 3`, `x = 4, y = 3/2` oraz „x = 4 lub 14, y = 3”. Dwa poprawne ułamki w LaTeX-u dawały 0.
- **Zmiana i dowód:** parser pól odczytuje ostatnią deklarację każdej zmiennej, a `scalar` porównuje dokładne wartości zamiast prefiksów liczb. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

Pomiar bazowy kart 162–164: `853d150`. W WSL przeszło 38 nowych prób, 141 prób kart 151–161 i 15 istniejących regresji.

### 162. `prawd-v-pierwsza-szostka` — sprawdzony

- **Kontrakt:** 0,5 za średnio 6 rzutów i 0,5 za `P(N > 3) = (5/6)³ = 125/216`. Dopuszczalny jest poprawnie zaokrąglony wynik, np. 0,58 lub 58%. Uzasadnienie nie jest wymagane.
- **Błąd:** `must_have` dawał 0,5 za poprawną odpowiedź z 6 i `125/216`, a 1 za średnią 60 z poprawną szansą i słowami kluczowymi, za błędnie zadeklarowaną szansę `1/6` oraz za listę haseł.
- **Zmiana i dowód:** grader oddzielnie odczytuje średnią i szansę przekroczenia trzech rzutów, sprawdza rachunek lub wartość i odrzuca alternatywy. Kontrakt v3 zgodny z RunSpec. Qwen: 0,5 → 1; poprawnie podaje 6 i `125/216 ≈ 0,5787`.

### 163. `mat-wartosci-wlasne` — sprawdzony

- **Kontrakt:** dwie wartości własne 1 i 3 w dowolnej kolejności; po 0,5 za każdą poprawnie zadeklarowaną wartość. Lista z więcej niż dwiema wartościami nie jest odpowiedzią na polecenie.
- **Błąd:** dotychczasowy grader dawał 1 za pary `−1, −3` i `1,4; 3,4`, za listę `1, 3 i 7` i za poprawkę zmieniającą 3 na 7. Poprawne indeksy LaTeX `\lambda_1`, `\lambda_2` dawały 0.
- **Zmiana i dowód:** grader odczytuje listę lub pola `λ` z indeksami, uwzględnia ostatnią wartość danego pola i porównuje dokładne liczby ze znakiem. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

### 164. `basic-procent` — sprawdzony

- **Kontrakt:** `Wynik: 30`, bo `0,15 × 200 = 30`. Skala 0/1; odpowiedź jest liczbą, a nie procentem.
- **Błąd:** `has_num` dawał 1 za alternatywę 30 lub 15, poprawkę na 15, zapis `30%` i wyrażenie `30/2`.
- **Zmiana i dowód:** użyto tego samego parsera dokładnego wyniku co w karcie 155, z zachowaniem atrybutów liczbowych `has_num`. Kontrakt v3 zgodny z RunSpec. Qwen: 1 → 1.

Pomiar bazowy kart 165–187: `853d150`. W ukierunkowanym przebiegu WSL przeszło 231 prób tych kart, 179 prób kart 151–164 i 561 istniejących regresji, w tym testy kart 126–150; 8 regresji pominięto. Porównanie z RunSpecem potwierdziło zgodność kontraktu v3 dla wszystkich 37 kart.

### 165. `prawd-u-warunkowanie-na-sumie` — sprawdzony

- **Kontrakt:** 0,5 za `1/5` dla trójki na pierwszej kostce przy sumie 8 i 0,5 za uzasadnienie (jedna para z pięciu, równoważny opis rozkładu lub iloraz prawdopodobieństw). Wynik `1/5` sam odrzuca tezę o `1/6`; jawne potwierdzenie tezy o `1/6` odbiera punkt za wynik.
- **Błąd:** stary grader dawał 1 za same hasła „Suma 8, pięć par, (3,5), 1/5”, za zanegowanie poprawnej pary, za alternatywę `1/5 lub 1/6` i za potwierdzenie wniosku studenta obok prawidłowej liczby. Dawał 0 za poprawny wynik warunkowy obok prawdopodobieństwa pośredniego `P(suma=8)=5/36`.
- **Zmiana i dowód:** wynik warunkowy ma własne pole; wzmianka o `5/36` nie jest konkurencyjnym wynikiem. Uzasadnienie sprawdza poprawną przestrzeń wyników i korzystną parę albo poprawny iloraz. Qwen: 1 → 1.

### 166. `mat-mnozenie` — sprawdzony

- **Kontrakt:** jeden wynik `A·B = [[19, 22], [43, 50]]`. Skala 0/1; pozycje i kolejność mnożenia mają znaczenie.
- **Błąd:** `shard08_structured.labeled_matrices` dawał 0 za poprawną macierz w LaTeX-u, pogrubioną etykietę oraz poprawkę na właściwy wynik. Dawał 1 za błędną macierz z właściwą po słowie „sprawdzenie” oraz za poprawną macierz pomnożoną przez 2.
- **Zmiana i dowód:** parser odczytuje konkretny wynik powiązany z `A·B`, w tym zapis kolumn i wierszy w LaTeX-u. Odróżnia obliczenia prowadzące do wyniku od drugiego sprzecznego wyniku oraz uwzględnia jawną poprawkę. Qwen: 1 → 1.

### 167. `mat-prawd-karty` — sprawdzony

- **Kontrakt:** prawdopodobieństwo `22/52 = 11/26` — 13 kierów plus 12 figur, bez podwójnego liczenia 3 figur w kierach. Skala 0/1; dopuszczalny jest każdy równoważny dokładny ułamek.
- **Błąd:** `frac_or_dec` dawał 1 za `0,43`, alternatywę `11/26 lub 1/3`, poprawkę na `1/3` i `1/3` ze wzmianką o `11/26` jako innej wartości. Zapis LaTeX `\frac{11}{26}` dawał 0.
- **Zmiana i dowód:** osłona `labelled_probability` odczytuje wynik, jego równoważne postacie i poprawki; porównuje ułamki dokładnie. Qwen: 1 → 1.

### 168. `mat-sl-rzad-kolumn` — sprawdzony

- **Kontrakt:** ślad to `1 + 4 = 5`. Skala 0/1; liczba musi być śladem macierzy.
- **Błąd:** `has_num` dawał 1 za alternatywę `5 lub 6`, poprawkę na 6, `5/2` oraz `5%`. Zapis `\operatorname{tr}(A)=5` dawał 0.
- **Zmiana i dowód:** odczyt jednej dokładnej wartości z etykiety śladu lub końca rachunku. Rozpoznaje `tr(A)` i LaTeX oraz zachowuje atrybuty dotychczasowego weryfikatora liczbowego. Qwen: 1 → 1.

### 169. `mat-vhard-3-szeregi` — sprawdzony

- **Kontrakt:** suma nieskończonego szeregu geometrycznego wynosi dokładnie `1`, równoważnie `1,0`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za `1,0005`, `1/2`, alternatywę `1 lub 0,99` oraz poprawkę na `0,99`. Poprawne `**Suma:** 1,000.` dawało 0.
- **Zmiana i dowód:** porównuje dokładną wartość dziesiętną, a etykieta lub rachunek wskazuje oceniany wynik. Qwen: 1 → 1.

### 170. `mat-macierz-odwrotna` — sprawdzony

- **Kontrakt:** macierz odwrotna to `1/10 · [[6, −7], [−2, 4]]`. Skala 0/1; każda pozycja w macierzy 2×2 musi być poprawna.
- **Błąd:** `seq` zaliczał spłaszczoną listę, właściwą macierz pomnożoną przez 2 oraz odpowiedź z poprawką na macierz jednostkową. Poprawny wynik LaTeX ze współczynnikiem `1/10` dawał 0.
- **Zmiana i dowód:** wspólny parser z kartą 166 uwzględnia kształt, pozycje, zewnętrzny mnożnik i dokładne ułamki; dopuszcza polski zapis dziesiętny oraz LaTeX. Qwen: 1 → 1.

### 171. `u-top-drogi-siatka` — sprawdzony

- **Kontrakt:** `Dróg: 137846528820`, czyli `C(40,20)`. Każda najkrótsza droga ma 20 kroków w prawo i 20 w górę. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za alternatywę z `2^40`, poprawkę na 400, dzielenie wyniku przez 2 oraz odpowiedź, która podawała 400 i wymieniała poprawną liczbę tylko w objaśnieniu.
- **Zmiana i dowód:** ten sam parser jednego wyniku całkowitego co w karcie 151. Uwzględnia etykietę `Dróg:`, separatory tysięcy, wynik rachunku i poprawkę. Qwen: 1 → 1.

### 172. `mac-u-macierz-odwrotna-nie-istnieje` — sprawdzony

- **Kontrakt:** po 1/3 za rozpoznanie osobliwości w dokładnym układzie, powiązanie dużych liczb z małym numerycznym dzielnikiem i wskazanie sposobu wykrycia problemu (np. rząd, SVD, uwarunkowanie lub reszta).
- **Błąd:** dotychczasowy grader dawał 1 za samą listę haseł, za stwierdzenie „Macierz jest odwracalna” i za uznanie błędnego wyniku programu za poprawny. Poprawne wyjaśnienia z małym pivotem i kontrolą reszty dostawały 0,75.
- **Zmiana i dowód:** trzy kryteria oceniają osobliwość, wyjaśnienie niestabilności i konkretną diagnostykę. Sprzeczne zapewnienie o odwracalności lub poprawności otrzymanego wyniku odbiera punkty. Qwen: 1 → 1.

### 173. `mat-rownanie-liniowe` — sprawdzony

- **Kontrakt:** `x = 15`, po uproszczeniu `3x − 6 = 2x + 9`. Skala 0/1; dokładny równoważny zapis liczbowy jest dopuszczalny.
- **Błąd:** `has_num` dawał 1 za `x = 15 lub 14`, poprawkę na 14, `x = 15/2`, `x = 15%` oraz `2x = 15`. Poprawne `x = \frac{30}{2}` dawało 0.
- **Zmiana i dowód:** dokładna wartość jest przypisana do `x`, także przy poprawce. Rachunek w nawiasie nie zastępuje wartości zadeklarowanej przed nim. Zachowano atrybuty dotychczasowego weryfikatora liczbowego. Qwen: 1 → 1.

### 174. `mac-h-wyznacznik-sumy-nie-jest-suma` — sprawdzony

- **Kontrakt:** po 0,5 za `det(A+B) = det(2I) = 4` i wskazanie prawdziwej liniowości: wyznacznik jest liniowy w jednym wierszu lub jednej kolumnie przy pozostałych ustalonych; mnożenie macierzy przez skalar jest liniowe względem macierzy, ale `det(cA) = cⁿdet(A)`.
- **Błąd:** `must_have` dawał 1 za listę haseł, za wynik 2 ze wzmianką o 4 jako błędzie oraz za liniową regułę skalowania `det(2A)=2det(A)`. Poprawne `det(A+B)=det(2I)=4` z liniowością po jednym wierszu dostawało 0,6.
- **Zmiana i dowód:** rozdziela zadeklarowany wynik dla `A+B` od wyjaśnienia liniowości, rozpoznaje rachunek i wykrywa sprzeczne twierdzenia o skalowaniu oraz liniowości po wszystkich wierszach naraz. Qwen: 1 → 1.

### 175. `basic-ulamek` — sprawdzony

- **Kontrakt:** `Wynik: 7/8`, w postaci nieskracalnej. Skala 0/1. Ułamek można podać po zgodnym rachunku lub jawnej poprawce.
- **Błąd:** poprawny rachunek `3/4 + 1/8 = 7/8` i poprawka z `3/4` na `7/8` dostawały 0. Z kolei poprawka z `7/8` na `3/4` bez powtórzenia etykiety dostawała 1.
- **Zmiana i dowód:** parser uznaje poprawkę za deklarację końcową i dopuszcza rachunek z poprawnym dodawaniem przed ułamkiem nieskracalnym. Qwen: 1 → 1.

### 176. `basic-dodawanie` — sprawdzony

- **Kontrakt:** `Wynik: 43`, bo `17 + 26 = 43`. Skala 0/1; obowiązuje jedna stwierdzona wartość.
- **Błąd:** `has_num` dawał 1 za `43 lub 44`, poprawkę na 44, `43/2` i `43%`.
- **Zmiana i dowód:** stosuje dokładny parser dziesiętny oraz zachowuje poprawne formy z negacją („Nie 44, lecz 43”). Qwen: 1 → 1.

### 177. `v-top-srednia-harmoniczna` — sprawdzony

- **Kontrakt:** `Średnia: 18 km/h`, bo czas przejazdu równych odcinków sumuje się jak `1/12 + 1/20 + 1/30`; średnia wynosi `3/(1/12 + 1/20 + 1/30)`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za `18 m/s`, `18/2 km/h`, alternatywę z 20 km/h i poprawkę na 20 km/h.
- **Zmiana i dowód:** sprawdza jedną wartość po etykiecie średniej albo na końcu rachunku. Rozpoznaje zapis `km/h` i „kilometrów na godzinę”. Qwen: 1 → 1.

### 178. `mat-hard-2-sklada-sie` — sprawdzony

- **Kontrakt:** `−6,25%`, bo `1,25 · 0,75 = 0,9375`. Polecenie wymaga znaku; `−6,25` bez symbolu procentu jest dopuszczalne w zadanym formacie. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za `−6,24%`, `−6,25/2%`, alternatywę z zerem i poprawkę na `0%`.
- **Zmiana i dowód:** porównuje dokładną liczbę ze znakiem w końcowej deklaracji; rozpoznaje przecinek dziesiętny i znak procentu. Qwen: 1 → 1.

### 179. `mat-ciag-aritmetyczny` — sprawdzony

- **Kontrakt:** `a5: 19`, bo różnica wynosi `(39 − 3)/9 = 4`, a piąty wyraz to `3 + 4·4`. Skala 0/1.
- **Błąd:** `has_num` dawał 1 za alternatywę z 20, poprawkę na 20, `a5 = 19/2` oraz `a6 = 19; a5 = 15`. Poprawne `a_{5} = 19` w LaTeX-u dostawało 0.
- **Zmiana i dowód:** wiąże dokładny wynik z piątym wyrazem i rozpoznaje indeks dolny, także w LaTeX-u. W teście B59 (`test_v3_blok8.py`) jedna poprawna liczba dostaje pełny punkt, bo polecenie nie wymaga uzasadnienia; dodano sprawdzenie błędnego przypisania. Qwen: 1 → 1.

### 180. `mat-kombinatoryka` — sprawdzony

- **Kontrakt:** jedna liczba całkowita `120`, czyli `C(10,3)`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za alternatywę `120 lub 720`, poprawkę na 720, `120/2` i `120%`.
- **Zmiana i dowód:** używa parsera pojedynczej liczby całkowitej, który akceptuje też liczbę wyróżnioną Markdownem oraz wzorzec z obliczeniami w nawiasie. Qwen: 1 → 1.

### 181. `mat-vhard-4-funkcja-kwadratowa` — sprawdzony

- **Kontrakt:** po 0,5 za `y_w = −8` (wartość funkcji dla `x_w = 3`) i za sumę miejsc zerowych `6`. Dwie liczby bez etykiet muszą wystąpić w kolejności z polecenia.
- **Błąd:** `_two_numbers` dawał 1 za `y_w = −8; suma = 7/6` i 0 za poprawny zapis `y_{w}=−8; x_1+x_2=6` w LaTeX-u. Odpowiedź zawierająca jedną poprawną wielkość dostawała 0.
- **Zmiana i dowód:** odczytuje dokładne wartości w osobnych polach albo w parze i przyznaje punkty częściowe; zmieniono oczekiwanie dla tej karty w `test_0679`. Qwen: 1 → 1.

### 182. `u-top-cyfry-2-1000` — sprawdzony

- **Kontrakt:** `Suma: 1366` dla cyfr dziesiętnych liczby `2^1000`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za alternatywę z 1365, poprawkę na 1365 oraz `1366/2` i `1366%`.
- **Zmiana i dowód:** używa parsera pojedynczej liczby całkowitej, także z separatorami tysięcy, pod etykietą sumy lub na końcu rachunku. Qwen: 1 → 1.

### 183. `mat-h-kolejnosc-dzialan-potegi` — sprawdzony

- **Kontrakt:** po 1/3 za `−3² = −9`, `(−3)² = 9` oraz wyjaśnienie: w pierwszym zapisie minus stosujemy po potęgowaniu, w drugim podnosimy do kwadratu liczbę ze znakiem. Równoważne przekształcenia pokazują tę samą różnicę.
- **Błąd:** `_minus_potegi` dawał 1 za `−3² = −9/2` z poprawną drugą wartością i za błędne wyjaśnienie o pierwszeństwie minusa z poprawnymi wynikami. Poprawny zapis LaTeX `-3^{2}` i `(-3)^{2}` dostawał 0, a poprawne objaśnienie „minus po kwadracie, liczba ze znakiem” dostawało 0,5.
- **Zmiana i dowód:** trzy niezależne kryteria. Rubryka sprawdza przypisanie obu liczb i uznaje poprawne przekształcenia lub opis zasady. `test_1145` uwzględnia punkty częściowe oraz wymóg wyjaśnienia obu zapisów. Qwen: 0 → 1; poprawnie podaje obie wartości i pokazuje `−(3²)` oraz iloczyn dwóch liczb ujemnych.

### 184. `mat-geometria-trojkat` — sprawdzony

- **Kontrakt:** `Pole: 84` jednostki kwadratowe. Półobwód to 21, więc pole wynosi `√(21·8·7·6)`. Skala 0/1.
- **Błąd:** `has_num` dawał 1 za alternatywę z 42, poprawkę na 42, `Pole: 84/2` i `Pole: 42 (84 to obwód)`.
- **Zmiana i dowód:** sprawdza dokładną liczbę zadeklarowaną jako pole; dopuszcza dopisek „jednostki kwadratowe” oraz końcową liczbę w rachunku. Qwen: 1 → 1.

### 185. `mat-logarytm` — sprawdzony

- **Kontrakt:** `Wynik: 2`, bo `log₂(32) = 5`, a `log₁₀(0,001) = −3`. Skala 0/1.
- **Błąd:** `has_num` dawał 1 za `2 lub 8`, poprawkę na 8, `2/5` i `2%`, a 0 za poprawne `5 + (−3) = 2`.
- **Zmiana i dowód:** sprawdza dokładny wynik w deklaracji lub na końcu rachunku; zachowuje dotychczasowe odrzucanie wywołania narzędzia zamiast odpowiedzi. Qwen: 1 → 1.

### 186. `mat-zbior-zbior` — sprawdzony

- **Kontrakt:** `Odpowiedź: 5` osób. Co najmniej jeden język zna `18 + 15 − 8 = 25`, więc żadnego nie zna `30 − 25 = 5`. Skala 0/1.
- **Błąd:** `has_num` dawał 1 za alternatywę z 25, poprawkę na 25, `5/2` i `5%`, a 0 za poprawne `30 − (18 + 15 − 8) = 5`.
- **Zmiana i dowód:** odczytuje dokładny wynik z deklaracji lub końca rachunku i rozpoznaje jednostkę „osób”. Qwen: 1 → 1.

### 187. `v-top-lodz-rozum` — sprawdzony

- **Kontrakt:** `Prąd: 3 km/h`, czyli połowa różnicy prędkości względem brzegu `(18 − 12)/2`. Skala 0/1.
- **Błąd:** `number_is` dawał 1 za `3 m/s`, `3/2 km/h`, alternatywę z 15 km/h i poprawkę na 15 km/h.
- **Zmiana i dowód:** wiąże prędkość z prądem i odczytuje dokładny wynik w `km/h` albo równoważnym zapisie słownym. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-6b186a452d53`. Względem manifestu po karcie 150 zmieniły się rubryki 37 kluczy tej partii i karty 133 (poprawka po pełnej regresji). Względem `853d150` zmieniły się 62 rubryki z partii 126–150 i 151–187. Treść zadań bez zmian.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian.
- `tools/v3_audyt.py`: 4/5 kontroli OK, 10 rozjazdów w komentarzach `TASK-SPEC-V3`. Raport jest identyczny z raportem z czystego `853d150`.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru na `ts-6b186a452d53`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie siedem partii zgodnych.
- Powtórka `test_v3_blok8.py` i `test_0856_numery_punktow_listy_nie_sa_odpowiedzia.py` na aktualnym kodzie w WSL: 16 zaliczonych, w tym kontrola odpowiedzi wzorcowych całego rejestru.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 37 min): 9837 zaliczonych, 249 pominiętych, 1 xfail, 30 niepowodzeń. Powtórki wszystkich 30 na tej samej kopii oraz na czystym `853d150` odtworzyły 22 niepowodzenia bazowe.
- Osiem pozostałych przypadków: sześć wariantów `test_0294` (wynik jawnie nazwany błędnym), `test_0683` (kopiowanie polecenia karty 133) oraz B59 (stare oczekiwanie dla karty 179). Po poprawkach przeszło 790 testów, w tym wszystkie 410 prób partii i wszystkie osiem tych przypadków.
- Końcowa powtórka 30 niepowodzeń wraz z próbami obu partii i pokrewnymi regresjami: 731 zaliczonych, 22 niepowodzenia. Lista niepowodzeń jest identyczna z listą z czystego `853d150`.
- Po ostatniej zmianie parsera ponownie przeszedł `test_0856`, który sprawdza odpowiedzi wzorcowe całego rejestru.
