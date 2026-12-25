# `tools/` — mapa skryptów

`tools/` nie jest pakietem dystrybuowanym (`pyproject.toml`: `include = ["localbench*"]`).
Testy importują z niego wybrane moduły, dlatego `tools/__init__.py` istnieje jawnie.
Skrypty `audyt_*.py` zachowują swoje ścieżki CLI. Ich implementacje diagnostyczne
przeniesione z `localbench/v3/` są w `tools/audits/`; wspólna diagnostyka score
pozostaje w `localbench/score_audit.py`, bo używa jej też raport odpowiedzi.

## A. Bramki — wołane przez `tools/gates.sh` i CI

| plik | co robi | oczekiwany kod |
|---|---|---|
| `gates.sh` | **jedyny** skrypt bramek; uruchamia wszystko SZEREGOWO (AST → pytest → `localbench sandbox` → `list --tasks` → manifest; w trybie pełnym dodatkowo `validate_tasks.py` i `audit_answers.py`) | 0 |
| `validate_tasks.py` | wzorcowa odpowiedź każdego z 1786 zadań daje 1.0; brak narzędzia → `INFRA_POMINIECIA: N` (pominięcie, nie regresja) | 0, `problemy: 0` |
| `audit_answers.py` | kontrprzykłady + `AUDIT_METRICS` (zaprzeczenie, keyword-dump, infra); **twarda bramka semantyki** | **0** + `zaprzeczenie_pct < 5` + `keyword_dump_mean < 0.34` |
| `tasks_version.py` | CLI do `localbench.tasks_version` (CONTENT/RUBRIC/SET) | 0 |
| `e2e/przebieg_pozytywny.py`, `e2e/przebieg_negatywny.py` | pełny przebieg na atrapie serwera (patrz `tools/e2e/README.md`) | 0 |

`audit_answers.py` zwraca 1 zawsze, gdy `bad` nie jest pusty — i od P0
(2026-11-26) `gates.sh` traktuje to jako **AWARIĘ**, a nie „oczekiwany raport do
sprawdzenia". Krok 6 parsuje jedną linię `AUDIT_METRICS:` i wymaga trzech
warunków naraz: `rc=0`, `zaprzeczenie_pct < 5`, `keyword_dump_mean < 0.34`.
Na obecnym rejestrze (ewaluatory frazowe) bramka jest celowo czerwona;
`INFRASTRUKTURA` jest zliczana osobno w `infra=N` i **nie** jest powodem awarii.
Brak narzędzia w `validate_tasks.py` jest analogicznie raportowany jako
`INFRA_POMINIECIA: N` zamiast nieobsłużonego wyjątku.

## B. Moduły importowane przez testy — NIE przenosić bez zmiany testów

* `audit_answers.py` — `_drop_concept_conservative`, `build_cases`, `flip_semantics`, `run_audit`
* `audit_max_tokens.py` — `z_przebiegu`
* `podnies_max_tokens.py` — `plan`
* `validate_tasks.py` — `reference_answer`
* `tasks_version.py`
* `uruchom_wsl.py` — `select_wsl_python`, `check_wsl`, `plan_args`
* `v3_audyt.py` — bramka kontraktu TaskSpec; opcjonalne `--difficulty` sprawdza
  [wersjonowaną analizę trudności](../JSONdata/audit_data/ocena_trudnosci.json). Dane nie są
  częścią pakietu ani wejściem scorera; bramka uruchamia audyt bez nich.

## C. Zadania — dopisywanie i wersjonowanie

