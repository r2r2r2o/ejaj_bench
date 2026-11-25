# Bramki i CI (#87, zaktualizowane po #88 i #89)

> **#88 nie zmienił bramki.** `tools/gates.sh` i `.github/workflows/ci.yml`
> pozostały nietknięte. Wydzielone moduły `scoring.py`, `progress.py`,
> `scheduling.py`, `merge_utils.py` wchodzą w krok AST (`localbench/`), a ich
> kontrakt jest sprawdzany przez 7 nowych testów `test_88_*` w kroku `pytest`.
> Jedyna bramka nadal jest jedna i nadal szeregowa. Po #88: **AST 136 plików,
> 0 błędów**, `399 passed in 886.31s`, `GATES_EXIT=0`, stderr pusty. Collect:
> 399 wszystkich / 25 `toolchain` / 374 bez. Szczegóły: `RAPORT-88.md`.

## Jedna komenda

```bash
bash tools/gates.sh            # pełna bramka, ~25–30 min
bash tools/gates.sh --quick    # bez opcjonalnych toolchainów, ~10–12 min
GATES_KEEP_LOGS=1 bash tools/gates.sh   # zostaw logi przy awarii
```

`gates.sh` jest **jedyną** bramką. Nie wolno dokładać własnych skryptów CI
odpalających `validate_tasks.py` i `audit_answers.py` obok niej — patrz niżej.

## Dlaczego SZEREGOWO

W #86 pełny `pytest`, `validate_tasks.py`, `audit_answers.py`, `sandbox` i
`list --tasks` uruchomiono w jednym `bash` przez `&` + `wait`. Wynik:

```
p89:  1 failed / 383 passed  (test_reference_answers_score_high)
      4× postgres: TIMEOUT po 60s
VAL=1 1786/1786 → 1782/1786, 4 problemy
AUD:  296/1490 zamiast 297/1489
```

PGlite **było** zainstalowane, `INFRASTRUKTURA: 0`. To było przeciążenie CPU,
nie regresja. Po powtórzeniu bez obciążenia: `384 passed`, `VAL=0`,
`1786/1786`, `297/1489/11990`. Bramka, która sama produkuje fałszywe alarmy,
jest gorsza niż brak bramki — dlatego `gates.sh` nie równolegli żadnego
ciężkiego kroku, a test `test_87_gates_sh_jest_poprawny_i_szeregowy` pilnuje,
żeby nikt nie dopisał ` &` na końcu wywołania.

## Co sprawdza

| krok | pełna | `--quick` | oczekiwany wynik |
|---|---|---|---|
| AST `localbench/`, `tests/`, aktywne `tools/` | ✔ | ✔ | 0 błędów |
| `pytest` | `tests -q` | `-m "not toolchain" -q` | rc=0 |
| `localbench sandbox` | ✔ | ✔ | 7/7, rc=0 |
| `localbench list --tasks` | ✔ | ✔ | rc=0, >100 linii |
| `compute_manifest()` vs `manifest/tasks-manifest.json` | ✔ | ✔ | `ZGODNY True` |
| `tools/validate_tasks.py` | ✔ | ✘ | rc=0, `problemy: 0` |
| `tools/audit_answers.py` | ✔ | ✘ | **rc=1** (niepusty `bad`), `INFRASTRUKTURA: 0` |

`audit_answers.py` zwraca 1 zawsze, gdy są zadania do ręcznej weryfikacji.
`gates.sh` sprawdza ten kod jawnie i odróżnia go od awarii — wcześniej łatwo
było wziąć `AUD=1` za regresję.

## Markery testów

`tests/conftest.py` dokłada markery na podstawie jawnych list w
`pyproject.toml`:

```bash
pytest -m "not toolchain" -q     # platform-independent
pytest -m toolchain -q           # tylko C/C++/Java/Kotlin/Node/PGlite
pytest tests -q                  # WSZYSTKO (domyślna pełna bramka)
```

