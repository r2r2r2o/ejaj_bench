# localbench — benchmark lokalnych modeli LLM na llama.cpp (CPU)

Zestaw do porównywania modeli uruchomionych lokalnie przez `llama-server`. Mierzy trzy rzeczy:

| Warstwa | Co mierzy | Jak |
|---|---|---|
| **speed** | prefill tok/s, decode tok/s, TTFT, CPU %, RAM | obiekt `timings` z `llama-server` (pomiar po stronie silnika, bez narzutu HTTP) |
| **quality** | **1786 zadań**: wiedza, rozumowanie, matematyka, logika, instrukcje, kod, debugowanie, dane (pandas + SQL), programowanie, C#/.NET + ASP.NET Core, polski, angielski, **AWS, TypeScript, Terraform, Docker, JSON, XML, CSV/YAML, REST/OpenAPI, bash/PowerShell/cmd, Linux, regex, Git, JavaScript, MSBuild, LLM/AI, fizyka, statystyka, prawdopodobieństwo, kryptografia, wektory, macierze, algorytmy, struktury danych, narzędzia (Docker/kubectl/ssh/tar/systemd), Logo** | automatyczne sprawdzanie; kod Python, SQL, JS, bash i **Logo** są **realnie uruchamiane**, C# oceniany statycznie lub przez `dotnet` |
| **swe** | mini-SWE: agent naprawia błąd w repozytorium | 3 repo, ukryte testy pytest, budżet 12 kroków |

Lokalny, samodzielny odpowiednik **SWE-bench** w małej skali, bez zadań pobranych
z internetu — odporny na kontaminację, bo zadania są pisane pod ten harness.

> **⚠️ Znane ograniczenie pomiaru.** Audyt (`tools/audit_answers.py`) wykazał, że
> **1489 z 1786 zadań** przyjmuje odpowiedź zaprzeczającą poprawnej — dopisanie
> „To nieprawda, jest dokładnie odwrotnie.” nie zmienia oceny w zadaniach tekstowych.
> Ewaluatory sprawdzają obecność fraz, nie sens. **Wyników procentowych nie należy
> używać do precyzyjnego rankingu modeli** — patrz sekcja „Znane ograniczenia”.

## Wymagania

- **Python 3.11+** (jak `requires-python` w `pyproject.toml`; CI używa 3.13)
- `llama-server` z llama.cpp (build 2025+, endpointy `/v1/chat/completions`, `/health`, `/props`)
  — dla dokładnego TTFT harness korzysta ze streamingu
- Do pełnej oceny wykonawczej: **Linux** z przestrzeniami nazw i `setpriv`
  obsługującymi Landlock/seccomp (patrz „Bezpieczeństwo i izolacja”)
- ~200 MB miejsca na wyniki (zależnie od długości odpowiedzi)

## Instalacja

```bash
git clone https://github.com/r2r2r2o/ejaj_bench.git
cd ejaj_bench
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt        # requests, PyYAML, pytest, pandas, regex, lxml, python-hcl2
# albo (CLI `localbench` z PATH):
pip install -e .
```

Na Windows jako uruchamiacz działa `Uruchom-Windows.bat` (sam znajduje Pythona,
pomijając zaślepkę Microsoft Store, i instaluje zależności).

## Szybki start

```bash
# 1. Uruchom swoje modele — każdy na innym porcie (patrz servers.example.sh)
llama-server -m models/qwen2.5-7b-instruct-q4_k_m.gguf -c 8192 -t 8 --port 8080

# 2. Sprawdź, czy harness widzi serwer i co raportuje
python -m localbench doctor

# 3. Pełny przebieg
./run_all.sh
# albo wybrane warstwy / modele:
python -m localbench run --only qwen2.5-7b-q4 --layers speed quality

# 2 zadania naraz (--jobs wygrywa z konfiguracją, tylko gdy podane jawnie)
python -m localbench run --models-file models.yaml --jobs 2
```

`--jobs N` nadpisuje domyślne szeregowanie (1 = jedno zadanie naraz). W trybie równoległym serwer **nie**
czyści kontekstu między zadaniami (kasowałoby kontekst zadania generowanego obok)
— raport pokazuje to jako `context_isolation_ok: false`.

Wynik: `results/raport-*.md` (dla ludzi) + `results/bench-*.json` (pełne odpowiedzi, do audytu).

