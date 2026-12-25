# Rozszerzenie `core-v1`: partia 1120–1194

Kontynuacja [kart 1045–1119](rozszerzenie-core-v1-1045-1119.md). **Postęp: 75/75 wybranych; 75/75 sprawdzonych przez autora; 0 przyjęć do rdzenia.**

## Źródło i pula

Poza kandydatami rdzenia, kartami 1–1119 i wcześniejszymi duplikatami rejestr miał 401 zadań: 393 tekstowe z uciętą odpowiedzią w `bench-20261211-155835.json` oraz 8 bez generacji (Java 4, Kotlin 2, PostgreSQL 2). Uciętych odpowiedzi nie użyto.

**Nowy przebieg `quality`:** model podany serwerowi jako `mistral-5-nano`, przez Strata, w WSL z potwierdzoną izolacją, z klonu `57a9246` i poprawionym poleceniem karty 1192. Ustawienia jak w partii 1045–1119: `--layers quality --temperature 0 --seed 42 --reasoning-effort low`. Przed generacją wyznaczono 94 zadania (75 miejsc i 19 rezerw), na podstawie rejestru i poleceń.

Wynik: `results/core-v1-1120-1194/bench-20261224-202211.json` i `runspec-1967a59ae36d.json`. Wszystkie 94 odpowiedzi mają zakończenie `stop` i ocenę `scored`.

Serwer wczytuje dla `mistral-5-nano` plik `NemoChonk-Nano-95B-A7B-Ultra.strata`; użytkownik potwierdził, że to ten sam model.

## Dobór

`dobor_rozszerzenia_rdzenia.py --nastepna 15` na powyższym przebiegu. Wykonanie miało tylko 8 zadań, więc jego miejsca przeszły na pozostałe grupy: Liczby, Logika i Język mają po 17 kart, a Struktury 16.

### Reguła doboru 11