Markery **nie zmieniają** domyślnego przebiegu ani liczby testów — dokładają
tylko metadane. Po #87: 25 z `toolchain`, 367 bez, 392 razem.

Regresje wykonawcze używają danych w `tests/`, w tym 63 dokładnych
identyfikatorów z hashami w `tests/fixtures/replay63-index.json`. Nie potrzebują
lokalnych raportów z ignorowanego `docs/audyty/`. Tylko dodatkowe kontrole
integralności historycznych raportów zgłaszają `SKIPPED`, gdy tych plików nie
ma. W lokalnym audycie użyj `pytest --require-audit-artifacts`, by brak pliku
zamiast pominięcia powodował błąd. Obecny, lecz uszkodzony raport jest błędem
w obu trybach.

## GitHub Actions

`.github/workflows/ci.yml` — trzy joby:

| job | co robi | zależy od |
|---|---|---|
| `quick` | `pip install -e .`, walidacja `pyproject.toml`, `--collect-only`, `localbench --help`, `gates.sh --quick` | — |
| `packaging` | `pip install -e .`, import `localbench.tasks` z katalogu `/tmp` (nie z repo), sprawdzenie że `localbench/tasks.py` nie wrócił | — |
| `full` | `npm ci` w `tools/pg` (PGlite), pełne `gates.sh` | `quick`, `packaging` |

`tools/pg/node_modules` i `tools/kotlinc/` są w `.gitignore`. Bez `npm ci`
osiem zadań `postgres` zgłasza `INFRASTRUKTURA` i `validate` spada do
1782/1786 — to brak zależności, nie regresja kodu.

## Świeży checkout — co MUSI być w repo

Dwie rzeczy znalezione w #87, które wcześniej były wykluczone z
`.gitignore` i łamały reproducible environment:

* `models.demo.yaml` — fixture dwóch testów, w tym
  `localbench --models-file models.demo.yaml list --tasks` z wady P2 oceny,
* `manifest/tasks-manifest.json` — wersja zestawu zadań, z którą `gates.sh`
  porównuje `compute_manifest()`. `results/` pozostaje ignorowane (historyczne
  artefakty wynikowe), stary `results/tasks-manifest.json` jest tylko
  fallbackiem dla lokalnych przebiegów.

## Version control

Repo zainicjowane (`git init`) z 222 plikami. Ustawienia autora nie są
zapisane w `.git/config` (plik wykluczony ze snapshotu workspace) — po
restarcie środowiska przed nowym commitem:

```bash
git config user.name  "..."
git config user.email "..."
```

## Wynik finalny (#87)

```
GATES_KEEP_LOGS=1 bash tools/gates.sh -> GATES_EXIT=0, 0 bledow, stderr pusty
392 passed in 868.95s | 1786/1786 OK | 297/1489/11990
ts-85e7b059969f ZGODNY True | sandbox 7/7 | list 1810 linii | AST 132 pliki
```

Pierwszy suchy bieg miał kosmetyczną wadę w kroku AST (brak przekierowania
stdout do logu). Zatrzymano go, poprawiono i uruchomiono pełną bramkę od nowa
— powyższy wynik pochodzi z jednego, ostatecznego przebiegu.

---

## #89 — workflow wykonywalny i lokalna symulacja jobów

### Co naprawiono w `ci.yml`

1. **Nazwy jobów bez zaszytych liczb testów.** Po #87 było „359 testów", po
   #88 „384 testy", po #89 jest 407 — nazwa kłamała przy każdej partii. Teraz
   opisują komendy (`pytest 'not toolchain'`, `pytest + validate + audit`), a
   test #89 pilnuje, by żadna trzycyfrowa liczba nie wróciła do `name`.
2. **`set -o pipefail`.** `python -m pytest --collect-only -q -m "not
   toolchain" | tail -2` połykało kod wyjścia collect-only. Pełna bramka
   dostaje `| tee gates.log` z tym samym zabezpieczeniem.
