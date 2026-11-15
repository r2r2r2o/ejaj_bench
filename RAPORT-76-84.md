# Raport tury #76–#84 (2026-11-15)

Kontynuacja oceny zewnętrznej `uploads/llm-bench-assessment.txt`.
Werdykt oceny bez zmian: **continue, nie rewrite**. Rekomendacje strukturalne
(zamrożenie katalogu, RunSpec, konsolidacja drzewa) pozostają **do decyzji
użytkownika** — nie zostały przyjęte samodzielnie.

| # | Wada | Przed (zmierzone) | Po |
|---|---|---|---|
| 76 | Werdykt piaskownicy podrabialny | `print('__LB_TALLY__9/9')+os._exit(0)` → **1.0** | **0.0**; podpisany rejestr |
| 77 | `cli.py:443` `t.category` | `AttributeError`, EXIT=1, puste wyjście | `t.domain`, **EXIT=0, 1810 linii** |
| 78 | `wiedza-stolice` nagradzała zamianę par | 4 stolice przy złych państwach → **1.0** | **0.0** (`keyed_pairs`) |
| 79 | `wiedza-daty` przyjmowała złą kolejność | `1969/1989/2004` → **1.0** | **0.333** (`ordered_years`) |
| 80 | RUBRIC nie widział zmiany oceny relacyjnej | nowy ewaluator, **ten sam hash** | hash się różni (próbki `rel_*`) |
| 81 | `localbench sandbox` → `KeyError: 'memory_limit_mb'` | EXIT=1, puste wyjście | EXIT=0, 7/7 OK |
| 82 | Kontrolka izolacji używała `print('PASS')` jako testu | `BŁĄD kod poprawny działa` | `assert True` → OK |
| 83 | Fałszywa odpowiedź RAG dostawała 1.0 | „nie ma chunkingu… nie istnieją" → **1.0** | **0.0** (`kw_negacja`) |
| 84 | `flip_semantics()` psuł słowa i cofał zamianę | „wyszukiwanie" → „wyszukiwatak" | jednoprzebiegowy `re.sub` |

#80 wyszła przy domykaniu #79 — bez niej bump manifestu byłby tylko formalnością.
#81/#82 wyszły z jawnego uruchomienia `localbench sandbox`: pełny pytest tej
komendy nie woła, więc bramka testowa by ich nie znalazła. #83/#84 wyszły
z powtórnego odczytu oceny zewnętrznej (P0: fałszywa odpowiedź RAG) —
#84 przy weryfikacji, dlaczego próbka „odwrocony sens" nie wykryła #83.

## #76 — co dokładnie zrobiono

`localbench/sandbox.py`: kod kandydata w `kod/solucja.py`, launcher w
`ocena/test_ocena.py`. Treść testów **nie leży na dysku** — harness podaje ją
jednorazowym `stdin` wraz ze 128-bitowym kluczem. Launcher zapięte ma `exec`,
`compile`, `ast.parse`, `os.write`, `sys.exit` przed importem kandydata; licznik
asercji żyje w `_lb_assert`; na końcu odsyła `__LB_REKORD__<klucz>|<n>|OK`.
Harness przyjmuje wyłącznie wpis z własnym kluczem (`finditer`, więc śmieci
dopisane przez kandydata nie obalają poprawnej odpowiedzi).

Macierz 21 przypadków: **0 błędnych wyników**. 61 zadań kodowych na referencji
× 3 rundy = **183/183**. Dwa błędy wykryte po drodze:

* `'%x'` wycinał wiodące zera podpisu → co ~1/16 przebiegów losowo odpadało
  1–7 z 61 zadań. Poprawka `%032x`.
* Dwa `pass_fds` o zmiennych numerach kolidowały z `unshare`/bash → jeden stdin.

### Ograniczenie, którego NIE udaję, że zamknąłem

