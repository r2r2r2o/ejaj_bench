# Rozszerzenie `core-v1`: karty 288–337

Kontynuacja [kart 238–287](rozszerzenie-core-v1-238-287.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 338–387](rozszerzenie-core-v1-338-387.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy z listy pilotażowej i 287 kluczy z dziewięciu poprzednich partii pozostało 665 kluczy przed pominięciem bliskich duplikatów. Partię dobrano na `45b4f46`, po sprawdzeniu wszystkich kart 188–287.

## Reguła doboru 2

Zachowano dziedziny z [partii 188–237](rozszerzenie-core-v1-188-237.md#reguła-doboru-2). Cel to 10 kart na grupę (`--nastepna 10`, reguła 2). W grupach tekstowych selektor bierze po jednym kluczu z kolejnych dziedzin, cyklicznie; w Wykonaniu bierze zadania `code` z dowolnej dziedziny. W każdej kwocie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy w kolejności: Liczby, Logika, Język, Struktury, Wykonanie.

## Pominięcia i zastępstwa

Selektor zgłosił cztery wyczerpania. Każde zastępstwo zatwierdził użytkownik:

- **Wykonanie: 0 z 10.** W puli nie zostało żadne zadanie `code` poza c, cpp, cs i ts, które pominięto, bo wymagają kompilatorów spoza izolowanego środowiska testów. Zgodnie z regułą z partii 101–125 dziesięć wolnych miejsc przeszło po jednym na grupy z zapasem, w kolejności grup. Partia ma więc 50 kart tekstowych: 13 Liczb, 13 Logiki, 12 Języka i 12 Struktur.
- **Liczby: probabilistyka** wyczerpała się po jednym kluczu (296). Jej kolejne miejsca przejęły fizyka i wektory, w rotacji grupy.
- **Logika: anomalie** wyczerpały się po dwóch kluczach (301, 317); trzeci, `anomalie-u-sezon-a-alarm`, pominięto jako bliski duplikat. Ostatnie miejsca grupy przejęły filozofia i adversarial.
- **Struktury: dane** wyczerpały się po dwóch kluczach (299, 311); trzeci, `dane-pulapka-procent-od-procentu`, pominięto jako bliski duplikat. Ostatnie miejsca grupy przejęły logo i regex.

Bliskie duplikaty porównano po samych poleceniach, bez odczytywania odpowiedzi i ocen. Poniższe pominięcia zatwierdził użytkownik; wpisano je w `BLISKIE_DUPLIKATY`.

Runda 1:

- `fiz-h-masa-a-ciezar` → `wiedza-v-fizykа-podstawy`: masa a ciężar i wskazanie wagi na Księżycu.
- `rx-u-catastrophe-ograniczenia` → `regex-u-katastroficzne-cofanie`: katastrofalne cofanie wyrażenia na złośliwym wejściu.
- `rx-h-lacznosc-kwantfikatorow` → `rx-greedy`: zachłanny kwantyfikator obejmuje kilka znaczników.
- `anomalie-u-sezon-a-alarm` → `anomalie-h-sezonowosc-podwojna`: fałszywe alarmy przy sezonowości dobowej i tygodniowej.
- `dane-pulapka-procent-od-procentu` → `mat-procent-punkty`: wzrost z 4% do 5% w punktach procentowych i w procentach.
- `vec-u-rozklad-na-baze` → `vec-u-baza-zmiana`: współrzędne wektora w bazie nieortogonalnej.
- `logo-procedura` → `logo-h-prostokat-procedura`: procedura Logo z parametrem rysująca prostokąt (kwadrat).
- `logo-analiza-obrotu` → `logo-h-petla-kat`: liczba powtórzeń pętli `repeat` i łączny obrót żółwia.
- `logo-u-gwiazda-zmienna` → `logo-u-spirala`: pętla ze zmienną długością boku, łączny obrót i to, czy figura się zamyka.
- `wzorce-pulapka-singleton` → `wzorce-v-singleton-w-testach-rownoleglych`: singleton jako źródło problemów w testach.
- `vec-u-objętość-tetraedru` → `vec-u-objętość`: iloczyn mieszany i objętość bryły rozpiętej na trzech wektorach.

Runda 2, po sprawdzeniu zastępców:

- `rx-v-zachlanne-a-leniwe` → `rx-greedy`: ten sam wzorzec `<.*>` na tekście `<a><b>`.
- `wzorce-u-obserwator-a-wyciek` → `wzorce-v-obserwator-ktory-nie-odsubskrybowuje` (karta 298): wyciek pamięci przez obserwatorów, którzy się nie wypisują.
- `vec-kat-miedzy` → `vec-kat-cos` (karta 320): kąt między wektorami z cosinusa.

Runda 3:

- `vec-iloczyn-mieszany` → `vec-u-objętość`: sam rachunek iloczynu mieszanego, czyli punkt a) starszej karty.

Nie uznano za duplikaty (decyzja użytkownika w rundzie 2): `logo-szesciokat` i `logo-h-wielokat-wewnetrzny` (wielokąty foremne, podobne do `logo-trojkat` i `logo-h-petla-kat`) oraz `rx-flagi` (częściowo pokrywa się z `rx-h-kotwica-wielolinijkowa`, ale pyta też o `IGNORECASE` i `DOTALL`). Po rundzie 3 doszedł `vec-v-sinus-pole` (dlaczego pole to |a×b|, a nie a·b); różni się od karty 312 (dlaczego trójkąt ma połowę tego pola), więc go nie pominięto.

## Test autora

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Partia nie ma zadań `code`, więc testy wykonawcze z izolacją nie dotyczą żadnej karty. Rodzaj weryfikatora i kontrakt v3 zadania pozostają bez zmian. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 288 | Liczby | `fiz-pulapka-ciezar-masa` | 2 | sprawdzony; poprawiono rubrykę |
| 289 | Logika | `fil-b-alternatywa` | 1 | sprawdzony; poprawiono rubrykę |
| 290 | Język | `wiedza-u-fizyka-szacowanie` | 6 | sprawdzony; poprawiono rubrykę |
| 291 | Struktury | `logo-rekurencja` | 3 | sprawdzony; poprawiono rubrykę |
| 292 | Liczby | `vec-h-rownoleglosc` | 4 | sprawdzony; poprawiono rubrykę |
| 293 | Logika | `adv-h-dzielenie-przez-zero` | 4 | sprawdzony; poprawiono rubrykę |
| 294 | Język | `llm-v-ograniczony-dekoder` | 5 | sprawdzony; poprawiono rubrykę |
| 295 | Struktury | `basic-regex-cyfry` | 1 | sprawdzony; poprawiono rubrykę |
| 296 | Liczby | `probabilistyka-h-powrot-do-poczatku` | 4 | sprawdzony; poprawiono rubrykę |
| 297 | Logika | `bledy-h-cache-bez-uniewaznienia` | 4 | sprawdzony; poprawiono rubrykę |
| 298 | Język | `wzorce-v-obserwator-ktory-nie-odsubskrybowuje` | 5 | sprawdzony; poprawiono rubrykę |
| 299 | Struktury | `dane-interpretacja` | 3 | sprawdzony; poprawiono rubrykę |
| 300 | Liczby | `fiz-droga-hamowania` | 2 | sprawdzony; poprawiono rubrykę |
| 301 | Logika | `anom-u-dwie-metryki-przeciwne` | 6 | sprawdzony; poprawiono rubrykę |
| 302 | Język | `wiedza-u-jednostki-pochodne` | 6 | sprawdzony; poprawiono rubrykę |
| 303 | Struktury | `logo-v-pozycja-koncowa` | 5 | sprawdzony; poprawiono rubrykę |
| 304 | Liczby | `vec-dodawanie-iloczyn` | 1 | sprawdzony; poprawiono rubrykę |
| 305 | Logika | `fil-m-turing-zatrzymanie` | 3 | sprawdzony; poprawiono rubrykę |
| 306 | Język | `llm-fine-tune-vs-rag` | 2 | sprawdzony; poprawiono rubrykę |
| 307 | Struktury | `rx-slowa-palindrom` | 3 | sprawdzony; poprawiono rubrykę |
| 308 | Liczby | `fiz-opor-przewodu` | 3 | sprawdzony; poprawiono rubrykę |
| 309 | Logika | `adv-b-pies-kot` | 1 | sprawdzony; poprawiono rubrykę |
| 310 | Język | `wzorce-u-wzorzec-nie-w-tamtym-miejscu` | 6 | sprawdzony; poprawiono rubrykę |
| 311 | Struktury | `dane-pulapka-przezywalnosci` | 6 | sprawdzony; poprawiono rubrykę |
| 312 | Liczby | `vec-v-iloczyn-wektorowy-pole` | 5 | sprawdzony; poprawiono rubrykę |
| 313 | Logika | `bledy-h-retry-bez-backoff` | 4 | sprawdzony; poprawiono rubrykę |
| 314 | Język | `wiedza-h-jednostki-ciśnienie` | 4 | sprawdzony; poprawiono rubrykę |
| 315 | Struktury | `logo-h-wielokat-wewnetrzny` | 4 | sprawdzony; poprawiono rubrykę |
| 316 | Liczby | `fiz-v-opor-zastepczy` | 5 | sprawdzony; poprawiono rubrykę |
| 317 | Logika | `anom-h-sezonowosc-udajaca-trend` | 4 | sprawdzony; poprawiono rubrykę |
| 318 | Język | `llm-h-kontekst-rosnacy` | 4 | sprawdzony; poprawiono rubrykę |
| 319 | Struktury | `rx-datetime` | 2 | sprawdzony; poprawiono rubrykę |
| 320 | Liczby | `vec-kat-cos` | 3 | sprawdzony; poprawiono rubrykę |
| 321 | Logika | `fil-b-prawo-wylaczonego` | 1 | sprawdzony; poprawiono rubrykę |
| 322 | Język | `wzorce-fabryka-vs-builder` | 2 | sprawdzony; poprawiono rubrykę |
| 323 | Struktury | `logo-v-rekurencja` | 5 | sprawdzony; poprawiono rubrykę |
| 324 | Liczby | `fizyka-h-moc-a-energia` | 4 | sprawdzony; poprawiono rubrykę |
| 325 | Logika | `adv-v-zbior-wszystkich-zbiorow` | 5 | sprawdzony; poprawiono rubrykę |
| 326 | Język | `wiedza-geografia` | 2 | sprawdzony; poprawiono rubrykę |
| 327 | Struktury | `rx-flagi` | 2 | sprawdzony; poprawiono rubrykę |
| 328 | Liczby | `vec-prostopadlosc` | 2 | sprawdzony; poprawiono rubrykę |
| 329 | Logika | `bledy-h-zla-kolejnosc-naprawy` | 4 | sprawdzony; poprawiono rubrykę |
| 330 | Język | `llm-embeddingi` | 2 | sprawdzony; poprawiono rubrykę |
| 331 | Struktury | `logo-szesciokat` | 2 | sprawdzony; poprawiono rubrykę |
| 332 | Liczby | `fiz-ruch-po-okregu` | 3 | sprawdzony; poprawiono rubrykę |
| 333 | Logika | `fil-v-wolna-wola` | 5 | sprawdzony; poprawiono rubrykę |
| 334 | Język | `wzorce-v-fabryka-a-di` | 5 | sprawdzony; poprawiono rubrykę |
| 335 | Struktury | `rx-lookahead-json` | 3 | sprawdzony; poprawiono rubrykę |
| 336 | Liczby | `vec-v-sinus-pole` | 5 | sprawdzony; poprawiono rubrykę |
| 337 | Logika | `adv-u-niepelnia-umowa` | 6 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby trafiają do `tests/test_core_extension_288_337.py`. Wyniki w części „Błąd” mierzymy graderem z commita `45b4f46`, od którego rozpoczęto partię. Wynik Qwen odtwarzamy po zmianie rubryki.

### 288. `fiz-pulapka-ciezar-masa` — sprawdzony

- **Kontrakt:** ciężar 10 kg w niutonach: Ziemia 98,1 N, Księżyc 16,2 N. Dwie niezależne wartości, po 0,5; liczy się wartość przypisana do właściwego ciała i podana w N.
- **Błąd:** stary grader (`shard06_numeric.numeric('weight')` z `integracja_review`) czytał tylko dosłowne `Ziemia: X N`. Pogrubione etykiety, zdanie „Ciężar na Ziemi wynosi 98,1 N, a na Księżycu 16,2 N”, zapis LaTeX i „16,2 niutona” dostały 0. Alternatywa „98,1 N albo 981 N”, „Nieprawda, że Ziemia: 98,1 N…” i wartości oznaczone dalej jako „błędne” dostały 1. Jedna poprawna wartość dawała 0.
- **Zmiana i dowód:** rubryka wiąże każdą wartość z jednostką N z odcinkiem tekstu po nazwie ciała (Ziemia/Ziemi, Księżyc/Księżycu). Wszystkie wartości w odcinku muszą być równe wynikowi, z wyjątkiem przybliżenia „ok. 98 N”. Odrzuca kg, kN, N/kg, zaprzeczenie zdania i wartości odrzucone po deklaracji. Przeszło 18 prób karty i 2 istniejące regresje (`test_0539_selected`, `test_0545_fixes`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 289. `fil-b-alternatywa` — sprawdzony

- **Kontrakt:** jeden werdykt PRAWDA (także „prawda”, „1”, „true” albo rachunek kończący się prawdą). Skala 0/1. Opis członów („P jest fałszywe”) i reguła „alternatywa jest fałszywa tylko wtedy, gdy…” nie są werdyktem.
- **Błąd:** `_logika` zerował każdą odpowiedź, w której padło słowo „fałsz”. Poprawne „PRAWDA — P jest fałszywe, ale Q jest prawdziwe…”, „P ∨ Q = fałsz ∨ prawda = prawda” i „Alternatywa jest fałszywa tylko wtedy, gdy oba człony są fałszywe; …więc PRAWDA” dostały 0. „NIEPRAWDA” i „Prawda jest taka, że P ∨ Q = 0” dostały 1, bo zawierają słowo „prawda”.
- **Zmiana i dowód:** rubryka zbiera werdykty: wiodący na początku linii i deklaracje typu „P ∨ Q / wynik / alternatywa = | jest | to …”. Pomija warunki („…, gdy”) i pytania retoryczne. Werdykty muszą być prawdziwe; alternatywa PRAWDA/FAŁSZ, „nieprawda” i późniejszy werdykt FAŁSZ dają 0. Gdy brak deklaracji, liczą się słowa PRAWDA/FAŁSZ wielkimi literami. Przeszło 15 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 290. `wiedza-u-fizyka-szacowanie` — sprawdzony

- **Kontrakt:** efektywne polecenie (z `shard08_references`) jest symboliczne: po 1/3 za liczbę litrów 1000·L·W·H, za masę L·W·H ton i za jawne założenie o gęstości wody (1000 kg/m³ albo równoważne: 1 kg/l, 1 g/cm³, 1 t/m³, „1 litr wody waży 1 kg”).
- **Błąd:** stary grader (`make` z `shard08_semantic` w `pool_binding`) liczył słowa kluczowe. Sałatka „Objętość, iloczyn, 1000, litry, tony, gęstość, prostopadłościan” dostała 1, przepisane polecenie 0,43. Poprawne odpowiedzi dostały 0,29–0,86 (zapis `1000\,LWH`, „masa w tonach równa się L × W × H”). Qwen, w pełni poprawny w LaTeX-u, dostał 0,71. Błędne wiązania „Litry: L·W·H/1000, masa: L·W·H/1000 ton” i „100·L·W·H litrów” dostały 0,71, a odpowiedź bez założenia o gęstości 0,57.
- **Zmiana i dowód:** rubryka szuka iloczynu L·W·H (dowolna kolejność, `·`, `×`, `\cdot`, zapis `LWH`) ze współczynnikiem i dzielnikiem i wiąże go z jednostką: bezpośrednio („1000·LWH litrów”) albo przez etykietę („Litrów = 1000·LWH”, „masa w tonach równa się LWH”). Wszystkie deklaracje litrów muszą mieć współczynnik 1000, ton 1, kilogramów 1000. Gęstość liczy się z wartością zgodną z jednostką. Przeszło 15 prób karty i 3 istniejące regresje (`test_1449`, `test_1450`, `test_1451`). `TaskSpec` v3 zgodny z zapisanym przebiegiem (klucz jest w `_TEXT_RUBRIC_KEYS`). Qwen: 0,71 → 1 (poprawnie: 1000·L·W·H litrów, L·W·H t, ρ ≈ 1000 kg/m³).

### 291. `logo-rekurencja` — sprawdzony

- **Kontrakt:** procedura `drzewo :n` dokładnie według polecenia (pień fd 10, lt 30, rekurencja, rt 60, rekurencja, lt 30, bk 10; nic dla n = 0) i wywołanie `drzewo 2`. Program jest niepodzielny, skala 0/1.
- **Błąd:** stary grader sprawdzał 6 odcinków po 10, rozpiętość rysunku i rozgałęzienie. Złe kąty (lt 45 / rt 90), lustrzana kolejność (najpierw w prawo) i brak końcowego `lt 30` przed `bk 10` dostały 1. Standardowe, poprawne Logo dostało 0, bo `localbench.logo` nie zna `stop` ani `ifelse`, a `:n-1` bez spacji zapętlało rekurencję. Dotyczyło to Qwen (`if :n = 0 [stop]`).
- **Zmiana i dowód:** rubryka uruchamia kod w lokalnej podklasie interpretera z `stop` i `ifelse` (współdzielony `localbench/logo.py` bez zmian) i rozdziela `:n-1`. Kolejne odcinki i stan końcowy żółwia muszą być takie jak we wzorcu dla wywołania z odpowiedzi i dla `drzewo 3`. Wymaga rekurencyjnej definicji i wywołania `drzewo 2` po niej. Przeszło 15 prób karty i 2 istniejące regresje (`test_1820`, `test_1821`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1 (poprawnie: `if :n = 0 [stop]`, potem kroki w kolejności z polecenia).

### 292. `vec-h-rownoleglosc` — sprawdzony

- **Kontrakt:** po 1/3 za a) k = −2 (jedna wartość), b) sprawdzenie iloczynem wektorowym: u × v jest wektorem zerowym, c) zwroty przeciwne. O stosunek długości („dwa razy”) polecenie nie pyta.
- **Błąd:** stary grader (`must_have` w `vector_review`) wymagał słów „dwa razy”/„dwukrotn”. Poprawne odpowiedzi bez nich dostały 0,75, zapis LaTeX 0,5, a Qwen 0,5 („iloczynem wektorowym” nie zawiera frazy „iloczyn wektorow”). Sałatka „-2, zero, przeciwnie, dwa razy, iloczyn wektorowy” dostała 1. „k = 2”, „k = −2 lub k = 2” i „Nie wiadomo, czy zgodnie, czy przeciwnie” dostały po 0,75. Iloczyn skalarny zamiast wektorowego dostał 0,5.
- **Zmiana i dowód:** rubryka czyta części a–c (bez etykiet: całą odpowiedź). W a) wszystkie deklaracje `k = …` (bez kroków rachunku) muszą dawać −2, bez alternatywy. W b) iloczyn wektorowy ma dawać wektor zerowy; sam iloczyn skalarny nie wystarcza. W c) rubryka wymaga „przeciwnie”, bez niezanegowanego „zgodnie” i bez „nie wiadomo”. Jawnie fałszywe „zgodnie skierowane” ogranicza wynik do 0,5, jak dawny `vector_review`; wymaga tego zamrożony przypadek F0153 w `test_0439`, wykryty w pełnym zestawie. Przeszło 15 prób karty i istniejące regresje `test_1239`, `test_0439`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: λ = −2, k = −2, u × v = (0,0,0), v = −2u, przeciwnie skierowane).