3. **Logi z awarii.** `GATES_KEEP_LOGS=1` + `actions/upload-artifact@v4`
   (`gates.log`, 7 dni). Wcześniej krok `if: failure()` tylko wypisywał
   „uruchom lokalnie".
4. **`setuptools>=68` jawnie we wszystkich 3 jobach.** `pyproject.toml`
   wymaga go w build-system; na czystym runnerze Python 3.13 nie ma go w
   głównym środowisku, a `pip install --no-build-isolation` (test #89,
   lokalna bramka) go potrzebuje.

### Co znaczy „CI wykonany" w tym workspace

**GitHub Actions nie został uruchomiony zdalnie.** Nie ma tu repozytorium
remote, `gh` CLI ani połączonej aplikacji GitHub — nie ma czego wypchnąć.
Udawanie zdalnego przebiegu byłoby gorsze niż jawne ograniczenie. Zamiast
tego wykonano **komendy wszystkich trzech jobów lokalnie**:

| job | lokalna symulacja |
|---|---|
| `quick` | `bash tools/gates.sh --quick` (AST + `pytest -m "not toolchain"` + sandbox + list + manifest + packaging) |
| `packaging` | `pip install --dry-run -e .`, `pip install --no-deps --no-build-isolation --target <tmp> .`, import `localbench.tasks` (1786) z `/tmp` bez ścieżek repo |
| `full` | `bash tools/gates.sh` (pełna bramka szeregowa, z `npm ci` dla PGlite) |

`test_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie` sprawdza ponadto
strukturę YAML (`needs`, `npm ci`, `pipefail`, artefakt, `setuptools>=68`)
i wykonuje suchą oraz prawdziwą instalację pakietu.

Aby uruchomić CI na GitHub Actions:

```bash
git remote add origin <URL-repozytorium>
git push -u origin HEAD          # on: push → quick + packaging → full
# albo: Actions → localbench gates → Run workflow (workflow_dispatch)
```

Wyniki lokalnych symulacji: `quick` → **`GATES_QUICK_EXIT=0`,
382 passed / 25 deselected in 857.28s**, `full` → **`GATES_EXIT=0`,
407 passed in 986.50s**, oba stderr puste, manifest bez zmian, 1786/1786
validate, 297/1489/11990 audit, `INFRASTRUKTURA=0`. Szczegóły:
`RAPORT-89.md`.

---

## #90 — izolacja hosta jest warunkiem bramki

`gates.sh` krok 2 (`localbench sandbox`) sprawdza teraz **politykę**, nie
tylko obecność `unshare`:

| `exec_policy()["mode"]` | krok 2 | pełny `pytest` |
|---|---|---|
| `isolated` | 9/9 kontrolnych ataków, `wszystkie testy izolacji przeszły` | działa |
| `refused` | 4 odmowy, `ocena wykonawcza ZABLOKOWANA (fail-closed)` | testy wykonawcze odrzucają → bramka czerwona |
| `unsafe` | rc=1, `tryb UNSAFE — izolacja hosta wyłączona` | bramka czerwona |

`gates.sh` akceptuje obie poprawne frazy sukcesu; **nigdy** nie ustawia
`LOCALBENCH_UNSAFE_EXEC`. `ci.yml` ma w `quick` i `full` krok wypisujący
`exec_policy()` i przerywający job w trybie `unsafe`.

Przełączniki do audytu:

```bash
LOCALBENCH_FORCE_NO_ISOLATION=1 localbench sandbox   # rc=0, 4 odmowy
LOCALBENCH_FORCE_NO_ISOLATION=1 LOCALBENCH_UNSAFE_EXEC=1 localbench sandbox  # rc=1
```

Pełna bramka **wymaga zweryfikowanej izolacji hosta** (`unshare -rn -m` +
tmpfs). Na runnerze bez niej `pytest` nie przejdzie — to zamierzone
fail-closed, a nie błąd konfiguracji CI. Wyniki: `RAPORT-90.md`.
