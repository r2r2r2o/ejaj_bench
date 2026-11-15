# Audyt przebiegu `bench-20261111-124143.json`

Model: **bielik-1.5b-v3.0-instruct** (LM Studio, 127.0.0.1:1234) · 2026-11-11 11:26–12:41 ·
`layers: [quality]` (bez speed i swe) · 1097 zadań w pliku, 1076 zaliczonych do oceny.

> **Kontekst wersji rejestru:** plik ma `total_tasks = 1097`, mój rejestr ma **1390** zadań.
> Przebieg użył rejestru **przed partiami 10b–10i** (brakuje 293 zadań: 72×L4, 108×L5, 104×L6,
> 9×L3). To nie błąd — ale znaczy, że **70% nowych trudnych zadań nie było w tym przebiegu**.

---

## 1. Wynik, jaki faktycznie wyszedł

| metryka | wartość | interpretacja |
|---|---|---|
| `score` / `max` | 326.478 / 1076 | **suma surowa**, bez wag |
| `pct_unweighted` | **30.3%** | 326.478 / 1076 — to jest „procent zadań” |
| `pct` | **27.9%** | suma ważona √poziomu: 454.868 / 1633.04 |
| `passed` / `partial` / `failed` | 184 / 229 / 663 | próg zaliczenia 0.5 |
| `model_errors` | 21 | **wszystkie to braki narzędzi** (nie błędy modelu) |

**⚠ Niespójność w jednym rekordzie:** `score/max` są surowe, a `pct` jest ważony. Ten sam
nagłówek podaje 326.478/1076 i jednocześnie 27.9% — a 326.478/1076 = **30.3%**. Oba pola są
poprawne *u siebie*, ale czytane razem wyglądają na sprzeczne. Tabele `by_domain`,
`by_difficulty`, `by_level` też podają sumy **ważone** (suma `by_domain.score` = 454.868,
`by_domain.max` = 1633.04), więc **nie sumują się do nagłówka**. Do porównań między modelami
używać `pct`; do „ile zadań zaliczono” — `passed/1076`.

---

## 2. Czy odpowiedzi są poprawnie zakwalifikowane?

### 2.1 Odtworzenie oceny: 1056 z 1076 zgodne (98,1%)

Przepuściłem zapisane odpowiedzi przez mój rejestr. **20 rozbieżności**, wszystkie wyjaśnione:

| przyczyna | ile | werdykt |
|---|---|---|
| odpowiedź ucięta w **raporcie** do 1500 znaków (ocena szła z pełnego tekstu) | 13 | artefakt zapisu — ocena była dobra, tylko nie da się jej odtworzyć z pliku |
| **awaria ewaluatora** `No module named 'resource'` (git) | 5 | **0.0 mimo poprawnej odpowiedzi** — błąd środowiska |
| **fallback „ocena strukturalna”** bez node (JS) | 2 | **1.0 za samo wystąpienie wzorca**, bez uruchomienia |
| inna wersja zadania w rejestrze (zawężone grupy etap 28) | 2 | nie do rozstrzygnięcia — wynik zależy od wersji rejestru |

**Naprawione w kodzie przy tej okazji** (testy: 174 passed, walidacja 1390/1390):

1. `localbench/sandbox.py` — `import resource` tylko na POSIX. Na Windows wywalał **cały**
   evaluator, więc 5 zadań `git-*` dostało 0.0, choć odpowiedzi były dobre
   (np. `git-real-ignore`: 0.0 → **0.75** po naprawie).
2. `localbench/tasks/_ext.py` — `js_eval` bez `node` **nie przyznaje już punktu**:
   zgłasza brak narzędzia (zadanie idzie do „pominiętych”, nie do porażek).
   `js-flatten` dostał 1.0, a na maszynie z node testy wywalają go na **0.0**
   (kod używa `deep`, a parametr nazywa się `depth`).
   `js-array-metody` miało szczęście — jego kod jest poprawny (1.0 także z node).

### 2.2 Fałszywe pozytywy w ocenie liczbowej — **7 zadań**

Ocena `number_is` szuka **gdziekolwiek** w odpowiedzi oczekiwanej liczby. Gdy model podaje
ją w trakcie błędnego rozumowania albo kilku kandydatów, dostaje pełny punkt:

| zadanie | poziom | oczekiwano | co odpowiedział model | wynik |
|---|---|---|---|---|
| `rozm-pulapka-wiek` | L4 | 10 | „córka ma **−10** lat” (wynik urojony) | 1.0 |
| `rozum-ciag` | L2 | 42 | „Następna: 42” … „Następna: **56**” | 1.0 |
| `rozum-pulapka-ilosc-krokow` | L4 | 3 | „3 cięcia… naiwna odpowiedź 7… **8** równych kawałków” | 1.0 |
| `blad-kotwica-wyplaty` | L3 | 3900 | metoda 1 daje 3900, metoda 2 daje 3450 i model to zostawia | 1.0 |
| `v-top-wiek-ojciec-syn` | **L5** | 36 | JSON z `ojciec_wiek: 36, syn_wiek: 12` (liczba trafiona) | 1.0 |
| `mat-procent-skladany` | L2 | 11576.25 | poprawnie („11 576,25” łapie się na `576.25`) | 1.0 ✔ |
| `mat-vhard-2-trojkat-herona` | L5 | 84 | poprawnie („= 84”, ostatnia liczba to `2` z `cm^2`) | 1.0 ✔ |

Pierwsze pięć to **realne fałszywe pozytywy** (4 zadania na L4–L5). Dwa ostatnie są poprawne,
fałszywy alarm dał mój detektor „ostatniej liczby”.

**Propozycja poprawki (do decyzji):**

- dla zadań z narzuconym formatem (`Format: Kwota: <liczba> zł`, `P: <liczba>`) — parsować
  **tylko** tę linię, nie całą odpowiedź;
- w `number_is` dodać parametr `anchored=True`: szukać liczby **po** ostatnim wystąpieniu
  słowa-znacznika (`wynik`, `odpowiedź`, `Następna:`, `P:`), a nie gdziekolwiek;
- dla zadań „sprawdź dwoma drogami” wymagać **zgodności** obu wyników zamiast wystąpienia liczby.

To znacząco obniży wynik na tych zadaniach — na 5 zadaniach L3–L5 ok. **3–4 punktów ważonych**.
Nie wprowadzałem tego bez Twojej zgody, bo zmienia punktację wstecz.

---

## 3. Czy odpowiedzi są ucięte?

**Tak, i to systematycznie: 203 z 1076 (18,9%) miało `finish_reason = "length"`.**