`tools/tasks_version.py` jest interfejsem CLI dla `localbench.tasks_version`
(CONTENT/RUBRIC/SET). Rejestrację zadań, regenerację manifestów i weryfikację
opisuje [Rozwój i weryfikacja](../README.md#rozwój-i-weryfikacja).

`tools/dobor_rozszerzenia_rdzenia.py` odtwarza dobór partii kart rozszerzenia `core-v1` (`docs/rozszerzenie-core-v1-*.md`): `--sprawdz` porównuje każdą partię z `PARTIE` z jej dokumentem, `--nastepna N` proponuje kolejną partię po N kart na grupę. Wymaga lokalnych `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`; nie czyta treści odpowiedzi ani ocen. Brak zadań `sql` w grupie Wykonanie uzupełniają kolejne zadania `code`, a miejsca wyczerpanej grupy przechodzą po jednym na grupy z zapasem; każdą taką zmianę narzędzie zgłasza jako `UWAGA`, którą trzeba opisać w dokumencie partii. Od partii 188–237 obowiązuje reguła 2 (`--regula 2`): nowe dziedziny w tych samych grupach (`DZIEDZINY_REGULY_2`) i zadania `code` z dowolnej dziedziny w Wykonaniu; `PARTIE` zapisuje regułę każdej partii. Od partii 338–387 obowiązuje reguła 3 (`--regula 3`, domyślna): po wyczerpaniu dziedzin reguły 2 grupa bierze dalej z drugiego poziomu dziedzin (`DZIEDZINY_REGULY_3`).

## D. Środowisko / mock-serwery / uruchamianie

* `mock_llama.py`, `mock_lmstudio.py` — atrapy serwerów do testów i `demo_offline.sh`
* `demo_offline.sh` — demo raportu bez modeli (3 mocki)
* `przygotuj_narzedzia.py` — instaluje/odtwarza toolchainy (C/C++, Node, JDK, Kotlin, PGlite)
* `sprawdz_toolchainy.sh`, `pobierz_toolchainy.{sh,bat}`, `setup-full-env.sh`, `szukaj_python.bat` — diagnostyka/pobieranie narzędzi
* `backup_wynikow.sh`, `sprzataj_wyniki.sh` — higiena katalogu `results/`
* `pg/` — runner PGlite (`run_sql.mjs`, `plan_polynomial.mjs`, `package-lock.json`); `pg/node_modules` jest w `.gitignore`, po restarcie: `cd tools/pg && npm ci`
* `Uruchom-Windows.bat`, `uruchom_wsl.py` — uruchamianie na Windows / przez WSL2

## E. Audyty bezpieczeństwa punktacji — nie w CI, ale zademonstrowane jako działające

Poza `sedzia_llm.py` nie są importowane przez testy; żaden nie jest wołany przez `gates.sh` (AST bramki obejmuje
tylko: `validate_tasks.py`, `audit_answers.py`, `tasks_version.py`,
`audit_max_tokens.py`, `podnies_max_tokens.py`, `tools/__init__.py`).
Sprawdzone na bieżącym rejestrze 2026-11-26 — wszystkie działają:

| plik | co sprawdza | wynik na bieżącym rejestrze |
|---|---|---|
| `audit_promptow.py` | empirycznie: czy `_evaluate(task, prompt)` daje punkty (zadanie zdradza odpowiedź) | mat. 66/66 OK; `--dziedzina`, `--key` do zawężania |
| `audit_wyciek.py` | statycznie: czy frazy z `requires`/`pairs` są już w prompcie | 562 częściowo zdradzone, **0 w pełni** |
| `audit_liczby.py` | czy `expected` (`number_is`) stoi w prompcie | 0 problemów (52 zadania liczbowe) |
| `audit_klucze.py` | swoistość pojedynczych kluczy (zdania neutralne, inne zadania) | 0 kluczy zdolnych zaliczyć sam próg |
| `audit_duplikaty.py` | powtórki klucza/promptu/rozwiązania (Jaccard) | 0 powt. kluczy/promptów; 40 par ≥ 0.55 (do ręcznej oceny) |
| `sedzia_llm.py` | druga opinia innego modelu o odpowiedziach tekstowych; wymienia rozbieżności z graderami i nie zmienia ocen (`WYNIK.json --models-file M.yaml --sedzia NAZWA`) | rozbieżność to pozycja do sprawdzenia; skuteczność sędziów: [partia 1120–1194](../docs/rozszerzenie-core-v1-1120-1194.md) |
| `audyt_kryteriow.py` | fałszywe pozytywy/negatywy na REALNYM przebiegu (`--run A.json [--run B.json]`) | działa; wymaga świeżego przebiegu — stary sample (2026-11-10) daje 0 trafień, bo 45/113 ocen zmieniło się po zaostrzeniu wzorców w rejestrze |

Uwagi: `audyt_kryteriow.py` potrzebuje JSON-a z `models[].quality.tasks[]`
(np. świeże `results/latest.json` po `localbench run`) — wyniki przebiegów
sprzed zaostrzenia wzorców NIE są porównywalne z bieżącym rejestrem. Żaden z
tych audytów nie jest bramką — to narzędzia diagnostyczne do ręcznej
weryfikacji przy dodawaniu zadań; bramką pozostają `audit_answers.py` +
`validate_tasks.py`. `audit_promptow.py` przy `kind=code/bash` uruchamia
ewaluację (w tmpdir, fail-closed bez izolacji) — zawężaj flagami
`--dziedzina`/`--key`.
