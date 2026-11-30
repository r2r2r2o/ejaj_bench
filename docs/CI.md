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

### Równoległość wewnątrz pytest

To osobna decyzja niż współbieżne uruchamianie kroków bramki. Lokalny test
wybranych, niezależnych plików można uruchomić przez opcjonalne `pytest-xdist`
z `-n 2 --dist loadfile`, a po lokalnym pomiarze zwiększyć limit np. do 4.
Nie ustawiaj `-n auto` globalnie. Każdy worker zbiera komplet wskazanych testów, więc
koszt kolekcji nie dzieli się przez liczbę workerów. Na porównanie trybów
użyj niezmienionego drzewa, tej samej selekcji i osobnych katalogów tymczasowych;
porównaj rezultaty konkretnych testów, nie tylko liczbę zielonych.
Domyślna bramka oraz testy toolchainów i wrażliwe na timeout pozostają
szeregowe; wynik wybranego podzbioru nie zastępuje pełnej bramki.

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

**P0 (2026-11-26): krok 6 jest twardą bramką, nie „raportem do sprawdzenia".**
Dawniej `audit_answers.py` zwracał 1 przy niepustym `bad` i `gates.sh` traktował
to jako wynik OCZEKIWANY — czyli znane ~94% zadań akceptujących zaprzeczenie
dawało zielony build. Teraz bramka parsuje `AUDIT_METRICS:` i wymaga trzech
warunków naraz (`rc=0`, próg zaprzeczenia, próg keyword-dump). Na obecnym
rejestrze ewaluatorów frazowych **pełna bramka jest celowo czerwona** — to
sygnał, że wyników `quality` nie wolno używać do rankingu (README „Znane
ograniczenia"). Job `quick` i `packaging` są zielone; `full` zacznie
przechodzić dopiero po wymianie oceny tekstowej.

Brak narzędzia (`rg`, `kotlinc`, PGlite, izolacja) jest klasyfikowany przez
`localbench/infra.py::is_infra_error` i liczony jako `INFRA_POMINIECIA` /
`AUDIT_METRICS: infra=N` — nie kończy już skryptu tracebackiem i nie jest
mylony ze złym wzorcem ani z awarią ewaluatora. Krok 2 (`sandbox`) jest świadomy
fail-closed: na maszynie bez zweryfikowanej izolacji poprawna brama raportuje
ODMOWĘ i też jest zielona; natomiast pełny `pytest` wtedy **nie przejdzie**
(zadania wykonawcze odmawiają). To zamierzone.

Kody wyjścia: `0` — wszystko OK, `1` — co najmniej jedna bramka zawiodła.

## Markery testów

**P0 (2026-11-26): markery są JAWNE w pliku testu, nie dokładane w `conftest.py`.**
Dawniej `pytest_collection_modifyitems()` zgadywało je po prefiksach nazw, więc
`test_exact_payload[...]` czy `test_0194_*` (PGlite/rg) trafiały do bramki
„platform-independent" i wywracały job `quick` na świeżym runnerze. Teraz każdy
plik deklaruje wymagania sam:

```python
import pytest
pytestmark = pytest.mark.toolchain                       # jeden marker
pytestmark = [pytest.mark.toolchain, pytest.mark.slow]   # kilka
```

```bash
pytest -m "not toolchain" -q     # platform-independent (używane w `--quick` i w jobie `quick`)
pytest -m toolchain -q           # 106 testów: C/C++/Java/Kotlin/Node/PGlite/rg + pełny rejestr
pytest tests -q                  # WSZYSTKO (domyślna pełna bramka)
```

`conftest.py` rejestruje markery, opcję `--require-audit-artifacts` i fixture'y.
Testy v3 używają kontrolowanych danych tymczasowych; historyczna inspekcja A19
uruchamia się tylko po dostarczeniu własnego artefaktu. Regresję pilnuje
`tests/test_p0_markery_sa_jawne.py`. Pełna lista narzędzi systemowych jest
w README → „Wymagania systemowe"; job `full` instaluje `ripgrep`/`jq` przez
`apt` oraz PGlite przez `npm ci`.

### Przygotowanie środowiska i interpretacja braków

`python-hcl2` to zależność Pythona wymagana również przez testy nieoznaczone
`toolchain`: przed testami zainstaluj zależności projektu (`pip install -e .`
lub `pip install -r requirements.txt`). Sama obecność `rg` w PATH powłoki nie
wystarcza dla każdej ścieżki: część workerów używa oczyszczonego PATH
`/usr/local/bin:/usr/bin:/bin`. Dla PGlite potrzebny jest Node oraz katalog
`tools/pg/node_modules`; po odtworzeniu snapshotu może go nie być. Instalacja
`(cd tools/pg && npm ci)` korzysta z lockfile i wymaga dostępu do pakietu.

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

**P0 (2026-11-26) — co naprawiono w samym CI.** Wszystkie 3 pierwsze runy
kończyły się `failure` na kroku „Walidacja pyproject.toml", bo asercja
`"tool.pytest.ini_options" in str(d["tool"])` była zawsze fałszywa (`tomllib`
zwraca `d["tool"]["pytest"]["ini_options"]`). Przez to `gates.sh --quick` nigdy
nie uruchomił się w CI, a `full` (`needs: [quick, packaging]`) zawsze był
`skipped`. Dodatkowo job `packaging` wymagał `archive/legacy/tasks.py`, który
został usunięty w `05fd509` — teraz aseruje jego **brak**, razem z testem
`test_0948`. Poprawka asercji + jawne markery sprawiają, że `quick` faktycznie
odpala testy bez żadnych narzędzi systemowych.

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

## Wersje akcji i wspólny mianownik (P2 #9 / #10)

Workflow używa dokładnie `actions/checkout@v5` i `actions/setup-python@v6`
(3 joby), bez przestarzałego ostrzeżenia `Node.js 20 is deprecated`.
`actions/setup-node@v4` i `actions/upload-artifact@v4` zostają bez zmian —
#9 dotyczy wyłącznie dwóch wskazanych akcji. Strukturę i wersje sprawdza
`tests/test_p2_sandbox_status_w_kazdym_raporcie.py`.

Każdy wynik i raport niesie `meta.sandbox_status` ze stabilnym `status_id`
(jądro / architektura / zweryfikowana izolacja / tryb wykonania). Dzięki temu
przebiegi z różnych maszyn mają jawny „mianownik": `merge` odmawia zestawienia
jakości z różnym `status_id` (`--allow-mixed` to świadoma zgoda), `resume`
ostrzega przy łatce z innej piaskownicy, a pliki starszego formatu dostają
`unknown` zamiast fałszywego statusu. **Nie zmienia to kroków `gates.sh`** —
regresję wyłapuje jego krok `pytest` (nowy plik testów działa też w `--quick`,
bo nie wymaga toolchainu). Szczegóły: `README.md` → „Status piaskownicy".