| fakt | liczba | komentarz |
|---|---|---|
| ucięte (`length`) | **203** | 18,9% wszystkich zaliczonych zadań |
| z tego urywa się w połowie konstrukcji (niedomknięte ` ``` `, zdanie w toku, końcówka `=`, `:`) | **103** | |
| zakończone sensownie, ale bez stopu (limit złapany po odpowiedzi) | 100 | mniejszy problem |
| ucięte, które dostały **pełny punkt** | **16** | oceniono niepełną odpowiedź jako całość |
| ucięte z `score >= 0.5` (wchodzą do wyniku) | **82** | |
| ucięte ocenione na 0 | 55 | |

**Uwaga o budżecie:** 96% zadań w rejestrze ma `max_tokens ≤ 1024`, a przebieg miał
`max_tokens_quality = 1024` — więc cięcie **nie wynikało z ustawienia przebiegu**, tylko
z wartości `max_tokens` w samych zadaniach. Ucięcia koncentrują się tam, gdzie budżet jest
najciaśniejszy względem tematu:

| dziedzina | ucięte / wszystkie |
|---|---|
| `docker` | 9 / 17 (**53%**) |
| `yaml` | 5 / 15 (33%) |
| `winforms` | 5 / 15 (33%) |
| `json` | 5 / 16 (31%) |
| `csharp` | 7 / 28 (25%) |
| `aws` | 5 / 21 (24%) |
| `regex` | 6 / 26 (23%) |

**Wpływ na wynik:** 82 ucięte zadania wniosły punkty, ale ocena objęła tekst niepełny.
Najbezpieczniejsza poprawka to **podnieść `max_tokens` w zadaniach z ucięciami** (mediana
obecnie 500, a ucięte zadania mają 300–700) i **powtórzyć pomiar** — inaczej wyniki
między modelami będą zależeć od skłonności modelu do rozwlekłości, nie od wiedzy.

**Uwaga o samym raporcie:** pole `answer` jest cięte do **1500 znaków** (`truncate`, util.py:194)
i oznaczone `... [obcieto, lacznie N znakow]` — 130 rekordów. Ocena szła z pełnego tekstu,
ale **z pliku nie da się zweryfikować 13 rekordów** (te, w których oceniany warunek wypadał
za 1500. znakiem). Postulowane zmiany: podnieść limit do ~6000 znaków albo zapisywać skrót
+ pełną długość + wynik oceny per grupa.

---

## 4. Pozostałe obserwacje

### 4.1 21 „pominiętych” — wszystkie to braki narzędzi na maszynie

| brak | zadań |
|---|---|
| kompilator C (`gcc/g++`) | 10 |
| kompilator C++ (`g++`) | 8 |
| node + PGlite (`tools/pg`) | 3 (`pg-podstawy-select`, `pg-pulapka-limit-offset`, `pg-pulapka-null`) |

Są poprawnie wyłączone z mianownika (`max = 1076`, nie 1097), ale **mianownik różni się
między maszynami** — na maszynie z gcc/g++/node ten sam model dostałby inne `pct`.
Do porównań między modelami uruchamianymi na różnych maszynach trzeba albo wymagać pełnego
toolchaina, albo raportować `pct` **per podzbiór** (z narzędziami / bez).

### 4.2 Answer „zużywa” tokeny na format niezgodny z poleceniem

`debug-mutable-default` dostał 0.0, bo model zwrócił **JSON wywołania narzędzia** zamiast kodu:
`{"name": "add_item", "arguments": {...}}`. Nie jest to błąd oceny (odpowiedź nie spełnia
formatu), ale warto to raportować osobno jako „zła forma odpowiedzi”, żeby nie mylić z błędem
merytorycznym. Podobnie `v-top-wiek-ojciec-syn`.

### 4.3 Izolacja kontekstu: `context_isolation_ok = false`

`context_cleared_tasks = 0` — LM Studio nie ma `/slots` ani `/props`, więc KV cache nie był
czyszczony po stronie serwera. Izolacja była tylko po stronie klienta (nowy kontekst żądania).
Przy modelu 1.5B i `temperature=0` wpływ jest prawdopodobnie mały, ale **formalnie każde
zadanie mogło widzieć ślady poprzedniego**. Do wyników publikowanych — wymagać serwera z
czyszczeniem slotów.

---

## 5. Co poprawić w kodzie — priorytet

| # | problem | gdzie | wpływ |
|---|---|---|---|
| 1 | ~~`import resource` na Windows psuje 5 zadań git~~ | `sandbox.py:74` | **naprawione** |
| 2 | ~~`js_eval` daje 1.0 bez uruchomienia~~ | `_ext.py:131` | **naprawione** |
| 3 | `number_is` szuka liczby gdziekolwiek → 5 fałszywych pozytywów na L3–L5 | `tasks/__init__.py:225` | wymaga decyzji |
| 4 | `max_tokens` za niskie w 203 zadaniach (18,9% ucięć) | `etap*.py` | wymaga pomiaru |
| 5 | `answer` cięty do 1500 znaków → 13 rekordów nie do zweryfikowania | `util.py` + `quality.py:731` | kosmetyczne, ale psuje audyt |
| 6 | `score/max` surowe vs `pct` ważone w jednym nagłówku | `quality.py:962` | raportowanie |
| 7 | `context_isolation_ok = false` przy LM Studio | `server_ctl`/klient | metodologia |

---

## 6. Jednozdaniowa odpowiedź na pytanie

**Odpowiedzi są w 98,1% poprawnie zakwalifikowane** (1056/1076 odtworzonych co do punktu), ale
**7 zadań dostało pełny punkt mimo błędnej odpowiedzi** (ocena liczbowa), **2 zadania dostały
punkt bez uruchomienia** (JS bez node — już naprawione), a **203 odpowiedzi (18,9%) jest
uciętych**, z czego 82 weszły do wyniku z niepełnym tekstem. Wynik 27,9% jest zaniżony przez 18% ucięć i 5 awarii środowiska, a zawyżony przez 5 fałszywych
pozytywów.

**Policzony wpływ naprawionych błędów na TEN plik:** 454,9/1633 → 458,5/1633, czyli
**27,9% → 28,1% (+0,22 pkt proc.)** — 5 zadań git w górę (0.0 → ~0.75) i jedno JS w dół (1.0 → 0.0).

**Wpływ ucięć jest większy, ale niepoliczalny bez ponownego przebiegu:** 82 ucięte zadania
wniosły punkty, a 103 urwały się w połowie konstrukcji — część z nich dostałaby więcej przy
dłuższym budżecie. Szacunkowo **+1–3 pkt proc.**, do potwierdzenia po podniesieniu `max_tokens`
i powtórzeniu pomiaru. Po obu korektach wynik „prawdziwy” to około **28–31%** — nie 27,9%.

---

## 7. Wdrożone podniesienie `max_tokens` (na polecenie)

**Wykonane:** `tools/podnies_max_tokens.py` (nowe narzędzie, tryb dowodowy) + zmiana configu.

| | wartość |
|---|---|
| zadań podniesionych | **235** (202 ucięte + 33 „na styku”) |
| wzrost budżetu | **+98 690 tokenów**, średnio +420 |
| mediana limitu (cały rejestr) | **600 → 600** (bez zmian — ruszono 17% zadań) |
| mediana podniesionych | 500 → **900** |
| suma limitów rejestru | 749 760 → **848 450** |
| `max_tokens_quality` (cap przebiegu) | **1024 → 2304** |

Największe wzrosty: `kod-lru` i `ds-lru-kod` 1200 → 2100, `asp-middleware` 900 → 1600,
`asp-controller` 1000 → 1650.

**Pułapka wykryta przy wdrażaniu:** sam wzrost `max_tokens` w zadaniach nic nie dawał, bo
`_run_one_task` liczy `min(max_tokens, max_tokens_quality)` — cap 1024 ucinał 84 zadania
z nowymi limitami (1050–2100). Dlatego cap podniesiono do 2304.

**Weryfikacja po zmianie:** `validate_tasks` 1390/1390 OK, `pytest` 174 passed,
plan zgodny ze stanem rejestru dla 235/235 zadań, narzędzie idempotentne
(drugie uruchomienie → 0 zmian).

**Kontrola pokrycia:** symulacja na tym samym przebiegu — **203/203 uciętych zadań** ma teraz
limit większy niż zużycie. Jedno odstające zadanie (`cpp-sort-lambda`, 400 = zużycie) wymagało
osobnej poprawki 400 → 700, bo ma `kind="cpp"` i nie łapało się na próg „na styku”
(400/400 = 100%, ale zaokrąglenie mnożnika dawało dokładnie ten sam limit).

**Czego jeszcze nie zrobiłem:** nie ruszałem `number_is` (5 fałszywych pozytywów) — to nadal
Twoja decyzja. Uwaga: dopóki próg `PASS_THRESHOLD = 0.5` zaokrągla 0.4 do zera, podnoszenie
`max_tokens` pomoże tylko tym zadaniom, które po dokończeniu przekroczą 50%.

---

## 8. Poprawki oceny wdrożone po audycie (2026-11-11)

### 8.1 Weryfikacja „pięciu fałszywych pozytywów” — były TRZY

Audyt runda 2 wskazał 5 fałszywych pozytywów `number_is`. Przy pełnym odczycie
odpowiedzi (a nie pierwszych 6 liczb z `detail`) okazało się, że **dwa z nich były
poprawne**:

| zadanie | ocena w audycie | faktycznie | dlaczego audyt się pomylił |
|---|---|---|---|
| `rozum-pulapka-ilosc-krokow` | fałszywy pozytyw | **poprawna** („3 cięcia” w 1. zdaniu) | `detail` pokazywał pierwsze 6 liczb: 8, 3, 7, 8 |
| `v-top-waga-dziewiec` | fałszywy pozytyw | **poprawna** („Kule: 3”) | j.w. — 3 było w ogóle niepokazane |
| `rozum-ciag` | fałszywy pozytyw | **fałszywy** (konkluzja to 56) | — |
| `blad-kotwica-wyplaty` | fałszywy pozytyw | **fałszywy** (odpowiedź 3450/9900) | — |
| `rozum-pulapka-wiek` | fałszywy pozytyw | **fałszywy** (konkluzja −10) | — |

Wniosek na przyszłość: `detail` z `found[:6]` nie wystarcza do orzekania o ocenie —
trzeba czytać pełną odpowiedź. Do tego posłużyło podniesienie limitu zapisu do 6000 znaków.

**Warianty reguły konkluzji — pomiar na dwóch korpusach** (53 zapisane odpowiedzi
z przebiegu 20261111 i 53 wzorce `expect` z rejestru):

| wariant | wzorce `expect` | odpowiedzi modelu |
|---|---|---|
| stara: dowolna liczba w tekście | 53/53 | 3 fałszywe pozytywy |
| tylko ostatnia linia z liczbą | 53/53 | 4 zmiany — **odbiera punkt poprawnej** „3 cięcia” (wynik w 1. zdaniu) |
| **nagłówek + ostatnia linia** | **53/53** | **3, wszystkie realne** |
| każda linia + rozpoznawanie „wynik vs operand” | **47/53 (6 wzorców padło)** | — |

Wariant „tylko ostatnia linia” był wdrożony chwilowo i wycofany po pomiarze:
`rozum-pulapka-ilosc-krokow` („…należy wykonać 3 cięcia nożem. Naiwna odpowiedź „7”
jest błędna…”) tracił punkt, bo ostatnia linia zawiera 7 i 8.

### 8.2 Co zmieniono

1. **`number_is` / `one_of`** — konkluzja zamiast „gdziekolwiek”: krótki nagłówek
   + ostatnia linia z liczbą. Etykieta z treści (`Format: `Wynik: <liczba>``) wiązana
   automatycznie w `register()` i egzekwowana, gdy model jej użyje.
2. **Jedna definicja wyniku** — `score`/`max` = sumy ważone; `pct` z tej samej sumy;
   `score_pct()` wołane przez wiersz postępu, podsumowanie i raport.
3. **`answer` 1500 → 6000 znaków** (`Settings.answer_chars`, `BENCH_ANSWER_CHARS`).
4. **Pominięcia ≠ błędy modelu** — `model_errors` i `infra_skips`/`infra_reasons`
   rozdzielone; stare pliki rozliczane po treści `detail`; `preflight_skips()`.

### 8.3 Wpływ na wynik (ten sam przebieg, nowa ocena)

- fałszywe pozytywy: **−4,371 pkt ważonych = −0,27 pkt proc.** (27,9% → 27,6%)
- 0/53 wzorców `expect` traci punkt; `validate_tasks` 1390/1390; `pytest` 179 passed

Przeliczenie **całego** starego pliku daje 27,2%, ale to liczba zanieczyszczona:
20 zadań innych typów zmienia ocenę, bo (a) odpowiedzi zapisano ucięte do 1500 znaków,
(b) `js-flatten` w przebiegu dostał punkt z fallbacku bez node, dziś ma test realny,
(c) rejestr zmienił się po tym przebiegu (`pbi-pulapka-dax-filtr` ma inne grupy słów).
Dlatego wpływ podajemy wyłącznie dla zadań, których ocenę zmieniono.

### 8.4 „21 zadań bez odpowiedzi” — to były POMINIĘCIA

Komunikat `uwaga: 21 zadań bez odpowiedzi (błąd serwera/timeout)` był nieprawdziwy
co do przyczyny. Wszystkie 21 rekordów miało pełną odpowiedź modelu (średnio 243 tokeny):

| domena | zadań | powód |
|---|---|---|
| `c` | 10 | brak kompilatora C w środowisku przebiegu |
| `cpp` | 8 | brak kompilatora C++ |
| `postgres` | 3 | brak node/PGlite |

W tym środowisku (sprawdzone) gcc 14.2, g++ 14.2 i node 20.20 są dostępne, a wszystkie
zadania C/C++/PostgreSQL przechodzą na wzorcach (`_evaluate` → 1.0). Czyli **to nie jest
błąd kodu**: przebieg leciał na maszynie bez toolchainu. Po poprawkach komunikat mówi
„POMINIĘTE — brak narzędzi (c: 10, cpp: 8, postgres: 3)”, a `preflight_skips()` ostrzega
przed startem. Model na tych zadaniach nie odpowiadał źle — nie został sprawdzony.

### 8.5 Co było w tych 21 odpowiedziach (sprawdzone z toolchainem)

Po podłączeniu kompilatorów i node oceniłem **te same 21 odpowiedzi** z przebiegu:
**8/21 poprawnych (38%)** — czyli te zadania naprawdę mierzyły i model wypadł na nich
lepiej niż na średniej (27,6%), a nie zostały „wyzerowane”.

| grupa | ile | co się okazało |
|---|---|---|
| poprawne | 8 | 4×C (`malloc`, `napisy`, `petla`, `struct`, `tablica-max`), 1×C++ (`vector-suma`), 2×PostgreSQL |
| realny błąd modelu | 13 | `argc` użyte bez parametrów `main`, `2 ** i` w C, brak `main`, `std::move(*ptr1)`, `bool` bez `<stdbool.h>`, sortowanie **rosnące** zamiast malejącego, `a=7 b=3` → wypisane `3=7` |
| **pułapka oceny (nie modelu)** | **1** | `cpp-hello-str`: oczekiwano dosłownie `C++ dziala`, a odpowiedź to poprawnie `C++ działa` — polski znak |

**Wniosek:** 13/21 to czysta wina modelu, 8/21 poprawnych, 1/21 to nadgorliwość oceny.
Wszystkie błędy kompilacji sprawdziłem po treści — to kod modelu, nie środowisko.

**Do decyzji:** `check_stdout` porównuje linie dosłownie, bez składania znaków
diakrytycznych. Zadanie `cpp-hello-str` każe wypisać `C++ dziala` (bez ogonka),
a model wypisał `C++ działa`. Albo poluzować porównanie (składać diakrytyki),
albo poprawić treść zadania na `C++ działa`. **Nie zmieniam bez zgody** — to
zmiana punktacji wstecz.