W jednym procesie nie da się ukryć sekretu przed kodem z dostępem do pamięci.
Atak **V3** (skan `f_locals.values()` → `__defaults__` funkcji podpisującej)
kradnie klucz i wypisuje podpisany rejestr bez jednej asercji:
**`passed=True`, `[asercje: 9]`**. Prostszy wariant V2 (`f_locals['_klucz']`)
jest zablokowany. Pełna granica — „trusted grader outside candidate
import/control paths" — wymaga protokołu **DANYCH** z procesem-dzieckiem, czyli
przepisania 61 zadań kodowych (wyjątki własne, klasy, `lambda`, krotki, pliki
danych nie przechodzą przez JSON bez zmiany rubryk). To jest **„rewrite
trigger"** z oceny: zostawione jako **decyzja użytkownika**.

## #78 / #79 — treść, nie kod

Nowe fabryki w `localbench/tasks/__init__.py`: `keyed_pairs()` (punkt za parę
`państwo: stolica`, zaprzeczenie unieważnia całość) i `ordered_years()`
(dokładnie 3 lata, porównanie pozycyjne). `wiedza-stolice`: zamiana par 1.0 →
**0.0**, odmowa 0.0, referencja i 4 linie 1.0. `wiedza-daty`: odwrócona
kolejność 1.0 → **0.333** (poniżej progu 2/3), poprawne 3 linie 1.0.
Oba zadania wyszły z audytu jako **czyste**: 295 → **296 czystych**.

## #80 — wersjonowanie

`localbench/tasks_version.py::_probki_dla()` dostało kontrprzykłady budowane
z odpowiedzi referencyjnej: `rel_zla_kolejnosc`, `rel_zamiana_par`,
`rel_zanegowane`, `rel_odwrocony_sens` (dokładna fraza z audytu). Zmierzone:
stary `any_group` daje na `1969/1989/2004` **1.0**, nowy **0.333** → RUBRIC
się różni. Bez ostatniej próbki rozszerzenie listy zaprzeczeń o „nieprawda"
również było dla manifestu niewidoczne.

## Bramki

```
pytest:          371 passed
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   297 czystych / 1489 z problemami / 11990 próbek
manifest:        ts-495ecd579639
                 CONTENT e5d076191582 (bez zmian — treść zadań nie ruszana)
                 RUBRIC  8b8c046cd5c1 (zmiana rubryk #78/#79 + próbki #80 + #83)
kodowe:          61/61 × 3 rundy = 183/183
list --tasks:    EXIT=0, 1810 linii, stderr pusty
localbench sandbox: EXIT=0, 7/7 OK
testy:           358 → 371 (13 nowych systemowych, w obie strony, czyszczony __pycache__)
```

## Korekta własnej pomyłki

W `docs/code-review.md` w sekcji „Ocena zewnętrzna — co przyjąłem, co
skorygowałem" stało: „`cli.py:443` — u mnie `list --tasks` działa, ocena dotyczy
innej kopii drzewa". **To był błędny pomiar.** Powtórzony pomiar dał realny
`AttributeError`; ocena miała rację. Wpis wycofany i zastąpiony #77.

## #81 / #82 — bramka, której pytest nie wołał

`python -m localbench.cli sandbox`: #71 usunął z `sandbox_status()` klucz
`memory_limit_mb` (kłamał o 1024 MB na Windows), a `cli.py:751` wciąż go czytał
→ `KeyError`, całe polecenie padało. Po naprawie wyszło #82: kontrolka
podstawiała `print('PASS')` **jako test**, czyli zero asercji — po #76 słusznie
odrzucane. Po `assert True`: **7/7 OK, EXIT=0**. Jeden błąd nie może kończyć
przebiegu; test systemowy pilnuje obu kierunków.

## #83 — fałszywa odpowiedź RAG (P0 z oceny zewnętrznej)

