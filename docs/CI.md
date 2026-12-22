# Bramki i CI

## Jedna komenda

```bash
bash tools/gates.sh                     # pełna bramka
bash tools/gates.sh --quick             # bez opcjonalnych toolchainów
bash tools/gates.sh --parallel=N        # jak --quick, ale pytest -n N --dist loadscope
bash tools/gates.sh --fast PLIK [PLIK...]  # pętla wewnętrzna, NIE jest przejściem bramki
GATES_KEEP_LOGS=1 bash tools/gates.sh   # zachowaj logi kroków (przy awarii robią się same)
```

### Ile to naprawdę trwa (pomiar, nie szacunek)

Zmierzone 2026-12-10 na WSL Debian, 4 rdzenie, 7,7 GB RAM, drzewo z `set_label`
`ts-af40bd735d71`:

| tryb | czas pytesta | wynik | przebieg |
|---|---|---|---|
| `--quick` (szeregowa) | 44:57 | 7640 passed, rc=0 | `20261209T221222Z` |
| `--quick` (szeregowa, po naprawie watchdogów) | 45:22 (2722,81 s) | **7650 passed, 248 skipped, rc=0** | `20261210T033055Z` |
| `--parallel=2` (pula 1 slot) | 35:54 (1,25×) | 7640 passed, rc=0 | `20261209T233901Z` |
| `--parallel=4` (pula 1 slot) | 27:19 (1,64×) | **rc=1** — 1 failed: brak wolnego slotu workera | `20261210T024628Z` |
| `--parallel=4` (pula 4 sloty) | **12:23 (743,26 s) = 3,67×** | **7672 passed, 249 skipped, 1 xfailed, rc=0** | `20261210T043341Z` |
| `--parallel=4` (pula 4 sloty) | 12:35 (755,97 s) | 7672 passed, 249 skipped, 1 xfailed, rc=0 | `20261210T044836Z` |
| `--parallel=4` (pula 4 sloty) | 12:12 (732,48 s) | 7672 passed, 249 skipped, 1 xfailed, rc=0 | `20261210T050200Z` |
| `--parallel=4` (pula 4 sloty, **domknięcie bazy**) | 11:50 (710,75 s) | **7675 passed, 249 skipped, 1 xfailed, rc=0** | `20261210T052523Z-parallel4-final` (commit `7bbf87f`) |
| `--parallel=4` (pula 4 sloty, **po pkt 2**) | 13:00 (780,91 s) | **7702 passed, 249 skipped, 1 xfailed, rc=0** | `20261210T135055Z` |
| `--parallel=4` (pula 4 sloty, **po pkt 3**) | 12:40 (760,95 s) | **7723 passed, 249 skipped, 1 xfailed, rc=0** | `20261210T153134Z` |
| `--parallel=4` (pula 4 sloty, **z PGlite od `npm ci`**) | 18:21 (1101,99 s) | **7844 passed, 128 skipped, 1 xfailed, rc=0** | `20261211T022650Z` |
| `--parallel=4` (ten sam drzewo, **powtórka**) | 16:48 (1008,95 s) | **7844 passed, 128 skipped, 1 xfailed, rc=0** | `20261211T025233Z` |
| **pełna bramka szeregowa** (`bash tools/gates.sh`, **bez** filtra markerów) | **1:02:35 (3755,75 s)** | **8024 passed, 134 skipped, 1 xfailed**; cała bramka **rc=1** (krok 6) | `20261211T092835Z` |

Trzy przebiegi z rzędu zielone — to warunek, który sam sobie postawiłem. Uwaga
o czystości: `20261210T044836Z` i `20261210T050200Z` nachodziły na moją
diagnostykę A/B (patrz zasada poniżej), więc ich **czasy są zawyżone**, a `rc`
znaczy tyle samo. Do przeliczeń używam wyłącznie `20261210T043341Z`.
| `--fast` (4 pliki, 55 testów) | 148 s | rc=0, ale nie jest przejściem bramki | — |

**Ostatni wiersz nie jest claimsem o tempie.** Bramka po pkt 2 ma 27 testów
więcej (`7675 → 7702`, `249 skipped` bez zmian), więc 780,91 s nie jest
porównywalne z 710,75 s tej samej maszyny i tego samego `-n 4` co do sekundy.
Przyrost jest policzony, nie odgadnięty: `git archive 7bbf87f` obok drzewa
roboczego, `pytest --collect-only` per plik — `+15` w dziewiętnastu już
istniejących plikach (najwięcej w `test_resume_sprzeczne_ref.py` 20→29,
`test_v3_blok13_runspec_wynik_audit.py` 44→48) i `+12` w nowym strażniku
`tests/test_runspec_pochodzenie_rejestru_nie_jest_tozsamoscia_zestawu.py`.
Żeby nie było pułapki z bazą: pierwsze podejście do tego liczenia wzięło
`HEAD` repozytorium WSL, które jest **przodkiem** (`8a3209a` z 4 grudnia, bez
dziewięciu lokalnych commitów) i dało fałszywe +52.

Bramka po pkt 3 (`7702 → 7723`) rośnie o 21 testów i to też jest liczba z logu,
nie rachunek: tyle dokładnie zbiera nowy strażnik
`tests/test_pokrycie_para_ocenione_i_zaplanowane.py` — `21 passed in 2,41 s`
(`~/pkt3check-20261210T151329Z.log`). Dwa przebiegi tego drzewa, 740,69 s i
760,95 s, mieszczą się w rozrzucie wcześniejszych (`710,75…780,91 s`), więc
`--parallel=4` nie jest tu żadną przestrogą co do czasu.

