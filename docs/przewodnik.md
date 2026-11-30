# Przewodnik: jak porównać lokalne LLM-y na CPU (i nie oszukać się przy tym)

Ten plik opisuje **stan bieżący** projektu: jak dobrać i uruchomić modele, jak
prowadzić uczciwe porównanie, jak czytać wyniki i jak rozszerzać zestaw zadań.
O architekturze i logice oceniania — w sekcjach niżej. O bramkach i CI — w `docs/CI.md`.

## 1. Co w ogóle ma sens na CPU

| Warstwa | Co dostajesz |
|---|---|
| **speed** | prefill/decode tok/s, TTFT z serwerowych `timings` llama.cpp (nie z zegara HTTP) |
| **quality** | 1786 zadań z automatyczną oceną (76 dziedzin) |
| **swe** | 3 mini-repozytoria (~50–100 linii), agent + ukryte testy pytest |

Na CPU sens mają modele ≤ ~13B w kwantyzacji Q4/Q5 (zależy od RAM-u). Szybsze
porównania na jednej maszynie: ten sam `-c`, `-t`, `-fa`, ta sama kwantyzacja,
ten sam typ promptu.

### Dobór modelu pod limit RAM

Zmierz RSS llama-server przy ładowaniu — to jedyny uczciwy test. Orientacyjnie:
wagi Q4_K_M × ~1.15–1.25 (KV cache na `-c`) ≤ dostępny RAM po odjęciu systemu.
Dla słabej maszyny (2 vCPU / ~2 GB RAM): 1.5B Q4_K_M (~1.1 GB wag) z `-c 2048 -np 1`.
Modele 3–4B mieszczą się dopiero powyżej ~4 GB wolnej pamięci.

### llama-server — flagi, które mają znaczenie

```bash
llama-server -m models/x.gguf --host 127.0.0.1 --port 8080 \
  -c 2048 -t 2 -b 128 -ub 128 -np 1 --no-webui
```

- **`-np 1`** — jeden slot. Domyślnie llama-server tworzy kilka slotów, każdy z
  własnym KV cache; przy małym RAM-ie to kilkaset MB ekstra, przez co proces ginie
  po ~15–30 min. Objaw: kolejne zadania kończą się błędem połączenia.
- **`-c`** — kontekst. KV cache rośnie liniowo z `-c`; porównuj wyłącznie modele
  na tym samym `-c`.
- **`-t`** — liczba wątków. Porównuj wyłącznie przy tej samej wartości.
- **`--max-tokens-cap`** — twardy limit odpowiedzi w harnessie; bez niego jedna
  runaway generacja (niska jakość, setki sekund) zatruwa przebieg.

## 2. Checklista uczciwego porównywania

1. **Identyczna konfiguracja serwera** (`-c`, `-t`, `-fa`, `-b/-ub`) dla wszystkich modeli.
2. **Ta sama kwantyzacja** (Q4_K_M vs Q8 to inny model — porównujesz kwantyzacje, nie architektury).
3. `temperature: 0.0` i `seed: 42` (domyślnie w `settings.yaml`) — porównanie ma
   być powtarzalne; **zmierz jakość 2–3 razy** i sprawdź rozrzut.
4. **Nie porównuj przebiegów z różnych wersji zestawu zadań.** Każdy przebieg
   zapisuje `tasks_set_label` (np. `ts-24137baaf344`); różne etykiety = różny mianownik.
   Bramka porównuje manifest z `manifest/tasks-manifest.json`. Szczegóły i zawężanie
   do wspólnych zadań: sekcja „Wersja zestawu pytań” w README.
5. Sprawdź **pokrycie** (`coverage_pct` / `expected_tasks` w JSON) — przebieg przerwany
   po 4 zadaniach z 100 wygląda idealnie (100%), a nie znaczy nic. Pilnują tego
   testy rdzenia harnessu (dawne `tests/test_localbench.py`, dziś pliki `tests/test_NNNN_*`)
   — zakres `coverage_pct`.
6. **Błędy infrastruktury** (`model_errors`) nie wchodzą do mianownika; **pominięcia
   toolchainowe** (`infra_skips`) też nie — czytaj oba liczniki, nie tylko procent.