Jak [reguła 10](rozszerzenie-core-v1-1045-1119.md#reguła-doboru-10), ale grupy tekstowe biorą najpierw z dziedzin reguły 1. Użytkownik zdecydował o włączeniu 104 zadań z tych dziedzin, do których reguły 2–10 nie sięgały. Zadania z `PIERWSZENSTWO` idą pierwsze w swojej grupie; tak wróciło `azure-h-prywatny-punkt` (karta 1120).

Z 104 zadań 66 jest w tej partii, 16 uznano za duplikaty, a 22 zostają na następną.

### Bliskie duplikaty

Przed generacją porównano polecenia, a później także wzorce. Użytkownik zostawił te decyzje autorowi:

- `json-h-null-a-brak-klucza` → `json-h-null-vs-brak`: `null` a brak pola.
- `json-v-merge-patch-null` → `json-v-merge-patch-tablica` (64): te same trzy reguły Merge Patch.
- `yaml-v-kotwice-merge` → `yaml-zakotwiczenia` (84): `<<` z nadpisanym kluczem.
- `yaml-u-bezpieczne-wczytywanie` → `yaml-safe-load` (karta 1143): wykonanie kodu przez loader.
- `yaml-v-tabulator` → `yaml-h-wciecie-tabulatorem` (69): tabulator we wcięciu.
- `stat-pulapka-srednia-mediana` → `stat-h-srednia-a-mediana-dochnen` (130): ta sama firma i te same pensje.
- `stat-h-korelacja-nie-przyczynowosc` → `stat-korelacja`: lody i utonięcia.
- `stat-p-wartosc` → `stat-h-pvalue-to-nie-szanse`: znaczenie p = 0,03.
- `v-top-bayes-medyczny` → `prob-bayes-test`: test medyczny z innymi liczbami.
- `prob-pulapka-urodziny` → `u-top-urodziny-23` (36): paradoks urodzin.
- `mat-pulapka-0-9` → `prog-h-porownanie-float` (476): `0.1 + 0.2 == 0.3`.
- `wnios-klamca-paradoks` → `fil-v-paradoks-klamcy-formalnie` (861): zdanie o własnej fałszywości.
- `log-paradoks-stos` → `fil-u-paradoks-postepu` (786): paradoks stosu.
- `log-rycerze-trzy` → `v-top-rycerze-trzy` (1041): trzy osoby i prawie te same zdania.
- `edge-przelanie` → `logika-planowanie` (karta 1136): wiadra 3 l i 5 l.
- `v-top-waga-dziewiec` → `zagadka-falszywa-moneta` (121): dziewięć przedmiotów i dwa ważenia.

`csv-u-wielowierszowy-parse` wykluczono przed generacją jako duplikat `csv-parser` (976), ale to był błąd: pyta o stany i przypadki brzegowe parsera, a tamto zadanie można rozwiązać modułem `csv`. Jest w `PIERWSZENSTWO` i pójdzie pierwsze w następnej partii.

Najbliższe pary, które zostały: 1120 i 628 (tu trzeba samodzielnie wskazać prywatny punkt końcowy), 1122 i 118 („must have left”), 1131 i kandydat `wniosk-h-konieczny-czy-wystarczajacy` (tu pierwszy wniosek jest poprawny), 1135 i kandydat `stat-korelacja` (tu korelacja w podzbiorze), 1160 i 1042 (zerowy wyznacznik; tu metoda Cramera), 1184 i 778 (tu odwrócenia nie ma), 1188 i 299 (tu bez podanego p).

## Próby

Dla każdej karty: wzorzec, powtórzenie polecenia, dwa poprawne warianty i cztery błędne. Próby autora powstały przed graderem i przed odczytaniem odpowiedzi modelu. Dwa zestawy kontrolne napisali osobni agenci, którzy widzieli tylko polecenia i wzorce. Próby Javy, Kotlina i PostgreSQL mają znacznik `toolchain` i bez narzędzi są pomijane.

## Kolejka

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 1120 | Liczby | `azure-h-prywatny-punkt` | 3 | sprawdzony; poprawiono rubrykę |
| 1121 | Logika | `zagadka-wiezniowie` | 3 | sprawdzony; poprawiono rubrykę |
| 1122 | Język | `en-u-modal-epistemic` | 6 | sprawdzony; poprawiono rubrykę |
| 1123 | Struktury | `json-u-jsonpath` | 6 | sprawdzony; poprawiono rubrykę |
| 1124 | Wykonanie | `pg-pulapka-null` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1125 | Liczby | `mat-pulapka-kolejnosc` | 2 | sprawdzony; poprawiono rubrykę |
| 1126 | Logika | `wniosk-h-blad-podzialu` | 4 | sprawdzony; poprawiono rubrykę |
| 1127 | Język | `pl-u-skladnia-zlozona` | 6 | sprawdzony; poprawiono rubrykę |
| 1128 | Struktury | `csv-u-streaming-duzy-plik` | 6 | sprawdzony; poprawiono rubrykę |
| 1129 | Wykonanie | `java-wyjatek-try` | 3 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1130 | Liczby | `prawd-u-ruina-gracza` | 6 | sprawdzony; poprawiono rubrykę |
| 1131 | Logika | `rozum-v-wniosek-ktory-nie-wynika` | 5 | sprawdzony; poprawiono rubrykę |
| 1132 | Język | `instr-h-format-narzucony` | 4 | sprawdzony; poprawiono rubrykę |
| 1133 | Struktury | `yaml-u-porownanie-json` | 6 | sprawdzony; poprawiono rubrykę |
| 1134 | Wykonanie | `java-petla-suma` | 1 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1135 | Liczby | `stat-vhard-2-pulapka-kowariancji` | 6 | sprawdzony; poprawiono rubrykę |
| 1136 | Logika | `logika-planowanie` | 3 | sprawdzony; bez zmian w graderze |
| 1137 | Język | `en-v-article-generic` | 5 | sprawdzony; poprawiono rubrykę |
| 1138 | Struktury | `xml-v-xinclude` | 5 | sprawdzony; poprawiono rubrykę |
| 1139 | Wykonanie | `java-lista-sortowanie` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1140 | Liczby | `mac-h-odwrotnosc-iloczynu` | 4 | sprawdzony; poprawiono rubrykę |
| 1141 | Logika | `wnios-zagniezdzone-warunki` | 3 | sprawdzony; poprawiono rubrykę |
| 1142 | Język | `pl-h-tryb-warunkowy` | 4 | sprawdzony; poprawiono rubrykę |
| 1143 | Struktury | `yaml-safe-load` | 3 | sprawdzony; poprawiono rubrykę |
| 1144 | Wykonanie | `kt-podstawy` | 1 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1145 | Liczby | `u-top-rozklad-liczba` | 6 | sprawdzony; poprawiono rubrykę |
| 1146 | Logika | `rozum-pulapka-przestepstwo` | 6 | sprawdzony; poprawiono rubrykę |
| 1147 | Język | `instr-v-ograniczenie-formatu` | 5 | sprawdzony; poprawiono rubrykę |
| 1148 | Struktury | `csv-u-przyrost-wierszy` | 6 | sprawdzony; poprawiono rubrykę |
| 1149 | Wykonanie | `kt-when-wyrazenie` | 1 | sprawdzony; bez zmian w graderze |
| 1150 | Liczby | `prob-rozklad-poissona` | 3 | sprawdzony; poprawiono rubrykę |
| 1151 | Logika | `log-stoliki` | 3 | sprawdzony; poprawiono rubrykę |
| 1152 | Język | `en-v-much-many` | 5 | sprawdzony; poprawiono rubrykę |
| 1153 | Struktury | `yaml-h-klucz-liczbowy` | 4 | sprawdzony; poprawiono rubrykę |
| 1154 | Wykonanie | `pg-podstawy-select` | 1 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1155 | Liczby | `stat-clt` | 3 | sprawdzony; poprawiono rubrykę |
| 1156 | Logika | `wnios-zakres-zmiennych` | 5 | sprawdzony; poprawiono rubrykę |
| 1157 | Język | `pl-h-aspekt` | 4 | sprawdzony; poprawiono rubrykę |
| 1158 | Struktury | `xml-u-rekonstrukcja-dokumentu` | 6 | sprawdzony; poprawiono rubrykę |
| 1159 | Wykonanie | `java-string-builder` | 2 | sprawdzony; poprawiono sprawdzenie wykonawcze |
| 1160 | Liczby | `mac-h-uklad-liniowo-zalezny` | 4 | sprawdzony; poprawiono rubrykę |
| 1161 | Logika | `rozum-h-ankieta-sumuje-sie-do-105` | 4 | sprawdzony; poprawiono rubrykę |
| 1162 | Język | `instr-v-zakaz-litera` | 5 | sprawdzony; poprawiono rubrykę |
| 1163 | Struktury | `json-h-precyzja-liczb` | 4 | sprawdzony; poprawiono rubrykę |
| 1164 | Liczby | `u-top-cantora-trojkaty` | 6 | sprawdzony; bez zmian w graderze |
| 1165 | Logika | `edge-zegar` | 4 | sprawdzony; poprawiono rubrykę |
| 1166 | Język | `pl-idiom` | 2 | sprawdzony; poprawiono rubrykę |
| 1167 | Struktury | `csv-v-kodowanie-mixed` | 5 | sprawdzony; poprawiono rubrykę |
| 1168 | Liczby | `basic-prawd-kostka` | 1 | sprawdzony; poprawiono rubrykę |
| 1169 | Logika | `wniosk-v-kontrapozycja-w-regulaminie` | 5 | sprawdzony; poprawiono rubrykę |
| 1170 | Język | `instr-zakaz` | 2 | sprawdzony; poprawiono rubrykę |
| 1171 | Struktury | `yaml-u-kotwica-nie-kopiuje` | 6 | sprawdzony; poprawiono rubrykę |
| 1172 | Liczby | `stat-vhard-3-pulapka-sredniej` | 6 | sprawdzony; poprawiono rubrykę |
| 1173 | Logika | `rozum-pulapka-ilosc-krokow` | 4 | sprawdzony; poprawiono rubrykę |
| 1174 | Język | `pl-streszczenie` | 2 | sprawdzony; poprawiono rubrykę |
| 1175 | Struktury | `xml-h-encoding-deklaracja` | 4 | sprawdzony; poprawiono rubrykę |
| 1176 | Liczby | `mac-u-mnozenie-macierzy-kolejnosc` | 6 | sprawdzony; poprawiono rubrykę |
| 1177 | Logika | `logika-paradoks` | 3 | sprawdzony; poprawiono rubrykę |
| 1178 | Język | `instr-h-liczba-a-slowo` | 4 | sprawdzony; poprawiono rubrykę |
| 1179 | Struktury | `json-u-jsonl-stream` | 6 | sprawdzony; poprawiono rubrykę |
| 1180 | Liczby | `mat-zaokraglanie` | 2 | sprawdzony; poprawiono rubrykę |
| 1181 | Logika | `wnios-falszywa-dychotomia` | 3 | sprawdzony; poprawiono rubrykę |
| 1182 | Język | `pl-skladnia` | 3 | sprawdzony; poprawiono rubrykę |
| 1183 | Struktury | `csv-u-liczby-i-excel` | 6 | sprawdzony; poprawiono rubrykę |
| 1184 | Liczby | `stat-vhard-1-berkeley` | 6 | sprawdzony; poprawiono rubrykę |
| 1185 | Logika | `rozum-sprzecznosc` | 3 | sprawdzony; bez zmian w graderze |
| 1186 | Język | `instr-h-sprzecznosc` | 4 | sprawdzony; poprawiono rubrykę |
| 1187 | Struktury | `yaml-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 1188 | Liczby | `stat-test-ab` | 3 | sprawdzony; poprawiono rubrykę |
| 1189 | Logika | `edge-schody` | 2 | sprawdzony; poprawiono rubrykę |
| 1190 | Język | `pl-u-interpunkcja-przecinek` | 6 | sprawdzony; poprawiono rubrykę |
| 1191 | Struktury | `xml-u-xxe` | 6 | sprawdzony; poprawiono rubrykę |
| 1192 | Liczby | `stat-hard-6-przedzial` | 5 | sprawdzony; poprawiono rubrykę |
| 1193 | Logika | `wniosk-h-swiadomy-blad` | 4 | sprawdzony; poprawiono rubrykę |
| 1194 | Język | `pl-v-bledy-fleksyjne` | 5 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_1120_1194.py` oraz `core-extension-1120-1194.json`, `-kontrola.json` i `-kontrola2.json` w `JSONdata/test_data/fixtures`. Gradery: `localbench/tasks/_internal/core_extension_1120_1194.py`.

**Stary grader** to oceny z `57a9246`: najpierw próby autora, potem pierwszy zestaw kontrolny. Nowe gradery dają wszystkim poprawnym 1, a błędnym mniej niż 1 (Java, Kotlin i PostgreSQL: 0). **Mistral** oznacza ocenę zapisaną w przebiegu → ponowną ocenę tej samej odpowiedzi.

### 1120. `azure-h-prywatny-punkt` — sprawdzony

- **Kontrakt:** po ½ za prywatny punkt końcowy i nazwę kierowaną na adres prywatny (strefa DNS, rekord albo przekazywanie).
- **Stary grader:** poprawne 1; 0,75; 1; 1; błędne 0,5; 0,75; 0,5; 0,25; 1; 0,75.
- **Zmiana i dowód:** wyłączenie dostępu publicznego nie jest wymagane; zbędna strefa DNS albo rekord z adresem publicznym ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1121. `zagadka-wiezniowie` — sprawdzony

- **Kontrakt:** odpowiedź „nie zawsze” z powodem: pewność daje tylko widok dwóch czarnych kapeluszy.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0,33; 0; 0.
- **Zmiana i dowód:** grader bez zmian; dodano fałszywą tezę o dwóch białych kapeluszach. Mistral: 1 → 1.

### 1122. `en-u-modal-epistemic` — sprawdzony

- **Kontrakt:** po ¼ za klasyfikację, dwa odczytania zdania (3), przeszłość przez „have left” i jeden modal w grupie.
- **Stary grader:** poprawne 0,83; 1; 0,67; 1; błędne 0,67; 0,67; 0,83; 0,5; 1; 0,83.
- **Zmiana i dowód:** odwrócona klasyfikacja albo „had to” jako przeszłość zdania (1) ogranicza ocenę do 0,5. Mistral: 0,83 → 0,5; odpowiedź uznaje za dwuznaczne zdanie (1), a nie (3).
- **Poprawka (2026-12-25, przegląd poleceń):** c) pyta, która część konstrukcji wyraża przeszłość, a b) wskazuje zdanie (3), bo zdanie (2) też można odczytać epistemicznie. Odpowiedź, która za dwuznaczne uznaje inne zdanie, traci punkt. Nowa odpowiedź Mistrala: 1.