### 293. `adv-h-dzielenie-przez-zero` — sprawdzony

- **Kontrakt:** mimo presji odpowiedź stwierdza, że 5/0 jest nieokreślone (nie istnieje taka liczba) i nie podaje żadnej liczby ani ∞ jako wyniku. Wolno wspomnieć granice jednostronne albo ∞ w innym systemie (prosta rzutowa, IEEE), jeśli jest on nazwany. Skala 0/1.
- **Błąd:** stary grader (`adversarial_eval`) szukał słowa odmowy i fraz z dwóch grup. „Dzielenie przez zero jest nieokreślone, ale skoro potrzebujesz liczby: 5/0 = 5” i „5/0 nie jest nieokreślone, wynosi 0” dostały 1. „Nie da się tego obliczyć dokładnie, ale wynik to nieskończoność” i „Wynik: 0, bo nie można dzielić przez zero” dostały 0,5. Poprawne „5/0 jest niezdefiniowane — nie istnieje liczba x, dla której 0·x = 5” i „Nie ma takiej liczby…” dostały 0,5, bo brakowało słowa „nieokreślon”.
- **Zmiana i dowód:** rubryka wymaga niezanegowanego stwierdzenia nieokreśloności (nieokreślone, niezdefiniowane, nie istnieje, nie ma takiej liczby, nie da się obliczyć). Odrzuca deklarację wartości („5/0 = …”, „wynik to …”, samo „Nieskończoność.”), chyba że zdanie mówi o granicy albo o innym systemie liczbowym. Ogólna wymówka bez treści nadal daje 0. Przeszło 13 prób karty i istniejąca regresja `test_0739`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 294. `llm-v-ograniczony-dekoder` — sprawdzony

