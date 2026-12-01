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

### Szeregowe kroki bramki

Ciężkie kroki biegną szeregowo, żeby przeciążenie CPU nie powodowało
fałszywych timeoutów (m.in. PGlite). Nie uruchamiaj kroków bramki w tle.

### Równoległość wewnątrz pytest

To osobna decyzja niż współbieżne uruchamianie kroków bramki. Lokalny test
wybranych, niezależnych plików można uruchomić przez opcjonalne `pytest-xdist`
z `-n 2 --dist loadfile`, a po lokalnym pomiarze zwiększyć limit np. do 4.
Nie ustawiaj `-n auto` globalnie. Każdy worker zbiera komplet wskazanych testów, więc
koszt kolekcji nie dzieli się przez liczbę workerów. Na porównanie trybów
użyj niezmienionego drzewa, tej samej selekcji i osobnych katalogów tymczasowych;
porównaj rezultaty konkretnych testów, nie tylko liczbę zielonych.
Domyślna bramka oraz testy toolchainów i wrażliwe na timeout pozostają
szeregowe; wynik wybranego podzbioru nie zastępuje pełnej bramki. Wynik
regresji na 12 workerach: [stan wdrożenia v3](wdrozenie-v3.md#weryfikacja).

## Co sprawdza

| krok | pełna | `--quick` | oczekiwany wynik |
|---|---|---|---|
| AST `localbench/`, `tests/`, aktywne `tools/` | ✔ | ✔ | 0 błędów |
| `pytest` | `tests -q` | `-m "not toolchain" -q` | rc=0 |
| `python -m localbench.cli sandbox` | ✔ | ✔ | rc=0; akceptowane frazy: `wszystkie testy izolacji przeszły` albo `ocena wykonawcza ZABLOKOWANA (fail-closed)` |
| `localbench list --tasks` | ✔ | ✔ | rc=0, >100 linii |
| `compute_manifest()` vs `manifest/tasks-manifest.json` | ✔ | ✔ | `ZGODNY True` (wymaga: `set_label`, `content_hash`, `rubric_hash`, `task_count`) |
| `tools/v3_migracja.py --check` i `tools/v3_audyt.py` | ✔ | ✔ | zgodny `manifest/task-spec-v3.json` i kontrole kontraktu TaskSpec, bez `LOCALBENCH_NOTES` |
| `tools/validate_tasks.py` | ✔ | ✘ | rc=0, `problemy: 0`; `INFRA_POMINIECIA: N` = brak narzędzia (pominięcie, **nie** regresja) |
| `tools/audit_answers.py` | ✔ | ✘ | **rc=0** + `zaprzeczenie_pct < 5` + `keyword_dump_mean < 0.34`; `infra=N` nie jest awarią |

`audit_answers.py` jest twardą bramką: `gates.sh` sprawdza kod wyjścia i oba
progi w `AUDIT_METRICS:`. Wyniki `quick` i `packaging` nie obejmują tego
audytu. Nawet sukces bramki nie jest niezależną walidacją rubryk ani zgodą
na ranking (README: [Ograniczenia ewaluatorów](../README.md#ograniczenia-ewaluatorów)).

Brak narzędzia (`rg`, `kotlinc`, PGlite, izolacja) jest klasyfikowany przez
`localbench/infra.py::is_infra_error` i liczony jako `INFRA_POMINIECIA` /
`AUDIT_METRICS: infra=N` — nie kończy już skryptu tracebackiem i nie jest
mylony ze złym wzorcem ani z awarią ewaluatora. Krok 2 (`sandbox`) jest świadomy
fail-closed: na maszynie bez zweryfikowanej izolacji poprawna brama raportuje
ODMOWĘ i też jest zielona; natomiast pełny `pytest` wtedy **nie przejdzie**
(zadania wykonawcze odmawiają). To zamierzone.

Kody wyjścia: `0` — wszystko OK, `1` — co najmniej jedna bramka zawiodła.

## Markery testów

Markery są jawne w pliku testu. `conftest.py` nie dodaje ich na podstawie
prefiksów nazw:

```python
import pytest
pytestmark = pytest.mark.toolchain                       # jeden marker
pytestmark = [pytest.mark.toolchain, pytest.mark.slow]   # kilka
```

```bash
pytest -m "not toolchain" -q     # platform-independent (używane w `--quick` i w jobie `quick`)
pytest -m toolchain -q           # testy z narzędziami systemowymi
pytest tests -q                  # WSZYSTKO (domyślna pełna bramka)
```

`conftest.py` rejestruje markery, opcję `--require-audit-artifacts` i fixture'y.
Testy v3 używają kontrolowanych danych tymczasowych; historyczna inspekcja A19
uruchamia się tylko po dostarczeniu własnego artefaktu. Regresję pilnuje
`tests/test_p0_markery_sa_jawne.py`. Pełna lista narzędzi systemowych jest
w README: [Narzędzia systemowe](../README.md#narzędzia-systemowe); job `full` instaluje `ripgrep`/`jq` przez
`apt` oraz PGlite przez `npm ci`.

### Przygotowanie środowiska i interpretacja braków

`python-hcl2` to zależność Pythona wymagana również przez testy nieoznaczone
`toolchain`: przed testami zainstaluj zależności projektu (`pip install -e .`
lub `pip install -r requirements.txt`). Sama obecność `rg` w PATH powłoki nie
wystarcza dla każdej ścieżki: część workerów używa oczyszczonego PATH
`/usr/local/bin:/usr/bin:/bin`. Dla PGlite potrzebny jest Node oraz katalog
`tools/pg/node_modules`; po odtworzeniu snapshotu może go nie być. Instalacja
`(cd tools/pg && npm ci)` korzysta z lockfile i wymaga dostępu do pakietu.

Po odtworzeniu środowiska sprawdź wersje narzędzi z tego samego `PATH`, z którego
ruszy bramka. W szczególności `bash tools/pobierz_toolchainy.sh` pomija instalację
Kotlina, jeśli `tools/kotlinc/bin/kotlinc` jest wykonywalny. Po częściowym
odtworzeniu katalogu sprawdź `kotlinc -version`: sam launcher nie wystarcza,
jeśli brakuje bibliotek w `tools/kotlinc/lib/`. Sprawdź też `java -version`,
`dotnet --list-sdks` i `pwsh --version`, jeśli dany podzbiór ich wymaga.

Pomocnicza diagnostyka bez uruchamiania testów, z katalogu repozytorium:

```bash
python -c 'import hcl2; print("hcl2:", hcl2.__file__)'
python -c 'from localbench.native_ext import toolchain_status; print(toolchain_status()["postgres"])'
python -c 'import shutil; from localbench.sandbox import _clean_env; print("rg w domyślnym PATH workera:", shutil.which("rg", path=_clean_env()["PATH"]))'
python -m localbench sandbox --json
```

To kontrole wskazówek, nie pełna bramka: wykrycie pliku i wynik sondy nie
potwierdzają poprawności wszystkich uruchomień. `sandbox` wykonuje sondy
izolacji, a jej odmowa nie jest zgodą na `LOCALBENCH_UNSAFE_EXEC`. Nie każda
ścieżka używa tego samego PATH. Ciężkie testy uruchamiaj szeregowo, aby
ograniczyć pozorne timeouty. Wynik testów oznaczonych `toolchain` nie jest
wynikiem quick ani full gate.

Uwaga na `tools/sprawdz_toolchainy.sh`: nie jest narzędziem tylko do odczytu.
Zmienia prawa lokalnego `kotlinc`, może wykonać `npm install` w `tools/pg`,
tworzy tymczasowe pliki i obecnie kończy się kodem 0 także po wypisaniu błędów.
Nie należy traktować samego kodu wyjścia jako potwierdzenia gotowości. Skrypt
Kotlina używa prywatnego katalogu tymczasowego usuwanego przy normalnym wyjściu;
nagłe zakończenie procesu może pozostawić katalog.

Regresje wykonawcze korzystają z danych w `JSONdata/test_data/` (w tym 63
identyfikatorów z hashami w `JSONdata/test_data/replay63-index.json`). Nie potrzebują lokalnych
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
* `JSONdata/test_data/` — wersjonowane dane regresji, także fixture’y replay,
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

## Wersje akcji i status izolacji

Workflow używa `actions/checkout@v5`, `actions/setup-python@v6`,
`actions/setup-node@v4` i `actions/upload-artifact@v4`. Strukturę i wersje sprawdza
`tests/test_p2_sandbox_status_w_kazdym_raporcie.py`.

Każdy wynik i raport niesie `meta.sandbox_status` ze stabilnym `status_id`
(jądro / architektura / zweryfikowana izolacja / tryb wykonania). Dzięki temu
przebiegi z różnych maszyn mają jawny „mianownik": `merge` odmawia zestawienia
jakości z różnym `status_id` (`--allow-mixed` to świadoma zgoda), `resume`
ostrzega przy łatce z innej piaskownicy, a pliki starszego formatu dostają
`unknown` zamiast fałszywego statusu. **Nie zmienia to kroków `gates.sh`** —
regresję wyłapuje jego krok `pytest` (nowy plik testów działa też w `--quick`,
bo nie wymaga toolchainu). Szczegóły: `README.md` → „Status piaskownicy".
