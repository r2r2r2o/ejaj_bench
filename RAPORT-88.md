# Raport #88 — dalszy podział `quality.py` / CLI (P2 cd)

Data: 2026-11-15 · wybór użytkownika po #87: **„P2 cd: podział quality.py /
CLI"** — wyciągnąć scheduling, summarize i progress z `quality.py`, rozdzielić
`cli.py`, **bez zmiany zachowania**.

Werdykt oceny zewnętrznej bez zmian: **continue, nie rewrite**. Nie zmieniono
treści, rubryki ani oceny żadnego z 1786 zadań. Manifest zestawu pozostaje
`ts-85e7b059969f`.

## Co mówi ocena

> „**P2:** ... `quality.py` combines grading dispatch, scheduling, persistence,
> summaries and progress output."

> „Canonicalize the source tree without deleting unreviewed work, ... and
> **gradually extract scheduling/storage/presentation**."

> Sekwencja, pkt 5: „Consolidate the source tree, packaging and CI; **then**
> split quality.py and CLI by responsibility **while preserving working
> behavior**."

#87 wyodrębnił **storage** (`localbench/result_store.py`). #88 domyka trzy
pozostałe odpowiedzialności i logikę scalania CLI.

## Co wydzielono

| moduł | linie | odpowiedzialność |
|---|---:|---|
| `localbench/scoring.py` | 335 | `PASS_THRESHOLD`, wagi poziomów, `effective_score`, `score_pct`, `weighted_pct`, `_count_infra`, `_skip_reasons`, **`summarize()`**, `_avg` |
| `localbench/progress.py` | 461 | ANSI/COLORY, `_fmt_dur`/`_fmt_eta`, `_ansi_pad`, `_mark`, `PROGRESS_COLUMNS`, `_progress_header`, `_progress_line`, `_print_run_summary` |
| `localbench/scheduling.py` | 77 | `przygotuj_plan()`: filtry → `interleave()` → `EtaModel` → zamrożony `RunSpec` → `states`/`runspec_path` |
| `localbench/merge_utils.py` | 152 | `_klucz_modelu`, `_scal_wpisy`, `_odswiez_wersje_zestawu`, `_scal_metadane`, `_entry_layers` |

| plik | przed | po |
|---|---:|---:|
| `localbench/quality.py` | 1623 | **875** (−748) |
| `localbench/cli.py` | 1410 | **1283** (−127) |

`quality.py` zostaje **orchestratorem**: grading dispatch (`_evaluate`,
`_run_one_task`), pętla serial/parallel, checkpoint po zadaniu, `cancel()`,
liczniki błędów. `cli.py` zostaje przy parserze i komendach. To jest
„gradually", nie „split everything": nie powstał nowy pipeline, nie zmieniono
kolejności wywołań ani jednej liczby w JSON-ie wynikowym.

## Technika: alias, nie kopia

Kod przeniesiono **dosłownie** (wycięty tekst źródłowy, bez przepisywania
logiki). `quality.py` i `cli.py` zachowują wszystkie dotychczasowe nazwy jako
`from .X import ...` — czyli **ten sam obiekt**, nie wrapper:

```python
quality.summarize        is scoring.summarize          # True
quality._progress_line   is progress._progress_line    # True
quality._use_color       is progress._use_color        # True
cli._scal_metadane      is merge_utils._scal_metadane # True
quality._zapisz_checkpoint is result_store.zapisz_checkpoint  # True (#87)
```

Dzięki temu `tools/validate_tasks.py` i `tools/audit_klucze.py`
(`from localbench.quality import PASS_THRESHOLD`), `tasks_version.py`
(`from localbench.quality import summarize`), `cli.py`
(`quality_mod.summarize`) i 399 testów widzą identyczne API.