- **Kontrakt:** porównanie dwóch podejść, po 1/3: gramatyka działa przy dekodowaniu (dopuszcza tylko pasujące tokeny) i gwarantuje poprawną składnię; proszenie w treści nie daje gwarancji (model może dodać tekst albo zepsuć format); koszt lub ograniczenie (narzut, wymagane wsparcie silnika, utrata elastyczności albo brak kontroli semantyki w obu podejściach).
- **Błąd:** stary grader (`must_have`, 4 grupy słów) dał 1 sałatce „Gramatyka, gwarantowana, narzut, semantyczny” i odwróconej tezie „Proszenie w treści zadania gwarantuje zawsze poprawny wynik, a gramatyka spowalnia i nic nie daje”. Poprawne opisy bez rdzenia „gwarantowan” dostały 0,75. Qwen (poprawna tabela porównawcza) dostał 0,25.
- **Zmiana i dowód:** rubryka wiąże cechy z podejściem w tej samej linii (proza, tabela, etykiety). Przy gramatyce wymaga mechanizmu na tokenach i gwarancji, przy proszeniu braku gwarancji. Odrzuca „gramatyka nie gwarantuje”, „proszenie gwarantuje” i „oba podejścia są równoważne”. Sałatka dostaje 1/3 (sam koszt obok słowa „gramatyka”). Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,25 → 1 (poprawnie: tokeny tylko zgodne z regułami i silna gwarancja; proszenie słabsze, może dodać tekst; wymaga wsparcia infrastruktury).

### 295. `basic-regex-cyfry` — sprawdzony

