# Raport #89 — domknięcie luk P1 (pełna proweniencja, fail-closed merge, CI)

Data: 2026-11-15 · wybór użytkownika po #88: **`p1`** — „meta.settings, merge
fail-closed, runspec bez checkpointu, CI na GitHub Actions".

Werdykt oceny zewnętrznej bez zmian: **continue, nie rewrite**. Nie zmieniono
treści, rubryk ani oceny żadnego z 1786 zadań. Manifest zestawu pozostaje
`ts-85e7b059969f`.

## Co mówi ocena (P1)

> „Introduce one immutable effective RunSpec and versioned result schema:
> complete planned task IDs, model/config identity, exact submitted prompts
> and limits, evaluator/scoring version, and explicit pending/running/scored/
> error/skipped states. **Preserve source provenance; do not infer it from
> display strings or current registry state.**"

> „Resume can also combine differently named single-model runs with a warning
> (`cli.py:938-950`)." — #86 naprawił `resume`, ale **`merge` wciąż łączył
> dowolne pliki `quality`** i produkował tabelę porównawczą.

> „Preserve old results as historical artifacts, but do not mix them with
> corrected scoring releases as though they measured the same thing."

Po #86 (RunSpec + fail-closed `resume`) i #88 (podział `quality.py`/CLI)
zostały cztery luki. #89 zamyka je bez zmiany zachowań, które już były
poprawne.

---

## 1. `meta.settings` = pełny, efektywny obraz ustawień

**Było:** `runner._settings_dict()` i `autobench._meta()` zapisywały **6 z 16
pól** `Settings` (`temperature`, `seed`, `timeout_s`, `max_tokens_quality`,
`swe_budget_steps`, `swe_test_timeout_s`). Znikały m.in. `max_tokens_cap`,
`concurrency`, `shuffle_seed`, `answer_chars`, `reset_context_per_task`,
`continue_on_errors` i oba limity piaskownicy. Dwa pliki wyglądały na
identycznie skonfigurowane, choć mierzono je inną liczbą wątków, inną
kolejnością i innym sufitem tokenów — dokładnie ten błąd, który #86 naprawił
**wewnątrz** RunSpecu, ale zostawił w `meta`.

**Jest:** `config.settings_snapshot()` to jedyna, kanoniczna definicja. Wołają
ją `runspec.build_runspec()`, `runner._settings_dict()` i `autobench._meta()`
— `runspec.settings_snapshot is config.settings_snapshot` (**alias, nie
kopia**). Wszystkie skalarne pola `Settings` poza `models` (zawiera `api_key`),
klucze sortowane, `**ekstra` dokłada fakty znane dopiero w momencie wywołania
(`cs_compile`, efektywny `shuffle`, `max_tokens_cap`). `meta.settings_schema = 1`
oznacza, że plik ma pełny obraz, a nie 6 pól sprzed #89.

Efekt: `bench-*.json` i `latest.json` z autobencha opisują **te same**
efektywne ustawienia co zamrożony `RunSpec`, więc `spec_id` i `meta` nie
mogą sobie zaprzeczyć.

## 2. `merge` jest fail-closed

`merge` wolno łączyć **warstwy** (`speed` + `quality` + `swe`) — nadal wolno,
z zachowaniem reguły #34 „pierwszy zmierzony wynik wygrywa" i ostrzeżeń #39
o różnych warunkach. Nie wolno mu natomiast **porównywać dwóch pomiarów
jakości**, co do których nie udowodniono wspólnej tożsamości.

Nowa brama `merge_utils.sprawdz_tozsamosc_merge()` (aliasowana w `cli`) działa
na **migawkach zrobionych w momencie wczytania pliku**, zanim `_scal_wpisy()`
zmutuje pierwszy dokument dokładając brakującą warstwę. Bez tego plik
`speed` wyglądałby na drugi, niezweryfikowany pomiar `quality` i brama
odmawiałaby prawidłowego połączenia warstw — kontrprzykład #89 to pilnuje.

| sytuacja | domyślnie | jawna zgoda |
|---|---|---|
| ≥2 pliki `quality` bez RunSpecu (historyczne) | **rc=2, brak raportu** | `--allow-legacy` |
| zweryfikowany RunSpec + plik bez RunSpecu | **rc=2** | `--allow-legacy` |
| plik częściowo zidentyfikowany | **rc=2** | `--allow-legacy` |
| różne `planned_keys` / `spec_id` tego samego modelu / grader / `schema_version` / `CONTENT·RUBRIC·SET` / efektywne `settings` | **rc=2** | `--allow-mixed` |
| `speed`/`swe` bez RunSpecu + 1 zweryfikowany `quality` | **rc=0** | — |

Weryfikacja jest **per warstwa `quality`**: pliki zawierające tylko `speed`
lub `swe` są neutralne, bo #86 nie tworzy dla nich RunSpecu. Odmowa następuje
**przed zapisem** — nie powstaje ani `scalony.md`, ani `scalony.json`.
Komunikat wymienia pliki i podaje dokładny przełącznik. Wynik niesie
`meta.merge_identity` (`status`, `quality_files`, `run_spec_ids`, `wyjatki`,
użyte flagi), a `report.write_markdown()` wypisuje jawne
`⚠️ Tożsamość przebiegów: legacy|mixed|unverified`, żeby zgoda nie zniknęła
w raporcie.