Chcesz zobaczyć raport bez modeli? `./tools/demo_offline.sh` startuje trzy
mock-serwery i robi pełny przebieg (wynik to dane **mocka**, do sprawdzenia narzędzia).

## Bezpieczeństwo i izolacja (obowiązkowe przy każdym przebiegu)

Model **nie ma dostępu** do systemu użytkownika ani do internetu, a każde zadanie zaczyna się od zera:

| Mechanizm | Jak działa |
|---|---|
| **czysty kontekst** | przed każdym zadaniem: `POST /slots/{id}?action=erase` + `cache_prompt:false` + `n_keep:0`; wiadomości to zawsze tylko `system` + `user` |
| **piaskownica kodu** | Python i JS uruchamiane w świeżym tmpdir z `python -I` / `node`, czystym środowiskiem, limitem RAM (RLIMIT_AS 1 GB POSIX) i twardym timeoutem |
| **granica oceniania** | asercje i werdykt w procesie rodzica; proces kandydata zwraca tylko DANE (bezpieczny kodek, bez `pickle`), nie widzi testów ani klucza |
| **izolacja hosta** | `unshare -rn -m` + tmpfs + sonda z **plikiem-świadkiem**; `/home`, `/etc`, `/var`, `/opt`, `/root` puste; sieć odcięta; worker Landlock/seccomp |
| **fail-closed** | bez **zweryfikowanej** izolacji ocena wykonawcza **odmawia** we wszystkich ścieżkach (Python/RPC/bash/native/mini-SWE) — zadanie wypada z mianownika jako INFRASTRUKTURA, nie dostaje zera |
| **bash** | allowlista poleceń + blokada sieci/`sudo`/`rm -rf /`/ścieżek poza katalogiem zadania; skrypt, który się nie wykonał (EXIT 2/126/127), nie zbiera punktów |
| **git** | świeże repo w tmpdir, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_TERMINAL_PROMPT=0`, allowlista |
| **jawny tryb unsafe** | `LOCALBENCH_UNSAFE_EXEC=1` uruchamia kod modelu bez izolacji — wtedy każde `safe` to `false`; bramki i CI tego nie akceptują |

Sprawdź izolację na swojej maszynie:

```bash
python -m localbench sandbox          # tryb isolated/refused/unsafe + kontrole ataków
python -m localbench sandbox --json
LOCALBENCH_FORCE_NO_ISOLATION=1 python -m localbench sandbox   # wymuś odmowę (audyt)
```

## Jak działa ocena — zasady i pułapki

### Punktacja

- Każda dodatnia ocena, także poniżej 67%, daje punkty **proporcjonalnie**.
- Punkty zadania = ocena × **pierwiastek z wagi poziomu** (B=1, E=1.5, M=2, H=3, V=3.5, U=4).
- Wynik (`pct`) = suma punktów / suma czynników wagowych zadań ocenionych.
- `2/3` (`PASS_THRESHOLD`) służy **wyłącznie** do kolorów `+`/`±` w logu i statystyk zaliczeń — nie zmienia punktów.
- Błędy modelu i pominięcia toolchainowe **nie wchodzą do mianownika**; są
  liczone osobno (`model_errors`, `infra_skips`). Przebieg po części zadań
  pokazuje `coverage_pct` — 100% przy 4/1786 zrobionych zadań to nie wynik.

### Co oznacza wzorzec `stat.`

- **brak znacznika** — realne wykonanie (kompilacja, skrypt, SQL, Logo)
- `` `stat.` `` — cała domena oceniana analizą treści odpowiedzi (brak toolchaina)
- `` `stat. częściowo` `` — część zadań wykonana (np. PostgreSQL), część statyczna

`doctor` pokazuje to zbiorczo; raport Markdown oznacza dziedziny w tabeli wyników.

### Kontekst przebiegu i porównywalność

- Porównuj **wyłącznie** przebiegi z tą samą wersją zestawu pytań
  (pole `tasks_set_label` w raporcie; `manifest/tasks-manifest.json` jest
  weryfikowany w bramce). Inne etykiety = inne mianowniki.
- `python tools/tasks_version.py --runs stary.json nowy.json` — zawęża porównanie
  do wspólnych zadań; `--check plik.json` — sprawdza aktualność wobec rejestru.
- `resume` dociąga brakujące zadania do istniejącego wyniku **tą samą funkcją
  podsumowania** (`scoring.summarize`) — procenty identyczne jak przy jednym przebiegu.

## Jak czytać (i czego nie przeceniać)

- **Jakość**: sygnał, nie wyrok — wystarcza do odsiania modeli, które sypią się
  na testach. Do decyzji produkcyjnych dołóż własne zadania domenowe.
- **mini-SWE**: 3 mini-repo (~50–100 linii), ukryte testy pytest; łatwiejsze
  niż SWE-bench, ale ten sam format: agent + narzędzia + ukryte testy.
- **Speed**: liczby ważne tylko dla Twojej maszyny/kwantyzacji/flag. Porównuj
  modele z **identycznym** `-c`, `-t`, `-fa`.
- **Temperature 0 + seed** = powtarzalność, nie gwarancja bitów (szczególnie
  różne backendy CPU). Przy ważnych decyzjach powtórz jakość 2–3 razy.

## Znane ograniczenia (stan obecny — przeczytaj przed porównywaniem)

1. **Ewaluatory sprawdzają obecność fraz, nie sens.** Audyt z próbką
   "zaprzeczenie" wykazał, że **1489 z 1786** zadań przyjmuje odpowiedź
   zaprzeczającą poprawnej (czystych: 297, 11990 próbek). `tools/validate_tasks.py`
   pilnuje, że wzorcowa odpowiedź daje 1.0, a puste/odmowy 0 — ale **nie** pilnuje
   pełnej semantyki. Wyników **nie używaj do precyzyjnego rankingu modeli**;
   traktuj jako sygnał względny na tej samej maszynie i tej samej wersji zestawu.
2. **1635 z 1786 zadań to `kind=text`.** Realnie wykonywane są: ~125 zadań
   `code`/SQL/C/C++/Java/Kotlin (interpreter lub kompilacja + testy w procesie
   rodzica), 27 zadań **Logo** (własny interpreter) oraz wykonywalne skrypty
   bash/Linux i `git` (piaskownica). Reszta — analiza treści odpowiedzi.
3. **`number_is` bez kotwienia** szuka oczekiwanej liczby gdziekolwiek w
   odpowiedzi — liczba podana w błędnym rozumowaniu zbiera punkt.
4. **Rozkład poziomów**: B 109 / E 308 / M 205 / H 387 / V 396 / U 381 — każda z
   76 dziedzin ma ≥5 zadań na każdym z poziomów H, V, U, więc jeden trafiony
   przypadek przesuwa wynik dziedziny o ≤20 pkt proc.
5. Zadania i ewaluatory pisze ten sam autor — brak niezależnej adjudikacji.
6. Porównywalność między wersjami harnessu wymusza wersjonowany zestaw
   (`manifest/`); bez niego wyniki z różnych commitów nie są porównywalne.

**Jak to zmierzyć samemu:**
`python tools/audit_answers.py` · `python tools/validate_tasks.py` · `python tools/e2e/przebieg_negatywny.py 0`
(szczegóły: `tools/README.md`, `tools/e2e/README.md`, `docs/CI.md`).

## Kontrola jakości ocen

```bash
python tools/validate_tasks.py     # wzorce = 1.0, puste/odmowy = 0 (1786/1786, problemy: 0)
python tools/audit_answers.py      # kontrprzykłady (zaprzeczenie!, bełkot, podmieniona liczba)
python tools/e2e/przebieg_pozytywny.py   # cały rejestr na atrapie: 100%
for i in 0 1 2 3 4 5; do python tools/e2e/przebieg_negatywny.py $i; done
bash tools/gates.sh --quick        # AST + pytest (not toolchain) + sandbox + manifest
bash tools/gates.sh                # pełna bramka: + validate + audit (~25–30 min, SZEREGOWO)
```

`pytest tests -q` — pełne testy harnessu (nie wymagają modelu).

## Konfiguracja modeli

`models.yaml` — jedna pozycja = jeden `llama-server`:

```yaml
models:
  - name: qwen2.5-7b-q4
    base_url: http://127.0.0.1:8080        # adres Twojego llama-server
    source: "Qwen2.5-7B-Instruct, Q4_K_M"  # trafia do raportu
