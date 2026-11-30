# localbench — benchmark lokalnych modeli LLM na llama.cpp (CPU)

Zestaw do porównywania modeli uruchomionych lokalnie przez `llama-server`. Mierzy trzy rzeczy:

| Warstwa | Co mierzy | Jak |
|---|---|---|
| **speed** | prefill tok/s, decode tok/s, TTFT, CPU %, RAM | obiekt `timings` z `llama-server` (pomiar po stronie silnika, bez narzutu HTTP) |
| **quality** | **1786 zadań**: wiedza, rozumowanie, matematyka, logika, instrukcje, kod, debugowanie, dane (pandas + SQL), programowanie, C#/.NET + ASP.NET Core, polski, angielski, **AWS, TypeScript, Terraform, Docker, JSON, XML, CSV/YAML, REST/OpenAPI, bash/PowerShell/cmd, Linux, regex, Git, JavaScript, MSBuild, LLM/AI, fizyka, statystyka, prawdopodobieństwo, kryptografia, wektory, macierze, algorytmy, struktury danych, narzędzia (Docker/kubectl/ssh/tar/systemd), Logo** | automatyczne sprawdzanie; kod Python, SQL, JS, bash i **Logo** są **realnie uruchamiane**, C# oceniany statycznie lub przez `dotnet` |
| **swe** | mini-SWE: agent naprawia błąd w repozytorium | 3 repo, ukryte testy pytest, budżet 12 kroków |

> **Tylko `--layers quality`?** Tabela PODSUMOWANIE i tabela zbiorcza raportu
> nie zostawiają wtedy pustych kolumn `decode t/s`, `prefill t/s`, `TTFT`:
> uzupełnia je średnia z pomiarów zapisanych per zadanie, oznaczona `≈`
> (w Markdown `*`). To **nie** są mediany z powtórzeń warstwy `speed` —
> porównywalne 1:1 tylko w obrębie tej samej metody. W starszych plikach
> wyników prefill jest odtwarzany jako `tokens_in / TTFT` (szacunek, nie pomiar
> silnika). Pełne pomiary: `--layers quality speed`.

Lokalny, samodzielny odpowiednik **SWE-bench** w małej skali, bez zadań pobranych
z internetu — odporny na kontaminację, bo zadania są pisane pod ten harness.

> **⚠️ Znane ograniczenie pomiaru.** Historyczny audyt (`tools/audit_answers.py`)
> zgłosił problemy dla **1489 z 1786 zadań** na różnych próbkach, a nie tylko na
> zaprzeczeniach. Automatyczne mutacje nie są niezależnie zweryfikowanymi negacjami.
> Wiele ewaluatorów sprawdza obecność fraz, a nie sens. **Wyników procentowych
> nie należy używać do precyzyjnego rankingu modeli** — patrz „Znane ograniczenia”.

## Wymagania

- **Python 3.13 lub nowszy** (minimum w `pyproject.toml`; CI testuje 3.13, nie gwarantuje zgodności przyszłych wersji)
- `llama-server` z llama.cpp (build 2025+, endpointy `/v1/chat/completions`, `/health`, `/props`)
  — dla dokładnego TTFT harness korzysta ze streamingu
- Do pełnej oceny wykonawczej: **Linux** z przestrzeniami nazw i `setpriv`
  obsługującymi Landlock/seccomp (patrz „Bezpieczeństwo i izolacja”)
- ~200 MB miejsca na wyniki (zależnie od długości odpowiedzi)

## Wymagania systemowe (poza `pip install`)

Poniższe narzędzia **nie są** w `requirements.txt`. Ich brak nie daje modelu zera:
zadanie jest pomijane jako `INFRASTRUKTURA` (fail-closed), a `validate_tasks.py`
i `audit_answers.py` liczą je odpowiednio w `INFRA_POMINIECIA: N` i
`AUDIT_METRICS: ... infra=N` — zamiast kończyć cały skrypt tracebackiem.

| Narzędzie | Do czego | Instalacja (Linux) |
|---|---|---|
| `bash`, `git` | skrypty powłoki i zadania `git-*`, health-check workera | w systemie |
| `ripgrep` (`rg`), `jq` | `cli-grep-ripgrep`, `cli-jq`, filtry JSON w workerze | `sudo apt install ripgrep jq` |
| `unshare`, `setpriv`, `mount` | `unshare -rn -m` + tmpfs, weryfikowana izolacja hosta | `util-linux` |
| `node` + PGlite | 8 wykonywalnych zadań `postgres` | `sudo apt install nodejs` + `(cd tools/pg && npm ci)` |
| `gcc`/`g++`, `javac`, `kotlinc`, `dotnet` | zadania C/C++/Java/Kotlin/C# | `tools/pobierz_toolchainy.sh`, `tools/sprawdz_toolchainy.sh` |
| MinGW-w64 / MSVC (Windows) | kompilacja C/C++ na Windows | `tools/pobierz_toolchainy.bat` |

**Szybka bramka jest od tego niezależna.** Testy wymagające toolchainu mają jawny
`pytestmark = pytest.mark.toolchain` w swoim pliku (nie są dokładane w `conftest.py`
po prefiksach nazw) i `bash tools/gates.sh --quick` odselekcjonowuje je przez
`pytest -m "not toolchain"`. Pełna bramka odpala wszystko — w CI job `full`
robi `npm ci` w `tools/pg` oraz `apt-get install ripgrep jq`. Testy quick
nadal wymagają zależności Pythona z projektu, w tym `python-hcl2`.
`tools/sprawdz_toolchainy.sh` nie jest tylko odczytem: może zmienić prawa
`kotlinc` i uruchomić `npm install`, a kod 0 nie oznacza braku zgłoszonych
błędów. Instrukcja i ograniczenia: `docs/CI.md` → „Przygotowanie środowiska”.

## Instalacja

```bash
git clone https://github.com/r2r2r2o/ejaj_bench.git
cd ejaj_bench
python3.13 -m venv .venv && source .venv/bin/activate   # Windows: py -3.13 -m venv .venv
pip install -r requirements.txt        # requests, PyYAML, pytest, pandas, regex, lxml, python-hcl2
# albo (CLI `localbench` z PATH):
pip install -e .
```

Na Windows jako uruchamiacz działa `Uruchom-Windows.bat` (sam znajduje Pythona,
pomijając zaślepkę Microsoft Store, i instaluje zależności). Istniejące venv
utworzone dla 3.11 lub 3.12 trzeba zastąpić nowym środowiskiem 3.13+ i ponownie
zainstalować zależności. `pip install -r requirements.txt` instaluje tylko
zależności; wymagania wersji projektu egzekwuje instalacja `pip install -e .`
oraz uruchomienie/import `localbench`. W checkoutcie stary generowany katalog
`localbench.egg-info` może zawierać nieaktualne metadane; przed poleganiem na
`importlib.metadata` sprawdź, skąd pochodzą, i odśwież instalację w nowym venv
(np. `python -m pip install -e .`). Nie zmienia to już istniejącego interpretera.
Plik `.python-version` wybiera domyślnie 3.13 w narzędziach, które go obsługują;
można użyć nowszego interpretera.
`run_all.sh` i `tools/demo_offline.sh` używają aktywnego `python3`, a jeśli jest
zbyt stary, próbują `python3.13`. `tools/gates.sh` analogicznie zaczyna od
`python`. We wszystkich trzech interpreter można wskazać jawnie zmienną `PYTHON`.
Zmiana wersji interpretera może wpłynąć na zadania wykonujące kod i porównywalność
wyników między przebiegami; wymaganie 3.13+ nie dowodzi identyczności zachowania
wszystkich przyszłych wersji.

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

`--jobs N` nadpisuje domyślne szeregowanie (1 = jedno zadanie naraz). W trybie
równoległym harness pomija globalny reset serwera, który mógłby usunąć kontekst
zadania generowanego obok; raport pokazuje `context_isolation_ok: false`. Nie
dowodzi to, co serwer robi z własnym cache ani że rozmowy są odizolowane.

Wynik: `results/raport-*.md` (dla ludzi) + `results/bench-*.json` (pełne odpowiedzi, do audytu).

Chcesz zobaczyć raport bez modeli? `./tools/demo_offline.sh` startuje trzy
mock-serwery i robi pełny przebieg (wynik to dane **mocka**, do sprawdzenia narzędzia).

## Bezpieczeństwo i izolacja (obowiązkowe przy każdym przebiegu)

Harness stosuje poniższe mechanizmy, ale nie kontroluje całego środowiska
serwera modelu. Brak historii w wiadomościach nie jest gwarancją pustego KV ani
tego, jakie zasoby są dostępne po stronie serwera. Izolacja wykonywanego kodu
ma osobne zasady, a tryb `unsafe` jawnie ją pomija.

| Mechanizm | Jak działa |
|---|---|
| **kontekst zadania** | Harness wysyła nową rozmowę bez historii i zależnie od ustawień oraz API próbuje resetu; `reset_context_per_task=false` pomija reset przed B, a `--jobs > 1` pomija globalny reset. Wysłanie `cache_prompt=false` zależy od endpointu: w natywnym `/api/v0/chat/completions` brak tego pola. Ani żądanie, ani deklaracja erase nie dowodzą niezależnie stanu KV serwera. |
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
- **Jedyna skala trudności to `level` 1–6** (B/E/M/H/V/U). Każde z 1786 zadań
  deklaruje poziom wprost w swojej definicji, a `register()` odrzuca zadanie,
  któremu go brak (fail-closed). Wagi, `by_level`, kolumna CSV `level` i nagłówek
  `(poziom: …)` w raporcie szczegółowym czytają wyłącznie to pole. Skróty manifestu
  zawsze hashowały `level`, więc konsolidacja nie zmieniła `set_label`. Stare pliki
  wyników mogą jeszcze zawierać dodatkowe pole z dawną skalą autorską 1–5: jest
  ignorowane przy odczycie i nie jest zapisywane w nowych wynikach.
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
  modele z **identycznym** `-c`, `-t`, `-fa`. Dla całkowitego `seed` kolejne
  powtórzenia używają `seed + i`; przy `seed: null` pomijają seed w żądaniu,
  a wybór ziarna zależy od serwera (nie jest gwarancją niezależności).
  `--speed-runs` i argument `runs` API wymagają dodatniej liczby całkowitej;
  poprzednio zero mogło dawać pusty pomiar ze statusem `ok`. Przy `run_all`
  runner próbuje najpierw ogólnej rozgrzewki, a `run_speed` robi własną przed
  serią; bezpośrednie `run_speed` nie ma rozgrzewki runnera. Wcześniejsze
  wywołania czy stan załadowania/cache serwera nie są przez to potwierdzone.
  Linia postępu `run_all` pokazuje brak prefill/decode/TTFT jako `—`, a jawne
  zero jako zero; tabela zbiorcza stosuje własną regułę dodatnich metryk i może
  zamiast zera pokazać brak lub przybliżenie z quality. Nie oznacza to, że
  każda zerowa wartość jest poprawnym pomiarem. CPU/RAM są
  próbkowane lokalnie po nazwie procesu zawierającej `llama`, nie z serwera
  zdalnego; brak rozpoznanego procesu oznacza brak pomiaru, nie zerowe użycie.
  Nazwa procesu nie potwierdza jego tożsamości. Mediana CPU z parzystej liczby
  próbek jest teraz średnią dwóch środkowych wartości (wcześniej wybierano
  górną), więc porównanie ze starszymi metrykami może wymagać ostrożności.
  RSS to maksimum pojedynczego rozpoznanego procesu w próbkach, a nie suma RAM
  całego serwera. `decode p90`
  to górny percentyl przepustowości: przy większej wartości lepsza szybkość,
  więc nie jest miarą najwolniejszego przypadku; przy małej liczbie powtórzeń
  jest interpolacją kilku obserwacji. Nowe wyniki zapisują deklarowane źródło
  tok/s z każdej mierzonej próby, a raport oznacza je dla każdego promptu;
  różne lub nieznane źródła nie są utożsamiane z pomiarem silnika. W starszym
  formacie `throughput_source` pochodził z rozgrzewki i nie potwierdza źródła
  mierzonych prób. Ta ogólna etykieta nie określa osobno źródeł prefill/decode
  ani nie gwarantuje obecności obu metryk. Nowsze wyniki dodają osobne
  deklaracje `throughput_metric_sources` do mierzonych prób i per prompt.
  Agregat opisuje całą serię, nie wskazuje próby tworzącej medianę; różne lub
  częściowo nieznane/brakujące źródła oznacza `mieszane`, całkowicie brakujące
  lub nieznane `null`. Stare pliki i obcy klienci bez deklaracji pozostają
  nieznani — źródła nie są odgadywane z ogólnej etykiety. W kliencie LM Studio
  `/api/v0` prefill to iloraz `usage.prompt_tokens` i
  `stats.time_to_first_token`, decode pochodzi z `stats.tokens_per_second`;
  puste `stats` nie dają tok/s, mimo ogólnej etykiety `/api/v0`. Deklaracje
  nie weryfikują poprawności danych ani prawdziwego źródła na serwerze. Nowe
  pola zmieniają schemat JSON i szczegółowy raport, nie wzory ani ranking.