7. Warstwa jakości 1786 zadań na CPU to **godziny**. Dla szybkiego sygnału:
   `--domain` na reprezentatywne dziedziny + pełna warstwa na koniec.

## 3. Jak czytać wyniki

Pliki `latest*` to wygodne kopie „ostatniego przebiegu" — powstają w zwykłym
uruchomieniu, ale **nie w przebiegach z `tools/uruchom_wsl.py`** (launcher
ustawia `LOCALBENCH_NO_LATEST=1`). Tam obowiązują wyłącznie nazwy z sygnaturą
czasową; dzięki temu synchronizacja wyników na Windows nie nadpisuje pliku,
który jest akurat kopiowany. Zmienną można ustawić też ręcznie.

### Wydajność (speed)

- `decode tok/s`, `prefill tok/s`, `TTFT` — z natywnych `timings` llama.cpp,
  nie z zegara HTTP (zegar pokazuje kolejkę + prompt eval + generację łącznie).
- Przy `--layers quality` bez warstwy `speed` te trzy kolumny w PODSUMOWANIU
  dostają `≈` (w Markdown `*`): to **średnia po zadaniach** z pomiarów jakości,
  nie mediana z powtórzeń. W starszych plikach prefill odtwarza się jako
  `tokens_in / TTFT` — szacunek, nie pomiar silnika. Jeśli plik nie ma żadnych
  pomiarów czasu, kolumny uczciwie pozostają puste (`-`).
- `tok/s` w wierszu postępu to **generacja tego zadania**, nie średnia z przebiegu.
- `tok wy`: `264` = dokładna liczba z serwera (`usage`/`timings`), `~7` = szacunek,
  `—` = brak danych.

### Jakość (quality)

- **`pct`** — suma ocen ważona pierwiastkiem wagi poziomu (B=1, E=1.5, M=2, H=3,
  V=3.5, U=4) przez sumę wag ocenionych zadań. Punkty zadania = ocena × √waga.
- **Próg `2/3`** (`PASS_THRESHOLD`) rozróżnia kolory `+`/`±` tylko w logu i statystykach
  `+ / ± / -` — nie odejmuje punktów.
- `answered_tasks` w JSON-ie to liczba odpowiedzi ocenionych; mianownik `max`/`pct`
  liczy się **wyłącznie z zadań ocenionych**.
- `by_domain` mówi, gdzie model jest słaby; domeny w całości statyczne mają
  `static: true`, mieszane — `mixed: true` (oznaczenie `` `stat.` `` / `` `stat. częściowo` ``).
- `by_level` (B/E/M/H/V/U) — jedyna skala trudności; mówi, czy model radzi sobie
  z trudnymi, czy tylko wygrywa na łatwych. Poziom jest jawny w każdej definicji
  zadania (brak `level` = odmowa rejestracji). Dodatkowe pole z dawną skalą 1–5 w
  starych plikach wyników jest ignorowane; CSV i raport szczegółowy używają `level`.

### mini-SWE (swe)

Agent naprawia błąd w mini-repozytorium; ukryte testy pytest oceniają poprawkę.
Budżet kroków: `swe_budget_steps` (domyślnie 12) w `settings.yaml`.
Repozytoria i testy: `localbench/mini_repos.py`, pętla agenta: `localbench/mini_swe.py`.

## 4. Ocena odpowiedzi — co się dzieje pod spodem

- **Kod Python** jest realnie wykonywany w procesie-dziecko w świeżym tmpdir;
  asercje wykonuje **rodzic** (RPC DANYCH, `localbench/rpc_grader.py`). Dziecko
  zwraca wyłącznie dane — nigdy werdykt. Brak `pickle`; biała lista typów.
- **SQL** (`sqlite`) — realny `sqlite3`. **PostgreSQL** (`postgres`) — realny
  PostgreSQL przez PGlite (`tools/pg/run_sql.mjs`), wymaga `npm ci`.
- **C/C++/Java/Kotlin** — realna kompilacja (`gcc`/`g++`, `javac`/`java`, `kotlinc`);
  brak narzędzia = zadanie **pominięte jako INFRASTRUKTURA**, nigdy 0.
- **Bash/Linux** — skrypt w tmpdir; allowlista poleceń; status wyłącznie z
  zaufanego harnessu; `EXIT` 2/126/127 = „nie wykonał się”, nie „nie przeszedł testu”.