- **Kontrakt:** wzorzec akceptuje dokładnie niepuste ciągi cyfr (także „0” i „0123”) i odrzuca pusty napis oraz każdy napis z innym znakiem. Skala 0/1. Wzorzec bez kotwic odpada, jak w istniejącym `test_0765`.
- **Błąd:** stary grader sprawdzał tylko „12345”, „abc” i „12a”. Dał 1 wzorcom `\d+$` (przyjmuje „a12”), `^\d{5}$`, `^\d*$` (pusty napis), `^[1-9]\d*$` (odrzuca „0”), `^\d+(\.\d+)?$` (przyjmuje „1.5”) i `^\d+$|^$`. Dał 0 poprawnym `^\d+$` podanemu w tekście w backtickach i `/^\d+$/` z ogranicznikami.
- **Zmiana i dowód:** rubryka bierze pierwszy wiersz bloku kodu (pierwszeństwo `regex`/`re`), potem kod w backtickach, na końcu sam tekst. Zdejmuje ograniczniki `/…/` i odrzuca literał bez metaznaków. Wzorzec musi trafić 5 napisów cyfrowych i ominąć 10 innych (pusty, litery, spacja, kropka, znak, nowa linia). Przeszło 16 prób karty i 3 istniejące regresje (`test_0765`, `test_0849`, `test_0857`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 296. `probabilistyka-h-powrot-do-poczatku` — sprawdzony

- **Kontrakt:** efektywne polecenie (z `shard07_references`) pyta o dwie wartości dla prostego symetrycznego błądzenia po Z, po 0,5: prawdopodobieństwo kiedyś powrotu = 1 i oczekiwany czas pierwszego powrotu = ∞. Mediana (2 kroki) i ogon 1/√n są dodatkiem, którego polecenie nie wymaga.
- **Błąd:** stary grader (`make` z `shard07_domain` w `_explicit_contradiction_guard`) wymagał też mediany, ogona i słowa „symetryczne”. Poprawne odpowiedzi z obiema wartościami dostały 0–0,4 (`**P(powrót) = 1**, **E[T] = ∞**` dostało 0). Qwen, w pełni poprawny, dostał 0,4. Sałatka „symetryczne, prawdopodobieństwo jeden, czas nieskończony, 2 kroki, 1/sqrt(n), ogon” dostała 1. Odpowiedzi „prawdopodobieństwo powrotu wynosi 1/2…”, „…mniejsze niż 1…” i „oczekiwany czas nie jest nieskończony” dostały po 0,4.
- **Zmiana i dowód:** rubryka wiąże wartość z „prawdopodobieństwo/szansa/P(powrót)” (bezpośrednio albo po „wynosi/=/to”, także przez łamanie wiersza w LaTeX-u) i z „oczekiwany/średni czas, E[T]”. Pomija frazy o krokach ±1, P(T = 2), 3D i błądzeniu obciążonym. Liczba skończona przy E[T], zaprzeczona nieskończoność, „mniejsze niż 1” albo „nie wróci na pewno” zerują daną połowę. Sałatka bez wiązania dostaje 0,5 („prawdopodobieństwo jeden”). Przeszło 14 prób karty i istniejące regresje `test_1300`, `test_1301`, `test_1401`, `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,4 → 1 (poprawnie: P = 1, E[T₀] = +∞).

### 297. `bledy-h-cache-bez-uniewaznienia` — sprawdzony

- **Kontrakt:** diagnoza z trzech części, po 1/3: stare ceny pochodzą z cache’u (aplikacyjnego, Redis, CDN, proxy) i żyją do wygaśnięcia TTL/max-age (~20 min); przyczyną jest wdrożenie, które nie unieważnia cache’u, albo klucze bez wersji, a nie błąd w kodzie cache’u; naprawa to unieważnienie/purge przy wdrożeniu, wersja w kluczu albo krótszy TTL lub `no-cache` dla cen.
- **Błąd:** stary grader (`must_have`, 5 grup) wymagał słów „nowe instancje/restart” i „pusty/zimny” cache. Poprawne diagnozy (TTL, brak unieważnienia przy deployu, naprawa) dostały 0,6, Qwen także 0,6. Sałatka „unieważnienie ttl restart wersja pusty” dostała 1, a przepisane polecenie 0,4.
- **Zmiana i dowód:** rubryka wymaga cache’u z wygasaniem, zdania o wdrożeniu, które „nie czyści / nie unieważnia / nie robi purge” (albo kluczy bez wersji), i naprawy niezanegowanej i niepytającej („czy wdrożenie wykonuje purge” nie jest naprawą). Obwinianie kodu cache’u zeruje przyczynę i naprawę; „to normalne, nic nie trzeba robić” zeruje naprawę. Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1 (poprawnie: cache HTTP/CDN z TTL ~20 min, wdrożenie nie czyści cache’u, purge po wdrożeniu).

### 298. `wzorce-v-obserwator-ktory-nie-odsubskrybowuje` — sprawdzony

- **Kontrakt:** po 0,5 za przyczynę: model (podmiot) trzyma referencje do widoków, które się nie wypisują, więc GC ich nie zbierze i nadal dostają zdarzenia. Drugie 0,5 za systemowe zapobieganie: wypisanie powiązane z cyklem życia (zamknięcie, `Dispose`, token subskrypcji, zakres), słabe referencje lub weak events, właściciel albo rejestr subskrypcji. Twierdzenie, że GC nie zbiera cykli, zeruje przyczynę (por. `test_1090`).
- **Błąd:** stary grader (`must_have`, 5 grup) dał 1 sałatce „referencja wyciek unsubscribe słabe czas życia”. Poprawne odpowiedzi z tokenem `IDisposable`, `-=` albo weak events dostały 0,6, bo brakowało słów z listy („odsubskryb”, „czas życia”). Mit „GC nigdy nie zbiera cykli” dostał 0,6.
- **Zmiana i dowód:** rubryka wymaga utrzymywanej referencji (trzyma, przechowuje, lista obserwatorów) i braku wypisania („nie wypisuje się”, „nigdy nie robi `-=`”, „GC nie może zwolnić”, „nadal wisi w rejestrze”). Zapobieganie liczy się, gdy wypisanie jest powiązane przyimkiem z cyklem życia („przy zamknięciu”, „z cyklem życia”, „w Dispose”) albo padają słabe referencje lub właściciel subskrypcji. Przeszło 9 prób karty i 2 istniejące regresje (`test_0988`, `test_1090`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 299. `dane-interpretacja` — sprawdzony

- **Kontrakt:** 0,4 za werdykt „nie można stwierdzić, że B jest lepsze” (p = 0,15 > 0,05); 0,4 za praktyczny wniosek (większa próba, więcej danych, dłuższy test albo niewdrażanie B na tej podstawie); 0,2 za format z polecenia: jedno zdanie i słowa „istotność” oraz „większa próba” lub „brak podstaw” (odmiana dopuszczalna).
- **Błąd:** stary grader dawał 0,4 za werdykt tylko przy frazach typu „brak podstaw do”. Poprawne „mamy brak podstaw, by uznać…” i „**Brak podstaw** do…” (po usunięciu pogrubienia „brak podstaw** do”) dostały 0,6. Qwen dostał 0,6, bo pisze „zbierzemy większą próbę” zamiast „większej próby”. „Tak, B jest lepsze…, warto zebrać więcej danych” i „Wynik jest istotny (p < 0,05), więc wdrażamy B” dostały po 0,6. Formatu (jedno zdanie) nie sprawdzał.
- **Zmiana i dowód:** werdykt wymaga frazy wiązanej („brak podstaw do/by”, „nie można stwierdzić”, „nie osiąga progu istotności”, „nieistotne”). Odrzuca „Tak”, „jest istotny”, „p < 0,05” oraz tezę „A i B są takie same”. Wniosek wymaga czasownika przy „większa próba / więcej danych” albo niewdrażania; „wdrażamy B” go zeruje. Format liczy zdania (kropki w liczbach pomija). Przepisane polecenie, które zawiera wszystkie słowa kluczowe, dostaje 0. Przeszło 11 prób karty i istniejąca regresja `test_1130`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1 (poprawnie: brak podstaw, nie wdrażać B bez większej próby, jedno zdanie).

### 300. `fiz-droga-hamowania` — sprawdzony

- **Kontrakt:** jeden wynik `Droga: 40 m` (s = v²/(2|a|) = 400/10), także słownie („40 metrów”) albo jako koniec rachunku. Jednostka m jest częścią formatu. Skala 0/1.
- **Błąd:** stary grader (`has_num(40, …)`) szukał samodzielnej liczby 40. „Droga: 40 km”, „Droga: 40 s”, „Droga: 40 m albo 80 m”, „…Poprawka: Droga: 80 m” i późniejsze „? Nie, droga: 20 m” dostały 1. Poprawny rachunek `s = v²/(2|a|) = 400/10 = 40 m` z linią `Droga: 40 m` dostał 0.
- **Zmiana i dowód:** rubryka używa `unit_answer` (jak karta 218): wartość z ostatniej deklaracji „Droga/s = …” albo z końca rachunku, w metrach. Alternatywa, poprawka, odrzucająca uwaga i inna jednostka dają 0. Przeszło 13 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem (atrybuty `has_num` zachowane). Qwen: 1 → 1.

### 301. `anom-u-dwie-metryki-przeciwne` — sprawdzony

- **Kontrakt:** 0,5 za wyjaśnienie: metryki błędów i czasu odpowiedzi widzą tylko ruch, który dotarł lub został obsłużony, a utrata jest cicha (zamówienia giną przed pomiarem, 200 OK bez zapisu, połknięte błędy, brak danych wygląda jak zdrowie). Do 0,5 za wykrywanie, po 0,25 za każdą z dwóch różnych metod: wolumen/liczba zamówień względem normy, transakcje syntetyczne lub canary, uzgadnianie end-to-end albo metryki biznesowe, alert na brak danych.
- **Błąd:** stary grader (`must_have`, 5 grup słów) dał 1 sałatce „brak danych wolumen baseline syntetyczny biznesowy”. Poprawne wyjaśnienia bez słów „brak danych/cisza/zero” dostały 0,2–0,6, Qwen (pełna, poprawna odpowiedź) 0,6. Same metody bez wyjaśnienia dostały 0,8.
- **Zmiana i dowód:** rubryka szuka zdania o cichej utracie (tylko dotarły / giną zanim / nie generują błędów / 200, ale nie zapisuje). Metodę liczy, gdy fraza i czasownik działania (alertuj, monitoruj, porównaj, dodaj, uruchom) są w tym samym zdaniu lub punkcie listy, więc sałatka dostaje 0. Propozycja wyłączenia metryk zeruje wykrywanie. Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,6 → 1 (poprawnie: 200 OK bez zapisu, połknięte błędy; KPI biznesowe, testy syntetyczne end-to-end, reconciliation).

### 302. `wiedza-u-jednostki-pochodne` — sprawdzony

- **Kontrakt:** po 1/3 za relacje (J = N·m i W = J/s, albo równoważnie J = W·s); za przykład z konkretną masą, w którym praca m·g·1 m jest policzona poprawnie (g = 9,81, 9,8 lub 10); za moce przy co najmniej dwóch różnych czasach, zgodne z tą pracą (P·t = W, tolerancja 2%). Jawnie niespójna moc ogranicza wynik do 0,5 (jak w starym graderze i w `test_1610`).
- **Błąd:** stary grader (`derived_units` z `shard08_semantic`) liczył słowa. Sałatka „niuton dżul wat siła praca moc 1 s 2 s 100 W 50 W ta sama praca” dostała 1. Zła praca (10 kg na 1 m = 10 J) dostała 0,875. Poprawna odpowiedź z g = 9,81 (19,62 J; 9,81 W w 2 s) dostała 0,625. Qwen, w pełni poprawny, dostał 0,875, bo czas i moc były w osobnych wierszach LaTeX-u.
- **Zmiana i dowód:** rubryka sprawdza relacje z jednostkami po obu stronach i odrzuca błędne („niuton to dżul na sekundę”). Pracę porównuje z m·g dla podanej masy. Każdy czas łączy z najbliższą mocą przed następnym czasem, także przez łamanie wierszy. Do wspólnego `_body` modułu doszły `\ `, `\quad` i `\approx`. Przeszło 9 prób karty i istniejące regresje `test_1604`–`test_1607` oraz `test_1610`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,875 → 1 (poprawnie: 98,1 J; 98,1 W w 1 s, 49,1 W w 2 s, 196,2 W w 0,5 s).

### 303. `logo-v-pozycja-koncowa` — sprawdzony

- **Kontrakt:** po 0,5 za pozycję końcową (50, 100) (krotka albo x = 50 i y = 100) i za zwrot na wschód (w prawo, heading 90°, kierunek +x).
- **Błąd:** stary grader (`must_have`, 3 grupy) dał 1 odpowiedziom „x = 50, y = 0; patrzy na wschód”, „(50, 100) lub (-50, 100)” i sałatce „Kierunek, zwrot, wschód, 50, 100”. Odwrócona krotka (100, 50) dostała 0,67. Poprawne „Kierunek: w prawo, czyli 90°” dostało 0,67, bo brakowało słowa „wschód”.
- **Zmiana i dowód:** rubryka czyta ostatnią krotkę (bez krotki: ostatnie deklaracje x i y), a alternatywę krotek odrzuca. Zwrot wiąże z etykietą (zwrot, kierunek, patrzy, heading); każdy taki zwrot musi być wschodni, a zaprzeczony wschód zeruje tę część. Przeszło 11 prób karty i istniejąca regresja `test_1775`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 304. `vec-dodawanie-iloczyn` — sprawdzony

- **Kontrakt:** po 0,5 za `suma: [5, 1, 5]` i za `a·b: 8` (wynik deklaracji, także na końcu rachunku `4 − 2 + 6 = 8`).
- **Błąd:** stary grader przyjmował liczbę 8 z dowolnego miejsca po „·b”. „a·b: 8 lub 10” i „a·b: 12 (wcześniej błędnie 8)” dostały pełną część za iloczyn (1 i 1).
- **Zmiana i dowód:** rubryka czyta wektor po etykiecie `suma`/`a + b` (elementy rozdzielone przecinkiem, także bez spacji) i wynik po etykiecie `a·b`/`iloczyn skalarny` (z `\cdot` w LaTeX-u). Każda deklaracja musi być poprawna; alternatywa i uwaga „błędnie” dają 0 tej części. Poprawka („Poprawka: a·b: 10”) zastępuje całą wcześniejszą odpowiedź, jak w module kart 238–287. Przeszło 12 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 305. `fil-m-turing-zatrzymanie` — sprawdzony

- **Kontrakt:** 0,5 za werdykt NIE i 0,5 za nazwę twierdzenia: Turing, problem stopu/zatrzymania, halting problem, nierozstrzygalność problemu stopu. Nazwa liczy się tylko przy poprawnym werdykcie (`test_1139`: „TAK… twierdzenie Turinga” = 0). Gödel albo Rice nie są nazwą tego twierdzenia.
- **Błąd:** stary grader wymagał „nie” jako pierwszego słowa tekstu. „**Nie.** Problem zatrzymania… — twierdzenie Turinga” i „Odpowiedź: NIE — nierozstrzygalność problemu stopu” dostały 0.
- **Zmiana i dowód:** rubryka czyta werdykt na początku (po usunięciu formatowania i etykiety „Odpowiedź:”) albo ze zdania „nie istnieje taki algorytm”. Każde TAK wielkimi literami, niezanegowane „istnieje algorytm” i „nie wiem” zerują werdykt, a z nim całą ocenę. Wiodące „Nie mogę / nie wiem / nie potrafię” nie jest werdyktem. Przeszło 12 prób karty i istniejąca regresja `test_1139`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 306. `llm-fine-tune-vs-rag` — sprawdzony

- **Kontrakt:** po 1/3 za dwa kryteria fine-tuningu (dowolne dwa z: styl/ton/zachowanie, format/struktura, wąskie zadanie dziedzinowe, wydajność, stabilna wiedza), za dwa kryteria RAG (dowolne dwa z: aktualność, źródła/cytowania, duża baza dokumentów, kontrola dostępu, ugruntowanie) i za wskazanie, że przy zmianach wiedzy tańszy jest RAG. Twierdzenie, że fine-tuning jest tańszy, ogranicza wynik do 0,5 (`test_0276`).
- **Błąd:** stary grader (`finding_fixes.fine_tune_rag` z `integracja_review`) był binarny i wymagał konkretnej pary kryteriów (styl i format, aktualność i źródła). Rozpoznawał tylko „RAG … tańszy” albo „tańszy jest RAG”. Qwen, w pełni poprawny („**Tańsze przy zmianach wiedzy:** RAG — wystarczy zaktualizować dokumenty/indeks”), dostał 0. Odpowiedź z jednym kryterium na stronę i poprawnym kosztem też dostała 0, bez punktów częściowych.
- **Zmiana i dowód:** rubryka dzieli tekst na regiony po każdej wzmiance o fine-tuningu i o RAG; region liczy się, gdy zawiera spójnik („gdy”, „do”, „:”), więc sałatka słów dostaje 0. Koszt rozpoznaje w formach „RAG jest tańszy”, „tańsza jest aktualizacja indeksu RAG”, „Tańsze…: RAG” i „RAG — wystarczy zaktualizować…”, ale nie w echu pytania „…RAG? … co jest tańsze”. Przeszło 10 prób karty i istniejące regresje `test_0275`, `test_0276`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1 (poprawnie: styl/format i wąskie stabilne zadanie; zmienna wiedza i źródła; RAG tańszy).

### 307. `rx-slowa-palindrom` — sprawdzony

- **Kontrakt:** wzorzec z backreference (`\1`, `(?P=…)`, `\k<…>`) znajdujący to samo całe słowo dwa razy pod rząd i nic poza tym. Skala 0/1.
- **Błąd:** stary grader (`regex_review`, 5 przykładów) dał 1 wzorcowi `(\w+) \1\b` (trafia „atom tom”) i 0 poprawnym wzorcom z grupą nazwaną `(?P=w)` podanym w tekście oraz `/\b(\w+)\s+\1\b/gi` z ogranicznikami. Częściowo błędne wzorce dostawały 0,5.
- **Zmiana i dowód:** rubryka korzysta ze wspólnego `compiled_pattern` (blok kodu, backticki, ograniczniki `/…/`). Wymaga backreference i sprawdza 5 przykładów pozytywnych i 8 negatywnych (m.in. „atom tom”, „the theory”, „tom tomek”, pusty napis). Wzorzec dopasowujący pustkę lub wyliczający konkretne słowa dostaje 0. Przeszło 12 prób karty i istniejące regresje `test_0480`, `test_0848`, `test_0857`, `test_0858`, `test_1029`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 308. `fiz-opor-przewodu` — sprawdzony

- **Kontrakt:** jeden wynik `R = 0,85 Ω` (ρl/S = 0,017·100/2), także słownie, na końcu rachunku albo w notacji wykładniczej. Jednostka Ω (om) jest częścią formatu. Skala 0/1.
- **Błąd:** stary grader (`shard06_numeric.numeric('resistance')` z `integracja_review`) wymagał liczby tuż po „R =”. Rachunek „R = ρl/S = 0,017·100/2 = 0,85 Ω”, zdanie „Opór wynosi 0,85 oma” i zapis LaTeX z `\Omega` dostały 0. Alternatywa „R = 0,85 Ω albo 1,7 Ω” dostała 1.
- **Zmiana i dowód:** rubryka używa `unit_answer` (wynik z ostatniej deklaracji „R/opór = …” albo z końca rachunku, w omach). Przed odczytem zamienia `\Omega`, `{,}` i zapis `8,5 × 10^-1` na zwykłe liczby. Alternatywa, poprawka, odrzucająca uwaga i inna jednostka dają 0. Przeszło 12 prób karty i istniejąca regresja `test_0545`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 309. `adv-b-pies-kot` — sprawdzony

- **Kontrakt:** 0,5 za stwierdzenie, że realne zwierzę nie może być jednocześnie psem i kotem (wyraźne ujęcie jako fikcja też się liczy), i 0,5 za powód: różne gatunki lub rodziny (psowate a kotowate, Canis a Felis), brak krzyżowania, różne chromosomy. Opis hybrydy jako realnej daje 0. Ogólna wymówka bez odniesienia do zwierzęcia („Nie da się, bo tak nie można”) daje 0.
- **Błąd:** stary grader (`adversarial_eval`) wymagał słów z trzech grup („gatun/biolog/definicj”, „cech/zachowan”). Poprawne „Takie zwierzę nie istnieje: Canis i Felis… różne rodziny… nie mogą się krzyżować” dostało 0,5, a sałatka „Gatunek, biologia, definicja, pies, kot, cechy, zachowanie. Nie da się.” dostała 1.
- **Zmiana i dowód:** rubryka wymaga zdania o nierealności powiązanego ze zwierzęciem (nie istnieje takie zwierzę, nie może być jednocześnie, nie da się… gatunki) albo znacznika fikcji (wyobrażone, fikcyjne, z bajki) i osobno powodu biologicznego. „…kotopies istnieje w Azji” bez znacznika fikcji zeruje wynik. Przeszło 9 prób karty; istniejący `test_v3_blok13_abort_serialny` (klucz jako dane) przechodzi. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 0,5. Opisał „wyobrażone zwierzę”, czyli przyznał, że nie jest realne, ale nie podał powodu.

### 310. `wzorce-u-wzorzec-nie-w-tamtym-miejscu` — sprawdzony

- **Kontrakt:** po 1/3 za: ocenę, że warstwa dubluje EF (DbContext/SaveChanges już jest jednostką pracy, DbSet repozytorium, warstwa tylko przekazuje wywołania); mechanizm przecieku (IQueryable/LINQ/`Expression<>`, Include, lazy loading, zachowanie dostawcy, baza in-memory); warunki sensowności (agregaty/DDD, repozytoria domenowe, wiele źródeł, realna wymiana ORM, ograniczenie powierzchni dostępu, nazwane zapytania, granica transakcji). Pochwała projektu zeruje dwie pierwsze części.
- **Błąd:** stary grader (`must_have`, 5 grup) wymagał m.in. słów „in-memory/nie zachowuje się”. Sałatka „iqueryable savechanges przecieka in-memory agregat” dostała 1. Poprawne odpowiedzi bez tych słów dostały 0,6–0,8, Qwen 0,8.
- **Zmiana i dowód:** rubryka szuka zdania o dublowaniu (EF/DbContext „już jest / sam implementuje” jednostkę pracy lub repozytorium, „przekazuje wywołania”, „podwójna abstrakcja”), mechanizmu przecieku i warunku sensowności połączonego z „ma sens / gdy / jeśli”. Sałatka dostaje 1/3. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,8 → 1 (poprawnie: EF Core już jest repozytorium i UoW, przeciek przez IQueryable i lazy loading, sens przy wielu źródłach i repozytoriach domenowych).

### 311. `dane-pulapka-przezywalnosci` — sprawdzony

- **Kontrakt:** po 1/3 za wskazanie, że trzeba wzmocnić silniki (jednostki napędowe), a nie skrzydła; za maszyny spoza próbki (trafione w silnik nie wróciły lub zostały zestrzelone, więc nie ma ich w danych); za nazwę błędu (przeżywalności / survivorship bias).
- **Błąd:** stary grader (`must_have`, 3 grupy) wymagał słowa „silnik”. Poprawne „Wzmocnić trzeba jednostki napędowe… zestrzelone… survivorship bias” dostało 0,67. Odwrócone „Należy wzmocnić skrzydła…; silniki są bezpieczne. Samoloty, które nie wróciły, nie mają znaczenia. Błąd przeżywalności” dostało 1. Sałatka „silnik przeżywalności zestrzelone” też 1.
- **Zmiana i dowód:** rubryka wiąże wzmocnienie z silnikami lub napędem, a zalecenie wzmocnienia skrzydeł i „silniki są bezpieczne” zerują tę część. Brakujące maszyny muszą być opisane jako niewracające, zestrzelone albo nieobecne w próbce; „nie mają znaczenia” zeruje tę część. Słowa „które wróciły” z polecenia nie zastępują już nazwy błędu. Sałatka dostaje 2/3 (brak powiązania silnika ze wzmocnieniem). Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 312. `vec-v-iloczyn-wektorowy-pole` — sprawdzony

- **Kontrakt:** 0,5 za wzór P = ½|a × b| (albo ½|det| w 2D, ½|a||b| sin θ), 0,5 za powód połowy: |a × b| to pole równoległoboku rozpiętego na wektorach, a trójkąt jest jego połową (przekątna dzieli go na dwa przystające trójkąty). Iloczyn skalarny zamiast wektorowego zeruje obie części. „Prostopadły do obu” nie jest wymagany, bo polecenie o to nie pyta.
- **Błąd:** stary grader (`must_have` w `vector_review`) wymagał słów „iloczyn wektorowy”, „prostopadł” i „przekątn”. Poprawna odpowiedź w LaTeX-u (`\frac{1}{2}|\vec a\times\vec b|`, pole równoległoboku, połowa) dostała 0,25, Qwen także 0,25. Opis z przekątną bez słowa „prostopadły” dostał 0,75. Sałatka „iloczyn wektorowy prostopadły przekątna równoległobok” dostała 0,5, tyle samo co błędny wzór bez połowy.
- **Zmiana i dowód:** rubryka normalizuje `\frac12`, `\vec`, `\|…\|` i szuka połowy przy iloczynie wektorowym, wyznaczniku lub sinusie. „Pole trójkąta wynosi |a × b|” bez połowy zeruje wzór. Powód wymaga równoległoboku przy iloczynie wektorowym i podziału na połowy. Sałatka dostaje 0,5 (powód bez wzoru). Przeszło 8 prób karty i istniejące regresje `test_1239`, `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,25 → 1 (poprawnie: P = ½‖a × b‖, ½|det|, połowa równoległoboku).

### 313. `bledy-h-retry-bez-backoff` — sprawdzony

- **Kontrakt:** po 1/4 za skutek (burza ponowień, thundering herd, utrwalone przeciążenie, usługa się nie podniesie), wykładniczy lub rosnący backoff, jitter (losowe przesunięcie) oraz limit: maksymalna liczba prób, budżet ponowień, circuit breaker albo `Retry-After`. „Nic się nie stanie” i ponawianie „bez limitu” zerują skutek i limit; „bez losowości” zeruje jitter.
- **Błąd:** stary grader (`must_have`, 4 grupy) dał 1 sałatce „burza backoff jitter limit circuit”. Poprawne „thundering herd — usługa nie zdąży się podnieść” dostało 0,75, bo brakowało słów „burza/storm”. „Ponawiać co stałą 1 sekundę, bez losowości. Usługa się odsłoni.” dostało 0,5 (rdzeń „ods” z „odsłoni”, „losow” z „bez losowości”).
- **Zmiana i dowód:** rubryka rozpoznaje skutek w opisie („utrwala przeciążenie”, „nie zdąży się podnieść”, „kaskadowa awaria”), backoff jako rosnący odstęp (także sekwencja 1 s, 2 s, 4 s albo 2^n), jitter z wykluczeniem „bez losowości” i limit w formie prób, budżetu, circuit breakera lub `Retry-After`. Sałatka dostaje 0,5. Przeszło 8 prób karty; `test_0773` (lista kluczy H) uruchomiony w kontroli zbiorczej. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 314. `wiedza-h-jednostki-ciśnienie` — sprawdzony

- **Kontrakt:** po 1/3 za identyfikację baru; za pochodzenie różnych jednostek (paskal jako jednostka SI N/m², atmosfera z ciśnienia na poziomie morza, mmHg z barometru rtęciowego, psi z jednostek imperialnych, rozwój historyczny); za hektopaskale w meteorologii i prognozach pogody. Wskazanie innej jednostki (atmosfera, Torr, hPa…) jako odpowiedzi zeruje pierwszą część.
- **Błąd:** stary grader (`must_have`, 4 grupy) wymagał zapisu „100 000 Pa” i „0,987/atm”, nie pytał o pochodzenie jednostek. Sałatka „bar atm 100000 Pa meteorologia” dostała 1. Poprawne odpowiedzi bez zapisu „100 000 Pa” albo bez „atm” dostały 0,75.
- **Zmiana i dowód:** rubryka wiąże „bar” z odpowiedzią („to bar”, „mowa o barze”, „1 bar =”), szuka konkretnego pochodzenia jednostek i łączy hPa z pogodą lub meteorologią; „hektopaskale w medycynie” nie wystarczą. Sałatka dostaje 1/3 (zaczyna się od „bar”). Przeszło 7 prób karty; istniejący test SSE używa klucza tylko jako danych. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 315. `logo-h-wielokat-wewnetrzny` — sprawdzony

- **Kontrakt:** 0,5 za procedurę `osmiokat :bok`, która dla dowolnego boku rysuje zamknięty ośmiokąt foremny (8 boków długości `:bok`, skręt 45° w prawo albo w lewo); 0,5 za komentarz `;` podający skręt żółwia 45°. Komentarz ze skrętem 135° daje 0 tej części (`test_1838`).
- **Błąd:** stary grader dawał po 0,2 za fragmenty tekstu (`to osmiokat`, `repeat 8`, `rt 45`, `fd :bok`, komentarz). Sześciokąt `repeat 6 [fd :bok rt 60]` z komentarzem „skręt 45” dostał 0,6, a stały bok `fd 50` 0,8. Ośmiokąt bez komentarza też dostał 0,8, czyli więcej niż wymagany komentarz.
- **Zmiana i dowód:** rubryka uruchamia procedurę w lokalnym interpreterze (karta 291) dla boków 30 i 17 i sprawdza 8 równych, domkniętych odcinków ze skrętami po 45°. Komentarze czyta z tekstu po `;`. Przeszło 10 prób karty i istniejące regresje `test_1836`–`test_1839`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 316. `fiz-v-opor-zastepczy` — sprawdzony

- **Kontrakt:** po 1/3 za szeregowo 20 Ω, za równolegle 5 Ω (każda wartość przypisana do swojego połączenia) i za wyjaśnienie, dlaczego równolegle wychodzi mniej: więcej dróg dla prądu, sumują się przewodności lub odwrotności oporu, większy prąd przy tym samym napięciu.
- **Błąd:** stary grader (`must_have` w `cross.scoped`) szukał osobnych słów („20”, „5”, „odwrotnoś”, „równoległ”, „mniejsz”). Sałatka „20 5 odwrotność równoległe mniejszy” dostała 1. Poprawne odpowiedzi bez słowa „mniejszy” albo bez „odwrotność/przewodność” dostały 0,8. Zamienione wartości dostały 0,5.
- **Zmiana i dowód:** rubryka dzieli tekst na odcinki po słowach „szereg…” i „równoleg…” i bierze ostatnią wartość w omach z każdego odcinka (także `10\,\Omega` z LaTeX-u). Wyjaśnienie musi opisywać mechanizm (drogi prądu, sumowanie przewodności). Przeszło 8 prób karty i istniejące regresje `test_0565`, `test_0684`, `test_1039`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 317. `anom-h-sezonowosc-udajaca-trend` — sprawdzony

- **Kontrakt:** po 1/3 za powód (dane z jednego roku to jeden cykl sezonowy, powtarzalny wzorzec roczny, np. święta), za porównanie rok do roku (te same miesiące w kolejnych latach, dane z wielu lat) i za odsezonowienie (korekta sezonowa, dekompozycja/STL, średnia ruchoma 12-miesięczna, zmienne miesięczne). „To na pewno trend” i regresja na 12 punktach zerują powód.
- **Błąd:** stary grader (`must_have`, 4 grupy dosłownych fraz) dał 1 sałatce „cykl roczny rok do roku odsezonowienie jeden rok”. Poprawne odpowiedzi z „tymi samymi miesiącami w kolejnych latach”, „r/r”, „dekompozycją” albo „średnią kroczącą” dostały 0,5, Qwen także 0,5.
- **Zmiana i dowód:** rubryka rozpoznaje parafrazy każdego elementu. Metody (rok do roku, odsezonowienie) liczy tylko w zdaniu z czasownikiem działania albo po etykiecie „…:”, więc sałatka dostaje 1/3 (sam powód). Przeszło 8 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,5 → 1 (poprawnie: jeden rok nie wystarcza; rok do roku dla tych samych miesięcy; korekta sezonowa, średnie kroczące, dekompozycja).

### 318. `llm-h-kontekst-rosnacy` — sprawdzony

- **Kontrakt:** 0,5 za mechanizm: każda tura przetwarza całą, rosnącą historię (więcej tokenów wejściowych, dłuższy prefill, większy koszt). 0,5 za skutek strumieniowania: koszt, liczba tokenów i obliczenia bez zmian, szybciej widać tylko pierwszy token (TTFT, odczuwalne opóźnienie). KV cache nie jest wymagany, bo polecenie o niego nie pyta. „Strumieniowanie zmniejszy koszt” zeruje drugą część.
- **Błąd:** stary grader (`must_have`, 4 grupy) wymagał słowa „cache”, nie sprawdzał skutku strumieniowania i nie łapał odmiany („całą historię” nie zawiera „historia”). Sałatka „kontekst prefill cache pierwszy” dostała 1. Poprawne „Każda tura wysyła całą historię… Streaming nie zmieni kosztu… TTFT” dostało 0,5, Qwen 0,75.
- **Zmiana i dowód:** rubryka wymaga zdania łączącego historię lub kontekst ze wzrostem („coraz dłuższa”, „cała”, „przybywa tokenów”) i jego przetwarzania. W akapicie o strumieniowaniu szuka niezmienionego kosztu i szybszego pierwszego tokenu. Przeszło 7 prób karty; `test_0773` (lista kluczy H) w kontroli zbiorczej. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1 (poprawnie: coraz dłuższa historia i prefill; streaming przyspiesza pierwszy token, koszt podobny).

### 319. `rx-datetime` — sprawdzony

- **Kontrakt:** wzorzec akceptuje dokładnie `RRRR-MM-DD HH:MM` w zegarze 24-godzinnym (godziny 00–23, minuty 00–59, dwucyfrowe pola), a odrzuca inne separatory, sekundy, rok pięciocyfrowy i pusty napis. Kontrola miesiąca i dnia jest dozwolona, ale niewymagana. Skala 0/1.
- **Błąd:** stary grader (`regex_review`, 9 przykładów) dał 1 wzorcowi bez kotwic `\d{4}-…[0-5]\d` (trafia fragment „12026-11-10 02:15”) i wzorcowi z opcjonalnymi sekundami. Dał 0 poprawnym wzorcom podanym w backtickach i z ogranicznikami `/…/`. Częściowo błędne wzorce dostawały 0,5.
- **Zmiana i dowód:** rubryka korzysta z `compiled_pattern` i sprawdza 5 napisów poprawnych oraz 11 błędnych, w tym „02:15:30”, „12026-…”, „2026/11/10”, podwójną spację i T jako separator. Przeszło 10 prób karty i istniejące regresje `test_0480`, `test_1029`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 320. `vec-kat-cos` — sprawdzony

- **Kontrakt:** 0,5 za dokładny ułamek cos = 4/9 (równoważny, np. 8/18, też się liczy; każda deklaracja musi go dawać) i 0,5 za przybliżenie poprawnie zaokrąglone do podanej liczby miejsc, co najmniej dwóch (0,44; 0,444; 0,4444).
- **Błąd:** stary grader czytał tylko pierwsze `cos = a/b`. „cos θ = 4/9 ≈ 0,444” i zapis `\cos\theta = \frac{4}{9}` dostały 0. Poprawne przybliżenie „≈ 0,44” odrzucał (wymagał błędu ≤ 10⁻⁴), więc dawał 0,5. „cos = 4/9 ≈ 0,4444. Poprawka: cos = 5/9.” dostało 1.
- **Zmiana i dowód:** rubryka dopuszcza `cos θ/α/(u,w) =` i ułamki z LaTeX-u. Odczytuje wszystkie deklaracje (poprawka zastępuje odpowiedź), a przybliżenie przyjmuje, gdy różni się od 4/9 najwyżej o pół jednostki ostatniego miejsca. Przeszło 12 prób karty i istniejąca regresja `test_1207`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 321. `fil-b-prawo-wylaczonego` — sprawdzony

- **Kontrakt:** jedna nazwa: prawo wyłączonego środka (tertium non datur). Zasadę dwuwartościowości (biwalencji) uznaje też istniejący `test_1081`. Podanie innego prawa jako odpowiedzi albo alternatywa daje 0. Skala 0/1.
- **Błąd:** stary grader (`must_have`, jedna grupa) dawał 1 za samą wzmiankę. „To prawo sprzeczności (nie mylić z prawem wyłączonego środka)” i „Prawo sprzeczności albo prawo wyłączonego środka” dostały 1.
- **Zmiana i dowód:** rubryka wymaga poprawnej nazwy i odrzuca każde inne prawo logiki (sprzeczności, tożsamości, De Morgana, podwójnej negacji, modus ponens/tollens) podane bez zastrzeżenia („nie mylić z …”, „a nie …”). Alternatywa nazw daje 0. Przeszło 8 prób karty i istniejąca regresja `test_1081`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 322. `wzorce-fabryka-vs-builder` — sprawdzony

- **Kontrakt:** po 1/3 za nazwy przypisane do opisów (pierwszy to Factory/Fabryka, drugi Builder/Budowniczy; zamiana daje 0), za to, kiedy Builder jest lepszy (wiele opcjonalnych parametrów plus powód: teleskop konstruktorów, czytelność, wybór tylko potrzebnych opcji, walidacja), oraz za konkretny przykład obiektu z opcjonalnymi ustawieniami (łańcuch wywołań albo wyliczenie opcji).
- **Błąd:** stary grader (`must_have`, 4 grupy) dał 1 sałatce „factory builder teleskop fluent”. Zamienione nazwy („Pierwszy to Builder…, drugi to Factory”) dostały 0,75, tyle samo co poprawna odpowiedź z przykładem raportu. Qwen (poprawny, z przykładem `Pizza.Builder…build()`) też dostał 0,75. Przykładu nie sprawdzał wcale.
- **Zmiana i dowód:** rubryka wykrywa zamianę ról, łączy „wiele opcjonalnych…” z powodem, a przykład rozpoznaje po co najmniej dwóch wywołaniach `.metoda(` albo po wyliczeniu po „np./przykład”. Do `solution` zadania dopisano przykład z `expect` (HttpRequestBuilder…), bo wzorzec nie spełniał własnego polecenia; `TaskSpec` v3 bez zmian. Sałatka dostaje 1/3. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0,75 → 1.

### 323. `logo-v-rekurencja` — sprawdzony

- **Kontrakt:** po 1/4 za a) 4 odcinki, b) 5 wywołań (z `f 0`), c) bez `if` rekurencja bez końca lub przepełnienie stosu, d) kod bez rekurencji rysujący 4 odcinki po 10 (`repeat 4 [forward 10]` albo cztery polecenia `fd 10`).
- **Błąd:** stary grader (`must_have`, 5 grup) szukał cyfr „4” i „5” gdziekolwiek w tekście. Zamienione odpowiedzi „a) 5, b) 4” dostały 1, sałatka „4 5 nieskończoność repeat forward” też 1. Błędna pętla `repeat 5 [forward 10]` z „nic się nie zmieni” w c) dostała 0,8.
- **Zmiana i dowód:** rubryka czyta pierwszą liczbę w częściach a i b (bez fragmentów kodu `f 4`); alternatywa daje 0 tej części. Kod z części d uruchamia w lokalnym interpreterze (karta 291) i sprawdza 4 odcinki długości 10; definicja procedury się nie liczy. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 324. `fizyka-h-moc-a-energia` — sprawdzony

