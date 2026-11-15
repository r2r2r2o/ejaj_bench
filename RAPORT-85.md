# Raport #85 — RPC DANYCH (decyzja o „rewrite trigger")

Data: 2026-11-15 · wybór użytkownika po partii #76–#84: **„RPC DANYCH /
pełna izolacja gradera"**.

Ocena zewnętrzna (`uploads/llm-bench-assessment.txt`) werdyktem **continue, nie
rewrite** dopuszczała wymianę jednego podsystemu: *„Replace trusted
execution/grading boundaries and make isolation fail closed. Keep language/task
adapters where appropriate."* To dokładnie ta zmiana. Nie powstała nowa
aplikacja; nie zmieniono treści żadnego zadania.

## Dlaczego

W #76 werdykt był podpisanym rejestrem asercji, ale **asercje i kod kandydata
biegły w jednym procesie**. Zmierzone (atak V3): kandydat skanuje
`f_locals.values()` → `__defaults__` funkcji podpisującej, kradnie 128-bitowy
klucz, wypisuje `__LB_REKORD__<klucz>|9|OK` i robi `os._exit(0)` —
**`passed=True`, zero asercji, bez rozwiązania**. W jednym procesie nie da się
ukryć sekretu przed kodem z dostępem do ramek i `gc`.

## Co zrobiono

Nowy moduł `localbench/rpc_grader.py`. `run_python_sandboxed()` deleguje do
niego każde wywołanie z `test_code`; stary launcher z podpisanym rejestrem
został **usunięty**, żeby nie zostawić dziurawej ścieżki.

| Proces | Ma | Nie ma |
|---|---|---|
| **Rodzic — grader** | `test_code`, licznik asercji, werdykt | kodu kandydata |
| **Dziecko — kandydat** | `kod/solucja.py`, `ocena/worker.py` | testów, klucza, licznika, słowa `passed` |

Rodzic wykonuje `test_code` u siebie (`ast.NodeTransformer` → `_lb_assert`).
Przestrzeń nazw kandydata wstrzykuje jako proxy; wywołania to round-trip JSON
Lines (`snapshot`, `call`, `get`, `item`, `iterator`, `next`, `len`, `bool`,
`eq`). Odpowiedzi pisze zapięty `os.write(1, …)`, a `sys.stdout` kandydata jest
przekierowany na stderr. Brak odpowiedzi, obcy `id`, EOF, wyjątek lub timeout
= **fail-closed**.

**Bezpieczny kodek — biała lista typów, bez `pickle`.** Kandydat kontroluje
dziecko, więc pickle oznaczałby RCE w graderze. Obsłużone: prymitywy i
kontenery; `DataFrame`/`Series` przez `to_json(orient='table')`; własne klasy
wyjątków odtwarzane jako lokalne klasy (`except ZaMalo`), wbudowane jako **te
same** klasy z `builtins` (`except ValueError`); `lambda` z testu przez
`marshal` bytecode'u; stanowe obiekty przez uchwyty (`LRUCache`, `TTLCache`,
`sqlite3.Connection`, bound methods); leniwy iterator zamiast `list()` na
nieskończonym `fib()`; `chdir` na katalog z `data_files` (`pd.read_csv` omija
`open` proxy); proxy modułu `sqlite3`, żeby Connection powstał w dziecku.
Zadanie meta `kod-test-jednostkowy` czytające `__file__` dostaje odtworzony
plik w katalogu gradera.