```

Tryb routera `llama-server --models-dir ...` działa: ustaw `model_id` na nazwę
z katalogu modeli. Jeden model na raz? Zmieniaj `base_url` i podawaj `--only`.

## Przydatne flagi

```bash
python -m localbench list --tasks            # zawartość zestawu zadań
python -m localbench doctor --json           # diagnostyka serwerów jako JSON
python -m localbench run --dry-run           # plan bez wysyłania zapytań
python -m localbench run --layers speed --speed-runs 10
python -m localbench run --layers quality --domain kod debug matematyka
python -m localbench run --layers quality -q           # tylko podsumowanie
python -m localbench run --layers quality -v           # wynik każdego zadania
python -m localbench run --layers quality --task kod-fizzbuzz instr-json
python -m localbench run --layers quality --domain csharp      # tylko C#/.NET
python -m localbench run --layers swe --repos ledgerlite --swe-steps 20 -v
python -m localbench report results/bench-*.json       # raport z gotowych danych
python -m localbench answers results/bench-*.json --only-wrong --max-answer 4000
```

Kolejność zadań jest **deterministycznie przemieszana** (`--no-shuffle` wyłącza,
`--shuffle-seed N` zmienia), żeby koszt zadań rozkładał się równo w czasie
i przy falach `--jobs N`. ETA liczy się z modelu kosztu (suma kosztu
pozostałych), nie ze średniej z przeszłości.

## Raport: co odpowiedział każdy model

| Plik | Zawartość |
|---|---|
| `raport-*.md` | podsumowanie: tabela modeli, dziedziny, poziomy B/E/M/H/V/U |
| `szczegoly-*.md` | pełny raport per test: odpowiedź modelu obok wzorcowej + werdykt |
| `szczegoly-*.csv` | to samo w CSV (średnik, UTF-8 BOM; dla Excela) |
| `latest-*` | kopie najnowszego przebiegu |

`python -m localbench answers wyniki.json [--only-wrong] [--errors-only] [--max-answer N]`
— ponownie z dowolnego `bench-*.json`.

## Porównanie przebiegów i scalanie (`resume` / `merge`)

```bash
# brakujące po awarii serwera — dociągnięte zadania + scalony wynik + raport
python -m localbench resume results/bench-*.json results/bench-*.json \
  --out results/bench-final.json --report results/raport-final.md