- **Błędy strumienia:** klient rozpoznaje niektóre przerwane odpowiedzi, ale
  nie traktuje obecnie ogólnego zdarzenia SSE `{"error": ...}` jako błędu.
  W fikcyjnym HTTP 200 takie zdarzenie z `[DONE]` może zostawić pustą lub
  częściową odpowiedź ocenioną jak odpowiedź modelu. Nie jest to twierdzenie
  o zachowaniu konkretnego serwera; sprawdź logi serwera i nietypowe puste lub
  ucięte odpowiedzi przed interpretacją wyników. Nowe rekordy jakości B mogą
  zawierać `channel_b_sse_error_event`: `true` oznacza zaobserwowany obiekt
  JSON w pojedynczej linii SSE `data:` z nie-null polem `error`, `false` brak
  takiego obiektu w parsowanym strumieniu, `null`/brak — brak tej diagnostyki.
  To sygnał do weryfikacji,
  nie dowód przyczyny ani pełności strumienia; nie zapisuje treści błędu,
  nie obejmuje innych formatów, kanału A ani samooceny. Raport zbiorczy i
  szczegółowy Markdown ostrzegają o zapisanych rekordach z `true`; filtr
  `answers --only-wrong` może ukryć szczegóły poprawnie ocenionych rekordów
  z sygnałem, a CSV nie zawiera osobnej kolumny dla tego sygnału.
  `answers --errors-only` ostrzega o liczbie zapisanych rekordów z sygnałem,
  ale nie dodaje ich wyłącznie z tego powodu do listy błędów infrastruktury.
  Liczy rekordy, nie unikalne zadania. Przy `resume` sygnał nie zmienia wyboru
  rekordu: konflikt z sygnałem jest ostrzegany, ale rekord z sygnałem może
  pozostać lub zostać odrzucony, a ponowiona odpowiedź bez flagi nie musi
  zastąpić wcześniejszej. Sprawdź oryginały, wynik i logi. Liczba konfliktów
  oznacza próby scalenia, nie unikalne zadania. Ostrzeżenia zmieniają stdout;
  ich brak nie dowodzi braku błędu. Score i mianownik pozostają bez zmian.
  Klasyfikacja naprawy wymaga decyzji, bo zmieniałaby mianownik i wynik
  dla dotkniętych przebiegów.
- Opcje `run --swe-steps` i `run --max-tokens-cap` również wymagają dodatnich
  liczb całkowitych. Wcześniej zero było pomijane, a wartości ujemne mogły
  prowadzić do błędnych budżetów lub żądań; walidacja dotyczy CLI, nie
  wszystkich bezpośrednich wywołań API.
- **Temperature 0 + stały seed** mogą pomóc odtwarzalności, ale nie gwarantują
  identycznych odpowiedzi ani wyników; zależy to także od serwera, modelu,
  sprzętu i pozostałych warunków. Powtórki pomagają badać zmienność, lecz same
  nie dowodzą niezależności ani poprawności ocen.

## Znane ograniczenia (stan obecny — przeczytaj przed porównywaniem)

1. **Wiele ewaluatorów sprawdza frazy, nie sens.** Historyczny audyt zgłosił
   **1489 z 1786** zadań z co najmniej jedną uwagą (297 bez uwag, 11990 próbek
   różnych typów). To nie liczba potwierdzonych błędnych negacji: dopisanie
   zdania „to nieprawda” ani automatyczna podmiana słów nie gwarantują logicznego
   zaprzeczenia. `tools/validate_tasks.py` sprawdza m.in. wzorce i odmowy, ale
   **nie** potwierdza pełnej semantyki. Przykładowo evaluator `seq` dla macierzy
   może nagrodzić poprawną sekwencję z danych mimo błędnej końcowej odpowiedzi
   lub odrzucić poprawną końcową macierz po wcześniejszej błędnej próbie.
   Wyników **nie używaj do precyzyjnego rankingu modeli**; traktuj jako sygnał
   przy porównywalnych warunkach.
2. **1635 z 1786 zadań to `kind=text`.** Realnie wykonywane są: ~125 zadań
   `code`/SQL/C/C++/Java/Kotlin (interpreter lub kompilacja + testy w procesie
   rodzica), część zadań **Logo** (własny interpreter) oraz wykonywalne skrypty
   bash/Linux i `git` (piaskownica). Nie wszystkie zadania z domeny Logo są
   interpretowane: część ocenia jedynie treść. Pozostałe stosują analizę treści.
3. **`number_is` pozostaje heurystyką.** Bez działającej etykiety domyślnie
   sprawdza ostatnią linię z liczbą oraz ewentualny krótki pierwszy wiersz;
   `use_last=True` rozszerza zakres do całej odpowiedzi, mimo nazwy opcji.
   Z etykietą wykorzystuje liczby po ostatniej etykiecie z liczbą, do końca
   jej linii; gdy etykiety z liczbą brak, wraca do powyższej reguły. Obecność
   oczekiwanej liczby w wybranym fragmencie nie dowodzi poprawnej konkluzji,
   a rozpoznawanie negacji nie jest pełną analizą znaczenia.
4. **Rozkład poziomów**: B 109 / E 308 / M 205 / H 387 / V 396 / U 381 — każda z
   76 dziedzin ma ≥5 zadań na każdym z poziomów H, V, U, więc jeden trafiony
   przypadek przesuwa wynik dziedziny o ≤20 pkt proc.
5. Zadania i ewaluatory pisze ten sam autor — brak niezależnej adjudikacji.
6. Porównywalność między wersjami harnessu wymusza wersjonowany zestaw
   (`manifest/`); bez niego wyniki z różnych commitów nie są porównywalne.
7. Niektóre evaluatory liczbowe mogą błędnie ocenić zapis wykładniczy. W
   czterech wybranych zadaniach syntetyczne `1e3` lub `3e3` otrzymały fałszywy punkt
   jako odpowiednio 1 lub 3, mimo że oznaczają 1000 lub 3000. To konkretne
   przykłady, nie twierdzenie o wszystkich evaluatorach ani częstości w danych.
   Przy konwencji przecinka dziesiętnego `numbers` może odczytać `-0,125` jako −125,
   podczas gdy inny helper rozpoznaje −0,125. Może to wpłynąć na ocenę tam,
   gdzie używany jest `numbers`; nie potwierdzono takiego błędu w konkretnym
   bieżącym zadaniu ani jego częstości w odpowiedziach modeli.

**Jak to zmierzyć samemu:**
`python tools/audit_answers.py` · `python tools/validate_tasks.py` · `python tools/e2e/przebieg_negatywny.py 0`
(szczegóły: `tools/README.md`, `tools/e2e/README.md`, `docs/CI.md`).

## Kontrola jakości ocen

```bash
python tools/validate_tasks.py     # wzorce = 1.0, puste/odmowy = 0; INFRA_POMINIECIA = brak narzędzia, nie regresja
python tools/audit_answers.py      # kontrprzykłady + AUDIT_METRICS (zaprzeczenie_pct, keyword_dump_mean)
python tools/e2e/przebieg_pozytywny.py   # cały rejestr na atrapie: 100%
for i in 0 1 2 3 4 5; do python tools/e2e/przebieg_negatywny.py $i; done
bash tools/gates.sh --quick        # AST + pytest (not toolchain) + sandbox + manifest — bez toolchainów
bash tools/gates.sh                # pełna bramka: + validate + TWARDA bramka audytu (~25–30 min, SZEREGOWO)
```

> **Uwaga (P0): pełna bramka zawiera twardy próg audytu.** `gates.sh` wymaga
> `zaprzeczenie_pct < 5`, `keyword_dump_mean < 0.34` **oraz** `rc=0`.
> Wcześniejszy audyt sygnalizował liczne problemy, ale automatyczna próbka
> „zaprzeczenie” nie jest zawsze niezależnie potwierdzoną negacją. Interpretuj
> więc obie metryki ostrożnie i analizuj zgłoszenia indywidualnie. Ostatnie
> wybiórcze testy nie są dowodem wyniku pełnej bramki ani aktualnego CI.

`pytest tests -q` — pełne testy harnessu (nie wymagają modelu). Testy z jawnym
markerem `toolchain` można pominąć: `pytest -m "not toolchain" -q`.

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

`report` i `answers` wymagają listy `models`; opcjonalne `meta`, jeśli występuje,
ma być obiektem JSON. Nieobiektowe `meta` jest odrzucane z błędem zamiast
tracebacku; brak `meta` i pusta lista `models` są dozwolone. To nie jest pełna
walidacja wszystkich pól wyniku. W raporcie niepoprawny typ `meta.layers`
jest oznaczany jako nieznany, zamiast zgadywania lub błędu `join`.

Kolejność w planie jest **deterministycznie przemieszana** (`--no-shuffle` wyłącza,
`--shuffle-seed N` zmienia), żeby koszt zadań rozkładał się równo w czasie
i przy falach `--jobs N`. Przy `--jobs > 1` plan nie gwarantuje faktycznej
kolejności nadania ani ukończenia żądań; przerwanie może pozostawić zadania
niewysłane. Rekordy wyniku końcowego są porządkowane według planu, co samo
w sobie nie odtwarza kolejności transportu. ETA liczy się z modelu kosztu
(suma kosztu pozostałych), nie ze średniej z przeszłości.

## Raport: co odpowiedział każdy model

**Argumenty narzędzi audytowych:** nie traktuj poleceń jako kanału poufnego.
Ścieżki i nazwy modeli mogą być widoczne w historii powłoki lub liście procesów;
część narzędzi przy niepoprawnych argumentach wypisuje je na stderr. Ten błąd
parsera nie musi mieć formatu JSON, nawet gdy normalny wynik narzędzia to JSON.
Pozostałe narzędzia również nie gwarantują poufności argumentów ani innych
logów. Nie podawaj sekretów jako argumentów i ostrożnie obchodź się z logami.

| Plik | Zawartość |
|---|---|
| `raport-*.md` | podsumowanie: tabela modeli, dziedziny, poziomy B/E/M/H/V/U |
| `szczegoly-*.md` | pełny raport per test: odpowiedź modelu obok wzorcowej + werdykt |
| `szczegoly-*.csv` | to samo w CSV (średnik, UTF-8 BOM; przeznaczony również do arkuszy) |
| `latest-*` | kopie najnowszego przebiegu — **tylko poza WSL**; przebiegi z `tools/uruchom_wsl.py` ich nie tworzą |

`python -m localbench answers wyniki.json [--only-wrong] [--errors-only] [--max-answer N]`
— ponownie z dowolnego `bench-*.json`.

`report`, zapisujące wyjścia `answers` oraz `merge` odmawiają znanych kolizji
ścieżek wejściowych z wyjściowymi lub wyjść między sobą, także przy typowych
symlinkach i hardlinkach. Powtarzanie wejść `merge` nie jest samo w sobie
kolizją wyjścia. Przy braku możliwości sprawdzenia tożsamości również
odmawiają (kod 2). Kontrola jest jednorazowa: nie chroni przed wyścigami lub
podmianą ścieżek i nie zapewnia wykrycia aliasów na wszystkich systemach
plików. Inne istniejące pliki docelowe nadal mogą zostać nadpisane; używaj
kopii i osobnych plików. `resume` sprawdza dodatkowo kolizje opcjonalnego
raportu, ale nie blokuje `--out` na wejście; szczegóły niżej. Nie dotyczy
pozostałych komend ani bezpośrednich rendererów.

Pełne `answers` odmawia przed zapisem, gdy truthy klucz rekordu quality nie
nadaje się do haszowania (np. niepusta lista lub obiekt) albo gdy odpowiedź
rekordu z truthy kluczem jest truthy i nie jest tekstem. Odmawia również
liczb całkowitych, których nie da się przekonwertować do float w polach `score`,
`self_grade_pct` i `self_grade_cumulative_pct`; nie podmienia ich na zero. Dotyczy
to też rekordów ukrytych przez `--only-wrong`; komunikat podaje plik i pozycję
bez treści. Brakujące i falsy klucze nadal są pomijane, a falsy odpowiedź jest
traktowana jak pusta. To nie pełna walidacja schematu i nie dotyczy
`--errors-only` ani bezpośrednich wywołań renderera.

