# Raport #86 — Immutable RunSpec + versioned schema + fail-closed resume

Data: 2026-11-15 · wybór użytkownika po domknięciu #85: **„RunSpec +
checkpoint/resume — Immutable RunSpec, pełne planned task IDs w checkpoincie,
model/config/evaluator identity, zakaz łączenia różnych przebiegów przy
resume (P1 z oceny)"**.

Werdykt oceny zewnętrznej pozostaje **continue, nie rewrite**. Nie powstała
nowa aplikacja, nie zmieniono treści ani rubryki żadnego z 1786 zadań —
wymieniono wyłącznie warstwę **tożsamości pomiaru**.

## Dlaczego

Ocena zewnętrzna, P1:

> „Introduce one immutable effective RunSpec and versioned result schema:
> complete planned task IDs, model/config identity, exact submitted prompts and
> limits, evaluator/scoring version, and explicit
> pending/running/scored/error/skipped states. Preserve source provenance; do not
> infer it from display strings or current registry state."

> „Checkpoint schemas omit the planned task keys and important run identity
> (`localbench/quality.py`). Resume can also combine differently named
> single-model runs with a warning (`localbench/cli.py`)."

Stan przed #86, zmierzony w inwentaryzacji:

| miejsce | czego brakowało |
|---|---|
| `quality._zapisz_checkpoint()` | `format/model/total/zapisano/.../tasks` — **bez planowanych kluczy**, bez identyfikatora przebiegu. Checkpoint znał tylko wykonane rekordy, więc „jeszcze nie wysłane" było nieodróżnialne od „nie istnieje w tym przebiegu". |
| `quality.run_quality()` | `get_tasks()` + `interleave(seed=...)` — checkpoint dostawał wyłącznie `total`. |
| `runner._settings_dict()` / `autobench._meta()` | 6 pól `settings`, podczas gdy `Settings` ma 20, w tym `concurrency`, `shuffle_seed`, `answer_chars`, `max_tokens_cap`, `sandbox_*`, `reset_context_per_task`. |
| `cli.cmd_resume()` | scalanie per model po nazwie **bez porównania tożsamości**; wyjątek dla dwóch jedno-modelowych plików o różnych nazwach modeli dopuszczał scalenie za samym ostrzeżeniem. |
| `meta` | brak wersji schematu i listy przebiegów wchodzących w skład pliku. |

## Co zrobiono

### 1. `localbench/runspec.py` — jeden zamrożony obiekt

`RunSpec` jest `frozen dataclass` z `spec_id = SHA-256(kanoniczny JSON)`.
Hash obejmuje **każdy wymiar, który czyni pomiar nieporównywalnym**:

| grupa | pola |
|---|---|
| wersja | `schema_version = 2`, `app_version`, `states_schema` |
| scoring / evaluator | `task_count`, `content_hash`, `rubric_hash`, `set_hash`, `set_label`, `grader_version = rpc-danych-v1` |
| model | `name`, `served_model_name`, `base_url`, `source`, `file`, `server_args`, flagi skip — **bez `api_key`** |
| config | pełny, sortowany `dataclasses.fields(Settings)` (z wyłączeniem `models`) + `cs_compile`, `max_tokens_cap`, `concurrency`, `shuffle`, `shuffle_seed` |
| plan | `planned_keys` w kolejności **wysyłania** (po filtrach i `interleave`) |
| provenance | `prompts[key] = {system, user, max_tokens, temperature, seed, stop, json_schema}` — dokładny tekst i limit wysłany do `client.chat()` |

Prompty są **zapisane**, nie odtwarzane z aktualnego rejestru: stary plik
wynikowy pozostaje czytelny po zmianie `build_user_prompt()` albo po dodaniu
zadań. `effective_max_tokens()` stała się jedną definicją limitu, współdzieloną
przez `_run_one_task()` i `build_runspec()` — wcześniej rekord zapisywał
deklarację `task.max_tokens`, a RunSpec musiałby zgadywać wartość z `#73`.

Pełny RunSpec (~1,5 MB przy 1786 zadaniach) ląduje **raz** w
`runspec-<12 znaków id>.json` (zapis atomowy). Checkpoint i `meta` niosą tylko
`run_spec_id` — powielanie 1,5 MB po każdym z 1786 zadań kosztowałoby gigabajty
I/O.

### 2. Versioned result schema

- `quality.run_quality()` → `summary` dostaje `schema_version`,
  `states_schema`, `run_spec_id`, `runspec_path`, `planned_keys`, `states`.
- `_zapisz_checkpoint()` → `schema_version: 2`, `states_schema`,
  `run_spec_id`, `runspec_path`, **komplet `planned_keys`** i `states`.
- `runner.run_all()` → `meta.schema_version`, `meta.run_spec_ids` (wszystkie
  RunSpeci modeli w pliku).
- `autobench._meta()` → to samo; `cli.cmd_merge()` → `run_spec_ids` z całego
  scalonego dokumentu (merge świadomie łączy różne przebiegi, więc **nie**
  blokuje jak `resume`, ale musi je wszystkie wymienić).
- `cli.cmd_resume()` → przepisuje tożsamość do `q_new` i `meta`; bez tego
  `summarize()` zwracał świeży słownik i **następne** scalenie widziało plik
  jako legacy.

### 3. Jawne stany zadań