**Rozjazd `249 → 128 skipped` to nie zmiana doboru testów, tylko brak
zależności.** Wiersz
`20261211T022650Z` to ten sam zestaw i ta sama maszyna co `20261210T153134Z`,
ale od `npm ci` w `tools/pg` (`added 1 package in 10 s`) PGlite działa, więc
121 testów, które dotąd się POMINAŁY, zeszło do `passed`: `7723 → 7844` (+121)
i `249 → 128` (−121) — liczby dokładnie się znoszą. Cena jest realna: czas
pytesta `760,95 s → 1101,99 s`, bo te 121 testów po raz pierwszy wykonało
robotę. Powtórka na tym samym drzewie (`20261211T025233Z`) dała **identyczne
liczniki** — `7844 passed, 128 skipped, 1 xfailed` — w 1008,95 s, więc to
przesunięcie jest stabilne, a nie flake'iem; rozrzut dwóch przebiegów z
działającym PGlite to `1008,95…1101,99 s`.

Wniosek dla czytającego starsze logi: `249 skipped` nigdy nie było pokryciem,
było brakiem zależności — a porównywanie 1101,99 s z wcześniejszymi czasami
jest porównaniem dwóch różnych zbiorów pracy.

To jest również poprawka do tego pliku, nie tylko do logów: wcześniejszy akapit
w tej sekcji twierdził, że `--quick --parallel=4` **nie jest zmierzone**.
Nieprawda — parser `gates.sh` (`--parallel=*) QUICK=1`, linia 112) ustawia
`QUICK=1`, więc każdy wiersz `--parallel=4` w tabeli powyżej JUŻ był tą
kombinacją. Rzeczywiście nowe w `20261211T022650Z` jest tylko to, że PGlite
działa (`npm ci`), a wraz z nim 121 testów, które wcześniej się tylko pomijało.

Całość przebiegu **szeregowego `--quick`** to 2773 s ≈ 46 min (sam manifest w
kroku 4 liczy 13 s). Przeliczniki powyżej są zawsze względem szeregu na tym
samym drzewie.

**Pełna bramka szeregowa — pierwszy pomiar, nie szacunek.** Przebieg
`20261211T092835Z`, ta sama maszyna (WSL Debian, 4 rdzenie, 7,7 GB), drzewo
`6031c90` przeniesione przez `git archive HEAD` i sprawdzone co do bitu:
**4640 ścieżek, 0 różnych blobów** względem `HEAD` Windows; PGlite odtworzone
(`npm ci`). **Całość: 4276 s = 71 min 16 s, `rc=1`**, logi
`~/gate-logs/20261211T092835Z`:

| krok | to, co wypisał przebieg |
|---|---|
| 0 AST | OK — 4456 plików, błędów 0 |
| 1 `pytest tests -q` (bez filtra markerów) | **8024 passed, 134 skipped, 1 xfailed w 3755,75 s (1:02:35)** — zero failures |
| 2 sandbox | OK — „wszystkie testy izolacji przeszły" |
| 3 `localbench list --tasks` | OK — 1810 linii |
| 4 manifest CONTENT/RUBRIC/SET | `ts-af40bd735d71 8c7826f3aee6 f4803d0447af 1786 ZGODNY True` |
| 4b TaskSpec v3 | `{"zgodny": true, "task_count": 1786}` oraz `{"ok": 5, "checks": 5, "bledy": 0, "wszystkie_ok": true}` |
| 5 `validate_tasks.py` | Zadan 1786, zwalidowanych 1771, OK 1771, problemów 0, `INFRASTRUKTURA=15` |
| 6 `audit_answers.py` | **rc=1** — `zaprzeczenie_pct=93,35` (1403/1503 zadań nadal daje 1,0), `keyword_dump_mean=0,986` (999/1004 zadań ≥ 0,34); Zadan 1786, czystych 355, z problemami 1431, próbek 11894, `INFRASTRUKTURA=18` |

Trik, który wynika z tych liczb: pytest to **87,8%** całej bramki (3755,75 z
4276 s), a kroki 0, 2, 3, 4, 4b, 5 i 6 razem to tylko ~520 s. Cały rozmach
różnicy między `--quick --parallel=4` a pełnym szeregjem siedzi więc w jednym
kroku, a nie w „reszcie bramki". Sama część `toolchain` kosztuje ~1033 s
(3755,75 s bez filtra minus 2722,81 s `--quick` szeregowo) i jest zielona.

Dwa zastrzeżenia do tego wiersza, żeby nikt go nie przeczytał za dużo:

* **Suma liczników z linii końcowej NIE równa się „N tests collected" — i ma
  wyjaśnienie z nazwami plików.** Linia końcowa tamtego przebiegu daje
  8024 + 134 + 1 = **8159** pozycji, a `pytest tests -q --collect-only` na tym
  samym drzewie mówi **8147 tests collected** (`-m "not toolchain"` zostawia z
  tego 7961, odrzucając 186). Te **12** to nie zagadka, tylko dwanaście modułów
  pominiętych przy imporcie: `pytest tests --collect-only -rs` wypisuje je z
  nazwą i przyczyną, a wszystkie mają tę samą — `opcjonalny sterownik psycopg 3`.
  Są to `tests/test_2285_f0173_*` … `tests/test_2296_f0171_*`, po **jednym teście
  w module, razem 12 testów** (policzone `grep -c '^def test_'`). Skip na poziomie
  modułu liczy się do `skipped`, a nie do „items collected".
  Nagłówek bez `-q` pokazuje obie liczby naraz: na drzewie `f9780bd` brzmi
  **`collected 8158 items / 12 skipped`**, a arytmetyka domyka się co jednego
  testu: **8147** (`6031c90`, drzewo pomiaru bramki) + **10** (`653a0fb`, nowe
  testy `rdzen_lista`) + **1** (`f9780bd`, strażnik limitów) = **8158**.
  `-q --collect-only` ten dopisek „ / 12 skipped" pomija — właśnie dlatego pierwsze
  podejście skończyło się na „rozbieżności nie wyjaśniłem".
  Wnioskiem, nie pomiarem: `psycopg` nie występuje w `pyproject.toml` w ogóle,
  więc `pip install -e .` go nie instaluje i w CI te same 12 modułów też powinno
  być pomijane — nie mam przebiegu CI, żeby to potwierdzić.
  Praktyczna konsekwencja: **porównuj „items collected" z „items collected", a
  nie z sumą wyników**, i nie sumuj pozycji między drzewami — `249 → 128 skipped`
  (akapit wyżej) pokazuje, że liczby przeskakują między kategoriami razem z
  zależnościami.