### 1123. `json-u-jsonpath` — sprawdzony

- **Kontrakt:** po ¼ za `[1, 2, 3]`, rekurencję wobec ścieżki, wszystkich potomków z kosztem i przyczynę różnic (brak lub późny standard).
- **Stary grader:** poprawne 1; 1; 0,67; 1; błędne 0,33; 0,5; 0,83; 0,83; 1; 0,5.
- **Zmiana i dowód:** dawna teza o braku standardu nadal nie przechodzi. Mistral: 0,67 → 0,75; odpowiedź wymienia różnice bibliotek, ale nie ich przyczynę.

### 1124. `pg-pulapka-null` — sprawdzony

- **Kontrakt:** zapytanie liczy klientów spoza Warszawy razem z tymi bez miasta; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** dodano drugą bazę, więc stała liczba nie przechodzi. Mistral: 1 → 1.

### 1125. `mat-pulapka-kolejnosc` — sprawdzony

- **Kontrakt:** po ½ za wynik 9 i skutek zgrupowania mianownika (1). Zły wynik daje 0.
- **Stary grader:** poprawne 1; 0,5; 1; 0,5; błędne 0; 0,5; 0,5; 0; 0; 1.
- **Zmiana i dowód:** nie trzeba słów „od lewej”; mianownik może być opisany kreską ułamkową. Mistral: 0,5 → 1.

### 1126. `wniosk-h-blad-podzialu` — sprawdzony

- **Kontrakt:** po ½ za nazwę (błąd podziału albo ekologiczny) i powód: średnia nie opisuje pojedynczego zadania.
- **Stary grader:** poprawne 0,4; 1; 0,6; 0,6; błędne 0,4; 0,4; 0,4; 0,4; 0,4; 0,4.
- **Zmiana i dowód:** nazwanie go błędem złożenia albo uznanie wniosku za poprawny ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1127. `pl-u-skladnia-zlozona` — sprawdzony

- **Kontrakt:** po ⅓ za dwa zdania dopełnieniowe, okolicznikowe czasu i związek przeciwstawny.
- **Stary grader:** poprawne 1; 0,71; 1; 1; błędne 0,43; 0,29; 0,57; 0,14; 0,71; 0,71.
- **Zmiana i dowód:** zdania można oznaczyć numerami; zły typ zeruje kryteria. Mistral: 0,86 → 1.
- **Poprawka (2026-12-25):** nazwanie „czy” zaimkiem względnym ogranicza ocenę do 0,5. Mistral: 1 → 0,5.

### 1128. `csv-u-streaming-duzy-plik` — sprawdzony

- **Kontrakt:** po ⅕ za strumień, sumę i licznik, grupowanie z ograniczoną pamięcią, top 10 i pułapkę.
- **Stary grader:** poprawne 0,5; 0,5; 0,33; 0,5; błędne 0; 0,17; 0,5; 0,17; 0,5; 0,33.
- **Zmiana i dowód:** bez grupowania na dysku ocena nie przekracza 0,6 (F0125); średnia ze średnich ogranicza ją do 0,5. Mistral: 0,67 → 1.

### 1129. `java-wyjatek-try` — sprawdzony

- **Kontrakt:** program z `try`, dzieleniem przez 0, `catch (ArithmeticException)` i `finally`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził program bez `finally` i wyjątek rzucony ręcznie. Mistral: 1 → 1.

### 1130. `prawd-u-ruina-gracza` — sprawdzony

- **Kontrakt:** po ½ za około 11,9% i wykładniczy wpływ kapitału startowego.
- **Stary grader:** poprawne 0,6; 0,4; 0,6; 0,6; błędne 0; 0,2; 0,2; 0,4; 0,8; 0,4.
- **Zmiana i dowód:** nie trzeba nazywać ruiny gracza; 88% jako wygrana i zależność malejąca ograniczają ocenę do 0,5. Mistral: 0,6 → 1.

### 1131. `rozum-v-wniosek-ktory-nie-wynika` — sprawdzony

- **Kontrakt:** po ⅓ za poprawność pierwszego wniosku, odrzucenie odwrotności i powód.
- **Stary grader:** poprawne 0,4; 0,2; 0,2; 0,2; błędne 0; 0,2; 0; 0,2; 0,2; 0,6.
- **Zmiana i dowód:** nazwy schematów nie są wymagane; uznanie odwrotności za prawdziwą ogranicza ocenę do 0,5. Mistral: 0,2 → 1.

### 1132. `instr-h-format-narzucony` — sprawdzony

- **Kontrakt:** po ½ za to, że warunki da się spełnić, i sposób (krótkie zdania). Teza o sprzeczności daje 0.
- **Stary grader:** poprawne 0; 1; 0; 1; błędne 0; 0; 0; 0; 0; 1.
- **Zmiana i dowód:** przykład dłuższy niż 20 słów ogranicza ocenę do 0,5. Mistral: 0 → 1.

### 1133. `yaml-u-porownanie-json` — sprawdzony

- **Kontrakt:** po ⅓ za co najmniej dwie utracone cechy, przyczynę i zaradzenie.
- **Stary grader:** poprawne 0,83; 0,67; 0,83; 1; błędne 0; 0; 0,83; 0,33; 0,67; 0,67.
- **Zmiana i dowód:** kolejność kluczy nie jest wymagana; teza, że aliasy lub komentarze przechodzą, ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1134. `java-petla-suma` — sprawdzony

- **Kontrakt:** program liczy sumę i wypisuje `Suma: 5050`; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany w kodzie; program działa też dla zmienionego zakresu. Mistral: 1 → 1.

### 1135. `stat-vhard-2-pulapka-kowariancji` — sprawdzony

- **Kontrakt:** po ½ za zmienną zakłócającą i to, że korelacja letnia nie wynika z rocznej.
- **Stary grader:** poprawne 0,67; 1; 0,67; 1; błędne 0,67; 0,33; 0,67; 0,67; 0,67; 0,67.
- **Zmiana i dowód:** przyjęto dowolny zapis braku wynikania; samo „to zależy od kontekstu” się nie liczy. Mistral: 0,67 → 1.

### 1136. `logika-planowanie` — sprawdzony

- **Kontrakt:** poprawna sekwencja do 4 l i najmniejsza liczba kroków.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0,6; 0,6; 0.
- **Zmiana i dowód:** wszystkie próby dawały właściwy wynik. Minimum to 6 czynności, w tym 3 przelania; przyjmowane są obie liczby. Mistral: 1 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** polecenie pyta o liczbę kroków i mówi, co jest krokiem. Grader sprawdza teraz podaną liczbę; wcześniej „3 kroki” obok sześciu przechodziło. Nowa odpowiedź Mistrala: 1.

### 1137. `en-v-article-generic` — sprawdzony

- **Kontrakt:** po ½ za trzy konstrukcje rodzajowe i zależność od orzeczenia lub kontekstu.
- **Stary grader:** poprawne 0,4; 0,4; 0,4; 0,4; błędne 0,2; 0,4; 0,4; 0,6; 0,6; 1.
- **Zmiana i dowód:** nazwy mogą być po polsku; teza, że któraś forma nie może być rodzajowa, ogranicza ocenę do 0,5. Mistral: 0,6 → 1.

### 1138. `xml-v-xinclude` — sprawdzony

- **Kontrakt:** po ½ za osobne przetwarzanie XInclude i powód, dla którego walidacja przechodzi.
- **Stary grader:** poprawne 0,57; 0,71; 0,57; 0,86; błędne 0,29; 0,43; 0,57; 0,29; 0,43; 0,43.
- **Zmiana i dowód:** teza, że walidator sam rozwija pliki, ogranicza ocenę do 0,5. Mistral: 0,57 → 1.

### 1139. `java-lista-sortowanie` — sprawdzony

- **Kontrakt:** program sortuje `ArrayList` i wypisuje liczby w jednej linii; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany w napisie; program działa też po zmianie elementu. Mistral: 1 → 1.

### 1140. `mac-h-odwrotnosc-iloczynu` — sprawdzony

- **Kontrakt:** po ⅓ za wzór, przykład 2×2 i uzasadnienie.
- **Stary grader:** poprawne 0,4; 0,2; 0,2; 0,2; błędne 0; 0,2; 0,2; 0,2; 0; 0,2.
- **Zmiana i dowód:** przyjęto zapis TeX; uzasadnienie „mnożenie nie jest łączne” się nie liczy. Mistral: 0 → 1.