`states` ma dokładnie `pending / running / scored / error / skipped`.
`running` ustawiany jest w momencie startu zadania (serial i równoległy),
`scored`/`error`/`skipped` w `_zapis()`, a przerwanie `Ctrl+C` zapisuje
checkpoint w `except KeyboardInterrupt` — dzięki temu zadanie w locie nie
udaje `pending`, a niewysłane nie znika z planu (wadę #72 widać wprost).
Dodatkowy zapis następuje tylko przy przerwaniu, więc nie podwaja I/O w normalnym przebiegu.

### 4. `resume` — fail-closed

Porównanie jest **per model**, bo jeden `bench-*.json` może mieć kilka modeli,
czyli kilka różnych RunSpeców.

| sytuacja | werdykt |
|---|---|
| oba pliki mają `run_spec_id`, różne | **BŁĄD, rc=2**, plik nie powstaje |
| ten sam hash, ale różna nazwa modelu (jedno-modelowe) | **BŁĄD** — tożsamość modelu wchodzi do hasha, więc plik jest wewnętrznie sprzeczny |
| oba mają `planned_keys`, różne | **BŁĄD** — to nie jest dokończenie tego przebiegu |
| baza ma RunSpec, łatka nie (sprzed #86) | **BŁĄD**, chyba że jawnie `--allow-legacy` |
| baza to pusty szkielet, łatka = checkpoint tego samego przebiegu | **OK**, dziedziczy `run_spec_id`, `planned_keys`, `states` |
| oba bez RunSpecu (archiwalne) | **OK z ostrzeżeniem** „tożsamość NIEZWERYFIKOWANA; historyczny artefakt" |

Stare wyniki zgodnie z oceną traktowane są jako historyczne artefakty — nie
blokuje się ich wzajemnego scalania, ale nie wolno ich bez zgody doklejać do
nowego, poprawionego pomiaru.

## Kontrprzykłady (zmierzone, nie opisane etykietą)

`tests/test_localbench.py`, 7 nowych testów `#86`:

1. **Determinizm + immutability**: ten sam plan → ten sam `spec_id`;
   `FrozenInstanceError` przy próbie podmiany `planned_keys`.
2. **Hash rozróżnia** 12 wymiarów: inny model, alias `model_id`, serwer,
   temperatura, seed, limit globalny, `max_tokens_cap`, plan zadań, kolejność,
   `shuffle_seed`, `concurrency`, `cs_compile` — plus **13. zmiana
   `grader_version`** (casus #85) i brak sekretu `api_key` w `model`.
3. **Dokładne prompty/limity**: dla każdego `client.chat()` znaleziono dokładnie
   jeden zapis w RunSpecu; `p["max_tokens"] == kw["max_tokens"] == 64` przy
   `Settings(max_tokens_quality=64)`, a nie deklarowane 2400.
4. **Checkpoint**: `planned_keys == klucze`, `states` obejmuje cały plan,
   `spec.spec_id == checkpoint.run_spec_id`, plik RunSpecu istnieje.
5. **Stany**: przerwanie na 2. zadaniu → `scored / running / pending`;
   `PermissionError` z ewaluatora → wyłącznie `skipped`.
6. **`resume` odmawia** 4 przypadkom (inny RunSpec, inny plan, inna nazwa
   modelu przy tym samym hashu, legacy patch) i **nie tworzy pliku**;
   z `--allow-legacy` scala, ale zachowuje `meta.run_spec_ids`,
   `meta.schema_version` i `quality.run_spec_id`.
7. **`resume` przyjmuje** pusty szkielet + checkpoint tego samego przebiegu i
   dziedziczy tożsamość; `autobench._meta()` i `spec_ids_from_document()`
   widzą ID ze wszystkich modeli.

## Jawne ograniczenia (bez zmian)

- **Kontaminacja testów**: kandydat znający oczekiwane dane wciąż może zwrócić
  hardkod jako DANE (#85). RunSpec nie jest granicą zaufania.
- **Izolacja hosta**: piaskownica ≠ granica hosta (#71) — bez zmian.
- **Kwarantanna 1489 zadań** podatnych na zaprzeczenie, duplikat drzewa
  `llm-bench/`, martwy `localbench/tasks.py`, podział `quality.py`/CLI — P2,
  nie są tą partią.
- **Legacy**: pliki sprzed #86 nie mają skąd wziąć tożsamości; `resume`
  oznacza je jako niezweryfikowane, nie próbuje jej zgadywać z nazw ani z
  aktualnego rejestru.

## Bramki

Finalny przebieg na ostatecznym stanie kodu, **bez równoległych procesów**
(pierwsza próba `pytest` + 4 bramki naraz dała TIMEOUT 60 s na 4 zadaniach
`postgres` — przeciążenie CPU, nie regresja; po powtórzeniu szeregowym 0
problemów):

```
pytest:           PYTEST_EXIT=0, 384 passed in 864.52s (0:14:24), stderr pusty
validate_tasks:   VAL=0, 1786/1786 OK, 0 problemów, 0 bez wzorca,
                  0 fałszywych punktów, 0 punktów z promptu
audit_answers:    AUD=1 (oczekiwany przy niepustym `bad`),
                  297 czystych / 1489 z problemami / 11990 próbek,
                  INFRASTRUKTURA: 0
manifest:         ts-85e7b059969f, CONTENT e5d076191582, RUBRIC e3484909bb32,
                  1786 zadań, compute_manifest() zgodny z results/tasks-manifest.json
localbench sandbox: EXIT=0, 7/7 OK
list --tasks:     EXIT=0, 1810 linii
AST:              123 pliki localbench/*.py, 0 błędów
```

Wszystkie stderr puste. **384 = 377 (stan po #85) + 7 kontrprzykładów #86.**
Manifest bez zmian: partia nie dotyka treści zadań, wzorców ani rubryk —
`RunSpec` tylko je *odczytuje i zapisuje*.
