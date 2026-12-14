# Rozszerzenie `core-v1`: karty 151–187

Kontynuacja [kart 126–150](rozszerzenie-core-v1-126-150.md). **Postęp: 0/37 kart sprawdzonych; 0 przyjęć do rdzenia.**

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
| 151 | Liczby | `u-top-nww-1-20` | 5 | kolejka |
| 152 | Logika | `logika-u-kwantyfikatory` | 6 | kolejka |
| 153 | Liczby | `prob-zero-jedynka` | 2 | kolejka |
| 154 | Liczby | `mac-v-wektory-wlasne-macierzy-osobliwej` | 5 | kolejka |
| 155 | Liczby | `basic-mnozenie` | 1 | kolejka |
| 156 | Liczby | `prawd-h-sito-paradoks` | 4 | kolejka |
| 157 | Liczby | `mat-rzad` | 3 | kolejka |
| 158 | Liczby | `basic-pole-kola` | 1 | kolejka |
| 159 | Liczby | `prob-iloczyn-trojki` | 2 | kolejka |
| 160 | Liczby | `mac-u-idempotentna-i-rzut` | 6 | kolejka |
| 161 | Liczby | `mat-uklad-rownan` | 3 | kolejka |
| 162 | Liczby | `prawd-v-pierwsza-szostka` | 5 | kolejka |
| 163 | Liczby | `mat-wartosci-wlasne` | 3 | kolejka |
| 164 | Liczby | `basic-procent` | 1 | kolejka |
| 165 | Liczby | `prawd-u-warunkowanie-na-sumie` | 6 | kolejka |
| 166 | Liczby | `mat-mnozenie` | 2 | kolejka |
| 167 | Liczby | `mat-prawd-karty` | 3 | kolejka |
| 168 | Liczby | `mat-sl-rzad-kolumn` | 2 | kolejka |
| 169 | Liczby | `mat-vhard-3-szeregi` | 5 | kolejka |
| 170 | Liczby | `mat-macierz-odwrotna` | 3 | kolejka |
| 171 | Liczby | `u-top-drogi-siatka` | 5 | kolejka |
| 172 | Liczby | `mac-u-macierz-odwrotna-nie-istnieje` | 6 | kolejka |
| 173 | Liczby | `mat-rownanie-liniowe` | 2 | kolejka |
| 174 | Liczby | `mac-h-wyznacznik-sumy-nie-jest-suma` | 4 | kolejka |
| 175 | Liczby | `basic-ulamek` | 1 | kolejka |
| 176 | Liczby | `basic-dodawanie` | 1 | kolejka |
| 177 | Liczby | `v-top-srednia-harmoniczna` | 5 | kolejka |
| 178 | Liczby | `mat-hard-2-sklada-sie` | 3 | kolejka |
| 179 | Liczby | `mat-ciag-aritmetyczny` | 2 | kolejka |
| 180 | Liczby | `mat-kombinatoryka` | 3 | kolejka |
| 181 | Liczby | `mat-vhard-4-funkcja-kwadratowa` | 5 | kolejka |
| 182 | Liczby | `u-top-cyfry-2-1000` | 5 | kolejka |
| 183 | Liczby | `mat-h-kolejnosc-dzialan-potegi` | 4 | kolejka |
| 184 | Liczby | `mat-geometria-trojkat` | 2 | kolejka |
| 185 | Liczby | `mat-logarytm` | 2 | kolejka |
| 186 | Liczby | `mat-zbior-zbior` | 3 | kolejka |
| 187 | Liczby | `v-top-lodz-rozum` | 5 | kolejka |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_151_187.py`. Wyniki w części „Błąd” mierzymy starym graderem z `HEAD` z chwili rozpoczęcia partii.
