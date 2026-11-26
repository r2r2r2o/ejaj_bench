# Bramki i CI

## Jedna komenda

```bash
bash tools/gates.sh            # pełna bramka (~25–30 min)
bash tools/gates.sh --quick    # bez opcjonalnych toolchainów (~10–12 min)
GATES_KEEP_LOGS=1 bash tools/gates.sh   # zachowaj logi kroków w $TMP przy awarii
```

`tools/gates.sh` jest **jedyną** bramką. Nie dokładaj własnych skryptów CI
odpalających `validate_tasks.py` i `audit_answers.py` obok niej. Krok AST
(`localbench/`, `tests/`, aktywne `tools/`) wykonuje się przed wszystkim —
składnia się nie parsuje, nie ma bramki.

### Dlaczego SZEREGOWO (założenie projektowe)

Ciężkie kroki nigdy nie biegną równolegle w jednej bramce. Wcześniejsza próba
z `&` + `wait` produkowała fałszywe awarie (`postgres` kończył z `TIMEOUT po 60s`
przy `INFRASTRUKTURA: 0` — przeciążenie CPU, nie regresja). Bramka, która sama
generuje fałszywe alarmy, jest gorsza niż brak bramki. Testy regresji
(`test_87_gates_sh_jest_poprawny_i_szeregowy`) pilnują, żeby nikt nie dopisał
`&` do wywołania kroku bramki.

## Co sprawdza

| krok | pełna | `--quick` | oczekiwany wynik |
|---|---|---|---|
| AST `localbench/`, `tests/`, aktywne `tools/` | ✔ | ✔ | 0 błędów |
| `pytest` | `tests -q` | `-m "not toolchain" -q` | rc=0 |
| `python -m localbench.cli sandbox` | ✔ | ✔ | rc=0; akceptowane frazy: `wszystkie testy izolacji przeszły` albo `ocena wykonawcza ZABLOKOWANA (fail-closed)` |
| `localbench list --tasks` | ✔ | ✔ | rc=0, >100 linii |
| `compute_manifest()` vs `manifest/tasks-manifest.json` | ✔ | ✔ | `ZGODNY True` (wymaga: `set_label`, `content_hash`, `rubric_hash`, `task_count`) |
| `tools/validate_tasks.py` | ✔ | ✘ | rc=0, `problemy: 0` |
| `tools/audit_answers.py` | ✔ | ✘ | **rc=1** (niepusty `bad`), `INFRASTRUKTURA: 0` |

`audit_answers.py` zwraca 1 zawsze, gdy są zadania do ręcznej weryfikacji —
`gates.sh` rozróżnia to od prawdziwej awarii. Krok 2 (`sandbox`) jest świadomy
fail-closed: na maszynie bez zweryfikowanej izolacji poprawna brama raportuje
ODMOWĘ i też jest zielona; natomiast pełny `pytest` wtedy **nie przejdzie**
(zadania wykonawcze odmawiają). To zamierzone.

Kody wyjścia: `0` — wszystko OK, `1` — co najmniej jedna bramka zawiodła.

## Markery testów

`tests/conftest.py` dokłada metadane na podstawie jawnych list:

```bash
pytest -m "not toolchain" -q     # platform-independent (używane w `--quick` i w jobie `quick`)
pytest -m toolchain -q           # tylko C/C++/Java/Kotlin/Node/PGlite
pytest tests -q                  # WSZYSTKO (domyślna pełna bramka)
```

Markery **nie zmieniają** domyślnego przebiegu ani liczby testów. Lista `TOOLCHAIN_PREFIXES`
(środowiska z opcjonalnymi toolchainami) i `SLOW_NAMES` są jawne i komentowane
w `tests/conftest.py`; testy wyodrębnione z dawnego `test_narzedzia.py` niosą
`pytestmark = pytest.mark.toolchain` we własnych plikach (P5 — jeden test na plik).

Regresje wykonawcze korzystają z danych w `tests/` (w tym 63 identyfikatorów
z hashami w `tests/fixtures/replay63-index.json`). Nie potrzebują lokalnych
raportów z ignorowanego `docs/audyty/`; brak takich raportów daje `SKIPPED`,
chyba że podasz `pytest --require-audit-artifacts` — wtedy brak pliku jest
błędem, a uszkodzony raport jest błędem w obu trybach.

## GitHub Actions

`.github/workflows/ci.yml` — trzy joby (`on: push`, `pull_request`, `workflow_dispatch`):

| job | co robi | zależy od |
|---|---|---|
| `quick` | `pip install -e .` (jawnie `setuptools>=68`), asercja `pyproject.toml`, `pytest --collect-only`, `localbench --help`, krok `exec_policy()` (przerywa przy `unsafe`/`LOCALBENCH_UNSAFE_EXEC`), `bash tools/gates.sh --quick` | — |
| `packaging` | `pip install -e .`, import `localbench.tasks` z `/tmp` (poza repo) — wymagane `TASKS == 1786`, `SCHEMA_VERSION == 2`, brak `localbench/tasks.py` | — |
| `full` | `npm ci` w `tools/pg` (PGlite), krok `exec_policy()`, `bash tools/gates.sh` z `GATES_KEEP_LOGS=1`, przy awarii upload `gates.log` (7 dni) | `quick`, `packaging` |

`concurrency: cancel-in-progress` na gałęzi. Runner: `ubuntu-latest`, Python 3.13,
Node 20 (tylko `full`). `tools/pg/node_modules` oraz pobierane lokalnie toolchainy (`tools/kotlinc/`,
`tools/jdk/`, `tools/node/`, `tools/mingw64/`) są w `.gitignore`; bez `npm ci`
zadania `postgres` zgłaszają `INFRASTRUKTURA` i `validate_tasks.py` spada
poniżej 1786/1786 — to brak zależności, nie regresja kodu.

Wyzwalanie ręczne: Actions → „localbench gates” → Run workflow.

## Świeży checkout — co MUSI być w repo

* `models.demo.yaml` — fixture testów `list --models-file models.demo.yaml`,
* `manifest/tasks-manifest.json` — baza porównania kroku manifestu.
  `results/` pozostaje ignorowane; stary `results/tasks-manifest.json` jest
  tylko fallbackiem dla lokalnych przebiegów sprzed wersjonowania zestawu.

## Przełączniki audytu izolacji

```bash
LOCALBENCH_FORCE_NO_ISOLATION=1 localbench sandbox   # wymusza ODMOWĘ (fail-closed)
LOCALBENCH_FORCE_NO_ISOLATION=1 LOCALBENCH_UNSAFE_EXEC=1 localbench sandbox  # jawny tryb unsafe (rc != 0 dla bramki)
```

`gates.sh` nigdy nie akceptuje `LOCALBENCH_UNSAFE_EXEC` (nawet przy zielonej
sondzie). Pełna bramka **wymaga zweryfikowanej izolacji hosta** — na runnerze
bez niej `pytest` nie przejdzie; to zamierzone zachowanie fail-closed.