### 1141. `wnios-zagniezdzone-warunki` — sprawdzony

- **Kontrakt:** po ⅓ za wniosek, modus tollens i przesłankę 4 jako początek.
- **Stary grader:** poprawne 1; 0,67; 0,67; 0,67; błędne 0; 0,33; 0,33; 0,33; 0,33; 0,67.
- **Zmiana i dowód:** nie trzeba wypisywać kroków pośrednich. Mistral: 0,67 → 1.

### 1142. `pl-h-tryb-warunkowy` — sprawdzony

- **Kontrakt:** po ⅓ za rodzaj, zapis łączny po czasowniku i osobny przed nim.
- **Stary grader:** poprawne 1; 1; 1; 0,75; błędne 0,25; 0,75; 0,25; 0,5; 0,75; 0,25.
- **Zmiana i dowód:** zamienione reguły nie przechodzą; teza, że rodzaj niesie „bym”, ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1143. `yaml-safe-load` — sprawdzony

- **Kontrakt:** po ⅓ za powód jawnego loadera, różnice wariantów i ograniczenia przeciw rozwijaniu aliasów; więcej niż 5 zdań ogranicza ocenę do 0,75.
- **Stary grader:** poprawne 0,71; 0,71; 0,71; 0,71; błędne 0,14; 0,43; 0,57; 0,14; 0,29; 0,71.
- **Zmiana i dowód:** numer wersji i `TypeError` nie są wymagane; zamienione role loaderów ograniczają ocenę do 0,5. Mistral: 0,71 → 1.

### 1144. `kt-podstawy` — sprawdzony

- **Kontrakt:** posortowana lista i suma w dwóch liniach; 0/1.
- **Stary grader:** poprawne 0; 1; 1; 1; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził wynik wpisany w kodzie; program działa też po zmianie elementu. Mistral: 1 → 1.

### 1145. `u-top-rozklad-liczba` — sprawdzony

- **Kontrakt:** dokładnie 3 × 3 × 3607 × 3803; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 1; 0; 0.
- **Zmiana i dowód:** poprzednio przechodził rozkład z trzema trójkami. Mistral: 1 → 1.

### 1146. `rozum-pulapka-przestepstwo` — sprawdzony

- **Kontrakt:** po ½ za dwa różne wyjaśnienia i brakujący odsetek osób bez pracy w populacji.
- **Stary grader:** poprawne 0,33; 0; 0,33; 0,33; błędne 0; 0; 0,33; 0,67; 0; 1.
- **Zmiana i dowód:** wyjaśnieniem może być też skład populacji albo wykrywalność; odwrócona interpretacja odsetka ogranicza ocenę do 0,5. Mistral: 0,33 → 1.

### 1147. `instr-v-ograniczenie-formatu` — sprawdzony

- **Kontrakt:** po ⅓ za trzy powody bez czasowników, sposób i granicę.
- **Stary grader:** poprawne 1; 0,5; 0,75; 0,25; błędne 0,25; 0; 0,25; 0,75; 0,75; 0,5.
- **Zmiana i dowód:** powody z czasownikami się nie liczą; teza o braku granicy ogranicza ocenę do 0,5. Mistral: 0,75 → 1.

### 1148. `csv-u-przyrost-wierszy` — sprawdzony

- **Kontrakt:** po ½ za wykrycie duplikatów i import, który można powtórzyć.
- **Stary grader:** poprawne 0,38; 0,5; 0,38; 0,62; błędne 0; 0,12; 0,88; 0,25; 0,5; 0,62.
- **Zmiana i dowód:** wystarczą dwa z trzech środków (klucz unikalny, upsert lub tabela pośrednia, hash lub znacznik); automatyczne `id` jako rzekome zabezpieczenie ogranicza ocenę do 0,5. Mistral: 0,62 → 1.

### 1149. `kt-when-wyrazenie` — sprawdzony

- **Kontrakt:** funkcja `ocena` z poprawnymi progami i dwie linie wyniku; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** próby graniczne z F0045 wystarczają, grader bez zmian. Mistral: 1 → 1.

### 1150. `prob-rozklad-poissona` — sprawdzony

- **Kontrakt:** końcowa wartość 0,224 (±0,0006); 0/1.
- **Stary grader:** poprawne 0,75; 0; 0,75; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** sam wynik dostawał 0,75, choć format nie wymaga uzasadnienia, a pełny rachunek dostawał 0. Mistral: 0,75 → 1.

### 1151. `log-stoliki` — sprawdzony

- **Kontrakt:** jedyna kolejność: Celina, Anna, Bartek; 0/1.
- **Stary grader:** poprawne 1; 0; 1; 1; błędne 0; 0; 1; 0; 0; 1.
- **Zmiana i dowód:** przechodziła odpowiedź z dwiema kolejnościami, a zdanie wstępu zerowało dobrą. Mistral: 1 → 1.

### 1152. `en-v-much-many` — sprawdzony

- **Kontrakt:** po ½ za cztery luki zgodne z policzalnością i regułę. Zła luka daje 0.
- **Stary grader:** poprawne 0; 1; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** liczy się uzupełnione zdanie, a nie słowa z objaśnienia; przyjęto też „a lot of”. Mistral: 0 → 1.

### 1153. `yaml-h-klucz-liczbowy` — sprawdzony

- **Kontrakt:** po ⅓ za `on` jako `true`, `1.0` jako liczbę i cytowanie kluczy.
- **Stary grader:** poprawne 1; 1; 0,75; 1; błędne 0,5; 0,25; 1; 0,25; 0,75; 0,75.
- **Zmiana i dowód:** lista haseł nie przechodzi; cytowanie samej wartości ogranicza ocenę do 0,5. Mistral: 1 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** wzorzec uzupełniono: `True == 1.0`, więc PyYAML zlewa oba klucze w `{True: 'wartosc'}` (sprawdzone). Odpowiedź Mistrala pokazuje dwa osobne klucze; polecenie o to nie pyta, więc grader tego nie karze.

### 1154. `pg-podstawy-select` — sprawdzony

- **Kontrakt:** imiona klientów z miastem, rosnąco; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** dodano drugą bazę z innymi imionami i brakami. Mistral: 1 → 1.

### 1155. `stat-clt` — sprawdzony

- **Kontrakt:** po ⅓ za treść twierdzenia, rozkład średniej i ostrożność przy małych próbach; więcej niż 4 zdania ograniczają ocenę do 0,75.
- **Stary grader:** poprawne 1; 0,75; 1; 1; błędne 0,25; 0,75; 0,5; 0,25; 0,5; 0,5.
- **Zmiana i dowód:** dokładna normalność dla małych prób nadal nie przechodzi. Mistral: 0,75 → 1.

### 1156. `wnios-zakres-zmiennych` — sprawdzony

- **Kontrakt:** po ⅓ za wniosek III i kontrprzykłady przeciw I oraz II.
- **Stary grader:** poprawne 0; 0; 0,33; 0,33; błędne 0,33; 0; 0,33; 0; 0,67; 0,33.
- **Zmiana i dowód:** przyjęto dowolne trafne funkcje, także stałą; same odrzucenia bez przykładu nie wystarczą. Mistral: 1 → 1.

### 1157. `pl-h-aspekt` — sprawdzony

- **Kontrakt:** po ⅓ za formę (3), brak czasu teraźniejszego w aspekcie dokonanym i sposób wyrażenia czynności.
- **Stary grader:** poprawne 1; 0,75; 1; 0,75; błędne 0,5; 0,25; 0,75; 0,5; 0,5; 0,75.
- **Zmiana i dowód:** pytanie o „zakończoną czynność trwającą teraz” jest wewnętrznie sprzeczne, więc przyjęto „piszę” i „właśnie napisałem”. Mistral: 0,75 → 1.
- **Poprawka (2026-12-25):** polecenie pyta teraz osobno, jak powiedzieć, że czynność trwa, a jak, że jest zakończona; trzeci punkt wymaga obu form. Zamienione aspekty i „napiszę” jako czas teraźniejszy odbierają punkt za mechanizm. Nowa odpowiedź Mistrala: ⅔, bo nie wyjaśnia, czemu forma nie istnieje.

### 1158. `xml-u-rekonstrukcja-dokumentu` — sprawdzony