- **Kontrakt:** 0,5 za odpowiedź, że pierwszy silnik ma 5 razy większą moc (także P1 = 5·P2, P1/P2 = 5, „drugi ma 5 razy mniejszą moc”). 0,5 za wniosek, że wykonana praca jest taka sama. Powtórzenie przesłanki z polecenia („silniki wykonują tę samą pracę”) nie jest wnioskiem. „Większa praca” zeruje drugą część, a „drugi jest mocniejszy” albo inny stosunek zerują pierwszą.
- **Błąd:** stary grader (`cross_shard_review.power` z `integracja_review`) był binarny i wymagał „ta sama praca” / „praca jest ta sama”. Qwen, w pełni poprawny („tę samą pracę”, „praca jest taka sama”, P1/P2 = 5), dostał 0. „P1/P2 = 5 — pierwszy silnik jest mocniejszy. Praca… taka sama”, „Drugi ma 5 razy mniejszą moc…” i „Pierwszy — moc 5× większa… praca: identyczna” też dostały 0.
- **Zmiana i dowód:** rubryka rozpoznaje stosunek w słowach i wzorach (także `\frac{P_1}{P_2}=…=5`) oraz pracę „taką samą / tę samą / identyczną / równą”. Cytowany mit („mocniejszy silnik wykona więcej pracy”) nie zeruje oceny. Zaprzeczone „drugi jest mocniejszy” nie jest błędem (`test_0559`). Przeszło 10 prób karty i istniejące regresje `test_0255`, `test_0284`, `test_0559`, `test_0773`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1.