`answers --errors-only` może wyświetlić polecenie do dokończenia. Dla kluczy
z niedozwolonymi znakami lub nieobsługiwanym typem **o wartości truthy** odmawia
wygenerowania całego polecenia (kod 2): dopuszczone są litery i cyfry Unicode
oraz `._-`, przy czym pierwszy znak musi być alfanumeryczny lub `_`. Brakujący
lub falsy klucz (także `null`, `false`, `0`, puste kontenery) jest pomijany,
lecz liczba takich rekordów z błędem jest ostrzegana; lista nie dowodzi
kompletności. Sprawdzaj plik i polecenie
przed skopiowaniem; ograniczenie nie weryfikuje tożsamości zadań ani nie
zapewnia bezpieczeństwa innych treści, powłok i terminali.

**Uwaga przy zapisywaniu wyjścia audytu:** Powłoka otwiera przekierowanie wyjścia przed uruchomieniem programu. Przekierowanie stdout na plik wejściowy lub jego hardlink/symlink może obciąć dane, mimo że sam audyt tylko je czyta. Wyjście kieruj do osobnego, niealiasującego pliku i przed uruchomieniem sprawdź ścieżki. Jednorazowa kontrola nie chroni przed ich współbieżną podmianą.

**Jakość danych raportu:** raport szczegółowy przy brakującym lub pustym polu
`score` może pokazać zero i werdykt „błędna”, a przy uszkodzonych wartościach
wynik nie musi być wiarygodny. Kolumna `score` CSV sama nie odróżnia pominięcia
od rzeczywistego zera; sprawdzaj też `verdict` i oryginalne rekordy. Te raporty
nie są walidatorem poprawności danych wejściowych. Raport szczegółowy MD
ostrzega o liczbie zapisanych rekordów quality bez truthy `error`, w których
wykryto wybrane podejrzane wartości `score` albo jego brak, także poza filtrem
`--only-wrong`; uwaga nie obejmuje
mini-SWE, nie trafia do CSV i niczego nie naprawia. Tekst z przecinkiem jest tu
sygnalizowany mimo tolerancji formattera. Brak ostrzeżenia nie potwierdza
poprawności ani kompletności. Opcjonalna diagnostyka
`python tools/audyt_score_wynikow.py wyniki.json` (narzędzie w repozytorium,
nie w dystrybuowanym wheel) zlicza podejrzane wartości bez modyfikacji pliku
(exit 0: brak wykrytych sygnałów, 1: ostrzeżenia,
2: dane niepełne bez ostrzeżeń albo nieczytelne). Jeśli niepełność występuje
razem z ostrzeżeniami, exit wynosi 1, a flaga `niepelne_dane` pozostaje `true`.
Liczniki nie obejmują wszystkich przyczyn błędów i brak ostrzeżeń nie
potwierdza poprawności ani kompletności danych. Osobna opt-in diagnostyka
`python tools/audyt_poziom_wynikow.py wyniki.json` zlicza typy i zakresy pola
`level`, również przypadki, w których `weight_factor` zgłasza wyjątek. Exit 0/1/2
ma tę samą interpretację. Nie weryfikuje poziomu względem planu ani pozostałej
poprawności rekordu i nie modyfikuje score, wyników ani rankingu.

Osobno `python tools/audyt_podsumowania_jakosci.py wyniki.json` porównuje
zadeklarowane `quality.score`, `max` i `pct` ze szczegółami według bieżących
wag i zaokrągleń; `coverage_pct` sprawdza tylko pod względem typu i zakresu.
Dopuszcza do porównania aktywne rekordy z liczbowym score 0–1 i całkowitym
poziomem 1–6; historyczne zapisy tekstowe i inne niewspierane dane zgłasza jako
niepełność, nie jako zero. Pusta lista lub same błędy też są niepełne. Exit 0:
`ograniczony`, 1: sygnały, 2: niepełność bez sygnałów lub nieczytelny plik;
sygnały mają pierwszeństwo, a flaga niepełności pozostaje jawna. CLI odrzuca
niestandardowe stałe JSON, niefinitywne liczby w całym dokumencie, duplikaty
kluczy i pliki ponad 20 MiB. Wynik zlicza, nie ujawnia treści rekordów, lecz
liczebności mogą same być wrażliwe. Narzędzie nie sprawdza planu, unikalności
kluczy, pochodzenia, znaczenia odpowiedzi, poprawności ocen, rankingu ani
rzeczywistego pokrycia i nie zmienia wyników. Status 0 nie jest ich dowodem.

`python tools/audyt_licznikow_pokrycia.py wyniki.json` porównuje wyłącznie
trzy deklaracje `answered_tasks`, `expected_tasks` i `coverage_pct`. Zlicza
różnice względem zaokrąglenia obecnego wzoru oraz różnice klasyfikacji ≥90%
między zadeklarowanym procentem a dokładnym ułamkiem zadeklarowanych liczników;
przypadek `1808/2009 → 90,00%` pokazuje, że mogą się różnić. Mianownik 0
jest niepełnością, brakujące pola nie są zerem. Status 0 `ograniczony`, 1
`sygnaly`, 2 niepełność lub błąd wejścia; sygnały mają pierwszeństwo nad
niepełnością (flaga zostaje). Ograniczenia: 128 modeli, liczniki do 10 mln,
plik do 20 MiB; parser odrzuca powtórzone klucze i niefinitywne liczby.
Nie sprawdza żadnego rekordu, planu, unikalności, poprawności score, pochodzenia
ani faktycznego zwycięzcy: poprawna arytmetyka deklaracji nie dowodzi, że są
prawdziwe. Wyjście nie zawiera nazw/ścieżek/odpowiedzi, ale liczebności mogą
być wrażliwe. Nie zmienia wejścia, scoringu ani rankingu.

`python tools/audyt_grup_jakosci.py wyniki.json` osobno porównuje grupy
`by_domain` i `by_level`: obecność grup i pola `score`, `max`, `pct`, `count`
ze szczegółami aktywnych rekordów według obecnego scorera. `by_domain` oznacza
domeny zapisane w wynikach, nie grupy kompetencyjne. Wymagane są niepuste
nazwy domen, całkowity poziom 1–6, liczbowy score 0–1 i boolowski `error`
(lub brak tego pola); niewspierany rekord powoduje niepełność i brak
porównania częściowej listy modelu. Dla `error=true` pozostałe pola rekordu
nie są sprawdzane. Pusta lista lub same błędy są niepełne;
możliwy nadmiar grup jest wtedy sygnałem. Exit 0 = `ograniczony`, 1 = sygnały,
2 = niepełność bez sygnałów albo nieczytelny plik; sygnały mają pierwszeństwo.
CLI odrzuca duplikaty kluczy JSON, niepoprawne liczby i pliki ponad 20 MiB;
limity to 128 modeli i 50 000 rekordów/model oraz 50 000 grup/mapę. Wyjście
nie podaje nazw ani treści, ale liczebności mogą być wrażliwe. Audyt nie
sprawdza planu, unikalności kluczy, pochodzenia, poprawności ocen, innych pól
czy rankingu i nie modyfikuje danych. Zgodność z tym samym scorerem nie jest
niezależnym dowodem poprawności wzoru ani wyników. Porównanie zakresów i
fikcyjnych przykładów czterech audytów: [diagnostyki jakości v3](docs/diagnostyki-jakosci-v3.md).

**Bezpieczeństwo CSV:** teksty z wyników, w tym odpowiedzi modeli, są danymi
niezaufanymi. Eksport poprzedza apostrofem część podejrzanych komórek, ale jest
to tylko ograniczenie ryzyka, nie gwarancja dla wszystkich arkuszy. Import,
zapis i ponowne otwarcie mogą zmienić interpretację lub usunąć zabezpieczenie;
apostrof jest też częścią danych dla niektórych narzędzi. Otwieraj niezaufane
CSV ostrożnie i sprawdź ustawienia docelowego programu.

**Bezpieczeństwo Markdown:** raporty mogą zawierać surowe odpowiedzi modeli
oraz inne niezaufane teksty, w tym znaczniki HTML i linki. Sam format Markdown
nie gwarantuje ich neutralizacji: używaj przeglądarki raportów z odpowiednim
sanityzowaniem wynikowego HTML i ostrożnie traktuj linki. Sposób renderowania i
jego zabezpieczenia zależą od używanego programu.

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
Jeśli `models` występuje w wejściowym JSON, musi być listą; nie-null `config`
modelu musi być obiektem. Obecne `meta` musi być obiektem, a jego nie-null
`run_spec_ids` i `run_specs` — odpowiednio listami napisów i obiektów. Wcześniej
niektóre wartości nieprawidłowych typów mogły być cicho pominięte,
interpretowane jako sekwencje znaków lub przerwać program. To nie pełna
walidacja wartości, potwierdzenie tożsamości ani autentyczności deklaracji.

**Jakość rekordów w `resume`:** rekord z `error: true` może zostać zastąpiony
łatką z tym samym kluczem bez błędu. `error`, jeżeli zapisano, musi być booleanem;
każdy rekord bez błędu musi mieć skończoną liczbę `score` w zakresie 0–1
(zero jest poprawną oceną, tekst i bool nie). Niepoprawne wejście jest odrzucane
przed zapisem. To nie dowód realnej odpowiedzi ani poprawnej oceny.
`quality.v3` zostaje tylko wtedy, gdy wszystkie źródła danego modelu mają tę
samą deklarację; środowisko renderera nie uzupełnia braków.

Opcjonalny podgląd **samych kolizji** dla plików z jednym modelem o identycznej
nazwie: `python tools/audyt_kolizji_resume.py BAZA.json LATKA.json [LATKA2.json ...]`.
Zlicza zmiany rekordów wg zasady `error` oraz brak/niepoprawny ścisły score
(tylko skończone liczby 0–1, bez bool i tekstu). Exit 0 oznacza tylko, że
wejście mieści się w wąskim obsługiwanym zakresie; 2 to niepełne/nieobsługiwane
lub nieczytelne dane. Nie jest pełną symulacją `resume`, nie sprawdza RunSpec,
planu, tożsamości, pochodzenia, metadanych ani czy `resume` rzeczywiście
zakończy się sukcesem; nie zmienia plików. Nie obsługuje checkpointów top-level,
wielu modeli, zduplikowanych kluczy w jednym pliku ani nie-boolean `error`.
Limit 2–9 plików, łącznie 20 MiB i 50 000 rekordów; CLI odrzuca duplikaty pól
JSON i liczby niefinitywne. Nie wypisuje nazw, kluczy ani treści rekordów, ale
liczniki, ścieżki i argumenty mogą być wrażliwe, a błędy parsera argumentów mogą
je ujawnić. To nie kontrola dostępu ani gwarancja redakcji.

`resume` wymaga obiektu `meta`, jeśli występuje, oraz niepustej listy
modeli z obiektami `quality` i listami `quality.tasks`. Odmawia duplikatów
kluczy obiektów JSON i wybranych błędów dekodera; wszystkie komendy
`report`, `answers`, `resume` i `merge` odrzucają niepołączone surogaty
Unicode także w nieużywanych polach. To nie jest pełna walidacja plików,
ochrona przed wyczerpaniem zasobów ani redakcja logów. W ostrzeżeniu o
statusach piaskownicy identyfikatory są cytowane przez `repr`; nie jest to
pełna ochrona terminala ani redakcja danych i ścieżek. Przy odmowie wcześniej
istniejący plik wyjściowy może pozostać na dysku, więc nie traktuj go jako
nowego wyniku bez sprawdzenia kodu zakończenia i pochodzenia.

**Zapis wyniku:** plik wynikowy JSON nie jest zapisywany atomowo: jest otwierany
bezpośrednio do zapisu, więc błąd lub przerwanie może pozostawić niepełną treść.
W `resume` nie kieruj `--out` na bazę ani łatkę (także przez dowiązanie do tego
samego pliku); zachowaj osobne kopie oryginałów. JSON i Markdown nie tworzą jednej transakcji:
`resume` najpierw przygotowuje tekst opcjonalnego raportu w pamięci i odmawia przed
zapisem, jeśli jego renderowanie się nie powiedzie. Następnie zapisuje JSON,
a potem Markdown, więc błąd samego zapisu raportu nadal może wystąpić po zapisaniu
JSON; błędy zapisu i przerwanie mogą pozostawić niepełny plik. `resume` odmawia przed zapisem znanych kolizji `--report`
z `--out`, bazą lub łatką, także przy typowych dowiązaniach symbolicznym i
twardym; brak możliwości sprawdzenia oznacza odmowę (kod 2). Kontrola jest
jednorazowa i nie chroni przed wyścigami, podmianą ani wszystkimi aliasami;
raport nadal może nadpisać inny istniejący plik. Samo `--out` nadal może
wskazywać bazę lub łatkę, dlatego wszystkie wejścia i wyjścia traktuj jako
oddzielne, niealiasujące pliki. Sprawdź kod zakończenia, zawartość i pochodzenie
obu wyjść; osobne ścieżki nie gwarantują trwałości ani poprawności. To inne mechanizmy niż omówione niżej pliki tymczasowe
checkpointu i RunSpec.