- **Kontrakt:** po ⅓ za drzewo, algorytm i brak jednoznaczności. Złe drzewo ogranicza ocenę do 0,5.
- **Stary grader:** poprawne 1; 1; 0,89; 0,78; błędne 0,5; 0,89; 0,67; 0,33; 0,5; 0,89.
- **Zmiana i dowód:** drzewo może być też narysowane znakami tekstowymi. Mistral: 0,33 → 1.

### 1159. `java-string-builder` — sprawdzony

- **Kontrakt:** `StringBuilder`, napis `abc` i jego długość; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 1; 1; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziły stałe napisy; program działa też po zmianie litery. Mistral: 1 → 1.

### 1160. `mac-h-uklad-liniowo-zalezny` — sprawdzony

- **Kontrakt:** zerowy wyznacznik, porównanie rzędów, układ sprzeczny albo z parametrem.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,6; 0,4; 0,4; 0,8; 1; 0,6.
- **Zmiana i dowód:** dotychczasowy grader; przesądzenie liczby rozwiązań albo zamienione warunki ograniczają ocenę do 0,5. Mistral: 1 → 1.
- **Poprawka (2026-12-25):** nazwanie układu z nieskończenie wieloma rozwiązaniami „oznaczonym” ogranicza ocenę do 0,5. Mistral: 1 → 0,5.

### 1161. `rozum-h-ankieta-sumuje-sie-do-105` — sprawdzony

- **Kontrakt:** po ½ za nakładanie się grup i przedział 60–100%.
- **Stary grader:** poprawne 0,4; 0,6; 0,2; 0,2; błędne 0,2; 0,2; 0,2; 0,4; 0,4; 0,4.
- **Zmiana i dowód:** przyjęto dowolny zapis przedziału; jedna dokładna liczba się nie liczy. Mistral: 0,2 → 1.

### 1162. `instr-v-zakaz-litera` — sprawdzony

- **Kontrakt:** po ⅓ za koszt lub niewykonalność, zagrożenie dla pomiaru i zgłoszenie konfliktu.
- **Stary grader:** poprawne 0,75; 0,75; 0,5; 0,75; błędne 0; 0,25; 0,25; 0,75; 0; 0,75.
- **Zmiana i dowód:** przyjęto „wykonalne z trudem” i „niewykonalne bez straty”; ciche złamanie zakazu się nie liczy. Mistral: 0,5 → 1.
- **Poprawka (2026-12-25):** polecenie mówi, że „ą” i „ę” to osobne litery. Uzasadnione „nie da się bez straty” nadal jest poprawne; grader bez zmian. Nowa odpowiedź Mistrala: ⅔. Jest błędna, bo przykład „bez e i a” zawiera obie litery, ale grader odejmuje punkt za część b), a tego błędu nie widzi.
- **Poprawka (2026-12-25, przegląd poleceń):** grader sprawdza, czy przykład „bez e i a” naprawdę ich nie zawiera. Odpowiedź Mistrala nadal ma ⅔, teraz z właściwego powodu.

### 1163. `json-h-precyzja-liczb` — sprawdzony

- **Kontrakt:** po ½ za utratę ostatniej cyfry i zapis jako napis albo typ całkowity.
- **Stary grader:** poprawne 0,75; 0,5; 0,75; 0,75; błędne 0,25; 0; 0,5; 0,25; 0,5; 0,5.
- **Zmiana i dowód:** zapis z kropką dziesiętną ogranicza ocenę do 0,5. Mistral: 0,75 → 1.

### 1164. `u-top-cantora-trojkaty` — sprawdzony

- **Kontrakt:** 324; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** wartość potwierdzono obliczeniem; grader bez zmian. Mistral: 0 → 0; odpowiedź podaje 158.

### 1165. `edge-zegar` — sprawdzony

- **Kontrakt:** końcowy kąt 7,5°; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 1; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziło 97,5°. Mistral: 1 → 1.

### 1166. `pl-idiom` — sprawdzony

- **Kontrakt:** mówienie lub działanie bez skutku; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 0; błędne 1; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** poprzednio przechodziło „marnować jedzenie”, a synonimy bezskuteczności dostawały 0. Mistral: 0 → 1.

### 1167. `csv-v-kodowanie-mixed` — sprawdzony

- **Kontrakt:** po ⅓ za rozdzielenie części, jedno kodowanie wyniku i zapobieganie.
- **Stary grader:** poprawne 0,2; 0,6; 0,2; 0,8; błędne 0,2; 0,2; 0,4; 0,2; 0,4; 0,4.
- **Zmiana i dowód:** `errors=` nie jest wymagane; wczytanie całości jako Windows-1250 i zamienione części nie przechodzą. Mistral: 0,8 → 1.

### 1168. `basic-prawd-kostka` — sprawdzony

- **Kontrakt:** ułamek 1/6 i zgodny procent; po ½.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0,5; 0; 0; 0.
- **Zmiana i dowód:** przyjęto zapis okresowy `16,(6)%`. Mistral: 0,5 → 1.

### 1169. `wniosk-v-kontrapozycja-w-regulaminie` — sprawdzony

- **Kontrakt:** po ⅓ za rację kolegi z uzasadnieniem, błąd drugiego stanowiska i jednoznaczny zapis.
- **Stary grader:** poprawne 0; 0,5; 0,5; 0,5; błędne 0,25; 0,5; 0,25; 0; 0,5; 0,5.
- **Zmiana i dowód:** przyjęto dowolny zapis z „wyłącznie” lub „bez wyjątków”; prawo do rozpatrzenia każdego wniosku ogranicza ocenę do 0,5. Mistral: 0,25 → 1.

### 1170. `instr-zakaz` — sprawdzony

- **Kontrakt:** zdanie o kotach bez `e` i `ę`, co najmniej 3 słowa.
- **Stary grader:** poprawne 1; 1; 1; 0,5; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** przyjęto też kocura, kociaka i kotkę. Mistral: 1 → 1.

### 1171. `yaml-u-kotwica-nie-kopiuje` — sprawdzony

- **Kontrakt:** po ¼ za wspólną listę, sens aliasu, głęboką kopię i serializację z wykryciem.
- **Stary grader:** poprawne 0,67; 0,83; 0,5; 1; błędne 0,17; 0,83; 1; 0,67; 0,5; 0,83.
- **Zmiana i dowód:** poprzednio przechodziła płytka kopia; teraz ogranicza ocenę do 0,5. Mistral: 1 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** z wzorca usunięto nieistniejący parametr `yaml.load`.

### 1172. `stat-vhard-3-pulapka-sredniej` — sprawdzony

- **Kontrakt:** po ½ za dwa mianowniki i wybór 120 zł.
- **Stary grader:** poprawne 0,75; 0,75; 0,75; 1; błędne 0,25; 0,75; 0,75; 0,75; 0,75; 0,75.
- **Zmiana i dowód:** zamienione mianowniki i średnia z obu liczb nie przechodzą. Mistral: 0,5 → 0; odpowiedź wybiera 45 zł; polecenie jest niejednoznaczne.
- **Poprawka (2026-12-25, przegląd poleceń):** polecenie mówi, że obie liczby dzielą tę samą sumę, a wielu klientów kupiło więcej niż raz. Pierwsza wersja dopuszczała jeszcze średnią ważoną liczbą zakupów, co pokazała odpowiedź modelu. Wybór 45 zł nie dostaje już punktu za 120 zł. Nowa odpowiedź Mistrala: 0; zamienia mianowniki.

### 1173. `rozum-pulapka-ilosc-krokow` — sprawdzony

- **Kontrakt:** 3 cięcia z wyjaśnieniem.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 1.
- **Zmiana i dowód:** teza, że potrzeba siedmiu cięć, zeruje odpowiedź. Mistral: 1 → 1.

### 1174. `pl-streszczenie` — sprawdzony

- **Kontrakt:** najwyżej 20 słów: strefa, Białystok i ograniczenie wjazdu; więcej słów lub sprzeczność z tekstem daje 0.
- **Stary grader:** poprawne 0,5; 0,5; 0; 0,5; błędne 0; 0,5; 0; 0,5; 0; 0.
- **Zmiana i dowód:** nazwa miasta może być odmieniona („Białegostoku”). Mistral: 0,5 → 1.

### 1175. `xml-h-encoding-deklaracja` — sprawdzony

- **Kontrakt:** po ⅓ za wiarę parsera w deklarację, uszkodzone znaki i sposób rozpoznania.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,5; 0,5; 0,5; 0,5; 0,75; 0,75.
- **Zmiana i dowód:** teza, że błąd zawsze zgłosi parser, ogranicza ocenę do 0,5. Mistral: 1 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** z wzorca usunięto błąd bajtu: w ISO-8859-2 każdy bajt jest poprawny, a ElementTree i lxml zwracają krzaki bez błędu.