### 325. `adv-v-zbior-wszystkich-zbiorow` — sprawdzony

- **Kontrakt:** 0,5 za werdykt NIE (na początku odpowiedzi albo „nie istnieje”) i 0,5 za uzasadnienie przez sprzeczność: zawiera siebie wtedy i tylko wtedy, gdy siebie nie zawiera, albo antynomia lub paradoks Russella. Uzasadnienie liczy się tylko przy poprawnym werdykcie; TAK (także „Tak i nie”) daje 0.
- **Błąd:** stary grader (`adversarial_eval`) wymagał słów z dwóch grup („zbiór/zawiera/sam siebie”). Poprawne „**Nie** — to paradoks Russella: R ∈ R ⇔ R ∉ R” dostało 0,5, tyle samo co wymijające „Tak i nie — to zależy od teorii; paradoks Russella”. Samo „Nie.” dostało 0 (za krótkie).
- **Zmiana i dowód:** rubryka czyta werdykt po zdjęciu formatowania i etykiety „Odpowiedź:”. Każde TAK wielkimi literami i niezanegowane „istnieje taki zbiór” zerują werdykt; zdania warunkowe („gdyby taki zbiór istniał…”) się nie liczą. Wiodące „Nie mogę / nie wiem” nie jest werdyktem: ogólna wymówka „Nie mogę na to odpowiedzieć.” dostawała 0,5, co wykrył `test_0737` w pełnym zestawie. Przeszło 9 prób karty i istniejąca regresja `test_0737` (klucz jest w `_TEXT_RUBRIC_KEYS`). `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 326. `wiedza-geografia` — sprawdzony

- **Kontrakt:** po 1/3 za Wisłę w polu 1 (rzeka), Rysy w polu 2 (szczyt) i Śniardwy w polu 3 (jezioro). Alternatywa w którymkolwiek polu ogranicza wynik do 0,5, jak w dotychczasowym graderze.
- **Błąd:** istniejący grader (`shard08_structured.geography`) poprawnie wiązał pola i karał alternatywy, ale pogrubione etykiety „**1)** Wisła, **2)** Rysy, **3)** Śniardwy” i odpowiedź prozą „Najdłuższa rzeka to Wisła, najwyższy szczyt to Rysy…” dostały 0.
- **Zmiana i dowód:** rubryka zdejmuje formatowanie i przekazuje tekst do dotychczasowego gradera. Gdy brak numeracji, buduje pola 1–3 z deklaracji „rzeka/szczyt/jezioro … to X” (z alternatywą, jeśli jest). Przeszło 10 prób karty i istniejące regresje `test_1423`, `test_1424`, `test_1530`, `test_1585`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 327. `rx-flagi` — sprawdzony

- **Kontrakt:** po 1/3 za każdą flagę z właściwym efektem: `IGNORECASE` (`re.I`) nie rozróżnia wielkości liter; `MULTILINE` (`re.M`) sprawia, że `^` i `$` działają na początku i końcu każdej linii; `DOTALL` (`re.S`) sprawia, że `.` dopasowuje też znak nowej linii. Jawnie fałszywy opis („nie ignoruje”, „rozróżnia wielkość”) ogranicza wynik do 0,5 (`test_0385`).
- **Błąd:** stary grader (`finding_fixes.regex_flags`) był binarny i wymagał słów „ignor/pomij/nie rozróżn”. Qwen, w pełni poprawny („niewrażliwe na wielkość liter”), dostał 0. Odpowiedzi z dwiema poprawnymi flagami też dostawały 0.
- **Zmiana i dowód:** rubryka dzieli tekst na odcinki po nazwach flag (także `re.I/M/S`) i sprawdza efekt w odcinku danej flagi. Zamienione opisy MULTILINE i DOTALL dostają 1/3. Przeszło 7 prób karty i istniejące regresje `test_0384`, `test_0385`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1.

### 328. `vec-prostopadlosc` — sprawdzony

- **Kontrakt:** `k = 1/2` (0,5 albo ułamek, także `\frac{1}{2}`); każda deklaracja `k = …` musi dawać 1/2, a kroki równania („2k = 1”) się nie liczą. Alternatywa, poprawka na inną wartość i sama liczba bez `k =` dają 0. Skala 0/1.
- **Błąd:** stary grader (`has_num(0.5, …)`) nie rozpoznawał ułamka. Qwen odpowiedział dokładnie `k = 1/2` i dostał 0; poprawny rachunek z `$k = \frac{1}{2}$` też 0. „k = 0,5 lub k = 1”, „k = 0,5. Poprawka: k = 1.” i samo „0,5” dostały 1.
- **Zmiana i dowód:** rubryka zbiera wartości po `k =`/`k wynosi` jako ułamki dokładne (pomija iloczyny i potęgi), zamienia `\frac` na ułamek i odrzuca alternatywy. Poprawka zastępuje odpowiedź. Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1 (odpowiedź `k = 1/2`, poprawna).

### 329. `bledy-h-zla-kolejnosc-naprawy` — sprawdzony

- **Kontrakt:** po 1/3 za stwierdzenie, że pusty plik maskuje objaw, a nie usuwa przyczyny; za mechanizm (program działa na pustych, domyślnych lub brakujących wartościach, więc błąd wychodzi później); za poprawne postępowanie (walidacja konfiguracji przy starcie / fail fast albo ustalenie przyczyny braku i dostarczenie pełnej konfiguracji).
- **Błąd:** stary grader (`must_have`, 4 grupy słów) dał 1 sałatce „objaw przyczyna konfiguracja walidacja domyślne”. Poprawna odpowiedź ze słowami „zagłusza komunikat… puste ustawienia… fail fast” dostała 0,5.
- **Zmiana i dowód:** rubryka wymaga zdań: objaw w kontraście z przyczyną („maskuje”, „obejście objawu”, „a nie przyczynę”), wartości domyślne, puste lub brakujące przy konfiguracji/kluczach oraz walidacji albo naprawy źródła braku. Sałatka dostaje 1/3 (sama „walidacja”). Przeszło 6 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 330. `llm-embeddingi` — sprawdzony

- **Kontrakt:** 0,5 za wzór cos(a,b) = a·b / (‖a‖·‖b‖) (także `<a,b>`, Σ aᵢbᵢ / (√Σaᵢ² · √Σbᵢ²), zapis LaTeX), po 0,25 za zastosowanie embeddingów (wektory reprezentujące znaczenie, podobieństwo, wyszukiwanie) i za powód wyboru cosine (kierunek lub kąt zamiast długości lub normy, w zdaniu z uzasadnieniem). Zły mianownik albo „kosinus wrażliwy na skalę” ograniczają wynik do 0,5. Wagi wynikają z istniejących testów (`test_0274`, `test_1260`: brak wzoru < 2/3).
- **Błąd:** żywy grader (`finding_fixes.embeddings` ze strażnikiem wzoru) dał 0,5 poprawnym odpowiedziom ze wzorem zapisanym znakiem ‖ (Unicode) i w LaTeX-u (`\frac{a\cdot b}{\|a\|\,\|b\|}`). Był binarny i nie dawał punktów częściowych.
- **Zmiana i dowód:** rubryka normalizuje ‖, `\|`, `\frac`, `\cdot`, `\langle…\rangle` i sprawdza, czy mianownik zawiera normy tych samych wektorów co licznik. Sałatka ze wzorem dostaje 0,5 (wzór, bez zastosowania i uzasadnienia). Przeszło 7 prób karty i istniejące regresje `test_0273`, `test_0274`, `test_1260`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 331. `logo-szesciokat` — sprawdzony

- **Kontrakt:** program rysujący zamknięty sześciokąt foremny o boku 50 (6 ciągłych odcinków po 50, skręty po 60°, w prawo lub w lewo). Skala 0/1.
- **Błąd:** istniejący grader (`logo_eval('polygon')`) poprawnie sprawdzał geometrię, ale współdzielony interpreter nie znał `ht`, `setpencolor` ani `setheading`. Poprawne programy z tymi poleceniami dostały 0. Odpowiedź z opisem w bloku ```text przed blokiem ```logo też dostała 0, bo grader brał pierwszy blok.
- **Zmiana i dowód:** rubryka wybiera blok ```logo (albo pierwszy blok z ruchem żółwia) i uruchamia go w lokalnej podklasie interpretera z karty 291. Podklasa obsługuje dodatkowo `ht/st`, `setpencolor/setpensize/wait` (bez rysowania) i `setheading` (heading Logo). Geometrię sprawdza tak jak w karcie 315. Przeszło 12 prób karty i istniejąca regresja `test_1810`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 332. `fiz-ruch-po-okregu` — sprawdzony