Pomocniczo `python tools/audyt_sciezek_resume.py --baza BAZA.json --latka LATKA.json
--wynik WYNIK.json --raport RAPORT.md` sprawdza wybrane aliasy w danym momencie;
`--latka` można powtórzyć (do 8), `--raport` jest opcjonalny. Odczytuje tylko
metadane ścieżek, nie uruchamia `resume` ani nie zmienia plików. Exit 1 oznacza
wykrytą kolizję, 0 brak wykrytej w ograniczonym zakresie, 2 niedostępność lub
nieobsługiwany przypadek (m.in. brak rodzica wyjścia, plik specjalny). CLI
zachowuje oryginalną pisownię argumentów; użycie biblioteki z już utworzonym
`Path` może wcześniej usunąć końcowe `/.` czy `/`. Narzędzie nie
zabezpiecza przed zmianą po sprawdzeniu (TOCTOU), nie gwarantuje wykrycia na
każdym systemie plików ani praw zapisu, atomowości, trwałości lub jakości danych.
Ścieżki w argumentach/powłoce i liczniki mogą być wrażliwe; nie jest to kontrola
bezpieczeństwa ani zastępstwo dla kopii oryginałów.

**Wersjonowane pokrycie `resume` — `declared-plan-v1`:** dla każdego
modelu scalony wynik przyjmuje `expected_tasks = planned_tasks = liczba
planned_keys`. `coverage_pct` to 100 razy liczba unikatowych scalonych
rekordów bez truthy `error`, podzielona przez długość planu i zaokrąglona
do dwóch miejsc. `quality.coverage_policy` zawiera wersję, podstawę i jawne
`authenticated: false`. `not_sent_tasks` ma wartość `null`: brak rekordu
nie dowodzi, że zadania nie wysłano. Zachowane pola `aborted_tasks` i
`aborted_keys` mogą odnosić się do wcześniejszego wejścia, nawet gdy łatka
uzupełniła rekordy; raport dla tej polityki opisuje je jako historyczne,
a nie jako dowód bieżących niewysłanych zadań. Pola te nie stanowią pełnej
historii wznowień i mogą być nieobecne. Reguły wyboru rekordów i score zadań
nie zmieniły się, ale inne pokrycie może zmienić kwalifikację i ranking.
Przykład: dwa rekordy bez błędu w planie sześciu zadań to 33,33%, zamiast
poprzedniego 100%. W raporcie preferowani są kandydaci z pokryciem ≥90%; gdy
nie ma żadnego, wybierany jest także kandydat o niższym pokryciu.

Przed zapisem `resume` wymaga dla każdego modelu niepustej tekstowej nazwy,
deklarowanego ID RunSpec i niepustego uporządkowanego planu unikatowych
tekstowych kluczy; sama biała przestrzeń w nazwie, ID lub kluczu nie wystarcza.
Nazwy modeli muszą być unikatowe w źródle; każdy rekord
musi mieć klucz planu i nie może się powtarzać w jednym źródle. Powtórzenia
tego samego zadania w różnych źródłach są dozwolone. Łatka może dotyczyć
podzbioru modeli, ale nie obcego modelu; ID i uporządkowany plan muszą zgadzać
się z bazą. Jawny checkpoint `total` i nie-null `planned_tasks` muszą
odpowiadać długości planu. Gdy są podane, sprawdzane są też wybrane
referencje RunSpec i agregat `meta.run_spec_ids`; sprzeczność lub błędny typ
powoduje odmowę. W referencjach tego samego ID porównywane są także podane
`schema_version`, `tasks_set_label` i `grader_version` między modelami,
metadanymi, bazą i wszystkimi łatkami; brak lub `null` pola nie jest deklaracją,
a lokalne ścieżki mogą się różnić. Spójne, podane wartości tych trzech pól
są zachowywane w wynikowym `quality.run_spec_ref`, aby można było sprawdzić je
przy kolejnym wznowieniu. Mogą pochodzić z różnych wejść; pole
`coverage_policy.reference_fields_basis` oznacza niezweryfikowane połączenie
deklaracji, a ścieżki z łatek nie są przenoszone. Nie odtwarza to informacji
utraconych we wcześniejszych wynikach ani nie jest pełną walidacją referencji.
`resume` odmawia również przed zapisem rekordu z całkowitym
`score` zbyt dużym do konwersji na `float` albo wartością nieskończoną/NaN,
także tekstową (np. `"1e999"`), również w łatce, która nie wygrałaby wyboru
rekordu. Także skończony `score` może przepełnić sumę albo procent: `resume`
odmawia przed zapisem, jeśli przeliczone agregaty score dowolnego modelu są
niefinitywne. Odmawia też, gdy różne klucze grup `by_domain` lub `by_level`
po zakodowaniu do JSON stałyby się identyczne (np. domeny liczbowa `1` i tekstowa
`"1"`). To wąska ochrona przed wyjątkiem i wadliwym wynikiem, nie pełna
walidacja ocen ani innych pól, i może odrzucić uszkodzone starsze dane.
Jeśli przeliczenie podsumowania dowolnego modelu zgłosi `TypeError`, `ValueError`,
`OverflowError` lub `KeyError`, `resume` zwraca odmowę przed zapisem z typem błędu,
bez wypisywania wartości rekordów. Przyczyną mogą być dane albo błąd kodu;
nie jest to pełna walidacja i inne błędy nadal mogą wystąpić.
Pozostałe liczniki i
`states` nie są w pełni weryfikowane
ani odtwarzane z historii. Obecna implementacja odmawia również, jeśli po
scaleniu którykolwiek model nie ma rekordów.

To **zmiana zgodności**: stare pliki bez planu/ID i puste szkielety są
odrzucane nawet z `--allow-legacy`; flaga pozostaje wyłącznie dla zgodności
składni. Odmowa któregokolwiek źródła lub modelu jest przed zapisem obu
wyjść, ale nie oznacza transakcyjności zapisu w innych przypadkach. Zgodne
deklaracje nie uwierzytelniają pliku ani modelu i nie potwierdzają wykonania,
poprawnego score czy faktycznych warunków pomiaru. Sygnał SSE nie jest sam
w sobie `error`; rekord bez `score` nadal może liczyć się jako odpowiedź, a
istniejący scorer traktuje jego brak jak zero punktów. Szczegółowy Markdown
w sekcji zadań oznacza brak pola oraz wartości `score` inne niż liczba z
przedziału 0–1, w tym zapis tekstowy i `bool`. To uwaga o danych, nie zmiana
scorera, który może np. przeliczyć liczbę tekstową albo potraktować błędną
wartość jako zero; inne pola mogą wywołać odmowę przy przygotowaniu raportu,
a awaria zapisu Markdown może nastąpić po zapisie JSON. Zachowaj oryginały
i sprawdź dane przed użyciem wyniku.

Pomocniczo `python tools/audyt_resume_metadata.py SCIEZKA_DO_WYNIKU.json`
wypisuje wybrane niespójności i braki (0: brak wykrytych ostrzeżeń przy
dostępnych polach, 1: ostrzeżenia, 2: dane niepełne lub nieczytelne).
Nie modyfikuje wyniku, nie uwierzytelnia danych, a brak ostrzeżeń nie dowodzi
poprawności. Wiele odziedziczonych metadanych nadal może wymagać kontroli.

Przed scaleniem można osobno uruchomić `python tools/audyt_checkpoint.py
SCIEZKA_DO_CHECKPOINTU.json` dla surowego checkpointu do 20 MiB. Narzędzie
porównuje wybrane deklaracje planu, rekordów, stanów i liczników; pokazuje także
proporcję rekordów z `error=false` **lub bez pola `error`** do planu, gdy są do
tego dane, osobno podając liczbę brakujących flag. Tak brak flagi traktuje
bieżący scorer; nie dowodzi to jednak powodzenia. Proporcja to **nie score** ani
dowód faktycznego wykonania. Kod 0 oznacza brak wykrytych
sprzeczności przy dostępnych sprawdzanych polach, 1 sygnały, 2 dane niepełne
lub nieczytelne; 0 nie potwierdza kompletności ani aktualności checkpointu.
Wynik wypisuje liczby i stałe kody zamiast nazw/kluczy/treści, lecz nie redaguje
plików wejściowych ani innych narzędzi i logów. Audyt nie naprawia mianownika,
nie sprawdza autentyczności, nie uruchamia się automatycznie i nie jest bramką
rankingu. Limit może wykluczyć duże checkpointy.

`python tools/audyt_runspec_integrity.py SCIEZKA_DO_RUNSPEC.json` porównuje
zapisany hash z aktualnym rdzeniem pojedynczego pliku. Zgodność nie dowodzi
pochodzenia ani warunków pomiaru; `states` i inne pola poza rdzeniem nie są
chronione tym hashem. Diagnostyka nie zmienia zachowania `resume` ani rankingu.

Opcjonalny `python tools/audyt_granice_planu.py PLAN.json` przyjmuje jawny,
niepusty plan kluczy i poziomów oraz listy rekordów `a` i `b`; dokładny schemat
podaje `--help`. Zwraca w pp granice ważonej różnicy **A minus B** dla tego planu,
zakładając przedział [0,1] dla każdego brakującego wyniku. To granice możliwych
uzupełnień, a nie przedział ufności ani decyzja rankingowa. Nie dowodzi, że plan
jest kompletny, autentyczny lub ustalony przed wynikami. Nie zmienia scoringu ani
uruchomień. Pole `zastrzezenie` podaje kierunek: jego tekst zmieniono i parsery
porównujące go dosłownie mogą wymagać aktualizacji. Exit 0 oznacza wyłącznie
obliczoną diagnostykę, 2 — niepoprawne lub nieczytelne wejście.

## Automatyczny przebieg po katalogu GGUF (Windows)

`autobench` znajduje GGUF-y rekurencyjnie, skleja shardy, dobiera flagi
(MoE vs gęste), startuje serwer, czeka na `/health`, benchmarkuje i zamyka:

```bat
autobench.bat                 :: pełny przebieg na domyślnym katalogu modeli
autobench.bat --dry-run       :: najpierw plan (modele + flagi)
python -m localbench autobench --models-dir "D:\models" --layers speed quality swe
```

Wyniki: `results/latest.md` + `results/latest.json` + `results/przebiegi/`;
migawka postępu powstaje po każdym modelu, gdy `latest*` są włączone. W
przebiegach z WSL kopie `latest*` nie powstają; na końcu zapisywane są pliki z
sygnaturą czasową (`bench-autobench-*`, `raport-autobench-*`, `szczegoly-*`).
Wyniki i checkpointy poszczególnych podprocesów trafiają do trwałych katalogów
`results/przebiegi/podproces-*/`. Ścieżka katalogu jest wypisywana przed
uruchomieniem i pozostaje dostępna także po przerwaniu lub błędzie; sam katalog
nie gwarantuje, że wszystkie zapisy zdążyły się powieść. Skrypty, które szukały
`results/przebiegi/bench-*.json`, muszą uwzględnić ten dodatkowy poziom.
Osobne końcowe JSON-y poszczególnych modeli autobench nadal powstają w samym
`results/przebiegi/`. Odsyłacze `checkpoint` i `runspec_path` w tych wynikach
mogą być bezwzględnymi ścieżkami pierwotnego środowiska: skopiowanie katalogu
nie przepisuje ich, więc po przeniesieniu mogą wskazywać niedostępne miejsce.
Szukaj skopiowanych plików w odpowiadającym im podkatalogu.

Katalog wyjściowy ustawiaj opcją `--output` **autobench**, przed `--bench-args`.
`--output`, `--models-file` i ich skróty wewnątrz `--bench-args` są odrzucane:
katalog podprocesu i jego model należą do planu autobench. Wynik podprocesu o
innej nazwie modelu nie jest scalany z konfiguracją zaplanowanego modelu;
to sprawdzenie nazwy nie potwierdza jednak, który model faktycznie obsługuje
serwer. Automatyczne podpięcie wymaga teraz dokładnie tej samej **bezwzględnej
tekstowej ścieżki GGUF** w planie i odpowiedzi `/props`, a także poprawnej
odpowiedzi HTTP 2xx bez przekierowania. Skan i weryfikacja `/props` nie
podążają za przekierowaniami; wykryty endpoint 3xx prowadzi do nieustalonej
tożsamości. Przy braku pewności (m.in. ta sama nazwa w innym katalogu,
ścieżka względna, inna pisownia, błędna odpowiedź) ten model jest pomijany
z błędem w wynikach, bez podpięcia i bez uruchomienia nowego serwera. Jest to
zmiana zachowania: różne mounty, symlinki, zapis Windows/WSL lub wielkość liter
mogą oznaczać ten sam plik, ale nie zostaną rozpoznane automatycznie. Aby
uniknąć niejednoznaczności ścieżki względnej, podaj `--models-dir` bezwzględnie;
w widoku serwera potrzebny jest dokładnie taki sam zapis. Różne nazwy plików
GGUF są traktowane jako niedopasowanie i mogą uruchomić nowy serwer, nawet jeśli
są aliasami tego samego pliku. `--restart-loaded` wyłącza szukanie działających serwerów i uruchamia
nowy; wbrew nazwie nie zatrzymuje istniejących. Skan obejmuje tylko typowe porty
i wybiera pierwszy odpowiadający serwer. Jeśli go nie wykryje, możliwy jest
start kolejnego. **Błędy poszczególnych modeli w wynikach nie zmieniają kodu
wyjścia CLI autobench**, sprawdzaj więc `models[].errors`, a nie tylko kod 0.