- **Git** — świeże repo w tmpdir, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_TERMINAL_PROMPT=0`.
- **JS** — realny `node` z czystym środowiskiem.
- **Logo** — własny interpreter (`localbench/logo.py`), ocena po geometrii rysunku.
- **Tekstowe (`kind=text`, 1635/1786 zadań)** — deterministyczne ewaluatory:
  `must_have` (grupy fraz), `number_is`, regex, lintery-statyczne. To **dopasowanie
  treści, nie semantyka**: zobacz „Znane ograniczenia" w README.
- **Izolacja hosta** — ocena wykonawcza wymaga trybu `isolated` (np. `unshare -rn -m`
  + tmpfs + sonda z plikiem-świadkiem). Bez niej **ocena wykonawcza odmawia**
  (fail-closed): zadania wypadają z mianownika jako INFRASTRUKTURA. Sprawdź:
  `python -m localbench sandbox`. Na Windows działa tylko ocena statyczna —
  zadania wykonawcze są pominięte, nie zerowane.

## 5. Dodawanie własnych zadań i repozytoriów

### Zadanie jakościowe

1. Wybierz katalog kategorii i moduł w `localbench/tasks/<kategoria>/`
   (mapa katalogów — sekcja 9) i dodaj `Task(...)` —
   klucz, dziedzina, poziom, prompt, `expect`/`solution`, ewaluator.
   Istniejący moduł (np. `localbench/tasks/math/math_ext.py`) po prostu edytujesz; nowy moduł
   wymaga dopisania go do jawnej listy importów w `localbench/tasks/__init__.py`
   (`_load()` — bez autodiscovery).
2. Każde zadanie musi przejść `python tools/validate_tasks.py` (wzorce = 1.0,
   puste odpowiedzi/odmowy = 0).
3. Uruchom `python tools/audit_answers.py` i przejrzyj `bad` — wzorce mają nie
   łapać promptu ani zaprzeczenia.
4. Zregeneruj manifest zestawu: `python tools/tasks_version.py` (CONTENT/RUBRIC/SET),
   zacommituj `manifest/tasks-manifest.json`.
5. Pełna bramka: `bash tools/gates.sh`.

Reguła oceniania, która kosztowała najwięcej poprawek: **grupa `must_have` buduje
się ze słów rozwiązania, nie z nazw pojęć z pytania** — inaczej model przepisujący
treść zadania dostaje punkty. Test: `tools/audit_answers.py` + `validate_tasks.py`
łapią większość, ale nie wszystko.

### mini-SWE

Dodaj wpis w `localbench/mini_repos.py`: katalog z plikami startowymi, ukrytymi
testami pytest i `description`. Ocena: po naprawie agenta testy muszą przechodzić
(podział na kopię ocenianą).

## 6. LM Studio jako backend

- LM Studio wystawia API OpenAI-compatible — harness z nim działa, ale **bez
  natywnych `timings`**: tok/s i TTFT są szacowane z zegara (oznaczane jako
  `szacunek z zegara`). Pomiar dokładny jest przez llama.cpp.
- Dla LM Studio ≥ 0.3.6 można mierzyć przez natywne `/api/v0/chat/completions`
  (`stats.tokens_per_second`, `stats.time_to_first_token`) i `/api/v0/tokenize` —
  harness wykrywa to raz na klienta, nie per zadanie.
- Izolacja kontekstu: harness wysyła nowe rozmowy i próbuje resetu, jeśli
  rozpoznano odpowiednie API. Brak potwierdzenia erase nie dowodzi czystego KV;
  serwerowa deklaracja też nie jest niezależnym audytem. `cache_prompt=false`
  jest wysyłane w ścieżce `/v1/chat/completions`, ale nie w natywnym
  `/api/v0/chat/completions`; także wysłanie parametru nie dowodzi jego obsługi.
  Identyczna ścieżka modeli sama nie gwarantuje porównywalności.

## 7. Windows i WSL2

- **Pełna ocena wykonawcza wymaga Linuksa** (netns + montowanie tmpfs; sonda
  `unshare -rn -m`). Na Windowsie `sandbox` zgłasza tryb `refused`/odmowę — to
  bezpieczeństwo, nie błąd.
- **Natywny Windows**: ocena statyczna działa; kod modelu nie jest wykonywany.
  Zadania C/C++ kompilują się tylko do poziomu statycznego/pomijane.
- **WSL2**: skopiuj repo na linuksowy filesystem (nie `/mnt/c`), użyj
  `tools/uruchom_wsl.py` jako launchera (kopiuje bieżącą zawartość śledzonych
  plików, dopełnia ją o moduły runtime v3 i jego jawne zależności, tworzy venv).
  Dane sesji i wyniki nie trafiają do migawki źródłowej. Wymagany WSL2 z kernelem wspierającym
  użytkownika-przestrzenie nazw i `setpriv` z Landlock/seccomp — decyduje
  wynik `python -m localbench sandbox`.
- LM Studio na Windows + WSL2: `127.0.0.1` w WSL to sam Linux; użyj adresu bramy
  (`ip route show default`) albo wystaw LM Studio na `0.0.0.0` świadomie.

## 8. Typowe pułapki

- **OOM serwera po kilkunastu minutach** — za dużo slotów/kontekstu; `-np 1`,
  mniejsze `-c`, `--max-tokens-cap`.
- **`tok/s` zaniżone przy `--jobs N`** — to przepustowość przez serwer, nie
  generacja; raport to oznacza.
- **Porównanie z różnych wydań zestawu** — różne `tasks_set_label` = różne mianowniki.
- **Wynik 100% po 4 odpowiedziach** — zawsze sprawdź `expected_tasks` / `coverage_pct`.
- **`BLAD: brak kompilatora/toolchainu`** — to INFRASTRUKTURA (pominięcie), nie
  porażka modelu; doinstalowuj toolchainy (`tools/przygotuj_narzedzia.py`), nie
  podnoś ręki na wynik.

## 9. Mapa katalogów i konwencje

Stan na 2026-11; liczby przybliżone — rosną razem z zestawem zadań.
Ścieżki wszędzie względne od katalogu głównego repozytorium.

### Katalogi najwyższego poziomu

| ścieżka | co zawiera |
|---|---|
| `localbench/` | kod harnessu (pakiet instalowalny): `cli.py` (doctor / list / run / report / answers / resume / merge), `quality.py` (granica oceniania i wykonywania), `rpc_grader.py` (asercje w rodzicu, dziecko zwraca dane), `report.py`, `scoring.py`, `speed.py`, `client.py`, `mini_swe.py`, `mini_repos.py`, `sandbox.py` (fail-closed), `tasks_version.py` (CONTENT/RUBRIC/SET) — ~15 k linii w modułach najwyższego poziomu |
| `localbench/tasks/` | rejestr zadań — **pakiet** (~85 k linii, ~1,86 tys. plików: P3 „jedno zadanie = jeden plik", 13 katalogów per kategoria + `_internal/`) + `__init__.py` (jawna lista importów w `_load()`; bez autodiscovery) |
| `tests/` | testy samego harnessu — nie wymagają modelu (~56 k linii, ~2,3 tys. plików `test_*.py`: P5 „jeden test = jeden plik" + `review_integration/` + `fixtures/`); markery `toolchain`/`slow` są jawne w plikach (patrz `docs/CI.md`) |
| `tools/` | bramki i narzędzia: **jedyna** bramka to `gates.sh`; `tools/` **nie jest pakietem dystrybuowanym** (`tools/__init__.py` istnieje wyłącznie dla importów z testów) — mapa w `tools/README.md` |
| `docs/` | `CI.md` (bramki i CI), `przewodnik.md` (ten plik) |
| `manifest/` | `tasks-manifest.json` — CONTENT/RUBRIC/SET zestawu; **nie edytować ręcznie**; regenerowane przez bramkę / `tools/tasks_version.py` |
| `localbench/infra.py` | klasyfikacja błędów oceniania: brak narzędzia (`INFRASTRUKTURA`) vs błąd ewaluatora — używana przez `tools/validate_tasks.py` i `tools/audit_answers.py` |
| `localbench/sandbox_stamp.py` | jawny `sandbox_status` + stabilny `status_id` (jądro/izolacja/tryb) stemplowany w `meta`, checkpointach i obu raportach; `scal_statusy()` dla `merge`/`resume` (#10) |
| `results/` | lokalne przebiegi i raporty — celowo poza gitem (`.gitignore`) |
| `README.md`, `Uruchom-Windows.bat`, `autobench.bat`, `run_all.sh`, `servers.example.sh`, `settings.yaml`, `models*.yaml` | wejścia i launchery kontraktowane z README oraz testami — uwaga: **`models.demo.yaml` jest wymagany przez testy i nie może trafić do `.gitignore`** (patrz komentarz w `.gitignore`) |
| `.github/workflows/ci.yml` | CI: job `quick` (AST + `pytest -m "not toolchain"`), `packaging` (import bez PYTHONPATH), `full` (szeregowa bramka) |

### `localbench/tasks/` — katalog per kategoria

| katalog | modułów | co zawiera |
|---|---|---|
| `core/` | 6 | rdzeń: wiedza ogólna, podstawy, inżynieria, przypadki brzegowe, adversarial, filozofia |
| `logic/` | 4 | logika, dedukcja, zagadki, rozumowanie trudne |
| `math/` | 8 | matematyka, statystyka, prawdopodobieństwo, fizyka, macierze/wektory, trudna matematyka, pułapki wnioskowania |
| `ds/` | 2 | algorytmy i struktury danych |
| `data/` | 2 | dane (CSV/JSON/XML) i formaty |
| `code/` | 6 | kod: Python/YAML, regex, kryptografia, wiedza o programowaniu, debug, zadanie na kod |
| `shell/` | 4 | shell i narzędzia konsolowe: bash, linux, narzędzia, git |
| `web/` | 2 | JavaScript i TypeScript |
| `cloud/` | 3 | chmura i infrastruktura: AWS, GCP/Azure, gRPC, OLAP/hurtownia, ML/NuGet, IaC/Terraform/REST |
| `dotnet/` | 4 | .NET: C#, WPF/WinForms/WCF/WebForms/VB.NET, MSBuild, architektura/BI (wzorce, ORM/EF, docker/Kubernetes, Android) |
| `native/` | 3 | kod wykonywany natywnie: C/C++, Java/Kotlin, SQL (PGlite) |
| `lang/` | 3 | języki: polski, angielski, logo |
| `llm/` | 1 | LLM: fine-tune vs RAG, embeddingi, KV-cache, MoE |
| `_internal/` | 62 | moduły wewnętrzne: evaluatory, shardy oceniania, guardy, workery wykonawcze. Nie są modułami zadań; importowane wyłącznie przez rejestr (`__init__.py`) i testy. Dawne przedrostki `_` zniesione — sygnalizuje je katalog |

Każdy katalog ma własny `__init__.py` (tylko docstring — bez logiki).

Reguły:

- Zadanie identyfikuje **klucz** `<dziedzina>-<slug>` (np. `ml-precision-recall`).
  `get_task()` zwraca jedno zadanie na klucz; klucze muszą być unikalne.
- Nowe zadanie: dopisz je w **module w odpowiednim katalogu kategorii**
  (albo w nowym module wewnątrz niego) i — jeśli to nowy moduł — **jawnie
  zaimportuj** go w `localbench/tasks/__init__.py::_load()` (importowanie po
  katalogach: prosto z `.<kategoria>`) — nie ma tu autodiscovery. Potem
  uruchom bramkę (`bash tools/gates.sh`).
- Po zmianie treści zadań/oceniaczy `compute_manifest()` musi dać tę samą
  etykietę co `manifest/tasks-manifest.json` (aktualnie `ts-24137baaf344`);
  różna etykieta = różny mianownik dla porównywania przebiegów.
- Migracja plików/zadań między modułami (bez zmiany treści) jest manifest-bezpieczna:
  `compute_manifest()` hashuje treść zadań i zachowanie oceniaczy, nie ścieżki
  ani kolejność rejestracji. (Dotyczy też rozbicia dawnych fal `hvu*` per domena —
  zadania dopisywane są wówczas jako osobna lista `_WAVES` na końcu modułu kategorii
  i rejestrowane po jego własnych zadaniach.)

### `tests/` — jeden test na plik (P5)

| wzorzec | co testuje |
|---|---|
| `test_NNNN_<nazwa>.py` | po jednym pliku na funkcję/metodę testową; prefiks `test_` funkcji jest w nazwie pliku pomijany (brak podwójnego `test_`); `NNNN` (0001…2296) = stała pozycja w kolejności kolekcji pytest, nadana przez `tools/split_tests.py`; `review_integration/` dostał numery 0001–0005; testy z modułu pomijanego przy kolekcji (`pytest.importorskip` na poziomie modułu — `psycopg`) otrzymały numery 2285–2296 z AST |
| `fixtures/` | dane wejściowe testów (JSON-y); `fixtures/replay63-index.json` — 63 znaleziska audytowe (hash payloadu + nodeidy `test`/`runtime_test`); asercja `is_file()` w `test_0540_executable_replay_records_have_key_label_and_exact_payload_in_fixtures.py` pilnuje, że nodeidy wskazują istniejące pliki |

Konwencje:

- Jeden test = jeden plik; parametryzacja zostaje wewnątrz pliku. Współdzielone
  helpery, stałe, fixtures i `pytestmark` modułu źródłowego są KOPIOWANE
  verbatim (AST) do każdego pliku, który ich używa — brak importów między
  plikami testów. Porządek kolekcji po podziale = porządek przed podziałem.
- Liczba plików: 2296 (`test_NNNN_*.py`); liczba zebranych testów bez zmian
  (4882 — parametryzacja i skippnięte moduły niezmienione). Dawne `test_<obszar>_*.py` /
  `test_audit_*.py` / `test_shardNN_*.py` nie istnieją — `NNNN` zastępuje
  dawny obszar; nazwa testu (często z F-idem) zostaje w nazwie pliku.
- Wygenerowane przez `tools/split_tests.py` z AST + kolejności kolekcji
  (`pytest --collect-only`); plik zaczyna się docstringiem „wyodrębnione
  z <dawny plik>”. Ponowny podział od oryginałów nie jest idempotentny —
  traktować narzędzie jako jednorazowe dla tego stanu.
- Markery `toolchain` i `slow` (rejestracja i listy jawne w `tests/conftest.py`):
  `pytest -m "not toolchain"` = szybka, platform-independent bramka.
  Testy z dawnego `test_narzedzia.py` niosą `pytestmark = pytest.mark.toolchain`
  w swoich plikach.
- `tests/conftest.py` zostaje wspólny; `tests/replay_fixtures.py` zostaje
  współdzielony (top-level import); `review_integration/conftest.py` — jw.
- Fixtures odwołują się względem katalogu `tests/` (`Path(__file__).parent/...`).
- `replay63-index.json`: po każdej zmianie nazw plików testów zaktualizuj oba
  pola (`test`, `runtime_test`) — pilnuje tego asercja `is_file()` (patrz tabela).

### Znane duże pliki (stan, nie zalecenie)

`localbench/cli.py` (~65 kB), `localbench/rpc_grader.py`,
`localbench/report.py`, `localbench/tasks/_modules.py` (~74 kB — jawna lista
1786 modułów), `localbench/tasks/_internal/ext.py` (~60 kB).
P3: zadania per-plik (`NNNN_<klucz>_<POZIOM>.py`); dawne duże moduły
kategorii (`dotnet_arch_bi.py`, `lang_en.py`, …) nie istnieją — patrz
`localbench/tasks/_modules.py`. P5: testy per-plik (`tests/test_NNNN_*.py`);
dawny `tests/test_localbench.py` (~12 k linii) i inne moduły testowe nie istnieją —
patrz sekcja „`tests/` — jeden test na plik”.
To świadomie udokumentowany dług; porządkowanie odbywa się etapami, z
zachowaniem zachowania (bramka zielona po każdym etapie).

### Szybka mapa punktów wejścia

| co | gdzie |
|---|---|
| przegląd i szybki start | `README.md` |
| bramki i CI | `docs/CI.md` |
| mapa `tools/` | `tools/README.md` |
| błędy infra vs błędy kodu | `localbench/infra.py` (`is_infra_error`) |
| manifest zestawu zadań | `manifest/tasks-manifest.json` (+ `localbench/tasks_version.py`) |
| wersjonowanie zestawu / porównywanie przebiegów | `tools/tasks_version.py --help` |
| wspólny mianownik / izolacja różnych maszyn | `README.md` → „Status piaskownicy"; `meta.sandbox_status`, `localbench/sandbox_stamp.py`, `python -m localbench sandbox --json` |