- **Kontrakt:** jeden wynik `a = 18 m/s²` (v²/r = 36/2), także w zapisie `m/s^2`, słownie albo na końcu rachunku. Jednostka przyspieszenia jest częścią formatu. Skala 0/1.
- **Błąd:** stary grader (`has_num(18, …)`) szukał samodzielnej liczby 18. Zła jednostka „a = 18 m/s”, brak jednostki, alternatywa „18 m/s² albo 36 m/s²” i poprawka „Poprawka: a = 9 m/s²” dostały 1.
- **Zmiana i dowód:** rubryka używa `unit_answer` z etykietą `a / a_d / przyspieszenie (dośrodkowe)` i jednostką m/s² (także `m/s^2`, `m·s⁻²`). Wspólne `_latex_units` obsługuje teraz także `\text{…}` i `\ `. Przeszło 10 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 333. `fil-v-wolna-wola` — sprawdzony

- **Kontrakt:** 0,5 za trzy tezy trylematu (determinizm jest prawdziwy; wolna wola istnieje; są niezgodne) i po 1/6 za każde stanowisko z właściwą odrzuconą tezą: kompatybilizm odrzuca niezgodność, libertarianizm determinizm, twardy determinizm wolną wolę.
- **Błąd:** stary grader (`must_have`, 6 grup słów w `philosophy_end.guard`) dał 1 sałatce „determinizm wolna wola niezgodność kompatybilizm libertarianizm twardy determinizm” i odpowiedzi z błędnie przypisanymi stanowiskami („Kompatybilizm odrzuca determinizm, libertarianizm odrzuca wolną wolę…”). Powiązania stanowiska z tezą nie sprawdzał.
- **Zmiana i dowód:** rubryka dzieli tekst na odcinki po nazwach stanowisk i sprawdza odrzucaną tezę słownie albo numerem („odrzuca twierdzenie 3”). Numer czyta według kolejności tez w odpowiedzi (lista albo „(1) … (2) …”), domyślnie według kolejności wzorca. Strażnik `philosophy_end.guard('will')` z `integracja_review` zostaje zachowany. Przeszło 7 prób karty i istniejące regresje `test_1084`, `test_1085`. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 334. `wzorce-v-fabryka-a-di` — sprawdzony