* **Limit `timeout-minutes: 60` joba `full` jest tym pomiarem przekroczony.**
  4276 s > 3600 s. Wcześniejszy tekst w tym pliku twierdził, że Timeout niczego
  tam nie zaciera, bo „i tak kończy się na kroku 6" — to nieprawda: jeśli
  runner porównywalny z tą maszyną zabije job w 60 min, nie dojdzie ani do
  kroku 5, ani do 6, a jedyny sygnał, który ten job produkuje (czerwony
  `audit_answers.py`), zniknie jako `Timeout exceeded`. Dlatego sufit idzie do
  90 (pomiar × 1,26); porównania z `ubuntu-latest` nadal **nie mam** — patrz
  akapit o limitach poniżej.

**Historia jednego zakazu, który przestał obowiązywać.** Przez cały dzień
obowiązywała tu reguła „`--parallel=4` się nie nadaje", a jej podstawą była
odmowa zasobów piaskownicy, nie kod ani watchdogi:

```
localbench.client.LLMError: INFRASTRUKTURA: izolowany worker:
brak wolnego slotu workera przed limitem czasu
```

`test_1419_safe_script_uses_argument_and_handles_missing_directory` (i każdy
inny test oceniający przez worker izolowany) płacił o pulę jednego slotu, a w
teście brak slotu **nie jest** `skip`, tylko czerwoną asercją. Równoległość
zamieniała więc niedobór zasobów w fałszywy alarm bramki — i to była słuszna
przyczyna, żeby `-n 4` wyłączyć.

Zakaz został zniesiony dopiero wtedy, gdy usunięto jego przyczynę, a nie gdy
udało się ją przeklamać: pula robotów jest teraz skalowana jawnie
(`LOCALBENCH_WORKER_SLOTS`, sekcja niżej), a `--parallel=N` ustawia ją razem z
liczbą workerów. **Zakaz w mocy pozostaje dla każdej innej kombinacji**: jeśli
liczba workerów i pula slotów rozejdą się w którąkolwiek stronę, bramka znowu
będzie czerwona z powodu zasobów, nie kodu.

Wiersze mają różne drzewa i to ma znaczenie: `--quick` z 9 grudnia,
`--parallel=2` i pierwsze `--parallel=4` zmierzono **przed** naprawą watchdogów
podprocesów (skali `zegar()` jeszcze nie było), ostatnią szeregową **po** niej.
Bramka kłamie, jeśli miesza takie liczby w jedno „przyspieszyliśmy o X", bo
równoległość zmienia tu też limit czasu dziecka. Stąd kolumna z identyfikatorem
przebiegu: bez niej nie da się powtórzyć liczby ani sprawdzić, co było drzewem.

Poprzednia tabela w tym pliku i nagłówek `gates.sh` obiecywały „~10–12 min" dla
`--quick`. Liczba nie miała pomiaru, a konsekwencja jest konkretna: job `quick`
w `.github/workflows/ci.yml` miał **`timeout-minutes: 30`**, czyli GitHub zabijał
go niezależnie od tego, czy kod jest sprawny. Obejście przez `--parallel=4` jest
wykluczone (powyżej), a `--parallel=2` daje 1,25× — nadal za wolno na 30 minut.
**Decyzja podjęta: limit `quick` idzie do 75** (pomiar × 1,6), a nie do 60, bo
46 min to pomiar na maszynie z czterema rdzeniami i szybkim dyskiem lokalnym.
Zmiana jest w `.github/workflows/ci.yml` z komentarzem pokazującym ten pomiar.

`tools/gates.sh` jest **jedyną** bramką. Nie dokładaj własnych skryptów CI
odpalających `validate_tasks.py` i `audit_answers.py` obok niej. Krok AST
(`localbench/`, `tests/`, aktywne `tools/`) wykonuje się przed wszystkim —
składnia się nie parsuje, nie ma bramki.

### Szeregowe kroki bramki

Ciężkie kroki biegną szeregowo, żeby przeciążenie CPU nie powodowało
fałszywych timeoutów (m.in. PGlite). Nie uruchamiaj kroków bramki w tle.

### Równoległość wewnątrz pytest

To osobna decyzja niż współbieżne uruchamianie kroków bramki. Tryb włączają
`tools/gates.sh --parallel=N`; mierzonym ustawieniem jest **`--parallel=4`**, a
tabela i historia są w sekcji „Ile to naprawdę trwa". Cztery zielone przebiegi z
rzędu są zdane (`20261210T043341Z`, `044836Z`, `050200Z`, `052523Z`), więc tryb
jest udowodniony na całej selekcji.

