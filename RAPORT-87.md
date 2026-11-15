# Raport #87 — konsolidacja drzewa, packaging i CI (P2)

Data: 2026-11-15 · wybór użytkownika po #86: **„P2: konsolidacja drzewa i
CI"** — duplikat drzewa `llm-bench/`, martwy `localbench/tasks.py`, podział
`quality.py`/CLI, bramki w CI.

Werdykt oceny zewnętrznej bez zmian: **continue, nie rewrite**. Nie powstała
nowa aplikacja; nie zmieniono treści, rubryki ani oceny żadnego z 1786 zadań.
Manifest zestawu pozostaje `ts-85e7b059969f`.

## Co mówi ocena

> „**P2: Maintainability problems are real but do not justify discarding the
> whole project.** The root contains a diverging nested llm-bench copy and an
> obsolete `localbench/tasks.py` alongside the active `localbench/tasks/`
> package. ... `quality.py` combines grading dispatch, scheduling, persistence,
> summaries and progress output."

> „**Canonicalize the source tree without deleting unreviewed work**, establish
> version control for the supplied folder, package the application with a
> reproducible environment, separate platform-independent and
> optional-toolchain tests, and gradually extract scheduling/storage/
> presentation. No wholesale rewrite is needed for these changes."

> Sekwencja, pkt 5: „Consolidate the source tree, packaging and CI; **then**
> split quality.py and CLI by responsibility **while preserving working
> behavior**."

## Ustalenie wstępne: w tym workspace NIE ma zagnieżdżonej kopii

Ocena opisywała `W:/bench/llm-bench/` na Windows: „Comparing root
localbench/tests Python files against the nested copy: 116 identical, seven
different". W dostarczonym workspace:

* `/home/user/llm-bench/` jest jedynym drzewem (brak `llm-bench/llm-bench/`),
* 123 pliki `.py` w `localbench/` — **0 identycznych duplikatów** wg SHA-256,
* `tools/tasks_version.py` (119 linii) nie jest kopią logiki, tylko otoczką
  CLI importującą `localbench.tasks_version` (431 linii).

Nie było więc czego kasować. Zgodnie z „without deleting unreviewed work"
zrobiono co innego: opisano `tools/` w `tools/README.md` (bramki / biblioteki
importowane przez testy / **generatory danych** / audyty jednorazowe), żeby
następna osoba nie wyrzuciła `tools/etap35_data/` — ten katalog naprawdę
buduje `localbench/tasks/etap35_h|v|u.py` i jest udokumentowany w
`README.md` oraz `docs/przewodnik.md`.

## Co zrobiono

| # | zmiana | plik |
|---|---|---|
| 1 | Martwy `localbench/tasks.py` (440 linii) przeniesiony, **nie usunięty**, z manifestem SHA-256 | `archive/legacy/tasks.py`, `archive/legacy/manifest.json`, `archive/README.md` |
| 2 | **Storage** wydzielony z `quality.py`: jedna atomowa funkcja zapisu dla checkpointu i RunSpecu | `localbench/result_store.py` |
| 3 | Packaging: build backend, zależności, `localbench` jako konsola, konfiguracja pytest | `pyproject.toml` |
| 4 | `tools/` jako jawny pakiet + mapa ~50 skryptów | `tools/__init__.py`, `tools/README.md` |
| 5 | Markery `toolchain` / `slow` — podział bez zmiany domyślnego przebiegu | `tests/conftest.py` |
| 6 | **Jedna bramka, szeregowo**, z trybem `--quick` | `tools/gates.sh` |
| 7 | CI: 3 joby (`quick`, `packaging`, `full`) | `.github/workflows/ci.yml` |
| 8 | Version control + naprawa reproducible environment | `.git/`, `.gitignore`, `manifest/tasks-manifest.json` |

### 1. Martwy moduł — dlaczego był martwy

Python rozwiązuje `localbench.tasks` jako **pakiet** zanim sięgnie po moduł
`localbench/tasks.py`. Zmierzone przed przeniesieniem:

```
t.__file__             -> .../localbench/tasks/__init__.py
hasattr(t, "__path__") -> True
len(t.TASKS)           -> 1786
```

440 linii udawało więc aktywny rejestr przy czytaniu kodu. Po przeniesieniu
import daje dokładnie to samo. `archive/legacy/manifest.json` przechowuje
`sha256 = f84fe3a8…b8`, 440 linii, 17066 bajtów — można zweryfikować, że nic
nie zmieniono w treści.

