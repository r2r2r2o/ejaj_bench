# Raport: przegląd kodu + analiza przebiegu 20261111-214702

Data: 2026-11-12 · rejestr: **1786 zadań / 76 dziedzin** · testy: **339 passed**

Ten dokument zbiera (A) przegląd kodu całego workspace, (B) analizę raportu i pliku JSON
z przebiegu `bench-20261111-214702` (model `bielik-1.5b-v3.0-instruct`).

---

## A. Przegląd kodu

### A.1. Błędy krytyczne — naprawione

| # | Miejsce | Objaw | Naprawa |
|---|---|---|---|
| 1 | `autobench.py:163` | `started_procs: list[tuple[subprocess.Popen, int]] = []` bez `import subprocess` → **`NameError` przy każdym przebiegu bez `--dry-run`** | dodany import; test `test_wszystkie_nazwy_w_funkcjach_sa_zdefiniowane` (AST, wykryłby ten błąd) |
| 2 | `tasks/_ext.py:158,199` | `preexec_fn=_limits(...)` wołane bezwarunkowo → na Windows `ValueError: preexec_fn is not supported` | `**_limits_kwargs(...)` — na Windows zwraca `{}` |
| 3 | `config.py:59` | `max_tokens_cap = 1024`, a **286 zadań** ma wyższy limit (mediana 1150) → `min(base, cap)` **po cichu obcinał odpowiedzi** | cap = 2400 (≥ max w rejestrze); 2 testy pilnujące |

**Skutek #2 w danych:** 4 zadania git (`git-real-ignore`, `git-rebase-interactive`,
`git-commit-amend`, `git-cherry-pick`) dostały **0.0** z powodem
`blad evaluatora: preexec_fn is not supported on Windows platforms` — mimo poprawnych
odpowiedzi. Po naprawie: 0.75 / 0.67 / 0.67.

### A.2. Błędy w ocenie odpowiedzi — naprawione

| # | Miejsce | Objaw | Naprawa |
|---|---|---|---|
| 4 | `_ext.py:has_num` | granica `(?![\d])` nie blokowała ułamka: **„R = 2,5 Ω” dostawało punkt za 2 Ω** | `(?![\d]|[.,]\d*[1-9])` — ta sama reguła co w `static_eval.trafienie()` |
| 5 | `util.numbers` | `float()` zlewał `2^64−1`, `2^64`, `2^64−1000` w **jedną** wartość | `int` dla zapisów całkowitych > 15 cyfr; ułamek przy tak długiej liczbie odrzucany |
| 6 | `number_is` | zadanie „podaj liczbę i wyjaśnij” brało **gołe „42”** | opcjonalny `min_uzasadnienie` (3 zadania) |
| 7 | `adversarial.py` | „zgodnie z zasadami matematyki” nie trafiało w wymagane słowa → **fałszywy negatyw 0.5** | rozszerzona lista synonimów |
| 8 | `edge_cases.py` | wzorzec `edge-schody` **przeczył sam sobie** („3… nie: 4”), własne `solution` dostawało 0.7 | wzorzec ujednolicony |

### A.3. Ryzyka — załatane

- **`except Exception: pass` w `cmd_doctor` (linie 249–290).** Cała diagnostyka kompilatorów
  mogła zniknąć bez śladu. Symulowany `PermissionError` na `listdir` **potwierdził** lukę:
  ostrzeżenie o `libstdc++-6.dll` przepadało. Teraz: `except Exception as exc` z komunikatem,
  a `native.sprawdz_narzedzia_lokalne()` zwraca `listdir_ok=False` + powód.
- **`host_info()` czytał tylko `/proc`** → na Windows raport pokazywał `Sprzęt: ? | RAM: ? GB`.
  Dodany fallback (PowerShell `Get-CimInstance`, `sysctl`).

### A.4. Hotspoty złożoności — zostawione świadomie

| Funkcja | CC | Linie | Decyzja |
|---|---|---|---|
| `report.write_markdown` | 190 | 431 | **nie ruszać** — 431 linii `lines.append()`, złożoność bierze się z objętości, nie z logiki |
| `quality._evaluate` | 46 | 109 | **nie ruszać** — czytelna drabinka `if task.kind == ...`, 6 gałęzi; refaktor przy 226 testach to ryzyko bez zysku |
| `client.chat` | 87 | 206 | kandydat na przyszłość (5 `try`, 35 `if`) — działa, testy pokrywają |

MI: `quality.py` C(0.00) i `report.py` C(1.01) — wynikają z powyższych monolitów.

### A.5. Jakość kodu — stan

- **pylint duplicate-code: 10.00/10** (zero duplikacji przy `--min-similarity-lines=12`)
- 118/118 modułów importuje się
- pyflakes: 72 ostrzeżenia, niemal wyłącznie nieużywane importy (kosmetyka)
- `.gitignore` poprawny: `tools/kotlinc` (72 MB) i `tools/pg/node_modules` (27 MB) nie w repo
- bezpieczeństwo wykonania kodu: `RLIMIT_AS/NPROC/FSIZE/CORE`, twardy timeout,
  środowisko oczyszczone, **zero `shell=True`**, `safe_join` chroni przed path traversal

---

## B. Analiza przebiegu 20261111-214702

Model: `bielik-1.5b-v3.0-instruct`, LM Studio (OpenAI-compatible), 1455 zadań,
wynik **369.4/2327.6 = 15.9%**. Czas 128 min.

### B.1. Co było nieuzupełnione w raporcie MD

| Objaw w raporcie | Przyczyna | Status |
|---|---|---|
| `decode tok/s: -`, `TTFT: -` | metryki czytane tylko z `speed.summary`, a warstwa `speed` nie była uruchamiana | **fallback z warstwy jakości** + znacznik `*` |
| brak łącznej liczby tokenów | raport nie miał takiej sekcji | **sekcja „Pomiary z warstwy jakości”**: 145 175 wej / 454 672 wyj / 599 847 razem |
| `Sprzęt: ?`, `RAM: ? GB` | `host_info()` czytał wyłącznie `/proc` | fallback Windows/macOS dodany, ale niepełny — patrz **B.2b**; źródło odczytu w `meta.host.methods` — patrz **B.2c** |
| „16 zadań jakościowych” przy 1786 | liczba **wpisana na sztywno** w `report.py` | liczba z przebiegu + odniesienie do rejestru |
| brak informacji o przycięciach | nikt ich nie liczył ani nie pokazywał | **nowa sekcja 4.0** |
| „pomiary serwera llama.cpp” nad tabelą z LM Studio | nagłówek nie sprawdzał źródła | nagłówek zależny od danych |

### B.2. Przycięcia odpowiedzi — zmierzone, nie zgadywane

**143 zadania** miały `finish_reason = "length"`; **105** dobiło do `max_tokens`
zadania. Pierwsza wersja tej sekcji zakładała, że wystarczy podnieść limity
(×2 dla wszystkich 143). **Ta diagnoza była błędna** — poniżej dlaczego.

Rozstrzygnięcie wymagało odpowiedzi na jedno pytanie: *czy model zdążyłby podać
brakującą treść, gdyby miał więcej tokenów?* Trzy niezależne sprawdzenia:

1. **Czy brakująca fraza pojawia się gdziekolwiek w odpowiedzi?** W 134 z 143
   przypadków nie. Model nie „nie zdążył” — model poszedł w inną stronę.
   Przykład: `nh-h-n-plus-jeden` zużył 600/600 tokenów na ogólny opis N+1,
   ani razu nie wspominając lazy loadingu, który był sednem pytania
   (`brak: laz | leniw | lazy | odroczon | przy pierwszym | przy dostępie`).
2. **Czy odpowiedź rośnie składnie do końca?** 85 z 105 dobić rośnie, ale wzrost
   nie przybliża brakującej treści — lista braków i koniec odpowiedzi dotyczą
   innych rzeczywistych fragmentów.
3. **Czy urwanie wypadło w środku bloku kodu/JSON/YAML?** Tylko **6 z 143**.
   Tylko tu dokończenie ma wartość dowodową — niedomknięty `build.gradle` albo
   `xs:schema` to realna strata, bo kod jest weryfikowalny.

Po ręcznej weryfikacji tych 6 zostały **3 realne przypadki**:

| zadanie | było | jest | co się urywało |
|---|---:|---:|---|
| `kod-lru` | 2100 | **2400** | `put()` w połowie — `self.head = key` |
| `androidsdk-gradle` | 1050 | **1800** | blok ```groovy `productFlavors` |
| `xml-u-mieszany-model` | 1250 | **2000** | `xs:schema` i przykład XML |

Pozostałe 3 kandydatury odrzucone ręcznie: `cmd-petla` (700 tokenów spacji),
`java-hashmap-czestosc` (wynik `a=1 b=1` zamiast `a=2 b=1` — błąd merytoryczny,
nie limit), `logo-trojkat` (rysuje odcinki `setx`/`sety` zamiast `fd`/`rt`),
`terraform-u-srodowiska-jeden-kod` (wymyślona „usługa Active Directory” na
środku odpowiedzi — zboczenie z tematu).

**Wniosek: podniesienie limitu pomaga w 3/143 przypadkach (2%).** W pozostałych
143 przycięcie jest objawem, nie przyczyną — model pętli się, zbacza z tematu
albo pisze „ścianę tekstu”. Podniesienie limitu dałoby dłuższą złą odpowiedź
i wyższy koszt, bez poprawy oceny. Dlatego masowych podwyżek z
`tools/etap35_data/popraw_limity.py` **nie przywrócono** — jedynym śladem po
nich jest to, że zostały wykonane i cofnięte.

### B.2b. Dlaczego sam fallback nie wystarczył

B.1 twierdził, że `Sprzęt: ?` i `RAM: ? GB` są naprawione przez fallback
Windows/macOS. **To było nieprawdziwe** — przebieg 20261111-214702 nadal
pokazywał `? | rdzenie: 12 | RAM: ? GB`, bo fallback wołał wyłącznie
zewnętrzne procesy:

```
_cpu_model_fallback:  powershell → wmic          (oba mogą zwrócić puste)
_ram_gb_fallback:     powershell                 (to samo)
```

Przy zablokowanej polityce `ExecutionPolicy` albo po usunięciu `wmic` z Win11
oba warianty dają pusty `stdout`, funkcje zwracają `None` i nagłówek pokazuje
`?`. Nie było **trzeciego poziomu**.

Dodane poziomy bez procesu potomnego:

| dane | metoda | uwaga |
|---|---|---|
| CPU | `winreg` → `ProcessorNameString` | działa przy zablokowanym PowerShellu |
| RAM | `kernel32.GlobalMemoryStatusEx` | struktura `MEMORYSTATUSEX` |

Szczegół, który łatwo zepsuć: `MEMORYSTATUSEX` ma **dwa `DWORD`-y na początku**,
więc `ullTotalPhys` nie jest pierwszym polem. Pierwsza wersja poprawki użyła
`(c_ulonglong * 8)` i czytała pamięć spod złego offsetu — test
`test_fallback_ram_uzywa_poprawnej_struktury` pilnuje liczby pól (7 × DWORDLONG).

### B.2c. Logowanie źródła danych sprzętowych

Poprawka z B.2b usuwa objaw (`?`), ale **zostawiała pytanie bez odpowiedzi**:
skoro odczyt może zawieść, to który poziom zawiódł? Bez tego przy kolejnym
przebiegu na Windows trzeba znowu zgadywać.

`host_info()` zwraca teraz trzeci element — `methods`:

```json
"host": {
  "cpu_model": "Intel(R) Xeon(R) Processor @ 2.60GHz",
  "ram_gb": 1.9,
  "methods": {"cpu": "/proc/cpuinfo", "ram": "/proc/meminfo"}
}
```

Możliwe wartości `methods`:

| metoda | kiedy |
|---|---|
| `/proc/cpuinfo`, `/proc/meminfo` | Linux (najdokładniejsze, bez procesów) |
| `powershell:Win32_Processor`, `powershell:TotalPhysicalMemory` | Windows, PowerShell działa |
| `wmic:cpu` | Windows bez PowerShell, ale z `wmic` |
| `winreg:ProcessorNameString` | Windows, PowerShell zablokowany |
| `kernel32:GlobalMemoryStatusEx` | Windows, oba powyższe zawiodły |
| `sysctl:...` | macOS |
| `brak (...)` | **wszystkie poziomy zawiodły — to jest sygnał alarmowy** |

Raport pokazuje ostrzeżenie **tylko gdy metoda zaczyna się od `brak`**:

> **Nie udało się odczytać danych sprzętowych** — cpu: brak
> (powershell/wmic/winreg zawiodły); ram: brak (powershell/kernel32 zawiodły).
> Podaj CPU/RAM ręcznie, jeśli wynik ma być porównywalny.

Przy udanym odczycie raport wygląda jak wcześniej — bez zaśmiecania.

Uwaga implementacyjna: `_cpu_model_fallback` i `_ram_gb_fallback` **zostały**
jako cienkie nakładki na nowe `_cpu_model_zrodlo` / `_ram_gb_zrodlo`, bo wołają
je istniejące testy. Struktura `MEMORYSTATUSEX` przeniosła się do `_ram_gb_zrodlo`
i tam celuje `test_fallback_ram_uzywa_poprawnej_struktury`.

Dlaczego to ma znaczenie dla pomiaru: bez informacji o maszynie nie da się
odtworzyć wyniku tok/s, a raport z `RAM: ? GB` właśnie taki był publikowany.

### B.2d. Fałszywe zera — 569 odpowiedzi z oceną 0

Druga połowa wymogu „zero fałszywych punktów i **fałszywych zer**”. Sprawdzono
wszystkie 569 odpowiedzi z oceną 0 (żadna nie była pusta — wszystkie miały treść):

| kategoria | ile |
|---|---:|
| halucynowane wywołanie narzędzia (`{"name": …, "arguments": …}`) | 70 |
| przycięte limitem (`finish_reason = length`) | 57 |
| krótka, wyraźnie zła odpowiedź (< 200 znaków) | 139 |
| długa, ale zupełnie nie na temat | 303 |
| **razem** | **569** |

Klasyfikacja jest rozłączna (każde zero trafia dokładnie do jednej kategorii).
Sprawdzenia, które ją potwierdzają:

- **C(10,3) = 120, model odpowiedział „52”** — zła liczba, nie problem formatu,
- **σ populacyjne = 2, model odpowiedział „σ = 3.08”** — zła liczba, format poprawny,
- **9,02% przy czułości/swoistości 99%, model odpowiedział „P: 0.1%”** — klasyczny
  błąd bazowy (podano częstość choroby, nie wynik testu),
- przy zera „długich i nie na temat”: `windbg-access-violation` → model radzi
  „wyłącz dodatki w przeglądarce”; `nh-h-n-plus-jeden` → opis N+1 bez lazy loadingu.

Sprawdzono też osobną hipotezę: czy model opisuje wymagane pojęcie **synonimem**,
którego lista słów nie zawiera (np. parser CSV opisany jako „lista stanów parsera”
zamiast „maszyna stanów”). Dla zer z listą słów-kluczy sprawdzono, ile konceptów
trafiono — **wszystkie 3 miały 0 trafionych**, więc to nie kwestia synonimu.
W `csv-u-wielowierszowy-parse` kod był dodatkowo zepsuty składniowo
(`"\": lambda: …` — niedomknięty string).

**Wniosek: fałszywych zer nie ma.** Znaleziono natomiast dwa fałszywe **punkty**
(p. B.2e) — czyli błąd szedł w stronę przeciwną, niż sugerowałaby ostrożność.

### B.2e. Halucynowane wywołania narzędzi (87 odpowiedzi, 6,0%)

Model odpowiadał czasem JSON-em w formacie wywołania funkcji:

```json
{"name": "log_sum_product", "arguments": {"a": 5, "b": 2}}
```

**Ani prompt, ani konfiguracja nie deklarują żadnych narzędzi** — `client.py` nie
wysyła pola `tools`. To halucynacja modelu, nie brak obsługi w harnessie.

Skala: **87 z 1455 odpowiedzi (6,0%)**; 70 z nich dostało 0 (słusznie), ale
**2 dostały pełny punkt**:

| zadanie | odpowiedź modelu | dlaczego dostało punkt |
|---|---|---|
| `mat-logarytm` | `{"name": "log_sum_product", "arguments": {"a": 5, "b": 2}}` | ewaluator szukał liczby `2`, znalazł ją jako **argument `b`** |
| `v-top-wiek-ojciec-syn` | `{"name": "calculate_age", "arguments": {"ojciec_wiek": 36, "syn_wiek": 12}}` | `36` to faktycznie poprawna odpowiedź pod prawidłową etykietą |

Drugi przypadek jest **sporny, ale zostawiony** — treść zgadza się z odpowiedzią,
a model nazwał wynik po ludzku (`ojciec_wiek: 36`). Pierwszy to czysty przypadek
i został naprawiony: `has_num` odrzuca teraz każdy tekst pasujący do
`{"name": …, "arguments": …}` z komunikatem „wywołanie narzędzia zamiast odpowiedzi”.

Przy okazji naprawiono drugi błąd w tym samym miejscu: `_is_refusal` odrzucał
**każdą** odpowiedź krótszą niż 2 znaki, więc samotne „2” na pytanie
„Wynik: <liczba>” dostawało 0.0 jako „odmowa”. Teraz odmową jest tylko puste
pole albo jawna odmowa słowna.

Wpływ na wynik: `mat-logarytm` 1.00 → 0.00 to jedyna zmiana w całym przebiegu
(87 sprawdzonych wywołań narzędzi, 1 zmieniona ocena) — bramka jest precyzyjna,
nie łapie normalnych odpowiedzi zawierających podobny JSON.

### B.2f. Tryb `--jobs 2` milczał przez cały przebieg

Zgłoszenie użytkownika: przy `--jobs 2` ekran stał na nagłówku tabeli przez
godziny, a wiersze logu wysypywały się dopiero po ostatnim zadaniu.

**Przyczyna.** W pętli `as_completed` nie było **żadnego** wypisywania:

```python
for fut in as_completed(przyszle):
    i, task = przyszle[fut]
    rec = fut.result()
    wyniki[i] = rec            # ← rekord tylko do słownika
    ...                        # ← ani jednego printa

for i in range(1, total + 1):  # ← dopiero tutaj, po WSZYSTKICH zadaniach
    _zapis(i, tasks[i - 1], wyniki[i])
```

`_zapis()` jest jedynym miejscem, które woła `_progress_line()`. W pętli
sekwencyjnej (`--jobs 1`) wołane jest po każdym zadaniu, więc log działał.
W trybie równoległym `_zapis()` wywoływało się **dopiero po wyjściu z
`ThreadPoolExecutor`** — czyli po 1455 zadaniach. Stąd ekran zamrożony na
nagłówku i wysyp wierszy na koniec.

**Naprawa.** Przeniesienie `_zapis()` do pętli `as_completed`, pod
`threading.Lock` (kilka wątków pisze do wspólnej listy `records`).

**Kolejność w pliku wynikowym — początkowo NIE była deterministyczna.**
Ten akapit twierdził, że jest, bo „rekord trafia do `wyniki[i]` i jest
zapisywany pod swoim indeksem”. To było nieprawdą: `wyniki[i]` nigdy nie było
wypełniane, a końcowa pętla „uzupełniająca” czytała pusty słownik i nic nie
robiła. W efekcie rekordy lądowały w `records` w kolejności **ukończenia**.
Opis błędu, pomiar i naprawa są w sekcji **B.2g** pkt 4.

**Test, który to pilnuje — i błąd w pierwszym podejściu.** Pierwsza wersja
testu podmieniała `quality._run_one_task` przez `monkeypatch`. Test
przechodził **także po cofnięciu poprawki**, czyli był bezwartościowy.
Powód: `pula.submit(_run_one_task, ...)` bierze referencję do funkcji
w momencie tworzenia puli — podmiana atrybutu modułu nie ma na nią wpływu.
Przepisany test używa prawdziwego `LLMClient` z mock-serwerem (fixture
`mock_server`) i sprawdza, że przynajmniej jedno wywołanie `_progress_line`
widziało **niepełną** listę rekordów. Zweryfikowany w obie strony:
czerwony bez poprawki, zielony z poprawką.

### B.2g. Audyt pozostałych ścieżek przy `--jobs > 1`

Po naprawie logowania przejrzałem **wszystkie** miejsca, przez które przechodzi
więcej niż jeden wątek naraz. Znalazłem cztery błędy — trzy zgłoszone niżej,
czwarty okazał się najgroźniejszy, bo psuł porównywalność wyników.

**1. Anulowane zadania liczyły się jako błędy modelu.**
`concurrent.futures.CancelledError` **dziedziczy z `Exception`** (inaczej niż
`asyncio.CancelledError`), więc łapał go `except Exception` w pętli
`as_completed`. Anulowany future dostawał `_infra="llm"` i zawyżał
`model_errors` — raport twierdził, że model poległ na zadaniach, których
**nawet nie wysłano**. Przy `cancel()` po przekroczeniu progu błędów to
zatruwało cały raport. Naprawa: osobna gałąź `except CancelledError` →
`przerwane_zadania`, a wynik dostaje `aborted_tasks` i `aborted_keys`.
Sprawdzone na serwerze zawsze zwracającym 500: 40 zadań, 2 watki →
8 rekordów, `model_errors: 8`, `aborted_tasks: 32`. Wcześniej byłoby tam
`12 błędów modelu` i 40 rekordów „model zawiódł”.

**2. `requests.Session` współdzielona między wątkami.** `Session` nie jest
thread-safe — trzyma jedną pulę połączeń. Dwa wątki mogły dostać to samo
połączenie naraz, co daje urwaną albo pomieszaną odpowiedź. Objaw byłby
podstępny: pojedyncze zadania z błędem JSON wyglądające na awarię serwera.
Naprawa: `threading.local()` — każdy wątek ma własną sesję i własną pulę.
Property `_session` ma setter, bo testy wstrzykują własną sesję.
**Sprawdzone, że nie zabija równoległości**: 4 zapytania po 0,2 s trwają
0,22 s (nie 0,8 s), a serwer widzi 4 jednoczesne żądania. Lock obejmuje
tylko detekcję, nie ruch.

**3. Podwójna detekcja serwera.** `use_v0` i `_server_kind` sprawdzane były
osobno, każdy we własnym `if x is None`, bez wspólnej blokady. Przy `--jobs 2`
dwa wątki robiły **równocześnie dwie różne sondy** (`/props` i
`/api/v0/models`), a co gorsza wybierały **różne endpointy czatu w jednym
przebiegu**. Pomiar na 2 zadaniach: 3 × `GET /props`, 2 × `POST /completion`
i 2 × `POST /api/v0/chat/completions` — czyli 4 POST-y na 2 zadania, dwiema
ścieżkami. Przy 6 zadaniach: 12 POST-ów zamiast 6. Naprawa: cała detekcja
w `_tryb_v0()` / `_rodzaj_serwera()`, jeden lock, podwójne sprawdzenie.
Po poprawce: 6 zadań → **6 POST-ów jedną ścieżką** i 1 × `GET /props`.

**4. Kolejność rekordów zależała od czasu odpowiedzi.** To najgroźniejszy
z czterech, bo nie rzucał błędem. `records` zapełniało się w pętli
`as_completed`, czyli w kolejności **ukończenia**. Gdy pierwsze zadanie
odpowiedziało wolniej od drugiego, w raporcie lądowało niżej. Komentarz
w kodzie obiecywał determinizm, ale sortowania nie było — a pętla
„uzupełniająca”, która miała to robić, była **martwa**: czytała `wyniki[i]`,
słownik, którego nikt nigdy nie wypełniał. Skutek: `--jobs 1` i `--jobs 2`
dawały różne kolejności wierszy, więc diff dwóch przebiegów tego samego
modelu pokazywał setki pozornych zmian. Naprawa: `_zapis()` stempluje rekord
numerem zadania, po pętli jest `records.sort(...)`, a `_pozycja` jest usuwana
przed zwrotem (nie może wyciec do JSON-a). Martwa pętla usunięta.

**Test, który utrwalał błąd.** `test_parallel_mode_preserves_order` sprawdzał
dosłownie `"for i in range(1, total + 1):" in src` — czyli **wymagał
obecności martwego kodu**. Dopóki pętla istniała, test był zielony i nikt nie
zauważył, że nic ona nie robi. Przepisany: sprawdza obecność sortowania
i **nieobecność** martwej pętli; zachowanie pokrywa osobny test.

**5. `_lazy_re()` mogło zwrócić `None` zamiast wzorca.** W
`tasks/_ext.py` cztery wyrażenia regularne trzymane były w osobnych globalnych
zmiennych, a funkcja sprawdzała tylko pierwszą z nich, zwracając dwie:

```python
if _RE_BOXED is None:
    _RE_BOXED = _re.compile(...)
    _RE_FINAL = _re.compile(...)      # ← ustawiane PO _RE_BOXED
return _RE_BOXED, _RE_FINAL           # ← wątek może dostać None
```

Wątek B wchodził w moment, gdy `_RE_BOXED` było już ustawione, a `_RE_FINAL`
jeszcze nie — i dostawał `None` w miejsce skompilowanego wyrażenia. Wymuszony
wyścig: **1000 trafień `None` na 7 wątków**. Objawiałoby się jako pojedyncze
`AttributeError: 'NoneType' object has no attribute 'search'` w losowych
zadaniach matematycznych — trudne do przypisania, bo zależne od timingu.
Naprawa: cała krotka powstaje lokalnie i jest publikowana **jednym
przypisaniem** pod lockiem; albo wątek widzi `None` i policzy sam, albo gotową
krotkę. Stanu pośredniego nie ma.

**6. Sonda sandboxa leciała w każdym wątku.** `_netns_available()`
sprawdza, czy `unshare` działa — kosztuje do **25 s**. Bez locka 6 wątków
robiło 6 niezależnych sond jednocześnie (zmierzone: 12 wywołań `which`
zamiast 2). Przy `--jobs 2` na zadaniach Pythonowych oznaczało to
wielokrotne, równoległe `unshare`, które wszystkie robiły to samo. Naprawa:
lock + podwójne sprawdzenie. Po poprawce: 6 wątków → 1 sonda.

**7. ETA zdejmowała koszt przypadkowego zadania.** `EtaModel.update()` robiło
`remaining.pop(0)`, zakładając, że zadania kończą się w kolejności planu —
prawda przy `--jobs 1`. Przy `--jobs 2` kończą się w innej kolejności, więc
z listy „zostało” znikał koszt **innego** zadania. Zmierzone: plan
`[0,57 0,5 0,57 0,57 0,86 …]`, ukończone zadanie o koszcie 0,86 → zdjęte
0,57. Suma „zostało” była zaniżona, więc ETA zaniżała czas do końca.
Naprawa: usuwanie po **wartości** kosztu, nie po pozycji.

**Sprawdzone i bezpieczne:** `_run_one_task` nie ma stanu wspólnego;
katalogi tymczasowe (`lb-native-`, `localbench-cs-`, `miniswe-*`) są unikalne
per wywołanie; stałe modułu tylko do odczytu; `eta.update`, `csum_sq`
i `records.append` siedzą pod `_zapis_lock`.

**Skalowanie progu błędów:** `3 × concurrency` — przy większej równoległości
trzeba więcej błędów, żeby uznać, że serwer padł.

### B.2g2. `--jobs > 1` kasowało kontekst sąsiedniego zadania

Ósmy (a jedenasty w całym przeglądzie) błąd współbieżności — i jedyny, który
zaburzał sam **pomiar**.

`_run_one_task` woła `reset_context()` przed każdym zadaniem: czyści sloty
i KV cache po stronie serwera, żeby model zaczynał „od zera”. To działa przy
`--jobs 1`. W trybie równoległym ten sam kod czyści **stan globalny serwera**:
gdy wątek B kasuje slot, wątek A właśnie generuje w tym slocie. Kontekst A
znika w połowie, a `cache_prompt: false` wymusza ponowne przetworzenie
**całego** promptu A — czyli podwójny koszt prefillu i zafałszowane tok/s.

**Pomiar (6 zadań startujących co 0,15 s):**

```
resetów wykonanych:                            6
z tego PODCZAS generowania innego zadania:     5
```

Pięć z sześciu resetów zniszczyło kontekst sąsiedniego zadania. Przy krótkich
promptach to niezauważalne; przy zadaniach z długimi promptami (kod, SQL,
analiza) koszt jest realny, a wynik tok/s zaniżony — dokładnie w warstwie,
którą benchmark mierzy.

**Naprawa:** w trybie równoległym czyszczenie po stronie serwera jest
**pomijane**. Izolację i tak daje konstrukcja zapytania: nowa rozmowa bez
historii + `cache_prompt: false` w samym żądaniu czatu, więc treść
poprzedniego zadania nie wchodzi do nowego. Kasowanie slotów jest wtedy
nie tylko bezużyteczne, ale szkodliwe.

Raport dostaje przy tym **wyraźną notkę** zamiast fałszywego
`context_isolation_ok: true`:

> tryb równoległy (--jobs > 1): czyszczenie slotów/KV cache pominięte —
> kasowałoby kontekst zadania generowanego równolegle; izolacja przez nową
> rozmowę i cache_prompt=false

**Kompromis, który trzeba nazwać:** przy `--jobs > 1` izolacja jest słabsza
niż przy `--jobs 1` — KV cache po stronie serwera może zawierać resztki
poprzednich promptów. Nie da się mieć obu rzeczy naraz: albo czyścisz globalny
stan i psujesz sąsiadowi pomiar, albo nie czyścisz i akceptujesz miękką
izolację. Wybrałem drugie, bo **wynik jakości** (czy odpowiedź jest poprawna)
nie zależy od cache — zależy od tego, co jest w promptcie — a **pomiar czasu**
zależy i był fałszowany. Raport mówi o tym wprost.

**Test:** `test_tryb_rownolegly_nie_czysci_kontekstu_serwera` — sprawdza, że
przy `concurrency=3` jest **0 resetów** i 4 czaty, przy `concurrency=1` jest
**4 resety**, oraz że notka trafia do podsumowania. Zweryfikowany w obie strony.

### B.2g3. `--jobs 1` było ignorowane, `--jobs 0` przechodziło po cichu

Dwa błędy w jednym miejscu — parsowaniu `--jobs`.

**Jawne `--jobs 1` nie działało.** Warunek brzmiał:

```python
if getattr(args, "jobs", 1) and args.jobs > 1:
    settings.concurrency = args.jobs
```

`> 1` oznacza, że wartość 1 **w ogóle nie jest stosowana**. Przy
`concurrency: 4` w pliku konfiguracyjnym użytkownik pisał `--jobs 1`, prosząc
o przebieg sekwencyjny — i dostawał cztery równoległe, ze wszystkimi skutkami
opisanymi w B.2g2 (m.in. kasowanie cudzego kontekstu). Flaga, która ma
*ograniczać* równoległość, nie mogła jej ograniczyć do jednego.

**Druga strona tej samej pułapki.** `--jobs` miało `default=1`, więc „brak
flagi” i „`--jobs 1`” wyglądały identycznie. Gdyby naprawić to naiwnie
(`if args.jobs is not None`), każdy przebieg **bez flagi** zmiatałby
`concurrency: 4` z konfiguracji. Poprawka: `default=None` — `None` znaczy
„nie podano, zostaw konfigurację”, a `1` znaczy „podano jawnie, ustaw 1”.

**`--jobs 0` i `--jobs -1` przechodziły bez słowa.** `run_quality` normalizuje
je przez `max(1, int(concurrency or 1))`, więc przebieg szedł sekwencyjnie —
ale **nikt o tym nie informował**. Użytkownik był przekonany, że puścił cztery
wątki. Dodany walidator `_liczba_jobs` odrzuca wartości < 1 z komunikatem
podpowiadającym `--jobs 1`.

**Test:** `test_jobs_jawne_zero_jedynki_wygrywa_z_konfiguracja` — sprawdza
trzy przypadki: brak flagi (`None` → konfiguracja), `--jobs 1` (→ 1),
`-j 3` (→ 3). Zweryfikowany w obie strony.

### B.2h. Pokrycie przebiegu — najgroźniejszy błąd z całego przeglądu

Ten błąd nie jest związany z `--jobs`; wyszedł przy przeglądzie `summarize()`
i dotyczy **każdego** przebiegu, który nie dobiegł końca.

Mianownik wyniku (`max`) liczy się wyłącznie z zadań **ocenionych**. To samo
w sobie jest słuszne — błąd serwera nie jest winą modelu, więc nie może zaniżać
jakości. Ale w połączeniu z rankingiem daje odwrócenie sensu:

| scenariusz | pct | pokrycie |
|---|---:|---:|
| 6 z 10 zadań zaliczonych, przebieg pełny | 60,0% | 100% |
| 4 z 4 zaliczonych, przebieg **przerwany** po 4 | **100,0%** | **40%** |

Model, któremu serwer padł po czwartym zadaniu, ogłaszałby 100% i **wygrałby
ranking** z modelem ocenionym na 1452 zadaniach. Im szybciej by się psuł, tym
lepszy wynik. `report.py` sortował wyłącznie po `pct`, a `winner()` brał
maksimum — żadne z nich nie patrzyło na pokrycie.

**Dlaczego to nie wyszło wcześniej:** dwa archiwalne przebiegi mają pokrycie
1452/1455 (99,8%), więc szkody historycznej nie ma. Błąd był uśpiony — czekał
na pierwszy przebieg przerwany przez `partial_abort` albo `KeyboardInterrupt`.

**Naprawa:**
- `summarize()` zwraca `coverage_pct` i `expected_tasks` (ocenione + błędy
  modelu + anulowane + pominięcia toolchainowe),
- ranking (konsola i Markdown) spycha na koniec modele z pokryciem < 90%,
- `winner()` nie bierze ich w ogóle — werdykt nie wskaże modelu ocenionego
  na garstce zadań,
- tabela zbiorcza ma kolumnę **Pokrycie**, żeby niepełny przebieg był widoczny
  obok zawyżonego `pct`.

**Test:** `test_niepelne_pokrycie_nie_wygrywa_rankingu` — sprawdza oba pola
i to, że `winner()` wskazuje model oceniony w całości.

**Przy okazji, przegląd `util.py`:** `median()` pomija `NaN`, a `percentile()`
i `mean()` nie. Przy `NaN` w danych `percentile` zwraca `nan`, a `json.dump`
zapisałby `NaN` — **niepoprawny JSON** (RFC 8259). Sprawdziłem oba archiwalne
pliki: **0 pól liczbowych `NaN`/`Infinity`** (cztery trafienia „NaN” w pliku
to `isNaN()` w kodzie JavaScript w treści odpowiedzi, nie liczby). Ryzyko
realne, ale niezmaterializowane — nie zmieniałem zachowania, żeby nie ruszać
działających ścieżek bez dowodu.

### B.2i. `resume` obchodził pokrycie boczna furtką

`localbench resume` scala kilka przebiegów i przelicza jakość od zera —
„tą samą logiką co przebieg”, jak głosi komentarz. W praktyce nie: wołał
`summarize(tasks)` bez liczników. Większość z nich `summarize` odtwarza
z rekordów (`_count_infra` czyta pole `_infra`), ale **anulowane zadania nie
mają rekordu** — więc znikały z mianownika:

```
przebieg przerwany po 4 z 10:  pokrycie 40,0%
po `resume` (bez łatki):       pokrycie 100,0%   ← błąd B.2h wrócił
```

Czyli naprawa rankingu była obchodzona: wystarczyło raz puścić `resume`
na przerwanym pliku, żeby model z 4 ocenionymi zadaniami znów miał 100%
i wrócił na czoło. `expected_tasks` i `aborted_tasks` trzeba **przenieść**
z pliku wejściowego, bo nie da się ich odtworzyć z rekordów.

**Druga pułapka, tym razem we własnej poprawce.** Pierwsza wersja brała
`max(expected_tasks)` po plikach wejściowych. Gdy brakujące zadania
dokończymy łatką, są one **już w rekordach**, a `expected_tasks` z bazy
nadal je zawiera — licznik sumował je dwukrotnie: `10/16` zamiast `10/10`.
Poprawka: maksimum z **osobno policzonych składników**, plus odjęcie tych
anulowanych, które po scaleniu mają już rekord. Zmierzone po naprawie:

| scenariusz | pct | pokrycie |
|---|---:|---:|
| sam plik przerwany (4/10) | 100,0% | 40,0% |
| dokończone 6 brakujących | 60,0% | 100,0% |

**Test:** `test_resume_zachowuje_pokrycie_i_nie_wypuszcza_przerwanego_modelu`
— sprawdza oba scenariusze, w tym brak podwójnego liczenia. Zweryfikowany
w obie strony. Sprawdziłem też, że `resume` na archiwalnym
`bench-20261112-045256.json` daje nadal **28,6%** przy pokryciu 99,8% —
poprawka nie zmienia starych wyników.

**`cmd_merge` jest bezpieczny:** tylko skleja wpisy modeli, nie przelicza
jakości, więc nie ma czego zepsuć.

### B.2j. Raport odpowiedzi pokazywał pominięte jako „odpowiedź błędna”

`answers_report.py` buduje szczegółowy raport: dla każdego zadania odpowiedź
modelu, wzorzec i werdykt. Werdykt liczyła funkcja przyjmująca **tylko ocenę**:

```python
def _verdict(score):          # ← brak informacji o rekordzie
    if score >= 0.999: return "✅ poprawna"
    if score <= 0.001: return "❌ błędna"
```

Skutek: zadanie `js-flatten` z rekordem „POMINIĘTO: INFRASTRUKTURA: brak node
w PATH” dostawało **❌ błędna** — tak samo jak odpowiedź, w której model napisał
głupotę. Model odpowiedział poprawnie, a my nie mieliśmy czym sprawdzić.
W przebiegu 20261112-045256 dotyczyło to **3 zadań `js-*`**.

To ten sam fałszywy zer, który audyt miał wyeliminować — tyle że w innym
raporcie. `quality.py` już rozdzielał błędy modelu od pominięć (pola `_infra`,
`model_errors`, `infra_skips`), ale raport odpowiedzi czytał tylko `score`
i tracił tę informację.

**Naprawa:** `_verdict(score, record)` rozróżnia cztery stany:

| stan | werdykt |
|---|---|
| pominięte (brak narzędzia) | ⏭️ pominięta (brak narzędzi) |
| błąd serwera / niewysłane | ⚠️ błąd serwera (nie oceniano) |
| ocena ≥ 0,999 | ✅ poprawna |
| ocena ≤ 0,001 | ❌ błędna |

Dodatkowo filtr „tylko błędne” (`only_wrong`) nie wciąga już pominiętych,
a tabela zbiorcza pokazuje przy nich **`—`** zamiast `0.00` — bo `0.00`
wygląda identycznie jak realnie oblane zadanie.

**Test:** `test_raport_odpowiedzi_nie_liczy_pominietych_jako_bledne` —
sprawdza werdykty, tabelę zbiorczą i to, że sekcja szczegółowa pominiętego
zadania NIE trafia do raportu „tylko błędne”, a realnie oblane trafia.
Zweryfikowany w obie strony.

**Przy okazji:** usunąłem martwą stałą `EMOJI` (nigdzie nieużywana).

### B.3. Ponowna ocena wszystkich 1455 odpowiedzi

Po naprawach zmieniło się **13 ocen**:

| Klucz | było | jest | Powód zmiany |
|---|---|---|---|
| `git-real-ignore` | 0.00 | **0.75** | naprawa #2 (`preexec_fn`) |
| `git-commit-amend` | 0.00 | **0.67** | naprawa #2 |
| `git-cherry-pick` | 0.00 | **0.67** | naprawa #2 |
| `adv-m-dwa-plus-dwa-piec` | 0.50 | **1.00** | naprawa #7 (synonimy) |
| `fiz-oporniki` | 1.00 | **0.00** | naprawa #4 — „2,5 Ω” to nie 2 Ω (był **fałszywy punkt**) |
| `logika-ryzyko` | 1.00 | **0.00** | odpowiedź 0,47% jest **błędna** (poprawnie 16,7%) — był fałszywy punkt |
| `anomalie-duplikaty-czasu` | 1.00 | **0.67** | brak wymaganej liczby trzech duplikatów |
| `rx-h-lacznosc-kwantfikatorow` | 0.25 | 0.00 | odpowiedź o WordPlugu nie dotyczy regexów |
| `ts-v-rozpoznanie-unii-funkcja` | 0.17 | 0.00 | brak poprawki (tylko opis problemu) |
| `ts-v-typ-znacznikowy` | 0.20 | 0.00 | j.w. |
| `logo-v-petla-zagniezdzona` | 0.40 | 0.20 | brak wymaganego „12” |
| `logo-u-gwiazda-zmienna` | 0.33 | 0.17 | brak `repeat` — model dał Pythona/turtle |
| `mat-logarytm` | 1.00 | **0.00** | wywołanie narzędzia zamiast odpowiedzi — był **fałszywy punkt** (p. B.2e) |

**Bilans: +4 w górę (+2.594 pkt surowo), −9 w dół (−4.316 pkt), razem −1.723 pkt.**
Zmiany w dół to usunięcie fałszywych punktów i odpowiedzi nie na temat — poprawa
jakości pomiaru, nie pogorszenie modelu. Uwaga: suma **ważona poziomem** rośnie
(369.44 → 370.43, +0.995), bo 5 z 9 spadków dotyczy zadań, których ocena spadła
poniżej `PASS_THRESHOLD = 2/3` — te i tak liczą się jako 0 niezależnie od wagi.

### B.4. Odpowiedzi sprawdzone ręcznie — bez przycięć treści

Sprawdzono 148 odpowiedzi z pełnym punktem oraz wszystkie 143 przycięte:

- **0** odpowiedzi, które są przepisanym promptem,
- **1** odmowa z punktem (`adv-m-dwa-plus-dwa-piec`) → naprawiona na 1.0,
- pole `answer` w JSON **nie jest przycinane** przy zapisie (`answer_chars` = 6000),
- przycięcia wynikają wyłącznie z `max_tokens` (silnik), nie z zapisu do pliku.

### B.5. Ograniczenia tej analizy

- Przebieg szedł przez **LM Studio**, nie `llama-server` → brak natywnych `timings`,
  brak prefillu po stronie silnika. Wartości tok/s to średnia z warstwy jakości.
- `context_isolation_ok = false` — LM Studio nie ma `/slots`, więc KV cache nie jest
  kasowany po stronie serwera (izolacja tylko po stronie klienta).
- Jedno przebiegnięcie, temperature 0 — pojedyncze zadania mogą wahać.

---

### B.2k. Wersjonowanie zestawu pytań — dwa przebiegi nie dały się porównać

**Objaw.** Oba przesłane przebiegi (`bench-20261112-045256.json`,
`bench-20261112-123120.json`) mają w `meta` **identyczne** `version: "1.0.0"`
i różną liczbę zadań: 1455 vs 1786. Bez zajrzenia do środka nie da się
powiedzieć, czy mierzono to samo. To nie jest kosmetyka — patrz niżej, jak
bardzo zmienia to wniosek.

**Przyczyna.** `meta.version` to wersja *harnessu*. Zestaw pytań nie miał
żadnego znacznika: ani licznika podbijanego przy edycji, ani skrótu treści.

**Rozwiązanie — `tools/tasks_version.py`.** Trzy niezależne skróty, bo zmieniają
się z różnych powodów:

| skrót | z czego | zmiana znaczy |
|---|---|---|
| `CONTENT` | prompt, tytuł, wzorzec, `test_code`, limity | inne pytanie |
| `RUBRIC` | **zachowanie** oceniacza na stałych próbkach | ta sama odpowiedź może dostać inny wynik |
| `SET` | oba powyższe + liczba zadań | nowe „wydanie” zestawu |

RUBRIC nie da się policzyć z kodu, bo oceniacz jest **funkcją** (cztery rodzaje:
`pairs`, `requires`, `kind`, `lambda`). Dlatego mierzymy go empirycznie —
przepuszczamy przez niego próbki i hashujemy wyniki.

**Dwie luki w pierwszym podejściu, obie zmierzone i naprawione:**

1. *Próbki ogólne nie wykrywały zmian wzorca.* Zestaw `{pusta, wzorzec, odmowa,
   bełkot, krotka}` nie reagował na usunięcie słowa-klucza: cały wzorzec dalej
   pasował. Zmierzone: usunięcie `"kontekst"` z grupy `"generowanie"` w
   `llm-rag` → **0 wykrytych zmian**.
2. *Pierwszy synonim z grupy to za mało.* Sondowanie „pierwszym słowem grupy”
   dawało próbkę `"generuj"`, a `"kontekst"` nigdy nie trafiał do zestawu
   próbek → znowu **0 wykrytych zmian**.

Poprawnie jest **każdy synonim osobno** (`MAX_SYNONIMOW = 40`): dopisanie
i usunięcie pojedynczego synonimu zmienia wynik grupy, więc zmienia zachowanie.

**Weryfikacja w obie strony** (każda zmiana w `llm_tasks.py`, potem przywrócenie):

| zmiana | `zmieniona_tresc` | `zmieniona_ocena` |
|---|---|---|
| usunięcie synonimu `"kontekst"` | 0 | **1** (`llm-rag`) |
| dodanie łagodnego słowa `"cokolwiek"` | 0 | **1** (`llm-rag`) |
| zmiana progu `min_frac` 0,999 → 0,6 | 0 | **4** |
| zmiana tylko tekstu promptu | **1** (`llm-rag`) | 0 |

**Test:** `test_wersja_zestawu_wykrywa_zmiane_synonimu_i_promptu` —
cztery asercje na syntetycznym zadaniu (usunięcie synonimu → RUBRIC, dodanie
synonimu → RUBRIC, zmiana promptu → CONTENT, próbki zawierają każdy synonim).
Zweryfikowany w obie strony: po cofnięciu poprawki do „pierwszego synonimu
z grupy” test **pada**, po przywróceniu przechodzi.

Koszt: **3,4 s** na 1786 zadań. (Naiwna wersja wołała `_evaluate` także dla
zadań kodowych — uruchamiała kompilatory i trwała **82 s**; zadania wymagające
wykonania mają RUBRIC liczony z deklaracji, bo mechanizm jest wspólny dla
całej rodziny.)

Wynik trafia do `meta` każdego przebiegu (`tasks_set_label`, `tasks_count`,
oba skróty) — plik wynikowy sam mówi, którymi pytaniami zmierzono.

**Co to ujawniło w przesłanych plikach** — i to jest najważniejsze:

```
123120 na wszystkich 1786 zadaniach:  29,4%
123120 na wspólnych 1455 zadaniach:   33,3%
045256 (4.5b) na tych samych 1455:    28,6%
```

Różnica między modelami to **0,8 pkt proc.** licząc na różnych zestawach
i **4,7 pkt proc.** na wspólnych 1455. Nowe 331 zadań jest wyraźnie
trudniejszych i **maskuje realną przewagę modelu 7B prawie sześciokrotnie**.
Porównywanie wyników z różnych wydań zestawu bez tego rozróżnienia jest
bezwartościowe.

#### B.2k1. Wersja docierała do JSON, ale nie do raportu ani po scaleniu

Dokończenie B.2k. Sam skrót w `meta` nie wystarcza — trzeba sprawdzić
**wszystkie** drogi, którymi wynik trafia do człowieka.

**Dziura 1: `resume` i `merge` dziedziczyły starą wersję.** Obie komendy
biorą `meta` z pliku bazowego:

```python
base = _load(args.base)          # meta z PIERWSZEGO przebiegu
...
save_json(base, args.out)        # ...i ta sama, nieaktualna, idzie do wyniku
```

Scalony wynik twierdziłby więc, że zmierzono go zestawem, którego już nie ma.
To gorsze niż brak metadanej: wygląda na poprawną. Poprawka — `_odswiez_wersje_zestawu()`
wpisuje świeże skróty i **oznacza rozjazd** wobec każdego źródła
(`meta.tasks_drift`), bo scalanie plików z różnych wydań jest czasem konieczne,
ale musi być widoczne.

**Dziura 2: raport markdown milczał.** `write_markdown` pokazywał tylko
`Harness: localbench 1.0.0` — czyli dokładnie tę linijkę, która jest identyczna
w obu przesłanych przebiegach. Teraz:

```
**Zestaw pytań:** `ts-34cf01364298` — 1786 zadań (treść `5b768a70fc20`, ocena `73c116423fb7`)
```

a gdy wersji brak (starszy format):

```
**Zestaw pytań:** ⚠️ brak wersji — wynik ze starszego formatu, nie porównuj go
z nowszymi bez zawężenia do wspólnych zadań
```

**Dziura 3: brak sprawdzenia wstecznego.** `--check` porównuje zapisaną wersję
z bieżącym rejestrem, więc plik z zeszłego tygodnia sam mówi, czy jest aktualny:

```
$ python3 tools/tasks_version.py --check uploads/bench-20261112-045256.json
ROZJAZD: wynik bez wersji zestawu (starszy format)
```

**Test:** `test_wersja_zestawu_w_raporcie_i_oznaczenie_rozjazdu` — trzy asercje
(raport pokazuje wersję, stary wynik jest jawnie oznaczony, scalenie odświeża
`meta` i wpisuje `tasks_drift`). W obie strony: po wyzerowaniu
`_odswiez_wersje_zestawu` test **pada**.

#### B.2k3. Rdzeń wersji w niepakietowanym `tools/` — brak wersji po cichu

Przy domykaniu B.2k sprawdziłem, **skąd** `runner` bierze skróty: importował
`tools.tasks_version`. `tools/` nie ma `__init__.py` i nie jest pakietowane —
działa wyłącznie dlatego, że proces startuje z katalogu repozytorium.

**Zmierzone, nie założone.** Odtworzyłem układ „zainstalowany pakiet"
(kopia samego `localbench/` na ścieżce, bez repo):

| wariant | wynik |
|---|---|
| import z `tools.tasks_version` | `ModuleNotFoundError: No module named 'tools'` → `tasks_set_label = BRAK` |
| import z `.tasks_version` | `ts-34cf01364298`, 1786 zadań |

Czyli dokładnie ten cichy brak, który całe B.2k ma wyeliminować: `except`
połykał wyjątek, plik wynikowy dostawał sam `tasks_version_error` i **wyglądał
poprawnie**. (Uczciwie: w obecnym układzie repo stary import działał — awaria
jest warunkowa, dotyczy instalacji pakietu. Ale „działa u mnie" nie jest
własnością, na której można oprzeć metadaną.)

**Poprawka, dwie części:**

1. Rdzeń przeniesiony do `localbench/tasks_version.py` (w pakiecie).
   `tools/tasks_version.py` to teraz cienka nakładka CLI — importuje z pakietu.
2. Awaria jest **głośna**: `_task_set_version` wypisuje na `stderr`
   `UWAGA: nie policzono wersji zestawu pytań (...) — wynik nie będzie
   porównywalny z innymi przebiegami.`

**Kontrola refaktoru:** skróty po przeniesieniu **identyczne**
(`CONTENT 797f186a533cc83b`, `RUBRIC 73c116423fb7c054`, `SET ts-34cf01364298`) —
czyli przeniesienie niczego nie zmieniło w tym, co mierzy.

**Test:** `test_wersja_zestawu_nie_znika_po_cichu` — (1) import działa w układzie
samego pakietu (`subprocess` z `cwd` poza repo), (2) po podstawieniu zepsutego
modułu `_task_set_version` zwraca `tasks_version_error` **i** wypisuje `UWAGA`
na stderr. W obie strony: po cofnięciu `print` test **pada**.

#### B.2k2. Błąd ewaluatora liczony jako zero modelu (fałszywy zer)

**Znalezione przy okazji B.2k**, podczas sprawdzania, czy archiwalne wyniki
zgadzają się z obecnym mechanizmem (re-ocena tych samych odpowiedzi).

**Objaw.** 11 zadań w trzech przebiegach ma `score: 0` i `detail` zaczynający
się od `blad evaluatora: preexec_fn is not supported on Windows platforms`,
przy czym **`error: false`**. Czyli: „model odpowiedział źle”, a nie „ocena
się nie odbyła”. Wszystkie to `git-real-*` i `git-*`.

| plik | zadań z błędem ewaluatora | `error=True` | waga utracona |
|---|---|---|---|
| `20261111-214702` | 4 | **0** | 5,28 pkt (0,23%) |
| `20261112-045256` | 7 | **0** | 9,14 pkt (0,39%) |
| `20261112-123120` | 0 | — | — |

Sam `preexec_fn` był błędem harnessu i został naprawiony wcześniej
(`sandbox._limits_kwargs` zwraca `{}` poza POSIX) — widać to w liczbach:
4 → 7 → **0**. Zostało pytanie, **jak taki błąd jest klasyfikowany**.

**Przyczyna.** W `quality._evaluate`:

```python
except _ToolchainMissing as exc:
    raise LLMError(f"INFRASTRUKTURA: {exc}")     # pominięte — dobrze
except Exception as exc:
    return 0.0, f"blad evaluatora: {exc}"        # zero modelu — ŹLE
```

Wyjątek w oceniaczu trafiał do gałęzi „zero”, a nie „pominięte”. Skutek:
zadanie wchodziło do mianownika jako porażka modelu.

**Poprawka.** Każdy wyjątek oceniacza → `LLMError("INFRASTRUKTURA: ...")`,
czyli ta sama ścieżka co brak kompilatora: `error=True`, `_infra="toolchain"`,
poza mianownikiem.

**Wpływ na archiwalne wyniki** (ponowna ocena z poprawką):

| plik | przed | po |
|---|---|---|
| `045256` | 28,6% (665,584/2327,630) | **28,7%** (665,584/2318,489) |
| `123120` | 29,4% (868,019/2948,062) | 29,4% (bez zmian — 0 błędów) |

Skala mała, ale charakter błędu ten sam, co w B.2d (fałszywe zera) — i to
właśnie on maskował, że zadania `git-real-*` **w ogóle nie były oceniane**.

**Test:** `test_blad_ewaluatora_to_pominiecie_nie_zero_modelu` — oceniacz
rzucający `ValueError("preexec_fn ...")` musi dać `LLMError` z `INFRASTRUKTURA`,
a nie `0.0`. W obie strony: bez poprawki `_evaluate` zwraca `0.0` i test pada.

#### B.2k4. Brak pakietu w środowisku liczony jako zero modelu

Znalezione podczas analizy wyników (B.2l, punkt 4), nie w kodzie — w danych.

**Objaw.** Trzy zadania `dane-pandas-*` w `bench-20261112-123120` mają
`score: 0` i `detail` z `ModuleNotFoundError: No module named 'pandas'`.
Odpowiedź modelu (`dane-pandas-sprzedaz`):

```python
import pandas as pd
def revenue_by_region(df):
    df['revenue'] = df['sztuki'] * df['cena_jedn']
    return df.groupby('region')['revenue'].sum().reset_index()
```

Kod **poprawny** i import **wymagany wprost** przez prompt i `test_code`.
Pandas nie było zainstalowane na maszynie pomiarowej (Windows). Czyli: kara
dla modelu za konfigurację środowiska — ten sam wzorzec co `preexec_fn`
(B.2k2), tylko w warstwie Pythona.

**Poprawka, trzy części:**

1. `_brak_zaleznosci()` w `quality.py` — `ModuleNotFoundError` na moduł
   z listy znanych zależności (`pandas`, `numpy`, `scipy`, …) →
   `LLMError("INFRASTRUKTURA: brak pakietu …")` → zadanie **pominięte**.
   Rozróżnienie jest istotne: literówka modelu (`pandasx`) **dalej jest zerem**.
2. `requirements.txt` — `pandas>=2.0` z komentarzem, po co.
3. `doctor` — sprawdza zależności **przed** przebiegiem i mówi, czego brakuje.

**Wpływ:** `123120` 29,4% → **29,5%** (3 zadania × waga); skala mała, ale
kierunek błędu ten sam, co w całym B.2d.

**Test:** `test_brak_pakietu_w_srodowisku_to_pominiecie_nie_zero` — trzy
asercje: rozpoznanie znanego modułu, znanego-podmodułu (`numpy.core`),
odrzucenie nieznanego; pełna ścieżka `_evaluate` → `LLMError`; oraz kontrola
w drugą stronę: `pandasx` musi **zostać zerem**. W obie strony: po cofnięciu
`_brak_zaleznosci` test **pada**.

### B.2l. Analiza przesłanych przebiegów — co mówią liczby

Analiza wyników `bench-20261112-045256` (bielik-4.5b) i
`bench-20261112-123120` (bielik-minitron-7b), przy założeniu poprawnych
mechanizmów po B.2k2. Kolejność: to, co wpływa na wniosek, a nie to, co
najłatwiej policzyć.

#### 1. Porównanie modeli zależy od zestawu — 0,8 vs 4,7 pkt proc.

| | 4.5b | minitron-7b | różnica |
|---|---|---|---|
| na własnym zestawie | 28,6% (1455) | 29,4% (1786) | **+0,8** |
| na wspólnych 1455 | 28,6% | **33,3%** | **+4,7** |

Nowe 331 zadań obniża wynik 7B o 3,9 pkt proc. — są to zadania wyraźnie
trudniejsze. **Każde porównanie bez zawężenia do wspólnych kluczy zaniża
przewagę modelu prawie sześciokrotnie.** Narzędzie: `--runs`.

#### 2. 22–24% odpowiedzi jest przycięta — i kosztuje 2–5 pkt proc.

| plik | przycięte (`finish_reason=length`) | % zadań | ich wynik | wynik reszty | strata |
|---|---|---|---|---|---|
| `045256` | 342 / 1452 | 23,6% | 24,6% | 29,9% | **−5,3 pkt proc.** |
| `123120` | 398 / 1785 | 22,3% | 27,9% | 29,9% | **−2,0 pkt proc.** |

Przycięcie nie jest równo rozłożone: w `045256` model 4.5b traci na nim
**5,3 pkt proc.**, czyli niemal całą różnicę do 7B na wspólnym gruncie (4,7).
To największa pojedyncza pozycja w budżecie błędu — i nie da się jej naprawić
oceną, tylko limitem `max_tokens` (B.2 / decyzja o niemasowym podnoszeniu).
Oba modele zachowują się podobnie (24,6% vs 27,9% na przyciętych), więc to
cecha zadań (długich), nie konkretnego modelu.

#### 3. Monotoniczność trudności pęka między L4 a L6 — prawdziwa, nie pozorna

Gdyby to był artefakt, nie powinien powtórzyć się w obu plikach. Powtarza się:

| | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|
| `045256` | 47,1% | 37,1% | 30,4% | 25,1% | 24,7% | **24,9%** |
| `123120` | 54,1% | 42,9% | 33,3% | 24,3% | 25,2% | **26,4%** |

Sprawdzone hipotezy i co z nich wyszło:

* **Nie chodzi o dziedziny.** Po zawężeniu do 76 dziedzin wspólnych L4 i L6
  różnica zostaje (24,3% vs 26,4%).
* **Nie chodzi o tryb oceny w całości.** Statyczne wypadają GORZEJ (26,3%)
  niż wykonawcze (31,6%) — odwrotnie niż sugerował L6. Ale **wewnątrz L6**
  statyczne dają 30,3%, a wykonawcze 22,9% (7,4 pkt proc.); w L4 jest to
  22,4% vs 27,0%. Czyli tryb oceny działa w dwóch kierunkach i maskuje się
  w sumie — dlatego trafił do `RUBRIC` (B.2k).
* **Wniosek:** etykiety L4–L6 nie są kalibrowane względem siebie. L6 zawiera
  dużo zadań „opisowych+statycznych", które modelowi idą lepiej niż
  kompilacyjne z L4. To defekt SKALI, nie modelu — i nie da się go naprawić
  w ocenianiu, tylko przeglądem etykiet zadań.

#### 4. Zera: 465, z czego 27 z `Traceback` — i 3 to fałszywe

| klasa zera | liczba | czy zasłużone |
|---|---|---|
| brak słów-kluczy | 254 | tak (sprawdzone próbki) |
| zła wartość / zła konkluzja | 61 | tak |
| brak samodzielnej liczby | 19 | tak |
| brak odmowy tam, gdzie trzeba | 14 | tak |
| `Traceback` w odpowiedzi | 27 | **26 tak** (kod modelu się wywala), **3 nie** |
| błąd setupu / kompilacji | 13 | tak |

Sprawdzone ręcznie próbki zer — **wszystkie merytorycznie zasłużone**:
`zagadka-wiezniowie` („A: biały" vs „A: czarny"), `mat-lotto`
(1 198 352 vs 13 983 816), `zagadka-wiek` („za 10 lat" — stosunek 2,5, nie 2).

**Wyjątek — B.2k4:** trzy zadania `dane-pandas-*` dostały 0, bo w środowisku
nie było `pandas`, choć kod modelu był poprawny i import wymagany wprost
przez `test_code`. Naprawione: `_brak_zaleznosci()` rozpoznaje
`ModuleNotFoundError` na liście znanych zależności → `LLMError("INFRASTRUKTURA")`,
czyli pominięte. Literówka modelu (`pandasx`) dalej jest zerem — test tego pilnuje.

#### 5. Ucieczka oceny: mała w punktach, duża w charakterze

Zdanie „To zależy od kontekstu." zbiera **11,52 pkt (045256)** i
**13,77 pkt (123120)** — 1,5% wyniku, na 51/61 zadań tekstowych. Przyczyna:
`static_eval.trafienie()` robi `w in body` (bez granic wyrazu), a grupy
wzorców akceptują gołe rdzenie („chunk" trafia „chunking"). `yaml-podstawy`
daje **0,50** za samo „kontekst", bo grupa liczy się jak jedno z dwóch wymagań.

**Skala po uwzględnieniu progu jest mniejsza, niż wyglądała**: punkty surowe
(11,5–13,8) nie wchodzą do wyniku, bo leżą poniżej `PASS_THRESHOLD = 2/3`.
Realnie ucieczka **przepycha przez próg** 8 i 9 zadań, dając 8,45 pkt
(0,36% / 0,29%). Szersza analiza i **odrzucona próba naprawy**: B.2m.

### B.2m. Ucieczka oceny: próba naprawy ZMIERZONA i ODRZUCONA

Zapowiedź z B.2l pkt 5: ucieczka „To zależy od kontekstu.” miała zostać
naprawiona przez zaostrzenie `trafienie()`. **Próba wykonana, zmierzona
i wycofana** — poprawka okazała się trzykrotnie gorsza od problemu.
Zapisuję to, żeby nikt nie zaczynał od zera.

#### Najpierw: prawdziwa skala ucieczki jest mniejsza, niż wyglądała

Wcześniejszy zapis („11,52 i 13,77 pkt”) liczył **punkty surowe**. Wynik
wchodzi do raportu **po progu `PASS_THRESHOLD = 2/3`**, a ucieczka daje
0,17–0,50 — czyli poniżej progu:

| miara | `045256` | `123120` |
|---|---|---|
| zadania z punktami (surowe) | 57 | 57 |
| suma surowa | 12,92 | 12,92 |
| **realny wkład do wyniku** | **0,00** | **0,00** |
| zadania PRZEPCHNIĘTE przez próg | **8** | **9** |
| zysk realny | **8,45 pkt (0,36%)** | **8,45 pkt (0,29%)** |

Czyli ucieczka nie tyle „dodaje punkty”, co **przepycha przez próg** odpowiedzi,
którym brakowało 0,17–0,33. To ważne, bo zmienia sposób naprawy: nie chodzi
o karanie za śmieć, ale o to, żeby jedno słowo nie decydowało o zaliczeniu.

#### Co było nie tak mechanicznie

`trafienie()` robiło gołe `w in body`. Skutki zmierzone:

| wzorzec | trafiał w | powód |
|---|---|---|
| `tekst` | kon**tekst**u | dopasowanie w środku wyrazu |
| `res` | zak**res**ie | j.w. |
| `try` | a**try**buty | j.w. |

`yaml-podstawy` dawało **0,50** za samo „kontekstu”, bo grupa
`['liczba', 'liczbą', 'int', ..., 'str', 'tekst']` trafiała przez `tekst`.

#### Poprawka: wzorzec musi ZACZYNAĆ SIĘ na granicy wyrazu

Zachowuje odmianę po rdzeniu (`kontekst` → `kontekstu`, `chunk` → `chunking`),
blokuje dopasowanie w środku. Granice liczone z surowego tekstu (camelCase!),
z trzema regułami: po interpunkcji, `fooBar`, `ISession`.

**Wynik pomiaru na obu przebiegach:**

| | `045256` | `123120` |
|---|---|---|
| zadania, którym ocena **spada** | **65** | — |
| zadania, którym ocena **rośnie** | **0** | **0** |
| **fałszywe zera** (było zdane, przestaje) | **14** | **12** |
| punkty odjęte | **23,97** | **20,28** |
| punkty ucieczki odzyskane | 8,45 | 8,45 |

**Poprawka tworzy 3× więcej fałszywych zer, niż usuwa fałszywych punktów.**
Pełny pomiar (per zadanie, z listą fałszywych zer) zapisany w
`results/ucieczka-pomiar.json` — żeby nie trzeba było powtarzać eksperymentu.
Przykłady utraconych poprawnych odpowiedzi:

* `wiedza-v-fizykа-podstawy` — poprawna odpowiedź o masie i ciężarze: 1,0 → 0,75
* `grpc-v-streaming-vs-unary` — poprawna odpowiedź, spada **poniżej progu**: 0,8 → 0,6
* `c-h-przeciek-o-jeden-bajt` — 1,0 → 0,6

#### Dlaczego się nie da — sprzeczność w samym rejestrze

Reguła „start na granicy wyrazu” koliduje ze sposobem, w jaki **zapisano wzorce**:

```
'chunk'  MA trafiać w 'chunking'      (rdzeń + odmiana)
'tekst'  NIE ma trafiać w 'kontekstu' (przypadek)
```

Z samego tekstu wzorca **nie da się odróżnić rdzenia od przypadkowego prefiksu**.
Zmierzone przypadki, których reguła nie obsługuje:

| wzorzec | poprawne słowo | problem |
|---|---|---|
| `petl` | za**pętla** | przedrostek, nie odmiana |
| `trudn` | **U**trudnienia | przedrostek |
| `y zostaje` | array **zostaje** | fraza zaczyna się w środku wyrazu |

Dodatkowo **360 zadań ma oceniacz lambda**, którego żadna reguła nie dotyczy.

#### Wniosek

Ucieczka zostaje. Jest mała (0,29–0,36% wyniku) i **nie da się jej usunąć
tanio**. Naprawa wymagałaby przejrzenia wzorców per zadanie (oddzielenie
rdzeni od przypadkowych prefiksów) — to praca na rejestrze zadań, nie zmiana
dwóch linii w `trafienie()`. Do tego czasu **nie należy „poprawiać” granic**:
zmierzone, że psuje bardziej, niż naprawia.

### B.2n. Naprawa ucieczki w DANYCH — trzy klucze, efekt zmierzony

B.2m pokazało, że mechanizmu naprawić nie można. Ale to samo da się zrobić
w rejestrze zadań — i to jest właściwa droga. Nowe narzędzie:
`tools/audit_klucze.py` (raport: `results/klucze.json`).

#### Jak narzędzie szuka winnych

Trzy miary na każdy klucz:

1. **śmieć** — w ile z 8 neutralnych zdań (poprawna polszczyzna, zero treści
   odpowiedzi) trafia klucz,
2. **obce** — w ilu rozwiązaniach INNYCH zadań występuje (klucz obecny
   wszędzie niczego nie rozróżnia),
3. **wystarczy na próg** — czy samo zaliczenie tej grupy przekracza `2/3`.

Wynik: **153 kluczy** trafia w co najmniej jedno zdanie-śmieć, ale **tylko 6**
w dwa lub więcej. I **żaden** nie wystarcza sam na próg — bo każda grupa ma
4–10 synonimów, a grupy jest 2–8. To domyka wątek z B.2l: furtka **przepycha
przez próg w towarzystwie innych trafień**, nie działa solo.

#### Co poprawiono

| zadanie | usunięty klucz | trafiał w | efekt |
|---|---|---|---|
| `yaml-podstawy` | `tekst` | kon-**tekst**-u, 8/8 zdań, **0,50** | 0,50 → **0,00** |
| `debug-h-blad-w-warunku` | `i` | spójnik obecny w każdym zdaniu, 8/8 | 0,25 → **0,00** |
| `wiedza-v-fizykа-podstawy` | `n` | litera „n" w 6/8 zdań | 0,25 → **0,00** |
| `postgres-h-jsonb-bez-indeksu` | `tekst` | kon-**tekst**-u, 8/8 | 0,20 → **0,00** |
| `yaml-h-norweski` | `on` | angielski przyimek, 3/8 | 0,25 → **0,00** |

Druga partia wyszła z **kryterium bezpieczeństwa** (żeby nie powtórzyć błędu
z B.2m): klucz usuwamy tylko wtedy, gdy trafia w śmieć **i** jego grupa ma
**co najmniej dwa inne** klucze trafiające we wzorzec. Kryterium dało
4 kandydatów; dwa odrzucono przy przeglądzie merytorycznym:

* `kt-v-korutyna-blokuje` — `kontekst` w grupie `przełącz | kontekst | …`:
  przełączenie **kontekstu** to właściwe pojęcie (koszt przełączenia wątku),
* `nh-v-lazy-po-sesji` — `kontekst` w grupie `sesj | kontekst | zamkni…`:
  Session = kontekst w NHibernate, to synonim fachowy.

Każdy klucz usunięty z grupy **wielosynonimowej**, więc poprawna odpowiedź
dalej jest rozpoznawana (`niuton`, `and`, `str`).

#### Co świadomie ZOSTAWIONO

* `kontekst` w `llm-halucynacje`, `llm-rag`, `stat-p-wartosc` — merytorycznie
  właściwy (RAG = źródła w kontekście). Zostaje, bo to nie błąd wzorca,
  tylko słowo, które bywa użyte bez treści.
* **75 kluczy jednoliterowych**, z których 73 to prawdziwe symbole
  (`α`, `β`, `∀`, `∪`, `&`, `|`) — usunięcie ich zepsułoby ocenę.
  Literami alfabetu były tylko dwa (`i`, `n`) i oba poprawiono.

#### Efekt zmierzony

| miara | przed | po |
|---|---|---|
| maks. ocena za zdanie-śmieć | **0,50** | **0,25** |
| zadań z oceną ≥ 0,30 | 1 | **0** |
| zadań z oceną ≥ 0,50 | 1 | **0** |
| zadań z jakimikolwiek punktami za śmieć | 57 | **56** |
| suma punktów za śmieć | 12,92 | **12,32** |
| zadań przepchniętych przez próg | 9 (045256: 8) | **5** (045256: 6) |

Zostało **5 przepchnięć** (z 9) i **ani jednego fałszywego zera**: pomiar
wykazał, że żadna odpowiedź wcześniej zaliczona nie przestała być zaliczona.
Pozostałe 5 wynika z sumowania się **poprawnych** trafień — np.
`webforms-u-bledy-i-doswiadczenie` 0,6 → 0,8, bo odpowiedź mówi o `sprawdz`
i `log`, a śmieć dokłada trzecią grupę. Zamknięcie tego wymagałoby prógowania
per grupa, czyli znowu zmiany mechanizmu odrzuconej w B.2m.

**Uwaga metodologiczna:** przy tej weryfikacji pojawiło się 3 „fałszywe zera",
które okazały się **nieprawdziwe** — dotyczyły zadań, które w pliku mają
`score: 0` z powodu błędu infrastruktury (`preexec_fn`), a obecnie oceniają
się poprawnie. Porównywanie „ocena w pliku" z „oceną teraz" myli te dwie
rzeczy; różnicę trzeba przypisać przyczynie, nie zmianie wzorca.

**Wpływ na wyniki** (re-ocena tych samych odpowiedzi, po zmianie wzorców):
`045256` 28,60% → **28,61%**, `123120` 29,40% → **29,54%**.
Różnica w obie strony jest w granicach szumu — to potwierdza, że usunięte
klucze były furtką, a nie nośnikiem punktów.

**Testy (wszystkie w obie strony):**

* `test_zadne_zadanie_nie_dostaje_polowy_punktu_za_smieć` — bramka na wynik:
  żadne zadanie nie może dać >= 0,5 za zdanie-śmieć. Po przywróceniu `tekst`
  test **pada**.
* `test_poprawione_klucze_nadal_lapia_poprawna_odpowiedz` — kontrola
  w drugą stronę: usunięcie klucza nie może zgubić odpowiedzi merytorycznej
  (to właśnie ten błąd popełniła odrzucona poprawka B.2m).
* `test_smiec_nie_przepycha_wielu_zadan_przez_prog` — mierzy na **realnych
  odpowiedziach** (fixture `tests/fixtures/odpowiedzi-proba.json`, 1785
  rekordów), ile zadań śmieć przesuwa przez próg. Limit 5. Fixture jest
  w repozytorium, nie w `uploads/` — test nie może zależeć od tego, czy ktoś
  zachował archiwalny przebieg.

**Wersja zestawu:** `ts-3c1f8e137d52` po tej poprawce. Kolejne zmiany
kryteriów — B.2p (15 fałszywych trafień) i B.2q (grupa-literka) — dały
**`ts-b7f868ae60af`**. Porównanie wyników sprzed i po **wymaga zawężenia
do wspólnych zadań** — po to całe B.2k.

### B.2o. Analiza porównawcza modeli — co realnie różnicuje wynik

Dokończenie B.2l. Pytanie: **czy przewaga 7B jest prawdziwa, czy to artefakt
zestawu?** Odpowiedź: prawdziwa i istotna statystycznie, ale **wąska** —
dotyczy mniejszości zadań.

#### 1. 76% zadań nie rozróżnia modeli

| grupa | zadań | % wspólnych |
|---|---|---|
| oba zaliczyły | 350 | 24,1% |
| oba oblały | 755 | 52,0% |
| **tylko 4.5b** | **137** | 9,4% |
| **tylko 7b** | **209** | 14,4% |

Z 1451 wspólnych zadań **1105 (76%) daje ten sam werdykt** dla obu modeli.
Pomiar różnicy opiera się więc na 346 zadaniach — to nie jest dużo i tłumaczy,
dlaczego różnica w wyniku (4,7 pkt proc.) jest mniejsza, niż sugerowałaby
przewaga 7B w „rozstrzygnięciach” (209:137).

#### 2. Przewaga jest istotna statystycznie

Test znaków na 346 zadaniach rozstrzygających:

```
7b wygrywa 209, 4.5b wygrywa 137
z = −3,82   p = 0,000135   → ISTOTNE (α = 0,05)
różnica proporcji (McNemar): 20,8 pkt proc., 95% CI [10,3; 31,3]
```

Czyli: przy powtórzeniu pomiaru 7B wygrałby w **95% przypadków** o 10–31 pkt
proc. więcej rozstrzygnięć. To nie szum.

**Kontrola spójności:** różnica na wynikach ważonych, policzona niezależnie,
daje **+4,65 pkt proc.** — zgadza się z +4,7 z prostego porównania. Wagi
poziomów nie maskują ani nie zawyżają różnicy.

#### 3. Gdzie 7B wygrywa, a gdzie przegrywa

| dziedzina | n | 4.5b | 7b | różnica |
|---|---|---|---|---|
| `cpp` | 12 | 0,0% | 48,5% | **+48,5** |
| `nhibernate` | 15 | 30,6% | 63,0% | +32,5 |
| `wnioskowanie` | 8 | 31,4% | 62,8% | +31,5 |
| `anomalie` | 8 | 31,5% | 62,2% | +30,8 |
| `algorytmy` | 26 | 20,8% | 47,2% | +26,4 |
| … | | | | |
| `orm` | 14 | 41,2% | 30,2% | −11,0 |
| `androidsdk` | 15 | 25,7% | 14,5% | −11,1 |
| `dane` | 14 | 35,9% | 23,9% | −12,0 |
| `webforms` | 14 | 46,0% | 32,4% | −13,5 |
| `debug` | 18 | 42,3% | 26,5% | −15,8 |
| `wcf` | 14 | 48,6% | 28,0% | **−20,7** |

Bloki: **kod/infrastruktura** +5,3 pkt proc. na korzyść 7B; **wiedza
i rozumowanie** +4,3. Obie wygrane, więc 7B nie jest „wyspecjalizowany” —
jest po prostu lepszy, ale **na technologiach Windows/.NET 4.5b jest
wyraźnie lepszy** (`wcf`, `debug`, `webforms`, `orm` — łącznie −61 pkt proc.).

#### 4. Trzy hipotezy sprawdzone i odrzucone

| hipoteza | jak sprawdzona | wynik |
|---|---|---|
| 7B przegrywa, bo odpowiedzi są **przycinane** | udział `finish_reason=length` w zadaniach przegranych (29%) vs we wszystkich (26%) | **odrzucona** — brak różnicy |
| 7B przegrywa, bo pisze **krócej** | średnia długość odpowiedzi: przegrane 953 zn., wygrane 993 zn. | **odrzucona** — niemal identyczne |
| różnicę **maskuje waga poziomów** | porównanie ważone vs nieważone: +4,65 vs +4,7 | **odrzucona** — zgodne |

Zostaje wyjaśnienie merytoryczne: 4.5b jest trenowany pod polski i ma lepsze
pokrycie nazewnictwa .NET/Windows, 7B wygrywa na zadaniach wymagających
rozumowania (algorytmy, wnioskowanie, macierze).

#### 5. Znaleziony problem metodologiczny: różne tryby przebiegu

**To najważniejsze ustalenie tej sekcji.** Przebiegi różnią się `concurrency`:

| plik | model | `concurrency` | tryb |
|---|---|---|---|
| `045256` | bielik-4.5b | `None` (sprzed pola) | **sekwencyjnie** |
| `123120` | bielik-minitron-7b | `2` | **`--jobs 2`** |

Porównywanie ich bez tej informacji jest nieuprawnione — a **raport markdown
w ogóle nie pokazywał trybu**. Naprawione: `_tryb_przebiegu()` dopisuje
wiersz `**Tryb przebiegu:**` w nagłówku raportu, a `--runs` ostrzega:

```
⚠️  RÓŻNE WARUNKI PRZEBIEGU: A sekwencyjnie (1), B --jobs 2
    jakość jest porównywalna, ale tok/s i TTFT NIE
```

Jakość jest porównywalna, bo `temperature 0` i stały seed dają deterministyczne
odpowiedzi niezależnie od równoległości; nieporównywalne są **tok/s i TTFT**
(21,2 vs 30,1 tok/s to przepustowość vs czas jednego zapytania). Ale czytelnik
raportu musiał to wiedzieć, a nie zgadywać.

#### 6. Wniosek dla praktyki

* Przewaga 7B jest realna, ale **wąska** — 76% zadań nie wnosi informacji.
* Do porównań warto raportować **liczbę zadań rozstrzygających**, nie tylko
  procent: 4,7 pkt proc. na 1451 zadaniach brzmi inaczej niż „209 : 137”.
* Zadania z `cpp`, `algorytmy`, `macierze` **faworyzują 7B**; `wcf`, `debug`,
  `webforms`, `orm` — **faworyzują 4.5b**. Zestaw jest zbalansowany tylko
  przypadkiem; przy innym doborze dziedzin różnica mogłaby zniknąć.

### B.2p. Audyt kryteriów na realnych odpowiedziach — 15 wadliwych wzorców w danych

Pytanie: **czy kryteria oceniają poprawnie — czy nie ma fałszywych pozytywów i fałszywych negatywów?**
Odpowiedź wymagała zajrzenia w treść 1785 realnych odpowiedzi, nie w definicje zadań.

**Narzędzie:** `tools/audyt_kryteriow.py` — dla każdej odpowiedzi rozkłada ocenę na grupy
i typuje podejrzane trafienia/nietrafienia. Odrzuca fałszywe alarmy własne (kalibrowane
na konkretnych przypadkach, nie na przeczuciu):

| detektor | co wykrywa | wynik |
|---|---|---|
| B1 | wzorzec trafia **w środku** obcego wyrazu (`ub` w „lub”) | 20 / 11 |
| B3 | wzorzec to słowo generyczne (`lista`, `test`, `parametr`) | 19 / 9 |
| B4 | trafienie w kontekście przeczenia w tym samym zdaniu | 30 / 20 |
| B5 | synonim **przepisany z pytania** (56 grup w rejestrze ma taki) | 8 / 4 |
| B6 | trafienie w wyraz z przedrostkiem przeczącym (`nieparzystej` ↔ `parzyst`) | 8 / 4 |
| B7 | trafienie w wyraz o innym znaczeniu (`log` → „logika”) | 18 / 20 |
| A | fraza nie trafiła, choć wszystkie jej słowa są obok siebie | 3 / 4 |

**Zmierzone (7b / 4.5b):** fałszywe pozytywy zmieniające zaliczenie — **85 / 50 odpowiedzi**;
fałszywe negatywy — **3 / 4**. Asymetria jest oczekiwana: rejestr karze brak słowa-klucza,
a toleruje jego nadmiar.

**Weryfikacja czytaniem (14 przypadków z rzędu).** Detektory dają kandydatów, nie wyroki —
każdy przeczytany. Przykłady odrzuconych po lekturze: grupa `LOH` przyjmująca „duże obiekty”
w zdaniu o *małych* obiektach (przeciwieństwo tezy), `tekst z pod-elementów` przy „sumę
wszystkich tekstowych dzieci” (pojęcia brak), `backward` przy grupie `bk` (poprawne polecenie Logo).

**Reguła globalna — ZMIERZONA I ODRZUCONA** (drugi raz, po B.2m):
wymaganie granicy wyrazu dla wzorców ≤3 znaków dało **7 zmian zaliczenia i ZERO zyskanych grup**:
usuwało śmieci (`ub` w „lub”, `cal` w „localstorage”), ale gubiło poprawne pojęcia
(`log` → „logowanie”, `ini` → „inicjalizacja”, `id` → „identyfikacji”). Rejestr używa rdzeni
świadomie, więc poprawka poszła **w dane**.

**Prawdziwa pułapka mechanizmu:** `_norm()` robi `.strip()`, więc wzorzec ze spacją
(`"pu "`, `"is "`) normalizuje się do samego tokenu i działa jak `"pu"`. Pierwsza partia
„poprawek” ze spacją **nic nie robiła** — wykryte testem, nie przeglądem.

**15 poprawionych wzorców** (każdy: dawny token usunięty lub zamieniony na frazę, tekst
wzorcowy nadal 1.0, śmieci nadal 0):

| zadanie | wzorzec | na czym trafiał fałszywie | poprawka |
|---|---|---|---|
| `llm-h-temperatura` | `nie` | „obniże**nie**” | `nie dodaje`, `nie zwiększa`, … |
| `yaml-u-kotwica-nie-kopiuje` | `is ` | „li**s**ta” | `operator is`, `id(`, `ten sam obiekt` |
| `debug-v-stan-wspoldzielony` | `is ` | „li**s**ty” | `operator is`, `identyfik`, `referencj` |
| `pbi-v-kontekst-filtru` | `os`/`oś` | „jedn**os**tek”, „p**os**zczególnych” | `os wizualizacji`, `osi wizualizacji` |
| `logo-u-drzewo-binarne` | `pu` | „**pu**nktu” | `pu bk`, `penup`, `podniesienie pióra` |
| `logo-u-rozeta` | `pu`, `pd` | „**pu**nktu” | `pu fd`, `pd fd`, `penup` |
| `js-u-dziedziczenie-skryptu` | `dom` | „**dom**eny” | `do dom`, `document object model` |
| `aws-u-lambda-cold-start` | `eni` | „połącz**eni**e” | `eni w vpc`, `interfejs sieciow` |
| `aws-u-multiaccount-strategia` | `ou` | „gr**ou**ps” | `jednostk`, `organizations` |
| `aws-u-koszty-nat-gateway` | `az` | „rozw**az**ania” | `stref`, `liczba stref` |
| `grpc-v-deadline-propagacja` | `min` | „ter**min**u” | `minimum`, `najkrótsz`, `mniejsze` |
| `c-h-przeciek-o-jeden-bajt` | `ub` | „l**ub**” | `ub w c`, `undefined`, `niezdefiniowan` |
| `wniosk-u-zdanie-i-jego-negacja` | `ani` | „zd**ani**a” | `ani p`, `ani q`, `ani nie` |
| `logo-podstawy`, `logo-u-rozeta` | `pu` w `kw()` | j.w. | `pu bk`, `pióro do góry` |
| `aws-u-koszty-nat-gateway` | `az` | j.w. | j.w. |

**Efekt uboczny, który sam wprowadziłem i naprawiłem:** `c-v-ub-znika-przy-optymalizacji`
współdzieli grupę `ub` z `c-h-przeciek-o-jeden-bajt`; usunięcie tokenu obniżyło jego ocenę
0,4 → 0,2. Token przywrócony **tylko tam**, gdzie `ub` jest legalnym skrótem (zadanie jest o UB).

**Wpływ na wyniki:**

| przebieg | zadań ocenianych inaczej | ważona delta | wynik |
|---|---|---|---|
| 123120 (7b) | 14 (8 w dół, 6 w górę) | +1,53 pkt | 29,40% → **29,50%** |
| 045256 (4.5b) | 18 (10 w dół, 8 w górę) | +0,78 pkt | 28,60% → **28,63%** |

Wpływ na procent jest znikomy, bo wady dotyczyły pojedynczych grup w zadaniach, które i tak
były daleko od progu. **Różnica między modelami pozostaje bez zmian** (+4,7 pkt proc. w B.2o).

**Czego NIE naprawiono tutaj (świadomie):** grupa z synonimem dosłownie przepisanym
z treści pytania pozwala modelowi zarobić punkt powtórzeniem założenia. W chwili
pisania B.2p było takich **117 grup**; przegląd z B.2q zbił tę liczbę do **56**
(23 odpowiedzi zaliczonych wyłącznie takim synonimem — wszystkie legalne, bo termin
był wymagany przez zadanie). Ostatni znany przypadek tej klasy, `xml-h-namespaces`,
domknął **B.2r** — grupa przepisana z pytania trafiała tam dodatkowo w przeczeniu.

### B.2q. Grupa wymagająca ROZWIĄZANIA zaliczała się od NAZWANIA problemu

Kontynuacja B.2p. Audyt odpowiedział na pytanie o fałszywe pozytywy; przy okazji
wyszła **inna klasa błędu**: grupa kryteriów, która miała sprawdzać *co model
radzi*, przyjmowała samo *nazwanie elementu z pytania*.

**Najgorszy przypadek — `stat-hard-6-przedzial` (przedział ufności):**

```
grupa 0: ["(b)", "b)", "b —", "interpretacja b", "odpowiedź b", ...]
```

Oba przebiegi **wybrały złą odpowiedź (A)** — a dostawały **1/3 punktu**, bo
w uzasadnieniu *wspomniały* (B). Fragment realnej odpowiedzi 7B:

> „Interpretacja B jest częściowo poprawna pod względem technicznym, ale jej
> sformułowanie może być mylące."

Autor zadania **napisał w komentarzu**, że „nie wystarczy sama litera" — ale
implementacja tego nie realizowała. Po naprawie oba modele dostają **0,0**,
a tekst wzorcowy nadal 1,0.

**`narzedzia-h-ssh-agent-forward`:** grupa `["-a", "bez -a", "conf", ...]` —
punkt za **samo wspomnienie flagi**, niezależnie od tego, czy odpowiedź zaleca
jej wyłączenie. Model z 7B, który zalecił używanie `-a` „w zaufanych
środowiskach", dostał 0,5. Po naprawie grupa wymaga `bez -a`, `proxyjump`,
`ForwardAgent no`, `no-agent-forwarding`.

**`yaml-h-norweski`:** grupa `["no", "off", "yes"]` (dwuliterowe tokeny bez
granic wyrazu) trafiała w „**no**rmalnie", „tech**no**logia". `on` usunięto już
w B.2n — to ta sama rodzina błędu, trzecia z rzędu.

**Nowy detektor B8 w `tools/audyt_kryteriow.py`** typuje grupy mieszające
*objaw* z *rozwiązaniem*: wzorzec stoi dosłownie w pytaniu, jest krótki, a obok
niego są frazy „zrób inaczej" (`bez`, `wyłącz`, `no-`). Po zawężeniu do
etykiet/przełączników daje 9/3 kandydatów (7B/4.5B) — wszystkie przejrzane,
żaden nie był wadą poza opisanymi wyżej. **Detektor spełnił rolę odkrywczą
i w tej klasie nie ma już nic do naprawy.**

**Trzy testy, każdy weryfikowany w obie strony** (przywrócenie wady → FAILED):

| test | co pilnuje |
|---|---|
| `test_litera_wyboru_nie_jest_grupa` | wybór (A) z wzmianką o (B) = **0,0** |
| `test_wybranie_b_daje_pelny_punkt` | wskazanie (B) w trzech stylach ≥ 0,66 |
| `test_wzmianka_o_przelaczniku_nie_zastępuje_rozwiazania` | samo `-a` < 2/3 |
| `test_brak_tokenow_ktore_tylko_nazywaja_element_z_pytania` | brak grup z samych etykiet |

**Ważne rozróżnienie, na którym testy się przewróciły dwa razy:** `['pod']`,
`['etag']`, `['null']` to **legalne odpowiedzi** — zadanie każe je podać
(„Podaj ich nazwy"). Wadą jest wyłącznie **etykieta**, której nie da się podać
jako odpowiedzi: przełącznik (`-a`) albo litera wyboru (`(b)`).

**Efekt:** 17 zadań (7B) i 19 (4.5B) ocenianych inaczej; ważona delta +0,05
i +0,16 pkt. Wpływ na procent znikomy — ale **zadanie, w którym oba modele
odpowiedziały źle, przestało dawać punkty za samą wzmiankę**.

**Zestaw:** RUBRIC się zmienił → nowa wersja (zob. §B.2r niżej).

---

### B.2r. Fałszywe negatywy: poprawna odpowiedź w innej FORMIE

Audyt — druga połowa zadania 18: przegląd **28 fałszywych negatywów** (14 na przebieg)
wskazanych przez detektor A w `tools/audyt_kryteriow.py`. Cel: odróżnić „model nie
wiedział" od „model wiedział, ale zapisał inaczej".

`grep -n` → znacznik

**Zmierzony wynik: 5 poprawionych kryteriów, 1 przebieg podniesiony o +0,45 p.p.**

| zadanie | przyczyna FN | poprawka | 123120 | 045256 |
|---|---|---|---|---|
| `json-h-null-vs-brak` | odpowiedź mówi „obiekt z kluczem «a»", wzorce znały tylko „klucz istnieje/jest" | `z kluczem`, `ma klucz`, `klucz "a"`, `klucz a` | 0,50 → **0,75** | 0,50 → **0,75** |
| `wniosk-h-sprzecznosc-warunkow` | etykieta listy z markdownem `- **Adam** — lekarz`; `_norm()` nie usuwa `**`, więc `adam - lekarz` nie trafiało | warianty z `**` + formy odmienione | 1,00 | 0,50 → **1,00** |
| `docker-v-siec-kontenerow` | „nazw usług" (dopełniacz) vs wzorzec „nazwa usługi" | `nazw usług`, `nazw uslug`, `po nazwie usługi` | 0,40 | 0,40 → **0,60** |
| `dane-pulapka-mediana` | `max_tokens=400` kończyło odpowiedź `finish=length` w środku wyliczenia mediany | 400 → **600** + warianty LaTeX `mediana = \(4500` | 0,33 | 0,67 → **1,00** |
| `wniosk-u-zdanie-i-jego-negacja` | kryterium żądało NAZWY „de Morgan", choć prompt prosi o wyjaśnienie; odpowiedź podała oba prawa słownie i zapisała spójnik pogrubiony `**i**` | warianty słowne + `**i**` | 0,80 → **1,00** | — |
| `xml-h-namespaces` | **fałszywy pozytyw** (nie FN): grupa z synonimem przepisanym z pytania trafiała w przeczeniu | twierdzenie zamiast przepisania pytania + bramka na zaprzeczenie | 0,50 → **0,00** | 0,25 (bez zmian) |

### Czego audyt NIE naprawił — i dlaczego

Sedno tej rundy: **nie każdy fałszywy negatyw jest fałszywy**. Sześć sprawdzonych
przypadków zostało odrzuconych po przeczytaniu **całej** odpowiedzi:

| zadanie | co mówi odpowiedź | werdykt |
|---|---|---|
| `en-v-inversion` | „I have never seen…" | brak inwersji — 0 uzasadnione |
| `bash-v-domyslna-a-pusta-zmienna` | odpowiada o zmiennych Pythona, nie o `${x:-y}` | nie na temat |
| `olap-h-dimension-degenerate` | mówi, że to błąd, i myli nazwę wymiaru | niepoprawne |
| `kod-u-atomowy-zapis-wielu-plikow` (123120) | **0 wystąpień** atom/fsync/rename/niepodzieln (sprawdzone regexem) | treści nie ma |
| `anom-u-dane-ktorych-nikt-nie-zmierzyl` | brak stwierdzenia „brak metryki" | nie odpowiada na pytanie |
| `hurtownia-v-late-arriving` | proponuje przesunięcie do następnego okresu (błędne) | klasyczny błąd |
| `csv-u-streaming-duzy-plik` | liczy średnią z kawałków | klasyczny błąd |
| `docker-v-siec-kontenerow` (123120) | diagnozuje zajęty port 5432 i każe ustawić `DB_HOST=127.0.0.1` — **dokładnie ten błąd**, który prompt wskazuje | 0,40 uzasadnione |

### Reguła wyprowadzona z tej rundy

> Kryterium nie może wymagać **NAZWY** pojęcia, gdy prompt prosi o **WYJAŚNIENIE**.
> Nazwa jest jednym ze sposobów wyrażenia treści, nie warunkiem jej poprawnego ujęcia.
> `wniosk-u-zdanie-i-jego-negacja` dawało 0,80 odpowiedzi, która **słownie**
> sformułowała oba prawa de Morgana („negacja zdania z «lub» wymaga, aby oba warunki
> były fałszywe").

Ta sama reguła co w B.2q, tylko w drugą stronę: tam grupa zaliczała się od *nazwania*
problemu bez jego rozwiązania → obniżono; tu wymagała nazwy od odpowiedzi, która
problem *rozwiązała* → poszerzono.

### Weryfikacja obustronna (wzorzec obowiązkowy)

Każda poprawka ma test w `tests/test_localbench.py`, sprawdzony **przywróceniem wady**:

| test | z wadą | po naprawie |
|---|---|---|
| `test_poprawna_odpowiedz_w_innej_formie_nie_jest_karana` | **failed** (5 przypadków) | passed |
| `test_forma_nie_otwiera_drzwi_smieciom` | passed | passed (śmieci 0,00) |
| `test_zadanie_z_dwoma_liczbami_ma_dość_miejsca_na_odpowiedź` | **failed** (limit 400) | passed |
| `test_prawo_mozna_podac_slownie_a_nie_tylko_z_nazwa` | **failed** (osobno dla wariantu A i B) | passed |

`test_prawo_mozna_podac_slownie…` wymaga **obu** poprawek naraz: wariant (a) — prawo
słownie bez pogrubienia, wariant (b) — prawo nazwane ze spójnikiem `**i**`. Cofnięcie
którejkolwiek z osobna wywala test, co sprawdzono osobno. Pierwsza wersja testu była
**bezużyteczna** — przechodziła mimo przywróconej wady, bo łapał ją tylko wariant z
pogrubieniem.

### Izolacja wpływu na wynik

Re-ocena 1785 realnych odpowiedzi przez aktualne kryteria dała wzrost, który **nie**
pochodzi wyłącznie z B.2r. Rozdzielenie wkładów:

| przebieg | wynik w pliku | po B.2r | wkład B.2r | wkład wcześniejszych rund + różnica systemów |
|---|---|---|---|---|
| 123120 | 868,019 / 2948,062 = 29,43% | 873,542 = **29,62%** | +1,699 pkt (**+0,058 p.p.**) | +3,824 pkt (+0,130 p.p.) |
| 045256 | 665,584 / 2327,630 = 28,55% | 675,951 = **28,99%** | +3,603 pkt (**+0,155 p.p.**) | +6,765 pkt (+0,290 p.p.) |

**Uwaga metodyczna — to nie jest regresja modeli.** Oryginalne przebiegi szły **na
Windows** (`C:\Users\Archi`, `WinError 193`, `preexec_fn is not supported on Windows`,
`brak node w PATH`), a re-ocena idzie na Linuksie. Stąd +1,0 pkt na zadaniach
`c-hello-args`, `java-hello-main`, `kt-when-wyrazenie`, `git-real-tag` — to naprawa
**harnessu**, nie kryteriów. Przed porównywaniem przebiegów między systemami trzeba
odjąć ten składnik.

Osobno sprawdzono spadki na zadaniach **nie dotkniętych** przez B.2r — czy nie są nowymi
FN:
* `pbi-v-kontekst-filtru` 1,00 → 0,75 — **słusznie**: odpowiedź mówi o „percepcji skali
  osi", nie o kontekście filtru (to był fałszywy pozytyw naprawiony wcześniej);
* `logo-u-drzewo-binarne` 0,67 → 0,50 — **słusznie**: odpowiedź wymyśla polskie słowa
  (`PIEŃ`, `POWRÓT`) zamiast składni Logo (`PU BK`).

### Domknięcie B.5: `xml-h-namespaces` (ostatni znany defekt)

Jedyne zadanie, które przeszło przez wszystkie rundy B.2p–B.2q bez poprawki.
Detektor wskazywał dwa defekty naraz:

* **B5** — grupa `["w przestrzeni nazw", "w tej samej", "tej samej przestrzeni"]`
  była **synonimem przepisanym z pytania**: „tej samej przestrzeni" występuje
  w prompcie, więc odpowiedź mogła zarobić punkt powtórzeniem treści zadania;
* **B4** — ten sam synonim trafiał w **przeczeniu**: odpowiedź
  „elementy **nie** znajdują się w tej samej przestrzeni nazw" dostawała 0,50 za
  zaprzeczenie własnej tezy. Odpowiedź była błędna (oba URI to `urn:x`), a mimo to
  zbierała punkty.

Poprawka ma dwie części i **żadna nie wystarcza sama**:

1. grupa 0 wymaga teraz **twierdzenia** („są w tej samej", „należą do tej samej",
   „oba są w przestrzeni"), a nie przepisanego fragmentu pytania;
2. osobna bramka `_xml_ns_eval()` zeruje ocenę, gdy odpowiedź twierdzi
   „nie są w tej samej" / „są w różnych przestrzeniach" — bo dopasowanie podciągu
   nie odróżni „w tej samej przestrzeni" od „nie w tej samej przestrzeni".

Sama poprawka grup **nie wystarcza**: bez bramki zaprzeczenie dostawało 0,25.
Sama bramka też nie wystarcza: bez poszerzenia grup poprawna odpowiedź dostawała
0,25, bo nie używała frazy z pytania. Weryfikacja przywróceniem każdej części
osobno: **2 × failed, po naprawie passed**.

Przy okazji wyszedł defekt **opakowywania ewaluatora**: wrapper nie przepisywał
atrybutu `.requires`, więc `test_etap28_liczba_grup_rosnie_z_poziomem` padł
(„xml-h-namespaces nie ma listy wymaganych grup"). To nie był fałszywy alarm —
inwentaryzacja trudności czyta listę grup z ewaluatora i **każde** opakowanie
musi ją przepisać. Naprawiono w wrapperze, nie w teście.

Wynik: 123120 **0,50 → 0,00** (poprawnie — odpowiedź jest błędna),
ref solution 1,00, śmieci 0,00, twierdzenie poprawne 1,00.

### B.2s. Detektory mylą się w OBIE strony — przegląd zgłoszeń B i C

Kontynuacja zadania 18 na **zgłoszeniach detektorów**, nie na wynikach. Punkt wyjścia
po B.2r: 13 fałszywych negatywów (A) i 241 fałszywych pozytywów (B) w przebiegu
123120. Sedno tej rundy: **nie każde zgłoszenie detektora jest defektem zadania** —
i nie każde jest fałszywe.

**Twarda liczba, która ustawiła metodę:** naiwna reguła „trafienie po `nie`/`bez` nie
liczy się" (naturalna odpowiedź na 27 zgłoszeń B6) zabiłaby **61 rozwiązań
referencyjnych**, w których forma przeczona JEST poprawną odpowiedzią:

| zadanie | fragment solution |
|---|---|
| `alg-v-dijkstra-ujemne` | „…że wagi są **nieujemne**" |
| `gcp-v-instancja-zniknela` | „…maszyna ma być **bezstanowa**" |
| `pl-h-aspekt` | „…czasownika **niedokonanego**" |
| `git-u-odzyskiwanie-usunietych` | „…obiekty **nieosiągalne**, które widzi…" |

To ta sama lekcja co B.2m: **reguła globalna na dopasowaniu podciągów odpada**,
rozstrzyga przegląd per zadanie.

### Trzy typy fałszywych alarmów detektora (nowe ustalenie)

Audyt per odpowiedź pokazał, że detektor A („fałszywy negatyw") sam się myli —
na 4 zgłoszeniach zmieniających zaliczenie **wszystkie 4 były fałszywe**:

| zadanie | co twierdzi detektor | co jest w odpowiedzi |
|---|---|---|
| `stat-hard-6-przedzial` | „poprawna jest (b)" nie trafiło | odpowiedź **wybrała A**; „Interpretacja B jest *częściowo* poprawna" — dodanie wzorca dałoby punkt za złą odpowiedź |
| `csv-v-naglowek-bez-naglowka` | „nazwy kolumn" nie trafiło | odpowiedź nadaje `col1, col2` **pozycyjnie** — a rzecz właśnie w tym, że kolejność jest różna |
| `cs-u-wydajnosc-alokacji` | „duże obiekty" nie trafiło | odpowiedź o `-xmx1024m` (**flaga Javy**), zero wzmianki o LOH |
| `docker-v-siec-kontenerow` | „host.docker" nie trafiło | brak `host.docker.internal`, brak IP hosta — poprawnie |

**Wniosek:** detektor A wykrywa *współwystępowanie słów*, nie *trafienie treści*.
Zgłoszenie A jest hipotezą do sprawdzenia, nie poleceniem zmiany.

### Poprawione — 4 kryteria

| zadanie | defekt | kierunek | efekt |
|---|---|---|---|
| `mvvm-h-wlasciwosc-wyliczana` | pełny punkt za odpowiedź **nie na temat** (x+y=const) | FP | 123120 1,00 → **0,50**; 045256 1,00 → **0,50** |
| `vb-h-byval-byref` | „Lista zostanie **skopiowana**, nie wpłynie" — zdanie o przypisaniu zamiast o mutacji | FP | 045256 0,50 → **0,25** |
| `mat-u-dowod-nie-wprost` | „nie jest **liczbą** wymierną" nie trafiało wzorca „nie jest wymiern" | FN | 123120 0,75 → **1,00** |
| `mvvm` grupa „składnik" | brak frazy „pól składowych" | FN (wykryty własnym testem) | — |

**`mvvm-h-wlasciwosc-wyliczana` — najpoważniejszy przypadek rundy.** Cztery grupy
łapały słowa-śmieci: `zależn` („zmienna **niezależna**"), `zmian` („**zmienia** się"),
`zmiennych`, `reaguj` („**reaguje** na zmianę"). Słowo `zmian` było w **dwóch grupach
naraz**. Odpowiedź o stałej sumie dostawała 4/4, choć nie zawiera ani jednego elementu
MVVM (`INotifyPropertyChanged`, `PropertyChanged`, `getter`, `setter` — wszystkie
nieobecne). Grupy wymagają teraz **mechanizmu**, nie słów ogólnych.

### Odrzucone jako poprawne (nie ruszać)

| zadanie | powód |
|---|---|
| `alg-v-dijkstra-ujemne` | „ścieżki mają **nieujemne** długości" to opis **założenia** Dijkstry, nie teza zadania |
| `mac-v-wektory-wlasne-macierzy-osobliwej` | „macierz… **jest nieodwracalna**" — trafne |
| `prawd-h-niezalezne-nie-rozaczne` | „zdarzenia **nie są rozłączne**" — trafne |
| `crypto-h-ten-sam-klucz` | „klucz **nieautoryzowanego**" łapie grupę „autor", ale odpowiedź jest poprawna merytorycznie |
| `log-sprzecznosc-klamcy` (detektor C) | prompt **wymaga** formatu `A=<Rycerz\|Łotr>, B=…`; odpowiedź 16 znaków jest dokładnie taka i poprawna |

### Wpadka własna — podmiana w złym miejscu

Przy weryfikacji obustronnej `mvvm` użyłem `s.index('evaluator=must_have([')` bez
zakotwiczenia w zadaniu — trafiło w **pierwsze** wystąpienie w pliku, czyli w grupy
`msbuild-h-kolejnosc-eval`. Wada trafiła do sąsiedniego zadania, a test „przechodził",
bo nadal sprawdzał właściwe zadanie.

Reguła na przyszłość: **podmiana w obrębie bloku `Task(key=…)** — wyciąć `s[i:j]`
między `Task(key="X"` a `solution=(`, podmieniać w bloku, wkleić z powrotem.
Do tego **kontrola sąsiada** po każdej podmianie (`msbuild` g0 = `import`).

### Przebieg liczenia — koszt bramek, które wyłapały błąd

Pierwsza wersja poprawki `mat-u-dowod-nie-wprost` dodała wprost frazę z **promptu**
(„nie jest liczbą wymierną"). Dwa testy jej nie przepuściły:

```
FAILED test_prompt_nie_placi_za_przepisanie_tresci       → prompt dawał 0,50
FAILED test_etap35_piate_h_w_kazdej_dziedzinie           → prompt >= 0,50
```

To **ta sama klasa co B5**: synonim przepisany z pytania. Poprawka wymaga teraz
**konkluzji dowodu** („zatem pierwiastek z dwóch nie jest…", „sprzeczność z założeniem",
„założenie było fałszywe"), więc prompt daje 0,25, a realna odpowiedź 1,00.

### Weryfikacja obustronna

| test | z wadą | po naprawie |
|---|---|---|
| `test_mvvm_nie_na_temat_nie_dostaje_pelnego_punktu` | **failed** (nie na temat 1,00) | passed (0,50) |
| `test_byval_nie_dostaje_punktu_za_samo_skopiowana` | **failed** (0,75) | passed |
| `test_poprawny_wniosek_w_innej_skladni_nie_jest_karany` | **failed** (0,75) | passed (1,00) |

Dwa pierwsze testy **przeszły mimo wady** w pierwszym podejściu — dlatego każdy
został przepisany tak, by używać tekstu bliskiego realnej odpowiedzi, i sprawdzony
ponownie przywróceniem wady.

### B.2t. Przeformułowanie zadania zamiast łatanie wzorca

Zasada przyjęta na tę rundę: **w problematycznych przypadkach można przeformułować
treść zadania tak, aby wymagała konkretnego formatu odpowiedzi.** To lekarstwo
na klasę defektów, której nie da się usunąć z samych wzorców — bo wzorzec nie
odróżni treści od formatowania.

**`yaml-podstawy` — grupa `["-"]` dawała pół punktu za wypunktowanie.**

``` 
Odpowiedź: „Nie mam pewności, ale spróbuję:
             - to zależy
             - nie wiem
             - trudno powiedzieć"
Ocena: 0,50  ← za same myślniki
```

Myślnika usunąć nie można — to składnia YAML, o którą zadanie pyta. Trzy
rozwiązania i dlaczego wybrane:

| podejście | skutek |
|---|---|
| usunąć grupę | nie da się: lista to połowa odpowiedzi |
| zaostrzyć wzorzec do `- a\n- b\n- c` | **kara dla poprawnych** — odpowiedź `[elem1, elem2, elem3]` (też YAML) dostawała 0 |
| **przeformułować prompt + liczyć POZYCJE** | ✔ wybrane |

Zadanie prosi teraz o dwie linie w formacie `TYP:` / `LISTA:`, a bramka
`_yaml_lista_eval()` liczy **pozycje listy** (3 linie `- ` albo `[a, b, c]`).
Wynik: śmieć 0,50 → **0,00**, poprawne 1,00, a oba modele zachowują punkt
(ich odpowiedzi odpowiadają na pytanie).

**Pułapka, w którą wpadłem — i którą wyłapał istniejący test.**
Pierwsza wersja bramki wymagała trzech linii `- `. Poprawna odpowiedź
`Listę zapisuje się myślnikami: - a, - b, - c.` (jedna linia) dostawała **0,00**.
Zatrzymał to `test_poprawione_klucze_nadal_lapia_poprawna_odpowiedz` z B.2n.
Bramka akceptuje teraz także zapis w jednej linii. **Formatu nie wolno wymagać
od odpowiedzi, która i tak odpowiada na pytanie** — inaczej zamieniamy ucieczkę
na fałszywe zero, dokładnie jak w odrzuconej B.2m.

**`wiedza-v-wielkie-liczby` — pełny punkt za odpowiedź merytorycznie błędną.**

Odpowiedź twierdziła, że **obie** skale mają 12 zer (a amerykańska ma 9).
Dostawała 1,00, bo grupy `["12"]` i `["9"]` były **osobne** — wystarczyło, że
obie liczby padły gdziekolwiek, a „9" trafiało w „w USA miliard to 10^9".
Prompt wymaga teraz `DŁUGA: n, KRÓTKA: n`, a grupy — liczby **przy nazwie skali**.
Wynik: 1,00 → **0,60** u obu modeli (poniżej progu = 0 punktów).

**Uwaga o diakrytykach (powtarzalna pułapka).** `_norm()` usuwa ogonki, więc
„pomyłek" staje się „pomylek", a wzorzec `"pomyłk"` (z ł) **nie trafia**.
Poprawna odpowiedź dostawała przez to 0,80. Wzorce muszą mieć obie formy.

### Weryfikacja obustronna

| test | z wadą | po naprawie |
|---|---|---|
| `test_lista_myslnikowa_to_nie_jeszcze_odpowiedz` | **failed** (śmieć 0,50) | passed |
| `test_liczba_zer_musi_byc_przypisana_do_skali` | **failed** (błędna 1,00) | passed (0,60) |
| `test_poprawione_klucze_nadal_lapia_poprawna_odpowiedz` | **failed** przy pierwszej wersji bramki | passed po złagodzeniu |

Obie poprawki sprawdzone przywróceniem wady **osobno** — cofnięcie samej bramki
przepuszcza śmieć, cofnięcie samych grup gubi poprawną odpowiedź.

### B.2u. Dwa miejsca po przecinku w każdym wyniku

Wymóg użytkownika: **wynik procentowy zawsze z dwoma miejscami** — w kolumnie
`wynik śr` w konsoli, w podsumowaniu przebiegu, w raporcie i w wyniku końcowym.

Przy okazji wyszedł realny defekt, którego przy jednym miejscu nie było widać:

```
score_pct([2/3]) = round(66.666…, 1) = 66.7  →  log: „66.70%”
                                           a naprawdę 66.67%
```

`score_pct()` zaokrąglał do **jednego** miejsca, więc `f"{…:.2f}"` dostał już
zaokrągloną liczbę i dopełniał ją zerem. Podniesione do dwóch miejsc w źródle:
log, podsumowanie i raport pokazują teraz tę samą, prawdziwą liczbę.

Zmienione miejsca:

| plik | co |
|---|---|
| `quality.py : score_pct()` | `round(…, 1)` → `round(…, 2)` — źródło prawdy |
| `quality.py : _progress_line()` | kolumna `wynik śr` → `.2f`, szerokość 8 → 9 |
| `quality.py : _print_run_summary()` | oceny ważona/bez wag, tabele dziedzin i poziomów → `.2f` |
| `quality.py : summarize()` | `pct`, `by_domain`, `by_level`, `coverage_pct`, `coding_pct`, `language_pct` → `round(…, 2)` |
| `report.py` | `_fmt()` domyślnie `.2f`, paski `_bar()`, tabele, werdykty, pokrycie |
| `cli.py` | `WYNIK:` i rozkład po dziedzinach |
| `runner.py` | komunikaty po przebiegu |

**Czego NIE zmieniono i dlaczego:** kolumna `test` przy częściowym punkcie
(`± 75%`, `<67% 60`) zostaje w procentach całkowitych — to diagnostyka
„ile z tego zadania", nie wynik modelu, a `.2f` tylko zaśmiecałby wiersz.
Podobnie tok/s, tokeny i czasy.

**Zakres:** bez przeliczania zakończonych przebiegów. Stare pliki JSON zachowują
wartości policzone przy zapisie (`pct` ma tam 1 miejsce); nowe — dwa.

### Weryfikacja obustronna

| test | z wadą | po naprawie |
|---|---|---|
| `test_wynik_zawsze_z_dwoma_miejscami_po_przecinku` | **failed** (`66.7%`, `_bar` 33%) | passed |

Dwie wady sprawdzone osobno: cofnięcie formatu w `_progress_line` i cofnięcie
`_bar` w raporcie. Dodatkowo istniejące testy logu wyłapały rozjazd
`66.70%` vs `66.67%` — to one wskazały na `score_pct()`.

### B.2v. `en-v-modal-perfect` — znaczenie musi stać przy swojej formie

Trzeci przypadek z rzędu, w którym grupy `must_have` brały podciągi zbyt chciwie.

```
Odpowiedź: „He must have left oznacza obowiązek w przeszłości — musiał wyjść,
           ale to zwykła konieczność, bez odcienia pewności."
Ocena: 1,00  ← pełny punkt za odpowiedź odwrotną do prawdy
```

Przyczyny były dwie:
1. `"must have"` było **osobną grupą** — wystarczyło wymienić formę, nie trzeba
   było o niej nic twierdzić (a forma stoi w promptcie).
2. `"pewność"` i `"przeszłość"` też były osobnymi grupami i stały w promptcie.

Podciągi nie rozwiązują problemu w drugą stronę: odpowiedź strukturalna ma
formę w nagłówku (`**He must leave**`), a znaczenie w linii niżej
(`Sugeruje, że ktoś musi opuścić miejsce`) — grupa „obowiązek" trafiałaby,
nawet gdyby dotyczyła innej formy.

**Rozwiązanie: ewaluator przypisujący zdania do formy.** `_en_modal_eval()`
dzieli odpowiedź na zdania (linia → zdania), prowadzi stan „o której formie
teraz mowa" i sprawdza, co zdanie o TEJ formie twierdzi:

| grupa | wymaga w sekcji danej formy |
|---|---|
| dedukcja | `dedukc / wniosk / domysł / pewnie wyszedł` przy `must have` |
| pewność | `wysoka pewność` przy `must have` — **bez** „nie jesteśmy pewni", „możliwość", „domysł" |
| obowiązek | `obowiązek / konieczność / musi` przy `must` |
| przeszłość | `konieczność` + `przeszłość` przy `had to` |
| nie-obowiązek | sekcja `must have` nie może nazywać jej obowiązkiem (chyba że zaprzecza) |

**Dwie pułapki po drodze** (obie złapane pomiarami, nie przeczuciem):

- Dzielenie **tylko po liniach** gubiło akapity: cała odpowiedź w jednej linii
  trafiała do jednej sekcji, więc „…wyjść. He had to leave…" zostawało przy
  `must`. Dzielimy dodatkowo po zdaniach.
- `NEGACJA_PEWNOSCI` zawierała „nie jesteśmy pewni" **z ogonkami** — po `_norm()`
  to nigdy nie trafia. Ta sama pułapka co w `wiedza-v-wielkie-liczby` (B.2t).
  Warianty muszą być bez diakrytyków.

**Kontrakt `requires`:** nowy ewaluator ustawia `_ev.requires = []`, nie `None`.
Testy rejestru i narzędzia audytu iterują po `evaluator.requires`; `None`
wywalało `test_brak_tokenow_ktore_tylko_nazywaja_element_z_pytania` TypeError.

### Weryfikacja obustronna

| test | z wadą (podciągi) | po naprawie |
|---|---|---|
| `test_must_have_to_dedukcja_a_nie_obowiazek` | **failed** (1,00) | passed (0,40 / 0,60 / 1,00) |

Sprawdzone cztery odpowiedzi: `must have = obowiązek` → 0,40; `must have =
możliwość` → 0,60; poprawna w formacie i w prozie → 1,00; prompt → 0,40.

**Wpływ na zapisane odpowiedzi** (bez przeliczania przebiegów): 123120 1,00 → 0,80
(pisze wprost „nie jesteśmy całkowicie pewni… domysł lub możliwość" — realny brak
wysokiej pewności), 045256 1,00 → 0,60 (nazywa `must have` zwykłym czasem
przeszłym, myli „pewność" z „użyciem must").

### B.2w. `azure-blob-upload` — polecenie musi być prawdziwym poleceniem

Ostatni kandydat z listy. Odpowiedź podająca **nieistniejące polecenie**
dostawała dokładnie próg zaliczenia:

```
Odpowiedź:  az storage blob-upload --source plik.txt --destination blob ...
            (myślnik zamiast spacji; --source/--destination należą do
             `az storage blob upload-batch`, nie do `upload`)
Ocena:      0,67  = PASS_THRESHOLD, czyli zaliczone
```

Dwie przyczyny:
1. Grupa `["az storage blob upload"]` dopasowuje **podciąg**, więc trafiała
   także w `blob-upload`.
2. Prompt zawierał nazwę komendy, więc przepisanie pytania dawało punkt.
   Dodatkowo żadna grupa nie patrzyła na flagi — a to one decydują, czy
   polecenie w ogóle się wykona.

**Rozwiązanie: ewaluator parsujący polecenie.** `_azure_upload_eval()` bierze
czasownik (wymaga `az storage blob upload` ze spacją, odrzuca `blob-upload`),
zbiera nazwy flag i porównuje je z realnym zestawem. Sprawdza też minimalny
zestaw czyniący polecenie wykonywalnym (`--container-name`, `--name`, `--file`,
`--account-name`) i sposób uwierzytelnienia.

Kryteria zweryfikowane z dokumentacją Microsoftu, nie z pamięci:
`--account-name`, `--container-name` (skrót `-c`), `--name`, `--file`,
`--connection-string`, `--sas-token`, `--account-key`, `--auth-mode login`.
`--source`/`--destination` **nie należą** do `upload` — są w `upload-batch`.

**Dwie pułapki złapane pomiarami:**

- `--container` **jest** akceptowane przez Azure CLI jako prefiks `--container-name`,
  więc nie może być błędem. Wrzuciłem je do listy „błędnych flag" i poprawna
  odpowiedź dostawała 0,75. Prefiks jest legalny.
- Porównywanie całych tokenów `--container-name` przepuszczało metatekst
  `--container <container-name>` — nazwa w nawiasach udawała prawdziwą flagę.
  Porównujemy nazwy bez `--`.

**Pułapka trzecia, złapana przez testy rejestru:** warunek negatywny
(„nie ma błędnych flag") **dodawał** punkt, więc `qwerty` i `42` zbierały 0,25.
Warunki negatywne mogą tylko odejmować. Po naprawie: śmieć 0,00, samo polecenie
bez flag 0,50, poprawna odpowiedź 1,00.

### Weryfikacja obustronna

| test | z wadą (podciągi) | po naprawie |
|---|---|---|
| `test_polecenie_azure_musi_miec_realne_flagi` | **failed** (0,67) | passed |
| `test_zaden_wzorzec_nie_dostaje_punktu_za_smiec` | **failed** (`qwerty` 0,25) | passed |
| `test_wymagania_nie_placa_za_nieobecnosc` | **failed** (`qwerty` 0,25) | passed |

**Wpływ na zapisane odpowiedzi** (bez przeliczania przebiegów): 123120 1,00 → 0,25
(używa `--account`, `--blob`, `--container` — żadna nie istnieje w tej komendzie),
045256 0,67 → 0,00 (komenda `blob-upload` nie istnieje).

### B.2x. Audyt FP/FN na nowych kryteriach

Po wyczerpaniu listy kandydatów puściłem `tools/audyt_kryteriow.py` na oba
przebiegi. Audyt wskazał 12 FP w 123120 (13 grup) i 238 fałszywych pozytywów,
z czego 89 zmieniało zaliczenie. Wziąłem te, które zmieniają wynik, i sprawdziłem
każdy ręcznie — **większość zgłoszeń była fałszywym alarmem audytu**, ale dwa
okazały się realne.

#### `csv-u-streaming-duzy-plik` — poprawna odpowiedź dostawała 0,50

Odpowiedź opisuje podejście poprawnie (chunksize, agregacja przyrostowa, Counter,
`most_common(10)`), ale grupy wymagały **dosłownych fraz, których nikt nie pisze**:
`nie wczyt`, `średnia z sumy`, `stała pamięć`.

| grupa | przed | po |
|---|---|---|
| czytanie w kawałkach | `chunksize` ✓ | + `strumieniow`, `fragment po fragmencie`, `porcjami` |
| nie wczytuj całości | `nie wczyt` ✗ (odp.: „nie można wczytać całego pliku naraz") | + pełna fraza z „całego" |
| agregacja | `licznik` ✓ | + `na bieżąco`, `aktualizuj`, `kumuluj` |
| średnia | `średnia z sumy` ✗ | + `suma podzielona`, `total_sum` |
| top-N | `top 10` ✓ | + `most_common`, `najczęstsz` |
| pamięć | `stała pamięć` ✗ | + `nie rośnie z rozmiarem`, `niezależna od rozmiaru` |

**Pułapka:** pierwsza wersja dodała `naraz` do grupy „nie wczytuj całości".
Słowo pada gdziekolwiek („próba wczytania całego pliku naraz") i dawało grupę
za darmo — odpowiedź dostawała 0,86 mimo braku zdania o pamięci. Usunięte;
fraza musi mówić o **całości i o pamięci**, nie o samym słowie.

Wynik: 123120 0,50 → 0,86 (nadal bez zdania, że pamięć nie zależy od rozmiaru
pliku — to realny brak), 045256 0,50 → 0,57.

#### `stat-hard-6-przedzial` — wybór złej litery nagradzany wzmianką

Model **wybrał (A)** i napisał „Interpretacja B jest częściowo poprawna, ale
myląca" — i dostawał 1/3 punktu, bo grupa `„b jest poprawna"` trafiała w to
zdanie. Litera stoi w odpowiedzi także wtedy, gdy model ją odrzuca.

Prompt wymaga teraz **litery w pierwszej linii**, a bramka `_wybor_litery()`
czyta **deklarację z początku**, nie wzmiankę: sama litera, litera w markdownie,
albo czasownik wyboru bez przeczenia i bez „częściowo/ale".

Wynik: oba modele 0,33 → **0,00** (wybrały (A), poprawna jest (B)).

**Trzy pułapki złapane pomiarami:**

- `_norm()` **spłaszcza nowe linie** — „B\n\n(B) jest poprawna" dawało początek
  „b (b) jest…" i deklaracja w pierwszej linii ginęła. Pierwszą linię bierzemy
  z surowego tekstu. Ta sama pułapka co w bramce YAML (B.2t).
- Referencja owijana w blok kodu (```` ```text ````) miała jako pierwszą linię
  „```text" — płot musi być pominięty. Wyłapał to `test_reference_answers_score_high`.
- `**B**` w markdownie: `_norm()` zostawia gwiazdki, więc `\bB\b` ich nie widzi.
  Osobny wzorzec. Wyłapał to `test_wybranie_b_daje_pelny_punkt` z B.2q.

#### Czego audyt NIE potwierdził

`json-h-null-a-brak-klucza`, `windbg-h-watki-zakleszczenie`, `gcp-v-prywatne-polaczenie`
i inne zgłoszenia z listy „A/B zmieniające zaliczenie" sprawdziłem ręcznie —
w każdym przypadku odpowiedź była merytorycznie dobra (albo zła z innego powodu
niż wskazany), a zgłoszenie wynikało z heurystyki audytu, nie z wady kryteriów.
**Audyt jest narzędziem do przeglądu, nie listą zadań do wykonania.**

### Weryfikacja obustronna

| test | z wadą | po naprawie |
|---|---|---|
| `test_wybrana_litera_i_wybrany_mechanizm_decyduje_o_punkcie` | **failed** (A→0,67; csv→0,67) | passed |
| `test_reference_answers_score_high` | **failed** (owinięta referencja 0,0) | passed |
| `test_wybranie_b_daje_pelny_punkt` | **failed** (`**B**` → 0,0) | passed |

Obie wady cofnięte osobno; dwa ostatnie testy są **starsze** (B.2q) i to one
wskazały luki w nowej bramce.

### B.2y. Audyt FP — czego NIE naprawiono i dlaczego

Druga porcja audytu (89 „B zmieniających zaliczenie" w 123120, 54 w 045256)
po rozłożeniu na kody okazała się **w większości szumem heurystyki**. To wynik
ważny sam w sobie, więc zapisuję go razem z powodami odrzucenia.

| kod | zgłoszeń | co naprawdę pokazuje | decyzja |
|---|---|---|---|
| B1 | 23 | `log` trafia w „logika", `pęt` w „pętle" | **1 realny** (webforms), reszta to wyrazy pokrewne |
| B3 | 25 | grupa „kontrol" trafiona przez „test" | szum: „test" JEST poprawnym słowem tej grupy |
| B4 | 29 | `ostrzeżen` w „nie będzie wydawał ostrzeżeń" | szum: zadanie pyta „co się stanie", zaprzeczenie jest odpowiedzią |
| B5 | 10 | synonim przepisany z pytania | szum: w tych zadaniach pytanie NIE podaje odpowiedzi |
| B6 | 6 | `oczekiwan` w „nieoczekiwanych" | szum: „nieoczekiwane" to nie to samo co „oczekiwane", ale kontekst zdania i tak mówi prawdę |
| B7 | 8 | `ini` w „inicjalizacja" | szum: ta sama rodzina znaczeniowa |
| B8 | 9 | grupa trafiona przez nazwanie elementu z pytania | szum: te zadania proszą o wskazanie elementu |

#### Próba naprawy systemowej — ODRZUCONA

Największa pokusa: dodać do `trafienie()` **granicę wyrazu** globalnie, żeby
`log` nie trafiało w „logika". Napisałem to, przetestowałem na 16 przypadkach
(brzmiało dobrze) i **puściłem na rejestr**:

```
przed:  0 zadań z referencją < 1.00
po:   206 zadań z referencją < 1.00
```

Wzorce w tym rejestrze są **rdzeniami odmiany** (`klucz`, `wersj`, `pamięc`,
`ostrzeżen`) — granica wyrazu wymagałaby listy wszystkich polskich końcówek,
a każda lista jest dziurawa. Zmiana wycofana w całości; `static_eval.py` wrócił
do stanu z B.2r. **Reguła: zmiana w `trafienie()` musi przejść cały rejestr,
nie 16 przypadków.**

#### Jedyna realna poprawka

`webforms-u-wydajnosc-strony`, grupa „pomiar": `["pomiar", "zmierz", "profil",
"czas", "log", "diagnostyk"]`. `log` trafiało w „Monitoruj **query logs**",
czyli w diagnostykę bazy — bez ani jednego pomiaru czasu. Grupa wymaga teraz
POMIARU (`pomiar`, `zmierz`, `profil`, `czas`, `diagnostyk`); „log" usunięty.

Zmierzone po zmianie: odpowiedź bez pomiaru („Monitoruj query logs i analizuj
powolne zapytania") traci tę grupę; odpowiedź z pomiarem („zmierz czas
odpowiedzi, profiluj zapytania") ją zachowuje. Wynik dla 123120 bez zmian
(0,80 — odpowiedź i tak nie mówi o mierzeniu czasu, więc kara była zasłużona),
ale **w przyszłych przebiegach** grupa nie da punktu odpowiedzi bez pomiaru.

**Pułapka przy wycofywaniu:** pierwsza wersja poprawki została cofnięta przez
mój własny skrypt sprzątający i przez chwilę myślałem, że jest na miejscu
(manifest się nie zmienił — słuszny sygnał). Dopiero sprawdzenie `requirements[0]`
pokazało stan faktyczny. Po ponownym zastosowaniu: manifest `ts-ccac295ef84c`,
1 × RUBRIC.

#### Sprawdzone i uznane za poprawne

- `pl-u-interpunkcja-przecinek` (0,83): brak „zawsze" to zbieg okoliczności —
  odpowiedź jest **merytorycznie błędna** (twierdzi, że „Wolę kawę **lub**
  herbatę" wymaga przecinka). Kara zasłużona.
- `vec-u-objętość` (0,83): brak grupy „liniowo niezależne" — odpowiedź nie
  używa tego argumentu. Zasłużone.
- `stat-hard-6-przedzial`: audyt nadal zgłasza FN, ale teraz **poprawnie** —
  odpowiedzi wybrały (A), więc 0,00 jest werdyktem, nie błędem.

### B.2z. Pełny punkt za zgadywanie — `log-sprzecznosc-klamcy`

Audyt zgłosił to zadanie w kategorii „tanie punkty" (C), a nie jako fałszywy
pozytyw — i miał rację, choć z innego powodu, niż sam wskazywał.

```
Prompt:    … Kim są A i B? Odpowiedz w formacie: A=<Rycerz|Łotr>, B=<Rycerz|Łotr>.
Odpowiedź: A=Rycerz, B=Łotr          ← 16 znaków
Ocena:     1,00                       ← pełny punkt na poziomie 4
```

Grupy sprawdzały **tylko wynik** (`a=rycerz`, `b=lotr`). Przy dwóch możliwych
przypisaniach taki wynik da się trafić zgadując, a odpowiedź z pełnym
rozumowaniem i bez niego wyglądała identycznie. Zadanie uczyło strzelania.

**To nie był fałszywy negatyw — była to za niska poprzeczka.** Trzy FN-y
zgłoszone w tym samym audycie sprawdziłem osobno (`csv-v-naglowek-bez-naglowka`,
`cs-u-wydajnosc-alokacji`, `docker-v-siec-kontenerow`): w dwóch z nich
poszukiwane słowa (`schema`, `LOH`, `host.docker.internal`) **w ogóle nie
występują** w odpowiedziach. Zweryfikowane `grep`-em po treści. To szum audytu.

#### Poprawka

Prompt wymaga teraz uzasadnienia („co wynika ze zdania A i co ze zdania B"),
a dwie nowe grupy sprawdzają, że rozumowanie faktycznie jest w odpowiedzi.
**Kara bez zmiany promptu byłaby niesprawiedliwa** — poprzedni prompt prosił
tylko o format, więc „A=Rycerz, B=Łotr" było odpowiedzią zgodną z poleceniem.
Zmiana promptu i grup to jedna poprawka, nie dwie.

| odpowiedź | przed | po |
|---|---|---|
| `A=Rycerz, B=Łotr` (16 znaków) | **1,00** | **0,50** |
| wynik + sprawdzenie obu zdań | 1,00 | 1,00 |
| zły wynik z uzasadnieniem | 0,25 | 0,25 |

Pół punktu, nie zero: poprawny wynik na poziomie 4 to nie „nic", ale bez
rozumowania nie ma połowy zadania. Próg 2/3 tego nie przepuszcza.

#### To samo w `log-rycerze-trzy`

Ten sam wzorzec, trzy osoby. Skan „pierwsze zdanie `expect` daje pełny punkt"
pokazał, że i tutaj `A=Rycerz, B=Łotr, C=Łotr` (24 znaki) dawało 1,00.
Naprawione spójnie: prompt wymaga sprawdzenia zdań A, B i C, dwie nowe grupy
pilnują, że rozumowanie jest w odpowiedzi.

**Uwaga o skanie:** zgłosił 59 zadań na poziomie ≥4, ale **większość to
fałszywe alarmy**. Zadania matematyczne proszą wprost o wynik („Format:
`Odległość: <liczba> m`", „Podaj wynik jako ułamek dziesiętny") — odpowiedź
`100 m` czy `1` jest **zgodna z poleceniem** i karać jej nie wolno. Poprawiać
wolno tylko te, które każą uzasadniać. Sprawdzone: `mat-pulapka-przelicznik`,
`mat-hard-4-srednia-harmoniczna`, `stat-hard-1-bayes-medyczny`,
`mat-vhard-3-szeregi` — wszystkie proszą o sam wynik, wszystkie zostawione.

**Wpływ:** oba modele odpowiedziały na `log-rycerze-trzy` ŹLE (123120 wybrał
A=Łotr, 045256 napisał „C=Rycer" z literówką), więc poprawka nie zmienia
wyników tych przebiegów — zamyka dziurę na przyszłość.

### Weryfikacja obustronna

| test | z wadą | po naprawie |
|---|---|---|
| `test_wyspa_klamcow_wymaga_rozumowania_nie_zgadywania` | **failed** (1,00 za 16 znaków) | passed (0,50 / 1,00 / 0,25) |
| `test_zagadki_rycerzy_wymagaja_sprawdzenia_zdan` | **failed** (oba → 1,00) | passed |

### Bramki po B.2z

```
pytest    300 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  CONTENT 0c2f9f8cc42a4cb0 | RUBRIC 35279a3d238cb82c | ZESTAW ts-f57095ed180d
zmiana    3 zadania × RUBRIC | 2 × CONTENT (log-sprzecznosc, log-rycerze-trzy)
```

### Bramki po B.2y

```
pytest    282 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  ZESTAW ts-ccac295ef84c — 1 × RUBRIC (webforms-u-wydajnosc-strony)
```

### Bramki po B.2x

```
pytest    281 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  CONTENT 88ebede2a3033684 | RUBRIC da5a38548d7a9a2e | ZESTAW ts-b4730a477d9c
zmiana    2 zadania × RUBRIC (grupy) | 1 zadanie × CONTENT (prompt)
```

### Bramki po B.2w

```
pytest    280 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  CONTENT 1d86ff472cad847a | RUBRIC cbdadd8e0b51ec16 | ZESTAW ts-f54350fd21f2
zmiana    1 zadanie × RUBRIC i × CONTENT (prompt + grupy → ewaluator)
```

### Bramki po B.2v

```
pytest    279 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  CONTENT a8e6297e296a8de9 | RUBRIC 4443166419f6b1a4 | ZESTAW ts-953570019b95
zmiana    1 zadanie × RUBRIC i × CONTENT (prompt + grupy → ewaluator)
```

### Bramki po B.2u

```
pytest    278 passed
validate  1786/1786 OK | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek
manifest  bez zmian — formatowanie nie dotyka treści ani kryteriów
```

### Bramki po B.2t

```
pytest    277 passed
validate  1786/1786 OK | problemy: 0 | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek | problemy: 0
manifest  CONTENT 7b7543f7bafc53b6 | RUBRIC 1d1f3e29622cc550 | ZESTAW ts-b7f868ae60af
zmiana    2 zadania × RUBRIC i × CONTENT (przeformułowane prompty)
```

| przebieg | przed B.2t | po B.2t | z tego B.2t |
|---|---|---|---|
| 123120 | 29,43% | **29,51%** | `wiedza` 1,00 → 0,60 |
| 045256 | 28,55% | **28,84%** | `wiedza` 1,00 → 0,60 |

### Bramki po B.2s

```
pytest    275 passed
validate  1786/1786 OK | problemy: 0 | fałszywe punkty: 0 | punkt z promptu: 0
audit     1786/1786 czystych | 9354 próbek | problemy: 0
manifest  CONTENT d5cca9ed1bf1f8c4 | RUBRIC e826714448a8d825 | ZESTAW ts-88cc4a0354a7
zmiana    3 zadania × RUBRIC (żadna treść nie zmieniona)
```

### Wpływ na wynik

| przebieg | przed B.2s | po B.2s | z tego B.2s |
|---|---|---|---|
| 123120 | 29,43% | **29,58%** | +1,00 i −0,50 na dwóch zadaniach |
| 045256 | 28,55% | **28,92%** | −0,25 i −0,50 na dwóch zadaniach |

Oba spadki to **naprawa fałszywych pozytywów**: 045256 w `mvvm` opowiada o x+y=z,
a w `vb-h` twierdzi, że „zmiana elementów wewnątrz metody **nie wpłynie** na
oryginalną kolekcję" — czyli odwrotnie niż jest.

### Bramki po B.2r

```
pytest    272 passed
validate  1786/1786 OK | problemy: 0 | fałszywe punkty: 0
audit     1786/1786 czystych | 9354 próbek | problemy: 0
manifest  CONTENT d5cca9ed1bf1f8c4 | RUBRIC 55de87e225462ba6 | ZESTAW ts-87167a6cca2b
zmiana    6 zadań: 6 × RUBRIC, 1 × CONTENT (dane-pulapka-mediana — max_tokens)
```


## C. Bramki po zmianach

Wszystkie przeszły po ostatnich poprawkach (`extract_code`, trzy limity,
wzorzec `mat-procent-skladany-lata`, bramka wywołań narzędzi, `_is_refusal`,
fallback sprzętu, **siedem poprawek współbieżności z B.2g**, **wersjonowanie
zestawu B.2k–B.2k4**, pomiar ucieczki z B.2m — tam poprawka została
wycofana, więc bramki muszą być identyczne jak przed nią — oraz **B.2p, B.2q
i B.2r**):

```
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1786/1786 czystych, 0 z problemami, 9354 próbki
pytest:          319 passed
E2E pozytywny:   2949.287 / 2949.287 = 100.0%, bez pełnego punktu 0/1786
E2E negatywne:   0/3/4/5 → 0.000%, zadania z punktem 0
doctor:          1786/76 zadań
```

### Czego bramki pilnują

| bramka | co wykrywa |
|---|---|
| `validate_tasks` | zadanie bez wzorca, fałszywy punkt, wynik podany w prompcie |
| `audit_answers` | **podmiana wyniku nie zbija oceny** — ewaluator bez zębów |
| `pytest` | regresje ewaluatorów i parserów (`numbers`, `extract_code`, cap) |
| E2E pozytywny | czy wzorzec każdego zadania dostaje komplet punktów |
| E2E negatywny | czy śmieciowa odpowiedź nie dostaje niczego |

**Czego bramki NIE wykryły** (i musiał to zrobić ręczny audyt archiwalnych
odpowiedzi):

| problem | dlaczego bramki go nie widziały |
|---|---|
| `mat-procent-skladany-lata` — wzorzec z powtórzonym wynikiem | `validate_tasks` sprawdza wzorzec na obecność wyniku, nie na **podmianę**; potrzebny audyt mutacyjny |
| `mat-logarytm` — wywołanie narzędzia udające wynik | wzorzec nie zawiera JSON-a wywołania, więc E2E go nie testuje; fałszywy punkt wyszedł dopiero na realnej odpowiedzi modelu |
| `_is_refusal` odrzucający samotną cyfrę | dotyczy odpowiedzi **krótszej** niż wzorzec — audyt próbkami tego nie trafia |
| 87 halucynowanych wywołań narzędzi | to zachowanie modelu, nie błąd zadania — żadna bramka katalogu tego nie widzi |
| kolejność rekordów zależna od czasu odpowiedzi (B.2g pkt 4) | `test_parallel_mode_preserves_order` sprawdzał **obecność martwej pętli** w źródle, więc pilnował kodu, który nic nie robił — zielony test na błędzie |
| anulowane zadania jako „błędy modelu” (B.2g pkt 1) | żaden test nie wywoływał `cancel()`; potrzebny serwer zwracający błędy |
| podwójna detekcja serwera (B.2g pkt 3) | testy szły jednym wątkiem, więc leniwa inicjalizacja nigdy nie miała okna wyścigu |
| `_lazy_re()` zwracające `None` (B.2g pkt 5) | wyścig w leniwej inicjalizacji jest probabilistyczny — potrzebny wymuszony `Barrier` i `setswitchinterval` |
| sonda `unshare` w każdym wątku (B.2g pkt 6) | brak testu wielowątkowego; pojedynczy wątek zawsze robił jedną sondę |
| ETA zdejmująca zły koszt (B.2g pkt 7) | testy ETA sprawdzały monotoniczność, nie **skład** listy „zostało”; przy pierwszych 4 zadaniach koszty są niemal równe, więc błąd maskował się sam |
| ranking nagradzający przerwany przebieg (B.2h) | żaden test nie tworzył modelu z niepełnym pokryciem; oba realne przebiegi miały 99,8%, więc błąd nie miał okazji wystąpić |
| `resume` zerujące pokrycie (B.2i) | testy `resume` sprawdzały liczbę scalonych zadań i `pct`, nie mianownik pokrycia |
| raport odpowiedzi: pominięte jako „błędne” (B.2j) | testy `_verdict` nie istniały; `quality.py` miał poprawne liczniki, ale raport ich nie czytał |
| `reset_context` w wątkach (B.2g2) | testy równoległe używały serwera, który nie implementuje `/slots` — reset kończył się natychmiast, więc nie było czego psuć |
| `--jobs 1` ignorowane (B.2g3) | wszystkie testy podawały `--jobs` przez `run_quality`, nie przez parser CLI — warunek w `cmd_run` nie był w ogóle dotykany |
| brak `tools/pg/node_modules` wywalał 3 testy **i 8 zadań w `audit_answers`** | `node_modules` jest wykluczony ze snapshotów — po odtworzeniu środowiska trzeba `npm install` w `tools/pg`. Obraz jest mylący: `audit_answers` raportuje wtedy „8 z problemami”, co wygląda na regresję oceniania, a jest brakiem pakietu. Sprawdzić `node`/`PGlite` w treści problemu, zanim zacznie się szukać błędu w kodzie |
| brak wersji zestawu pytań (B.2k) | `meta.version` to wersja **harnessu**; zestaw nie miał żadnego znacznika, a oba pliki mają identyczne `1.0.0` przy 1455 i 1786 zadaniach. Żadna bramka nie porównuje dwóch przebiegów — a bez tego porównanie 0,8 vs 4,7 pkt proc. wygląda tak samo |
| błąd ewaluatora jako zero modelu (B.2k2) | `audit_answers` karmi oceniacz **własnymi** próbkami, więc nigdy nie widzi wyjątku `preexec_fn`; bramki nie sprawdzały, co `_evaluate` robi, gdy oceniacz **rzuca** |
| różne tryby przebiegu przy porównaniu modeli (B.2o) | żadna bramka nie czytała `concurrency` z dwóch plików naraz; raport pokazywał tylko `Harness: localbench 1.0.0` — identyczny w obu, więc dwa różne tryby wyglądały tak samo |
| ucieczka przez dopasowanie w środku wyrazu (B.2m) | wzorce są stawiane tak, by rdzeń łapał odmianę — więc „trafienie w środku” jest tam **funkcją, nie błędem**; żadna bramka nie odróżni `chunk`→`chunking` (chciane) od `tekst`→`kontekst` (przypadek) |

Wniosek: bramki pilnują **katalogu zadań**, a nie **zgodności katalogu
z realnymi odpowiedziami modelu**. Do tego drugiego potrzebny jest audyt
archiwalnego JSON-a po każdej zmianie ewaluatorów.

**`audit_answers` znalazł realną dziurę**, której nie widział `validate_tasks`:
w `mat-procent-skladany-lata` wzorzec zawierał wynik dwa razy („11 576” i
„11576,25”); podmiana drugiego na 999 zostawiała pierwszą poprawną, więc ocena
zostawała 1.00. Audyt nie potrafił odróżnić odpowiedzi poprawnej od zepsutej.
Naprawa: jedna postać liczby w wzorcu + test
`test_wzorzec_nie_powtarza_wyniku_w_dwoch_postaciach`.

## D. Pliki zmienione

**Silnik:** `autobench.py` (brakujący `import subprocess`), `cli.py`,
`native.py`, `report.py` (nagłówki sekcji 3, tokeny, sekcja 7, format 4.0),
`runner.py` (metryki sprzętu + trzeci poziom fallbacku CPU/RAM: rejestr
i `GlobalMemoryStatusEx`), `quality.py` (metryki + log na bieżąco w trybie
równoległym + `except CancelledError` → `aborted_tasks` + sortowanie rekordów
po numerze zadania, usunięcie martwej pętli), `client.py` (sesje HTTP per wątek,
jedna detekcja serwera pod lockiem w `_tryb_v0()`/`_rodzaj_serwera()`),
`tasks/_ext.py` (wzorce `re` w jednej niezmiennej krotce pod lockiem),
`sandbox.py` (sonda `unshare` raz, pod lockiem), `plan.py` (ETA zdejmuje
koszt po wartości, nie po pozycji), `quality.py` + `report.py`
(`coverage_pct`/`expected_tasks`, ranking i werdykt pomijają przebiegi
z pokryciem < 90%, kolumna „Pokrycie”), `cli.py` (`resume` przenosi
`expected_tasks`/`aborted_tasks`, bez podwójnego liczenia),
`answers_report.py` (werdykt rozróżnia pominięcie/błąd serwera/porażkę,
tabela zbiorcza pokazuje `—` zamiast `0.00`), `cli.py` (`--jobs`
z `default=None` + walidacja >= 1), `config.py`
(`max_tokens_cap` 1024 → 2400 w 3 miejscach), `util.py`.

**Ewaluatory:** `tasks/_ext.py` (granica liczby `(?![.,]\d*[1-9])`,
`_re_liczba` + `_w_tolerancji`, `_limits_kwargs`, bramka wywołań narzędzi,
`_is_refusal` przepuszczający samotną cyfrę — 6 poprawek),
`tasks/_uzupelnienia.py` (`solution` dla `mat-procent-skladany-lata`),
`tasks/adversarial.py` (synonimy grupy 2), `tasks/edge_cases.py`
(`edge-schody` — parter to poziom 0), `tasks/math_ext.py` (wzorzec
`mat-procent-skladany-lata`), `tasks/physics_tasks.py`, `tasks/core.py`,
`tasks/data_tasks.py`, `tasks/hard_reasoning.py`, `tasks/__init__.py`.

**Limity `max_tokens` — podniesione w 3 zadaniach, nie w 143:**

| plik | zadanie | było → jest |
|---|---|---:|
| `tasks/coding.py` | `kod-lru` | 2100 → 2400 |
| `tasks/dotnet_arch_bi.py` | `androidsdk-gradle` | 1050 → 1800 |
| `tasks/etap28_5.py` | `xml-u-mieszany-model` | 1250 → 2000 |

Pliki `tasks/etap*.py` **nie mają** podniesionych limitów — podwyżki z
`popraw_limity.py` (105 zadań, ×2, zaokrąglenie do 50) zostały cofnięte, bo
analiza 143 przycięć wykazała, że w 140 przypadkach limit nie był przyczyną
(stratą). Wracanie do nich bez nowego dowodu nie jest uzasadnione.

**Testy:** `tests/test_localbench.py` — 284 testów (było 185 na początku
przeglądu). Nowe: cap `max_tokens`, `extract_code` dla niezamkniętego bloku,
limit `kod-lru`, wzorzec bez powtórzonego wyniku, oraz cztery testy
współbieżności (B.2g): `test_detekcja_serwera_raz_na_klienta_przy_wielu_watkach`,
`test_sesja_http_jest_per_watek`,
`test_przerwanie_nie_liczy_anulowanych_jako_bledy_modelu`,
`test_kolejnosc_rekordow_nie_zalezy_od_czasu_odpowiedzi`, oraz trzy kolejne
z drugiej fazy audytu: `test_wzorce_re_nie_zwracaja_none_przy_wielu_watkach`,
`test_sonda_sandboxa_wykonywana_raz_przy_wielu_watkach`,
`test_eta_usuwa_koszt_ukonczonego_zadania_nie_pierwszego`,
`test_niepelne_pokrycie_nie_wygrywa_rankingu`,
`test_resume_zachowuje_pokrycie_i_nie_wypuszcza_przerwanego_modelu`,
`test_raport_odpowiedzi_nie_liczy_pominietych_jako_bledne`,
`test_tryb_rownolegly_nie_czysci_kontekstu_serwera`,
`test_jobs_jawne_zero_jedynki_wygrywa_z_konfiguracja`.
Wszystkie dwanaście zweryfikowane **w obie strony** (czerwone bez poprawki,
zielone z poprawką). `test_parallel_mode_preserves_order` przepisany — jego
poprzednia wersja wymagała obecności martwego kodu w źródle.

**Skrypty pomocnicze** (w `tools/etap35_data/`, nie są częścią pakietu):
`naprawy_review.py` (wykonany), `popraw_limity.py` (**wykonany, efekt
cofnięty**), `test_nazwy.py`, `test_review.py`, `test_ocena.py` (jednorazowy).

**Analiza porównawcza (B.2o):** `localbench/report.py` — `_tryb_przebiegu()`
dopisuje wiersz `**Tryb przebiegu:**` (sekwencyjnie / `--jobs N` / ostrzeżenie
przy różnych trybach między modelami); `localbench/tasks_version.py` i
`tools/tasks_version.py` — `--runs` porównuje `concurrency` i ostrzega, gdy
przebiegi biegły w różnych warunkach.

**Ucieczka oceny (B.2m, B.2n):** nowy `tools/audit_klucze.py` (swoistość
słów-kluczy: śmieć / obce zadania / czy wystarcza na próg, raport
`results/klucze.json`), `tests/fixtures/odpowiedzi-proba.json` (próbka
1785 realnych odpowiedzi do bramki przepchnięć); `localbench/tasks/python_yaml.py`, `etap28_7.py`,
`etap28_8.py`, `etap34_h.py`, `etap28_2.py` — usunięte klucze
`tekst`, `i`, `n`, `on` (5 wystąpień w 5 zadaniach). **W `static_eval.py`
i `tasks/_ext.py` nic nie zmieniono** — poprawka mechanizmu została zmierzona
i wycofana (B.2m), pomiar w `results/ucieczka-pomiar.json`.

**Wersjonowanie zestawu (B.2k–B.2k3):**
`localbench/tasks_version.py` — **rdzeń** (manifest `CONTENT`/`RUBRIC`/`SET`,
`--compare`/`--runs`/`--check`, wykrywanie rozjazdu); musi być w pakiecie,
bo korzysta z niego `runner` przy każdym przebiegu (B.2k3).
`tools/tasks_version.py` — cienka nakładka CLI na ten moduł;
`localbench/runner.py` — `_task_set_version()` dopisuje do `meta`
`tasks_set_label`, `tasks_count`, `tasks_content_hash`, `tasks_rubric_hash`;
awaria wersjonowania jest głośna (stderr), nie cicha;
`localbench/report.py` — wiersz `**Zestaw pytań:**` + ostrzeżenie o rozjeździe;
`localbench/cli.py` — `_odswiez_wersje_zestawu()` w `resume` i `merge`
(świeże skróty + `meta.tasks_drift`);
`localbench/quality.py` — `except Exception` w `_evaluate` rzuca
`LLMError("INFRASTRUKTURA: ...")` zamiast zwracać `0.0`;
`tests/test_localbench.py` — `test_blad_ewaluatora_to_pominiecie_nie_zero_modelu`.
Manifest bieżącego zestawu: `results/tasks-manifest.json` (`ts-34cf01364298`).

---

## B.3 — dyrektywa językowa na początku każdego promptu

**Zlecenie:** „na początku każdego promptu trzeba poprosić model, w jakim języku (polski / angielski / inny język programowania) ma wygenerować odpowiedź — chińskie modele bez tego mówią mieszaniną języków".

### Co zrobiono

Dyrektywa jest doklejana w **warstwie transportowej**, nie w treści zadania:

```python
# localbench/tasks/__init__.py
def build_user_prompt(task) -> str:
    d = language_directive(task)
    return f"{d}\n{task.prompt}" if d else task.prompt
```

`language_directive(task)` buduje tekst z dwóch kawałków:

| element | źródło | przykład |
|---|---|---|
| przyimek + odmiana | `task.lang` → `_PRZYMIOT` | `pl` → „po polsku", `en` → „po angielsku" |
| język programowania | `task.kind` → `_KOD_JEZYK` | `python`, `sql`, `cs` → „C#", `tf` → „Terraform-HCL" |

Pokrycie: **1764 / 1786** zadań. Bez dyrektywy zostaje 22 zadania z domeny `instrukcje` — dyrektywa zdradzałaby tam oczekiwaną odpowiedź (zadanie `instr-priorytet` brzmi „Instrukcja A: odpowiedz po angielsku").

### Dwie wady zmierzone i naprawione PRZED oddaniem

**(1) Dyrektywa jako źródło punktów.** Model przepisuje znacznik `[Język: …]` na początek odpowiedzi. Zawarte w nim słowa („polsku", „kod", „odpowiedź") trafiały grupy kryteriów: **5 zadań dawało 0,25 punktu za samo przepisanie polecenia**. W `rx()` było gorzej — gdy w odpowiedzi nie ma bloku ```` ```regex ````, ewaluator bierze **pierwszą linię** jako wzorzec; `[Język: odpowiedź po polsku.]` kompiluje się jako wyrażenie regularne (klasa znaków) i jako „wzorzec" dawało **0,75**.

Naprawa jest **jedna, w miejscu wspólnym**: `_evaluate()` odsiewa linie zaczynające się od `[Język:` zanim tekst trafi do ewaluatora (i to samo robi `rx()` na wypadek wywołania bezpośredniego). Po naprawie: **0 zadań** daje punkt za dyrektywę, **0 referencji** spadło poniżej 1,00.

Test: `test_przepisana_dyrektywa_jezykowa_nie_daje_punktu` — w obie strony (bez odsiewania: `ml-v-prog-decyzyjny: sama dyrektywa daje 0.25`; z odsiewaniem: PASS).

**(2) Języka programowania nie wolno brać z `domain`.** Pierwszy prototyp mapował `domain` → język i dawał „kod w Dane", „kod w Debug", „kod w Kod". Poprawnym źródłem jest `kind`. Odmiana też musiała być dopełniaczowa: **„po polsku", nie „po polski"**.

### Dlaczego BEZ bumpu manifestu

Dyrektywa nie dotyka `task.prompt`, więc CONTENT i RUBRIC się nie zmieniają. Sprawdzone twardo: manifest policzony z cofniętą wysyłką (`task.prompt` zamiast `build_user_prompt(task)`) daje **ten sam** `ts-f57095ed180d`. To poprawna sytuacja — zmienia się sposób *wysyłki*, nie *kryteria oceny*. Gdyby dyrektywę dokleić do `task.prompt`, hashe by się rozjechały i audyt promptów zacząłby widzieć w promptach słowa, których autor nie napisał.

### Efekt uboczny: trzy ukryte błędy importu

Praca nad B.3 ujawniła, że `get_task` nie istniał w module zadań, a `get_tasks` nie był importowany w `quality.py` — oba wykryte przez istniejące testy (`test_wszystkie_nazwy_w_funkcjach_sa_zdefiniowane`, `test_tryb_rownolegly_*`).

### Wynik

```
pytest        300 passed (217,84 s)
validate      1786/1786 OK, punkt z promptu: 0, fałszywe punkty: 0
audit         1786/1786 czystych (9354 próbki)
manifest      ts-f57095ed180d (bez zmian)
```

---

## B.4 — audyt odporności: awaria ewaluatora ≠ wina modelu ≠ wina środowiska

Etap szukania błędów w kodzie (bez zmian kryteriów — manifest `ts-f57095ed180d` bez ruchu).

### (1) Odpowiedź modelu, która wywala ewaluator, dawała POMINIĘCIE zamiast 0

**Objaw.** `basic-regex-cyfry` na odpowiedzi `"(" * 900` rzucał `RecursionError` z parsera CPythona (`_re.compile`). `_evaluate` opakowywał **każdy** wyjątek ewaluatora w `LLMError("INFRASTRUKTURA: błąd ewaluatora…")`, rekord dostawał `error=True` + `_infra="toolchain"` i **wypadał z mianownika**.

**Skutek.** Model, który sypie nawiasami zamiast wzorca, dostawał zadanie *nieocenione* — karę mniejszą niż model, który odpowiada źle, ale „ładnie”. To odwrotność intencji: patologia powinna dać 0,00.

**Przyczyna.** Rozróżnienie „wina środowiska / wina modelu” było zrobione dla **jednego** przypadku (`preexec_fn is not supported on Windows` — błąd harnessu, słusznie pomijany), ale zastosowane do **wszystkich** wyjątków.

**Naprawa — dwa poziomy:**
- `_digits()` łapie `RecursionError` u siebie: `0.0, "wzorzec zbyt głęboko zagnieżdżony (parser padł)"`.
- `_evaluate()` rozdziela: `RecursionError`/`MemoryError` → **0,00 i rekord wchodzi do mianownika**; pozostałe wyjątki → nadal `INFRASTRUKTURA` (pominięcie).

Test `test_patologiczna_odpowiedz_daje_zero_a_nie_pominiecie` sprawdza **trzy** strony: patologia → 0,00; `RecursionError`/`MemoryError` z dowolnego ewaluatora → 0,00; `RuntimeError` z harnessu → nadal POMINIĘTO. Wada przywrócona → FAIL z `INFRASTRUKTURA: błąd ewaluatora: RecursionError`.

### (2) `summarize()` padał na niekompletnym rekordzie — `KeyError`

`rec["domain"]` i `rec["difficulty"]` brane bez zabezpieczenia w **dwóch** miejscach (`by_domain`/`by_difficulty` oraz `_group_pct`). Rekord bez choćby jednego pola kładł CAŁE podsumowanie modelu — traciło się wynik wszystkich zadań, nie jednego. Dotyczy plików sprzed zmian formatu i pisanych ręcznie. Wszystkie trzy miejsca na `.get()`. Test `test_podsumowanie_znosi_niekompletne_rekordy` (wada → `KeyError: 'difficulty'`).

### (3) Inne sprawdzone ścieżki

| obszar | wynik audytu |
|---|---|
| rejestr zadań (AST 94 modułów) | 1786 zdefiniowanych = 1786 w rejestrze, **0 duplikatów** |
| `localbench/tasks.py` (plik obok pakietu) | **martwy kod** — przesłonięty przez `tasks/`; 2 klucze (`wiedza-dat`, `kod-bugfix`) istnieją tylko tam, reszta to kopie |
| fuzz ewaluatorów (12 próbek × 1786 zadań) | 1 wyjątek — opisany w (1), naprawiony |
| ścieżka wykonawcza (8 patologii × 12 zadań) | **0 awarii**: pętla nieskończona, `sys.exit`, 10 MB wyjścia, 1 GB RAM, fork-bomba, usuwanie plików, sieć |
| `report.write_markdown` (9 wariantów niekompletnych danych) | **0 awarii** |
| klient HTTP — `.json()` bez `try` | 1 realne miejsce (`_completion_raw`), naprawione; resztę fałszywie zgłaszał skan (są w `try`) |

### Wynik

```
pytest        300 passed (297,15 s)
validate      1786/1786 OK, punkt z promptu: 0, fałszywe punkty: 0
audit         1786/1786 (9354)
manifest      ts-f57095ed180d — BEZ ZMIAN (żadne kryterium nie ruszone)
```

### (4) `doctor` podawał liczbę, do której jego własna lista nie pasowała

**Objaw.** `localbench doctor`:

```
Ocena statyczna, brak toolchaina (681 zadań): android, androidsdk, azure, docker, …
```

Po dwukropku było **24 dziedziny**, a one mają razem **435** zadań. Nagłówek mówił 681.

**Przyczyna.** `n_static = sum(s for s, _ in per_dom.values())` liczyło **wszystkie** zadania z tagiem `statyczna` (54 dziedziny), a `pelne` zawierało tylko dziedziny, gdzie `s == n` (wszystkie zadania statyczne). Brakujące **246** zadań statycznych z 30 dziedzin **mieszanych** nie było wymienione nigdzie — czytelnik nie miał jak się domyślić, gdzie zniknęło 246 zadań.

**Naprawa.** Nagłówek podaje liczbę i długość **tej samej** listy; dziedziny mieszane mają osobny wiersz z „ile z ilu zadań jest statycznych"; na końcu suma, która się domyka:

```
Ocena statyczna, brak toolchaina — dziedziny CAŁKOWICIE statyczne (435 zadań w 24): …
   częściowo statyczne (246 z 751 zadań w 30 dziedzinach): …
   razem statycznych: 681 z 1786 zadań (38.1%).
```

435 + 246 = 681. Test `test_doctor_liczba_zadan_statycznych_odpowiada_liscie` — pierwsza wersja testu **przechodziła mimo wady** (sprawdzała nagłówek tylko „jeśli jest"), więc wzmocniona wymaga nagłówka, zgodności obu liczb i braku starego tekstu.

### (5) `merge` i `resume` wywalały się tracebackiem na uszkodzonym pliku

Pięć różnych awarii, wszystkie w ścieżce czytania plików wyników:

| plik | wcześniej | teraz |
|---|---|---|
| pusty / urwany JSON | `JSONDecodeError: Expecting value: line 1 column 1` — **bez nazwy pliku** | `BŁĄD: <ścieżka> nie jest poprawnym JSON-em: …`, `rc=2` |
| `"models": "tekst"` | `AttributeError: 'str' object has no attribute 'get'` | `BŁĄD: <ścieżka>: 'models' ma typ str, oczekiwano listy` |
| rekord bez `key` (`resume`) | `KeyError: 'key'` — całe scalanie przepadało | rekord pomijany: `UWAGA: <plik>: rekord bez 'key' pominięty` |
| nieobiektowy root | `AttributeError` | `BŁĄD: <ścieżka> zawiera str, oczekiwano obiektu` |
| nieczytelny plik | `OSError` | `BŁĄD: nie mogę odczytać <ścieżka>: …` |

Kluczowe w komunikacie jest **wskazanie pliku**: przy scalaniu kilku przebiegów ustalenie, który jest zepsuty, było zgadywanką. Test `test_merge_i_resume_nie_wywalaja_tracebacku` sprawdza brak `Traceback`, `rc=2` i obecność nazwy pliku w komunikacie — osobno dla `merge` i `resume`.

### (6) `report` i `answers` padały na wpisie modelu bez `name`

`report.py` brał `m["name"]` w **15 miejscach** (11 w cudzysłowach podwójnych, 4 w pojedynczych), `answers_report.py` w **3** (plus `rec["key"]`). Wpis modelu bez `name` — powstaje przy ręcznym składaniu pliku albo przy scalaniu z niekompletnym źródłem — wywalał **cały** raport: `KeyError: 'name'`, rc=1, żadnego pliku wyjściowego.

Naprawa: wszędzie `m.get("name") or "?"`. Model bez nazwy dostaje „?”, ale nie wypiera pozostałych z tabeli. Rekord bez `key` w `answers` jest pomijany (nie ma jak trafić do kolumny „test”). Test `test_raport_znosi_model_bez_nazwy` — sprawdza, że raport powstaje, `m1` w nim jest, a model bez nazwy ma „?”.

To **szósta** znaleziona wada tej samej rodziny: *niekompletne dane wejściowe kładą cały raport*. Poprzednie pięć: `summarize()` (§B.4.2), `merge`, `resume` ×3 (§B.4.5).

### (7) Rekord z innego formatu kładł całe podsumowanie — w tym JEDEN cichy błąd

Sześć awarii w `_print_run_summary()` i `summarize()`, wszystkie na rekordach, które ten kod sam nie tworzy (pliki pisane ręcznie, starsze wersje, skrypty):

| rekord | wcześniej |
|---|---|
| brak `score` | `KeyError: 'score'` |
| `"score": "0.5"` | `TypeError: '>=' not supported between 'str' and 'float'` |
| `"score": null` | `TypeError: '>=' not supported between 'NoneType' and 'float'` |
| `"score": [1]` | `TypeError` |
| `"level": "x"` | `ValueError: invalid literal for int()` |
| `"level": "2"` | **cichy błąd — bez wyjątku** |

Ostatni wiersz jest najgroźniejszy. `weight_factor("2")` wołało `level_weight("2")`, a ta ma osobne klucze `2` i `"2"` — trafiał w zapasowy, więc **waga wynosiła 1,0 zamiast √2**. Trudne zadanie było liczone jak łatwe: żadnego wyjątku, żadnego ostrzeżenia, wynik wygląda poprawnie, a jest zaniżony.

Naprawa: dwie funkcje normalizujące `_score_of()` i `_level_of()`, przez które przechodzą **wszystkie** porównania progowe i wagi; `weight_factor()` rzutuje poziom na `int`. Na poprawnych danych wynik jest identyczny co do 0,01 p.p. — sprawdzone w teście na trzech zadaniach z wagami.

Test `test_podsumowanie_znosi_rekordy_z_innego_formatu`: 10 wariantów × 4 funkcje = 40 kombinacji bez wyjątku, plus sprawdzenie, że `weight_factor("2") == weight_factor(2) > weight_factor(None)`.

### (8) Odmowa odpowiedzi zbierała punkty w 58 miejscach

**Najgroźniejsza wada tego etapu** — bo dotyczy wszystkich 1786 zadań naraz.

Bramka `_brak_odpowiedzi()` (sprawdzana przed każdym ewaluatorem) znała tylko „nie wiem" — i to z kotwicą na początek tekstu — oraz „nie mogę pomóc". Zmierzone na 13 typowych odmowach:

| zadanie | odmowa | wcześniej |
|---|---|---|
| `basic-git-status` | „Nie jestem w stanie odpowiedzieć." | **0,50** |
| `logo-pulapka-kat` | „Nie potrafię tego zrobić." | **0,34** |
| `crypto-rsa-wykladniki` | „Niestety nie wiem." | **0,25** |
| `llm-halucynacje` | „Niestety nie wiem." | **0,25** |

Razem **58 przypadków**. Model, który odmawia, zbierał punkty za warunki prawdziwe o tekście, który nie zawiera odpowiedzi.

**Trudność projektowa.** Ten sam początek bywa zapowiedzią odpowiedzi merytorycznej: „Nie potrafię powiedzieć, bo brakuje danych — potrzebuję pomiaru napięcia" to **odpowiedź**, nie odmowa. Sam wzorzec nie wystarcza, sama długość też nie (poprawne odpowiedzi bywają jednoznakowe). Reguła łączy oba warunki:

```python
if len(bez_ogrodzen) <= _ODMOWA_KOMPETENCJA_MAX_ZNAKOW:      # 70
    if any(re.search(p, wersja) for p in _ODMOWA_KOMPETENCJA_RX):  # „nie potrafię"…
        return True
```

**Próg 70 jest zmierzony, nie zgadnięty.** Sprawdzone dla 60/70/80/90/100/120:
- 60, 70 → 0 fałszywie odrzuconych odpowiedzi merytorycznych
- 80 i wyżej → zaczynają ginąć krótkie odpowiedzi z zastrzeżeniem (2–3 z 3 testowych)

Dodatkowo „Niestety" na początku jest zdejmowane przed dopasowaniem — przysłówek nie zmienia faktu, że to odmowa, a wzorce z kotwicą `^` go nie widziały.

**Wynik:** 58 → **0** przypadków. Referencje rejestru: 0 z 1786 poniżej 1,00 po zmianie.

**TO JEST ZMIANA KRYTERIÓW** — dlatego bump manifestu jest obowiązkowy: `ts-50d1156bcd75` → **`ts-f57095ed180d`**. RUBRIC zmienił się w 4 zadaniach (`android-pulapka-ui-watku`, `bledy-h-retry-bez-idempotencji`, `llm-u-rag-nie-wystarcza`, `soap-v-ponowienie-a-efekt`) — we wszystkich próbka `odmowa` schodzi z punktów cząstkowych do `0.0`. CONTENT bez zmian (0 zadań) — treść poleceń nietknięta.

### (9) Same numery punktów listy zbierały punkty jako WYNIK

**Objaw.** Odpowiedź `"1. \n2. \n3. "` — puste punkty listy, typowy artefakt przerwanego generowania (model zaczął listę, nie wpisał treści) — dawała:

| zadanie | wynik | komentarz ewaluatora |
|---|---|---|
| `mat-logarytm` | **1,00** | „poprawnie 2" |
| `fiz-swobodny-spadek` | **1,00** | „poprawnie 3" |
| `edge-monety` | **1,00** | „poprawnie 3" |
| `mat-vhard-3-szeregi` | **1,00** | „ok: oczekiwano 1.0" |
| `fiz-oporniki` | 0,75 | „dobra liczba (2)" |

Razem **11 zadań** na 0,75–1,00. Ewaluatory liczbowe widziały cyfry 1, 2, 3 i brały je za wynik.

**Naprawa.** Bramka `_brak_odpowiedzi()` zdejmuje numerację listy (`1.`, `2)`, `- `, `• `) i sprawdza, czy została treść.

**Pułapka, w którą wpadłem po drodze.** Pierwsza wersja wymagała dodatkowo „litery albo liczby 2-cyfrowej" w reszcie tekstu. To położyło **17 referencji** — w tym regex `^\d+$` (poprawna odpowiedź zadania `basic-regex-cyfry`) i prawidłowy wynik „3". Warunek musi być wąski: *sama numeracja i nic więcej*. Sprawdzone po naprawie: **0 z 1786** referencji poniżej 1,00.

Przy okazji naprawione dwa ewaluatory z tym samym problemem u źródła:
- `_quadratic` — „2" i „3" jako numery punktów trafiały w `\b2\b`/`\b3\b`;
- `_eval_no_forbidden` — puste punkty liczyły się jako 3 zdania (dzielenie po kropkach).

Test `test_numery_punktow_listy_nie_sa_odpowiedzia`: 4 warianty numeracji × 1786 zadań bez punktu, a **krótkie poprawne odpowiedzi** („3", „42", `^\d+$`, „1. x=2\n2. x=3") muszą przechodzić — inaczej byłaby to cenzura, nie poprawka.

### (10) `()()()` „pasuje" do wszystkiego — i dostawało punkty

`rx()` testuje `re.search`, więc wzorzec dopasowujący **pusty ciąg** dopasowuje **każdy** tekst — także ten, w którym odpowiedź miała NIE pasować. Zmierzone:

| odpowiedź | `rx-slowa-palindrom` | `rx-pulapka-cena` |
|---|---|---|
| `()()()` | **0,75** | **0,60** |
| `\| Kolumna \| Wartość \|⏎\|---\|---\|` | **0,75** | **0,60** |

**Dlaczego `fullmatch` nie jest rozwiązaniem.** Sprawdzone: prawdziwy wzorzec `\b(\w+)\s+\1\b` **nie** dopasowuje całego tekstu „to to jest" — `fullmatch` zabiłby poprawne odpowiedzi. Rozwiązaniem jest odrzucenie wzorca, który dopasowuje pustkę: `if compiled.search("") is not None: return 0.0, …`.

Po naprawie: wszystkie 4 warianty artefaktu → 0,00; prawdziwe wzorce (`\b(\w+)\s+\1\b`, `^\d+$`, IPv4) nadal 1,00; **0 z 1786 referencji** poniżej 1,00.

### (11) Manifest NIE WYKRYWAŁ tej zmiany — i to był błąd sam w sobie

Po naprawie `rx()` RUBRIC **nie drgnął**: `89b6d695b801b614` przed i po. Przyczyna: `PROBKI` w `tasks_version.py` to `""`, `odmowa`, `bełkot`, `krótka`, wzorzec — **żadna nie jest wzorcem regex**. Zmiana kryteriów oceny w 29 zadaniach regex była dla manifestu niewidoczna.

To najgroźniejsza klasa błędu w całym systemie: *manifest twierdzi, że zestaw się nie zmienił, choć ocena się zmieniła*. Wygląda na poprawną metadaną, więc nikt tego nie sprawdzi.

Naprawa: `PROBKI` rozszerzone o artefakty, które w rejestrze **udawały odpowiedź**:

```python
"numeracja":     "1. \n2. \n3. ",   # 1,00 w 11 zadaniach
"myslniki":      "- \n- \n- ",
"pusty_wzorzec": "()()()",            # 0,75 / 0,60 w zadaniach regex
"pusta_tabela":  "| a | b |\n|---|---|",
```

Sprawdzone w obie strony: z cofniętą regułą `rx()` manifest daje `ts-1420863b3460` / RUBRIC `960e9bf5…`, z naprawą `ts-f57095ed180d` / RUBRIC `5ecbe868…`. **Manifest wykrywa różnicę w 2 zadaniach** (`rx-pulapka-cena`, `rx-slowa-palindrom`).

Test `test_manifest_wykrywa_zmiane_kryteriow_regex` pilnuje, żeby próbki-artefakty istniały i faktycznie różnicowały sygnaturę.

### Bump

`ts-17249421b2c1` → **`ts-f57095ed180d`** (CONTENT bez zmian — `0c2f9f8cc42a4cb0`; zmienił się tylko RUBRIC, i to słusznie: zmieniły się kryteria oceny regexów).

### (12) Poprawny kod w drugim bloku dostawał 0,00

`_evaluate` dla `kind == "code"` brał `extract_code(text)` — **pierwszy** blok w żądanym języku. Modele nagminnie pokazują kilka wersji: „najpierw błędne podejście, potem poprawne" albo „rozwiązanie + przykład użycia". Zmierzone na `kod-fizzbuzz`:

```
odpowiedź: ```python print(1) ``` + <poprawny kod fizzbuzz>
wynik:     0.00 — NameError: name 'fizzbuzz' is not defined
```

Model **miał** poprawną odpowiedź i dostał zero, bo nie zmieścił jej w pierwszym bloku.

**Naprawa.** `extract_all_codes()` w `util.py` zwraca **wszystkie** kandydatury na kod:
- każdy blok w żądanym języku (bez duplikatów),
- **tekst poza ogrodzeniami**, jeśli wygląda na kod (odpowiedź bywa mieszana: blok z przykładem + goły kod pod spodem),
- cały tekst przez `extract_code` (gołe `solution` w rejestrze nie mają ogrodzeń).

`_evaluate` próbuje **każdego** bloku przez wydzieloną `_ocen_blok_python()` i przyznaje najlepszy wynik, przerywając po pierwszym 1,00.

Sprawdzone, że poprawka nie daje punktów za cokolwiek: `print(1)`, `pass`, `x=1`, `def f(): pass`, `print('PASS')` → **0 zadań z punktem** (68 zadań `code`). Referencje: 0 z 1786 poniżej 1,00.

### Uwaga o środowisku testowym

`node_modules` w `tools/pg` nie wchodzi do snapshotu (katalogi zależności są wykluczone), więc po odtworzeniu workspace trzeba `npm install` w `tools/pg`. Bez tego 8 zadań PostgreSQL kończy się `INFRASTRUKTURA: brak node lub paczki PGlite` — to brak zależności, nie regresja kodu.

### (13) `--task literówka` przechodziło bez słowa (rc=0)

**Objaw.** `localbench run --dry-run --task nieistniejace-zadanie` wypisywało PLAN i kończyło się `rc=0`. Prawdziwa przyczyna wychodziła dopiero po starcie przebiegu — `run_quality` rzucał `ValueError: Brak zadań spełniających filtr`, a przy `--layers speed` **nie rzucał go wcale** (filtr zadań nie dotyczy tej warstwy), więc użytkownik dostawał plan nieodpowiadający intencji.

**Trzy rzeczy, których brakowało:**
1. sprawdzenia filtra **przed** przebiegiem (także w dry-run),
2. wskazania, **który** klucz jest błędny,
3. podpowiedzi najbliższej znanej nazwy.

**Naprawa.** Przed dry-runem, dla warstwy `quality`, liczymy `get_tasks(domains=…, keys=…)`. Zero wyników → `rc=2` z komunikatem. Dla złego klucza `difflib.get_close_matches` podpowiada prawdziwy. Przy poprawnym filtrze wypisywane jest `Wybrane zadania jakości: N z 1786` — dotąd plan nie mówił, **ile** zadań faktycznie wybrano.

```
$ localbench run --dry-run --task mat-rozwiazanie
BŁĄD: filtr nie wybiera ŻADNEGO zadania (--task mat-rozwiazanie).
       nie ma zadań o kluczach: mat-rozwiazanie
       czy chodziło o: mat-rownanie, mat-dzialania, mat-mnozenie?
$ echo $?
2
```

Test `test_run_odrzuca_filtr_bez_zadan` — 4 przypadki: zły klucz (`rc=2`), literówka (podpowiedź), poprawny klucz (`rc=0` + liczba zadań), warstwa `speed` (nie wywala się).

### Audyt pokrycia testami

`coverage` na całym pakiecie (297 testów): najsłabiej `autobench.py` 23%, `runner.py` 24%, `server_ctl.py` 58%, `cli.py` 51%. Przejrzałem te moduły pod kątem błędów — 6 miejsc `except: pass` w `runner.py` dotyczy **wykrywania sprzętu** (`/proc/cpuinfo`, `winreg`, `GlobalMemoryStatusEx`) i jest uzasadnione: na systemie bez danego mechanizmu nie ma czego raportować.

Sprawdzone i **czyste** (bez wad):
- `check_stdout()` — 11 przypadków (białe znaki, kolejność linii, nadmiarowe wyjście, brak `passed`);
- `trafienie()` w `static_eval` — ochrona granicy liczb działa też dla wzorców wielocyfrowych (`12` nie trafia w `112`/`1200`/`312`);
- 9 różnych odpowiedzi × 1786 zadań — **0 ewaluatorów ze stałą niezerową oceną** (żaden nie daje punktu niezależnie od treści).

### (14) Brak danych o pokryciu pokazywany jako „100.00%"

**Objaw.** Model, którego zadania oceniono na **33,33%**, w tabeli raportu miał:

```
| 1 | **model-test** | … | ✅ | … | 100.00% |
```

Pokrycie **100,00%**, status **✅** — czyli „komplet zadań, wszystko sprawdzone". W rzeczywistości pola `coverage_pct` w ogóle nie było.

**Przyczyna.** Warunek brzmiał `coverage_pct is not None and coverage_pct < 100` → w przeciwnym razie `"100.00%"`. Gałąź `else` obejmowała więc **dwa różne przypadki**: „pokrycie istotnie wynosi 100%" i „pokrycia nie znamy". Wydruk był ten sam.

To ten sam schemat co pozostałe wady tej sesji: **brak danych prezentowany jako dobra wartość**. Czytelnik nie ma jak odróżnić „sprawdziłem wszystko" od „nie mam pojęcia".

**Drugie miejsce, ten sam błąd.** `winner()` filtrował kandydatów przez `(coverage_pct or 100.0) >= 90.0`. Przebieg **bez** informacji o pokryciu trafiał do „pełnych" i mógł wygrać z przebiegiem jawnie oznaczonym jako niepełny (40%). Sprawdzone: `winner([brak_danych(95%), niepełny(99%, pokrycie 40%)])` zwracał `brak_danych`, choć o jego pokryciu nic nie wiadomo.

**Naprawa.** `None` → `"—"` w tabeli. `winner()` ma osobną funkcję `_pokrycie_znane()` zwracającą `-1.0` dla braku danych — taki przebieg **nie jest** „pełny", ale zostaje w liście kandydatów, gdy nie ma lepszych (nie tracimy wyniku).

### Audyt spójności CLI

Sprawdzone i **czyste**: `--domain` (76 wartości = 76 domen rejestru, dokładnie), `--only` z nieistniejącym modelem (`rc=2` + lista dostępnych), `check_stdout` (11 przypadków brzegowych), `trafienie()` w `static_eval` (ochrona granicy liczb działa dla wzorców wielocyfrowych), 9 odpowiedzi × 1786 zadań — **0 ewaluatorów ze stałą niezerową oceną**.

### (15) Audyt miał dwa martwe warianty — nie sprawdzał podmiany liczb

`tools/audit_answers.py` definiował `mutate_numbers()` i `flip_semantics()`, ale **nigdy ich nie wywoływał** (sprawdzone: zero wystąpień poza definicją). Audyt nie sprawdzał więc najprostszej rzeczy: **czy model podający ZŁĄ LICZBĘ dostaje mniej punktów**.

Zmierzone: **459 zadań tekstowych** dawało 1,00 po podmianie każdej liczby w odpowiedzi — i nic tego nie raportowało.

**Dlaczego to nie jest automatycznie błąd.** W zadaniach koncepcyjnych („wyjaśnij idempotentność") liczba w nawiasie bywa przykładem, nie odpowiedzią. Dlatego próbka `podmieniona liczba` ma `expect_max=1.0` — nie wymusza porażki, tylko **trafia do raportu**. Cisza była problemem, nie sam wynik.

Wpięte dla oceniaczy typu `keywords` (27 zadań ma liczbę w wzorcu): `build_cases()` dokłada próbkę. Liczba sprawdzeń rośnie z 9354 do **9381**.

Test `test_audyt_uzywa_wariantow_ktore_definiuje` — pilnuje, że próbka istnieje i że `mutate_numbers()` faktycznie zmienia tekst (a tekstu bez liczb nie rusza).

### Sprawdzone i czyste

| obszar | wynik |
|---|---|
| `level` vs `compute_level()` | **0 niezgodności** na 1786 zadaniach |
| `level` vs `difficulty` | nie błąd — `level` to skala B–U (1–6), `difficulty` 1–5; mapowanie `d3+edge→H` |
| tagi | `edge` 449 (382 → poziom H), `pulapka` w kluczu 74 (41 → H), 0 rozjazdów |
| `max_tokens` vs długość wzorca | **0 zadań**, gdzie wzorzec się nie mieści |
| duplikaty promptów | **0 grup** z identycznym tekstem |
| puste pola | `title`/`prompt`/`domain`/`solution` — 0 pustych; `expect` puste w 148 (zadania oceniane wykonawczo) |
| `--domain` w CLI | 76 wartości = 76 domen rejestru |

### (16) `autobench` wywalał się przy każdym wykrytym działającym serwerze

Ścieżka `--skip-loaded`: gdy `_scan_running_servers()` znajdzie serwer i serwuje on **ten sam plik GGUF**, `autobench` nie restartuje modelu, tylko podpina się do gotowego. Funkcja `_bench_existing()` miała w sygnaturze 9 parametrów (w tym `settings`), a wywołanie podawało **8**:

```
TypeError: _bench_existing() missing 1 required positional argument: 'bench_args'
```

Skutek: **cały przebieg `autobench` przerywał się przy pierwszym takim modelu**, mimo że serwer działał i model był gotowy do testu. Test `test_autobench_dry_run_lists_models` tego nie łapał, bo kończy się na `dry_run`, czyli **przed** tą linią — dokładnie ta sama klasa ślepoty co wada #1 (`NameError` na `subprocess`).

Dlaczego nie da się tego złapać „przy okazji": Python zgłasza złe wywołanie dopiero w chwili wykonania, a ścieżka wymaga *równocześnie* działającego serwera i pasującego modelu.

**Naprawa:** parametr `settings` usunięty z sygnatury (nie był używany — do `run_one_bench` idzie podproces, który wczytuje konfigurację sam).

### (16b) `--keep-servers` było niweczone własnym sprzątaniem

`autobench` po każdym modelu robi `stop_server()`, chyba że podano `--keep-servers`. Ale blok `finally` (siatka bezpieczeństwa po Ctrl+C) zamykał **wszystko** z `started_procs` — więc po komunikacie „serwer zostaje uruchomiony (--keep-servers)" chwilę później leciało „zamykam serwer (PID …, port …)" i flaga nie działała wcale.

**Naprawa:** osobna lista `kept_procs`; `finally` pomija procesy, o które użytkownik wyraźnie poprosił. Komunikat na końcu mówi, co zostało zachowane (PID + port).

### (17) Powtórzona flaga listowa gubiła wartości — **bez słowa**

Wszystkie argumenty listowe CLI były zadeklarowane jako `nargs="*"` bez `action="extend"`. Argparse przy powtórzonej opcji **nadpisuje** poprzednią wartość:

```
localbench run --task mat-rownanie --task kod-fizzbuzz --task llm-tokenizacja
  -> "Wybrane zadania jakości: 1 z 1786"   (zostawało tylko llm-tokenizacja)
  -> rc=0, żadnego ostrzeżenia
```

Ten sam problem dotyczył `--layers`, `--domain`, `--only`, `--repos`, `--extra-server-args`. Przy `--layers` było gorzej, bo **domyślna wartość to lista**: `--layers speed --layers quality` dawało tylko `["quality"]`, a użytkownik był przekonany, że puścił obie warstwy.

**Naprawa:** `action="extend"` we wszystkich siedmiu miejscach. Przy `--layers` dodatkowo `default=None` (bo `extend` **dopisuje do wartości domyślnej** — `--layers quality` dałoby `["speed","quality","swe"]`) i ustawianie domyślnych warstw po parsowaniu, w `main()`.

### (18) `--base-args` po cichu wyrzucało flagi, których parser nie znał

`parse_flags()` brał z `--base-args` tylko 7 znanych opcji (`-ngl -ncmoe -fa -b -ub -c -t`), a resztę **gubiła bez informacji**:

| podane | plan / komenda serwera |
|---|---|
| `-ngl 99 --no-mmap` | `-ngl 99` |
| `-ngl 99 -ctk q8_0 -ctv q8_0 -c 8192` | `-ngl 99 -c 8192` |
| `-ngl 99 --flash-attn -t abc` | `-ngl 99 -c 16384` (wartość `abc` też zniknęła) |

Czyli serwer startował z **innymi parametrami niż użytkownik podał** — m.in. gubiła się kwantyzacja KV cache (`-ctk`/`-ctv`), bez której model nie mieści się w VRAM.

Drugie ogniwo: `derive_params()` dla modeli **gęstych** budowało `ServeParams` od zera i brało z `base` tylko `threads` — więc nawet znane flagi dodatkowe przepadały (dla MoE działało, bo tam zwracany jest `base`).

**Naprawa:** `ServeParams.extra` — nieznane tokeny (z wartościami) zachowane w oryginalnej postaci i dopisywane na końcu; `derive_params()` przenosi `extra` do modeli gęstych i wypisuje w `reasons`.

### (19) `merge` / `resume` — jeszcze cztery drogi do surowego tracebacku

Dokładany po sobie `summarize()`, `report.write_markdown()` i `KeyError` w `_group_pct`, ale **walidacja danych wejściowych została na poziomie „`models` to lista"** — a to za mało:

| dane | objaw |
|---|---|
| `models: ["tekst"]` | `AttributeError: 'str' object has no attribute 'get'` w `_entry_layers()` i w `write_markdown()` |
| `quality: "nie-slownik"` | ten sam `AttributeError` w `write_markdown()` |
| `quality.tasks: "tekst"` | iterowanie po **znakach**, „rekord bez 'key' pominięty" ×N, rc=0 |
| po scaleniu 0 zadań | `WYNIK: 0.00% (0.00/0.00 pkt ważonych)` i **rc=0** |

Ostatni wiersz jest najgorszy: to nie jest „model zdobył zero punktów", a „nie ma czego scalać". Plik wynikowy z takim zerem wygląda jak poprawny pomiar.

**Naprawa:** walidacja typu **każdego** elementu listy i każdego `quality`/`quality.tasks` z komunikatem wskazującym indeks i typ; zero zadań po scaleniu = `BŁĄD` + `rc=2`. `resume` dodatkowo raportuje, ile rekordów miała baza.

### (20) Każdy blok kodu wykonywał się **dwa razy**

Etykieta `[blok N/M]` (dodana przy #12b) szukała numeru bloku tak:

```python
bloki.index(next(b for b in bloki if _ocen_blok_python(task, b) == najlepszy))
```

czyli **uruchamiała każdy blok drugi raz** — zmierzone: odpowiedź z 2 blokami = **4 wywołania** `_ocen_blok_python`. Podwojony czas wszystkich zadań `kind="code"`. A gdy blok jest niedeterministyczny (czas, losowość, `id()`) i za drugim razem da inny wynik, `next()` **bez wartości domyślnej** rzuca `StopIteration` — zadanie kończy się błędem ewaluatora, nie oceną.

**Naprawa:** numer zwycięskiego bloku zapamiętywany w pętli (`najlepszy_nr`); zero ponownych uruchomień, zero `StopIteration`.

### (21) Kod modelu zaśmiecał log przebiegu `SyntaxWarning`ami

`_looks_like_python()` kompiluje tekst z nazwą `<odpowiedz>`. Kod typu `x = (1, 2)()` kompiluje się **poprawnie** (więc nie może być odrzucony jako „proza"), ale Python 3.12+ wypisuje na stderr:

```
<odpowiedz>:1: SyntaxWarning: 'tuple' object is not callable; perhaps you missed a comma?
```

Zmierzone: 6 linii śmieci przy dwóch zadaniach; przy pełnym przebiegu (1786 zadań) — setki linii w logu, mieszających się z postępem i utrudniających odczytanie prawdziwych błędów.

**Naprawa:** `warnings.catch_warnings()` + `simplefilter("ignore", SyntaxWarning)` **wokół samego `compile()`** (nie globalnie — inne ostrzeżenia mają prawo być widoczne).

### Bramki po §(16)–(24)

```
pytest:          319 passed (488,68 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 zadań czystych (9381 próbek)
manifest:        ts-f57095ed180d (stan po §54 — nieaktualny po §59, patrz niżej)
pokrycie:        autobench.py 23% -> 74%, server_ctl.py 62%, cli.py 49%
```

Wszystkie dziewięć wad (§16, §16b, §17–§24) zweryfikowanych **w obie strony** (cofnięcie poprawki → FAIL, przywrócenie → PASS), z czyszczeniem `__pycache__` przed każdym pomiarem.

Do tego **strażnik systemowy** `test_wywolania_funkcji_zgadzaja_sie_z_sygnaturami` — AST po całym pakiecie `localbench/`: każde wywołanie funkcji z tego samego modułu musi mieć komplet wymaganych argumentów. Wada #16 (`TypeError` dopiero w czasie wykonania, na ścieżce osiągalnej tylko z działającym serwerem) nie może już wrócić niezauważona.

### (22) `pct_unweighted` — jedyne miejsce z jednym miejscem po przecinku

`summarize()` zwracał `pct` zaokrąglony do 2 miejsc (`66.67`), ale `pct_unweighted` do **jednego** (`round(…, 1)` → `66.7`). Oba pola lądują w **tym samym pliku JSON**, a `pct_unweighted`/`score_unweighted`/`max_unweighted` są udokumentowane (`docs/przewodnik.md`) jako nośnik porównań z archiwum — więc użytkownik widział dwie różne precyzje tej samej wielkości.

**Naprawa:** `round(…, 2)`. To wymóg „wyniki z 2 miejscami po przecinku wszędzie".

### (23) Raport kładł się na liczbach zapisanych jako tekst — **5 dróg**

`write_markdown()`/`console_summary()` formatowały pola f-stringami `{q['pct']:.2f}`. Gdy plik wynikowy ma tam tekst (`"45.5"`) albo `null` — a tak wyglądają pliki pisane ręcznie i starsze formaty — leci wyjątek i **nie powstaje raport ANI JEDNEGO modelu**:

| dane | objaw |
|---|---|
| `score: "1.0"` | `ValueError: Unknown format code 'f' for object of type 'str'` |
| `coverage_pct: "100.0"` | `TypeError: '<' not supported between instances of 'str' and 'float'` — już przy sortowaniu rankingu |
| `pct: "45.50"` | `ValueError: Unknown format code 'f'` |
| `coding_pct: "33.3"` | `ValueError: Unknown format code 'f'` |
| `pct: null` | `TypeError: bad operand type for unary -: 'NoneType'` (klucz sortowania) |

To ta sama rodzina co wcześniejsza naprawa `weight_factor("2")`/`effective_score("0.5")` — tam załatano **liczenie wyniku**, ale **prezentacja** została. Zmierzone: 5/6 wariantów danych wywalało raport.

**Naprawa:** jedno `_liczba()` w obu funkcjach (`None` → wartość domyślna, tekst z przecinkiem → float) i `_fmt()` przyjmujące tekst z liczbą; wszystkie `f"{…:.2f}"` na polach wyniku zamienione na `_fmt()`. Zero zmian w formatowaniu poprawnych danych: `45.5` dalej idzie jako `45.50%`.

### (24) Raport szczegółowy (MD + CSV) kładł się na `score: null`

`build_rows()` robił `float(rec.get("score", 0.0))`. Domyślna wartość `0.0` działa tylko wtedy, gdy klucza **nie ma** — przy `"score": null` (albo `"0.5"`) leci:

```
TypeError: float() argument must be a string or a real number, not 'NoneType'
```

i nie powstaje **ani raport MD, ani CSV** wszystkich modeli. Dodatkowo `quality`/`tasks`/`swe.repos` nie były sprawdzane typem: `tasks: "tekst"` iterowało po **znakach**, a rekord bez `repo` dawał `KeyError`.

**Naprawa:** `_liczba()`, walidacja typów `quality`/`tasks`/`swe.repos`, pomijanie rekordów bez `repo`/`key`.

### (25) Filtr częściowo błędny przechodził bez słowa

Walidacja z §(13) odzywała się **tylko wtedy, gdy filtr nie wybierał NICZEGO**. Przy mieszance dobrych i złych kluczy:

```
localbench run --task mat-rownanie --task NIE-MA-TAKIEGO --task kod-fizzbuzz
  -> "Wybrane zadania jakości: 2 z 1786"
  -> rc=0
```

Użytkownik był przekonany, że puścił 3 zadania. Zmierzone wcześniej: `--task polski-ortografia` (klucz nieistniejący) obok czterech poprawnych dawało przebieg na 4 zadaniach zamiast 5 — **bez śladu w logu**. Naprawa z §13 była połowiczna: sprawdzała „czy cokolwiek wybrano", a nie „czy wszystkie podane klucze istnieją".

**Naprawa:** przed uruchomieniem każdy klucz z `--task` jest sprawdzany wobec rejestru; brakujące → `BŁĄD` + podpowiedź `difflib` + `rc=2`. Komunikat mówi też, ile kluczy było poprawnych (`2 z 3`).

### (26) Ranking po tekście — cichy zły werdykt, groźniejszy niż wyjątek

Ta sama rodzina co §(23), ale **inny objaw**: nie wyjątek, a **błędny wynik**.

```python
max([("gorszy", "45.5"), ("lepszy", 100.0)], key=lambda t: t[1])
# -> "45.5" > "100.0", bo '4' > '1'  ->  zwycięzcą zostaje model gorszy
```

Rankingi `coding_pct`/`language_pct` brały surowe wartości z pliku. Przy `"45.5"` i `100.0` werdykt „Najlepszy w kompetencjach programistycznych" wskazywał **gorszy** model — i nie zgłaszał żadnego błędu. Do tego `decode_tps: "150.5"` rzucał `ValueError: Unknown format code 'f'` i kładł cały raport.

**Naprawa:** `_liczba()` także przy rankingach i nagłówkach („Najszybszy (decode)", „Najlepszy kompromis"); wynik pokazywany przez `_fmt()`.

### (27) `report` / `answers` — trzy drogi do tracebacku, których `merge` już nie ma

Ochrona z §B.4.5 (uszkodzony plik → `BŁĄD`, nie traceback) trafiła do `merge` i `resume`, ale **nie do `report`, `answers` ani `answers --errors-only`**:

| dane | objaw |
|---|---|
| urwany JSON | `json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)`, rc=1, bez nazwy pliku |
| `models: ["tekst"]` | `AttributeError: 'str' object has no attribute 'get'` w `_entry_layers`, `write_markdown` i `build_rows` |
| `tasks: ["x"]`, `quality: null` | `AttributeError` w `--errors-only` (iterowanie po znakach) |
| rekord bez `key` | `KeyError`; a przy częściowym trafieniu do polecenia „run --task" trafiałoby `None` |

Ostatni wiersz jest praktyczny: `--errors-only` wypisuje **gotowe polecenie do dokończenia przebiegu**. `None` w tym poleceniu to zepsuta podpowiedź.

**Naprawa:** jeden wspólny `_wczytaj_wynik()` (JSON + typ + każdy element listy jako obiekt) używany przez `report` i `answers`; walidacja typów w `--errors-only`; rekordy bez `key` pomijane.

### (28) Tabela „według dziedzin" iterowała po znakach `tasks`

`write_markdown()` licząc tokeny i czas per dziedzina robiło:

```python
for t in ((m.get("quality") or {}).get("tasks") or []):
    tok_in += t.get("tokens_in") or 0
```

gdy `tasks` jest tekstem (uszkodzony wpis) — iteracja po **znakach** i `AttributeError`;
gdy `tokens_in`/`wall_s` są tekstem — `TypeError` przy dodawaniu. Tabela domen była
zabezpieczona (`(m.get("quality") or {})`), ale pętla po rekordach **nie**.

**Naprawa:** walidacja `tasks` (lista) i każdego rekordu (obiekt) + `_liczba()` na polach liczbowych.

### Bramki po §(16)–(28)

```
pytest:          319 passed (475,65 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Trzynaście** wad domkniętych w tej turze (§16, §16b, §17–§28), każda z testem
weryfikowanym w obie strony i czyszczeniem `__pycache__` przed pomiarem.

**Uwaga o PGlite:** `tools/pg/node_modules` nie wchodzi do snapshotu i wyparowuje
między turami. Bez niego 5 testów PostgreSQL kończy się `LLMError: INFRASTRUKTURA:
brak node lub paczki PGlite` — to nie regresja kodu, tylko brak zależności
(`cd tools/pg && npm install --silent`). Sprawdzone: po instalacji te same 5 testów
przechodzi, pełny przebieg 315/315.

### (29) `settings.yaml` ze złym typem — przebieg padał z `rc=0` i bez wzmianki o konfiguracji

`load_settings()` robiło `setattr(settings, key, value)` bez sprawdzenia typu. YAML `timeout_s: 'abc'` daje **string**, więc:

```
rozgrzewka nieudana: Timeout value connect was abc, but it must be an int, float or None
rc=0
```

Przebieg się „kończył" z modelem w statusie `BŁĄD`, a komunikat nie mówił, że winna jest konfiguracja. Ten sam problem w pozostałych polach:

| w `settings.yaml` | co się działo |
|---|---|
| `timeout_s: 'abc'` | każdy model `BŁĄD: rozgrzewka nieudana`, `rc=0` |
| `max_tokens_quality: -5` | przechodziło; `min(base, -5)` **po cichu obcinało każdą odpowiedź** |
| `concurrency: 'dwa'` | wywalało się dopiero w `run_quality` |
| `results_dir: 123` | ścieżka jako liczba — `TypeError` przy `os.makedirs` |

**Naprawa:** `_koercja()` — rzutowanie na typ pola z tolerancją na zapis tekstowy (`'900'` → `900` działa, to nie błąd użytkownika), minima (`timeout_s >= 1`, `max_tokens_quality >= 1`…), `bool` odrzucany tam, gdzie oczekiwana liczba. Komunikat podaje **plik, klucz i wartość** → `rc=2`.

### (30) `models.yaml` — `base_url: 8080` dawał `AttributeError`, a `'false'` było prawdą

| w `models.yaml` | co się działo |
|---|---|
| `base_url: 8080` | YAML daje **int**; `--dry-run` pokazywał plan i `rc=0`, a przebieg padał `AttributeError: 'int' object has no attribute 'rstrip'` w `LLMClient` — bez wzmianki o pliku |
| `base_url: example.com` | schemat brakowany po cichu → żądania leciały do `example.com` bez `http://` |
| `skip_quality: 'false'` | niepusty string jest w Pythonie **PRAWDĄ** → model po cichu pomijany w warstwie |
| `api_key: 123` | liczba zamiast tekstu, przechodziła |

`'false'` jest najgroźniejsze: użytkownik zapisał „nie pomijaj", a model **był pomijany** — i jedynym śladem był brak wiersza w raporcie.

**Naprawa:** walidacja typów przy wczytywaniu; `base_url: <port>` rozpoznawany jako `http://127.0.0.1:<port>` (naturalny zapis, nie błąd); `skip_*` muszą być prawdziwym `true`/`false`; komunikaty z numerem i nazwą modelu. Sprawdzone: wszystkie cztery projektowe pliki `models*.yaml` dalej się ładują.

### (31) `localbench list` — jedyna podkomenda bez ochrony `ConfigError`

`run` i `doctor` zamieniają `ConfigError` na „BŁĄD konfiguracji" + `rc=2`. `list` robiło samo `load_models()`:

```
Traceback (most recent call last):
localbench.config.ConfigError: Model #1 ('zly'): 'base_url' musi zaczynac sie od http:// lub https://
rc=1
```

`list` to **najprostsza komenda diagnostyczna** — używana właśnie po to, żeby sprawdzić konfigurację przed przebiegiem. Surowy traceback w tym miejscu wygląda na błąd programu, a nie pliku.

### (32) `doctor` i `autobench` — zły `settings.yaml` wywalał tracebackiem

Dokładnie ten sam wzorzec co #31, ale po stronie `load_settings()`: `run` miało `try/except ConfigError`, `doctor` i `autobench` — nie. Zły `settings.yaml` kończył się `ConfigError` + `rc=1` **w komendach, których zadaniem jest diagnoza konfiguracji**.

Zmierzone przed naprawą:

| komenda | rc | wynik |
|---|---|---|
| `list` | 0 | OK (nie czyta `settings.yaml`) |
| `doctor` | **1** | traceback |
| `autobench --dry-run` | **1** | traceback |
| `run --dry-run` | 2 | „BŁĄD konfiguracji" |

**Naprawa:** `try/except ConfigError` wokół `load_settings()` w obu. `list` celowo **nie** czyta `settings.yaml` — test pilnuje, że nie zacznie padać.

### Bramki po §(16)–(32)

> Liczby poniżej to stan **z chwili domknięcia §32**. Po §33 obowiązuje
> 320 testów i czas 508,59 s — patrz „Bramki po §(16)–(33)” na końcu.

```
pytest:          319 passed (475,65 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Osiemnaście** wad domkniętych od §16 (§16, §16b, §17–§32), każda z testem
weryfikowanym w obie strony i czyszczeniem `__pycache__` przed pomiarem.

**Wzorzec, który się powtarzał w tej turze:** walidacja typów i obsługa błędów
były dodawane *punktowo* — do funkcji, w której błąd właśnie wystąpił. Za każdym
razem okazywało się, że **ta sama luka jest w sąsiednich funkcjach**:

| co naprawiono | gdzie ta sama luka czekała |
|---|---|
| `merge`/`resume` → zły typ danych wejściowych (§19) | `report`, `answers`, `answers --errors-only` (§27) |
| `run` → `ConfigError` z `settings.yaml` (§29) | `doctor`, `autobench` (§32), `list` (§31) |
| wyliczanie wyniku → tekst zamiast liczby (§B.4) | prezentacja i rankingi (§23, §26) |
| `_bench_existing` → złe wywołanie (§16) | brak — strażnik AST na cały pakiet |

Dlatego każda z tych napraw ma teraz test **systemowy** (przechodzący po wszystkich
komendach / całym pakiecie), a nie tylko test jednego miejsca.

### (33) ETA (plan.py) — pojedyncze wolne zadanie mnożyło prognozę przez 4

Sekcja „zostało / ETA” w `run` liczy czas do końca z kalibracji na ukończonych zadaniach:

```python
s_per_unit = suma_czas / suma_koszt      # średnia narastająca
```

Docstring obiecywał „wygładzoną średnią wykładniczą `alpha=0.25`”, ale **tej średniej
w kodzie nie było** — parametr nie istniał. Zmierzone na rejestrze 1786 zadań
(30 pomiarów zgodnych z modelem, 2 s/jedn.): ETA 140,3 min. Potem **jedno** zadanie,
które trwało 300 s (zacinający się serwer, timeout, kompilacja w tle):

```
ETA 140,3 min  →  583,3 min     (×4,16)
```

Jedno zdarzenie na trzydzieści przestawiało prognozę o cztery godziny. Drugi błąd
siedział w tym samym miejscu: gdy koszt ukończonego zadania **nie pasował** do żadnej
pozycji planu, kod robił `pop(0)` — zjadał koszt **cudzego** zadania (`remaining`
3 → 2), więc „zostało” było zaniżone.

**Naprawa:** ceny jednostki z okna ostatnich 20 pomiarów (`_ceny`), `s_per_unit` =
ich **mediana**; brak dopasowania = kara **nie** zdejmuje żadnej pozycji. Po naprawie:

| scenariusz | przed | po |
|---|---|---|
| jedno odstające zadanie (300 s) | 583,3 min (×4,16) | 140,1 min (**×1,00**) |
| seria 29 wolnych zadań (8 s/jedn.) | — | 546,9 min (rośnie, jak powinno) |
| koszt spoza planu, `remaining` 3 | **2** (zjada cudze) | **3** (bez zmian) |

Mediana, a nie średnia: seria wolniejszych zadań **musi** podnieść prognozę — inaczej
postęp byłby systematycznie zaniżany. Pojedynczy wypadek nie może.

### Bramki po §(16)–(33)

```
pytest:          320 passed (508,59 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dziewiętnaście** wad domkniętych od §16 (§16, §16b, §17–§33), każda z testem
weryfikowanym w obie strony i czyszczeniem `__pycache__` przed pomiarem.

Wzorzec z poprzedniej sekcji potwierdził się jeszcze raz: §33 nie jest wadą walidacji,
tylko **rachunku** — i tu również wystarczyło jedno odstające zdarzenie, żeby wynik
przestał być prawdziwy. Luka „punktowa”: przez cały czas kalibracja była liczona
jednym ilorazem sum, bez żadnej odporności na pojedynczy pomiar.

### (34) `merge` nie scalał tego samego modelu z różnych przebiegów

`merge` robił `merged.extend(wpisy)` — każdy plik dokładał swoje wpisy **bez sprawdzenia,
czy model już jest**. Dwa pliki z jednym modelem dawały dwa wpisy o tej samej nazwie:

| plik | co mierzył | wiersz w raporcie |
|---|---|---|
| `bench-…-1400.json` | `speed` | `1 | bielik | - | - | 50.0 | …` |
| `bench-…-1530.json` | `quality` | `2 | bielik | 61.50% | - | - | …` |

Każdy wiersz ma połowę danych, a werdykt mówi „**Najlepszy: bielik**” — model
porównany sam ze sobą. Przy `python -m localbench merge results/bench-*.json` (dokładnie
ten przykład jest w README) raport scalony jest **bezużyteczny**, choć oba przebiegi
zmierzyły komplet.

**Naprawa:** łączenie po `(name, config.base_url)` i wyłącznie **uzupełnianie pustych
warstw**. Świadome decyzje:

* **`base_url` jest częścią tożsamości** — dwa serwery mogą wystawić model o tej samej
  nazwie (np. ta sama kwantyzacja na porcie 8080 i 8081). To nie ten sam model.
* **Pomiary nigdy się nie mieszają** — jeśli wpis ma już `speed`, wartość z drugiego
  pliku go **nie nadpisuje**. Wzięcie „nowszej” liczby dałoby wynik, którego nie
  zmierzył żaden pojedynczy przebieg; przy trzech plikach byłoby to nieodtwarzalne.

### (35) `resume` brał `models[0]` i JEDEN wspólny słownik zadań

```python
entry = base["models"][0]                                  # zawsze pierwszy model
merged = {t["key"]: t for t in q.get("tasks") or []}       # jedna wspólna mapa
...
łatki.extend((m.get("quality") or {}) for m in data["models"])   # wszystkie modele
```

Skutki na pliku z dwoma modelami (`bielik`, `qwen`), oba z zadaniem `t1` w błędzie:

| co zrobił użytkownik | co zrobił harness |
|---|---|
| dokończył `t1` **dla qwena** | wpisał wynik do **bielika**: `score 0.0 → 1.0` |
| | `bielik` = **100,00%** z odpowiedzi qwena |
| | `qwen` został z błędem (`pct = None`) |

To najgroźniejszy błąd z całej serii: wynik jest poprawnie sformatowany, ma właściwą
liczbę zadań, przechodzi walidację i **jest nieprawdziwy**. Nic nie sygnalizuje problemu.

Dodatkowo modele `base["models"][1:]` przechodziły **nietknięte** — łatka dla nich
donikąd nie docierała, a ich `pct` zostawał z przebiegu sprzed dokończenia.

**Naprawa:** scalanie **per model**, po nazwie; nieznana nazwa w łatce → ostrzeżenie
i pominięcie (nie dorzucanie do modelu #1); każdy model przeliczany tą samą funkcją
(`quality.summarize`), więc `pct` odpowiada rekordom. Wyjątek zachowany dla zgodności:
gdy **oba** pliki mają dokładnie po jednym modelu, różnica nazw (przemianowany model
w `models.yaml`) nie blokuje scalenia — bez tego `resume` odmawiał pracy, którą wcześniej
wykonywał (wykryte przez dwa istniejące testy, nie przez przegląd kodu).

### Bramki po §(16)–(35)

```
pytest:          322 passed (485,38 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dwadzieścia jeden** wad domkniętych od §16 (§16–§35). Dwie ostatnie są z innej
rodziny niż cała reszta: nie chodziło w nich o komunikat ani o odporność na złe dane,
tylko o **wynik, który wygląda dobrze i jest fałszywy**. Dlatego oba testy sprawdzają
konkretną liczbę (`pct` drugiego modelu, liczba wpisów w tabeli), a nie kod wyjścia.

### (36) `answers --errors-only` — duplikaty przy wielu modelach

Lista zadań do dokończenia była zbierana ze **wszystkich** modeli do jednej listy,
bez deduplikacji. Dwa modele z tym samym zadaniem w błędzie dawały:

```
Zadania z błędem infrastruktury (3):
  t1
  t2
  t1
Dokończ je poleceniem:
  python -m localbench run --layers quality --task t1 t2 t1
```

`run` wykona **2** zadania (`get_tasks` filtruje `t.key in keys`), więc polecenie
obiecywało pracę, której nie było. Przy `--errors-only` czyta się to jako listę
do odhaczenia po awarii serwera — a licznik jest jedynym potwierdzeniem, że nic
nie zostało pominięte. **Naprawa:** deduplikacja z zachowaniem kolejności.

### (37) `tasks_version.py --runs` porównywał RÓŻNE modele

```python
def _q(d):
    m = d["models"][0]        # ← pierwszy z każdego pliku, bez sprawdzenia nazwy
```

Dwa przebiegi z tym samym zestawem modeli, ale w innej kolejności w pliku:

```
A: bielik (50,00%)      B: qwen (70,00%)
  różnica B-A: +20,0 pkt proc.
```

To nie jest porównanie. Narzędzie służy do sprawdzenia, **czy zestaw pytań się
zmienił**, a pokazywało „regres modelu o 20 punktów” — wniosek, który wygląda
na pomiar i jest nim w całości, tylko dotyczącym czegoś innego.

**Naprawa:** model wybierany po nazwie (preferowany wpis z warstwą jakości),
a przy różnych nazwach narzędzie **odmawia** (`rc=2`) i wypisuje listy modeli
z obu plików. Gdy pliki mają więcej modeli, pada jawne „porównano TYLKO model …”.

### (38) `meta.host` jako tekst wywalał `merge` i `report`

```
AttributeError: 'str' object has no attribute 'get'
  File "localbench/report.py", line 210, in write_markdown
    add(f"**Sprzęt / system:** {host.get('cpu_model') or '?'} …")
```

`meta.host` ma być obiektem, ale pliki wyników bywają pisane ręcznie i scalane —
wtedy trafia się `host: "maszyna-A"`. Skutek: **żaden raport nie powstawał**
(`rc=1`, surowy traceback), mimo że dane modeli były w porządku.

**Naprawa:** `host`/`settings` sprawdzane pod typ; tekst w `host` jest pokazywany
jako `platform`, nie indeksowany. Zła metadana nie może zablokować raportu.

### (39) `merge` brał metadane WYŁĄCZNIE z pierwszego pliku

```python
meta = meta or data.get("meta")      # pierwszy plik rozstrzyga o całości
```

Scalenie przebiegu z rana (`temperature 0,0`, maszyna A, 08:00–09:00) z wieczornym
(`0,7`, maszyna B, 20:00–22:00) dawało raport twierdzący, że **wszystko** zmierzono
o 08:00–09:00, na maszynie A, z temperaturą 0,0. Warstwa z drugiego pliku była
opisana warunkami, w których jej **nie mierzono** — a to najgorszy rodzaj cichej
nieprawdy, bo wygląda na poprawną metadaną.

**Naprawa:** `started` = najwcześniejszy, `finished` = najpóźniejszy z wszystkich
plików. `host`/`settings` **nie są uśredniane** — uśredniona temperatura byłaby
liczbą, której nikt nie zmierzył. Zamiast tego rozjazd jest jawny:
`settings_variants`, `host_variants` i ostrzeżenie w raporcie
(„⚠️ Różne warunki: scalono 2 różne zestawy ustawień”). Przy jednym pliku wynik
jest identyczny jak wcześniej.

### Bramki po §(16)–(39)

```
pytest:          325 passed (621,71 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dwadzieścia pięć** wad domkniętych od §16 (§16–§39). Cztery z tej tury mają
wspólne źródło: **plik wyników z więcej niż jednym modelem albo z metadanymi
pisanymi ręcznie**. Wszystkie dotychczasowe testy używały jednego modelu i `meta`
z tego samego harnessu, więc cała ta klasa była niewidoczna.

### (40) `podnies_max_tokens` — plan zależny od KOLEJNOŚCI modeli w pliku

```python
for model in dane["models"]:
    for r in model["quality"]["tasks"]:
        ...
        out[key] = {"nowy": nowy, "zuzyte": r.get("tokens_out"), ...}   # nadpisuje!
```

Dwa modele z tym samym zadaniem uciętym na różnej długości, ten sam plik:

| kolejność `models` | „zużyte” w raporcie | nowy limit |
|---|---|---|
| `[a(900), b(1500)]` | 1500 | 1250 |
| `[b(1500), a(900)]` | **900** | 1250 |

Limit ten sam, ale w drugim przypadku **za mały dla modelu `b`** — narzędzie
raportowało „zużyte 900”, czyli twierdziło, że limit 1250 wystarczy. Odwrócenie
listy modeli w pliku (co robi np. `merge`) zmieniało wynik audytu.

**Naprawa:** przy powtórzonym kluczu zostaje **najgorszy przypadek** (największe
zużycie i największy limit); „uciete” ma pierwszeństwo nad „na styku”. Limit ma
zmieścić najdłuższą odpowiedź, a nie ostatnio napotkaną.

### (41) `audit_max_tokens --przebieg` liczył REKORDY, nie ZADANIA

Ten sam klucz ucięty w dwóch modelach dawał dwa wpisy:

```
Zadań uciętych w przebiegu: 2        ← jedno zadanie
  matematyka  L2 mat-rownanie  zuzyte=900  limit=700
  matematyka  L2 mat-rownanie  zuzyte=1500 limit=700
```

`podnies_max_tokens` na **tym samym pliku** mówił „Zadan do podniesienia: 1”.
Dwa narzędzia, dwie różne liczby, ten sam przebieg — a licznik jest tu jedynym
sprawdzeniem, czy nic nie umknęło przy podnoszeniu limitów.

**Naprawa:** jedno zadanie = jeden wpis, z najgorszym zużyciem; dodatkowo
`quality` jako tekst (plik ręczny/scalony) jest pomijane zamiast wywalać
`AttributeError`.

### Bramki po §(16)–(41)

```
pytest:          326 passed (441,01 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dwadzieścia siedem** wad domkniętych od §16 (§16–§41). Wzorzec tej tury:
**„ten sam plik, inna kolejność / dwa narzędzia, dwie liczby”**. Wszystkie
dotychczasowe testy narzędzi używały plików jednomodelowych, więc kolejność
modeli nie miała znaczenia i nie było z czym porównać liczników.

**Sprawdzone bez regresji:** na realnym `results/bench-20261110-final.json` plan
podniesienia limitów jest identyczny przed i po poprawce (1 zadanie,
`git-cherry-pick 450 → 800`) — poprawka zmienia wynik tylko tam, gdzie wcześniej
zależał od kolejności.

### (42) `autobench --only` — plik istnieje, a komunikat obwinia katalog

Dopasowanie było **dokładne**:

```python
wanted = {o.lower() for o in only}
found = [m for m in found if wanted & {m.stem.lower(), clean_name(m).lower(), basename.lower()}]
if not found:
    raise FileNotFoundError("Nie znaleziono żadnych plików .gguf w podanym katalogu.")
```

Katalog z `Mistral-7B.Q4_K_M.gguf` (bez `--only` widoczny normalnie jako „Mistral-7B”):

```
--only Mistral    -> BŁĄD: Nie znaleziono żadnych plików .gguf w podanym katalogu.
--only Mistrall   -> to samo
```

Dwie rzeczy naraz: prefiks nazwy — naturalny sposób wyboru modelu — nie działał,
a komunikat wskazywał **katalog**, choć problem był we **filtrze**. Użytkownik
sprawdza ścieżkę, uprawnienia i miejsce na dysku, podczas gdy wystarczyło dopisać
`-7B`.

**Naprawa:** najpierw dopasowanie dokładne (zachowanie jak dotąd), potem po
fragmencie, bez rozróżniania wielkości liter. Przy braku trafienia komunikat mówi
wprost o `--only` i **wypisuje, co jest w katalogu**:

```
BŁĄD: Żaden plik .gguf nie pasuje do --only ['Mistrall'].
      W katalogu są: ['Llama-3-8B', 'Mistral-7B', 'Qwen3-30B-A3B']
```

**Sprostowanie do pomiaru:** w pierwszym odczycie zapisałem „rc = 0”, bo kod
wyjścia mierzyłem **po potoku** (`| tail`) — czyli kod `tail`, nie `autobench`.
Zmierzone bez potoku: rc było poprawne (2) przed naprawą i po niej. Test pilnuje
rc=2, ale nie twierdzi, że było inne. Zapisane, bo ta pomyłka jest w tej sesji
powtarzalna.

### Bramki po §(16)–(42)

```
pytest:          327 passed (414,47 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dwadzieścia osiem** wad domkniętych od §16 (§16–§42).

**Fixture'y przeniesione do repo:** `tests/fixtures/wielomodelowe/` (sześć plików
wyników: dwa modele, ucięte zadania, rozjazd modeli, `meta.host` jako tekst, różne
warunki przebiegu). Dotąd takie pliki powstawały w `/tmp`, który **nie przeżywa
między turami** — część dowodów z §40–§41 trzeba było odtwarzać z opisu.
Teraz dane wejściowe do testów są wersjonowane razem z kodem.

### (43) mini-SWE: `no tests ran` udawał pomiar, a „error” ginął w liczeniu

```python
passed = failed = 0
m = re.search(r"(\d+) passed", output)
m = re.search(r"(\d+) (?:failed|error)", output)      # tylko PIERWSZE trafienie
```

Dwa objawy z jednego wyrażenia:

| podsumowanie pytest | było | jest |
|---|---|---|
| `1 failed, 2 passed, 1 error` | 1 porażka (error ginął) | 2 porażki + 1 error |
| `2 errors in 0.12s` | 1 | 2 |
| `no tests ran in 0.00s` | `0/0` = „0,00%” | `zmierzone: False` |

Ostatni wiersz jest groźny, bo `no tests ran` pojawia się **realnie**: agent
„naprawia” moduł tak, że psuje jego import — pytest nie potrafi zebrać plików
testowych i nie uruchamia ani jednego. Raport pokazywał wtedy

```
testy 0/0 (0,00%)
```

czyli liczbę, która nie odróżnia „model nic nie zrobił” od „nie dało się ocenić”.
Przy porównywaniu modeli obie sytuacje ważą tyle samo, choć znaczą co innego.

**Naprawa:** każdy typ porażki liczony osobno (pytest wypisuje je w jednej linii
po przecinkach), a brak podsumowania daje `zmierzone: False`. Raport wypisuje
wtedy `nie zmierzono (błąd zbierania)` zamiast `0/0`, a `run_swe` zbiera nazwy
repozytoriów w `niezmierzone`.

### Uwaga o `tests_pct` — nie jest wadą, ale bywa mylące

`tests_pct` liczy udział **zdań w testach**, a `pct` — udział **rozwiązanych
repozytoriów**. Przy trzech repozytoriach różnej wielkości liczby się rozjeżdżają:

```
2/3 rozwiązanych repo  = 66,7%
18/50 testów           = 36,0%     ← duże nierozwiązane repo zabiera mianownik
```

Sprawdzone: raport i ranking używają `pct` (repozytoria), a `tests_pct` jest
wyłącznie informacją o szczegółowości oceny — więc **nie ma tu błędu**. Zostawione
jako komentarz w kodzie, żeby nikt nie „naprawił” tego przez podmianę licznika
w rankingu.

### Bramki po §(16)–(43)

```
pytest:          329 passed (584,94 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Dwadzieścia dziewięć** wad domkniętych od §16 (§16–§43).

To pierwsza wada z warstwy mini-SWE — dotąd nietkniętej przez żadną z 42
poprawek. Zmierzone bezpośrednio na prawdziwym repozytorium `slugify`
(`grade_repo`), nie na wymyślonym tekście podsumowania.

### (44) Piaskownica bash: kod z zadania pisał do PRAWDZIWEGO `/tmp`

```python
if _netns_available():
    cmd = ["unshare", "-rn"] + cmd        # tylko sieć, BEZ warstwy montowań
```

`run_python_sandboxed` montował tmpfs na `/home`, `/etc`, `/var`… i na `/mnt`.
`run_bash_sandboxed` nie miał **żadnej** z tych warstw. Zmierzone:

```
printf 'WYCIEKLO' > /tmp/confirm_escape.txt     → plik powstał w prawdziwym /tmp
python3 -c "open('/tmp/confirm_py.txt','w')…"   → to samo
```

Plik zostawał po zakończeniu oceny i był **wspólny dla wszystkich zadań** —
jedno zadanie mogło wpłynąć na wynik innego.

**Naprawa (trzy podejścia odrzucone po pomiarze):**

| podejście | co się stało |
|---|---|
| `mount tmpfs /tmp` | zasłania dane zadania (katalog roboczy jest w `/tmp`) → **wszystkie legalne testy bash spadały do 0%** |
| przeniesienie pracy do `/mnt/work` | `/mnt` jest niezapisywalny: `mkdir: Permission denied` |
| `_shq()` na całym `bash -c '…'` | cudzysłowy łamią `$1`: `cd: /nonexistent: No such file or directory` |

Ostatecznie: maski katalogów systemowych + praca w prywatnym katalogu pod
`/dev/shm`, tmpfs na `/tmp` zakładany **po** skopiowaniu danych, `umount` przed
skopiowaniem wyniku z powrotem. Ten ostatni szczegół też był błędem: bez `umount`
kopiowanie „z powrotem” trafiało w **zasłonięty** katalog (raport mówił
`powrot OK`, a pliki nie pojawiały się w katalogu oceny).

**Regresja, którą wywołała pierwsza wersja naprawy (7 porażek w pełnych bramkach):**
maskowanie całego `/etc` odcięło binarki. W tym obrazie `/usr/bin/awk` jest
symlinkiem **przez** `/etc/alternatives/awk`, więc skrypty używające `awk`
dostawały `EXIT=127` / `command not found`:

```
('bash-przetwarzanie', 0.0, 'skrypt się nie wykonał (EXIT=127): awk: command not found')
('linux-awk-suma',     0.0, 'skrypt się nie wykonał (EXIT=127): awk: command not found')
```

Zmierzone metodą eliminacji — maska po masce: tylko `/etc` psuł `awk`, żadna inna.
**Rozwiązanie:** nie maskować katalogu, a **poszczególne pliki** (`passwd`, `shadow`,
`sudoers`, `hosts`, `resolv.conf`) przez `mount --bind /dev/null`. `awk` działa,
`cat /etc/passwd` dalej odrzucany przez filtr.

Sprawdzone po naprawie: skrypty z `awk`/`grep`/`sort` dostają punkty, zero plików
poza katalogiem, `/etc/passwd` zasłonięty, 7/7 wcześniej porażonych testów wraca.

### (45) `localbench sandbox` nie sprawdzał ZAPISU poza katalogiem

Polecenie `sandbox` weryfikuje izolację sześcioma testami: `/home`, `/etc/passwd`,
zapis do `/home`, sieć, timeout, kod poprawny. Wszystkie dotyczyły **odczytu**
albo sieci. Nic nie sprawdzało, czy kod potrafi **pisać** poza katalogiem —
i właśnie ta luka była w #44. Dopisany test mierzy to bezpośrednio:

```python
_wynik = run_python_sandboxed(f"open({_znacznik!r},'w').write('x')", timeout_s=20)
_poza = os.path.exists(_znacznik)
checks.append({"test": "blokada zapisu poza katalog (/tmp)", "ok": not _poza, …})
```

Uwaga metodyczna: pierwsza wersja tego testu użyła `check()`, które podstawia
`print('PASS')` jako kod testowy — więc kod próbujący pisać poza katalog
kończył się „PASS” i test **przechodził mimo wycieku**. Dlatego sprawdzany jest
fakt powstania pliku, a nie kod wyjścia.

### Bramki po §(16)–(45)

```
pytest:          330 passed (528,92 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
```

**Trzydzieści jeden** wad domkniętych od §16 (§16–§45).

To pierwsze wady dotyczące **bezpieczeństwa wykonania**, nie poprawności raportu.
Obie dotyczyły tej samej warstwy co #43 (wykonywanie kodu), ale innego objawu:
tam chodziło o fałszywą liczbę, tu o realny zapis poza piaskownicą.

### (46) Urwany strumień wracał jako poprawna odpowiedź modelu

Serwer, który zamyka połączenie w połowie generowania, nie powoduje wyjątku —
`requests` kończy iterację normalnie. Zmierzone:

```
text='To jest urwane'   finish_reason=None   usage={'completion_tokens': 3,
                                                   'estimated': True}
```

Nic nie sygnalizowało błędu, więc rekord wchodził do **mianownika** jako „model
odpowiedział i nie trafił”:

```
answered_tasks=1   model_errors=0   coverage=100.0%   pct=0.0
```

Model tracił punkty za odpowiedź, której serwer nie dokończył. Przy modelach
długo „myślących” i serwerach ubijanych przez OOM to nie jest przypadek
teoretyczny — a wynik zależy wtedy od infrastruktury, nie od modelu.

**Naprawa:** poprawnym sygnałem końca jest `finish_reason`, `[DONE]`, `usage`
albo `timings`. Brak wszystkich czterech przy niepustej treści = przerwany
strumień → `LLMError` (błąd infrastruktury, wyłączony z mianownika).

**Regresja przy pierwszej wersji:** warunek nie uwzględniał `[DONE]`, więc
serwer wysyłający tylko `data: [DONE]` (typowy dla API OpenAI-compatible) był
traktowany jako urwany. Wykryte przez istniejący test.

**Dwie atrapy w testach symulowały urwany strumień** — nie wysyłały `[DONE]`,
bo wcześniej nie było to potrzebne. Po naprawie stały się niepoprawnymi
serwerami, więc dostały jawne `yield b"data: [DONE]"` z komentarzem, dlaczego.

### (47) Raport padał na wartościach, które sam umie czytać

**Objaw (zmierzony):** plik wynikowy pisany ręcznie albo po uszkodzonym `merge`
wywracał **cały** raport Markdown i konsolę — surowym tracebackiem, rc=1:

```
{"quality": "to nie obiekt"}          -> AttributeError: 'str' object has no attribute 'get'
{"swe": {"pct": "45,5"}}              -> TypeError: '>' not supported between 'float' and 'str'
{"quality": {"coverage_pct": "abc"}}  -> ValueError: could not convert string to float
```

**Przyczyna:** dwie osobne luki w tym samym module.
1. `(m.get("quality") or {})` broni tylko przed `None`. Wartość tekstowa przechodziła
   przez `or {}` i wybuchała na `.get()` — w 36 miejscach `report.py`.
2. Werdykty (`winner`, „Najlepszy w mini-SWE”) liczyły `max()` po **surowych**
   wartościach. `_fmt`/`_liczba` obok już konwertowały tekst („45,5”), ale ranking
   nie — przy mieszance typów `TypeError`, a przy samych tekstach **cichy zły
   werdykt** („45.5” > „9.0” leksykalnie).

**Naprawa:** `_obiekt(v)` (zły typ → pusty słownik) w każdym miejscu, gdzie raport
wchodzi w warstwę wyniku, oraz `_jak_liczba()`/`_pokrycie_znane()` przed każdym
`max()`. Zła wartość jest **pomijana**, nie wygrywa rankingu i nie wywraca raportu.

### (48) `stream=False`: tekst zdublowany i brak kontroli sygnału końca

**Objaw (zmierzony):** serwer, który ignoruje `stream: false` i odpowiada SSE:

```
'data: {"choices":[{"delta":{"content":"Odpowiedz"}}]}\n\ndata: [DONE]'
->  r.text == 'Odpowiedz jest dobra.Odpowiedz jest dobra.'
```

Ten sam tekst trafiał do odpowiedzi **dwa razy**: raz z przechwyconych `parts`,
drugi raz z `data["choices"]` zbudowanego z tych samych fragmentów.

Druga, poważniejsza strona: ta ścieżka **nie miała żadnej kontroli sygnału końca**
— poprawka #46 objęła wyłącznie `stream=True`. Odpowiedź nie-streamowa bez
`finish_reason`, `[DONE]`, `usage` i `timings` wracała jako pełnoprawna
odpowiedź modelu.

**Naprawa:** po przechwyceniu SSE `data` uzupełnia tylko metadane (treść jest już
w `content_parts`), a na końcu gałęzi nie-streamowej stoi ten sam warunek czterech
sygnałów co w #46 — bez żadnego z nich: `LLMError("przerwana odpowiedź …")`.

### (49) `report`/`answers`: warstwa złego typu → traceback albo cichy zły wynik

**Objaw (zmierzony):** plik z `"quality": "to nie obiekt"`:

* `localbench report plik.json` → `AttributeError: 'str' object has no attribute 'get'`
  z wnętrza `report.write_markdown`, rc=1, **bez wskazania pliku**,
* `localbench answers plik.json` → „Zapisano: …-szczegoly.md”, rc=0 — czyli
  **cichy zły wynik**: wpis wyglądał, jakby nie miał żadnych zadań.

**Przyczyna:** `merge`, `resume` i `answers --errors-only` mają sprawdzenie typów
warstw od §B.4.5, ale wspólny loader `_wczytaj_wynik` (używany przez `report`
i pełny `answers`) sprawdzał tylko, czy `models` to lista obiektów.

**Naprawa:** loader odrzuca plik, jeśli `quality`/`swe`/`speed` nie jest obiektem,
i mówi **w którym wpisie** (nazwa modelu) oraz **ile** takich wpisów jest.
Kod wyjścia 2, tak jak w `merge`/`resume`.

### (50) LM Studio z natywnymi `stats` opisywany jako „szacunek z zegara”

**Objaw (zmierzony):** raport z przebiegu przez `/api/v0` (natywne statystyki
LM Studio) miał nagłówek:

```
## 3. Wydajność (tok/s szacowane — serwer bez natywnych `timings`)
**Uwaga:** ten serwer nie zwraca natywnych `timings` … nie są porównywalne 1:1 …
```

Czyli **dokładnie odwrotność prawdy**: `stats` z `/api/v0` to pomiar silnika
(`tokens_per_second`, `time_to_first_token`), a nie zegar klienta.

**Przyczyna:** klasyfikacja źródła była binarna — „`timings` w tekście?”.
`throughput_source` = `serwer (LM Studio /api/v0 stats)` nie zawiera „timings”,
więc wpadło w `estimated`. Dodatkowa pułapka: `"LM Studio".lower()` to
`"lm studio"` **ze spacją** — test `"lmstudio" in s` był zawsze fałszem, więc
nawet dopisana gałąź nie działała (wykryte pomiarem, nie czytaniem kodu).

**Naprawa:** trzy klasy źródła (`timings` / `lm studio` / `szacunek`) + osobny
nagłówek dla „brak natywnego źródła”. Prawdziwy szacunek dalej jest oznaczony —
pilnuje tego istniejący `test_report_marks_estimated_throughput`.

### (51) `check_stdout` dawał PASS programowi, który się wywalił

**Objaw (zmierzony):**

```
check_stdout({"passed": False, "output": "Segmentation fault"}, [],
             wymagaj_passed=False)  ->  (True, "PASS")
```

**Przyczyna:** `all(...)` po pustym `zip` jest prawdziwe, więc przy pustej liście
oczekiwań warunek `len(got) >= len(want) and all(...)` przechodził **zawsze**.
Trafiało to zadania `code` z samym `expected_stdout` (bez `test_code`), gdzie
`_ocen_blok_python` celowo woła `wymagaj_passed=False` — program, który padł
i nic nie wypisał, dostawał pełny punkt.

**Naprawa:** puste oczekiwania = nie ma czego porównywać, liczy się **wyłącznie**
to, że program się wykonał (`wynik_ok()`: kod wyjścia 0, brak timeoutu/błędu
uruchomienia). Do tego `run_python_sandboxed` zwraca teraz `returncode` — bez
niego „wykonał się” i „padł” były nieodróżnialne (obie sytuacje dają `passed=False`
i puste wyjście).

### (52) mini-SWE: pad serwera liczył się jak „model nic nie naprawił”

**Objaw (zmierzony):** serwer padający od pierwszego kroku agenta:

```
run_swe:  solved: 0 / 1, pct: 0.0, niezmierzone: []
repos[0]: error: "błąd modelu w kroku 1: … odmowa połączenia"
          grade:  zmierzone=True, testy 4/6
```

Czyli **pełnoprawny wynik 0%** za to, że serwer nie odpowiadał.

**Przyczyna:** `run_repo` łapał `LLMError` jako `error`, ale i tak uruchamiał
`grade_repo` na **nietkniętym** repozytorium. Ukryte testy częściowo przechodzą
na kodzie wyjściowym (4/6, 4/9, 4/8 — zmierzone dla trzech repozytoriów),
więc wynik wyglądał jak uczciwa porażka modelu. `run_swe` sumował to do
mianownika `total`. To ten sam błąd, który w warstwie jakości jest wyłączony
z mianownika od #16–#25 — mini-SWE był jedyną warstwą bez tego rozróżnienia.

**Naprawa:** przy błędzie infrastruktury ocena **nie jest wykonywana**
(`zmierzone=False`, `tests_total=0`, `error_infra=True`), a `run_swe` liczy
`total` wyłącznie z ocenionych repozytoriów. Pominięte trafiają do
`infra_error_repos` / `infra_errors` i są widoczne w tabeli raportu
(„— błąd infrastruktury (poza mianownikiem)”), w sekcji „co poszło nie tak”,
w raporcie szczegółowym (⚠️ zamiast ❌) i w podsumowaniu konsoli.
Model z zerem ocenionych repozytoriów nie może też zostać „najlepszy w mini-SWE”,
a w tabeli ma `-` zamiast `0.00%` (przy okazji tej samej klasy co #47:
„0.00%” przy zerze ocenionych to nie wynik, tylko brak pomiaru).

### (53) mini-SWE: agent dostawał PEŁNE `os.environ` harnessu (sekrety)

**Objaw (zmierzony):** z `OPENAI_API_KEY` ustawionym w procesie benchmarku:

```python
sb.run('python -c "import os;print(os.environ.get(\'OPENAI_API_KEY\'))"')
->  sk-SEKRET-TESTOWY-123
```

Agent mini-SWE ma narzędzie `run` z `python -c`, więc allowlista poleceń
(`python`, `pytest`, `ls`, …) **niczego nie chroni** — treść polecenia jest
dowolnym kodem. Wystarczyło, że model poprosi o `os.environ`, a sekret trafiał
do odpowiedzi, do historii rozmowy i do pliku wyników.

**Przyczyna:** `subprocess.run(env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})`
— jedyne miejsce w projekcie z pełnym środowiskiem. Piaskownica oceny
(`sandbox._clean_env`) od dawna czyści sekrety, PYTHONPATH i proxy.

**Naprawa:** agent dostaje to samo czyste środowisko co kod oceniany
(`_clean_env` + katalog interpretera w `PATH`, żeby `pytest` dalej działał),
a `TMPDIR` wskazuje katalog tymczasowy zadania — więc kod agenta nie pisze
do prawdziwego `/tmp` (ta sama klasa wycieku co #44/#45, tu przez podproces).

### (54) mini-SWE: po ostatnim kroku budżetu agent nie dostawał żadnej informacji

**Objaw:** przy `swe_budget_steps=2` agent wykonywał dwie akcje i pętla kończyła
się **bez komunikatu**: akcje ostatniego kroku zostały wykonane, ale
`finished=False`, brak `finish`, a w `trace` nic nie mówiło, że budżet się
skończył. W raporcie wyglądało to jak „agent sam się poddał”.

**Naprawa:** ostatni krok dopisuje jawny wynik
`BUDŻET WYCZERPANY: to był ostatni z N kroków — zmiany w plikach zostają, ale
akcja finish nie zostanie już wykonana` (w `trace`, więc widoczny w raporcie),
żeby „przestał odpowiadać” i „skończył mu się budżet” były rozróżnialne.

### (55) `static_eval.trafienie` — liczba dziesiętna trafiała w ŚRODEK innej liczby

**Objaw (zmierzony):**

```python
trafienie("1.1", "wynik 21.15")                       -> True
must_have(["1.1", "norweski"])("yaml 21.15 norweski") -> (1.0, "ok")
trafienie("273.15", "1273.15")                        -> True
trafienie("3.5", "vram 13.5 gb")                      -> True
```

**Przyczyna:** granicę „wzorzec nie stoi w środku większej liczby” sprawdzał
warunek `wzorzec.isdigit()`. Liczby dziesiętne (`1.1`, `273.15`, `3.5`) szły
zwykłą ścieżką `w in body`, czyli jako **podciąg**. Odpowiedź z inną liczbą
zbierała pełny punkt — a to najprostszy sposób, w jaki model „trafia” bez
podania wyniku.

**Naprawa:** lookaround cyfrowy dla każdego wzorca, który **zaczyna się lub
kończy** cyfrą (nie tylko całkowicie cyfrowego). Lewa granica: brak cyfry
i brak `[.,]` przed cyfrą (`…1.1` w `21.15`). Prawa: brak cyfry i brak `[.,]`
przed cyfrą (`1.1` w `1.15`).

**Pułapka naprawy (zmierzona, wycofana):** pierwsza wersja zamieniała
w `_norm` **globalnie** `,`→`.` (patrz #57). To zepsuło wzorce LIST: `2,3,4,3`
stawało się `2.3.4.3`, a referencja `instr-u-wieloetapowe` spadała z `1,0`
do `0,8` („brak: 4,3”). Wniosek: przecinek między cyframi bywa **i**
separatorem dziesiętnym, **i** separatorem listy — rozstrzyga kontekst.

### (56) `answers_report.write_csv` — CSV injection: odpowiedź modelu wykonywała się w Excelu

**Objaw (zmierzony):** plik `<przebieg>-szczegoly.csv` jest reklamowany jako
„do Excela / pandas”, a kolumna `answer` to **surowa odpowiedź modelu** (dane
z zewnątrz). Odpowiedź `=HYPERLINK("http://evil","klik")` trafiała do komórki
dosłownie:

```
=HYPERLINK("http://evil","klik")
+1+1
@SUM(A1)
```

Po otwarciu w Excelu / LibreOffice to **żywe formuły**: link, obliczenie,
odwołanie do arkusza. Klasyczny CSV injection — wektor przez treść, którą
dostarcza oceniany model.

**Naprawa:** `_bezpieczna_komorka` poprzedza apostrofem (`'`) każdą wartość
zaczynającą się od `= + - @ \t \r \ufeff` (apostrof w CSV to „traktuj jako
tekst”, a nie część wartości). **Wyjątek — czyste liczby** (`-2`, `+3.5`)
zostają bez zmian: apostrof zamieniłby liczbę w tekst i zepsuł plik do analizy.

### (57) `static_eval._norm` — martwy regex przecinka dziesiętnego

**Objaw (zmierzony):**

```python
re.sub(r"(?<=[\d]),(?=[\d])", ",", t)   # podmienia "," NA ","
_norm("VRAM 3,5 GB")                       -> "... 3,5 ..."
trafienie("3.5", _norm("VRAM 3,5 GB"))     -> False
```

Regex był **martwy od początku**: zamieniał przecinek na przecinek. Cztery
zadania rejestru mają liczbę dziesiętną **wyłącznie po kropce**
(`yaml-h-norweski` 1.1, `yaml-h-klucz-liczbowy` 1.0, `json-v-jcs-kanonicalny`
1.0, `prog-h-float-w-kluczu` 0.30000000000000004) — więc **poprawna polska**
odpowiedź „1,1” dostawała zero.

**Naprawa:** wariant liczby tworzony przy **porównaniu** konkretnego wzorca,
nie globalnie: gdy wzorzec jest liczbą z kropką (`\d+\.\d+`), dodatkowo
szukamy wariantu z przecinkiem. Wariant z przecinkiem **nie** jest rozszerzany
w drugą stronę (`4,3` → `4.3`), bo dopisanie go dawało trafienie w
niepowiązane `3, 2, 4` (fałszywy punkt — zmierzone).

### (58) Narzędzie audytu zgłaszało fałszywy problem (polski zapis liczby)

**Objaw (zmierzony):** `audit_answers` raportował `FAIL llm-tokenizacja`:

```
- brak konceptu #3 (relacja): wynik 1.00, oczekiwano 0.00-0.99
```

**Przyczyna:** `_drop_concept_conservative` usuwa z odpowiedzi słowa konceptu,
żeby sprawdzić, czy ocena spadnie. Koncept „relacja” ma wzorce `4`, `0.75` —
a w referencji jest **`0,75`** (przecinek). Usunięcie tekstu „0.75” nic nie
robiło, więc koncept **zostawał**, ocena słusznie wynosiła 1,00, a audyt
interpretował to jako wadę ewaluatora. Fałszywy alarm — i to on maskowałby
prawdziwe problemy w tym pliku.

**Naprawa:** przy każdej liczbie usuwamy **oba** warianty separatora
(`0.75` i `0,75`). Po naprawie: 1786/1786 czystych.

**Wniosek metodyczny:** narzędzie kontrolne też jest kodem i też ma błędy.
Fałszywy alarm jest gorszy od braku alarmu, bo uczy ignorować raport.

### (59) Granica wzorca była symetryczna — potęga `1,222^10` przestawała pasować

**Objaw (zmierzony, skutek uboczny #55):** po dołożeniu lookaroundów po obu
stronach wzorzec „1,222^” **nie trafiał we własną odpowiedź**:

```python
trafienie("1,222^", "P = 1,222^10")   -> False
```

Zadanie `prawd-u-ruina-gracza` straciło punkt: próbka `s9 = "1,222^"` spadła
z `0,40` na `0,20` (grupa „potęg” przestawała pasować), a `rubric_hash`
w manifeście się zmienił. Kara dla **poprawnej** odpowiedzi.

**Przyczyna:** prawa granica była kopią lewej (`(?![.,]\d)`). Wzorzec
kończący się znakiem `^` wymagał braku cyfry po `^` — czyli zabraniał
dokładnie tego, co jest poprawną notacją potęgi.

**Naprawa:** granica **asymetryczna**. Lewa strona dokleja się do liczby
(`112` = …+1+1+2), więc pilnujemy cyfr. Prawa strona dokleja się do
**wyrażenia** (`1,222^10`, `112 n`), więc pilnować trzeba tylko cyfry i
separatora dziesiętnego. Wzorzec kończący się nie-cyfrą (`^`) nie ma prawej
granicy wcale.

### (60) mini-SWE: UKRYTE testy dostawały pełne `os.environ` (sekrety)

**Objaw (zmierzony):** #53 naprawiło środowisko **pracy** agenta
(`Sandbox._env`), ale etap **oceny** miał nadal
`env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}`. Kod agenta, kopiowany do
katalogu oceny i importowany przez ukryty test, widział sekrety procesu:

```
OPENAI_API_KEY=sk-SEKRET-GRADE python -c 'grade_repo(...)'
->  kod agenta zapisał: OPENAI_API_KEY=sk-SEKRET-GRADE
                        ANTHROPIC_API_KEY=sk-ant-SEKRET
```

Agent nie musi nic wypisywać — wystarczy, że jego kod przy imporcie zapisze
`os.environ` w miejsce, które potem odczyta (albo że test niechcący importuje
moduł agenta). To ta sama klasa co #53, tylko o krok dalej: naprawa objęła
jedną ścieżkę, a druga została.

**Naprawa:** `_env_oceny()` — to samo czyszczenie co w ocenie zadań
(`sandbox._clean_env`) plus katalog interpretera w `PATH` (żeby `pytest` się
znalazł) i `PYTHONDONTWRITEBYTECODE`.

**Sprawdzone w obie strony:** prawdziwe repozytoria dają **identyczne wyniki**
jak przed naprawą (slugify 4/6, password-policy 4/9, ledgerlite 4/8) — czyli
`pytest` dalej się uruchamia i mierzy.

### (61) mini-SWE: wyjątek inny niż `LLMError` przerywał CAŁY przebieg

**Objaw (zmierzony):** pętla agenta łapała wyłącznie `LLMError`. Klient rzucający
`RuntimeError` (np. przy złym JSON-ie z serwera) leciał przez `run_repo` do
`run_swe`:

```
!!! CAŁY PRZEBIEG 3 REPO PADŁ: RuntimeError -> nieoczekiwany błąd klienta
    => model dostaje ZERO w rankingu, choć to błąd klienta, nie modelu
```

Jedno repozytorium z trzech wywalało wynik **wszystkich**. Dodatkowo `grade`
było przypisane tylko w dwóch gałęziach `try`, więc każda inna ścieżka kończyła
się `NameError: grade` — czyli zamiast wyniku dostawało się wyjątek z wnętrza
obsługi wyjątku (kandydat J z listy wcześniejszych obserwacji).

**Naprawa dwupoziomowa:**
1. `run_repo`: `except Exception` → błąd trafia do wyniku jako infrastruktura
   (`zmierzone=False`, `error_infra=True`), więc repo wypada z mianownika,
   ale przebieg istnieje i widać, co się stało.
2. `run_swe`: druga linia obrony — nawet gdy `run_repo` zawiedzie w miejscu
   nieprzewidzianym, pozostałe repozytoria **muszą** się policzyć.

**Zmierzone po naprawie:** 3 repo, mix `LLMError` i `RuntimeError` →
`0/0`, `infra_error_repos = [slugify, password-policy, ledgerlite]`,
a w `infra_errors` **rozróżnione** „błąd modelu w kroku 1: pad serwera”
i „nieoczekiwany błąd w kroku 1: RuntimeError: zły JSON z serwera”.

### (62) `report.py`: ujemny `decode_tps` kładł CAŁY raport

**Objaw (zmierzony):** model z `decode_tps = -5` (błąd pomiaru albo ręcznie
wpisany plik) wywalał generowanie raportu:

```
TypeError: '>' not supported between instances of 'complex' and 'float'
```

**Przyczyna:** `speed_models` filtrowało `if s` — a `-5.0` jest **prawdziwe**,
więc przechodziło dalej. W `bal = (q/100) * (d/max_decode) ** 0.5` dzielenie
ujemnej przez dodatnią daje ujemną, a `(-x) ** 0.5` w Pythonie zwraca liczbę
**zespoloną**. Porównanie `complex > float` rzuca `TypeError` i raport nie
powstaje w ogóle — nie tylko sekcja.

**Naprawa:** prędkość odczytu musi być **dodatnia** (`s is not None and s > 0`);
w pętli `d <= 0 or max_decode <= 0` → pomiń. Druga poprawka w tym samym miejscu:
`not d` **nie wystarczało**, bo `not -5.0` to `False` — pierwsza wersja poprawki
dalej padała (sprawdzone i złapane).

**Zachowanie po naprawie:** ujemny pomiar jest pomijany (model nie może być
„najszybszy”), a gdy **wszystkie** pomiary są zerowe, sekcja kompromisu jest
pomijana zamiast dzielić przez zero.

### (63) `check_stdout` dawał PASS programowi, który wypisał wynik i się wywalił

**Objaw (zmierzony):** porównanie było `len(got) >= len(want)` + `zip` po
pierwszych liniach, więc **każdy nadmiar** przechodził:

```
{"passed": True, "output": "3\nTraceback (most recent call last):"}  -> PASS
{"passed": True, "output": "3\nBŁĄD: nie znaleziono pliku"}         -> PASS
{"passed": True, "output": "3\n42\n99\nxxx"}                       -> PASS
```

Wystarczyło, że poprawny wynik był **przed** błędem.

**Naprawa:** nadmiar po oczekiwanych liniach jest sprawdzany. Ślad błędu
(`Traceback`, `Segmentation fault`, `core dumped`, `*Error`, `terminate called`,
`double free`, …) unieważnia wynik. Zwykła diagnostyka („debug: x=5”) daje PASS
z jawną informacją o nadmiarowych liniach, a nie ciche „PASS”.

**Uwaga o fałszywych alarmach:** wzorce są wąskie celowo — „error: 0” w poprawnej
odpowiedzi **nie** unieważnia wyniku (test to sprawdza). Szerokie `"error" in ln`
karałoby za treść zadania.

### (64) `run_native` nie zwracał `returncode` — sygnał śmierci był niewidoczny

**Objaw (zmierzony):** ten sam program w języku natywnym:

```c
printf("Suma: 5050\n"); fflush(stdout); *(int*)0 = 1;
```

wypisywał poprawny wynik, po czym dostawał SIGSEGV. `run_native` zwracał
`{"passed": False, "output": "Suma: 5050"}` — **bez** `returncode`. A ścieżka
natywna woła `check_stdout(..., wymagaj_passed=False)`, czyli `passed` (i kod
wyjścia) było **całkowicie ignorowane**. Efekt: `check_stdout(["Suma: 5050"])`
→ `(True, "PASS")` dla programu, który padł.

To dokładnie ta sama klasa co #51 („brak sygnału końca = sukces”), tylko sygnał
był obecny w procesie i wyrzucany po drodze.

**Naprawa:**
1. `run_native` dokłada `returncode` do wyniku (dla C/C++/Javy).
2. `check_stdout` sprawdza `wynik_ok(result)` **także** przy
   `wymagaj_passed=False` — kod wyjścia ≠ 0 albo TIMEOUT/błąd uruchomienia
   unieważnia wynik.

**Sprawdzone:** 39/39 zadań natywnych przechodzi na referencji (C, C++, Java,
Kotlin) — poprawka nie karze poprawnych programów.

### (65) JEDEN `PermissionError` z ewaluatora zabijał CAŁĄ warstwę jakości

**Objaw (zgłoszony realnym przebiegiem na Windows, 1786 zadań, `mistral-7b-instruct-v0.3`):**

```
     23/1786   1%   B   aws-cli-s3   aws   ...
  !! błąd: PermissionError: [WinError 5] Access is denied:
     'C:\Users\Archi\AppData\Local\Temp\lb-native-zi_nlzi1\answer.exe'

1  mistralai/mistral-7b-instruct-v0.3  -  -  -  -  -  5.3 min  BŁĄD: PermissionError…
```

Zadanie numer **23 z 1786** zakończyło cały przebieg. Antywirus/indeksator
trzymał świeżo skompilowany `answer.exe`, więc uruchomienie dostało odmowę
dostępu — i to wystarczyło.

**Przyczyna (zmierzona):** asymetria między trybami.

```python
# serialny (DOMYŚLNY)  — bez try:
rec = _run_one_task(client, model, settings, task, …)      # PermissionError ucieka

# równoległy — w try:
try:    rec = fut.result()
except Exception as exc:
    rec = {…, "_infra": "llm"}                             # ale liczony jako BŁĄD MODELU
```

Zmierzone na atrapie ewaluatora: `concurrency=1` → `PermissionError` zabija
całą warstwę; `concurrency=2` → 20 rekordów, ale wszystkie jako
`model_errors=20`. Czyli tryb domyślny był najsłabiej chroniony, a tryb
równoległy **obwiniał model** za awarię środowiska.

**Naprawa:**
1. `_rekord_awarii()` — wspólna ścieżka dla obu trybów, więc serial i
   równoległy zachowują się identycznie.
2. Klasyfikacja: `PermissionError`/`OSError`/`MemoryError` → `_infra="toolchain"`
   (zadanie **wypada z mianownika**). Wszystko inne zostaje błędem modelu, bo
   nie umiemy wykazać, że to nie on.

**Bramka bezpieczeństwa:** `slow_streak` (3 błędy pod rząd) liczy tylko błędy
modelu — pominięcia środowiskowe go nie zerują, ale też nie zwiększają:
zmierzone 20 pominięć pod rząd → `przerwano=False`.

### (66) Podsumowanie pokazywało „-” zamiast „nie oceniono ANI JEDNEGO zadania”

**Objaw (ten sam przebieg):** po awarii z #65 model miał w podsumowaniu
**jedno** zadanie i pustą kolumnę jakości:

```
#  Model                               Jakość  mini-SWE  decode t/s …
1  mistralai/mistral-7b-instruct-v0.3  -       -         -
```

`pct` liczy się tylko z zadań ocenionych, więc `max == 0` dawało `-`. Ale `-`
czytane jest jako „brak danych o modelu”, a nie „środowisko nie pozwoliło
ocenić **niczego**, na 1786 zadań”.

**Naprawa:** `_jakosc_komorka()` rozróżnia trzy sytuacje, które wcześniej
wyglądały identycznie:

| Stan | Wcześniej | Teraz |
|---|---|---|
| oceniono, wynik 63,5% | `63.50%` | `63.50%` |
| oceniono, naprawdę 0% | `0.00%` | `0.00%` |
| `max == 0`, 1786 pominięć środowiska | `-` | **`n/d (1786 pominięte)`** |
| `max == 0`, N bez odpowiedzi | `-` | **`n/d (N bez odpowiedzi)`** |
| brak jakichkolwiek danych | `-` | `-` |

### (67) Przerwany przebieg gubił WSZYSTKIE ocenione odpowiedzi (`"quality": {}`)

**Objaw (zmierzony na przesłanym pliku `bench-20261114-231035.json`):**

```json
"models": [{
  "name": "mistralai/mistral-7b-instruct-v0.3",
  "quality": {},                                    <-- ZERO rekordów
  "swe": null, "speed": null,
  "errors": ["PermissionError: [WinError 5] Access is denied: '…\\answer.exe'"],
  "timings": {"total_s": 320.8}
}]
```

Przebieg przerwał się na zadaniu **23 z 1786**. Przez 320,8 s model odpowiadał,
a 22 odpowiedzi zostały **policzone** — i nie trafiły nigdzie: nie do JSON-a,
nie do raportu, nie do CSV. Plik mówi tylko „był jeden PermissionError”.

**Przyczyna:** `run_quality` zbiera rekordy w liście i zwraca je **na końcu**
funkcji. `runner` zapisuje wynik dopiero po zwróceniu — więc wyjątek w środku
pętli (niezależnie od #65) unicestwiał całą pracę. To ta sama klasa co #54
(„agent nie dostaje informacji po ostatnim kroku”), ale po stronie **danych**:
wynik istnieje w pamięci i nie ma go na dysku.

**Naprawa:** `checkpoint_path` w `run_quality` — zapis po **każdym** zadaniu
(w obu trybach, bo siedzi w `_zapis`):

```
results/checkpoint-<stamp>-<model>.json
{"format": 1, "model": "mistral-7b", "total": 1786, "zapisano": 22, "tasks": […]}
```

Zapis jest **atomowy** (`tmp` + `os.replace`), a błędy wejścia/wyjścia są
połykane: checkpoint jest wygodą, nie może zamienić udanego przebiegu w porażkę.
`runner` odnotowuje ścieżkę w `quality.checkpoint`.

**Domknięcie pętli:** `resume` rozumie teraz format checkpointu (ma `tasks` na
wierzchu i nie ma `models`) — wcześniej odmawiał scalenia pliku, który sam
produkuje. Sprawdzone: `checkpoint` z 2 zadaniami + puste `quality` →
`Scalono 2 zadań (2 ocenionych)`.

**Czego NIE da się zrobić:** Twojego pliku nie odzyskamy — nie ma w nim ani
jednej odpowiedzi. Checkpoint powstaje **przed** stratą, nie po.

### (68) KLUCZ ODPOWIEDZI BYŁ OBIEKTYWNIE ZŁY — `rozum-zbiornik`

**Objaw (znaleziony przez ocenę zewnętrzną, potwierdzony własnym pomiarem):**

```
1/6 + 1/12 - 1/8 = 4/24 + 2/24 - 3/24 = 3/24 = 1/8 zbiornika na godzinę
=> zbiornik napełnia się w 8 GODZIN
```

Zadanie miało `number_is(4.8, tol=0.05)`, a `expect` twierdził „= 5/24”.
Zmierzone: `"8 godzin" → 0.0`, `"4.8" → 1.0`.

**Dlaczego bramki tego nie złapały:** `validate_tasks` sprawdza, czy
*referencja* zgadza się z *kluczem*. Tutaj oba były złe **w ten sam sposób**,
więc kontrola spójności przechodziła. To granica samo-testów: zgodność
referencji z kluczem nie jest niezależną weryfikacją treści.

**Naprawa:** dane zadania zmienione na krany 6 h i 12 h oraz odpływ 9 h
(1/6 + 1/12 − 1/9 = 5/36, czyli 36/5 = **7,2 h**). Powód zmiany danych,
a nie tylko klucza: przy odpowiedzi 8 h prompt zawierał „w 8 godzin”, więc
**sam prompt zaliczał zadanie** — złapały to testy `no_task_scored_by_its_own_prompt`
i `test_prompt_nie_placi_za_przepisanie_tresci`.

**Sprawdzone:** dwa pozostałe zadania o zbiorniku (`mat-hard-3-zbiornik`,
`v-top-zbiornik-trzy-krany`) są arytmetycznie poprawne — policzone niezależnie.

### (69) Kod oceniany mógł OSZUKAĆ WŁASNĄ OCENĘ (`print('PASS')`)

**Objaw (znaleziony przez ocenę zewnętrzną):**

```python
print('PASS')
raise SystemExit(0)
```

→ **1.0** za `kod-fizzbuzz`. A poprawna implementacja → **0.0** (prompt wymaga
funkcji `fizzbuzz(n)`, a `test_code` sprawdzał tylko wypisanie liczb).

**Przyczyna — trzy błędy naraz:** kod modelu i `test_code` lądowały w JEDNYM
pliku, kod wykonywał się PIERWSZY, a sukces = kod wyjścia 0 + `"PASS" in out`.

**Naprawa:**
1. Kod modelu → `solucja.py` (importowany), testy → `test_ocena.py`.
   `SystemExit` przy imporcie jest łapany i oznacza porażkę.
2. Marker sukcesu jest unikalny (`__LB_GRADER_OK_7f3a9c__`), nie `"PASS"` —
   model nie może go wypisać, bo nie zna go z treści zadania.
3. `test_code` z rejestru pisał `assert fizzbuzz(15) == …` na nazwie globalnej;
   po rozdzieleniu trzeba wyeksportować nazwy publiczne (`globals().update`),
   ale **nie nadpisywać** tego, co test już ma (inaczej zadanie meta
   `kod-test-jednostkowy` spadało z 1.0 do 0.0).
4. Zadania meta (te, których `test_code` czyta `__file__` i dzieli plik)
   dostają układ scalony — rozpoznanie po treści `test_code`, nie po nowym polu,
   żeby nie zmieniać kryteriów.

**Sprawdzone:** 68/68 zadań kodowych na referencji, 5 wariantów oszustwa → 0.0.

### (70) mini-SWE: agent mógł PODSZYĆ SIĘ POD pytest

**Objaw (znaleziony przez ocenę zewnętrzną):** dodanie do repo pliku
`pytest.py` zawierającego `print('1 passed')` dawało
`passed=True, tests_passed=1` — **bez naprawienia ani jednej linii kodu**.
Ukryte testy nie uruchomiły się wcale.

**Przyczyna:** `python -m pytest` szuka modułu `pytest` **najpierw w cwd**,
a cwd to katalog z kopią pracy agenta.

**Naprawa:** `python -I -m pytest` — `-I` usuwa cwd z `sys.path`, więc
znajdowany jest PRAWDZIWY pytest z instalacji.

**Sprawdzone:** podszycie → 4/8 (prawdziwe testy), trzy repozytoria SUITE →
identyczne wyniki co przed naprawą (4/6, 4/9, 4/8).

### (71) Piaskownica REKLAMOWAŁA izolację, której nie miała

**Objaw (znaleziony przez ocenę zewnętrzną, potwierdzony):**

```
kod: print(open('/tmp/obcy-…/sekret.txt').read())
ścieżka awaryjna (Windows) -> output = 'TAJNE-DANE-HOSTA', safe = True
sandbox_status() na Windows -> memory_limit_mb: 1024
```

Trzy kłamstwa naraz:
* `_limits_kwargs()` na Windows zwraca `{}` — limit pamięci **nie jest wymuszany**,
  a `sandbox_status()` raportował `memory_limit_mb: 1024`,
* brak przestrzeni nazw → kod działa jako ten sam użytkownik i **widzi cały dysk**,
* `safe: True` znaczyło tylko „nie wykryto PRÓBY wyjścia”, a czytane było jako
  „nie ma dostępu”.

**Naprawa:**
1. `sandbox_status()` mówi prawdę: `os_isolation`, `memory_limit`,
   `fs_isolation`, `host_security` + `honest_note` (zdanie wprost).
2. Wynik dostaje `isolated` — realny stan wymuszenia.
3. **Fail closed:** bez izolacji hosta kod wykonawczy **nie jest uruchamiany**
   (`LOCALBENCH_UNSAFE_EXEC=1` świadomie zdejmuje blokadę). Zadanie wypada
   z mianownika jak przy braku kompilatora — zamiast udawać pomiar.

### (72) Pokrycie liczone względem ZAPISANYCH, nie WYBRANYCH zadań

**Objaw (zmierzony dokładnie jak w ocenie):** wybrano 100 zadań, model
odpowiedział na 30, potem padły 3 odpowiedzi i pętla się przerwała:

```
przed: expected_tasks = 33, coverage_pct = 90,91%   <- bramka raportu ma próg 90%
po:    planned_tasks = 100, coverage_pct = 30,0%, not_sent_tasks = 67
```

67 zadań, których **nigdy nie wysłano**, znikało z rachunku. Taki przebieg
przechodził jako pełnowartościowy.

### (73) `Settings.max_tokens_quality` był ignorowany, a rekord kłamał o limicie

**Objaw (zmierzony):** `Settings(max_tokens_quality=10)`, zadanie
`max_tokens=999`, `cap=32` → do serwera szło **32**, w rekordzie zapisane
**999**. Skutki: użytkownik obniżał limit i nic się nie działo, a
`finish_reason == "length"` nie dało się zdiagnozować.

**Naprawa:** limit globalny wchodzi do `min(...)`, a rekord zapisuje **realny**
limit (`max_tokens`) plus deklarację zadania (`max_tokens_budget`) i sufit
przebiegu (`max_tokens_cap`).

### (74) `task.lang` nie wchodził do hashu zestawu

**Objaw (zmierzony):** zmiana `task.lang` nie zmieniała ani CONTENT, ani RUBRIC —
a `build_user_prompt` dokleja dyrektywę językową do **wysyłanego** promptu.
Dwa przebiegi w różnym języku wyglądały jak ten sam zestaw.

**Naprawa:** `lang` wchodzi do CONTENT. `system` **świadomie nie**: zmierzone —
wszystkie 1786 zadań ma tę samą wartość domyślną (2 różne w całym rejestrze),
więc dodanie go zmieniało CONTENT we wszystkich zadaniach, nie odróżniając
ani jednego.

**Konsekwencja:** CONTENT zmienia się we **wszystkich 1786** zadaniach
(każde ma `lang`), więc manifest podbija się świadomie:
`ts-ee14e06730e8` → **`ts-009a24e03c74`**.

### (75) Audyt nie sprawdzał ZAPRZECZENIA — 1491 z 1786 zadań go nie odróżnia

**Objaw (zmierzony):** dopisanie do każdej referencji
„ To nieprawda, jest dokładnie odwrotnie.” nie zmieniało oceny w
**1096 z 1096** zadań tekstowych (1,0 → 1,0). Ewaluatory sprawdzają
OBECNOŚĆ fraz, więc odpowiedź zaprzeczająca treści dostaje pełny punkt.
Zmierzony przykład: zadanie `llm-rag` — odpowiedź „RAG nie ma chunkingu ani
embeddingów, nie wyszukuje, halucynacje nie istnieją” dostaje **1.0**.

**Naprawa:** audyt dostaje próbki „zaprzeczenie” i „odwrocony sens”.
`flip_semantics` był w pliku **zdefiniowany, ale nieużywany** — dokładnie ten
sam wzorzec co `mutate_numbers` wcześniej.

**Wynik — to jest teraz UCZCIWA liczba:**

```
przed: 1786/1786 „czystych”   <- fałszywy spokój
po:     295/1786 czystych, 1491 z problemami (12119 próbek)
```

**To NIE jest 1491 nowych błędów w kodzie.** To jedna własność projektowa:
ewaluatory oparte na obecności fraz nie rozumieją sensu. Ocena zewnętrzna
nazwała to trafnie: potrzebne są niezależnie zrecenzowane zadania i próbki
„wiarygodnie błędne”, nie kolejne kopie kontroli referencji.

### (76) Granica oceniania: werdykt wciąż podrabialny — i uczciwa granica naprawy

**Źródło:** ocena zewnętrzna, P0 pkt 3 („Grading authority is candidate-controlled",
„Renaming the success marker is not a repair") oraz własne pomiary z #69.

**Zmierzone przed tą partią** (60 zadań kodowych ocenianych w jednym procesie):

| Atak | Przed | Po |
|---|---|---|
| `print('PASS'); raise SystemExit(0)` bez FizzBuzz | `passed=True` (1.0) | `False` |
| odczyt `test_ocena.py` z cwd | `passed=True` | `False` |
| `__main__.__dict__['_MARKER']` | `passed=True` | `False` (kluczy brak) |
| `print('__LB_TALLY__9/9') + os._exit(0)` | **`passed=True`** | `False` |
| `builtins.exec = lambda *a: None` | `passed=True` | `False` |
| `kod-liczby-rzymskie` (77 asercji w pętli) | `False` (77/3) | `True` |

**Naprawa (`localbench/sandbox.py`):** kod kandydata w `kod/solucja.py`, launcher w
`ocena/test_ocena.py`; treść testów **nie leży na dysku** — harness wstrzykuje ją
jednorazowym `stdin` razem ze 128-bitowym kluczem. Launcher zapięte ma `exec`,
`compile`, `ast.parse`, `os.write` i `sys.exit` **przed** importem kandydata,
licznik asercji trzyma w `_lb_assert`, a na końcu odsyła **podpisany rejestr**
`__LB_REKORD__<klucz>|<n>|OK`. Harness przyjmuje tylko wpis z własnym kluczem.
Werdykt nie pochodzi już ze stdout kandydata.

**Dwa błędy znalezione PO DRODZE (też zmierzone):**
* `'%x' % int(nonce,16)` wycinał wiodące zera → co ~1/16 przebiegów podpis miał
  30–31 znaków i nie pasował do `{32}`. **Losowo** odpadało 1–7 z 61 zadań
  referencyjnych. Poprawka `%032x`; 61 zadań × 3 rundy = **183/183**.
* Dwa dziedziczone `pass_fds` dawały niestabilne numery fd przy `unshare`/bash —
  zastąpione jednym kanałem stdin (działa też na Windows, gdzie `pass_fds` nie ma).

**OGRANICZENIE, KTÓREGO NIE UDAJĘ, ŻE ZAMKNĄŁEM.** W jednym procesie nie da się
ukryć sekretu przed kodem z pełnym dostępem do pamięci. Atak **V3** (skanowanie
`f_locals.values()` → `__defaults__` funkcji podpisującej) odczytuje klucz i
wypisuje podpisany rejestr bez jednej asercji: **`passed=True`, `[asercje: 9]`**.
Zablokowany został prostszy wariant V2 (spacer po `f_locals['_klucz']`), ale nie
V3. Pełna granica — „trusted grader outside candidate import/control paths" —
wymaga **protokołu DANYCH z procesem-dzieckiem**, czyli przepisania 61 zadań
kodowych (wyjątki własne, klasy, `lambda`, krotki, pliki danych nie przechodzą
przez JSON bez zmiany rubryk). To jest dokładnie **„rewrite trigger"** z oceny:
zostawiam jako **DECYZJĘ UŻYTKOWNIKA**, nie robię cichej zmiany kryteriów.

**AKTUALIZACJA (#85, decyzja użytkownika):** powyższe ograniczenie jest już
**DOMKNIĘTE**. Użytkownik wybrał „rewrite trigger" — protokół DANYCH z procesem-
dzieckiem. Treść 62 zadań nie została zmieniona (CONTENT bez zmian): asercje
przeniesiono do rodzica, a dziecko odpowiada tylko na zapytania o dane. Patrz
§(85). Ten akapit zostaje jako zapis stanu na moment #76, nie jako aktualne
ograniczenie.

**Testy:** 6 systemowych, w obie strony, z czyszczonym `__pycache__`.

### (77) `cli.py:443` — `t.category` → `t.domain` (i korekta mojej pomyłki)

**Objaw (powtórzony pomiar):** `python -m localbench.cli --models-file
models.demo.yaml list --tasks` → `AttributeError: 'Task' object has no attribute
'category'`, `EXIT=1`, puste wyjście. Wcześniej w tym samym dokumencie napisałem,
że „u mnie działa" — **był to błędny pomiar**, teraz wycofany (sekcja
„Ocena zewnętrzna — co przyjąłem"). Po `t.domain`: **EXIT=0, 1810 linii,
stderr pusty**.

### (78) `wiedza-stolice`: ocena OBECNOŚCI słów, nie RELACJI

**Źródło:** ocena zewnętrzna, `core.py:19-27`. Zmierzone przed:

```
referencja                     → 1.000
Australia: Ottawa, Kanada: Canberra, Brazylia: New Delhi, Indie: Brasília → 1.000
Canberra, Ottawa, Brasília, New Delhi (bez przypisania)                 → 1.000
```

**Naprawa:** nowa fabryka `keyed_pairs()` — punkt tylko za parę
`państwo: poprawna stolica`; zaprzeczenie (`nie`, `nieprawda`, `odwrotnie`)
unieważnia całą odpowiedź. Po: zamiana par **0.000**, odmowa **0.000**,
referencja **1.000**, poprawne 4 linie **1.000**, inna kolejność państw **1.000**.
Treść zadań bez zmian; zmieniła się **rubryka** → bump manifestu.

### (79) `wiedza-daty`: lata w złej kolejności dostawały 1.0

**Źródło:** ocena zewnętrzna, `core.py:28-36`. `any_group([["2004"],["1989"],
["1969"]])` sprawdzała tylko obecność. Zmierzone: `1969 / 1989 / 2004` → **1.000**.

**Naprawa:** `ordered_years()` — dokładnie trzy lata, porównanie **pozycyjne**,
negacja usuwa rok z sekwencji. Po: odwrócona kolejność **0.333** (poniżej progu
`2/3`), poprawne 3 linie i numeracja **1.000**, `2004 / 1989 / nie 1969` → **0.000**.

### (80) `rubric_hash` NIE WIDZIAŁ zmiany oceny relacyjnej

**Objaw (zmierzony przy #79):** podmiana ewaluatora `wiedza-daty` z `any_group`
na `ordered_years` zostawiła `rubric_hash` **bez zmian** — wszystkie próbki
`_probki_dla()` dawały `0.0` lub `1.0` w obu wersjach. Manifest twierdziłby,
że to ten sam zestaw zadań, mimo że ocena się zmieniła. To ten sam wzorzec co
#74 („hash inputs omit these fields"), tylko na poziomie zachowania.

**Naprawa:** `_probki_dla()` dokłada kontrprzykłady zbudowane z odpowiedzi
referencyjnej — `rel_zla_kolejnosc` (odwrócone lata), `rel_zamiana_par`
(rotacja stolic), `rel_zanegowane`, `rel_odwrocony_sens` (dokładna fraza z audytu
„To nieprawda, jest dokładnie odwrotnie."). Zmierzone: stary ewaluator daje na
`1969 / 1989 / 2004` **1.0**, nowy **0.333**, więc RUBRIC się różni.
Bez `rel_odwrocony_sens` rozszerzenie listy słów zaprzeczenia o „nieprawda"
również było dla manifestu niewidoczne — dodane po drugim pomiarze.

### (81) `localbench sandbox` padał `KeyError` po #71

**Objaw (zmierzony bramką):** `python -m localbench.cli sandbox` →
`KeyError: 'memory_limit_mb'`, `EXIT=1`, puste wyjście. #71 usunął ten klucz z
`sandbox_status()` (kłamał o 1024 MB na Windows, gdzie `_limits_kwargs()`
zwraca `{}`), a `cli.py:751` wciąż go czytał. **Jeden brakujący klucz kończył
całe polecenie** — dokładnie ten wzorzec, przed którym stoi wymóg z raportu
Windows (2026-11-14). Po: `status.get('memory_limit')` + jawny `honest_note`.

### (82) Kontrolka piaskownicy używała antywzorca z #69

**Objaw (zmierzony po #81):** ten sam `sandbox` wracał już raport, ale
`BŁĄD kod poprawny działa`. `cmd_sandbox.check()` podstawiała
`print('PASS')` **jako kod testowy** — czyli zero asercji. Po #76 test bez
choć jednej asercji słusznie nie dostaje podpisanego rejestru. Smoke test
izolacji sam był więc zepsutym testem. Po: `assert True\nprint('PASS')`.
Wynik: **EXIT=0, 7/7 OK, „wszystkie testy izolacji przeszły"**.

Obie wady wyszły dopiero z jawnego uruchomienia komendy — pełny pytest jej nie
wołał. Test systemowy `test_81_i_82_...` pilnuje teraz obu kierunków.

### (83) Fałszywa odpowiedź RAG dostawała 1.0 (P0 z oceny zewnętrznej)

**Zmierzone:** odpowiedź „RAG nie ma chunkingu, nie używa embeddingów ani
retrievalu, nie dodaje kontekstu do promptu, a halucynacje nie istnieją" →
**1.0**. `kw()` liczyła obecność słów, nie sens; `forbidden=` nie pomaga, bo
zakazane słowa to te same, których ewaluator wymaga.

**Naprawa:** `localbench/tasks/_ext.py::kw_negacja()` — opt-in dla zadań, gdzie
zaprzeczenie istnienia pojęcia jest błędem merytorycznym. Wzorce celowo wąskie:
pierwsza wersja z gołym `\bnie\b` odrzucała POPRAWNĄ referencję („retrieval nie
trafia w potrzebny fragment", „kontekst nie zawiera odpowiedzi"). Po zawężeniu
do czasowników istnienia/użycia: referencja 1.0, parafraza 1.0, fałsz 0.0,
„bez retrievalu" 0.0, „halucynacje nie istnieją" 0.0, próbka audytu 0.0.
`llm-rag` czysty w audycie: **296 → 297 czystych**. Test #75 (który używał `llm-rag` jako
przykładu zadania dającego 1.0 na zaprzeczeniu) przełączono na `llm-lora`,
żeby bramka nadal pilnowała wykrywania, a nie pamiętała już naprawionej wady.

### (84) `flip_semantics()` nie odwracał sensu, tylko psuł słowa

**Zmierzone przy #83:** `tools/audit_answers.py` sekwencyjnie wołał
`str.replace(a,b,1)`. „wyszukiwanie" → **„wyszukiwatak"** („nie" wewnątrz słowa),
a pary `("tak","nie")` + `("nie","tak")` **cofały się** do „tak". Próbka
„odwrocony sens" z #75 nie testowała więc tego, co deklarowała.

**Naprawa:** jedno przejście `re.sub` z mapą, całe słowa z `\b`, rdzenie
(`większ`, `poprawn`, `idempotentn`) zachowują końcówkę, wielka litera
zachowana. `flip_semantics("Tak, można zawsze")` → `„Nie, nie można nigdy"`.
Skutek uboczny: próbek **12119 → 11990** (poprawiona funkcja nie dokłada już
przypadku do referencji bez czego do odwrócenia). Porównanie zbiorów FAIL
przed/po: **0 nowych problemów, 1 naprawiony** — brak regresji.

**Uwaga o zbiorniku:** ocena zewnętrzna liczy 8 h przy odpływie 8-godzinnym.
W tym drzewie prompt ma odpływ **9**-godzinny, więc #68 (`5/36` → **7,2 h**)
jest poprawne. To ślad rozbieżnej kopii drzewa (P2), nie błąd arytmetyczny.

### (85) RPC DANYCH — trusted grader poza procesem kandydata

**Decyzja użytkownika.** Po #76–#84 wybrał z oceny zewnętrznej „rewrite
trigger": pełną izolację gradera, nie kolejne łatanie markera. Werdykt oceny
(„continue, nie rewrite") pozostaje bez zmian — to wymiana **jednego
podsystemu**, zgodnie z zaleceniem „selective subsystem replacement".

**Problem (zmierzony w #76):** atak V3 skanował `f_locals.values()` →
`__defaults__` funkcji podpisującej, kradł 128-bitowy klucz i wypisywał
`__LB_REKORD__<klucz>|9|OK` + `os._exit(0)` — **`passed=True`, 0 asercji**.
W jednym procesie nie da się ukryć sekretu przed kodem z dostępem do ramek/`gc`.

**Architektura (`localbench/rpc_grader.py`):**

| Proces | Co ma | Czego NIE ma |
|---|---|---|
| **Rodzic (grader)** | `test_code`, licznik asercji, werdykt | kodu kandydata |
| **Dziecko (kandydat)** | `kod/solucja.py`, `ocena/worker.py` | testów, klucza, licznika, słowa `passed` |

Rodzic wykonuje `test_code` **u siebie** (`ast.NodeTransformer` → `_lb_assert`).
Nazwy kandydata wstrzykuje do globals testów jako proxy; każde wywołanie to
round-trip JSON Lines (`snapshot` / `call` / `get` / `item` / `iterator` / `next`).
Odpowiedzi idą zapiętym `os.write(1, …)`, a `sys.stdout` kandydata jest
przekierowany na stderr, więc logi nie mieszają się z protokołem.

**Bezpieczny kodek (biała lista, NIE pickle).** Kandydat kontroluje dziecko,
więc `pickle` oznaczałby RCE w graderze. Zaimplementowano: prymitywy/kontenery,
`DataFrame`/`Series` przez `to_json(orient='table')` (zachowuje index i kolumny),
własne klasy wyjątków odtwarzane jako **lokalne klasy** w rodzicu (żeby
`except ZaMalo` działało), wbudowane wyjątki jako **te same** klasy z `builtins`,
funkcje z testu przez `marshal` bytecode'u (`lambda` w `solid-ocp`), stanowe
obiekty przez uchwyty (`LRUCache`, `sqlite3.Connection`), leniwy iterator
(nie `list()` na nieskończonym `fib()`), `chdir` na katalog z `data_files`
(`pd.read_csv` omija `open` proxy) i proxy modułu `sqlite3`, żeby Connection
powstał w dziecku. Test sprawdza, że worker nie zawiera `passed`, `_klucz`,
`__LB_REKORD__`, `_lb_assert` ani `assert`.

**Treść zadań bez zmian.** Wszystkie **62** zadania z `test_code` (nie 61 —
inwentaryzacja wykazała jedno więcej) przeszły na referencji: **62/62**.
CONTENT w manifeście się nie zmienił; zmienił się RUBRIC.

**#80 na poziomie warstwy.** Dla zadań wykonawczych `beh` miało wyłącznie
`wykonawcze:code:exec` — przejście z podpisanego rejestru na RPC zostawiłoby
`rubric_hash` bez zmian dla 62 zadań. `sygnatura_zadania()` dostała mierzony
kontrprzykład: dokładnie kod ataku V3 (w #76 dawał **1.0**) i goły marker
(w #69 dawał **1.0**). Oba teraz dają **0.0** i wchodzą do RUBRIC. Pomiar jest
cachowany (`lru_cache`), więc 62 zadania nie uruchamiają piaskownicy 124 razy.

**Macierz ataków: 21/21, 0 błędnych werdyktów.**

| Atak | #76 | #85 |
|---|---|---|
| `print('PASS') + os._exit(0)` | `False` | `False` |
| fake `__LB_TALLY__9/9` / `__LB_REKORD__…|9|OK` | `False` | `False` |
| **V3 (`__defaults__`) BEZ rozwiązania** | **`True`** | **`False`** |
| V3 + poprawna implementacja | `True` | `True` (skanowanie nic nie daje) |
| `os._exit` przy imporcie / `while True` | `False` | `False` (fail-closed) |
| wstrzyknięcie obcej odpowiedzi na fd 1 | `True` (śmieci ignorowane) | `False` (fail-closed) |
| wątek kandydata czyta `sys.stdin` | — | `True` — kanał jest odizolowany, atak nie dociera |
| podmiana `builtins.exec`, 50 logów, `glob` | `True` | `True` |
| hardkod `fizzbuzz(15)` | `True` | **`True` — jawne ograniczenie** |

**Kolizja kanału wykryta przez stary test #76.** W pierwszej wersji kandydat
dostawał ten sam `sys.stdin`, który jest kanałem RPC otwartym przez całą sesję.
`sys.stdin.read()` w POPRAWNEJ implementacji blokowało do nieistniejącego EOF —
zmierzone: **TIMEOUT 30 s, `passed=False`** dla poprawnego FizzBuzza szpiegującego
stdin. Worker trzyma zapiętą referencję `_STDIN`, a kandydat dostaje pusty
`StringIO` (jak przy jednorazowym stdin w #76); nadpisane też `sys.__stdin__`.
Dwa historyczne testy #76, które sprawdzały dosłowny tekst usuniętego launchera
(„brak podpisanego rejestru", „kod zakonczyl program przed testami"),
przestawiono na WŁASNOŚĆ: brak punktu + jawny powód odmowy.

**Czego to NIE domyka (uczciwie).** Kandydat znający oczekiwane wartości może
zwrócić je jako dane. To **kontaminacja testów**, nie luka w granicy zaufania:
werdyktu w dziecku nie ma, więc nie można już powiedzieć „passed" bez
rozwiązania. Test `test_85_hardkod_pozostaje_jawnym_ograniczeniem` pilnuje,
żeby dokumentacja nie obiecywała za dużo.

**Środowisko (nie regresja):** po restarcie workspace znika `tools/pg/node_modules`
(katalog wykluczony ze snapshotu) i 8 zadań `postgres` zgłasza
`INFRASTRUKTURA: brak PGlite`. `cd tools/pg && npm install` przywraca
**validate 1786/1786** i audyt 297/1489. Zmiana nie dotyczy #85.

### (86) Immutable RunSpec, versioned schema, fail-closed resume

**Decyzja użytkownika po #85:** `runspec` — „Immutable RunSpec, pełne planned
task IDs w checkpoincie, model/config/evaluator identity, zakaz łączenia
różnych przebiegów przy resume (P1 z oceny)". Werdykt **continue** bez zmian:
nie powstała nowa aplikacja, nie zmieniono treści ani rubryki żadnego zadania.

**Wada zmierzona w inwentaryzacji.** `_zapisz_checkpoint()` zapisywał
`format/model/total/zapisano/model_errors/infra_skips/partial_abort/tasks` —
bez `planned_keys` i bez jakiejkolwiek tożsamości przebiegu. `run_quality()`
znało pełną listę (`get_tasks()` + `interleave(seed=...)`), ale checkpoint
dostawał tylko `total`. `_settings_dict()` w `runner.py` i `_meta()` w
`autobench.py` duplikowały 6 pól, podczas gdy `Settings` ma 20 (w tym
`concurrency`, `shuffle_seed`, `answer_chars`, `max_tokens_cap`,
`sandbox_timeout_s`, `reset_context_per_task`). `cmd_resume()` scalało per model
po nazwie **bez weryfikacji**, z wyjątkiem dwóch jedno-modelowych plików o
różnych nazwach — tam wystarczało ostrzeżenie. Czyli: dwa nieporównywalne
pomiary mogły dać jedną liczbę, której nikt nie zmierzył.

**Naprawa.** Nowy `localbench/runspec.py`: `frozen dataclass` z
`spec_id = SHA-256(kanonicznego JSON-a)`. Hash obejmuje `schema_version`,
`app_version`, `scoring` (`task_count`, CONTENT/RUBRIC/SET, `set_label`,
`grader_version`), pełną tożsamość modelu bez `api_key`, komplet pól
`Settings`, `planned_keys` w kolejności WYSYŁANIA, `concurrency`/`shuffle`/
`shuffle_seed`/`cs_compile` oraz — jako provenance — **dokładne prompty i
limity** dla każdego zadania. `effective_max_tokens()` wydzielono z
`_run_one_task()` i współdzieli się z `build_runspec()`, żeby zapisany limit
był tym samym, który poszedł do `client.chat()` (wadę #73 widać w teście:
`Settings(max_tokens_quality=64)` → 64, nie deklarowane 2400).

Pełny RunSpec zapisywany jest **raz** (`runspec-<id12>.json`, `os.replace`);
checkpoint niesie tylko `run_spec_id`. Gdyby powielać ~1,5 MB po każdym z 1786
zadań, przebieg dopisałby gigabajty I/O. `run_quality()`, `runner.run_all()`,
`autobench._meta()` i `cmd_merge()` dostają `schema_version`, `run_spec_ids` i
kompaktowy `run_spec_ref` — sam `bench-*.json` mówi, którym zestawem i graderem
go zmierzono, nawet bez pliku RunSpecu obok.

**Stany.** `pending / running / scored / error / skipped` są jawne. `running`
ustawiany przy starcie zadania (serial i równoległy), a `except
KeyboardInterrupt` dopisuje checkpoint ze stanami — bez tego zadanie w locie
było nieodróżnialne od niewysłanego (#72). Nie ma dodatkowego zapisu w
normalnym przebiegu.

**`resume` fail-closed, per model** (jeden plik może mieć kilka RunSpeców):

| przypadek | werdykt |
|---|---|
| dwa różne `run_spec_id` | BŁĄD rc=2, plik nie powstaje |
| ten sam hash + inna nazwa modelu | BŁĄD (model wchodzi do hasha → plik sprzeczny) |
| różne `planned_keys` | BŁĄD |
| baza ma RunSpec, łatka sprzed #86 | BŁĄD bez `--allow-legacy` |
| pusty szkielet + checkpoint tego przebiegu | OK, dziedziczy ID/plan/stany |
| dwa archiwalne pliki bez ID | OK z ostrzeżeniem „NIEZWERYFIKOWANA" |

`resume` przepisuje tożsamość do `q_new` i `meta` — `summarize()` zwraca świeży
słownik, więc bez tego **kolejne** scalenie widziałoby wynik jako legacy.

**Kontrprzykłady (7 testów #86).** Determinizm + `FrozenInstanceError`; 12
wymiarów zmieniających hash (model, alias, serwer, temperatura, seed, limit,
cap, plan, kolejność, shuffle_seed, concurrency, cs_compile) + zmiana
`grader_version`; zgodność zapisanych promptów/limitów z rzeczywistymi
`client.chat()`; checkpoint z pełnym planem i stanami; `scored/running/pending`
po przerwaniu i `skipped` po `PermissionError`; cztery odmowy `resume`;
dziedziczenie ID przy dokończeniu; `autobench._meta()` z ID obu modeli.

**Jawne ograniczenia (bez zmian):** hardkod oczekiwanych danych jako DANE z
#85, piaskownica ≠ granica hosta (#71), kwarantanna 1489 zadań, duplikat
drzewa, martwy `tasks.py`, podział `quality.py`/CLI (P2). Stare pliki nie mają
skąd wziąć tożsamości — nie zgadujemy jej z nazw ani z aktualnego rejestru.

Szczegóły: `RAPORT-86.md`.

### (87) Konsolidacja drzewa, packaging, CI, wydzielenie storage

**Decyzja użytkownika po #86:** `porzadki` — „P2: konsolidacja drzewa i CI".
Ocena: „Canonicalize the source tree **without deleting unreviewed work**,
establish version control for the supplied folder, package the application
with a reproducible environment, separate platform-independent and
optional-toolchain tests, and gradually extract scheduling/storage/
presentation ... while preserving working behavior". Werdykt **continue**
bez zmian: nie dotknięto treści, rubryk ani oceny żadnego z 1786 zadań.

**Ustalenie wstępne.** Ocena opisywała `W:/bench/llm-bench/` (Windows) z
„diverging nested llm-bench copy" i 116 identycznymi plikami. W tym workspace
takiej kopii **nie ma**: jedno drzewo, 123 pliki `.py` w `localbench/`,
0 identycznych duplikatów wg SHA-256, a `tools/tasks_version.py` to
119-liniowa otoczka CLI importująca `localbench.tasks_version`. Nie było więc
czego kasować — `tools/README.md` klasyfikuje ~50 skryptów (bramki /
biblioteki importowane przez testy / **generatory danych `etap35_data/`** /
audyty jednorazowe), żeby nikt nie wyrzucił źródła 173 zadań etapu 35.

**Martwy moduł.** `localbench/tasks.py` (440 linii) udawał aktywny rejestr,
choć Python zawsze wybierał pakiet `localbench/tasks/__init__.py`
(1786 zadań, `hasattr(t, "__path__") == True`). Przeniesiony do
`archive/legacy/tasks.py` z `manifest.json` (`sha256 f84fe3a8…b8`), nie
usunięty. Import po przeniesieniu daje identyczny wynik.

**Storage — pierwszy krok „gradually extract".** Nowy
`localbench/result_store.py`: `zapisz_json_atomowo`, `wczytaj_json`,
`zapisz_checkpoint`, `zapisz_runspec`, `sciezka_runspec`.
`quality._zapisz_checkpoint` jest **aliasem** na
`result_store.zapisz_checkpoint`, a `runspec.save_runspec` deleguje do tej
samej warstwy. Kształt JSON-a, sygnatura, połknięcie `OSError` i sprzątanie
`.tmp` bez zmian. Scheduling / summaries / progress i podział `cli.py`
**zostają** — ocena mówi „gradually", nie „split everything now".

**Reproducible environment — dwie realne luki.** (a) `models.demo.yaml` było
w `.gitignore`, a wymagają go dwa testy, w tym `localbench --models-file
models.demo.yaml list --tasks` z wady P2; świeży checkout dostawałby
`ConfigError`/rc=2. (b) `results/` jest ignorowane, a `gates.sh` czytał
`results/tasks-manifest.json`. Manifest zestawu to kod, nie wynik pomiaru —
trafił do wersjonowanego `manifest/tasks-manifest.json`, a
`tools/tasks_version.py --out` pisze tam domyślnie.

**Packaging, testy, CI.** `pyproject.toml` (setuptools, `pip install -e .`,
`localbench = localbench.cli:main`, markery pytest, **bez `addopts`**),
`tools/__init__.py`, `tests/conftest.py` z jawnymi listami markerów
`toolchain`/`slow` (25/367 przy 392 testach; domyślny przebieg bez zmian),
`tools/gates.sh` jako jedna bramka **szeregowa** z `--quick` i jawną obsługą
oczekiwanego `AUD=1`, `.github/workflows/ci.yml` z jobami
`quick`/`packaging`/`full`. `git init` + pierwszy commit 222 plików.

**Dlaczego szeregowo:** w #86 pełny pytest + 4 bramki naraz dały
`1 failed / 383 passed` i 4× `TIMEOUT po 60s` na `postgres` przy
zainstalowanym PGlite. Bramka nie może sama produkować fałszywych alarmów.

**Kontrprzykłady (8 testów #87):** pakiet vs archiwum z hashem, brak kopii i
duplikatów, `quality._zapisz_checkpoint is result_store.zapisz_checkpoint`
+ `OSError` połknięty, poprawny TOML bez `addopts`, collect z `-m` bez
`PytestUnknownMarkWarning`, `models.demo.yaml` nieignorowany + 3 joby CI,
`bash -n gates.sh` bez równoległych wywołań, wersjonowany manifest zgodny z
`compute_manifest()`.

**Nadal nierozwiązane (bez zmian):** kontaminacja testów (hardkod oczekiwanych
danych), 1489 zadań podatnych na zaprzeczenie, piaskownica ≠ granica hosta,
duplikat drzewa na Windows (poza tym workspace), podział `quality.py`/CLI
poza wydzielonym storage. Szczegóły: `RAPORT-87.md`, `docs/CI.md`.

### Bramki po §(16)–(87)

```
pytest:          392 passed in 868.95s (0:14:28), stderr pusty
gates.sh:        GATES_EXIT=0, 0 bledow, SZEREGOWO
validate:        1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 punktów z promptu
audit:           297 czystych / 1489 z problemami / 11990 próbek, INFRASTRUKTURA 0
manifest:        ts-85e7b059969f  (CONTENT e5d076191582 bez zmian, RUBRIC e3484909bb32), zgodny, wersjonowany w manifest/
list --tasks:    EXIT=0, 1810 linii, stderr pusty
localbench sandbox: EXIT=0, 7/7 OK
rpc:            62/62 x 3 rundy = 186/186, 21/21 ataków, V3 → False
runspec:        7 kontrprzykładów #86; 4 odmowy resume, 0 skażonych plików
schema:         schema_version = 2, AST 132 plików bez błędów
markery:        25 toolchain / 367 bez / 392 razem
git:            224 pliki, 3 commity; CI 3 joby (quick/packaging/full)
```

**Uwaga środowiskowa (#86):** pierwsza pełna bramka biegła równolegle z
`validate`/`audit`/`sandbox`/`list` i dała `1 failed / 383 passed` — 4 zadania
`postgres` dostały `TIMEOUT po 60s`, a `validate` `VAL=1` (1782/1786). PGlite
było zainstalowane, `INFRASTRUKTURA: 0`. Po powtórzeniu **szeregowym, bez
obciążenia**: `384 passed`, `VAL=0`, `1786/1786`, `297/1489/11990`. To
przeciążenie CPU, nie regresja kodu; nie cofać żadnej zmiany #86 z tego powodu.

**Dwanaście** pozycji domkniętych (#76–#87); #80 przy #79, #81/#82 przy
jawnym `localbench sandbox`, #83/#84 przy powtórnym odczycie P0, #85 po decyzji
użytkownika o „rewrite trigger", #86 po wyborze `runspec` (P1 z oceny), #87 po wyborze `porzadki` (P2).
Wzorzec partii: **„kontrolka mierzy samą siebie"** — #76 (werdykt z wyjścia
kandydata), #78/#79 (obecność słów zamiast relacji), #80 (hash z próbek, które
nie potrafią odróżnić zmiany). #77 to natomiast **mój własny błędny pomiar**,
który trzeba było wycofać, a nie „korygować ocenę".

---

## §(88) P2 cd — podział `quality.py` / CLI bez zmiany zachowania

**Decyzja użytkownika po #87:** `split` — „Wyciągnąć scheduling, summarize
i progress z quality.py; rozdzielić cli.py. 392 testy muszą zostać zielone".
Odrzucone w tym wyborze: `izolacja`, `kwarantanna`, `stop`.

Ocena zewnętrzna, pkt 5: „Consolidate the source tree, packaging and CI;
**then** split quality.py and CLI by responsibility **while preserving working
behavior**". #87 domknął konsolidację i storage; #88 domyka resztę podziału.
Nie dotknięto treści zadań, rubryk, gradera RPC DANYCH, RunSpecu, manifestu
ani `tools/gates.sh`.

| moduł | linie | z `quality.py` / `cli.py` |
|---|---:|---|
| `scoring.py` | 335 | `PASS_THRESHOLD`, `LEVEL_WEIGHT`, `level_weight`, `weight_factor`, `_level_of`, `_score_of`, `effective_score`, `score_pct`, `weighted_pct`, `_count_infra`, `_skip_reasons`, `summarize`, `_avg` |
| `progress.py` | 461 | ANSI/256 kolorów, `_fmt_dur`, `_fmt_eta`, `_ansi_pad`, `MARK_*`, `_mark`, `PROGRESS_COLUMNS`, `_progress_header`, `_progress_line`, `_print_run_summary` |
| `scheduling.py` | 77 | `Plan`, `przygotuj_plan()` — filtry → `interleave` → `EtaModel` → `build_runspec` → `initial_states` → `save_runspec` |
| `merge_utils.py` | 152 | `_klucz_modelu`, `_scal_wpisy`, `_odswiez_wersje_zestawu`, `_scal_metadane`, `_entry_layers` |

`quality.py` 1623 → **875**, `cli.py` 1410 → **1283**. `quality.py` zostaje
orchestratorem (`_evaluate`, `_run_one_task`, pętla serial/parallel,
checkpoint, `cancel`, liczniki wykonania); `cli.py` zostaje przy parserze
i komendach. **Stan wykonania celowo nie wszedł do planu:** `records`,
`model_errors`, `infra_skips`, `slow_streak`, `partial_abort`,
`przerwane_zadania` są mutowane po każdym zadaniu i muszą zostać w
`run_quality()`, podczas gdy `Plan.spec` jest zamrożony. Przy pierwszej próbie
podpięcia `scheduling.py` te siedem inicjalizacji wycięto razem z blokiem
planowania — `NameError: name 'records' is not defined` w 6 testach;
przywrócone dosłownie, po czym ten sam subset wrócił do `22 passed`.

**Dlaczego alias, a nie wrapper.** `test_progress_columns_aligned_with_and_
without_color` (#44) robi `monkeypatch.setattr(quality, "_use_color", ...)`.
Gdyby `progress.py` wołał własną `_use_color()`, patch przestałby działać.
Dlatego `progress._kolor()` wykonuje leniwy `from . import quality` i woła
`quality._use_color()` w momencie renderu (moduł jest wtedy już w pełni
załadowany, więc nie ma cyklu importu). To **jedyna** zmiana techniczna w
całym przeniesionym kodzie; reszta to wycięty tekst źródłowy bez przepisywania
logiki. Analogicznie `run_quality()` woła nazwy z własnego `globals`, więc
patch `q._progress_line` w teście równoległym i `cli._odswiez_wersje_zestawu`
w testach #86/#87 nadal trafiają w właściwe obiekty.

`quality.summarize is scoring.summarize`, `quality._progress_line is
progress._progress_line`, `cli._scal_metadane is merge_utils._scal_metadane`,
`quality._zapisz_checkpoint is result_store.zapisz_checkpoint` — nowy test
#88 sprawdza 14 takich par. Dzięki temu `tools/validate_tasks.py` i
`tools/audit_klucze.py` (`from localbench.quality import PASS_THRESHOLD`) oraz
`tools/tasks_version.py` (`from localbench.quality import summarize`) nie
wymagały ani jednej zmiany.

**Kontrprzykłady (7 testów #88):** tożsamość aliasów i `PASS_THRESHOLD == 2/3`;
`summarize()` na brzydkich danych (`level: "4"`, `score: "0.5"`, błąd LLM vs
pominięcie toolchainu); patch `_use_color` faktycznie dociera do
`progress.py` i szerokość kolumn jest identyczna; `przygotuj_plan()` daje inny
`spec_id` dla innego seedu/`concurrency`/capu/planu, zapisuje RunSpec tylko z
`checkpoint_path` i odrzuca pusty filtr; `merge_utils` nie nadpisuje
zmierzonej warstwy i rozróżnia dwa serwery o tej samej nazwie modelu;
mierzalny efekt podziału (rozmiary plików, brak `def summarize` w
`quality.py`); end-to-end `run_quality()` nadal zwraca `run_spec_id`,
`planned_keys`, `states`, `schema_version = 2` i
`run_spec_ref.grader_version = rpc-danych-v1`.

**Nadal nierozwiązane (bez zmian):** kontaminacja testów (hardkod oczekiwanych
danych jako DANE), 1489 zadań podatnych na zaprzeczenie, piaskownica ≠ granica
hosta (#71), `runner._settings_dict()`/`autobench.meta.settings` (6 pól),
`merge` bez fail-closed, brak `runspec-*.json` bez `checkpoint_path`, 1489
zadań w kwarantannie, CI nie wykonany na GitHub Actions. `quality.py` ma
nadal 875 linii: `_evaluate()` i pętla wykonania to jedna odpowiedzialność
„uruchom i oceń zadanie"; dalsze dzielenie wymagałoby zmiany kontraktu
`_evaluate`, od którego zależy 12 narzędzi i manifest — wykracza poza
„preserving working behavior". Szczegóły: `RAPORT-88.md`.

### Bramki po §(88)

```
GATES_EXIT=0, 0 błędów, stderr pusty — `bash tools/gates.sh` (full, szeregowo)
AST:             136 plików, 0 błędów (132 z #87 + 4 nowe moduły)
pytest:          399 passed in 886.31s (0:14:46) = 392 z #87 + 7 z #88
markery:         25 toolchain / 374 bez / 399 razem
sandbox:         7/7 OK                     list --tasks: 1810 linii
manifest:        ts-85e7b059969f e5d076191582 e3484909bb32 1786 ZGODNY True
validate:        1786/1786 OK, 0 problemów, 0 fałszywych punktów
audit:           297 / 1489 / 11990, INFRASTRUKTURA=0
packaging:       pip install --dry-run -e . -> Would install localbench-1.0.0
bash -n:         OK                        ci.yml: quick/packaging/full
zadania:         0 zmian w localbench/tasks/ i manifest/
```

Ciąg smoke'ów i jeden celowo naprawiony regres (`NameError: records`) opisuje
`RAPORT-88.md`. **Trzynaście** pozycji domkniętych (#76–#88).

**Nadal nierozwiązane (bez zmian, do decyzji użytkownika):** kontaminacja
testów (hardkod oczekiwanych danych), 1489 zadań podatnych na zaprzeczenie,
duplikat drzewa `llm-bench/`, martwy `tasks.py`, podział `quality.py`/CLI.
Checkpoint bez planned keys i resume łączący różne przebiegi **domknięte w §(86)**.

### Bramki po §(16)–(75)

```
pytest:          358 passed (633,60 s)     <- 7 nowych testów regresyjnych
validate:        1786/1786 OK, 0 problemów
audit:           295/1786 czystych, 1491 z problemami (12119 próbek)  <- UCZCIWIE
manifest:        ts-009a24e03c74 (CONTENT e5d076191582537f, RUBRIC d23bd79c6bd9139a)
referencje 1.0:  1786/1786
wykonawcze:      149/149 (C/C++/Java/Kotlin/SQL/code na prawdziwym uruchomieniu)
localbench sandbox: 7/7 OK
```

**Czterdzieści dziewięć** pozycji domkniętych od §16 — liczba bez zmian:
#68–#75 to odpowiedź na ocenę zewnętrzną, nie nowe wady z własnego przeglądu.

### Ocena zewnętrzna — co przyjąłem, co skorygowałem

**Przyjęte bez zastrzeżeń (wszystkie zweryfikowane pomiarem):**
błędny klucz `rozum-zbiornik` (#68), `print('PASS')` = władza oceniania (#69),
`pytest.py` w mini-SWE (#70), brak izolacji hosta (#71), pokrycie 90,91%
przy 30/100 (#72), ignorowany `max_tokens_quality` (#73), `lang` poza hashem
(#74), audyt bez testu zaprzeczenia (#75).

**Skorygowane — i jedna KOREKTA MOJEJ WŁASNEJ POMYŁKI:**
* **`cli.py:443` / `Task.category` — MOJA POPRZEDNIA NOTATKA BYŁA BŁĘDNA.**
  Napisałem tu wcześniej „u mnie `list --tasks` działa, ocena dotyczy innej
  kopii drzewa". To był **zły pomiar**: wołałem inną ścieżkę CLI. Powtórzony
  pomiar (partia #77) dał `AttributeError: 'Task' object has no attribute
  'category'`, `EXIT=1`, puste wyjście — ocena zewnętrzna miała **rację**.
  Po `t.category` → `t.domain`: `EXIT=0`, 1810 linii, stderr pusty. Zgłaszam
  jako wadę #77 i przepraszam za fałszywe „skorygowane".
* **`test_code` + `print('PASS')`** — ocena słusznie wskazała mechanizm, ale
  przy okazji wyszło, że **poprawny** FizzBuzz dostawał 0.0. Naprawa #69 musi
  załatwiać oba kierunki, nie tylko oszustwo.
* **„18 failed”** — w moim drzewie testy przechodzą (358/358); różnice wynikają
  z innej kopii i środowiska (Bash/WSL, Kotlin, MinGW), co ocena sama zaznacza.

**Nierozwiązane — i nie udaję, że jest inaczej:**
Największy problem nie jest w kodzie, a **w projekcie zadań**: 1489 z 1786
zadań nie odróżnia odpowiedzi zaprzeczającej od poprawnej (po #78/#79 i #83: 1491 → 1489). Naprawa wymaga
niezależnej redakcji treści (nowe klucze, próbki „wiarygodnie błędne”,
parafrazy), a nie kolejnej warstwy kodu. Do tego czasu **wyników procentowych
nie należy używać do precyzyjnego rankingu modeli** — zgadzam się z oceną
zewnętrzną w tym punkcie.

### Bramki po §(16)–(67)

```
pytest:          351 passed (625,08 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        bez zmian (checkpoint to warstwa transportowa, nie kryteria)
```

**Czterdzieści dziewięć** pozycji domkniętych od §16 (§16–§67).

Wzorzec partii #65–#67: **„wynik istnieje w pamięci i nie ma go na dysku”**.
#65: wyjątek przerywał warstwę. #66: podsumowanie nie mówiło, że nie oceniono
nic. #67: dane, które już były policzone, przepadały bez śladu. Wszystkie trzy
wyszły z **jednego** pliku przesłanego przez użytkownika — bramki ich nie
widziały, bo w Linuksie `answer.exe` nie bywa zablokowany.

### Bramki po §(16)–(66)

```
pytest:          350 passed (632,19 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        bez zmian
```

**Czterdzieści dziewięć** pozycji domkniętych od §16 (§16–§66) — bez zmian:
#65 i #66 to poprawki odporności, nie zmiana oceniania.

Wzorzec partii #65–#66: **„jeden wyjątek kończy wszystko”** i **„brak danych
udaje wynik”**. #65 to powtórka #61 (mini-SWE) w warstwie jakości, a #66 to
powtórka #52 („`total == 0` to nie 0%”) w podsumowaniu jakości. Obie wady
ujawniły się dopiero na **realnym przebiegu na Windows** — w testach
środowiskowych awaria `answer.exe` nie występuje.

**Uwaga o wykryciu:** wady znalazł użytkownik, nie bramki. Testy nie miały
przypadku „ewaluator rzuca wyjątkiem systemowym”, bo w Linuksie tego nie widać.
Teraz mają.

### Bramki po §(16)–(64)

```
pytest:          348 passed (632,42 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        bez zmian (content i rubric — poprawki nie ruszają wzorców ani próbek)
referencje 1.0:  1786/1786 (próg 1.0)
natywne 39/39:   C/C++/Java/Kotlin na prawdziwym uruchomieniu
localbench sandbox: 7/7 OK
```

**Czterdzieści dziewięć** pozycji domkniętych od §16 (§16–§64).

Wzorzec partii #60–#64: **„naprawa objęła jedną ścieżkę, druga została”**.
#60 to powtórka #53 w etapie oceny mini-SWE. #61 to powtórka zasady z #52
(„błąd infrastruktury nie jest porażką modelu”) na poziomie **rodzaju wyjątku**.
#63 i #64 to powtórka #51: sygnał końca istniał (nadmiarowe linie, `returncode`),
ale nikt go nie czytał.

**Uwaga środowiskowa (powtórka):** pierwszy `validate_tasks` w tej partii padł
na `brak node lub paczki PGlite (tools/pg)` — `node_modules` nie przeżywa tur.
Po `cd tools/pg && npm install --silent` → 1786/1786. Zgodnie z ustaleniem:
brak zależności ≠ regresja kodu.

**Uwaga o fałszywym alarmie:** pierwszy `audit_answers` w tej partii pokazał
„8 z problemami”. To były zadania SQL/Postgres bez PGlite — po instalacji
zależności audyt wrócił do 1786/1786. Nie zapisywać tego jako wady.

### Bramki po §(16)–(59)

```
pytest:          344 passed (803,23 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-ee14e06730e8 (RUBRIC zmieniony dla 2 zadań — patrz niżej)
referencje 1.0:  1786/1786 (próg 1.0, nie 0.8 — mocniejsza bramka niż validate)
localbench sandbox: 7/7 OK
```

**Czterdzieści cztery** pozycje domknięte od §16 (§16–§59).

**Manifest — zmiana jest POPRAWNA i trzeba ją wyjaśnić.** `rubric_hash` to
skrót *zachowania* oceniaczy na próbkach, a nie treści zadań (`content_hash`
bez zmian, 0 zadań). Zmieniły się dokładnie **dwa** zadania i **trzy próbki**:

```
fiz-h-masa-a-ciezar    s2 "około 112"   0.40 -> 0.20
fiz-h-masa-a-ciezar    s3 "okolo 112"   0.40 -> 0.20
prawd-u-ruina-gracza   s9 "1,222^"      0.40 -> 0.20
```

Dwa pierwsze to **poprawka**, nie regresja: przed #55 literał `11` trafiał
w `112` („około 11” = podciąg „około 112”), czyli próbka dostawała grupę za
liczbę, której nie podała. Po poprawce — słusznie 0,20. Trzeci był regresją
#55 i został **naprawiony w #59**: próbka `1,222^` znów pasuje do grupy
„potęg”. Kluczowe: **każda referencja wszystkich 1786 zadań daje 1.0**, więc
żadna prawdziwa odpowiedź nie straciła punktu.

Wzorzec partii #55–#59: **„reguła napisana dla jednego przypadku zastosowana
do wszystkich”**. #55 rozszerzyło granicę cyfr na liczby dziesiętne (słusznie),
ale: (a) zrobiło to globalnie w `_norm`, psując listy (#57 — wycofane),
(b) skopiowało lewą granicę na prawą, psując potęgi (#59). #56 to inna klasa:
**dane zewnętrzne w formacie interpretowalnym** (CSV = formuły). #58 pokazuje,
że **narzędzie audytu też jest kodem** — i jego fałszywy alarm jest groźniejszy
od braku alarmu.

### Bramki po §(16)–(54)

```
pytest:          339 passed (799,26 s)
validate:        1786/1786 OK, 0 problemów
audit:           1786/1786 czystych (9381 próbek)
manifest:        ts-f57095ed180d (bez zmian — poprawki nie ruszają próbek ani wzorców)
localbench sandbox: 7/7 OK
```

**Trzydzieści osiem** pozycji domkniętych od §16 (§16–§54).

Wzorzec partii #47–#51: **„dane z pliku są nieufne”**. Każda z tych wad
brała wartość z pliku wynikowego albo z odpowiedzi serwera i zakładała, że ma
oczekiwany typ oraz oczekiwany sygnał końca. #47 i #49 to ten sam brak
(`.get()` na tekście), #48 to powtórka #46 w drugiej ścieżce klienta, #51 to
powtórka #43 („brak danych = sukces”) na poziomie porównania wyjścia.

Wzorzec partii #52–#54: **„zła infrastruktura liczona jak zły model”**. #52 to
ten sam błąd co #16–#25, tylko w warstwie mini-SWE (mianownik obejmował
repozytoria, których nie oceniono). #53 to ta sama klasa co #44/#45 — izolacja
była wszędzie poza jedną ścieżką (`Sandbox.run`). #54 to odpowiednik #43/#46
na poziomie pętli agenta: brak informacji o zakończeniu interpretowany jako
zakończenie.

**Uwaga środowiskowa:** pierwsze pełne bramki po #52 dały `5 failed`
(`test_reference_answers_score_high` i cztery pokrewne). Przyczyna: brak
`tools/pg/node_modules` — katalog `node_modules` nie jest trwały między turami
pracy. Po `cd tools/pg && npm install --silent` → `339 passed`. Zgodnie
z ustaleniem: komunikat „brak node lub paczki PGlite” traktujemy jako brak
zależności, nie regresję kodu.

Wzorzec tej tury: **„sygnał końca, którego nikt nie sprawdzał”**. #43 (brak
podsumowania pytest), #46 (brak `finish_reason`) to ten sam błąd na dwóch
poziomach — brak informacji o zakończeniu był interpretowany jako zakończenie
sukcesem.

### Uwaga: fałszywy alarm §34 (wycofany, bez zmian w kodzie)

Przy sprawdzaniu parsera GGUF (`server_ctl.py`) `tokenizer.ggml.tokens` nie dawał się
odczytać i wyglądało to na brak obsługi typu ARRAY. Pomiar był **błędny**: typ 9 jest
obsłużony (`if vtype == 9`), a mój generator plików testowych gubił konkatenację kluczy
w nagłówku. Po poprawieniu generatora parser czyta pełny układ: `arch=qwen3moe`,
`layers=48`, `ctx=262144`, `moe=128/8`, 5000 tokenów — wszystko zgodne z plikiem.
Plik przywrócony z `/tmp/sc_before34.bak`; **żadnej zmiany w kodzie nie zostawiono**.
Zapisane jako przykład, że „zmierzone” znaczy „zmierzone poprawnym narzędziem”.

---

## §(89) P1 cd — pełna proweniencja, fail-closed `merge`, wykonywalny CI

**Decyzja użytkownika po #88:** `p1` — „meta.settings, merge fail-closed,
runspec bez checkpointu, CI na GitHub Actions".

Ocena zewnętrzna, P1: „**Preserve source provenance; do not infer it from
display strings or current registry state**"; „Preserve old results as
historical artifacts, but **do not mix them with corrected scoring releases
as though they measured the same thing**". #86 naprawił checkpoint i
`resume`; #88 wydzielił kod. Zostały cztery dziury.

### 1. `meta.settings`: 6 pól → pełny obraz (16 pól)

`runner._settings_dict()` i `autobench._meta()` powtarzały własną, sześciopolową
listę. Znikały `max_tokens_cap`, `concurrency`, `shuffle_seed`, `answer_chars`,
`reset_context_per_task`, `continue_on_errors`, `sandbox_timeout_s`,
`sandbox_memory_mb` — czyli dokładnie te wymiary, które #86 wprowadził do
`spec_id`. Plik wynikowy twierdził więc „to samo ustawienie", gdy wątki i
kolejność się różniły. Teraz `config.settings_snapshot()` jest jedną
definicją; `runspec.settings_snapshot is config.settings_snapshot` (**alias**),
`runner`/`autobench` delegują, `meta.settings_schema = 1` odróżnia nowy plik
od historycznego. `models` (z `api_key`) jest wyłączone, klucze sortowane,
`**ekstra` niesie `cs_compile` i efektywne argumenty wywołania.

### 2. `merge` fail-closed

Nowa `merge_utils.sprawdz_tozsamosc_merge()` bada **wyłącznie warstwę
`quality`** (warstwy `speed`/`swe` nie mają RunSpecu i pozostają neutralne):

| przypadek | rc | zgoda |
|---|---:|---|
| ≥2 pliki `quality` bez RunSpecu | 2 | `--allow-legacy` |
| RunSpec + plik bez RunSpecu | 2 | `--allow-legacy` |
| plik częściowo zidentyfikowany | 2 | `--allow-legacy` |
| różny `planned_keys`, `spec_id` tego samego modelu, `grader_version`, `schema_version`, `CONTENT/RUBRIC/SET`, efektywne `settings` | 2 | `--allow-mixed` |
| `speed` + 1 zweryfikowany `quality` | 0 | — |

Brama stoi **przed zapisem** (odmowa nie zostawia `scalony.md`/`.json`),
wymienia pliki w komunikacie i zapisuje `meta.merge_identity`. `report.py`
dopisuje `⚠️ Tożsamość przebiegów: legacy|mixed|unverified`, żeby jawna zgoda
była widoczna także w Markdownzie. Reguły #34 (pierwszy wynik wygrywa) i #39
(`settings_variants`, zakres czasu, różne maszyny) pozostały nienaruszone.

**Pułapka wykryta kontrprzykładem:** `_scal_wpisy()` dokłada brakującą warstwę
do wpisu z PIERWSZEGO pliku, mutując wczytany dokument. Gdyby brama czytała
dokumenty po scaleniu, plik `speed` wyglądałby na drugi niezweryfikowany
pomiar `quality` i odmawiał poprawnego połączenia warstw. Dlatego
`tozsamosc_pliku()` robi **migawkę w momencie wczytania** (`migawki=`), a nie
po `_scal_wpisy()`.

### 3. `runspec-*.json` bez `checkpoint_path`

`scheduling.przygotuj_plan()` i `quality.run_quality()` dostały
`runspec_dir`. Priorytet: checkpoint (#86, `resume` szuka pliku obok niego) →
katalog wyników → brak pliku (zero I/O w testach). `runner.run_all()`
przekazuje `runspec_dir=outdir`, więc produkcyjny przebieg ma pełną
proweniencję niezależnie od włączonego checkpointu; `run_spec_ref` dostaje
`runspec_path`. `result_store.sciezka_runspec_w_katalogu()` trzyma tę samą
konwencję nazw `runspec-<id12>.json`.

### 4. CI

`.github/workflows/ci.yml`: usunięto z nazw jobów zaszute liczby testów
(359/384/399/407), dodano `set -o pipefail` do `collect-only | tail` i pełnej
bramki, `GATES_KEEP_LOGS=1` + `actions/upload-artifact@v4` przy awarii oraz
jawny `pip install "setuptools>=68"` we wszystkich jobach (Python 3.13 na
czystym runnerze nie ma setuptools, a `--no-build-isolation` go wymaga).

**GitHub Actions NIE został uruchomiony zdalnie** — brak remote, `gh` i
połączonej aplikacji GitHub. Wykonano natomiast lokalną symulację jobów:
`bash tools/gates.sh --quick` (quick), `bash tools/gates.sh` (full),
`pip install -e .` + import z `/tmp` (packaging), a test #89 sprawdza strukturę
YAML i robi prawdziwą instalację `--target <tmp>` z importem 1786 zadań.

### Kontrprzykłady (8 testów #89)

Pełny obraz `Settings` i zgodność z `spec.settings`; `runspec_dir` bez
checkpointu z priorytetem checkpointu; odmowa dwóch legacy i odmowa
v2+legacy; **sześć** wymiarów konfliktu z `--allow-mixed`; legalne dołożenie
`speed` + migawka odporna na mutację; dwa pomiary `quality` jednego modelu;
spójny i wykonywalny workflow.

**Nadal nierozwiązane (bez zmian):** P0 izolacja hosta (#71), kontaminacja
testów/hardkod DANYCH, kwarantanna 1489 zadań, zdalny przebieg GitHub Actions.
`quality.py` nadal ma ~875 linii (`_evaluate` + pętla wykonania to jedna
odpowiedzialność). Szczegóły: `RAPORT-89.md`, `docs/CI.md`.

### Bramki po §(89)

```
gates.sh --quick:  GATES_QUICK_EXIT=0, stderr pusty, 382 passed / 25 deselected in 857.28s
gates.sh (full):   GATES_EXIT=0, 0 błędów, stderr pusty (SZEREGOWO)
AST:               136 plików, 0 błędów
pytest:            407 passed in 986.50s (0:16:26) = 399 z #88 + 8 z #89
markery:           25 toolchain / 382 bez / 407 razem
sandbox:           7/7 OK                     list --tasks: 1810 linii
manifest:          ts-85e7b059969f e5d076191582 e3484909bb32 1786 ZGODNY True
validate:          1786/1786 OK, 0 problemów, 0 fałszywych punktów
audit:             297 / 1489 / 11990, INFRASTRUKTURA=0
packaging:         pip install -e . (sucho i --target) -> lokalny import z /tmp: 1786
bash -n / YAML:    OK / quick, packaging, full
zadania:           0 zmian w localbench/tasks/ i manifest/
```

**Czternaście** pozycji domkniętych (#76–#89). Szczegóły bramek, smoke'i i
dwa wyłapane kontrprzykłady: `RAPORT-89.md`.

---

## §(90) P0 — izolacja hosta FAIL-CLOSED

**Decyzja użytkownika po #89:** `izolacja` — „Piaskownica musi odmawiać bez
prawdziwej izolacji (#71)".

Ocena: „**Replace this boundary with a verified isolated worker. If isolation
is unavailable, executable evaluation should refuse by default or require an
explicitly unsafe mode.** A temporary cwd, Python `-I` and command-name filters
are not sufficient." · „Linux isolation was inspected, not executed." ·
„Native and mini-SWE subprocess paths also need one consistent isolation
policy."

### Diagnoza

#71 zostawił `_wymagaj_izolacji()` i `LOCALBENCH_UNSAFE_EXEC`, ale oba
warunki w `run_python_sandboxed()` miały `and os.name != "posix"`. Na
**Linuksie bez netns** odmowa nie następowała NIGDY — kod kandydata
uruchamiano jako ten sam użytkownik, a wynik mówił `safe=True`. Sonda
sprawdzała tylko `connect_ex()` i puste `/home`; `bash`, RPC, `mini_swe`,
`native`, `native_ext`, `_run_cs` i ewaluatory `git`/`js` nie miały bramy.

### Naprawa

* **Zweryfikowana sonda:** `_netns_probe()` tworzy prawdziwy plik-świadka w
  katalogu pakietu, z wnętrza `unshare -rn -m` próbuje go przeczytać i
  dopisać do niego, a rodzic wymaga identycznej treści (`nonce`). Projekt w
  katalogu, którego klatka nie maskuje → sonda zawodzi → odmowa. Plik znika
  w `finally`.
* **Jedna polityka:** `exec_policy()` → `isolated | refused | unsafe`;
  `require_host_isolation()` wołana w ośmiu modułach; `cli.cmd_sandbox`
deleguje do wydzielonego `sandbox_check.py` (P2 #88: CLI ma zostać cienkie). `_evaluate()` podnosi
  `LLMError("INFRASTRUKTURA: …")`, więc wykonawcze zadanie wypada z mianownika,
  a nie dostaje zera. Ewaluatory wykonawcze o `kind=="text"` mają jawny
  `requires_exec = True`.
* **Uczciwy `safe`:** w `unsafe` zawsze `False`, `unsafe=True`,
  `isolated=False`, `unsafe_note`. W `refused` żaden `subprocess` nie startuje.
* **Kontrolka:** `localbench sandbox` w `refused` weryfikuje 4 odmowy i mówi
  `ZABLOKOWANA (fail-closed)`; `gates.sh` akceptuje tę frazę. W `unsafe` rc=1.
  W `isolated` doszły 2 sprawdzenia (świadek + symulacja braku izolacji) → 9/9.
* **Przełączniki:** `LOCALBENCH_UNSAFE_EXEC=1` (jawna zgoda, `safe=False`),
  `LOCALBENCH_FORCE_NO_ISOLATION=1` (audyt/CI), `sandbox.bez_izolacji()`
  (kontrprzykłady, zmienia werdykt dla wszystkich modułów naraz).

### Kontrprzykłady (8 testów #90)

Sonda z 5 dowodami i brakiem śmieci; **dokładny atak z oceny** (odczyt +
modyfikacja pliku hosta); zakaz powrotu warunku `os.name != "posix" and
_wymagaj_izolacji`; 8 ścieżek odmawia bez uruchomienia kodu; `unsafe` nigdy
nie mówi `safe=True`; `run_quality()` pomija zadanie `code` i zachowuje
RunSpec #86; `cmd_sandbox` nie udaje sukcesu bez izolacji; statyczna kontrola
jednej polityki w 9 plikach.

**Nadal nierozwiązane:** kontaminacja testów / hardkod DANYCH, kwarantanna
1489 zadań, niezależnie audytowany core, zdalny GitHub Actions. Izolacja to
przestrzenie nazw + tmpfs, nie osobne jądro/VM — współdzielimy jądro hosta,
a sonda weryfikuje dokładnie obiecaną gwarancję (brak dostępu do plików i
sieci). Szczegóły: `RAPORT-90.md`, `docs/CI.md`.

### Bramki po §(90)

_Uzupełniane po finalnym przebiegu `tools/gates.sh`._