# kilka plików → jeden raport
python -m localbench merge results/bench-*.json --out results/scalony.md
```

`merge` odmawia łączenia przebiegów o różnych RunSpecach/planie bez jawnej
`--allow-legacy` / `--allow-mixed` (zapisywane w `meta.merge_identity`).

## Automatyczny przebieg po katalogu GGUF (Windows)

`autobench` znajduje GGUF-y rekurencyjnie, skleja shardy, dobiera flagi
(MoE vs gęste), startuje serwer, czeka na `/health`, benchmarkuje i zamyka:

```bat
autobench.bat                 :: pełny przebieg na domyślnym katalogu modeli
autobench.bat --dry-run       :: najpierw plan (modele + flagi)
python -m localbench autobench --models-dir "D:\models" --layers speed quality swe
```

Wyniki: `results/latest.md` + `results/latest.json` + `results/przebiegi/`;
zapisywane po każdym modelu (Ctrl+C nie traci wyników).

## LM Studio jako backend

1. LM Studio → **Developer** → **Start Server** (port 1234), wczytaj model.
2. `curl http://127.0.0.1:1234/v1/models` → skopiuj `id`.
3. `models.lmstudio.yaml`: `base_url: http://127.0.0.1:1234`, `model_id: <id>`.
4. `python -m localbench doctor --models-file models.lmstudio.yaml`.
5. `python -m localbench run --models-file models.lmstudio.yaml --layers quality speed`

Czego LM Studio nie ma: natywnych `timings`, `/props`, `/slots`, `/completion`.
Skutki: tok/s i TTFT są **szacowane z zegara** (oznaczone), izolacja kontekstu
to tylko nowa rozmowa + `cache_prompt=false` — **ocena jakości pozostaje
porównywalna**, jeśli wszystkie modele mierzone są tą samą ścieżką. Dla LM Studio
≥ 0.3.6 harness używa natywnego `/api/v0/chat/completions` (`stats`:
`tokens_per_second`, `time_to_first_token`) i `/api/v0/tokenize`.

## Windows i WSL2