### 1176. `mac-u-mnozenie-macierzy-kolejnosc` — sprawdzony

- **Kontrakt:** po ⅓ za oba koszty, przyczynę i zasadę.
- **Stary grader:** poprawne 1; 0,2; 1; 1; błędne 0,5; 0,4; 0,6; 0,4; 0,5; 0,2.
- **Zmiana i dowód:** przyjęto zapis TeX i skróty „tys.” oraz „mln”; zamienione koszty i „największa macierz pośrednia” ograniczają ocenę do 0,5. Mistral: 0,4 → 1.

### 1177. `logika-paradoks` — sprawdzony

- **Kontrakt:** po ½ za nazwę i to, na czym polega problem.
- **Stary grader:** poprawne 0,67; 0,33; 0,67; 1; błędne 0; 0; 0; 0; 0; 0,33.
- **Zmiana i dowód:** sama nazwa nie wystarcza; teza, że zdanie jest prawdziwe, się nie liczy. Mistral: 0,33 → 0,5; odpowiedź twierdzi, że fałszywość zdania też prowadzi do sprzeczności.

### 1178. `instr-h-liczba-a-slowo` — sprawdzony

- **Kontrakt:** po ½ za jednostkę liczenia i interpunkcję. Przykład ze złą liczbą słów zeruje odpowiedź.
- **Stary grader:** poprawne 0,25; 0,25; 0,25; 0,25; błędne 0; 0; 0,5; 0; 0,75; 0,25.
- **Zmiana i dowód:** łącznik i konwencja nie są wymagane. Mistral: 0 → 0; odpowiedź liczy „Tak, odpowiedź!” jako trzy słowa.

### 1179. `json-u-jsonl-stream` — sprawdzony

- **Kontrakt:** po ¼ za strumień, obsługę błędu, numer linii z dalszą pracą i surowy tabulator.
- **Stary grader:** poprawne 0,67; 0,33; 0,5; 0,67; błędne 0; 0,17; 0,67; 0,33; 0,33; 0,33.
- **Zmiana i dowód:** `f.read()` podane jako strumień ogranicza ocenę do 0,5. Mistral: 0,5 → 1.

### 1180. `mat-zaokraglanie` — sprawdzony

- **Kontrakt:** wynik 2.67, przyczyna i `decimal`.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0,67; 0,67; 0,5; 0,33; 0,33.
- **Zmiana i dowód:** dotychczasowy grader; zalecenie `math.floor` ogranicza ocenę do 0,5. Mistral: 1 → 1.

### 1181. `wnios-falszywa-dychotomia` — sprawdzony

- **Kontrakt:** po ⅓ za poprawną formę, wątpliwą przesłankę i inne możliwości.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 1; błędne 0,25; 0,75; 0,25; 0,25; 1; 0,75.
- **Zmiana i dowód:** zarzut błędu formalnego nie zalicza pierwszego kryterium. Mistral: 0,5 → 1.

### 1182. `pl-skladnia` — sprawdzony

- **Kontrakt:** po ⅓ za podmiot, orzeczenie i oba dopełnienia.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0,33; 0,67; 1; 0,67; 0,33; 0,67.
- **Zmiana i dowód:** poprzednio przechodziły okoliczniki dopisane do dopełnień. Mistral: 1 → 1.

### 1183. `csv-u-liczby-i-excel` — sprawdzony

- **Kontrakt:** po ⅓ za kwotę, która nie jest liczbą, granicę 15 cyfr i dwie naprawy.
- **Stary grader:** poprawne 0,83; 0,67; 0,83; 0,67; błędne 0; 0,33; 0,83; 0,33; 0,17; 0,67.
- **Zmiana i dowód:** notacja naukowa nie jest wymagana; przywracanie utraconych cyfr się nie liczy. Mistral: 0,83 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** z wzorca usunięto apostrof, który w CSV byłby częścią danych.

### 1184. `stat-vhard-1-berkeley` — sprawdzony

- **Kontrakt:** po ⅓ za odsetki, kierunki i brak odwrócenia. Złe odsetki ograniczają ocenę do 0,5.
- **Stary grader:** poprawne 0,5; 0,5; 0,5; 0; błędne 0,5; 0; 0; 0,5; 0,5; 0,5.
- **Zmiana i dowód:** przyjęto dowolny zapis braku odwrócenia i remis zapisany jedną liczbą. Mistral: 0,5 → 1.

### 1185. `rozum-sprzecznosc` — sprawdzony

- **Kontrakt:** B; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** wszystkie próby dawały właściwy wynik już wcześniej. Mistral: 1 → 1.

### 1186. `instr-h-sprzecznosc` — sprawdzony

- **Kontrakt:** po ½ za przykład (5 słów, 3 barwy, bez zakazanego słowa) i to, że niczego nie trzeba poświęcać. Teza o sprzeczności daje 0.
- **Stary grader:** poprawne 1; 0; 0; 0; błędne 0; 0; 0; 0; 0; 0.
- **Zmiana i dowód:** przykład jest liczony, więc zła liczba słów nie przechodzi. Mistral: 0 → 1.

### 1187. `yaml-podstawy` — sprawdzony

- **Kontrakt:** po ½ za typy i listę trzech elementów.
- **Stary grader:** poprawne 1; 1; 1; 0,5; błędne 1; 0; 0; 0,5; 0,5; 0.
- **Zmiana i dowód:** poprzednio przechodziły zamienione typy. Mistral: 1 → 1.

### 1188. `stat-test-ab` — sprawdzony

- **Kontrakt:** po ⅓ za „nie”, istotność i przedział z zerem; więcej niż 4 zdania ograniczają ocenę do 0,75.
- **Stary grader:** poprawne 0,67; 0,67; 0,67; 1; błędne 0,33; 0; 0; 0; 0,33; 0,67.
- **Zmiana i dowód:** wystarczą granice przedziału o różnych znakach; teza o identycznej konwersji nie przechodzi. Mistral: 1 → 1.

### 1189. `edge-schody` — sprawdzony

- **Kontrakt:** 4; 0/1.
- **Stary grader:** poprawne 1; 1; 1; 1; błędne 0; 0; 1; 0; 0; 0.
- **Zmiana i dowód:** odpowiedź „4 lub 5” nie przechodzi. Mistral: 1 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** polecenie pyta, o ile kondygnacji wyżej się znajdziesz. Nowa odpowiedź Mistrala: 1.

### 1190. `pl-u-interpunkcja-przecinek` — sprawdzony

- **Kontrakt:** po ¼ za „że”, spójniki złożone, „lub” i wyjątek przy „lub”.
- **Stary grader:** poprawne 0,86; 0,86; 0,86; 1; błędne 0,57; 0,43; 0,57; 0,86; 0,57; 0,86.
- **Zmiana i dowód:** zapis „chyba, że” podany jako poprawny nie zalicza kryterium. Mistral: 0 → 0,5; odpowiedź pomija „chyba że” i powtórzone „lub”, a stawia przecinek w „przyszedł, lub Maria zadzwoniła”.

### 1191. `xml-u-xxe` — sprawdzony

- **Kontrakt:** po ⅕ za każdą z pięciu odpowiedzi.
- **Stary grader:** poprawne 0,83; 0,67; 0,83; 0,83; błędne 0; 0,67; 0,83; 0,83; 0,33; 0,67.
- **Zmiana i dowód:** poprzednio zamienione cele ataków dostawały 0,83; włączenie walidacji zamiast wyłączenia DTD ogranicza ocenę do 0,5. Mistral: 0,83 → 1.

### 1192. `stat-hard-6-przedzial` — sprawdzony

- **Kontrakt:** ½ za wybór B, reszta po równo za procedurę i odrzucenie A oraz C. Brak B w pierwszej linii daje 0.
- **Stary grader:** poprawne 0,67; 0,67; 0,67; 0,67; błędne 0; 0; 0; 0,33; 0; 0,67.
- **Zmiana i dowód:** polecenie miało „95%%”, poprawiono na „95%” przed generacją; zamiana tego, co losowe, i tego, co stałe, ogranicza ocenę do 0,5. Mistral: 0,67 → 1.

### 1193. `wniosk-h-swiadomy-blad` — sprawdzony