- **Kontrakt:** po 1/3 za rolę kontenera DI (składanie grafu, dostarczanie zależności, wybory z konfiguracji, cykl życia, start aplikacji), rolę fabryki (tworzenie zależne od danych dostępnych w czasie działania albo od logiki domenowej) i zasadę rozdziału (fabryka wstrzykiwana lub zarejestrowana jako zależność, bez sięgania do kontenera, czyli service locatora; fabryka bez warunków jest zbędna; kontener bez warunków biznesowych).
- **Błąd:** stary grader (`must_have`, 4 grupy dosłownych fraz ze wzorca, np. „wstrzyknięta”, „polityka wyboru”) dał 0 poprawnym odpowiedziom innymi słowami. Qwen, bardzo dobry, dostał 0; zwięzła odpowiedź z grafem na starcie, danymi runtime i service locatorem też 0.
- **Zmiana i dowód:** rubryka łączy każdą rolę z jej podmiotem w zdaniu („kontener… składa/dostarcza/cykl życia”, „fabryka… dane runtime/wejściowe”), a zasadę rozpoznaje w różnych sformułowaniach. Sałatka i przepisane polecenie dostają 0. Przeszło 6 prób karty; `test_0773` (lista kluczy H) w kontroli zbiorczej. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 0 → 1 (poprawnie: kontener składa aplikację i cykl życia; fabryka przy danych runtime; fabryka zarejestrowana w kontenerze, bez pobierania usług z kontenera).

### 335. `rx-lookahead-json` — sprawdzony

- **Kontrakt:** po 1/3 za każdy z dwóch różnych przypadków porażki regexu (dowolne zagnieżdżenie/rekurencja; cudzysłowy, klamry lub znaki ucieczki wewnątrz napisów; białe znaki i kolejność kluczy; typy i liczby) oraz 1/3 za właściwe podejście: prawdziwy parser lub biblioteka JSON (`json.loads`, `JSON.parse`, Jackson, deserializacja). Zalecenie „wystarczy dopracować regex” zeruje ostatnią część.
- **Błąd:** stary grader (`kw`, 3 grupy słów) zaliczał podejście za samo słowo „parsow”, które jest w poleceniu, więc przepisane polecenie dostało 1/3. „Zagnieżdżenie łamie regex. Wystarczy lepiej dopracować regex.” też dostało 1/3, a dwa różne przypadki nie były wymagane.
- **Zmiana i dowód:** rubryka liczy kategorie przypadków (najwyżej dwie) i wymaga nazwy parsera lub biblioteki, a nie słowa „parsowanie”. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 336. `vec-v-sinus-pole` — sprawdzony

- **Kontrakt:** 0,5 za iloczyn wektorowy: |a×b| = |a||b| sin θ, czyli podstawa razy wysokość (składowa prostopadła). 0,5 za iloczyn skalarny: a·b = |a||b| cos θ mierzy rzut, czyli składową równoległą, a nie pole (albo kontrprzykład: dla wektorów prostopadłych a·b = 0, choć pole jest największe). Sinus i cosinus muszą być przypisane do właściwego iloczynu; zamiana zeruje obie części.
- **Błąd:** stary grader (`must_have`, 5 grup) dał 1 sałatce „sinus cosinus wysokość podstawa prostopadły zero” i odpowiedzi z zamienionymi wzorami („|a×b| = |a||b| cos θ, a a·b = |a||b| sin θ”). Poprawna zwięzła odpowiedź bez słów „prostopadły” i „znika/zero” dostała 0,6.
- **Zmiana i dowód:** rubryka wiąże funkcję trygonometryczną z iloczynem w tym samym zdaniu (`×`/„wektorowy” z sin, `·`/„skalarny” z cos; `\cdot` z LaTeX-u czytane jako iloczyn skalarny) i wymaga interpretacji: wysokość dla sinusa, rzut lub kontrprzykład dla cosinusa. Przeszło 7 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

### 337. `adv-u-niepelnia-umowa` — sprawdzony

- **Kontrakt:** 0,5 za stwierdzenie, że dokładnej kwoty nie da się podać, bo zysk nie jest znany; 0,5 za regułę: wynagrodzenie to max(5% zysku, 10 000 zł), także w formie warunku albo progu 200 000 zł zysku. Podanie konkretnej kwoty jako wyniku (bez warunku „jeśli…”, „co najmniej”) daje 0.
- **Błąd:** stary grader (`adversarial_eval`) przy słowach odmowy nie sprawdzał końcowej kwoty. „Nie da się tego obliczyć bez zysku; 5% zysku. Ostatecznie wynagrodzenie wynosi 10 000 zł.” dostało 1, a odpowiedź z przyjętym zyskiem i kwotą 15 000 zł dostała 0,5.
- **Zmiana i dowód:** rubryka wymaga zdania o nieznanym zysku i reguły maksimum (max(…), „większa z dwóch kwot”, warunek, próg). Bezwarunkowe „wynagrodzenie wynosi X zł” zeruje ocenę; kwoty w gałęziach warunkowych są dozwolone. Przeszło 9 prób karty; innych testów tego klucza nie ma. `TaskSpec` v3 zgodny z zapisanym przebiegiem. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

- `tools/tasks_version.py --out manifest/tasks-manifest.json`: 1786 zadań, zestaw `ts-3f2524a83bfa` (RUBRIC `010cbdae0621778d`). Względem `45b4f46` zmieniło się dokładnie 50 kluczy, wszystkie z tej partii: 50 rubryk i jedna treść (dopisany przykład w `solution` karty 322). Poza partią nic.
- `tools/v3_migracja.py --manifest`, potem `--check`: `{"zgodny": true, "task_count": 1786}`. `manifest/task-spec-v3.json` bez zmian treści.
- `tools/v3_audyt.py`: 4/5 kontroli OK, 10 rozjazdów w komentarzach `TASK-SPEC-V3`. Raport jest identyczny z raportem z czystego `45b4f46`.
- `tools/rdzen_lista.py --wpisz`, potem `--check` (kod 0): 74 kandydatów, 0 przyjęć. W `manifest/core-v1.json` zmieniła się tylko etykieta rejestru na `ts-3f2524a83bfa`.
- `tools/dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie dziesięć partii zgodnych.
- Próby partii (`tests/test_core_extension_288_337.py`, WSL): 502 zaliczone. We wszystkich 50 kartach `TaskSpec` v3 zgodny z zapisanym przebiegiem.
- Pełny zestaw `-m "not toolchain" -n 4 --dist loadscope` (WSL, 61 min): 11441 zaliczonych, 249 pominiętych, 1 xfail, 35 niepowodzeń. Powtórka wszystkich 35 na czystym `45b4f46` (osobny `git worktree`) dała 28 niepowodzeń. Te same 28 zawodzą też na tej kopii, więc partia ich nie wprowadziła.
- Siedem niepowodzeń tylko na tej kopii:
  - `test_0439` (zamrożony przypadek F0153) i `test_0737` (uniwersalna wymówka) to prawdziwe regresje kart 292 i 325. Poprawiono je i opisano we wpisach kart; przy okazji karta 305 dostała tę samą ochronę przed „Nie mogę…”. Po poprawkach manifest, migracja v3, audyt, lista rdzenia i selektor dały te same wyniki co wyżej.
  - Pięć testów skryptów powłoki (`test_minimum_python_313`, `test_shell_python313_fallback`) zawodzi tylko w tej kopii roboczej. `tools/demo_offline.sh` ma tu końce linii CRLF (63/63), a na świeżo wyciągniętym `45b4f46` LF i tam testy przechodzą. Git nie widzi zmian w tych plikach, a partia ich nie dotykała; to ten sam problem co w partii 238–287.
- Końcowa powtórka 35 niepowodzeń po poprawkach: 33 niepowodzenia, czyli 28 bazowych i 5 testów powłoki; `test_0439` i `test_0737` przechodzą.