- **Pełna ocena wykonawcza wymaga Linuksa** (netns + tmpfs). Na Windowsie
  `sandbox` raportuje odmowę — to celowe. Ocena statyczna działa.
- **„Python was not found”** = zaślepka Microsoft Store, nie Python.
  Kolejność prób: `py` → `python3` → `python` (odrzucane są odpowiedzi bez `sys`).
- **WSL2**: skopiuj repo na linuksowy filesystem (nie `/mnt/c`), użyj
  `tools/uruchom_wsl.py --distro Ubuntu --prepare -- run --layers quality`;
  decyduje wynik `python -m localbench sandbox` (`isolated`).
- Zadania C/C++: GCC/g++ (Linux) albo MinGW-w64 (Windows) — fallback clang,
  potem MSVC (vswhere); brak kompilatora = pominięcie INFRASTRUKTURA, nie 0 punktów.

Szczegóły toolchainów i WSL2: `docs/przewodnik.md`.

## Wersja zestawu pytań — czy przebiegi w ogóle można porównać

Każdy przebieg zapisuje w `meta` skrót zestawu pytań:

```json
"tasks_set_label": "…", "tasks_content_hash": "…", "tasks_rubric_hash": "…"
```

| skrót | zmienia się, gdy |
|---|---|
| `CONTENT` | zmienia się pytanie (prompt, tytuł, wzorzec, `test_code`) |
| `RUBRIC` | zmienia się sposób oceniania (próg/słowa-klucze/liczba grup) przy niezmienionym pytaniu |
| `SET` | cokolwiek powyżej albo liczba zadań |

`RUBRIC` liczony jest **empirycznie** (przez oceniacz przepuszczane są stałe
próbki: pusta odpowiedź, odmowa, bełkot, wzorzec i każdy synonim), więc zmianę
docenia kodu oceniającego wykrywa, choć oceniacz to funkcja, a nie dane.
Porównanie przebiegów z różnych wydań zestawu bez zawężenia do wspólnych zadań
daje wynik mylący — użyj `tools/tasks_version.py --runs stary.json nowy.json`.
Aktualność pliku wynikowego: `python tools/tasks_version.py --check results/bench-....json`.

## Struktura

```
localbench/
  client.py          # klient llama-server (chat, /completion, /props, próbkowanie)
  speed.py           # warstwa wydajności
  tasks/             # rejestr zadań (pakiet) — 1786 zadań / 76 dziedzin; katalog per kategoria (patrz docs/przewodnik.md §9)
  quality.py         # uruchamianie zadań, granica oceniania
  rpc_grader.py      # RPC DANYCH: asercje w rodzicu, dziecko zwraca dane
  scoring.py         # punktacja i podsumowania (resume używa tej samej funkcji)
  progress.py        # postęp przebiegu (ANSI, ETA)
  report.py          # raport Markdown + szczegóły per test
  mini_swe.py        # pętla agenta (list/read/write/append/run/finish) + ocena
  mini_repos.py      # 3 mini-repozytoria + ukryte testy
  sandbox.py         # izolacja hosta i limity procesu (fail-closed)
  cli.py             # doctor / list / run / report / answers / resume / merge / autobench
tests/               # testy samego harnessu (nie wymagają modelu)
tools/               # bramki i narzędzia (patrz tools/README.md)
manifest/            # tasks-manifest.json (CONTENT/RUBRIC/SET)
archive/             # pliki nieaktywne (archive/README.md)
```

## Dokumentacja

- **[docs/przewodnik.md](docs/przewodnik.md)** — jak porównywać modele, flagi llama-server, jak czytać wyniki, jak dodawać zadania i mini-repo; sekcja 9 — mapa katalogów i konwencje (co gdzie leży i jak nazywać nowe pliki).
- **[docs/CI.md](docs/CI.md)** — bramki, markery testów, GitHub Actions, świeży checkout.
- **[tools/README.md](tools/README.md)** — które skrypty są bramkami, które testowymi importami, które generatorami danych.
- **[tools/e2e/README.md](tools/e2e/README.md)** — przebiegi E2E na atrapie serwera.

## Testy harnessu

```bash
python -m pytest tests -q          # pełne (~14 min na CPU)
python -m pytest -m "not toolchain" -q   # szybka, platform-independent
```

Nie wymagają żadnego modelu — sprawdzają evaluatory, sandbox mini-SWE, rendering
raportu i granice oceniania.