Tekstowa zgodność jest tylko deklaracją: nie uwierzytelnia serwera ani pliku,
nie dowodzi jego zawartości, a model może się zmienić po sprawdzeniu. Zweryfikuj
serwer i model niezależnie. Przy zgodnej nazwie zbiorczy wynik zachowuje konfigurację zapisaną
przez podproces (w tym adres serwera), a brakujące pola uzupełnia z planu.
Pliki mogą zatem zawierać adresy serwerów i inne dane o konfiguracji — zadbaj
o ich odpowiednią ochronę przed udostępnianiem.

**Ustawienia i ich ograniczenia:** plik YAML wymaga wartości `true`/`false`
dla `shuffle`, `reset_context_per_task` i `continue_on_errors`; tekst `'false'`
nie jest wartością logiczną. Pola całkowite nie przyjmują ułamków, a
`temperature` musi być skończona także w `BENCH_TEMPERATURE` i `--temperature`.
Zmienne `BENCH_*` podlegają teraz tym samym sprawdzanym minimom co YAML. To
zmiana zgodności: wcześniej niektóre nieprawidłowe wartości były akceptowane.
Pliki `settings` i `models` muszą być poprawnym YAML w UTF-8; błędy odczytu,
parsowania i niewłaściwy typ głównego dokumentu są zgłaszane jako błąd
konfiguracji. Pusty dokument ustawień lub `null` zachowuje domyślne wartości;
`false`, `0`, `''` i `[]` nie są mapą. To zmiana względem wcześniejszego
cichego traktowania tych czterech wartości jak pustego pliku.

Nieznane tekstowe klucze `settings` są nadal **cicho pomijane** (z wyjątkiem
zarezerwowanych kluczy zaczynających się od `__`, które są odrzucane), więc
literówka może pozostawić wartość domyślną; sprawdź efektywne ustawienia w odpowiednim
RunSpec i pamiętaj o opisanych wyżej ograniczeniach metadanych rodzica.
Walidacja nie obejmuje bezpośrednio utworzonego obiektu `Settings`, wszystkich
opcji ani ograniczeń danego serwera.

CLI autobench przekazuje jawny `--settings-file` rodzica do podprocesów `run`
jako ścieżkę bezwzględną.
Opcja `--settings-file` podana później w `--bench-args` wybiera inny plik dla
dzieci; użyj tam **ścieżki bezwzględnej**, ponieważ ścieżka względna jest liczona
w katalogu projektu podprocesu, a nie w katalogu wywołania. Osobny argument
ścieżki po `--settings-file` oraz wartość w `--settings-file=ścieżka` są teraz
zachowywane jako jeden argument, także ze spacjami i odwrotnymi ukośnikami.
To zmiana wcześniejszego dzielenia przez `shlex`: nie łącz po znaku `=` kolejnych
opcji w tym samym elemencie (np. `--settings-file=x --seed=1`), tylko podaj je
osobno. Niejednoznaczny fragment spacja + `--opcja` w niecytowanej wartości
jest odrzucany przed skanowaniem. Jeśli naprawdę występuje w ścieżce, można ją
jawnie zacytować w składni `shlex` jako element `bench_args`; cytowanie przez
sam shell może zostać usunięte, zanim argument dotrze do programu. Wartości
rozpoczynające się cudzysłowem są niejednoznaczne i mogą zostać odcytowane. Zmiana dotyczy `--bench-args`, nie flag serwera. Inne flagi i zmienne
środowiskowe również mogą zmienić ustawienia.
Wywołanie Python API `autobench(..., settings=...)` nadal **nie przekazuje**
automatycznie obiektu ustawień do dzieci — w tym przypadku można jawnie dodać
plik do `bench_args`, sprawdzając ścieżkę i pierwszeństwo opcji. Plik nie jest
zamrożoną migawką: może się zmienić między odczytami. Jawnie wskazany, ale
nieistniejący plik ustawień jest pomijany bez błędu. CLI `run`, `autobench` i
`doctor` ostrzegają na stderr, jeśli jawnie podanej ścieżki nie widać w chwili
kontroli; nie zatrzymują przebiegu. To nie gwarantuje odczytu pliku, jego
niezmienności ani dostępności przez dziecko; Python API nie wypisuje tego
ostrzeżenia. Sprawdź ścieżkę i warunki w środowisku procesu. Zbiorcze
`meta.settings` to ustawienia rodzica, nie dowód
ustawień dzieci. Nowe wyniki autobench mogą mieć przy każdym modelu
`child_settings_snapshot`: wybrane liczbowe i logiczne pola zadeklarowane w
`meta.settings` jego pierwotnego podprocesu, bez `results_dir`, `models` i innych
pól tekstowych. `selected_fields_complete` mówi tylko, czy wszystkie wybrane
pola miały obsługiwany typ; to nie walidacja semantyczna ani poświadczenie
wykonanych żądań. Raport Markdown wyodrębnia ustawienia rodzica i, gdy
migawka jest dostępna, pokazuje deklarowane `temperature` i `seed` per model.
Brak pola oznacza brak dostępnej migawki, nie domyślne ustawienia. Dla starszych
plików pole może nie występować. Po `merge` lub
`resume` zachowana migawka dotyczy wyłącznie **pierwotnego dziecka**, nie
koniecznie wszystkich dołączonych warstw czy zadań. Dla jakości sprawdź również
RunSpec, jeżeli powstał, oraz pełny `meta.settings` w zachowanym JSON dziecka.
Żadne z nich nie musi obejmować wszystkich nadpisań warstw:
zmienne środowiskowe i flagi mogą zmienić wartości. `meta.settings` nie musi też
odzwierciedlać wszystkich jawnych nadpisań parametrów przebiegu: na przykład
`--swe-steps` ma pierwszeństwo przed `swe_budget_steps`, który pozostaje
wartością z obiektu ustawień. Nowe wyniki `run` zapisują oddzielnie żądany
argument jako `meta.requested_run_options.swe_steps` (`null` = bez jawnego
nadpisania), z zakresem `original_run_only`. Autobench kopiuje tę deklarację z
pierwotnego dziecka jako `child_run_options`; Markdown pokazuje jej wartość,
`null` albo `—` (brak poprawnej deklaracji). Jest to żądanie, nie potwierdzenie
uruchomienia SWE ani warunków danych dołączonych później przez merge/resume.
Stare pliki mogą go nie zawierać; nie zastępuj braku przez `null`. Budżety
wykonanych repozytoriów są w ich wynikach.
`--layers` wybierz w samym autobench, nie w `--bench-args`: argument ten i jego
skróty są tam odrzucane, by dziecko nie wykonywało dodatkowych warstw niewidocznych
w metadanych rodzica. API autobench wymaga niepustej listy znanych warstw.

Uwaga na pochodzenie `server_args` w autobench: przy podpięciu już działającego
serwera są to flagi wyliczone dla planowanego startu, nie sprawdzona konfiguracja
tego serwera. Przy starcie pola te mogą pomijać `extra_server_args`. Również
RunSpec przejmuje tę deklarację; nie dowodzi ona efektywnych ustawień serwera.
Zachowaj i sprawdź faktyczne polecenie oraz stan serwera niezależnie.
Przekazanie pliku sprawdzono na fikcyjnym serwerze HTTP dla `temperature` i
`seed`, nie dla wszystkich kombinacji opcji. CLI `run` bez flagi `--shuffle-seed`
zachowuje teraz ziarno z ustawień (domyślnie 42); wcześniej zastępowało je
zawsze liczbą 42. Może to zmienić kolejność zadań dla istniejących plików z
innym ziarnem. Jawna flaga nadal ma pierwszeństwo.

## LM Studio jako backend

1. LM Studio → **Developer** → **Start Server** (port 1234), wczytaj model.
2. `curl http://127.0.0.1:1234/v1/models` → skopiuj `id`.
3. `models.lmstudio.yaml`: `base_url: http://127.0.0.1:1234`, `model_id: <id>`.
4. `python -m localbench doctor --models-file models.lmstudio.yaml`.
5. `python -m localbench run --models-file models.lmstudio.yaml --layers quality speed`

LM Studio może udostępniać natywne `/api/v0/chat/completions` (`stats`:
`tokens_per_second`, `time_to_first_token`) i `/api/v0/tokenize`; ścieżka
OpenAI-compatible może zamiast tego podawać szacowane pomiary z zegara.
Harness wysyła dla każdego zadania nową rozmowę bez historii i podejmuje próbę
resetu tam, gdzie rozpoznaje odpowiednie API. Brak potwierdzonego erase oznacza,
że izolacja KV pozostaje niezweryfikowana. Parametr `cache_prompt=false` jest
przekazywany na poziomie wywołania klienta, ale **nie trafia do payloadu
natywnego `/api/v0/chat/completions`**; w ścieżce `/v1/chat/completions` jest
wysyłany, co nie dowodzi, że serwer go respektuje. Ta sama ścieżka dla wszystkich
modeli sama w sobie nie dowodzi porównywalności wyników.

## Windows i WSL2

- **Pełna ocena wykonawcza wymaga Linuksa** (netns + tmpfs). Na Windowsie
  `sandbox` raportuje odmowę — to celowe. Ocena statyczna działa.
- **„Python was not found”** = zaślepka Microsoft Store, nie Python.
  Kolejność prób: `python` → `python3` → `py -3.13` → `py -3`;
  uruchamiacz wybiera pierwszy działający interpreter w wersji 3.13 lub nowszej.
- **WSL2**: skopiuj repo na linuksowy filesystem (nie `/mnt/c`), użyj
  `tools/uruchom_wsl.py --distro Ubuntu --prepare -- run --layers quality`;
  launcher na Windows i interpreter benchmarku w WSL wymagają 3.13+. `--prepare` przy tworzeniu
  domyślnego venv używa WSL-owego `python3` i nie aktualizuje starego venv;
  w razie potrzeby utwórz osobny venv z 3.13+ i wskaż go przez `--python`.
  Decyduje wynik `python -m localbench sandbox` (`isolated`).
- **Przebiegi z WSL nie tworzą plików `latest*`** — launcher ustawia
  `LOCALBENCH_NO_LATEST=1`. Zostają tylko pliki z sygnaturą czasową
  (`bench-*`, `raport-*`, `szczegoly-*`, checkpointy), więc mirror na Windows
  nie nadpisuje w kółko tych samych nazw. Lokalnie (bez WSL) `latest*` działają
  jak dawniej; tę samą zmienną można ustawić ręcznie na dowolnej platformie.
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

## Status piaskownicy — wspólny mianownik dla różnych maszyn

Dwa przebiegi na różnych maszynach mogą mieć inne jądro, inne `unshare`/netns
i inny tryb wykonania (np. `isolated` vs `refused` vs `unsafe`). Bez tej
informacji tabela porównawcza udaje jeden pomiar, choć liczby powstały w
różnych warunkach. Zamiast wymuszać kontener (powtarzalny kernel/flagi),
harness **stempluje jawny `sandbox_status` w każdym wyniku i raporcie**:

```json
"meta": {
  "sandbox_status": {
    "status_id": "sbx-…",          // skrót jądra/arch/izolacji/trybu
    "exec_mode": "isolated",        // isolated | refused | unsafe | unknown
    "host_security": true,
    "network_isolation": true,
    "kernel": "6.1.189+", "os": "Linux", "arch": "x86_64",
    "honest_note": "…"             // pełny opis z localbench sandbox
  }
}
```

Gdzie trafia: `bench-*.json` (oraz opcjonalnie `latest.json` poza WSL), `checkpoint-*.json`, podsumowanie
warstwy `quality`, `raport-*.md`, `szczegoly-*.md` (nagłówek), `scalony.md`
oraz kolumna `sandbox_status` w `szczegoly-*.csv`. Renderowanie raportu jest
**czyste** — czyta tylko `meta`, nigdy nie odpala sondy izolacji, więc plik
z innej maszyny nie zostaje opisany statusem maszyny, na której go otwarto.

