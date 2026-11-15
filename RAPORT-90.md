# Raport #90 — P0: izolacja hosta fail-closed

Data: 2026-11-15 · wybór użytkownika po #89: **`izolacja`** — „Piaskownica musi
odmawiać bez prawdziwej izolacji (#71)".

Werdykt oceny zewnętrznej bez zmian: **continue, nie rewrite**. Nie zmieniono
treści, rubryk ani oceny żadnego z 1786 zadań; manifest
`ts-85e7b059969f` pozostaje zgodny.

## Co mówi ocena

> „**P0:** The advertised sandbox is not a dependable host-security boundary.
> `sandbox.py:251-258` executes Python directly as the current OS user when
> namespace isolation is unavailable."

> „A harmless probe created an audit-owned scratch sentinel outside the task
> directory. Candidate code read and modified that file; the runner returned
> `passed=True` and `safe=True`."

> „**Replace this boundary with a verified isolated worker. If isolation is
> unavailable, executable evaluation should refuse by default or require an
> explicitly unsafe mode.** A temporary cwd, Python `-I` and command-name
> filters are not sufficient."

> „Linux isolation was **inspected, not executed**." · „Native and mini-SWE
> subprocess paths also need one consistent isolation policy."

## Diagnoza: brama istniała, ale była martwa na Linuksie

Partia #71 zostawiła `_wymagaj_izolacji()` i `LOCALBENCH_UNSAFE_EXEC`, lecz
oba warunki w `run_python_sandboxed()` miały postać:

```python
if not _netns_available() and os.name != "posix" and _wymagaj_izolacji():
```

Na **Linuksie bez netns** `os.name == "posix"`, więc cały warunek był fałszywy
i kod kandydata uruchamiano bezpośrednio — dokładnie ta luka, którą ocena
nazwała P0. Ponadto:

* sonda sprawdzała tylko `connect_ex()` i puste `/home`, **nie weryfikowała
  prawdziwego pliku hosta** („inspected, not executed");
* `run_bash_sandboxed()`, `rpc_grader.run_rpc()`, `mini_swe.grade_repo()`,
  `native._run()`, `native_ext._run()`, `quality._run_cs()` i ewaluatory
  `git`/`js` w `tasks/_ext.py` nie miały **żadnej** bramy;
* `sandbox_status()` mówiło `safe: True` także wtedy, gdy izolacji nie było.

## Co zrobiono

### 1. Zweryfikowana izolacja, nie reklama

`_netns_probe()` zakłada teraz **prawdziwy plik-świadka** w katalogu pakietu
(poza katalogiem zadania), a z wnętrza klatki `unshare -rn -m` próbuje go
(1) przeczytać i (2) dopisać do niego. Po wyjściu rodzic czyta plik i wymaga,
by treść była identyczna z losowym nonce. Werdykt:

```
isolated=True, network_blocked=True, home_hidden=True,
host_sentinel_hidden=True, host_sentinel_intact=True
```

Jeśli projekt stoi w katalogu, którego klatka **nie maskuje** (np. `/app`
zamiast `/home/...`), świadek jest widoczny → sonda zawodzi → odmowa. Plik jest
usuwany w `finally`; test pilnuje, by nie zostały śmieci `lb-host-sentinel-*`.

### 2. JEDNA polityka, dziewięć ścieżek wykonawczych

`exec_policy()` rozstrzyga trzy tryby:

| tryb | kiedy | `exec_allowed` | `safe` |
|---|---|---:|---|
| `isolated` | sonda przeszła | ✔ | zgodnie z pomiarem |
| `refused` | brak zweryfikowanej izolacji | ✘ | `False` |
| `unsafe` | brak izolacji + `LOCALBENCH_UNSAFE_EXEC=1` | ✔ | **zawsze `False`** |

`require_host_isolation()` zwraca gotowy wynik odmowy
(`POMINIĘTO: INFRASTRUKTURA …`, `blocked=True`, `returncode=None`) i jest
wołana w: `sandbox.run_python_sandboxed` (obie gałęzie),
`run_bash_sandboxed`, `rpc_grader.run_rpc`, `mini_swe.grade_repo`,
`native._run`, `native_ext._run`, `quality._run_cs`, `_evaluate` (jeden punkt
dyspozycji dla całej warstwy jakości) oraz ewaluatorach `git`/`js`.
Kontrolkę `localbench sandbox` przeniesiono do **`sandbox_check.py`**, żeby
`cli.py` nie wróciło do rozmiaru sprzed podziału #88 (pierwsza wersja #90
miała 1405 linii i złamała test `cli.py < 1350`; po wydzieleniu: **1244**).
`quality._evaluate()` podnosi `LLMError("INFRASTRUKTURA: …")`, więc zadanie
**wypada z mianownika** jak brak kompilatora, zamiast dostać zero za „złą
odpowiedź". Ewaluatory wykonawcze o `kind == "text"` (bash/git/js) oznaczono
jawnym `requires_exec = True`, żeby brama nie zgadywała po nazwie modułu.

Odmowa następuje **przed** jakimkolwiek `subprocess` — test sprawdza, że plik,
który miał powstać w wyniku uruchomienia kodu, nie istnieje.

### 3. Kontrolka sprawdza politykę, nie obecność funkcji

`localbench sandbox` w trybie `refused` nie robi 7 ataków (z definicji by
przeszły) i nie udaje sukcesu. Weryfikuje, że **cztery** ścieżki odmówiły,
i wypisuje `brak izolacji hosta — ocena wykonawcza ZABLOKOWANA (fail-closed)`.
`tools/gates.sh` akceptuje ten komunikat jako poprawny wynik kroku 2.
W trybie `unsafe` kontrolka **kończy się rc=1** — `gates.sh` nie może być
zielony, gdy izolacja jest wyłączona.

W trybie `isolated` doszły dwa sprawdzenia: `plik-świadek hosta zweryfikowany`
oraz `fail-closed przy braku izolacji` (symulacja przez `bez_izolacji()` na
maszynie, która izolację ma). Łącznie 9 kontrolnych testów.

### 4. Przełącznki operatora (jawne, udokumentowane)

```
LOCALBENCH_UNSAFE_EXEC=1          # świadoma zgoda: kod bez izolacji, safe=False
LOCALBENCH_FORCE_NO_ISOLATION=1   # wymusza odmowę do audytu / CI / kontrprzykładów
```

`sandbox.bez_izolacji()` to kontekst testowy, który zmienia werdykt dla
**wszystkich** modułów naraz — dzięki temu kontrprzykłady nie omijają bramy
przez bezpośredni import `rpc_grader` czy `native`.

### 5. CI

`.github/workflows/ci.yml` dostał w `quick` i `full` krok diagnostyczny
wypisujący `exec_policy()`; tryb `unsafe` natychmiast przerywa job.
**Pełna bramka nadal wymaga zweryfikowanej izolacji hosta** — bez niej
`pytest` odrzuci testy wykonawcze. To zamierzone fail-closed, nie błąd CI.
Zdalny GitHub Actions nadal nie został uruchomiony (brak remote/`gh`).

## Kontrprzykłady (8 testów `#90`)

1. Sonda: wszystkie pięć dowodów izolacji, brak plików-śmieci, nowe pola
   `sandbox_status`, `require_host_isolation() is None`.
2. **Dokładny przypadek z oceny**: kandydat czyta i próbuje zmodyfikować plik
   poza katalogiem zadania; odczyt nie przechodzi, zapis nie zmienia treści,
   a wynik ma `isolated=True, safe=True`.
3. Stary warunek `os.name != "posix" and _wymagaj_izolacji` nie wrócił;
   dwie gałęzie korzystają z jednej bramy; stara nazwa `_wymagaj_izolacji`
   zachowana jako alias.
4. Wymuszony brak izolacji: 8 ścieżek (Python RPC, Python stdout, bash,
   `rpc_grader` bezpośrednio, `native`, `native_ext`, `mini_swe`,
   `_evaluate`) odmawia; żaden plik nie powstaje; po wyjściu z kontekstu
   izolacja wraca (cache nie jest zatruty).
5. `unsafe`: kod działa, ale `unsafe=True`, `isolated=False`, **`safe=False`**,
   `unsafe_note`; `cmd_sandbox` zwraca rc=1.
6. `run_quality()` bez izolacji: `kod-fizzbuzz` → `states["…"]="skipped"`,
   `infra_skips ≥ 1`, zadania tekstowe ocenione, kontrakt `RunSpec` (#86)
   nienaruszony.
7. `cmd_sandbox` w trybie `refused` (subprocess z wymuszeniem): rc=0,
   komunikat `ZABLOKOWANA`, brak fałszywego „wszystkie testy przeszły",
   `gates.sh` akceptuje frazę i nie włącza trybu `unsafe`.
8. Statyczna kontrola jednej polityki w 9 plikach + zakaz sklejania
   `os.name != "posix"` z bramą (`_limits_kwargs` nadal może go używać
   poprawnie — brak `RLIMIT` na Windows).

Dwa kontrprzykłady wyłapały błędy w nowym kodzie: `_odmowil()` w kontrolce
dostawał `str` z `run_bash_sandboxed` (zwraca krotkę), a statyczny zakaz
`os.name != "posix"` był zbyt szeroki i obejmował poprawne `_limits_kwargs()`.
Oba poprawione.

## Jawne ograniczenia

* **Nadal P0:** kontaminacja testów / hardkod oczekiwanych DANYCH (#85),
  kwarantanna 1489 zadań podatnych na zaprzeczenie, niezależnie audytowany
  core. #90 naprawia **granicę hosta**, nie ważność oceniania treści.
* Izolacja opiera się na `unshare -rn -m` + maskowaniu tmpfs katalogów
  systemowych. Nie jest to osobny kernel/VM: proces w klatce ma własne
  przestrzenie nazw, ale wciąż współdzieli jądro hosta. Sonda weryfikuje
  dokładnie to, co obiecujemy (brak dostępu do plików hosta i sieci).
* Pełna bramka na runnerze bez `unshare` nie przejdzie — wymagana jest
  izolacja albo jawna, **nieakceptowana przez CI** zgoda `UNSAFE`.
* `LOCALBENCH_UNSAFE_EXEC=1` nie czyni pomiaru bezpiecznym: wyniki mają
  `safe=False` i nie powinny być porównywane z przebiegami izolowanymi.

## Bramki

_Uzupełniane po finalnym przebiegu `tools/gates.sh`._
