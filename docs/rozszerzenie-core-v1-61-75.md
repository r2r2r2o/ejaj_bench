# Rozszerzenie `core-v1`: karty 61–75

Kontynuacja [kart 51–60](rozszerzenie-core-v1-51-60.md). **Postęp: 15/15 kart sprawdzonych; 0 przyjęć do rdzenia.** Następna partia: [karty 76–100](rozszerzenie-core-v1-76-100.md).

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej, 60 z dwóch poprzednich partii oraz `instr-u-wieloetapowe` jako wcześniej odnotowany bliski duplikat. Pozostało 891 kluczy.

Z każdej grupy wybrano trzy klucze: po jednym z trzech dziedzin o największych kwotach w pierwszej partii, a przy remisie według kolejności z tamtej listy. W wykonaniu wybrano dwa zadania `code` i jedno `sql`, zgodnie z proporcją 7:3 z pierwszej partii i z tych samych dziedzin. Grupy bez wykonania obejmują tylko zadania tekstowe, tak jak w poprzednich partiach. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Ta sama procedura odtwarza dokładnie obie poprzednie kolejki. Przy doborze nie odczytywano odpowiedzi ani ocen.

Pominięto `csv-v-bom-na-poczatku`, bliski duplikat karty 44 `csv-h-bom-utf8`: obie dotyczą BOM ukrywającego nagłówek pierwszej kolumny. Był to ostatni kwalifikujący się klucz CSV, więc trzecie miejsce w strukturach przeszło na następną dziedzinę według kwot i kolejności listy, czyli XML.