`status_id` to stabilny skrót pól zmieniających izolację: zmiana jądra,
architektury albo trybu wykonania daje inny identyfikator. Dzięki temu:

| operacja | zachowanie |
|---|---|
| `merge` dwóch pomiarów jakości z **różnym** `status_id` | **odmawia** (`rc=2`, `MERGE FAIL-CLOSED`) — wymaga jawnej zgody `--allow-mixed`; wtedy `meta.sandbox_status.divergent=true` i raport ostrzega |
| `merge` plików sprzed tej zmiany (brak statusu) | kompatybilny wstecz, ale wynik dostaje jawny `unknown` — nie „status bieżącej maszyny" |
| `resume` łatki z innej piaskownicy | ostrzeżenie `inna piaskownica (…)`; zachowuje status pliku bazowego |
| `python -m localbench sandbox --json` | ten sam, zweryfikowany obraz na żywo |

Pliki bez `status_id` są w raporcie oznaczone `⚠️ brak / starszy format`, a nie
cicho uznane za porównywalne. Regresję pilnują `tests/test_p2_sandbox_status_w_kazdym_raporcie.py`.

## Struktura

```
localbench/
  client.py          # klient llama-server (chat, /completion, /props, próbkowanie)
  speed.py           # warstwa wydajności
  tasks/             # rejestr zadań (pakiet) — 1786 zadań / 76 dziedzin; katalog per kategoria (patrz docs/przewodnik.md §9)
  quality.py         # uruchamianie zadań, granica oceniania
  quality_deps.py    # rozpoznawanie brakujących zależności środowiska
  rpc_grader.py      # RPC DANYCH: asercje w rodzicu, dziecko zwraca dane
  scoring.py         # punktacja i podsumowania (resume używa tej samej funkcji)
  progress.py        # postęp przebiegu (ANSI, ETA)
  report.py          # raport Markdown + szczegóły per test
  mini_swe.py        # pętla agenta (list/read/write/append/run/finish) + ocena
  mini_repos.py      # 3 mini-repozytoria + ukryte testy
  sandbox.py         # izolacja hosta i limity procesu (fail-closed)
  sandbox_stamp.py   # jawny sandbox_status + status_id w każdym wyniku/raporcie (#10)
  cli.py             # doctor / list / run / report / answers / resume / merge / autobench
  cli_types.py       # walidatory argumentów parsera CLI
  result_reader.py   # wczytywanie plików wyników dla report i answers
tests/               # testy samego harnessu (nie wymagają modelu)
tools/               # bramki i narzędzia (patrz tools/README.md)
manifest/            # tasks-manifest.json (CONTENT/RUBRIC/SET)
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

## v3 — porównywanie modeli, dwukanałowość i osobna samoocena (2026-11-27)

Cel: wynik, którym można porównywać modele **ogółem i w grupach kompetencyjnych**.
Jakość (`score`, `pct`, ranking) pozostaje **niezależna od samooceny**.

Nowe kolumny w konsoli (wiersz postępu):

| Kolumna | Znaczenie |
|---|---|
| `samoocena` | procentowa samoocena **tego zadania**, 0–100%, po podaniu wzorca |
| `sam.waż.` | **skumulowany** wynik samooceny według skali trudności: `100·Σ(s_i·w_i)/Σw_i`, `w_i=sqrt(LEVEL_WEIGHT[level])` |

Rekordy z polami samooceny trafiają do `bench-*.json` i `checkpoint-*.json`.
Raport główny zawiera agregaty, a `szczegoly-*.csv` i `szczegoly-*.md` pokazują
wybrany podzbiór danych per zadanie. CSV zawiera także deklaracje obcięcia i
`self_grade_cross_pct`; szczegóły Markdown ostrzegają o znanych obcięciach.
`runspec-*.json` jest planem tworzonym przed pomiarem: opisuje konfigurację
protokołu, **nie** wyniki samooceny. Rekordy mogą zawierać m.in.
`self_grade_pct`, `self_grade_cumulative_pct`, `self_grade_cross_pct`,
`self_grade_bias`, `self_grade_gate_ok`, `self_grade_context_cleared` i
`channel_a_*`. `self_grade_weight_in_ranking = 0.0` zawsze.
W podsumowaniu `self_grade_numeric_count`, w `self_grade_by_level` pole
`numeric_count`, a w checkpointcie `self_grade.numeric_count` zliczają rekordy
bez `error` z numeryczną wartością samooceny akceptowaną przez filtr średniej. Historyczne `count` i
`by_level[].self_grade_count` oznaczają wszystkie takie rekordy zadań, także
bez samooceny — nie są liczebnością średniej. Tabela samooceny w Markdown
pokazuje deklarowaną liczbę wartości; konsola podaje ją w nocie według numeru
posortowanego wiersza (bez dodawania kolumny). Brak lub niepoprawny typ to `—`,
nie zero. Licznik numeryczny nie sprawdza `self_grade_error` ani nie potwierdza
wykonania, kalibracji czy niezależności; starsi odbiorcy mogą go ignorować.
Osobny opt-in `python tools/audyt_samooceny.py wyniki.json` porównuje licznik
numeryczny oraz nieważoną i ważoną średnią z zapisanymi rekordami przy użyciu
bieżących funkcji scoringu; sygnalizuje wartości przyjęte mimo `self_grade_error`.
Exit 0 to brak wykrytych sygnałów, 1 to ostrzeżenia (także jeśli dane są
niepełne), 2 to niepełność bez ostrzeżeń albo nieczytelny plik. Przy pustym
planie lub samych rekordach z błędem exit 0 może oznaczać tylko zgodność pustych
agregatów: sprawdź liczniki `bez_sygnalu_error` i `wartosci_numeryczne`.
Stary wynik bez licznika lub średniej ważonej jest niepełny, a nie traktowany jako zero.
To rozszerzenie audytu może zmienić exit code starszego narzędzia. Waga dziedziczy
historyczną normalizację poziomów, nie waliduje ich: osobno sprawdź
`audyt_poziom_wynikow.py` i zgodność z RunSpec. Audyt nie sprawdza pól per
poziom, planu, pochodzenia, poprawności score, kalibracji, wykonania ani
izolacji; brak sygnałów nie potwierdza sukcesu. Osobny opt-in
`python tools/audyt_samooceny_poziomow.py wyniki.json` porównuje siedem pól
samooceny na poziom z bieżącym scorerem w `self_grade_by_level` i `by_level`.
Wymaga, by każdy rekord bez truthy `error` miał `level` jako int 1–6 (nie bool);
pozostałe przypadki to niepełne dane, nie próba odtworzenia dawnych normalizacji.
Pusta lista tasków lub wyłącznie rekordy z truthy `error` oznaczają niepełność:
nie ma aktywnej grupy do porównania. Od tej zmiany narzędzie może zwrócić 2
zamiast 0, a wynik zawiera dodatkowy licznik `modele_bez_aktywnych_rekordow`.
Exit 0 oznacza tylko brak wykrytych sygnałów, 1 rozbieżności (także z brakami),
2 niepełność bez sygnałów albo nieczytelny plik. Spójność nie potwierdza, że
poziom odpowiada zadaniu, ani kompletności, pochodzenia lub wykonania. Limit
wejścia to 20 MiB, 128 modeli i 50 000 rekordów na model. Wynik zawiera tylko
liczności, lecz nawet agregaty mogą ujawniać informacje; oryginalny plik i
argument ścieżki nie są anonimizowane, nie jest to sandbox ani gwarancja
bezpieczeństwa plików.

`python tools/audyt_kolejnosci_selfgrade.py wyniki.json` zlicza zapisane
`self_grade_answer_order` w rekordach jakości: sześć permutacji trzech ról,
ich pozycje oraz liczby brakujących i niepoprawnych wpisów, osobno dla
numerów modeli w pliku. Exit 0 `ograniczony` oznacza niepustą listę samych
poprawnych permutacji, 1 `niepelny` brakujące, niepoprawne lub puste wpisy,
a 2 `nieznany` nieczytelne wejście lub brak wymaganej listy rekordów. Nie
sprawdza planu, pochodzenia ani tego, czy zapis odpowiada faktycznej kolejności;
wynik nie dowodzi bezstronności, kalibracji ani równowagi. To nie jest test
wpływu kolejności na oceny i nie zmienia score ani rankingu. Liczebności oraz
kolejność modeli w pliku mogą ujawniać informacje; ścieżki w argumentach i
oryginał nie są anonimizowane. Plik wejściowy ma limit 20 MiB, parser odrzuca
zduplikowane klucze i niefinitywne liczby w całym dokumencie.

Protokół domyślny: kanał B (swobodna odpowiedź) → kanał A
(`{"wynik":...,"pewnosc":...}`, schemat tylko kształtu, bez `enum`) →
samoocena z udziałem wzorca i kontroli w jednorazowej rozmowie. Wzorzec nie
jest podawany przed odpowiedzią. Etykiety trzech ocenianych odpowiedzi są
maskowane i permutowane deterministycznie (`masked-v2`), ale model może
rozpoznać rolę po treści. Kolejność zależy od klucza zadania i seeda;
`seed=None` nie losuje jej na nowo. Użyte Python `random.shuffle` nie gwarantuje
odtworzenia identycznej permutacji między wersjami środowiska, a sam seed nie
potwierdza rzeczywistej kolejności: należy zachować zapisane
`self_grade_answer_order` i kontekst przebiegu. Ten zapis też nie jest niezależnym
dowodem treści rzeczywiście wysłanej do serwera. Kontrola negatywna jest heurystyczną mutacją: może
zachować poprawne wartości lub nie spełniać żądanego formatu, nie jest więc
niezależnie potwierdzoną błędną odpowiedzią. Ocena kontroli i bramka wymagają
ostrożnej interpretacji. Różnica ocen własnej odpowiedzi i wzorca jest
**proxy**, nie niezależnym pomiarem `self_bias`: żadna obecna samoocena nie
jest kwalifikowana do kalibracji panelowej. Jej waga w rankingu wynosi `0.0`.
Odpowiedź samooceny musi być jednym JSON-em z dokładnie trzema unikalnymi
polami liczbowymi `ocena_1`, `ocena_2`, `ocena_3` w zakresie 0–100.
Dodatkowy tekst, powtórzone klucze, stringi i wartości spoza skali są błędem
samooceny, nie błędem punktacji B.
W kanale A wysyłany JSON Schema określa typy i wymagane pola, lecz nie koduje
zakresu pewności ani niepustego stringa; instrukcja żąda pewności 0–1, a lokalna
postwalidacja dodatkowo odrzuca wartości poza tym zakresem i puste lub białe
ciągi `wynik`. Sama zgodność ze schematem nie gwarantuje zgodności z całym protokołem.
`answer_schema.max_chars` nie jest ograniczeniem `maxLength`
wysyłanego schematu A ani nie jest sprawdzany przez lokalny walidator A. Pełna
odpowiedź A jest walidowana przed obcięciem pola `channel_a_answer` w zapisie:
przy `channel_a_answer_truncated=true` zapis może nie być poprawnym JSON-em,
mimo `channel_a_valid=true`; oryginalna długość jest podana osobno. Sam status
nie dowodzi poprawności semantycznej. Faktyczne zachowanie ograniczania po
stronie serwera zależy od jego implementacji.
Do żądania kanału A trafia co najwyżej 4000 pierwszych znaków B oraz ewentualna
nota obcięcia; `channel_a_input_b_truncated=true` sygnalizuje utratę ogona.
Natomiast heurystyka `channel_a_consistency` porównuje A z pełną odpowiedzią B,
nie tylko z tekstem widocznym w żądaniu A. Dlatego jej dodatni wynik może opierać
się na fragmencie, którego A nie otrzymał; nie dowodzi, co model widział ani jak
uzasadniał odpowiedź. Dopasowanie tokenowe/liczbowe nie jest ogólną walidacją
semantycznej spójności. W szczególności notacja wykładnicza w odpowiedzi B
może zostać rozbita na fragmenty: A=1000 oraz B=`1e3` mogą dać 0 spójności,
a A=1 i to samo B — 1. Numeryczna zbieżność sondy używa innej gramatyki i
nie naprawia ani spójności, ani oceny B. Sam zapis B może mieć inny limit i nie
zawierać pełnego tekstu użytego przez weryfikator; patrz flagi obcięcia.
Po samoocenie harness próbuje wyczyścić KV; pozytywna deklaracja wymaga znanej
liczby slotów i poprawnych odpowiedzi erase wszystkich. Historyczne pole
`cache_reset` oznacza rozpoznaną odpowiedź na dodatkowe `/completion`, nie
niezależne potwierdzenie usunięcia KV ani gwarancję niezmienności cache.
`cache_prompt=false`, częściowy sukces, HTTP 200 lub brak resetu przy
`--jobs > 1` nie potwierdzają czyszczenia. Ustawienie `reset_context_per_task=false`
wyłącza próbę resetu przed odpowiedzią B, ale w v3 przy jednym zadaniu naraz
nie wyłącza osobnych prób przed A oraz przed i po samoocenie. Żadne z tych
ustawień samo nie dowodzi faktycznego stanu KV serwera. Oddzielenie obliczeń
samooceny od score nie gwarantuje, że dodatkowe żądania v3 nie zmienią
warunków późniejszej generacji B na stanowym lub współdzielonym serwerze.
Pola diagnostyczne v3, m.in. `channel_a_error`, `self_grade_error`, `v3_error`,
noty resetu i powody bramki, mogą zawierać tekst wyjątku lub odpowiedzi klienta.
Ograniczenie długości nie jest redakcją sekretów ani sanityzacją; traktuj wyniki,
checkpointy i logi jako potencjalnie wrażliwe. To nie wyczerpuje wszystkich
źródeł wrażliwych danych w wynikach.
W podsumowaniach tylko dosłowny bool `true` liczy się jako pozytywna deklaracja
bramki lub erase; procenty mają w mianowniku wszystkie odpowiedzi, także te z
brakującą lub niepoprawną flagą. Zero deklaracji nie dowodzi faktycznych niepowodzeń,
a deklaracja nie jest niezależną weryfikacją serwera. Brak/błędny typ flagi
zbiorczej izolacji w danych jakości jest w raporcie oznaczany jako status nieznany.
Wyłączenie awaryjne: `LOCALBENCH_V3=0` (pytest ustawia automatycznie).

Zapis pełnego RunSpec sprawdza zgodność `spec_id` z odczytywalną migawką
rdzenia; przy braku zgodności lub błędzie przygotowania nie nadpisuje pliku.
`runspec_zapis_ok=false` może oznaczać tę odmowę albo błąd zapisu, a przebieg
może mimo tego kontynuować. Sukces nie jest podpisem, potwierdzeniem `fsync`
ani gwarancją, że późniejsze wykonanie odpowiada planowi; `states` nie jest
częścią hashowanego rdzenia. Snapshot manifestu scoringu jest cache'owany na
czas procesu, więc zmiana ewaluatora lub środowiska w trakcie procesu nie musi
zmienić jego zapisanego hasha. Nawet świeży `rubric_hash` opiera się częściowo
na skończonych sondach, a nie sprawdzeniu całej funkcji oceniania. Nie zakładaj,
że zgodne hashe dowodzą identyczności scorerów lub warunków pomiaru.

Opcjonalna diagnostyka **dwóch jawnych plików RunSpec**:

```bash
python tools/audyt_para_runspec.py runspec-A.json runspec-B.json
```

Kod wyjścia 0 oznacza brak wykrytych różnic w sprawdzonym zakresie, 1 różnice,
2 dane nieczytelne lub niepełne. Różnica samej tożsamości modelu jest wskazana,
lecz nie uznawana automatycznie za różnicę reszty planu. Narzędzie nie wypisuje
nazw, kluczy ani treści; sprawdza własny hash plików, nie ich autentyczność ani
powiązanie z wynikami. Obejmuje też niektóre ustawienia, których różnica może
być nieistotna; nie weryfikuje `states` ani wszystkich warunków i nie stwierdza
porównywalności. Sprawdza też wybrane podstawowe typy i spójność wersji,
nie cały schemat ani poprawność wartości; rozpoznaje dwa obecne protokoły.
Przy braku krytycznych danych lub przyszłym nieznanym protokole zwraca status
nieznany. Wynik automatycznej detekcji endpointu nie jest częścią obecnego
RunSpec ani `spec_id`; równe plany nie poświadczają tej samej ścieżki transportu.
Akceptuje pliki do 20 MiB, bez duplikatów kluczy i liczb niefinitywnych;
starsze lub niepełne schematy mogą mieć status nieznany.

Oddzielnie `python tools/audyt_runspec_wynik.py runspec.json wynik.json`
porównuje wybrane **deklaracje** wyniku jednego modelu z RunSpec, m.in. ID,
plan i poziomy. Dla wielu modeli należy podać `--model-index N` (liczony od
zera). Exit 0 oznacza zgodność jedynie w sprawdzonym zakresie, 1 różnice, 2
niepełne lub nieczytelne dane. Nawet pełna zgodność nie dowodzi pochodzenia,
wykonania ani poprawności score; nie sprawdza stanów ani całego schematu i nie
zmienia plików, scoringu lub rankingu. Oba pliki mają limit 20 MiB.

`python tools/audyt_grup_runspec.py runspec.json` porównuje zadeklarowane w
planie domeny i grupy z bieżącym rejestrem **tego procesu**; exit 0 to zgodne
sprawdzone deklaracje, 1 różnice, 2 brak wiedzy. Nie czyta wyników. Zgodność
nie dowodzi ani tego, że wskazany RunSpec jest związany z jakimkolwiek wynikiem,
ani rzeczywistego wykonania, autentyczności czy pełnej zgodności tasków.

W jednym `runner.run_all` nazwy checkpointów rozróżniają modele, których nazwy
po uproszczeniu do ścieżki kolidują (także przy porównaniu bez wielkości liter).
Fragment dłuższy niż 160 znaków jest teraz skracany z deterministycznym hashem;
nazwa modelu w wyniku pozostaje bez zmian, ale ścieżka checkpointu różni się od
starszych wersji. Skrócenie zmniejsza ryzyko zbyt długiego komponentu nazwy,
nie gwarantuje jednak obsługi każdej długości całej ścieżki ani każdego systemu.
Podobnie w jednym `autobench` rozróżniane są końcowe JSON-y per model oraz
pliki YAML tworzone przy podłączaniu do już działającego serwera. W `autobench`
rezerwowane są również nazwy YAML z numerami modeli, które mogą być później
uruchomione — więc niektóre nazwy liczbowe dostają sufiks nawet wtedy, gdy
faktycznie kolizja by nie wystąpiła. Pozostałe krótkie nazwy bez kolizji
pozostają dotychczasowe; przy kolizji późniejszy plik dostaje sufiks.
To rozróżnienie nazw w jednej liście, **nie** rezerwacja pliku ani gwarancja
różnych ścieżek na każdym systemie plików. Osobne przebiegi, istniejące pliki,
dowiązania i podmiany ścieżek nadal mogą powodować nadpisanie; używaj osobnego
prywatnego katalogu wyników dla każdego przebiegu.

Podprocesy `autobench` używają oddzielnych katalogów, więc w tym zakresie
identyczny sekundowy stempel nie powoduje kolizji ich plików. Ograniczenie to
nie obejmuje zbiorczych plików samego autobench ani innych niezależnych
przebiegów, które zapisują w tym samym katalogu.

Checkpoint i RunSpec są zapisywane przez osobny
plik tymczasowy dla każdej próby oraz `os.replace`. Równoczesne zapisy tej
samej ścieżki mogą się nadpisać: ostatni replace wygrywa, a sukces nie gwarantuje
trwałości ani tego, że inny proces później nie zastąpi pliku. Po gwałtownym
zakończeniu procesu pliki tymczasowe mogą zawierać pełne lub częściowe dane
wyniku, w tym informacje wrażliwe. Nie usuwaj ich, dopóki nie upewnisz się, że
żaden aktywny proces nie używa danego katalogu; nie są automatycznym mechanizmem
odzyskiwania danych. Na POSIX plik tymczasowy jest tworzony z trybem `0666`,
który podlega `umask` i regułom systemu; `os.replace` nie zachowuje uprawnień
poprzedniego pliku docelowego. Na przykład przy zwykłym umask `022` nowy plik
może mieć tryb `0644`, nawet jeśli zastąpił plik `0600`. Dostęp zależy także od
uprawnień katalogów, ACL i systemu plików. Przed przebiegiem świadomie ustaw
prywatny katalog i odpowiedni umask, a po zapisie sprawdź lokalne uprawnienia;
to nie jest gwarancja prywatności na każdej platformie.

Przy serialnym przerwaniu po trzecim kolejnym błędzie klasyfikowanym jako błąd
modelu (jeśli nie ustawiono kontynuacji) rekord wyzwalający próg nie trafia do
listy ani checkpointu. Zwrócone `states`, `model_errors` i `partial_abort` mogą
już opisywać przerwanie, podczas gdy ostatni checkpoint nadal odzwierciedla
wcześniejszy zapis. `ostatni_zapis_ok` oznacza sukces ostatniej **próby**, a nie
że checkpoint zawiera ostatnie zdarzenie. Przed wznowieniem lub interpretacją
przerwanego przebiegu porównaj te artefakty; brak rekordu nie dowodzi, że zadanie
nie było uruchomione. To ograniczenie nie opisuje wszystkich przyczyn przerwania.

`python tools/v3_audyt.py --output RAPORT.json --block 13` wykonuje ograniczoną
kontrolę niezmienników i zapisuje wynik pod wskazaną ścieżką. Tylko pierwsza linia
stdout jest JSON-em; dalej są linie tekstowe. Pole `ok` tej pierwszej linii jest
liczbą udanych kontroli, **nie** wartością logiczną: np. 5 nie znaczy sukcesu.
Bool `wszystkie_ok` podaje werdykt, podobnie jak główne pole `ok` w pliku;
kod wyjścia 0/1 oznacza odpowiednio przejście/niespełnienie sprawdzonych warunków,
a nieoczekiwany błąd może zakończyć program inaczej. Sześć udanych kontroli nie
dowodzi semantycznej czystości zadań ani nie jest pełnym gate. Audyt porównuje
kolejkę, znaczniki, pola nagłówka i statyczne klucze z bieżącymi modułami,
rejestrem i generatorem deklaracji. To nie jest niezależna walidacja semantyki,
nie uwierzytelnia repozytorium ani nie eliminuje wyścigów i podmiany przez
symlinki. Narzędzie odmawia zapisu (`exit 2`), jeśli podane `--output` jest
aktualnie tą samą ścieżką, symlinkiem lub hardlinkiem do kolejki, manifestu,
JSON/Python ocen trudności albo modułu zadania z bieżącego rejestru modułów.
Narzędzie dodatkowo chroni nazwę kopii `ocena_trudnosci.csv`, ale nie waliduje zawartości CSV.
Kontrola jest powtarzana przed zapisem, ale nadal nie zapobiega podmianie po
sprawdzeniu (TOCTOU), nie chroni wszystkich innych plików ani nie chroni przed
przekierowaniem stdout przez powłokę. Import repo wykonuje kod modułów.
Wybierz oddzielny plik raportu: inne istniejące pliki mogą zostać nadpisane,
a szczegóły mogą zawierać klucze zadań lub inne dane diagnostyczne.

`manifest/task-spec-v3.json` zawiera deklaratywny `TaskSpec` dla wszystkich
1786 zadań: 5 centralnych verifierów, 9 grup kompetencyjnych,
`interface_version`, `answer_schema` wyłącznie kształtu i `leakage_probe`.
Bezpośredni `StructuredVerifier.verify` nie jest walidatorem schematu kanału A:
nie wymaga `pewnosc`, toleruje nadmiarowe i powtórzone klucze JSON, a brak referencji lub pusta normalizacja
mogą w sztucznym specu tekstowym prowadzić do pozornie pozytywnego werdyktu.
Ścisła walidacja `run_channel_a` jest oddzielna, a `StructuredVerifier.verify`
nie zastępuje oceny swobodnej odpowiedzi B: ta używa legacy evaluatora.
W bieżącym rejestrze 52 strukturalne specy są liczbowe; ta kontrola nie dowodzi
poprawności dowolnych przyszłych speców ani semantycznej poprawności tasków.
Automatyczna deklaracja liczbowa zależy od aktualnego promptu: po dopisaniu
odpowiedzi i ponownym utworzeniu speca liczba może zniknąć z deklaracji,
a sonda jej nie wykryć. W aktualnej regule porównywania nie ma znaku liczby:
wartość ujemna i dodatnia mogą dać ten sam sygnał. Status `czysty` nie dowodzi
braku wycieku; z kolei obecność tej samej liczby nie dowodzi wycieku, bo może być daną wejściową.
Dla kształtu `liczba` surowa sonda dodatkowo podaje `zbieznosc_numeryczna`:
liczbę samodzielnych tokenów równych liczbie z metadanych evaluatora. Znak,
dziesiętne `.`/`,` i wykładnik są obsługiwane w wąskiej gramatyce; przecinek
oznacza separator dziesiętny. Sygnał nie dowodzi wycieku, nie rozumie negacji,
cytatów, danych wejściowych, słów ani wyrażeń i nie zmienia `czysty`. Porównanie
jest dokładne dla zinterpretowanych tokenów, bez tolerancji evaluatora;
przykładowo `x-42` i `- 42` mogą nie zostać rozpoznane jako −42. Brak
metadanych, nieobsługiwany typ, niefinitywna wartość lub limit tekstu/tokenu
dają `nieznany`, nie zero. Surowy sygnał trafia też do diagnostycznego pola
`channel_a_leakage` w nowo tworzonym rekordzie, także gdy licznik wynosi zero;
to zmiana formatu rekordu. Przy zerze pole w publicznym specu jest pomijane,
a przy dodatnim liczniku lub nieznanym stanie — publikowane; brak pola nie
dowodzi braku wycieku ani nawet wykonania skanowania. Sama liczba trafień może
ujawniać informacje, a nowe pole może zmienić publiczny RunSpec/spec_id.
Niezależne `execution_requirement` opisuje `always`, `if_cs_compile` albo
`none`; bramka wykonawcza zawsze sprawdza bieżący task, nie historyczny manifest.
`none` nie oznacza braku jakiejkolwiek interpretacji wejścia: przykładowo niektóre
zadania Logo uruchamiają ograniczony interpreter w procesie harnessu, a nie
w osobnym sandboxie. Limit instrukcji nie jest ogólnym limitem czasu ani pamięci;
nie należy traktować tego interpretera jako pełnej granicy bezpieczeństwa.
`run_logo` łapie `LogoError`, ale inne wyjątki mogą wyjść na zewnątrz, a wynik
`ok=true` nie gwarantuje skończonych współrzędnych. Na syntetycznej bardzo dużej
liczbie wystąpił `OverflowError`, który `_evaluate` zgłosił jako błąd infrastruktury.
Nowe pole zmienia identyfikator RunSpec względem wersji bez tego pola, co może
uniemożliwić wznowienie starszego przebiegu bez uzgodnionej migracji.
Pole `answerability_status=heuristic_unverified` oznacza, że `answerable`
nie jest zweryfikowanym werdyktem: 16 oczywistych błędów osądzono ręcznie,
pozostałe wymagają przeglądu. Verifier nie opiera oceny zadań legacy na tym
polu; ocena legacy wymaga jawnie skonfigurowanego adaptera:

```python
from localbench.v3.quality_bridge import quality_verifiers
from localbench.v3.spec import VerifierKind
verifier = quality_verifiers()[VerifierKind.EXEC]
# verifier.verify(spec, odpowiedz)  # brak adaptera zwraca infra, nie zero
```

Kalibracja panelowa jest **wyłączona**: `calibration_status=uncalibrated`,
`a_i=0.0`, `D_i=0.5`, `frozen_hash=uncalibrated`. Raport Δ + CI + MDE
uwzględnia remisy, opisuje brakujące pary i nie rankuje grup, gdy CI zawiera 0,
bootstrap jest zdegenerowany, grupa nieznana lub ma mniej niż 60 tasków.
CI grup stosuje Bonferroniego w rodzinie 9 grup (+ grupa nieznana); nie jest
korygowany między parami modeli. To nie gwarantuje nominalnego błędu rodzinnego:
w symulacji z dziewięcioma niezależnymi grupami n=60, 80% remisów i prawdziwą
Δ=0 obserwowano FWER 9,6% (1500 rodzin, błąd Monte Carlo 0,76 pp). To
syntetyczna kontrola, nie pomiar błędu rzeczywistych danych. Wiarygodność
przedziałów dla konkretnych danych nie została potwierdzona. Bootstrap losuje
pojedyncze pary zadań; zależność między zadaniami może zaniżyć niepewność i MDE,
a sama liczba par nie dowodzi ich niezależności. To ostrzeżenie nie dowodzi, że
określone zadania są zależne, ani nie zmienia dotychczasowej bramki rankingu.
MDE jest przybliżeniem z empirycznego błędu standardowego i założeń wzoru,
nie gwarancją rzeczywistej mocy 80%; zerowe MDE może oznaczać tylko brak
zaobserwowanej zmienności, a nie idealną czułość. Jedna replika nie pozwala
oszacować wariancji dekodowania. Nowe ostrzeżenie w JSON i Markdown nie zmienia
obliczeń ani bramki, a starsze parsery mogą wymagać dostosowania.
Opcjonalnie `python tools/audyt_stabilnosci_bootstrap.py PLIK.json MODEL_A MODEL_B`
porównuje na tych samych poprawnych parach ogólne CI dla seedów 0…N−1;
`--seedy` (2–20, domyślnie 8), `--repliki` (100–4000, domyślnie 1200).
Domyślny audyt używa seedów 0–7 i 1200 replik, więc nie odtwarza ogólnego
reportera (seed 17, 2400 replik); większy plan może wymagać mniejszego budżetu.
To tylko kontrola wrażliwości na skończone losowanie, nie potwierdza pokrycia,
mocy, niezależności ani przewagi i nie wybiera najkorzystniejszego seedu.
Nie zmienia rankingu. Ogranicza wejście do 20 MiB i obliczenie do 2 mln
losowanych indeksów; zbyt duże porównanie daje `niepelne_dane`/exit 2.
`ograniczony`/exit 0 to tylko wykonana diagnostyka, nie certyfikat. Wyjście
zawiera liczności i zakresy CI mogące ujawniać informacje; nie jest pełną
anonimizacją pliku wejściowego ani gwarancją bezpiecznego otwierania ścieżek.
Nazwy modeli i ścieżka są argumentami polecenia i mogą być widoczne w historii
powłoki/listach procesów; błędy składni polecenia zgłasza `argparse`. Audyt
wymaga, aby każdy wpis `models` miał niepustą nazwę oraz `quality.tasks` jako
listę, i odrzuca duplikaty nazw; jest pod tym względem ostrzejszy niż reporter.
Grupy w porównaniu ustala bieżący rejestr i mapowanie, a nie historyczny
RunSpec; zgodność z dawnym planem nie jest weryfikowana. W JSON i Markdown jest
to ostrzeżenie, nie zmiana obliczeń; starsi odbiorcy mogą je ignorować. Raport
opisuje również, czy deklarowane protokoły pary są różne, zgodne, nieznane lub
sprzeczne. Zgodne deklaracje nie dowodzą autentyczności ani tych samych warunków,
a ostrzeżenie **nie zmienia** dotychczasowej bramki `publishable`: nawet różne
protokoły mogą otrzymać `true`. Starsze zapisane `precomputed` bez tej diagnozy
są opisane jako nieznane. Nowe pole JSON i linia Markdown mogą wymagać zmian
parserów.
Dla >2 modeli wyraźnie wybierz parę *przed* analizą wyników, np.:

```bash
python -m localbench.cli report results/bench.json --compare-pair model_A model_B
# także: merge ... --compare-pair model_A model_B
```

Nie ma automatycznego wyboru pierwszych dwóch modeli. Historyczne pole JSON
`selekcja_po_wynikach=false` opisuje wyłącznie brak dodatkowego wyboru według
wielkości lub znaku score przez reporter na przekazanych poprawnych parach —
**nie dowodzi**, że plan, podzbiór zadań lub parę modeli wybrano przed obejrzeniem
wyników. Historia selekcji wejścia jest niezweryfikowana; stare klienty mogą
ignorować nowe ostrzeżenie. Braki i błędy powodują analizę wyłącznie kompletnych
par, co może obciążać wynik. Raport podaje też
przybliżone granice możliwych uzupełnień w **unii poprawnych rekordów**, przy
ograniczeniu score do 0–1 i znanych poziomach. To nie CI ani pełen plan: taski
brakujące u obu modeli są poza unią, a sprzeczne poziomy uniemożliwiają wyliczenie.
Granice są wyłącznie diagnostyczne. W JSON porównania `statistical_gate_passed`
opisuje dotychczasową bramkę liczbową; `publishable` jest `false`, a
`ranking_status` to `descriptive_only`. Nawet `merge_identity=verified` nie
potwierdza zgodności protokołu, warunków pomiaru ani pokrycia CI. Kolejność i
wskazania w tabelach podsumowania są opisowe, nie są werdyktem o przewadze.
JSON porównania
może zawierać do 10 surowych kluczy w `klucze_bez_zadania`, do 10 przykładów
w `parowanie.przyklady_roznych_poziomow` oraz do 10 wiadomości
`bledy_lookupu_grup`, które mogą obejmować klucze, domeny i tekst wyjątków.
Nazwy modeli również są jawne: traktuj ten JSON i starsze logi jako potencjalnie
dane wrażliwe; przed udostępnieniem świadomie sprawdź cały plik. To ostrzeżenie
nie jest mechanizmem redakcji. Domyślne CI dotyczy jednej repliki na zadanie i
nie obejmuje zmienności dekodowania. Eksperymentalny
`localbench.v3.replicate_reporter.ReplicateComparisonReporter` przyjmuje już
zebrane `replicas` (co najmniej dwie na task i model), jawny tryb `paired_id`
lub `independent`, i osobno raportuje bootstrap tasków oraz dekodowań. Warianty
losujące pojedyncze taski mogą zaniżać niepewność, gdy taski są zależne;
`decode-only` przyjmuje ustalone taski. W trybie `independent` odwrócenie
kolejności modeli przy tym samym seedzie może zmienić liczbowe końce przedziałów
ze skończonego Monte Carlo. Zgodność nie dowodzi poprawnego pokrycia; nie należy
wybierać `paired_id` bez uzasadnionego parowania pomiarów. W niektórych
modelach wariant task-i-decode może ponownie uwzględnić szum replik już widoczny
między średnimi tasków i dać zbyt szeroki przedział; kierunek błędu pokrycia
zależy od założeń i danych, nie należy automatycznie wybierać innego CI.
Reporter nie zbiera nowych danych ani nie publikuje głównego rankingu. W syntetycznej próbie
z trzema replikami wariant decode-only pokrył prawdę tylko w **88,1%**, więc
jego nominalnego 95% CI nie wolno interpretować jako potwierdzonego pokrycia.
Przy odmowie reporter podaje kategorię błędu bez klucza zadania, a nieoczekiwane
wyjątki są zastępowane ogólnym komunikatem. To zmienia tekst `powod` i nie jest
pełną redakcją: poprawny raport nadal zawiera nazwy modeli, a starsze logi i inne
pola mogą zawierać dane wrażliwe.

Kontrole v3 z checkoutu: `python tools/v3_migracja.py --check` porównuje
manifest bez zapisu, a `python tools/v3_audyt.py` sprawdza kontrakt bez danych
sesji. `--manifest` jawnie zapisuje odtworzony manifest. Historyczne tryby
`--status`, `--init`, `--dry-run` i `--run-block` wymagają katalogu operatora
(`--notes KATALOG` lub `LOCALBENCH_NOTES`); nie są częścią bramek.
`--dry-run` nie zapisuje plików
zadań ani stanu migracji; interpreter może tworzyć cache bytecode, a kod
importowany z niezaufanego repo może wykonywać dowolne operacje. Łączenie go
z `--init` lub `--manifest` jest odrzucane przed wykonaniem akcji.
Przy niezerowym cursorze `--init` wymaga identycznej kolejności bieżących i
wcześniej zapisanych ścieżek; przy niepoprawnym stanie albo braku poprzedniej
kolejki odmawia przed zapisem. To nie uwierzytelnienie plików ani transakcja:
awaria zapisu stanu może nastąpić po zapisaniu kolejki. `--run-block` nie jest
bramką zgody: nie sprawdza pola `status`, a gdy historyczny
`blok_deadline_epoch` już upłynął, przyjmuje nowe 45-minutowe okno zamiast
odmawiać startu. Operator musi sam ustalić właściwy termin i uprawnienie do
uruchomienia; zegar ścienny nie dowodzi aktywnej pracy.
Przed migracją weryfikowany jest typ i zakres kursora oraz podstawowy kształt
kolejki (m.in. brak duplikatów i ścieżek absolutnych/`..`) oraz jej zgodność
z bieżącą uporządkowaną listą modułów. To nie potwierdza historycznej listy ani
pochodzenia i nie chroni przed symlinkami. Migrator wymaga zaufanej kolejki i
katalogu oraz pojedynczego wywołania `Task` z jawnym niepustym kluczem tekstowym
w każdym pliku. Niejednoznaczny klucz,
niezgodna ścieżka TaskSpec lub uszkodzone znaczniki zatrzymują go przed zapisem
bieżącego pliku. Jeśli
znaczniki istnieją, muszą być pojedynczą parą oddzielnych komentarzy Pythona,
a nie tekstem w literałach czy komentarzem po kodzie. Wcześniejsze pliki bloku
mogły już zostać zapisane przy starym stanie kursora. Nie jest to transakcja
ani ochrona przed wyścigiem.