### 2. `gradually extract ... storage ... preserving working behavior`

`localbench/result_store.py` ma `zapisz_json_atomowo`, `wczytaj_json`,
`zapisz_checkpoint`, `zapisz_runspec`, `sciezka_runspec`.
`quality._zapisz_checkpoint` jest **aliasem** na
`result_store.zapisz_checkpoint` (nie kopią), a `runspec.save_runspec` /
`load_runspec` / `runspec_path_for` delegują do tej samej warstwy. Kształt
JSON-a, sygnatura, połknięcie `OSError` i sprzątanie `.tmp` są identyczne —
`384 passed` z #86 pozostaje miarą. Scheduling i presentation **zostają** w
`quality.py`: ocena mówi „gradually", a nie „split everything now".

### 3–4. Reproducible environment

`pyproject.toml` (`setuptools`, `pip install -e .`, `localbench =
localbench.cli:main`, markery pytest, **bez** `addopts`) nie zmienia wyniku
`pytest tests -q`. `tools/__init__.py` usuwa zależność od implicit namespace
package, na której opierały się cztery importy w `tests/test_localbench.py`.

Dwie realne luki znalezione przy okazji:

* **`models.demo.yaml` było w `.gitignore`**, a wymagają go dwa testy — w tym
  `localbench --models-file models.demo.yaml list --tasks`, czyli dokładnie
  przypadek z wady P2 oceny (`Task.category` → `domain`). Świeży checkout CI
  dostałby `ConfigError` i `rc=2`. Wpis usunięty, plik w repo, test to pilnuje.
* **`results/` jest ignorowane**, a `results/tasks-manifest.json` czytał
  `tools/gates.sh`. Manifest **zestawu** to część kodu, nie wynik pomiaru, więc
  trafił do `manifest/tasks-manifest.json` (wersjonowany). Stary plik zostaje
  jako fallback dla lokalnych przebiegów; `tools/tasks_version.py --out`
  domyślnie pisze teraz do ścieżki wersjonowanej.

### 5–7. Podział testów i CI