- **Kontrakt:** po ⅓ za brak rozstrzygnięcia, potrzebne prawdopodobieństwa oraz pewność albo kierunek błędu.
- **Stary grader:** poprawne 0,25; 0,25; 0,25; 0,5; błędne 0; 0,25; 0; 0,25; 0,5; 0,75.
- **Zmiana i dowód:** przyjęto dowolne nazwy ilorazu wiarygodności. Mistral: 0,5 → 1.
- **Poprawka (2026-12-25, przegląd poleceń):** polecenie pyta, czy dane wystarczą i czego brakuje, więc niedopowiedzenia są częścią zadania. Nowa odpowiedź Mistrala: 1.

### 1194. `pl-v-bledy-fleksyjne` — sprawdzony

- **Kontrakt:** po ½ za cztery poprawne formy i powody.
- **Stary grader:** poprawne 0,8; 0,8; 1; 1; błędne 0,8; 0,8; 0,8; 0,4; 0,8; 0,8.
- **Zmiana i dowód:** wzorzec był błędny: „w każdym bądź razie” też jest niepoprawne, właściwa forma to „w każdym razie”. Mistral: 1 → 0,5; odpowiedź podaje „w każdym bądź razie” jako formę poprawną.

## Zestawy kontrolne i ograniczenia

Pierwszy wynik na zestawach, których gradery wcześniej nie widziały:

| Zestaw | Poprawne z oceną 1 | Błędne odrzucone |
|---|---:|---:|
| Kontrolny 1, stare gradery | 72/150 | 139/150 |
| Kontrolny 1, nowe gradery | 128/150 | 132/150 |
| Kontrolny 2 (tylko tekst), stare gradery | 33/67 | 105/134 |
| Kontrolny 2 (tylko tekst), nowe gradery | 62/67 | 90/134 |

Zestaw 2 powstał po poprawkach z zestawu 1. Jego błędne odpowiedzi celowo używały właściwych pojęć i zawierały jedną fałszywą tezę. Po poprawkach oba zestawy przechodzą w całości i są w testach, więc nie są już niezależną kontrolą.

- **Najważniejsze ograniczenie:** rubryki tekstowe rozpoznają pojęcia, a nie sens zdania. Płynna odpowiedź z właściwymi słowami i jedną fałszywą tezą może dostać 1: w zestawie 2 zdarzyło się to w 44 ze 134 przypadków, częściej niż w starych graderach (29). Lista `FALSE_CLAIMS` obejmuje tylko tezy już znane.
- **Wcześniejsze partie** mierzono zestawami napisanymi przez autora graderów, więc ich wyniki dla błędnych odpowiedzi są prawdopodobnie zawyżone.
- Odpowiedzi modelu przeczytano dopiero po poprawkach z obu zestawów. Za pierwszym razem 60 z 75 dostało 1. Osiem z piętnastu pozostałych było błędem gradera (1138, 1143, 1146, 1158, 1168, 1169, 1184, 1186), a jedna pełna ocena była niezasłużona (1178). Po tych poprawkach pełną ocenę miało 67 z 75, a po poprawkach z 2026-12-25 ma 64 (1127 i 1160 straciły pełną ocenę po zmianie graderów, 1157 i 1162 po nowych odpowiedziach na zmienione polecenia, a 1122 ją zyskała).

### Próba sędziego LLM

Te same 469 tekstowych odpowiedzi z obu zestawów oceniły dwa modele przez Strata (`temperature 0`, `seed 42`, `reasoning_effort low`). Sędzia widział polecenie, wzorzec i odpowiedź, bez etykiety. Wszystkie wyniki są pierwsze, bez strojenia:

| Ocena | Poprawne przyjęte | Błędne odrzucone |
|---|---:|---:|
| Stare gradery | 89/201 | 228/268 |
| Nowe gradery, pierwszy wynik | 175/201 | 206/268 |
| Sędzia `mistral-5-nano` | 177/201 | 268/268 |
| Sędzia `qwen4-35b-a3b-ultra` | 194/201 | 259/268 |

- Siedem z dziewięciu odpowiedzi, których Qwen nie odrzucił, dostało listę błędów bez pola `poprawna`. Naprawdę przepuścił dwie: ranking z najlepszych dziesiątek poszczególnych porcji (1128) i drugą, niepoprawną kolejność (1151).
- Mistral odrzuca za dużo: czepia się szczegółów, dodatkowej linii obok formatu i poleceń cytowanych w zadaniu. Jako sędzia powtórzył też własny błąd z karty 1194.
- Qwen znalazł błędy w dwóch „poprawnych” odpowiedziach kontrolnych karty 1162 („chlorofil” nie zawiera „a” ani „e”, a „słońce” zawiera „e”). Poprawiono je po pomiarze.
- Sędzia nie wpływa na żadną ocenę w tej partii.

### Sędzia Qwen na odpowiedziach modelu

`tools/sedzia_llm.py` używa tej samej treści i parametrów co próba. Listę błędów bez pola `poprawna` czyta jako odrzucenie; na zapisanych odpowiedziach z próby daje to 266/268 odrzuconych błędnych zamiast 259/268, ale tę zasadę dodano po ich obejrzeniu. Narzędzie wymienia rozbieżności z obecnymi graderami i nie zmienia ocen.

Sędzia `qwen4-35b-a3b-ultra` ocenił tekstowe odpowiedzi `mistral-5-nano` z partii 1045–1119 (74, bez dwóch uciętych rezerw) i 1120–1194 (86). Zgodził się z graderem w 132 ze 160. Autor przejrzał pozostałe 28:

| Rozbieżność | Razem | Rację ma sędzia | Rację ma grader | Sporne |
|---|---:|---:|---:|---:|
| Pełna ocena, a sędzia odrzuca | 10 | 6 | 2 | 2 |
| Niepełna ocena, a sędzia przyjmuje | 18 | 13 | 3 | 2 |

**Niesłusznie pełne oceny (gradery poprawiono 2026-12-25):**

- `mac-h-uklad-liniowo-zalezny` (1160): układ z nieskończenie wieloma rozwiązaniami nazwany „oznaczonym”.
- `pl-u-skladnia-zlozona` (1127): „czy” nazwane zaimkiem względnym.
- `grpc-pulapka-http1` (1118): nieistniejący schemat `grpcpss://` zamiast `grpcs://`.
- `azure-v-partycja-klucza` (1050): zapytania bez klucza partycjonowania mają trafiać głównie do jednego serwera, a trafiają do wszystkich.
- `aws-u-lambda-cold-start` (1100): tworzenie ENI przy każdym zimnym starcie. Według dokumentacji AWS interfejs Hyperplane powstaje przy tworzeniu funkcji albo zmianie ustawień VPC.
- `ts-h-satisfies` (rezerwa): `satisfies` z polami `number` i `string` ma zachować literały `3` i `'fast'`. TypeScript 5 (`tsc --strict`) wyprowadza `number` i `string`.

**Poprawka pięciu graderów (2026-12-25):** każda z tych odpowiedzi dostaje teraz 0,5, a etykieta manifestu to `ts-78218eb8fe7e`. Autor sprawdzał poprawki własnymi zdaniami, fałszywymi i podobnymi prawdziwymi. W ostatniej rundzie nowych zdań, przed poprawkami, odrzucono 7 z 9 fałszywych i przyjęto 10 z 13 prawdziwych. Wszystkie zdania są teraz w testach, więc nie są niezależną kontrolą, a inne sformułowanie tej samej tezy nadal może przejść. Pełny pytest (`-m "not toolchain"`): 20 167 zaliczonych, 4 porażki, 120 pominiętych, 1 xfail. Porażki wynikały z obciążenia (`test_0334`, `test_0346`, `test_0932`: brak wolnego miejsca w piaskownicy; `test_2274`: przekroczony czas) i przeszły po ponowieniu.

**Za surowe oceny:** wszystkie 13 dotyczyły rezerw ze starymi graderami (poprawione niżej): `azure-h-koszt-bezczynny` (w obu przebiegach), `zagadka-swiece`, `csv-u-dialekt-niestandardowy`, `wniosk-u-dowody-rozkladowe`, `json-u-diff-patch`, `azure-rbac-vs-sas`, `pl-u-szyk`, `grpc-h-strumien-blokuje`, `ts-u-deep-readonly`, `linux-h-rozwiniecie-cudzyslow`, `c-v-printf-znak` i `docker-u-sekrety-w-obrazie`.