**Jedyna świadoma zmiana techniczna.** Test
`test_progress_columns_aligned_with_and_without_color` od partii #44 robi
`monkeypatch.setattr(quality, "_use_color", ...)`. Gdyby `progress.py` wołał
własną `_use_color()`, patch przestałby działać i kolumny z ANSI rozjechałyby
się w teście. Dlatego `progress._kolor()` woła `quality._use_color()` przez
**leniwy import** (w czasie wywołania `quality` jest już w pełni załadowany,
więc nie ma cyklu). Dwa wywołania w `_level_paint` i `_progress_line` idą przez
`_kolor()`. Nowy test #88 mierzy to wprost: patch `False` → wyjście bez ANSI.

Podobnie `run_quality()` woła `_progress_line` / `_progress_header` /
`_print_run_summary` / `summarize` jako nazwy z własnego `globals`, więc test
`test_tryb_rownolegly_loguje_na_biezaco` (patch `q._progress_line`) i testy
#86/#87 (patch `cli._odswiez_wersje_zestawu`) nadal działają.

## `scheduling.przygotuj_plan()`

Zwraca `Plan(tasks, eta, spec, states, runspec_path, total)`. Kluczowa
kolejność: **`concurrency` jest normalizowane przed** zbudowaniem planu, bo
wchodzi do `spec_id` (#86) — przebieg `--jobs 3` nie jest porównywalny z
`--jobs 1`. Plan powstaje z listy po `interleave()`, czyli `planned_keys` to
kolejność WYSYŁANIA, nie rejestru. Stany startują z `pending` dla każdego
klucza; pełny RunSpec zapisywany jest raz, tylko gdy podano `checkpoint_path`.

Stan **wykonania** (`records`, `model_errors`, `infra_skips`, `slow_streak`,
`partial_abort`, `przerwane_zadania`) celowo zostaje w `run_quality()` — jest
mutowany po każdym zadaniu i nie może wejść do zamrożonego planu.

## Kontrprzykłady (7 testów `#88`)

1. 14 par aliasów (`quality`↔`scoring`/`progress`, `cli`↔`merge_utils`) to
   **ten sam obiekt**; `PASS_THRESHOLD == 2/3`; storage z #87 też jest aliasem.
2. `summarize()` po wydzieleniu daje identyczny słownik, `level: "4"` i
   `score: "0.5"` nie wywracają ważenia, próg 2/3 zeruje 0.5, błędy LLM i
   pominięcia toolchainowe liczą się osobno.
3. Patch `quality._use_color` **naprawdę steruje** wydzielonym `progress.py`:
   szerokość kolumn z ANSI i bez jest identyczna, a `False` daje wyjście bez
   sekwencji escape.
4. `przygotuj_plan()`: `shuffle=False` zachowuje rejestr, stany `pending`,
   `planned_keys == tasks`; inny seed / `concurrency` / cap / plan → inny
   `spec_id`; inny seed przy 12 zadaniach zmienia też realną kolejność;
   checkpoint ⇒ zapisany plik RunSpecu; pusty filtr → `ValueError`.
5. `merge_utils`: dwa serwery o tej samej nazwie modelu to różne klucze,
   `_scal_wpisy` nie nadpisuje zmierzonej warstwy (reguła #35),
   `_scal_metadane` wykrywa 2 warianty ustawień, `_entry_layers` respektuje
   truthiness, alias w `cli` jest podmienialny.
6. Mierzalny efekt: `quality.py < 1000`, `cli.py < 1350`, pięć nowych modułów
   po >50 linii, `def summarize`/`def _progress_line` zniknęły z `quality.py`,
   `def _scal_metadane` z `cli.py`, a `run_quality`/`main` zostały.
7. End-to-end `run_quality()` po podziale nadal zwraca `run_spec_id`,
   `planned_keys`, `states`, `schema_version = 2` i `run_spec_ref` z
   `grader_version = rpc-danych-v1` — kontrakt #86 nie zniknął.

## Jawne ograniczenia (bez zmian)

* **P0 nadal otwarte:** piaskownica ≠ granica hosta (#71), kontaminacja testów
  (hardkod oczekiwanych danych jako DANE, #85), 1489 zadań w kwarantannie
  podatnych na zaprzeczenie. #88 nie dotyka oceniania ani izolacji.
* **P2 domknięte w zakresie tej decyzji**, ale `quality.py` nadal ma 875 linii:
  `_evaluate()` (grading dispatch, ~150 linii) i pętla wykonania to jedna
  odpowiedzialność „uruchom i oceń zadanie". Dalsze dzielenie wymagałoby
  zmiany kontraktu `_evaluate`, którego używa 12 narzędzi i manifest zestawu —
  wykracza poza „preserving working behavior".
* **CI nie był uruchamiany na GitHub Actions** — zweryfikowano lokalnie przez
  `tools/gates.sh`, `bash -n`, `yaml.safe_load` i `--collect-only`.
* Stare wyniki w `results/` pozostają historycznymi artefaktami.

## Bramki

`GATES_KEEP_LOGS=1 bash tools/gates.sh` (jedyna bramka, **szeregowo**, bez
równoległych obciążeń CPU):

```
GATES_EXIT=0                      stderr PUSTRY (0 B)
=== 0. AST ===                   136 plików, błędów: 0  (#87: 132 + 4 nowe moduły)
=== 1. pytest ===                399 passed in 886.31s (0:14:46)
                                 = 392 z #87 + 7 kontrprzykładów #88
=== 2. sandbox ===               WYNIK: wszystkie testy izolacji przeszły
=== 3. list --tasks ===          EXIT=0, 1810 linii
=== 4. manifest ===              ts-85e7b059969f e5d076191582 e3484909bb32
                                 1786 ZGODNY True  (BEZ ZMIAN)
=== 5. validate_tasks ===        1786/1786 OK, problemy 0, fałszywe punkty 0
=== 6. audit_answers ===         297 / 1489 / 11990, INFRASTRUKTURA=0
=== PODSUMOWANIE: 0 błędów ===  WSZYSTKIE BRAMKI PRZESZŁY (full)
```

Logi: `/tmp/tmp.BsXLgbsPMq`, stdout `/tmp/g88.out`, stderr `/tmp/g88.err`,
status `/tmp/g88.status`.

Pozostałe kontrole (lekkie, już po bramce):

```
bash -n tools/gates.sh                                   -> OK
yaml.safe_load(.github/workflows/ci.yml)                  -> quick/packaging/full
pytest --collect-only -q                                  -> 399
pytest --collect-only -q -m "not toolchain"               -> 374 (25 deselected)
pip install --dry-run --no-deps --no-build-isolation -e . -> Would install localbench-1.0.0
```

`git status` przed commitem: 0 zmian w `localbench/tasks/` i w `manifest/`.
Wszystkie 1786 zadań, ich rubryki i grader są nienaruszone.

## Smoke'i w trakcie prac (dla porównania)

| przebieg | wynik |
|---|---|
| `-k "progress or summarize or score_pct or weighted_pct or effective_score or resume or test_86_ or test_87_"` | `41 passed, 345 deselected in 216.77s` |
| `-k "test_86_ or test_87_ or checkpoint or not_sent or rownolegly or kolejnosc"` przed podpięciem schedulingu | `22 passed, 364 deselected in 83.01s` |
| ten sam subset po pierwszym, **zapisanym** podpięciu `scheduling.py` | `6 failed, 16 passed` — `NameError: name 'records' is not defined` |
| ten sam subset po przywróceniu 7 inicjalizacji stanu wykonania | `22 passed, 364 deselected in 82.31s` |
| `-k "resume or merge or test_86_ or test_87_"` po wydzieleniu `merge_utils.py` | `25 passed, 361 deselected in 350.06s` |
| `-k "test_88_"` (7 nowych testów) | `7 passed, 386 deselected in 21.99s` |

Dwa kontrprzykłady #88 od razu wyłapały błędne założenia w testach, nie w
kodzie: `plan.interleave()` tasuje grupy równego kosztu dopiero powyżej 8
zadań (przy 6 różne seedy dają ten sam plan), a `_entry_layers()` sprawdza
truthiness (pusty `{"speed": {}}` to warstwa **niezmierzona**). Oba zachowania
są udokumentowane i pozostawione bez zmian.