`tests/conftest.py` dokłada markery na podstawie **jawnych list**, nie
heurystyki. `pytest --collect-only -m toolchain` wybiera 25 testów,
`-m "not toolchain"` — 367 (łącznie 392 po #87). Domyślny przebieg nadal
wykonuje wszystkie. `PytestUnknownMarkWarning` nie występuje.

`tools/gates.sh` uruchamia AST → pytest → sandbox → list → manifest →
validate → audit **szeregowo**. To bezpośrednia lekcja z #86: pierwsza pełna
bramka odpalona równolegle z czterema innymi procesami dała `1 failed /
383 passed` i 4× `TIMEOUT po 60s` na `postgres` przy zainstalowanym PGlite.
Skrypt jawnie akceptuje `AUD=1` (niepusty `bad`) i wymaga
`INFRASTRUKTURA = 0`, więc nie zamienia oczekiwanego sygnału w fałszywy alarm.

CI ma trzy joby: `quick` (`gates.sh --quick`, bez toolchainów), `packaging`
(`pip install -e .` + import z `/tmp`, sprawdzenie że `tasks.py` nie wrócił),
`full` (potrzebuje obu; `npm ci` odtwarza PGlite, potem `gates.sh`).

### 8. Version control

`git init` + pierwszy commit obejmuje 222 pliki (98 776 linii). `.gitignore`
wyklucza wyniki, `node_modules`, `kotlinc/`, `__pycache__`, build artefakty.
Ustawienia autora przekazane przez `git -c` (nie zapisane w `.git/config`,
który nie jest częścią snapshotu workspace) — po restarcie środowiska nowy
commit wymaga ponownego `git config user.name/user.email`. **Zweryfikowano**,
że samo repo przetrwa bez tego pliku: kopia `.git/` z usuniętym `config`
nadal czyta oba commity (`git log --oneline`), bo `repositoryformatversion = 0`
jest wartością domyślną. Packaging sprawdzony przez
`pip install --dry-run --no-deps --no-build-isolation -e .` →
`Would install localbench-1.0.0`, rc=0.

## Kontrprzykłady (8 testów `#87`)

1. `localbench.tasks` jest pakietem z 1786 zadaniami; `localbench/tasks.py`
   nie istnieje; archiwum istnieje, jego SHA-256 i liczba linii zgadzają się
   z manifestem.
2. Brak zagnieżdżonej kopii; 0 duplikatów hash w `localbench/**/*.py`;
   `tools/tasks_version.py` deleguje, nie kopiuje.
3. `quality._zapisz_checkpoint is result_store.zapisz_checkpoint`; RunSpec i
   checkpoint zapisują się przez jedną warstwę, bez `.tmp`; `OSError` jest
   połknięty i sprząta plik tymczasowy.
4. `pyproject.toml` poprawny, ma entry point, markery, **brak `addopts`**;
   `tools/__init__.py` i `tools/README.md` istnieją.
5. `--collect-only` z `-m toolchain` / `not toolchain` dzieli zbiór bez
   zmiany liczby i bez niezarejestrowanych markerów.
6. `models.demo.yaml` nie jest ignorowany i ładuje się; `ci.yml` ma 3 joby,
   `full.needs == {quick, packaging}`, `npm ci` i `gates.sh`.
7. `bash -n tools/gates.sh` przechodzi; żadne ciężkie wywołanie nie kończy
   się `&` (bramka nie produkuje własnych TIMEOUT-ów); `--quick` obecny.
8. Wersjonowany `manifest/tasks-manifest.json` jest zgodny z
   `compute_manifest()` i nie jest ignorowany; CLI i `gates.sh` wskazują na
   nową ścieżkę.

## Jawne ograniczenia (bez zmian)

* **P0 nadal otwarte:** piaskownica ≠ granica hosta (#71), kontaminacja testów
  (hardkod oczekiwanych danych jako DANE, #85), 1489 zadań w kwarantannie
  podatnych na zaprzeczenie. #87 nie dotyka oceniania ani izolacji.
* **P2 wykonane częściowo:** wydzielono wyłącznie **storage**. Scheduling,
  summaries, progress output i podział `cli.py` pozostają w `quality.py` /
  `cli.py` — zgodnie z „gradually ... while preserving working behavior".
* **CI nie był uruchamiany na GitHub Actions** — zweryfikowano lokalnie YAML,
  `bash -n`, `--collect-only` i pełną bramkę. Workflow jest konfiguracją, której
  wykonanie zależy od środowiska zewnętrznego.
* Stare wyniki w `results/` nadal są historycznymi artefaktami; nie wolno
  mieszać ich z poprawionym scoringiem jako porównywalnymi pomiarami.

## Bramki

Jedna komenda na ostatecznym stanie kodu, bez równoległych procesów:

```
GATES_KEEP_LOGS=1 bash tools/gates.sh       -> GATES_EXIT=0, 0 błędów
```

```
0. AST:              132 pliki (localbench/ + tests/ + aktywne tools/), 0 błędów
1. pytest:          392 passed in 868.95s (0:14:28), stderr pusty
2. sandbox:         EXIT=0, 7/7, "wszystkie testy izolacji przeszły"
3. list --tasks:    EXIT=0, 1810 linii
4. manifest:        ts-85e7b059969f, CONTENT e5d076191582, RUBRIC e3484909bb32,
                    1786 zadań, ZGODNY True (wersjonowany manifest/)
5. validate_tasks:  VAL=0, 1786/1786 OK, 0 problemów, 0 bez wzorca,
                    0 fałszywych punktów, 0 punktów z promptu
6. audit_answers:   AUD=1 (oczekiwany przy niepustym `bad`),
                    297 czystych / 1489 z problemami / 11990 próbek,
                    INFRASTRUKTURA = 0
```

Dodatkowo zweryfikowane poza `gates.sh`:

```
pytest --collect-only -q            392 tests
pytest --collect-only -q -m toolchain       25/392
pytest --collect-only -q -m "not toolchain" 367/392
python -m pip install --dry-run --no-deps --no-build-isolation -e .
    -> Would install localbench-1.0.0, rc=0
yaml.safe_load(.github/workflows/ci.yml) -> joby quick / packaging / full
bash -n tools/gates.sh                   -> rc=0
git log --oneline                        -> 2 commity (#87)
```

**392 = 384 (po #86) + 8 kontrprzykładów #87.** Manifest bez zmian: partia
nie dotyka treści zadań, wzorców, rubryk ani oceniania. Wszystkie stderr puste.

Pierwszy suchy bieg `gates.sh` miał kosmetyczną wadę: krok AST nie
przekierowywał stdout do pliku logu, więc `[ OK ]` było puste, a stderr
zawierał `tail: cannot open .../ast.out`. Bieg zatrzymano, poprawiono
(`> "$TMP/ast.out"`) i uruchomiono bramkę od nowa na ostatecznym skrypcie —
powyższy wynik pochodzi z tego jednego, pełnego przebiegu.