**Co to znaczy dla CI po podjęciu decyzji.** Job `quick` wywołuje
`bash tools/gates.sh --quick --parallel=4` (decyzja człowieka z 2026-12-10), a
`full` **nadal jest szeregowy**. Suwak równoległości nie jest zmianą tylko
tempa: `gates.sh` eksportuje `LOCALBENCH_WORKER_SLOTS=N`, więc `RLIMIT_NPROC`
robota idzie z 64 do `64 × N`, od `SCHEMA_VERSION = 3` dopisuje to do `scoring`
`worker_slots` i `worker_nproc`, a więc artefakt z `--parallel=4` ma **inny
`spec_id`** niż artefakt szeregowy. Nie wolno więc porównywać `spec_id` z CI z
`spec_id` z bramki szeregowej i nie wolno nazywać tego rozjazdu przypadkiem.
Czego nadal **nie** mierzyliśmy: `--quick --parallel=4` ani na tym WSL, ani na
`ubuntu-latest` — limit 75 min jest wnioskiem z dwóch zmierzonych liczb, nie
wynikiem przebiegu (szczegóły w sekcji „GitHub Actions").
Warunek, od którego ten tryb
przestał być czerwony: pula slotów workera izolowanego musi iść w parze z liczbą
workerów (skrypt eksportuje `LOCALBENCH_WORKER_SLOTS=N`), a przyczyna leży w
sekcji „Jeden zamek…".

Zasady, które nie zależą od pomiaru:

* nie ustawiaj `-n auto` globalnie — przy większej liczbie rdzeni niż zbadana
  (4) suwak slotów też by rósł, a jego budżet jest sprawdzany dopiero przy
  starcie robota;
* `--dist loadscope`, nie `load` (rozbija pary setup/test i sadza dwa taskery na
  jednym pliku) i nie `loadgroup` (kolekcja skupia się w jednym workerze);
* na porównanie trybów użyj niezmienionego drzewa, tej samej selekcji i osobnych
  katalogów tymczasowych; porównuj rezultaty konkretnych testów, nie tylko liczbę
  zielonych;
* **nie odpalaj dwóch przebiegów na tej samej maszynie, jeśli mierzysz czas.**
  Straciłem w ten sposób dwie próbki: diagnostyka A/B uruchomiona w trakcie
  serii bramek unieważniła pomiary obu, choć ich `rc` nadal znaczy tyle samo.
* wynik wybranego podzbioru nie zastępuje pełnej bramki; regresja na 12
  workerach: [stan wdrożenia v3](wdrozenie-v3.md#weryfikacja).

### Jeden zamek, dwa objawienia i dwie odrzucone hipotezy po drodze

Warto to czytać jako historię pomiaru, bo każdy etap „oczywistej" przyczyny
okazał się nieprawdą i każdy kosztował inny błąd w raporcie.

**Objaw 1: `-n 4` jest czerwone.** Przyczyna udowodniona bezpośrednio:
`isolated_worker._reserve_slot()` trzymał **jeden** plik blokady na UID hosta
(`/tmp/localbench-worker-slots-<uid>/slot-0`, `fcntl.flock` LOCK_EX, odpytywanie
co 25 ms, limit czekania 60 s). Celowo, bo `RLIMIT_NPROC=64` jest rozliczany na
realne UID, nie na proces. Przy `-n 4` ktoś przekracza 60 s, a
`WorkerUnavailable` w teście jest czerwoną asercją, nie pominięciem:

```
localbench.client.LLMError: INFRASTRUKTURA: izolowany worker:
brak wolnego slotu workera przed limitem czasu
```

Dowód: traceback `test_1419_safe_script_uses_argument_and_handles_missing_directory`
(`~/gate-logs/20261210T024628Z/pytest.out`) — 100,59 s w profilu, w przeważającej
części na czekaniu. To jedyna odmowa całego przebiegu.

**Objaw 2: `-n 4` jest wolniejsze dla najdroższych testów.** Tu pierwsza
odpowiedź brzmiała „stoją w kolejce po zamek". Odpowiedź była odrzucona przez
profil: `test_0762` wykonuje ~14 000 wywołań `quality._evaluate` w 97 s, czyli
~7 ms na ewaluację — rund-trip przez robota to sekundy. Wtedy postawiłem drugą
hipotezę: **podsterowanie CPU**.

**Obie hipotezy były niepełne i druga jest fałszywa.** Po skalowaniu puli slotów
(`LOCALBENCH_WORKER_SLOTS`, niżej) te same cztery rdzenie i te same testy dają
czasy szeregowe. Skoro zmieniła się tylko pula zamków, a nie liczba rdzeni,
spowolnienie nie mogło brać się z CPU:

| test | szereg | `-n 4`, 1 zamek | `-n 4`, 4 zamki |
|---|---|---|---|
| `test_0762_zaden_wzorzec_nie_dostaje_punktu_za_smiec` | 97,33 s | 485,17 s | 96,50 s |
| `test_0759_odmowa_nie_zbiera_punktow_czastkowych` | 41,36 s | 201,21 s | 41,45 s |
| `test_0857_wzorzec_regex_dopasowujacy_pustke_nie_zbiera_punktow` | 129,47 s | 468,30 s | 128,77 s |
| `test_0760_wymagania_nie_placa_za_nieobecnosc` | 58,09 s | 221,36 s | 59,07 s |
| `test_0856_numery_punktow_listy_nie_sa_odpowiedzia` | 126,68 s | 309,29 s | 132,21 s |
| `test_0821_smiec_nie_przepycha_wielu_zadan_przez_prog` | 82,94 s | 189,73 s | 84,59 s |
| **razem** | **535,87 s** | **1875,06 s** (3,5× wolniej) | **542,59 s** (1,01×) |

Wnioskowanie, które tu zawiodło, warte zanotowania: z faktu „większość ewaluacji
liczy 7 ms" wyciągnąłem „żadna nie idzie przez workera". To nie wynika — mniejszość
wykonań przez robota i tak może dominować czas, jeśli reszta liczy milisekundy.
**Mechanizm zmierzony osobno.** Sonda patchująca `isolated_worker.spawn` i
`sandbox.worker_run` liczy, ile wykonań pełnego przelotu rejestru naprawdę idzie
przez robota (drzewo `ec6001b`, jeden proces, bez xdist):

```
wywolan _evaluate: 1786
przez robota izolowanego: 20 (1.12%)
czas spawan: 7.77 s        czas calosci: 9.2 s
```

To zamyka sprawę i pokazuje, gdzie rozumowanie zawiodło po raz drugi: **1,12%
wywołań zajmuje 84% czasu**. Czysty rachunek w procesie to ~0,8 ms na ewaluację,
rund-trip przez workera ~390 ms. `test_0762` robi osiem takich przelotów, czyli
~160 wykonań robota na ~62 s z 97 s — i to jest dokładnie ta liczba, która
czekała w kolejce po jeden zamek, gdy workery były cztery. Z tego samego powodu
memoizacja ma sens wyłącznie na **wykonaniu robota**, nie na `quality._evaluate`:
to pierwsze jest drogie i powtarzalne, to drugie jest tanie.

#### Co zmieniło skalowanie puli slotów (2026-12-10)

`LOCALBENCH_WORKER_SLOTS=N` (domyślnie **1**, czyli zachowanie bez zmian) daje N
zamków zamiast jednego, a `RLIMIT_NPROC` robota wynosi `64 × N`. Trzeba to
nazwać po imieniu: **limit jednego robota też rośnie do `64 × N`**, nie pozostaje
64. `RLIMIT_NPROC` jest rozliczany na całe UID, więc kernel sprawdza liczbę
zadań UID z limitem tego procesu, który wykonuje `fork` — bez osobnej
przestrzeni nazw użytkownika nie da się wydzielić N prywatnych pul po 64.
Zagwarantowane jest więc `UID ≤ 64 × N`, a pojedynczy robot może zużyć cały
ten budżet. Przy wartości domyślnej `64 × 1` limit robota i limit UID były tą
samą liczbą — to właśnie znika razem z suwakiem.

Skoro to realne poluzowanie izolacji, towarzyszą mu cztery warunki:

* start odmawia, jeśli `64 × N` przekracza znany budżet (`RLIMIT_NPROC` hard
  tego procesu albo `pids.max` cgroup). Na badanej maszynie: `31 516` i
  `pids.max = max`, więc 4 sloty (256) mają zapas ~120-krotny;
* przy `N = 1` budżet nie jest nawet badany — domyślne drzewo nie może zależeć
  od tego, czy host eksponuje `pids.max`;
* tożsamość RunSpecu dostaje `worker_slots` i `worker_nproc` **tylko gdy N ≠ 1**.
  Przy wartości domyślnej nie dopisuje się nic, bo samo wprowadzenie suwaka
  unieważniłoby każdy zapisany `spec_id` i replay, choć nikt nie zmienił
  zachowania. Suwak włączony → tożsamość idzie w górę.
* robot `single_cpu` jest przypinany do CPU o indeksie numeru slotu, a nie
  zawsze do pierwszego: bez tego N robotów bash stałoby w kolejce na jednym
  rdzeniu. `nproc` nadal wynosi 1, więc semantyka zadań o liczbie rdzeni się
  nie zmienia (pilnuje tego `test_bash_worker_bounds_cpu_visibility_…`).

`tools/gates.sh --parallel=N` eksportuje `LOCALBENCH_WORKER_SLOTS=N`. Powiązanie
jest wymuszone: osobna regulacja tych dwóch liczb to albo kolejka i `EAGAIN`
w środku oceny, albo dawka wątków bezużytecznie większa niż zapotrzebowanie.

**Na czym teraz polega sufit.** Skalowalne sloty nie dodają rdzeni, więc więcej
niż liczba rdzeni nie będzie. Rachunek ze zmierzonych przebiegów: praca
szeregowa `2722,81 s`, przy czterech workerach ideał to `680,7 s` ściany, a
zmierzone `743,26 s` daje **92% wydajności ideału**. Równoległość jest więc tu
prawie darmowa i **nie ma z czego wycisnąć więcej niż ~8%** dalszym skalowaniem.
Dalsze skracanie bramki to już nie równoległość, tylko **mniej pracy**.

Największa pojedyncza porcja tej pracy: siedem testów przelatających cały rejestr
przez śmieciowe odpowiedzi (`test_0755/0759/0760/0762/0821/0856/0857`) to
`585,60 s` z `2722,81 s`, czyli 21,5% czasu zbiorczego (49,73 + 41,36 + 58,09 +
97,33 + 82,94 + 126,68 + 129,47 — wszystkie siedem pozycje są w profilu
przebiegu `20261210T033055Z`). Wspólne obliczenia
(memoizacja per `klucz zadania + tekst odpowiedzi`) są jedynym kierunkiem, który
nie dotyka izolacji. Gdyby zadziałały idealnie: `2722,81 − 585,60 = 2137,21 s`
pracy, `/4` workerów `= 534,3 s`, przy tej samej sprawności 91,6% `≈ 583 s`
ściany, czyli **~9:43 zamiast 12:23**. To arytmetyka na rozkładzie zmierzonym,
**nie pomiar** — nie wiemy, ile z tych 585,60 s to praca faktycznie powtarzalna.
**Memoizacja nie została zrobiona i wymaga decyzji**, bo cache w module testowym
potrafi zamaskować zmianę zachowania gradery, a to jest dokładnie ta zmienna,
którą ten rejestr ma pilnować.

### `--parallel=N`: dlaczego `loadscope` i dlaczego watchdog musi rosnąć

`tools/gates.sh --parallel=N` dokłada do kroku pytest `pytest -n N --dist
loadscope`. Wybór dystrybucji nie jest ozdobny:

* `load` rozbija moduł między workerów, a część testów ma spójność *wewnątrz*
  modułu (np. `test_0944_*` celowo rozgrzewa snapshot manifestu przed podmianą
  `_evaluate`) — rozbity moduł to flake, nie regresja;
* `loadgroup` respektuje `@pytest.mark.xdist_group`, ale oznaczenie ma 5 plików
  na ~700, więc reszta i tak byłaby rzucana losowo. Oba przypadki z
  `xdist_group` (`test_parallel_grading.py`, `test_1497_*`) mają dodatkowo
  `toolchain`, czyli **nie wchodzą do `--quick`** — tam, gdzie działa
  `--parallel`, ryzyko depczących sobie wątków graderek po prostu nie występuje;
* `loadscope` trzyma plik na jednym workerzu: kolejność wewnątrz pliku zostaje,
  równoległość idzie między plikami.

Skalowanie watchdoga to nie upiększenie, tylko warunek poprawności. Pierwszy
przebieg `-n 4` odmówił jednym testem i nie był to błąd produktu:

```
tests/test_resume_sprzeczne_ref.py::test_brak_opcjonalnych_pol_i_roznice_sciezek…
subprocess.TimeoutExpired   (watchdog 30 s)
```

Pomiar tego samego podprocesu (`python -m localbench resume`) poza pytest:
11,8–13,0 s bez obciążenia, 16,2–18,6 s gdy cztery rdzenie zaprzątnięte pętlimi,
> 30 s przy czterech workerach startujących jednocześnie. Stałe 30 s dawało
margin 2,3× na operację kosztującą ~12 s, a przy `-n 4` startuje czternaście
takich interpreterów naraz. Stąd `tests/proc_zegar.py`: `zegar(30)` zwraca 30
poza xdistem (szeregowa bramka nie zmienia się o sekundę) i `30 × liczba
workerów` pod xdistem. Przeskalowano 47 wywołań w 32 plikach — tylko tych,
gdzie dzieckiem jest `sys.executable` odpalający `localbench`/`tools/`; snippety
`-c '…'` (~0,3 s) zostały przy swoim limicie. Regresję pilnuje
`tests/test_proc_zegar.py`, w tym inwarianta AST: dziecko płacące ~12 s nie może
mieć `timeout=<literal>`.

Skuteczność tej naprawy jest zmierzona, ale **tylko na podzbiorze**: trzy
przebiegi `-n 4 --dist loadscope` na zbiorze `test_resume_sprzeczne_ref` +
`test_stream_blad_sse_charakterystyka` + `test_result_reader_brak_models` +
`test_proc_zegar` dały 136 passed, 1 skipped, 0 failed za każdym razem. Pełna
selekcja na `-n 4` nadal odmawia — z innego powodu (sloty izolowanego workera).

**Wersje.** `pyproject.toml` ma extra `parallel-test = ["pytest>=8.4,<9.2",
"pytest-xdist==3.8.0"]`, bo xdist 3.8 na pytest 9.2 po cichu ignoruje
`xdist_group`. Zmierzone wyżej `--parallel` zrobiono na **pytest 9.2.0 +
xdist 3.8.0**, czyli poza tym extra. Dla `--quick` jest to obojętne (żaden test
z `xdist_group` tam nie biega), ale przed użyciem `--parallel` w CI należy
zainstalować `pip install -e '.[parallel-test]'` i powtórzyć pomiar — nie wolno
przenosić wyniku z jednej kombinacji wersji na drugą.

`tests/test_parallel_grading.py` sprawdza rzeczywiste oceny RPC, Bash i SQLite
przy `--jobs` niezależnie od trybu pytest. Na WSL zacznij od `pytest -n 2
--dist loadgroup tests/test_parallel_grading.py
tests/test_1497_parallel_evaluations_are_independent.py`. `loadgroup` rozdziela
w czasie dwie próby z ośmioma wątkami każda, bez zmniejszania współbieżności
wewnątrz żadnej z nich. Pozostałe testy mogą nadal biec na różnych procesach
pytest. Wymaga to `pytest-xdist`, nie włącza `UNSAFE` ani nie zastępuje pełnej
bramki. Zainstaluj `pip install -e '.[parallel-test]'`: przy `pytest` 9.2 i
`pytest-xdist` 3.8.0 `loadgroup` ignoruje oznaczenia, mimo że pytest nie zgłasza
błędu. W logu `-vv` oba przypadki powinny wskazywać ten sam proces `gwN` i
mieć sufiks `@isolated_grader_thread_pressure`.

W badanym WSL kontrolny proces bez Localbench trafiał na limit tworzenia
wątków przy 14 zadaniach UID widocznych w `/proc` z limitem 48, a przy 30
z limitem 64. Sam widoczny licznik nie wystarcza do ustalenia wolnego budżetu
UID. Dwa testy uruchomione razem przez `--dist loadfile` wywołały EAGAIN i
przekroczenie czasu oczekiwania na slot. Nie podnoś limitów izolacji ani nie
traktuj awarii środowiska jako zaledwie słabszej odpowiedzi modelu.

Jeśli dystrybucja dostarcza `/usr/bin/gnusort` obok domyślnego `sort`, wywołania
`sort` w izolowanych fixture'ach Bash używają jego dowiązania w prywatnym
rootfs. To ogranicza zużycie wątków w potokach z dwoma sortowaniami bez zmian
w `PATH` hosta, limicie `RLIMIT_NPROC` czy montowaniach hosta.

W pierwszej celowanej próbie `-n 4 --dist loadgroup` wzorzec `gh-znajdz-konfiguracje`
zakończył się kodem 254 po jednym z dwóch żądań (31 zaliczonych, 1 niezaliczony,
1 pominięty). Kontrolowane obciążenie odtworzyło `fork: Resource temporarily
unavailable`. Broker zastępuje teraz proces powłoki skryptem, a proces stuba
przez `jq`, zamiast utrzymywać oba procesy przez czas ich pracy. Funkcja Bash
`gh` nie wymaga pliku wykonywalnego w katalogu roboczym ani wpisu brokera w PATH.
Błąd startu workera pozostaje typowany; broker odrzuca stderr już przy starcie,
żeby nie trafił do raportu, nawet przed potwierdzeniem gotowości. Strumień z
`jq` zachowuje końce linii fixture (również CRLF). Limit workera i zasady
izolacji się nie zmieniły.
Wersja pośrednia zaliczyła 36 testów na czterech procesach, w tym test
współbieżności `gh`; jeden test pominięto z powodu braku Kotlina. Recenzja
tej wersji wykazała dodatkowe przypadki brzegowe (zamknięte stdin, PATH
i wykonywalność plików roboczych), objęte teraz osobnymi regresjami.
Po zmianach z recenzji próba `-n 4 --dist loadgroup` dała 38 zaliczonych,
1 pominięty i 1 niezaliczony. Regresje brzegowe przeszły, lecz równoległa
ocena wzorca `gh` wciąż zakończyła się błędem (kod 1, po jednym poprawnym
żądaniu z dwóch dla każdej fixture). Sam ten log nie potwierdza przyczyny.
Po ostatniej zmianie obsługi stderr na dwóch procesach przeszło 76 testów
brokera i powiązanych rubryk, bez pominięć. Oba manifesty są zgodne, a trzy
odtworzenia pilotażu są identyczne bajtowo z zapisanymi raportami.

Weryfikacja w izolowanym WSL (`pytest` 8.4.2, `pytest-xdist` 3.8.0,
`-n 2 --dist loadgroup`): 826 zaliczonych, 1 pominięty z powodu braku Kotlina.
Zachowano 818 przypadków z wcześniejszego przebiegu `-n 4 --dist loadfile`
(812 zaliczonych, 5 niezaliczonych, 1 pominięty) i dodano 9 regresji dotyczących
RPC, Bash i przerwania pracy.
Po poprawce brokera na Windows: 42 zaliczone, 2 pominięte (brak zweryfikowanego
workera), 9 odfiltrowanych.
Nie jest to wynik pełnej bramki ani potwierdzenie całej selekcji przy `-n 4`.

## Co sprawdza

| krok | pełna | `--quick` | oczekiwany wynik |
|---|---|---|---|
| AST `localbench/`, `tests/`, aktywne `tools/` | ✔ | ✔ | 0 błędów |
| `pytest` | `tests -q` | `-m "not toolchain" -q` (`--durations=25`, `--parallel=N` dodaje `-n N --dist loadscope`) | rc=0 |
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

### Logi przebiegu

Kroki piszą do katalogu tymczasowego. Od tej zmiany log **przeżywa** przebieg,
jeżeli cokolwiek odmówiło — `cleanup()` kopiuje go do
`${GATES_LOG_DIR:-$HOME/gate-logs}/<timestamp>/` i wypisuje ścieżkę. Wcześniej
`rm -rf $TMP` biegł także przy porażce (chyba że `GATES_KEEP_LOGS=1`),
czyli dokładnie wtedy, gdy dowód jest potrzebny: pierwszy `-n 4` miał jedną
odmowę i zero informacji o niej, bo krok pytest wypisywał tylko `tail -12`, a
tymi dwunastoma liniami był blok `slowest N durations`. Ślad tracebacku ginął.
Teraz krok pytest wypisa całą sekcję `FAILURES`, a duracje osobno.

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

> **Opis historyczny.** Workflow usunięto w `2983aad`, a później także testy, które go
> sprawdzały (w tym strażnika limitów czasu). `tests/test_0970_*` sprawdza już tylko
> instalację pakietu.

`.github/workflows/ci.yml` — trzy joby (`on: push`, `pull_request`, `workflow_dispatch`):

| job | co robi | zależy od |
|---|---|---|
| `quick` | `pip install -e .` (jawnie `setuptools>=68`) + `pytest-xdist==3.8.0`, asercja `pyproject.toml`, `pytest --collect-only`, `localbench --help`, krok `exec_policy()` (przerywa przy `unsafe`/`LOCALBENCH_UNSAFE_EXEC`), `bash tools/gates.sh --quick --parallel=4` | — |
| `packaging` | `pip install -e .`, import `localbench.tasks` z `/tmp` (poza repo) — wymagane `TASKS == 1786`, `SCHEMA_VERSION == 3` oraz rozdzielenie `scoring.plan_*` od `registry.*` na zbudowanym RunSpecie, brak `localbench/tasks.py` | — |
| `full` | `npm ci` w `tools/pg` (PGlite), krok `exec_policy()`, `bash tools/gates.sh` z `GATES_KEEP_LOGS=1`, przy awarii upload `gates.log` (7 dni) | `quick`, `packaging` |

`concurrency: cancel-in-progress` na gałęzi. Runner: `ubuntu-latest`, Python 3.13,
Node 20 (tylko `full`). `tools/pg/node_modules` oraz pobierane lokalnie toolchainy (`tools/kotlinc/`,
`tools/jdk/`, `tools/node/`, `tools/mingw64/`) są w `.gitignore`; bez `npm ci`
zadania `postgres` zgłaszają `INFRASTRUKTURA` i `validate_tasks.py` spada
poniżej 1786/1786 — to brak zależności, nie regresja kodu.

**Limity czasu jobów.** `quick` miał `timeout-minutes: 30`, podczas gdy mierzone
`--quick` to ~46 min — taki job nie mógł przejść niezależnie od stanu kodu
(`Timeout exceeded` bez przyczyny w zmianie). Podniesiony do 75 (pomiar × 1,6).
`full` miał 60 **bez pomiaru** i ten pomiar przyszedł 2026-12-11: pełna bramka
szeregowo to **4276 s = 71 min 16 s** (`20261211T092835Z`), czyli limit był za
niski o ~12 min. Poprzednie uzasadnienie („ten job i tak kończy się na kroku 6,
więc Timeout niczego nie zaciera") było błędne w swoją szkodę: zabity w 60 min
job nie dochodzi do kroku 6, więc tracimy jedyny sygnał, jaki `full` daje.
Sufit idzie do **90** z komentarzem pokazującym pomiar.

Zastrzeżenie do „kończy się na kroku 6": `full` uruchamia `pytest tests -q` **bez**
filtra markerów, którego używają `--quick` i `--parallel` (`-m "not toolchain"`),
więc w jego kroku 1 liczą się także testy oznaczone `toolchain`. 2026-12-10
znalazłem tam dwa przypadki czerwone na maszynie pomiarowej i obie przyczyny
są zamknięte 2026-12-11:

* `test_1230_0194_duplicate_client_names_group_by_client` — nie defekt kodu,
  tylko brakującego kroku ustawienia: `npm ci` w `tools/pg` (job `full` robi to
  własnym krokiem, lokalnie nikt go nie wykonał). Po `added 1 package in 10s`:
  `1 passed in 12,21s`. Poprawna droga lokalna to
  `python tools/przygotuj_narzedzia.py --tylko pglite` (ten sam `npm ci`, ale z
  `--ignore-scripts`, patrz `tools/przygotuj_narzedzia.py:305-323`); mój pomiar
  użył `npm ci --no-audit --no-fund` bez tej flagi, więc gdyby zależność miała
  skrypt instalacyjny, to by się wykonał — wyszło `added 1 package in 10 s` i
  zielony test, a ilu dokładnie skryptów to dotyczy, nie jest zmierzone.
* `test_0607_reference_answers_score_high` — test fabrykował mierzoną odpowiedź.
  Dobór ogrodzenia robił `.get(task.kind, "python")`, więc „nie wiem" i „to
  proza" znaczyły to samo: ` ```python ` trafiało do **1648** odpowiedzi w
  rejestrze (`text` 1635, `ts` 7, `json` 3, `tf` 3 — census prosto z `TASKS`,
  log `~/0607fix-20261211T021315Z.log`). Pomiar parami, każdy rozjazd raz
  z ogrodzeniem i raz bez (`~/triage0607-20261211T020857Z.log`): 11 rozjazdów,
  wszystkie `kind="text"`, każdy bez ogrodzenia `1,00` (10 razy `0,00 → 1,00`,
  `xml-h-namespaces` `0,75 → 1,00`). **Prawdziwej rozjezdności wzorca nie ma
  ani jednej.** Po poprawce `1 passed in 157,11s`.

W partii były jeszcze 15 pozycji `INFRA` (java/kotlin) — to brak toolchainu na
tej maszynie, a nie wynik; test sam je pomija.

Zmierzoną całością, a nie rachunkiem: `-m "toolchain"` → **`179 passed,
19 skipped, 7961 deselected in 439,06 s`, rc=0**
(`~/0607fix-20261211T021315Z.log`), a **krok 1 pełnej bramki na pełnym zbiorze
(tego samego `bash tools/gates.sh`) jest zielony — 8024 passed, 134 skipped,
1 xfailed w 3755,75 s** (`20261211T092835Z`). `full` zatrzymuje się na kroku 6
i nie jest to już „czerwony z założenia", lecz zmierzone:
`zaprzeczenie_pct=93,35` (1403/1503 zadań daje 1,0) i `keyword_dump_mean=0,986`
(999/1004 zadań ≥ 0,34) przy progach < 5% oraz < 0,34.

Uwaga metodologiczna, bo sama prawie zepsuła ten zapis: pierwsza wersja komentarza
w teście cytowała „67 zadań" z `grep` po plikach, a rejestr mówi 1648 — licznik
należy brać z `TASKS`, nie z liczby plików.

**`quick` chodzi teraz na `--parallel=4`.** Uczciwie o tym, co jest zmierzone, a
co nie:

* zmierzone na tej maszynie (WSL Debian, 4 rdzenie): **pełna bramka szeregowa
  4276 s całości, w tym pytest 3755,75 s**, `--quick` szeregowa 2722,81 s
  pytesta (2773 s całości) oraz `--parallel=4` 743,26 / 755,97 / 732,48 /
  710,75 s, czyli **3,7×**; `--quick --parallel=4` 1101,99 s pytesta
  (19 min całego przebiegu), ale UWAGA: z działającym PGlite, więc z inną ilością
  roboty niż wiersze bez `npm ci` (patrz akapit o `249 → 128 skipped`);
* **NIE zmierzone**: żadna z tych liczb na `ubuntu-latest`. Limit 75 min dla
  `quick` opiera się na pomiarze lokalnym (`--quick --parallel=4` = 19 min
  całości, seryjny `--quick` = 46 min) i nie był nigdy potwierdzony na runnerze;
* `pytest-xdist` nie wchodzi w `pip install -e .` (jest w extra
  `parallel-test`), więc job instaluje go osobno. Gdyby jednak zniknął, `gates.sh`
  odmawia **przed** pytestem: `BŁĄD: --parallel=4 wymaga pytest-xdist …` z `rc=2`
  (sprawdzone sztucznym interpreterem kłamiącym na `import xdist`). Asercja w
  `tests/test_0970_*` pilnuje, żeby instalacja nie zniknęła z workflowu.
* Kombinacja, na której mierzono `--parallel`, to **pytest 9.2.0 +
  pytest-xdist 3.8.0** — czyli poza extra `parallel-test`, które przypina
  `pytest<9.2`. Celowo instalujemy sam xdist 3.8.0, żeby CI nie przeskoczyło na
  wersję, której nie mierzyliśmy. Znaną wadą tej pary jest ciche ignorowanie
  `@pytest.mark.xdist_group`; w `--quick` nie ma ona zastosowania, bo oba testy
  z tym oznaczeniem mają marker `toolchain` i są poza selekcją.

**Równoległość zmienia tożsamość przebiegu — i tak ma być.** `gates.sh
--parallel=N` eksportuje `LOCALBENCH_WORKER_SLOTS=N`, a od `SCHEMA_VERSION = 3`
`scoring` dopisuje `worker_slots` i `worker_nproc`, jeśli `N ≠ 1` (domyślnie
nic nie dopisuje, żeby samo wprowadzenie suwaka nie unieważniało zapisanych
`spec_id`). Efekt: artefakt z `--parallel=4` ma inny `spec_id` niż artefakt
seryjny z tego samego wywołania. To nie błąd — `RLIMIT_NPROC` robota to
`64 × N`, więc zachowanie oceny kodu naprawdę jest inne. Trzeba o tym pamiętać
przy porównywaniu wyników CI z lokalnymi, a nie uznawać rozjazdu za przypadkowy.

**Strażnik limitów istnieje od 2026-12-11.** `tests/test_0970_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie.py::test_89_limity_czasu_jobow_mieszcza_zmierzony_przebieg`
asertuje dla `quick` i `full`, że `timeout-minutes × 60 ≥ zmierzony czas × 1,15`,
a dla wszystkich trzech jobów — że limit w ogóle jest i jest dodatni (bez niego
GitHub daje 6 godzin, czyli brak limitu). Obniżenie sufitu poniżej pomiaru z
zapasem czerwieni kontrolkę, więc jedyną drogą jest wpisanie tu nowego pomiaru —
tak, jak ten akapit musiał zostać przepisany, gdy `full` przestał być „60 minut
bez pomiaru".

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