**Kolizja kanału (wykryta przez STARY test #76).** Pierwsza wersja dawała
kandydatowi ten sam `sys.stdin`, który jest kanałem RPC i pozostaje otwarty
przez całą sesję. `sys.stdin.read()` w POPRAWNEJ implementacji blokowało do
EOF, którego nie ma — zmierzone: **TIMEOUT 30 s, `passed=False`** w teście
`test_76_kod_nie_czyta_tresci_testow_z_cwd`. Worker trzyma teraz zapiętą
referencję `_STDIN`, a kandydat dostaje pusty `StringIO` (tak jak przy
jednorazowym stdin w #76); nadpisane jest też `sys.__stdin__`. Efekt uboczny
jest pożądany: wątek kandydata próbujący przejąć `sys.stdin` **nie widzi
kanału**, więc nie może wstrzyknąć fałszywych odpowiedzi. Bezpośrednie
wstrzyknięcie na fd 1 pozostaje fail-closed.

**62 zadania, nie 61.** Inwentaryzacja wykazała 62 zadania z `test_code`.
Wszystkie przeszły na referencji: **62/62**. `CONTENT` w manifeście bez zmian.

## Pomiary

```
referencje kodowe:   62/62 x 3 rundy = 186/186, 0 losowych odrzuceń (17 s)
macierz ataków:      21/21, 0 błędnych werdyktów
V3 bez rozwiązania:  #76 True -> #85 False
V3 + POPRAWNY kod:   True (skanowanie nie daje już żadnej władzy)
szpieg `sys.stdin`:  kanał odizolowany -> atak nie dociera, POPRAWNY kod True
wstrzyknięcie na fd1:False (fail-closed)
goły marker / fake tally / fake rejestr / os._exit / while True: False
builtins.exec / 50 logów / glob / V2 f_locals + poprawny kod: True
```

| Bramka | Wynik |
|---|---|
| `pytest` | **377 passed** |
| `validate_tasks` | 1786/1786 OK, 0 fałszywych punktów |
| `audit_answers` | 297 czystych / 1489 z problemami / 11990 próbek |
| `tasks-manifest.json` | **ts-85e7b059969f** · CONTENT `e5d076191582` (bez zmian) · RUBRIC `e3484909bb32` |
| `localbench sandbox` | EXIT=0, 7/7 OK |
| `list --tasks` | EXIT=0, 1810 linii |

Testy: 6 nowych systemowych + 2 historyczne #76 przestawione z tekstu
implementacji na własność, w obie strony, z czyszczonym `__pycache__`.

## RUBRIC musiał widzieć mechanizm (#80 na poziomie warstwy)

Dla zadań wykonawczych `sygnatura_zadania()` dawała wyłącznie
`wykonawcze:code:exec`. Przejście z #76 na #85 zostawiłoby `rubric_hash`
**bez zmian dla 62 zadań** — dwa przebiegi z różną władzą oceniania
wyglądałyby jak ten sam zestaw. Dodano **mierzony kontrprzykład**: dokładnie
kod ataku V3 i goły marker (oba w starszych wersjach dawały 1.0). Teraz oba
dają `0.0` i wchodzą do RUBRIC obok jawnej etykiety `grader:rpc-danych-v1`.
Pomiar jest cachowany (`lru_cache`), więc `compute_manifest()` uruchamia
piaskownicę dwa razy, nie 124. Stabilność sprawdzona: dwa kolejne
`compute_manifest()` dają identyczny wynik, zgodny z plikiem.

## Czego NIE domknięto (uczciwie)

Kandydat znający oczekiwane wartości może zwrócić je jako DANE (hardkod
`fizzbuzz(15)` przechodzi). To **kontaminacja testów**, nie luka w granicy
zaufania: w procesie kandydata nie ma werdyktu, więc nie da się już
powiedzieć „passed" bez rozwiązania. Test
`test_85_hardkod_pozostaje_jawnym_ograniczeniem` pilnuje, żeby nikt nie
dopisał do dokumentacji fałszywego „odporne na wszystko".

## Uwaga środowiskowa (nie regresja)

`tools/pg/node_modules` jest wykluczony ze snapshotu workspace. Po restarcie
8 zadań `postgres` zgłasza `INFRASTRUKTURA: brak PGlite`, co podbija audyt do
1497 problemów i wywraca `validate_tasks`. `cd tools/pg && npm install`
(1 pakiet, ~1 s) przywraca pełne bramki. Zmiana nie ma związku z RPC.

## Zostaje do decyzji

Immutable RunSpec + checkpoint z planned keys, resume niełączący przebiegów,
kwarantanna 1489 zadań podatnych na zaprzeczenie, konsolidacja drzewa
(`llm-bench/`, martwy `localbench/tasks.py`), niezależna redakcja treści.
Kolejka bez zmian względem `RAPORT-76-84.md`; #85 nie zmienia werdyktu oceny.