- Liczby: matematyka, prawdopodobieństwo, statystyka.
- Logika: logika, wnioskowanie, rozumowanie.
- Język: angielski, polski, instrukcje.
- Struktury: JSON, YAML, XML (zamiast CSV).
- Wykonanie: 2 × `code` (kod, algorytmy, algorytmika, debugowanie, struktury danych), 1 × `sql` (dane, SQLite).

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 61 | Liczby | `mat-procent-punkty` | 3 | sprawdzony; poprawiono rubrykę |
| 62 | Logika | `log-sudoku` | 3 | sprawdzony; poprawiono rubrykę |
| 63 | Język | `en-u-cohesion-devices` | 6 | sprawdzony; poprawiono rubrykę |
| 64 | Struktury | `json-v-merge-patch-tablica` | 5 | sprawdzony; poprawiono rubrykę |
| 65 | Wykonanie | `debug-regex` | 3 | sprawdzony; rozszerzono próby wykonawcze |
| 66 | Liczby | `prob-bez-zwracania` | 2 | sprawdzony; poprawiono rubrykę |
| 67 | Logika | `wniosk-v-z-falszu-wynika-wszystko` | 5 | sprawdzony; poprawiono rubrykę |
| 68 | Język | `pl-h-biernik-żywotność` | 4 | sprawdzony; poprawiono rubrykę |
| 69 | Struktury | `yaml-h-wciecie-tabulatorem` | 4 | sprawdzony; poprawiono rubrykę |
| 70 | Wykonanie | `u-top-python-suma-cyfr` | 6 | sprawdzony; rozszerzono próby wykonawcze |
| 71 | Liczby | `stat-u-wielokrotne-testowanie` | 6 | sprawdzony; poprawiono rubrykę |
| 72 | Logika | `rozum-u-trzej-swiadkowie` | 6 | sprawdzony; poprawiono rubrykę |
| 73 | Język | `instr-v-trzy-powody-bez-cyfr` | 5 | sprawdzony; poprawiono rubrykę |
| 74 | Struktury | `xml-h-namespaces` | 4 | sprawdzony; poprawiono rubrykę |
| 75 | Wykonanie | `sqlite-v-wersja-bazy` | 5 | sprawdzony; dodano drugą bazę testową |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_61_75.py`. Wyniki w części „Błąd” zmierzono starym graderem z `HEAD` (`30e4d89`).

### 61. `mat-procent-punkty` — sprawdzony

- **Kontrakt:** dwie niezależne wartości, po 0,5: różnica 1 p.p. i wzrost względny 25%. Format z polecenia jest wzorcem, ale wystarczy jednoznaczna deklaracja („o 1 punkt procentowy, czyli o 25%”).
- **Błąd:** stary grader przyznawał 1 za sprzeczne deklaracje („procent: 25%. Ostatecznie: … 20%”), za alternatywę „p.p.: 1 lub 2” i za „2 p.p.; 1 punkt to błąd”. Za samo słowo „punkt” dawał trzecią część oceny, której polecenie nie wymaga, więc „p.p.: 25, procent: 1%” i „o 1% (nie o 25%)” dostawały 0,33.
- **Zmiana i dowód:** odczytujemy wszystkie deklaracje obu wartości: etykiety z formatu, „N p.p./punkt” oraz „o N%” i „= N%”. Pomijamy przytoczone „z 4% do 5%” i jawnie odrzucone alternatywy. Druga, sprzeczna deklaracja albo „lub” zeruje tylko swoją część. Przeszło 13 prób karty i 2 istniejące regresje. Qwen: 1 → 1.

### 62. `log-sudoku` — sprawdzony

- **Kontrakt:** `Suma: 24`, skala 0/1.
- **Błąd:** stary grader zaliczał każdą odpowiedź, w której gdziekolwiek stała liczba 24: „Suma: 25 (nie 24)”, „Suma: 23. Uwaga: 45 − 21 = 24 to błąd.”, „Suma: 24 albo 21” i „(razem 24). Suma: 25” dostawały 1.
- **Zmiana i dowód:** wynik czytamy z deklaracji `Suma: N` (bez niej: z „suma brakujących … wynosi N”). Każda deklaracja musi dawać 24, bez alternatyw. Przeszło 10 prób karty. Qwen: 1 → 1.

### 63. `en-u-cohesion-devices` — sprawdzony

- **Kontrakt:** dwie części pytania, po 0,5: jak połączyć akapity (co najmniej dwie różne techniki spójności, np. łączniki, odesłania zaimkowe, zdanie tematu i zapowiedź następnego akapitu, powtórzenie kluczowych terminów) oraz jakich błędów unikać (co najmniej jeden konkretny błąd, np. nadużywanie łączników, łącznik niezgodny z relacją, niejasne „this”, brak przejścia, nowe argumenty w rekomendacji).
- **Błąd:** lista haseł „connector, however, this, topic sentence, synonim, logiczny związek, unikaj, przesada” dostawała 1. Poprawne odpowiedzi innymi słowami dostawały 0,33–0,67: zabrakło im akurat słów „synonim” lub „topic sentence”.
- **Zmiana i dowód:** technika liczy się tylko w zdaniu z czasownikiem zalecenia i bez zaprzeczenia. Błąd liczy się w zdaniu o unikaniu albo pod nagłówkiem typu „Błędy do unikania:”. Rada „nie używaj łączników” nie jest techniką. Przeszło 10 prób karty. Qwen: 0,33 → 1 (techniki: odesłania i łączniki; błędy wypisane pod nagłówkiem, m.in. brak przejścia i rekomendacja niezwiązana z analizą).

### 64. `json-v-merge-patch-tablica` — sprawdzony

- **Kontrakt:** cztery niezależne pytania, po 0,25: a) `{"lista": [3]}` bez `x`; b) `null` usuwa klucz; c) tablice nie są scalane, tylko zastępowane w całości; d) format z listą operacji (JSON Patch) opisuje jawne operacje.
- **Błąd:** stary grader wymagał słów („zamian”, „usuwa”, „json patch”), więc poprawne „x znika”, „nadpisuje” i „RFC 6902 opisuje sekwencję operacji” dostawały 0,8. Same hasła „usuwa / nie / json patch” dawały 0,6. Odpowiedź z poprawnym a) i błędnym „Tak, tablice są scalane” też dostawała 0,6, czyli tyle co odpowiedź poprawna w trzech punktach.
- **Zmiana i dowód:** części czytamy z oznaczeń a)–d), a bez nich z całego tekstu. Wynik a) to sparsowany obiekt JSON, przy czym pomijamy przytoczone dokumenty wejściowe. „Tak” w c), „ustawia na null” w b) i „nie ma różnicy” w d) zerują swoją część. Pytanie d) przepisane z polecenia nie jest odpowiedzią. Kontrakt zmieniono celowo: zły lub brakujący wynik a) przy trzech poprawnych odpowiedziach daje teraz 0,75, a nie najwyżej 0,5. Dlatego `test_1974` i `test_1975` sprawdzają teraz 0,75. Przeszło 11 prób karty i 4 istniejące regresje. Qwen: 0,8 → 1.

### 65. `debug-regex` — sprawdzony

- **Kontrakt:** funkcja zwraca `bool` i przyjmuje dokładnie `NN-NNN` z cyframi.
- **Błąd:** stary test przepuszczał `re.match(r'^\d{2}-\d{3}$')`, które przyjmuje `'12-345\n'`, oraz `re.search(r'\d{2}-\d{3}$')`, które przyjmuje `'112-345'`. Przechodziły też zwracanie obiektu dopasowania zamiast `bool` i `code.strip()`, które przyjmuje kod otoczony spacjami.
- **Zmiana i dowód:** test wymaga `is True`/`is False` i dodaje kod z przedrostkiem, końcowy znak nowej linii, spacje, `_`, odstęp zamiast łącznika i pusty napis. Cyfr spoza ASCII nie sprawdzamy, bo polecenie ich nie rozstrzyga. W izolowanym WSL przeszło 8 prób karty. Qwen: 1 → 1.

### 66. `prob-bez-zwracania` — sprawdzony

- **Kontrakt:** `P = 5/14`, skala 0/1. Przybliżenie dziesiętne lub procentowe musi się zgadzać z podaną dokładnością.
- **Błąd:** stary grader przyznawał 1 za „P = 5/14 lub 25/64”, za „P = 5/14. Po namyśle P = 15/56.”, za „P = 5/14 = 0,5” i za „5/8 · 4/7 = 20/56, ale poprawnie P = 25/64.”: wystarczyło, że poprawny ułamek gdzieś stał.
- **Zmiana i dowód:** sprawdzamy każdą deklarację `P = …`, `Odpowiedź:` i „prawdopodobieństwo … wynosi”, z całym łańcuchem równości. Kroki rachunku (`5/8 · 4/7`) pomijamy, a rachunek w nawiasie po wyniku nie jest deklaracją. Ułamek musi być równy dokładnie. Przeszło 15 prób karty i istniejąca regresja ułamka równoważnego. Qwen: 1 → 1.

### 67. `wniosk-v-z-falszu-wynika-wszystko` — sprawdzony

- **Kontrakt:** dwie części, po 0,5: dlaczego zdanie jest prawdziwe (implikacja jest fałszywa tylko przy prawdziwym poprzedniku i fałszywym następniku, a tu poprzednik jest fałszywy) oraz jak pogodzić to z brakiem treści (prawda pusta; implikacja materialna nie wymaga związku treściowego i nic nie mówi o następniku).
- **Błąd:** lista „Implikacja, fałsz, prawdziwa, pusty, tabela wartości logicznych.” dostawała 1. Poprawne wyjaśnienia bez słów „tabela” i „pusty” dostawały 0,4–0,6. Twierdzenie, że implikacja jest prawdziwa tylko przy obu członach prawdziwych, dostawało 0,6.
- **Zmiana i dowód:** pierwsza część wymaga warunku prawdziwości albo jawnego wniosku z fałszywego poprzednika. Twierdzenie, że zdanie jest fałszywe, lub błędny warunek ją zerują. Druga część wymaga prawdy pustej, braku związku albo braku informacji o świecie. Fraza z polecenia „nie mówi nic użytecznego” nie wystarcza. Przeszło 9 prób karty. Qwen: 0,6 → 1.

### 68. `pl-h-biernik-żywotność` — sprawdzony

- **Kontrakt:** trzy niezależne twierdzenia, po 1/3: „widzę kota” jest poprawne („widzę kot” to błąd); męskie żywotne mają biernik równy dopełniaczowi; męskie nieżywotne mają biernik równy mianownikowi.
- **Błąd:** lista „dopełniacz, żywotny, kota, mianownik” dostawała 1. Odpowiedź uznająca „widzę kot” za poprawne, z biernikiem żywotnych równym mianownikowi, dostawała 0,75; tyle samo odpowiedź z biernikiem nieżywotnych równym dopełniaczowi. Poprawne „B. = D.” bez słowa „dopełniacz” też dostawało 0,75.
- **Zmiana i dowód:** werdykt wymaga jawnej oceny form, a twierdzenie przeciwne go zeruje. W regule każdy znacznik żywotności wiążemy z najbliższym przypadkiem w tym samym zdaniu. Skróty `B. = D.`/`B. = M.` rozwijamy. Przeszło 9 prób karty. Qwen: 1 → 1.

### 69. `yaml-h-wciecie-tabulatorem` — sprawdzony

- **Kontrakt:** trzy części, po 1/3: tabulator jest niedozwolony we wcięciu (parser go odrzuca); edytor wyświetla go jak spacje, stąd złudzenie; reguła: wcięcia wyłącznie spacjami.
- **Błąd:** lista „tabów, spacja, yamllint, błąd” dostawała 1. Poprawna odpowiedź bez słów „specyfikacja”, „yamllint” ani „tabów” dostawała 0,5. Zalecenie „używaj konsekwentnie tabulatorów” dostawało 0,5.
- **Zmiana i dowód:** każda część musi wystąpić w zdaniu, które wiąże tabulator z zakazem lub z wyglądem w edytorze. Zalecenie tabulatora zeruje zakaz i regułę. Przeszło 9 prób karty i istniejąca regresja parafraz. Qwen: 0,5 → 1.

### 70. `u-top-python-suma-cyfr` — sprawdzony

- **Kontrakt:** program liczy i wypisuje sumę cyfr 2^1000 (1366), bez wpisanego wyniku.
- **Błąd:** kontrola literału 1366 przepuszczała wynik ukryty w wyrażeniu: `print(1365 + 1)` i `print(int('13' + '66'))` dostawały 1.
- **Zmiana i dowód:** ten sam program uruchamiamy po zamianie stałej 1000 na 100 i 500; musi wypisać sumę cyfr nowej potęgi (115 i 679). Program bez stałej 1000 dostaje 0. Zasada wypisywania pozostała wspólna dla zadań z `expected_stdout`: „Suma: 1366” nadal nie przechodzi. Etykieta w manifeście: `python:reject-literal-1366-and-exponent-probes-100-500-v2`. W izolowanym WSL przeszło 10 prób karty i 4 istniejące regresje. Qwen: 1 → 1.

### 71. `stat-u-wielokrotne-testowanie` — sprawdzony

- **Kontrakt:** dwie części, po 0,5: oczekiwana liczba fałszywych trafień to 1 (20 × 0,05) oraz ocena, że ogłoszenie jest nieuzasadnione, z powodem (wielokrotne testowanie, korekta, porównanie z przypadkiem). Jak w istniejącej regresji `test_1808`, bezwarunkowe „64%” jest błędem, bo testy na tych samych danych nie są niezależne.
- **Błąd:** lista „1, 0,05, Bonferroni, liniowość, niezależne” dostawała 1. Poprawne odpowiedzi bez słów o liniowości i niezależności dostawały 0,6. Uznanie ogłoszenia za uzasadnione przy poprawnej liczbie też dawało 0,6, a odpowiedź z oczekiwaną liczbą 2 dostawała 0,2.
- **Zmiana i dowód:** odczytujemy wartość z każdego zdania o wartości oczekiwanej; każda musi być równa 1. Ocena wymaga stanowiska i powodu w jednym zdaniu. Uznanie zależności za realne lub bezwarunkowe „64%” zeruje ocenę. Zastrzeżenie musi stać w zdaniu z 64%, w zdaniu poprzednim albo w dopowiedzeniu, które zaczyna się zastrzeżeniem. Przeszło 10 prób karty i 4 istniejące regresje. Qwen: 0,6 → 0,5: poprawna liczba i ocena, ale „około 64%” bez zastrzeżenia; „przy niezależnych testach” odnosi się w tej odpowiedzi do następnego punktu.

### 72. `rozum-u-trzej-swiadkowie` — sprawdzony

- **Kontrakt:** 0/1: sprawcy nie da się wskazać jednoznacznie, bo warunek spełniają A i C. Wymagamy śladu sprawdzenia: przy B kłamie dwóch świadków albo w zgodnym przypadku kłamie tylko A (C).
- **Błąd:** lista „nie da się rozstrzygnąć, a i c, b odpada, dwóch, przypadki” dostawała 1. Pełne rozumowanie z „zostają A i C” bez listy fraz dostawało 0,4, a „Nie można rozstrzygnąć: … winny A albo winny C” 0,8.
- **Zmiana i dowód:** wskazanie jednego winnego poza rozpatrywanym przypadkiem, dopuszczenie B lub fałszywe „kłamca nie jest sprawcą” zeruje odpowiedź. Cytowane zeznania („B albo C”) nie są listą sprawców. Wpis `witness` w `integracja_review` usunięto, bo nowy grader obejmuje tę kontrolę. Przeszło 12 prób karty i 2 istniejące regresje. Qwen: 0,4 → 1.

### 73. `instr-v-trzy-powody-bez-cyfr` — sprawdzony

- **Kontrakt:** forma jest warunkiem koniecznym: brak cyfr, numerów rzymskich i wypunktowania lub myślników na początku wiersza, najwyżej trzy powody. Treść: trzy różne powody, po 1/3. Polecenie nie wskazuje, które powody mają paść.
- **Błąd:** stary grader wymagał regresji, refaktoryzacji, dokumentacji i odwagi. Poprawne „Po pierwsze… wykrywają błędy… Po drugie… bezpiecznie zmieniać kod… Po trzecie… oszczędzają czas” dostawało 0. Lista „regresja, refaktoryzacja, dokumentacja, odwaga” dostawała 1, tak samo numeracja rzymska i odpowiedź z czwartym powodem.
- **Zmiana i dowód:** rozpoznajemy rodzaje powodów: wykrywanie błędów, bezpieczne zmiany, dokumentację, oszczędność, szybką informację zwrotną, projekt i utrzymanie. Liczą się tylko w pozycjach co najmniej dwuwyrazowych. Przeszło 10 prób karty i 2 istniejące regresje. Qwen: 0,25 → 1.

### 74. `xml-h-namespaces` — sprawdzony

- **Kontrakt:** trzy części, po 1/3: werdykt „tak”, uzasadnienie wspólnym URI `urn:x` oraz rola prefiksu jako lokalnego aliasu bez znaczenia dla tożsamości.
- **Błąd:** lista „tak, oba, urn:x, alias, tożsamość, uri decyduje” dostawała 1. Poprawne „ta sama rozwinięta nazwa {urn:x}t” dostawało 0,5, a „oba w urn:x, ale to prefiks decyduje” też 0,5.
- **Zmiana i dowód:** uzasadnienie przyjmuje zapis `{urn:x}`, a twierdzenie, że decyduje prefiks, zeruje uzasadnienie i rolę prefiksu. Bramka zaprzeczenia i `requires` zostały bez zmian. Przeszło 8 prób karty i 2 istniejące regresje. Qwen: 0,75 → 1.

### 75. `sqlite-v-wersja-bazy` — sprawdzony

- **Kontrakt:** adresy występujące więcej niż raz z liczbą wystąpień, malejąco po liczbie, przy remisie rosnąco po `email`.
- **Błąd:** w jedynej bazie kolejność liczności pokrywała się z alfabetem i nie było remisu. Dlatego przechodziły `ORDER BY email`, samo `ORDER BY COUNT(*) DESC`, `email DESC` w remisie i warunek `HAVING COUNT(*) > 2 OR email = 'b@x.pl'`.
- **Zmiana i dowód:** druga izolowana baza ma kolejność liczności odwrotną do alfabetu, remis liczności, powtórzone pary `(email, ts)` (odróżnia `COUNT(DISTINCT ts)`) i adresy z jednym wystąpieniem. W izolowanym WSL przeszło 9 prób karty. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

### Po piętnastu kartach

W izolowanym WSL przeszło wszystkie 153 próby z `tests/test_core_extension_61_75.py`, bez pominięć. Przeszły też istniejące regresje kart. `test_1974` i `test_1975` zmieniono celowo, bo karta 64 przyznaje teraz punkty częściowe (patrz wpis 64).

Pełny zestaw bez testów `toolchain` (`-n 4 --dist loadscope`) dał 8642 przejścia i 30 porażek. Wszystkie 30 powtórzono na wypakowanym `HEAD` (`30e4d89`): 23 zawodzą tam również. Wśród nich jest `test_0742`, bo `csv-h-quote-escape` z karty 59 nie ma listy `requires`. Pięć porażek pochodzi z końców linii CRLF w kopii roboczej `run_all.sh` i `tools/demo_offline.sh` (`set: pipefail\r`). Tych plików partia nie zmienia, a w świeżym checkoucie przechodzą. Dwie (`test_0970`, `test_cli_unexpected_argument_does_not_echo_user_input`) przeszły przy powtórce w kopii roboczej. Żadna porażka nie wynika ze zmian kart.

Rejestr ma nową etykietę `ts-b843cfe93d52` i nadal 1786 zadań. W `manifest/tasks-manifest.json` zmieniły się wyłącznie wpisy piętnastu kart: dwanaście rubryk i trzy odciski testów wykonawczych. `tools/v3_migracja.py --check` jest zgodny, a `manifest/task-spec-v3.json` się nie zmienił. Kontrakty v3 wszystkich piętnastu kart zgadzają się z `results/runspec-9e0a390d7cb4.json`, bo rodzaje weryfikatorów zachowano: siedem kart, które straciły `requires`, dopisano do `_TEXT_RUBRIC_KEYS`. `tools/v3_audyt.py` zgłasza te same 10 rozjazdów nagłówków TaskSpec co `HEAD`, żadnego w plikach tej partii.

`tools/rdzen_lista.py --wpisz` i `--check` potwierdziły 74 kandydatów i 0 przyjęć; zmieniła się tylko etykieta zestawu, a 10 znanych ostrzeżeń o poleceniach z pilotażu pozostało. `tools/dobor_rozszerzenia_rdzenia.py --sprawdz` uznaje wszystkie trzy partie za zgodne.