Jeden test z partii #34 (`test_merge_command_builds_one_report`) dostał
`--allow-legacy`: jego dwa pliki to celowo artefakty sprzed #86, a test nadal
sprawdza, że z dwóch plików powstaje jeden raport z oboma modelami.

## 3. `runspec-*.json` bez `checkpoint_path`

**Było:** pełny RunSpec (dokładne prompty i limity, ~1,5 MB) zapisywano
wyłącznie jako sąsiada checkpointu. `run_quality()` bez `checkpoint_path`
zostawiało tylko `spec_id` + kompaktowy `run_spec_ref` — proweniencja
znikała, choć ocena wprost wymaga, by była **zapisana**, nie odtwarzana.

**Jest:** persistencja odłączona od checkpointu.

```
if checkpoint_path:  runspec_path = obok checkpointu        (#86, bez zmian)
elif runspec_dir:    runspec_path = katalog_wyników/runspec-<id12>.json
else:                runspec_path = None                    (zero I/O w testach)
```

`run_quality(..., runspec_dir=...)` i `scheduling.przygotuj_plan(...,
runspec_dir=...)` przyjmują katalog; `runner.run_all()` zawsze przekazuje
`runspec_dir=outdir`, więc **każdy przebieg CLI ma pełny plik RunSpecu nawet
gdy checkpoint jest wyłączony**. Priorytet checkpointu pozostaje, żeby
`resume` (#86) nadal znajdowało plik w tym samym miejscu. `run_spec_ref`
dostaje `runspec_path`, `load_runspec()` czyta oba warianty identycznie.
Domyślne wywołanie bez obu parametrów nadal nie pisze plików — testy #86
polegają na braku I/O.

## 4. CI: workflow wykonywalny, symulacja jobów, jawne ograniczenie

**GitHub Actions nie zostało uruchomione zdalnie.** W tym workspace nie ma
repozytorium remote, `gh`, ani połączonej aplikacji GitHub — nie ma czego
pushować ani czym wywołać workflowu. Zamiast udawać wykonanie:

* naprawiono rzeczywiste usterki `.github/workflows/ci.yml`:
  * nazwy jobów nie zawierają już zaszytych, nieaktualnych liczb testów
    (`359` → `384` → `399` → `407`);
  * `set -o pipefail` w `collect-only | tail -2` (bez tego rc pytestu był
    połykany) oraz w pełnej bramce (`| tee gates.log`);
  * `GATES_KEEP_LOGS=1` + `actions/upload-artifact@v4` na awarii;
  * jawny `pip install "setuptools>=68"` we wszystkich 3 jobach — na czystym
    runnerze Python 3.13 nie ma setuptools w głównym środowisku, a
    `--no-build-isolation` (test #89 i lokalna bramka) go wymaga;
* `test_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie` sprawdza strukturę
  YAML, brak przestarzałych liczb, `needs`, `npm ci`, `pipefail`, artefakt
  logów, suchą instalację **oraz prawdziwą** `pip install --target <tmp> .`
  z importem `localbench.tasks` (1786 zadań) z katalogu `/tmp`;
* komendy jobów wykonano lokalnie: `bash tools/gates.sh --quick` (job
  `quick`), `bash tools/gates.sh` (job `full`), `pip install -e .` +
  import z `/tmp` (job `packaging`).

Aby uruchomić CI zdalnie, wystarczy dodać remote i wypchnąć commit; `on:
push`, `pull_request` i `workflow_dispatch` są już skonfigurowane.

## Kontrprzykłady (8 testów `#89`)

1. Wszystkie pola `Settings` (bez `models`/sekretów) w `runner`,
   `autobench` i `RunSpec`; `settings_schema=1`, sortowanie, `cs_compile`,
   zgodność z `spec.settings` przy efektywnych `ekstra`.
2. `runspec_dir` bez checkpointu: plik istnieje, `spec_id` się zgadza,
   prompty zapisane, `run_spec_ref.runspec_path`, priorytet checkpointu,
   domyślnie zero I/O, `runner` przekazuje `outdir`.
3. Dwa historyczne pomiary `quality` → odmowa bez plików; `--allow-legacy`
   → `merge_identity.status = legacy` + ostrzeżenie w Markdownzie.
4. RunSpec + legacy → odmowa; zgoda działa.
5. **Sześć** wymiarów konfliktu (`spec_id`, plan, grader, ustawienia,
   schemat, skróty zestawu): każdy rc=2 z `--allow-mixed` w komunikacie,
   każdy rc=0 i `status = mixed` z udokumentowanym wyjątkiem po zgodzie.
6. Warstwa `speed` bez RunSpecu + zweryfikowany `quality` → rc=0,
   `status = verified`, ostrzeżenia #39 zachowane; migawka tożsamości nie
   mutuje się wraz z dokumentem.
7. Dwa pomiary `quality` tego samego modelu → odmowa; po `--allow-mixed`
   pierwszy wynik (61,5%) zostaje, reguła #34 nienaruszona.
8. CI: spójny YAML, wykonywalne joby, sucha i prawdziwa instalacja pakietu,
   import 1786 zadań z `/tmp`.

## Jawne ograniczenia (bez zmian)

* **P0 nadal otwarte:** piaskownica ≠ granica hosta (#71), kontaminacja
  testów (hardkod oczekiwanych DANYCH), 1489 zadań w kwarantannie
  podatnych na zaprzeczenie. #89 nie dotyka oceniania ani izolacji.
* **Zdalny GitHub Actions nie wykonany** — brak remote/`gh`/connectora;
  wykonano lokalną symulację jobów i naprawiono workflow.
* `runner._settings_dict()` i `autobench._meta()` dają pełny obraz ustawień,
  ale **starsze pliki `results/` go nie mają** — są historycznymi
  artefaktami i `merge` traktuje je teraz jako niezweryfikowane.
* Stare wyniki w `results/` pozostają nienaruszone; katalog zadań wciąż
  zamrożony do czasu domknięcia P0.

## Bramki

Dwie bramki, **szeregowo**, bez równoległych obciążeń CPU.

### Job `quick` — `GATES_KEEP_LOGS=1 bash tools/gates.sh --quick`

```
GATES_QUICK_EXIT=0                    stderr PUSTRY (0 B)
AST:             136 plików, 0 błędów
pytest:          382 passed, 25 deselected in 857.28s (0:14:17)
sandbox:         wszystkie testy izolacji przeszły
list --tasks:    EXIT=0, 1810 linii
manifest:        ts-85e7b059969f e5d076191582 e3484909bb32 1786 ZGODNY True
PODSUMOWANIE:    0 błędów — WSZYSTKIE BRAMKI PRZESZŁY (quick)
Logi: /tmp/tmp.vKMGCHoReW
```

### Job `full` — `GATES_KEEP_LOGS=1 bash tools/gates.sh`

```
GATES_EXIT=0                          stderr PUSTRY (0 B)
=== 0. AST ===                       136 plików, błędów: 0
=== 1. pytest ===                   407 passed in 986.50s (0:16:26)
                                    = 399 z #88 + 8 kontrprzykładów #89
=== 2. sandbox ===                   WYNIK: wszystkie testy izolacji przeszły
=== 3. list --tasks ===              EXIT=0, 1810 linii
=== 4. manifest ===                  ts-85e7b059969f e5d076191582 e3484909bb32
                                    1786 ZGODNY True  (BEZ ZMIAN)
=== 5. validate_tasks ===            1786/1786 OK, problemy 0, fałszywe punkty 0
=== 6. audit_answers ===             297 / 1489 / 11990, INFRASTRUKTURA=0
=== PODSUMOWANIE: 0 błędów ===      WSZYSTKIE BRAMKI PRZESZŁY (full)
Logi: /tmp/tmp.dQx8gdfpVj
```

Logi: stdout `/tmp/g89q.out` / `/tmp/g89f.out`, stderr `/tmp/g89q.err` /
`/tmp/g89f.err` (oba 0 B), status `/tmp/g89q.status` / `/tmp/g89f.status`.

Pozostałe kontrole (po bramce, lekkie):

```
pytest --collect-only -q                        -> 407
pytest --collect-only -q -m "not toolchain"     -> 382 (25 deselected)
pip install --dry-run --no-deps --no-build-isolation -e . -> Would install localbench-1.0.0
pip install --no-deps --no-build-isolation --target <tmp> . -> import z /tmp: 1786 zadań
bash -n tools/gates.sh                          -> OK
yaml.safe_load(.github/workflows/ci.yml)         -> quick / packaging / full
git status: 0 zmian w localbench/tasks/ i manifest/
```

### Smoke'i w trakcie prac

| przebieg | wynik |
|---|---|
| `-k "merge or test_88_ or test_86_"` po wpięciu bramy (przed migawkami) | `1 failed, 19 passed` — mutacja dokumentu przez `_scal_wpisy()` |
| ten sam subset po migawkach + `--allow-legacy` w teście #34 | `1 failed` (tylko 2 legacy pliki bez zgody), potem `EXIT=0` |
| `-k "test_89_"` (8 nowych testów) | `8 passed, 393 deselected in 22.99s` |
| `-k "merge or autobench or settings or test_86_ or test_87_ or test_88_ or test_89_ or report or runspec or checkpoint"` | `49 passed, 352 deselected in 245.52s` |

Dwa kontrprzykłady wyłapały błędy w nowym kodzie, nie w aplikacji:
`_scal_wpisy()` mutuje pierwszy dokument (brama musi czytać migawki z chwili
wczytania), a `_86_baza()` celowo prosi o `shuffle=False` przy
`Settings(shuffle=True)` — RunSpec musi zamrozić **argument wywołania**, nie
pole obiektu. Oba są teraz udokumentowane i pokryte testami.