`kw()` liczyła **obecność słów**, nie sens. Zdanie „RAG nie ma chunkingu,
nie używa embeddingów ani retrievalu, nie dodaje kontekstu do promptu,
a halucynacje nie istnieją" dostawało **1.0**, bo wszystkie wymagane słowa
wystąpiły — w zaprzeczeniu. `forbidden=` nie pomaga, bo zakazane słowa to te
same, których ewaluator wymaga.

Naprawa: `localbench/tasks/_ext.py::kw_negacja()` — opt-in dla zadań, w których
zaprzeczenie istnienia pojęcia jest błędem merytorycznym. Wzorce celowo wąskie:
poprawna referencja zawiera „retrieval **nie trafia** w potrzebny fragment" oraz
„kontekst **nie zawiera** odpowiedzi" — pierwsza, zbyt szeroka wersja golego
`\bnie\b` odrzucała ją (zmierzone: 1.0 → 0.0). Po zawężeniu do czasowników
istnienia/użycia: referencja **1.0**, parafraza **1.0**, fałszywa odpowiedź
**0.0**, „bez retrievalu" **0.0**, „halucynacje nie istnieją" **0.0**, próbka
audytu „To nieprawda…" **0.0**.

`llm-rag` wyszedł z audytu jako **czysty** (296 → **297 czystych**). Test #75 (który używał `llm-rag` jako
przykładu zadania dającego 1.0 na zaprzeczeniu) przełączono na `llm-lora`,
żeby bramka nadal pilnowała wykrywania, a nie pamiętała już naprawionej wady.

## #84 — audyt nie odwracał sensu, tylko psuł słowa

`tools/audit_answers.py::flip_semantics()` (dodany w #75) robił sekwencyjne
`str.replace(a, b, 1)`. Zmierzone: „wyszukiwanie" → **„wyszukiwatak"** („nie"
wewnątrz słowa), a pary `("tak","nie")` + `("nie","tak")` **cofały się** do
„tak". Próbka „odwrocony sens" nie testowała więc tego, co deklarowała —
dlatego nie wykryła #83. Po: jedno przejście `re.sub` z mapą, całe słowa z `\b`,
rdzenie (`większ`, `poprawn`, `idempotentn`) zachowują końcówkę, wielka litera
zachowana. `flip_semantics("Tak, można zawsze")` → `„Nie, nie można nigdy"`.

Skutek uboczny (uczciwie): liczba próbek spadła **12119 → 11990**, bo poprawiona
funkcja nie dokłada już przypadku „odwrocony sens" do referencji, w których nie
ma czego odwracać. Porównanie zbiorów FAIL przed/po: **0 nowych problemów,
1 naprawiony (`llm-rag`)** — brak regresji.

**Uwaga o zbiorniku:** ocena zewnętrzna podaje 8 h (odpływ w 8 godzin). W tym
drzewie prompt ma odpływ w **9** godzin, więc #68 = `1/6+1/12-1/9 = 5/36`
→ **7,2 h** jest poprawne. To kolejny ślad rozbieżnej kopii drzewa (P2), nie
błąd arytmetyczny.

## Nierozwiązane na moment zakończenia tej tury

> **AKTUALIZACJA (#85):** użytkownik wybrał „RPC DANYCH / pełna izolacja
> gradera". Atak V3 jest **DOMKNIĘTY** — asercje przeniesiono do rodzica,
> w dziecku nie ma klucza ani werdyktu. Patrz `RAPORT-85.md`. Poniższa lista
> jest zapisem stanu na koniec #84, nie aktualnym stanem w pozycji V3.

Kontaminacja testów (hardkod), 1489 zadań podatnych na zaprzeczenie, checkpoint bez planned
keys, resume łączący różne przebiegi (`cli.py:938-950`), duplikat drzewa
`llm-bench/`, martwy `localbench/tasks.py`, kontrakt immutable RunSpec (pkt 4
oceny). Kolejka po potwierdzeniu: RunSpec/hash/model → checkpoint schema →
resume → konsolidacja drzewa.