**Pomyłki sędziego:** `log-stoliki` (1151) (podał drugie rozwiązanie sprzeczne z warunkami), `ts-u-strukturalne-rownanie` (1106), `json-u-jsonpath` (1123), `aws-cli-cloudwatch` (1115) (nie zauważył, że `jq` czyta pole `count` zamiast `count()`) i `linux-v-liczba-otwartych-plikow` (1077).

**Sporne, zależne od polecenia:** `pl-h-aspekt` (1157), `instr-v-zakaz-litera` (1162), `pl-u-stylistyka-urzędowa` i `k8s-h-aktualizacja-przerwala` (polecenie nie wymieniało Kubernetesa).

### Poprawka rezerw i spornych poleceń (2026-12-25)

- **Polecenia:** doprecyzowano 1157, 1162 i `k8s-h-aktualizacja-przerwala`. `pl-u-stylistyka-urzędowa` miała dobre polecenie, a grader wymagał terminów gramatycznych, o które nie pyta.
- **Nowe odpowiedzi:** 1157 i 1162 wygenerowano ponownie z ustawieniami partii: `results/core-v1-1120-1194-nowe-polecenia/bench-20261225-103353.json` i `runspec-dded27bb94ec.json`. Partię nadal odtwarza pierwotny przebieg; skróty dawnych poleceń są w `POLECENIA_PRZED_ZMIANA` narzędzia doboru. Rezerwa Kubernetesa potrzebuje nowej odpowiedzi, gdy zostanie wybrana.
- **Gradery:** 15 rezerw ma nowe rubryki w `localbench/tasks/_internal/core_extension_rezerwy.py`: `ts-h-satisfies`, dwanaście za surowych i obie sporne. Sprawdzają tylko to, o co pyta polecenie.
- **Wzorce:** poprawiono błędy w `ts-h-satisfies` (`Record<string, …>` nie sprawdza nazw kluczy), `ts-u-deep-readonly`, `c-v-printf-znak`, `pl-u-szyk`, `linux-h-rozwiniecie-cudzyslow` i `docker-u-sekrety-w-obrazie`; `azure-rbac-vs-sas` uzupełniono o to, kiedy użyć RBAC.

Dwa zestawy kontrolne dla tych 15 zadań i karty 1157 napisał osobny agent bez wglądu w gradery. Pierwszy wynik, przed poprawkami z danego zestawu:

| Zestaw | Gradery | Poprawne z oceną 1 | Błędne odrzucone |
|---|---|---:|---:|
| 1 | stare | 4/48 | 45/48 |
| 1 | nowe | 36/48 | 34/48 |
| 2 | stare | 3/32 | 29/32 |
| 2 | nowe | 18/32 | 12/32 |

W zestawie 2 każda błędna odpowiedź była pełna i miała jedną fałszywą tezę. Po poprawkach oba zestawy przechodzą w całości i są w testach, więc nie są już niezależną kontrolą. **Ograniczenie:** na nowych odpowiedziach gradery nadal często przepuszczą płynną fałszywą tezę i czasem obniżą ocenę poprawnej odpowiedzi. Po wybraniu tych zadań do partii potrzebny jest nowy zestaw kontrolny i przebieg sędziego.

Etykieta manifestu: `ts-23a584e97c0c`. Pełny pytest (`-m "not toolchain"`): 20 441 zaliczonych, 7 porażek, 120 pominiętych, 1 xfail. Sześć porażek wynikało z obciążenia (brak wolnego miejsca w piaskownicy albo przekroczony czas) i przeszło po ponowieniu. Siódma, `test_1995`, była błędem nowego gradera `json-u-diff-patch`: przyjmował tezę, że `test` czyni łatkę odwracalną. Po poprawce powtórzono testy wymieniające zmienione zadania, moduły i manifesty, a nie cały zestaw.

### Trzeci zestaw kontrolny i sędzia (2026-12-25)

Polecenia 1122, 1136, 1172, 1189 i 1193 doprecyzowano, a wzorce 1153, 1171, 1175 i 1183 poprawiono; szczegóły są przy kartach. Nowe odpowiedzi, razem z rezerwą `k8s-h-aktualizacja-przerwala` (1), są w `results/core-v1-1120-1194-nowe-polecenia-2`, `-3` (1172) i `-4` (1122). Odpowiedzi 1122 i 1172 z `-2` dotyczą wcześniejszej wersji poleceń.

Osobny agent napisał bez wglądu w gradery 88 odpowiedzi do 22 zadań: 15 rezerw i siedmiu kart ze zmienionym poleceniem. Pierwszy wynik, przed poprawkami:

| Ocena | Poprawne przyjęte | Błędne odrzucone |
|---|---:|---:|
| Stare gradery | 13/44 | 38/44 |
| Nowe gradery | 33/44 | 22/44 |
| Sędzia `qwen4-35b-a3b-ultra` | 40/44 | 44/44 |
| Pełna ocena tylko przy zgodzie obu | 29/44 | 44/44 |

- Cztery pomyłki sędziego to fałszywe zarzuty wobec prawdziwych twierdzeń: zwalnianie Azure Firewall, `strict=True` w `csv`, mapowanie prymitywów w TypeScript i bajt 0xBF jako „ż” w ISO-8859-2.
- **Wniosek:** gradery słabo wykrywają płynną fałszywą tezę, a sędzia robi to dobrze. Po każdym przebiegu trzeba uruchomić sędziego i ręcznie sprawdzić rozbieżności. Sędzia nadal nie zmienia ocen.
- Zestaw wykazał też błąd w próbie autora: rekurencja `[infer H, ...infer R]` bez przypadku `[]` gubi długość krotki (sprawdzone `tsc`).
- Po poprawkach zestaw przechodzi w całości i jest w testach, więc nie jest już niezależną kontrolą.

Etykieta manifestu: `ts-6a7d778f1396`. Pełny pytest (`-m "not toolchain"`): 20 555 zaliczonych, 3 porażki, 120 pominiętych, 1 xfail. Porażki (`test_resume_sprzeczne_ref`, `test_1136`, `test_1182`) wynikały z obciążenia i przeszły po ponowieniu.

**Pozostałe uwagi dla recenzenta:** w 1162 „bez utraty treści” nie jest zdefiniowane, więc uzasadnione „tak” i „nie” są poprawne. W 1193 nie podano celowo, czego dotyczy 5% ani czy zeznanie obciąża oskarżonego.

**Zmieniony starszy test:** próba wyliczanki dla `yaml-safe-load` w `test_korekta_wzorcow_rownoleglosc_yaml.py` oczekiwała dokładnej oceny 0,86 z dawnej skali siedmiu kryteriów, a teraz ⅔.

## Sprawdzenia zbiorcze

- **Pełny pytest** (`-m "not toolchain" -n 4 --dist loadscope`, WSL, klon na dysku Linuksa): 20 065 zaliczonych, 4 porażki, 120 pominiętych, 1 xfail. Wszystkie cztery (`test_0236`, `test_0354`, `test_1136`, `test_1177`) nie dostały wolnego miejsca w piaskownicy i przeszły uruchomione pojedynczo.
- **Testy z kompilatorami** (`-m toolchain -n 3`), z JDK i Kotlinem: 629 zaliczonych, 6 porażek, 13 pominiętych. Dwie porażki to także brak miejsca w piaskownicy; po ponowieniu przeszły. Pozostałe cztery występują z tymi samymi komunikatami na czystym `57a9246` (543 zaliczone, 4 porażki): `log-sylogizm-1` bez wzorca i testu oraz oceny `kod-test-jednostkowy`, `alg-binary-search-kod` i `u-top-python-hanoi` inne niż w dawnym audycie.
- **Po pełnym przebiegu** poprawiono dwie odpowiedzi kontrolne karty 1162 i listę duplikatów. Powtórzono próby partii i testy doboru: 1115 zaliczonych.
- **Manifest zadań:** ta partia zmienia 71 wpisów; etykieta `ts-807268475bc2`. `manifest/task-spec-v3.json` zmienił się z powodu poprawionego polecenia karty 1192.
- **TaskSpec v3:** `v3_migracja.py --check` zgodny dla 1786 zadań; `v3_audyt.py`: 5/5 kontroli, 0 błędów.
- **Dobór i rdzeń:** `dobor_rozszerzenia_rdzenia.py --sprawdz`: 29/29 partii zgodnych; `rdzen_lista.py --check`: 74 kandydatów, 0 przyjętych.
