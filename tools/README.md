# `tools/` — co jest aktywne, co jest źródłem danych, co jest historią

Ocena zewnętrzna (P2): „The root contains a diverging nested llm-bench copy
... Canonicalize the source tree without deleting unreviewed work". W tym
workspace nie ma zagnieżdżonej kopii (zob. `archive/README.md`), ale `tools/`
ma ~50 skryptów bez żadnej mapy. Poniżej jedyna lista rozstrzygająca, który
plik wolno zmieniać, a który jest tylko zapisem historii.

**Nic nie zostało usunięte.** Klasyfikacja, nie kasowanie.

## A. Bramki — wołane przez CI i `tools/gates.sh`

| plik | co robi | oczekiwany kod |
|---|---|---|
| `gates.sh` | **jedyny** skrypt bramek; uruchamia wszystko SZEREGOWO | 0 |
| `validate_tasks.py` | wzorcowa odpowiedź każdego z 1786 zadań daje 1.0 | 0, `problemy: 0` |
| `audit_answers.py` | kontrprzykłady: zaprzeczenie, odwrócony sens, parafrazy | **1** (niepusty `bad`), `INFRASTRUKTURA: 0` |
| `tasks_version.py` | CLI do `localbench.tasks_version` (CONTENT/RUBRIC/SET) | 0 |

`audit_answers.py` zwraca 1 zawsze, gdy `bad` nie jest pusty. To nie jest
błąd — to sygnał „są zadania do ręcznej weryfikacji". `gates.sh` sprawdza
ten kod jawnie i odróżnia go od prawdziwej awarii.

**Uwaga (#86):** nie wolno uruchamiać tych bramek równolegle z pełnym
`pytest`. Pierwsza próba dała `1 failed / 383 passed` i `VAL=1`
(1782/1786) — 4 zadania `postgres` dostały `TIMEOUT po 60s` przez przeciążenie
CPU, mimo że PGlite było zainstalowane. Po powtórzeniu szeregowym:
`384 passed`, `1786/1786`, `297/1489/11990`.

## B. Biblioteki importowane przez testy — NIE przenosić

`tests/test_localbench.py` robi `from tools.<x> import ...`. `tools/` nie ma
`__init__.py`, ale jest pakietem namespace (Python 3.3+); dodaliśmy jawny
`__init__.py`, żeby CI nie zależało od tej cechy.

* `audit_answers.py` — `_drop_concept_conservative`, `build_cases`,
  `flip_semantics`, `run_audit`
* `audit_max_tokens.py` — `z_przebiegu`
* `podnies_max_tokens.py` — `plan`
* `tasks_version.py` — test pilnuje, żeby `runner.py` nie importował
  niepakietowanego `tools.tasks_version`

## C. Generatory danych — aktywne źródło, nie „stare skrypty"

`etap35_data/` (26 plików) buduje `localbench/tasks/etap35_h.py`,
`etap35_v.py`, `etap35_u.py`. `README.md` i `docs/przewodnik.md` §etap 35
opisują przepływ `w1.py`/`w3.py` → V, `w2.py`/`w4–w6.py` → U,
`buduj_*.py` → generator, `tagi_static.py` → tag `statyczna`. Zostają na
miejscu.

## D. Środowisko / mock-serwery

`mock_llama.py`, `mock_lmstudio.py`, `przygotuj_narzedzia.py`,
`sprawdz_toolchainy.sh`, `pobierz_toolchainy.bat`, `Uruchom-Windows.bat`,
`pg/` (PGlite + `run_sql.mjs`), `kotlinc/`, `demo_offline.sh`,
`backup_wynikow.sh`, `sprzataj_wyniki.sh`, `e2e/`.

`pg/node_modules` i `kotlinc/` są w `.gitignore` (27 MB / 72 MB). Po restarcie
workspace: `cd tools/pg && npm ci` — to nie jest regresja kodu.

## E. Audyty jednorazowe — zachowane, nie w CI

`audit_klucze.py`, `audit_wyciek.py`, `audit_promptow.py`, `audit_liczby.py`,
`audit_duplikaty.py`, `audyt_kryteriow.py`, `popraw_max_tokens.py`,
`_pomiar.py`, `etap35_data/test_*.py`, `etap35_data/patch_*.py`.

To zapis historycznych diagnoz (partie #68–#85). Nie są importowane przez
testy ani wołane przez `gates.sh`. Zostają, bo ocena wprost zakazuje usuwania
niezrecenzowanej pracy; gdyby któryś okazał się potrzebny, najpierw recenzja,
potem przeniesienie do A/B.
