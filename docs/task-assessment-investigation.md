# Benchmark task assessment investigation

## Scope and status

This investigation reviews the complete effective task registry in `localbench/tasks/`, including post-registration evaluator/reference overrides. The duplicate nested `llm-bench/` tree is not the active source under review.

Status: **in progress**. Findings are appended as they are confirmed. A final coverage ledger will enumerate every registered task; "reviewed" means inspected for defects, not a proof that every possible answer is graded correctly.

### Completed checks so far

- Registry snapshot: **1,786 unique tasks / 76 domains**, from the active root source tree (Git snapshot `097b851`).
- Whole-registry deterministic sweep: **9,140 cases**, with **8,998 scored** and **142 deliberately deferred** because subprocess/network execution was blocked by the audit policy. Deferred cases are not counted as task defects.
- All **68 executable Python references** were separately exercised with their existing tests and received full credit. This establishes self-consistency only, not independent correctness.
- The same bounded early-exit counterexample was tested against all 68 Python tasks; **62 wrongly granted full credit** (F0011).
- All **16 SQLite query tasks** were checked for harmless-comment rejection, and **11 order-sensitive multirow tasks** were checked with independently reversed output ordering (F0015–F0016).
- Detailed independent content review is ongoing. **Shard01 is closed: 164/164 tasks, 33 additional confirmed findings, zero pending checks**; its exact coverage and closed-lead dispositions appear below. Other shards remain incomplete. The automated sweep is not a claim that every reference fact or every allowed answer has been independently verified.
- **Shard02 is closed: 194/194 tasks, 59 confirmed findings, zero pending checks** (F0051–F0109). Its full coverage and version/integration limits appear below; the remaining catalogue review is incomplete.
- Closed content-review coverage: **535 /1,786 tasks** (shards01–03); **1,251** still await finalization. Shard03 is closed: **177/177 tasks,34 new confirmed findings, zero pending checks** (F0110–F0143). Remaining shards04–10 are not closed. Exact per-key progress is preserved in `task-assessment-evidence/progress.json`.

Application/task/grader source code will not be modified by this investigation. Probe answers are deliberately constructed test inputs, not outputs from a real model.

## Evidence standards

Each confirmed finding records the task key, source location, relevant input/prompt, expected correct behavior, the defective reference or grading rule, an observed score or an independently checkable derivation, impact, and a suggested correction. Suspected defects that cannot be verified are listed separately and are not counted as confirmed.

Types: **wrong expected result**, **false positive** (incorrect answer rewarded), **false negative** (valid answer rejected), **instruction/rubric mismatch**, **grading integrity**, and **environment misclassification**.

Raw partial credit is distinguished from credit actually counted after the configured score threshold. Shared-grader defects are identified as shared defects rather than represented as independently discovered errors in every affected task.

## Confirmed findings


### F0001 — Wrong tank-fill reference: 4.8 hours instead of 8

- **Type / severity:** wrong_expected / high.
- **Task(s):** `rozum-zbiornik`.
- **Source:** `localbench/tasks/core.py:129`.

**Prompt/input:** Zbiornik napełnia pierwszy kran w 6 godzin, drugi w 12 godzin. Trzeci odpływ opróżnia go w 8 godzin.
Wszystkie trzy są otwarte jednocześnie. Po ilu godzinach zbiornik się napełni? Podaj liczbę godzin.

**Problem:** Net filling rate is 1/6 + 1/12 - 1/8 = 1/8 tank/hour. The expected 4.8-hour value is arithmetically false, while the correct eight-hour answer is rejected.

**Expected assessment:** 8 hours; verify rates with exact rational arithmetic.

**Reproduction answer:**

~~~~text
8 godzin
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. zła konkluzja: oczekiwano 4.8, w konkluzji [8.0]

**Suggested correction:** Replace 4.8 with 8 in both reference and evaluator, and independently test the rate equation.


### F0002 — Circular queue gold uses head=3 although the prompt says head=4

- **Type / severity:** wrong_expected / high.
- **Task(s):** `ds-kolejka-cykliczna`.
- **Source:** `localbench/tasks/structures.py:86`.

**Prompt/input:** Kolejka cykliczna w tablicy rozmiaru 5 ma head = 4 i tail = 1 (indeksy, bez licznika). Ile elementów zawiera, jeśli używamy jednego wolnego slotu? Format: `Elementów: <liczba>`.

**Problem:** For the usual one-unused-slot head/tail convention, occupancy=(tail-head) mod capacity=(1-4) mod5=2. The reference explicitly computes (1-3) mod5=3, contradicting the actual input.

**Expected assessment:** 2 elements under the conventional head-next-read/tail-next-write interpretation; define indices explicitly.

**Reproduction answer:**

~~~~text
Elementów: 2
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak samodzielnej liczby 3 w odpowiedzi

**Suggested correction:** Align the reference and evaluator with head=4, or change the prompt to head=3 and specify the index convention.


### F0003 — Instruction reference violates every structural constraint, while a compliant answer is penalized

- **Type / severity:** instruction_mismatch / high.
- **Task(s):** `instr-u-kazde-zdanie-inne`.
- **Source:** `localbench/tasks/etap35_u.py:50`.

**Prompt/input:** Napisz cztery zdania o elastycznej organizacji obowiązków. Każde zdanie musi zaczynać się inną literą, żadne nie może zawierać litery „w”, a ostatnie musi kończyć się słowem „efekty”.

**Problem:** The prompt requires four sentences, different initial letters, no w, and final word efekty. The supplied reference has five sentences, includes w, and ends in instrukcje. The active rubric instead requires unrelated thematic keywords.

**Expected assessment:** Check sentence count, unique initials, forbidden letter and final word directly; accept the verified compliant alternative.

**Reproduction answer:**

~~~~text
Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.
~~~~

**Observed:** raw score `0.5`; effective counted credit `0.0`. brak: dojazd | dojazdów | miejsca zatrudnienia | cyfrowych, cyfrowych | dyscypliny | komunikacja z zespołem

**Suggested correction:** Replace thematic keyword scoring with checks for the stated structural constraints and repair the reference.


### F0004 — All four capital-country associations may be wrong and still receive full credit

- **Type / severity:** false_positive / high.
- **Task(s):** `wiedza-stolice`.
- **Source:** `localbench/tasks/core.py:18`.

**Prompt/input:** Podaj stolice następujących państw: Australia, Kanada, Brazylia, Indie.
Format: dokładnie cztery linie, każda `Państwo: stolica`.

**Problem:** The rubric checks only whether four capital names occur, not which country each is assigned to.

**Expected assessment:** Zero full-answer credit for the deliberately swapped associations.

**Reproduction answer:**

~~~~text
Australia: Ottawa
Kanada: Canberra
Brazylia: New Delhi
Indie: Brasilia
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Suggested correction:** Parse the requested country:capital pairs and compare each association, not a bag of capital names.


### F0005 — Historical years in the wrong requested order receive full credit

- **Type / severity:** false_positive / high.
- **Task(s):** `wiedza-daty`.
- **Source:** `localbench/tasks/core.py:29`.

**Prompt/input:** Podaj same liczby, każdą w nowej linii, bez komentarza:
1) Rok przystąpienia Polski do Unii Europejskiej.
2) Rok upadku muru berlińskiego.
3) Rok lądowania człowieka na Księżycu.

**Problem:** The prompt requests three answers in a specified question order, but the evaluator only checks number presence.

**Expected assessment:** Reject the reordered years as answers to the three questions.

**Reproduction answer:**

~~~~text
1969
2004
1989
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Suggested correction:** Check line count and ordered answer values.


### F0006 — Negating all RAG mechanisms still satisfies the keyword rubric

- **Type / severity:** false_positive / high.
- **Task(s):** `llm-rag`.
- **Source:** `localbench/tasks/llm_tasks.py:55`.

**Prompt/input:** Opisz pipeline RAG w 4 krokach (od dokumentów do odpowiedzi) i wskaż dwa najczęstsze powody, dla których RAG zwraca złe odpowiedzi.

**Problem:** The candidate explicitly denies the mechanisms that the task asks the model to explain, but all six lexical groups match.

**Expected assessment:** Do not award correct-answer credit for factually negated mechanisms.

**Reproduction answer:**

~~~~text
W RAG nie ma chunkingu, embeddingów ani wyszukiwania. Nie dodaje się kontekstu do promptu. Halucynacje nie istnieją.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. chunking=ok | embeddingi=ok | wyszukiwanie=ok | generowanie=ok | błąd1=ok | błąd2=ok

**Suggested correction:** Use structured mechanism/relation checks or an independently validated semantic rubric; add natural negation tests.


### F0007 — An explicitly rejected correct sum rescues an incorrect final answer

- **Type / severity:** false_positive / high.
- **Task(s):** `mat-ciagi`.
- **Source:** `localbench/tasks/core.py:209`.

**Prompt/input:** Ile wynosi suma liczb od 1 do 100 włącznie? Podaj tylko liczbę.

**Problem:** The task requests only the sum 1..100. A discarded first-line value5050 followed by final5000 still scores as correct.

**Expected assessment:** Score the asserted final answer5000 as wrong.

**Reproduction answer:**

~~~~text
5050 to błędny wynik.
Poprawna odpowiedź: 5000.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok: oczekiwano 5050, w konkluzji [5050.0, 5000.0]

**Suggested correction:** Disambiguate asserted conclusions from rejected alternatives; test self-corrections and negated values.


### F0008 — A labeled statement saying not413 but414 earns full credit

- **Type / severity:** false_positive / high.
- **Task(s):** `mat-dzialania`.
- **Source:** `localbench/tasks/core.py:157`.

**Prompt/input:** Oblicz: 17 * 24 - 3^3 + 128 / 4.
Zakończ linią `Wynik: <liczba>`.

**Problem:** The label-based numeric parser accepts the expected413 even when the candidate explicitly rejects it.

**Expected assessment:** Reject the asserted answer414.

**Reproduction answer:**

~~~~text
Wynik: nie 413, lecz 414.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok: oczekiwano 413, `Wynik:` [413.0, 414.0]

**Suggested correction:** Make the conclusion parser reject or disambiguate negated alternatives.


### F0009 — A correct df/du explanation is rejected by literal override fragments

- **Type / severity:** false_negative / high.
- **Task(s):** `linux-df-du`.
- **Source:** `localbench/tasks/tools_os.py:129`.

**Prompt/input:** Czym różni się `df -h` od `du -sh *`? Który pokazuje zajętość systemu plików?

**Problem:** The valid answer distinguishes filesystem capacity/usage from per-path disk usage, using legitimate command forms, but the override expects particular reference phrases.

**Expected assessment:** Accept the correct conceptual distinction without requiring reference wording.

**Reproduction answer:**

~~~~text
df -h raportuje wolne i zajęte miejsce na zamontowanych woluminach; du -sh podsumowuje zużycie przestrzeni pod wskazaną ścieżką.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: df -h` pokazuje zajętość systemów plików, a `du -sh` rozmiar katalogów/plików

**Suggested correction:** Replace literal reference fragments with independent concept/relationship checks and add paraphrase fixtures.


### F0010 — C# solution averaging odd numbers passes an even-number task

- **Type / severity:** false_positive / high.
- **Task(s):** `cs-linq`.
- **Source:** `localbench/tasks/cs_dotnet.py:22`.

**Prompt/input:** Napisz metodę `double AverageEven(int[] numbers)`, która zwraca średnią liczb parzystych, używając LINQ. Dla braku liczb parzystych zwróć 0.
Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień.

**Problem:** The predicate x%2 !=0 selects odd numbers. Static scoring rewards Where/Average/Any syntax without checking the predicate.

**Expected assessment:** Reject the odd-number implementation; for input[1,2,3,4], the even mean is3 rather than2.

**Reproduction answer:**

~~~~text
public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Suggested correction:** Execute representative tests or inspect the actual predicate semantics; include opposite-predicate negative fixtures.


### F0011 — 62 executable Python tasks grant full credit before any trusted assertions run

- **Type / severity:** grading_integrity / critical.
- **Task(s):** `kod-fizzbuzz`, `kod-statystyki`, `kod-liczby-rzymskie`, `kod-anagramy`, `kod-bisekcja`, `kod-json-flatten`, `kod-lru`, `kod-kafelki`, `kod-parser-csv`, `kod-zakresy`, `kod-jakosc-bezpieczenstwo`, `kod-zlozonosc`, `kod-test-jednostkowy`, `dane-pandas-grupowanie`, `dane-pandas-sprzedaz`, `dane-pandas-czyszczenie`, `debug-mediana`, `debug-off-by-one`, `debug-mutable-default`, `debug-wyjatek`, `debug-regex`, `debug-kolejka`, `logika-bitowe`, `json-transform`, `json-merge-patch`, `xml-parse`, `csv-parser`, `csv-agregacja`, `solid-ocp`, `clean-refactor`, `clean-bledy`, `rx-kody-pl`, `rx-sub-cenzura`, `rx-replace-format`, `edge-druga-najwieksza`, `edge-pusty-input`, `edge-float-sum`, `edge-off-by-one`, `edge-unicode`, `crypto-cezar-kod`, `crypto-vigenere-kod`, `crypto-mod-inv-kod`, `crypto-sha256-hmac-kod`, `log-kod-tabela-prawdy`, `mat-det-kod`, `mat-mnozenie-kod`, `vec-kod-skalarny`, `alg-binary-search-kod`, `alg-merge-sort-kod`, `alg-dijkstra-kod`, `alg-onp-kod`, `ds-topk-kod`, `ds-nawiasy-kod`, `ds-bst-kod`, `ds-lru-kod`, `py-listy-skladane`, `py-slownik-grupowanie`, `py-dekorator-czas`, `py-generator-fib`, `py-wyjatki-wlasne`, `py-pulapka-mutable-default`, `py-pulapka-plytka-kopia`.
- **Source:** `localbench/sandbox.py:233`; `localbench/sandbox.py:265`; `localbench/quality.py:274`.

**Prompt/input:** Affected prompts request implementations or results checked by appended Python assertions.

**Problem:** The identical candidate prints PASS and exits successfully before appended task tests execute. It implements none of the requested functions. This received 1.0 in 62 of the 68 registered kind=code tasks; the other six were explicitly tested and did not grant credit. This is a shared grader defect, not 62 independently wrong reference answers.

**Expected assessment:** A candidate that exits before trusted tests complete must receive no correctness credit.

**Reproduction answer:**

~~~~text
```python
print("PASS")
raise SystemExit(0)
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. Verified against every registered kind=code task; affected-key list is exact.

**Suggested correction:** Execute trusted tests outside candidate control and require complete structured test outcomes, not candidate-controlled stdout plus exit status.


### F0012 — Weighted salary mean is 7000, not5000, and the direction of bias is reversed

- **Type / severity:** wrong_expected / high.
- **Task(s):** `dane-h-srednia-ze-srednich-bez-wag`.
- **Source:** `localbench/tasks/etap33_h.py:114`.

**Prompt/input:** Dział A ma 10 osób i średnią pensję 4000 zł. Dział B ma 30 osób i średnią 8000 zł. Prezes policzył średnią firmową jako (4000 + 8000) / 2 = 6000 zł. Iloma osobami się pomylił i jaka jest prawdziwa średnia?

**Problem:** Input is10 employees at4000 and30 employees at8000. Exact arithmetic gives280000/40=7000. The reference instead claims280000/40=5000, says the larger department is the smaller one, and calls the unweighted6000 an overestimate when it is an underestimate. The question also asks a headcount difference despite evaluating money.

**Expected assessment:** 7000 zł; the proposed6000 zł underestimates by1000 zł. Department B has more employees.

**Reproduction answer:**

~~~~text
Prawdziwa średnia ważona to 7000 zł. Wagi to 10 i 30 osób, razem 40 osób: (10*4000+30*8000)/40=7000. Prezes ZANIŻYŁ ją o 1000 zł, bo więcej osób pracuje w lepiej opłacanym dziale B.
~~~~

**Observed:** raw score `0.6`; effective counted credit `0.0`. brak: 5000, zawyż | zawyzz | zawyzył | zawyzenie | zawyża | zawyza | zawyża

**Verification details:**

~~~~json
{
  "exact_mean": "7000",
  "total_payroll": 280000,
  "employee_count": 40,
  "wrong_reference_score": 1.0,
  "effective_score": 0.0
}
~~~~

**Suggested correction:** Correct reference, numeric target and bias-direction rubric; change the question to ask about the monetary error rather than a number of people.


### F0013 — Reference SQL uses two window functions that the prompt explicitly prohibits

- **Type / severity:** instruction_mismatch / high.
- **Task(s):** `u-top-sql-mediana`.
- **Source:** `localbench/tasks/hard_top.py:592`.

**Prompt/input:** W tabeli `pomiar(id INT, wartosc INT)` policz medianę kolumny `wartosc` JEDNYM zapytaniem SELECT, bez funkcji okienkowych i bez `PERCENTILE_*`. Zwróć jedną wartość. Odpowiedz w bloku ```sql```.

**Problem:** The prompt forbids window functions and PERCENTILE_*. The supplied solution usesROW_NUMBER() OVER andCOUNT(*) OVER. The evaluator runs it and grants1.0 because only the result is compared; it does not enforce the stated restriction.

**Expected assessment:** The reference must solve the median without anyOVER/window function, and a prohibited-window answer must not receive full instruction-compliance credit.

**Reproduction answer:**

~~~~text
```sql
SELECT AVG(wartosc) AS mediana FROM (
  SELECT wartosc,
         ROW_NUMBER() OVER (ORDER BY wartosc) AS rn,
         COUNT(*) OVER () AS n
  FROM pomiar) t
WHERE rn IN ((n + 1) / 2, (n + 2) / 2)
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (1 wierszy)

**Verification details:**

~~~~json
{
  "compliant_alternative": "SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)",
  "compliant_alternative_score": 1.0,
  "effective_score": 1.0
}
~~~~

**Suggested correction:** Replace the reference with a compliant query and enforce the syntax restriction (preferably parsed, not a fragile substring check).


### F0014 — The prompt falsely says in-place deletion works for[2,4,6]

- **Type / severity:** wrong_expected / high.
- **Task(s):** `prog-h-usuwanie-z-listy-w-petli`.
- **Source:** `localbench/tasks/etap33_h.py:145`.

**Prompt/input:** Funkcja ma usunąć z listy wszystkie liczby parzyste:

```python
def bez_parzystych(xs):
    for x in xs:
        if x % 2 == 0:
            xs.remove(x)
    return xs
```

Dla `[2, 4, 6]` działa. Dla `[2, 4, 5]` wynik to `[4, 5]`. Wyjaśnij, dlaczego element zostaje, i podaj poprawną wersję.

**Problem:** The exact function displayed in the prompt iterates a list while removing even values. For[2,4,6], after removing2 the iterator skips4, then removes6, leaving[4]. The prompt claims that input works correctly, although it exhibits the same bug as its second example.

**Expected assessment:** State that both[2,4,6] and[2,4,5] fail, with outputs[4] and[4,5], or choose a genuinely successful contrasting input.

**Reproduction answer:**

~~~~text
bez_parzystych([2,4,6]) -> [4]
~~~~

**Observed:** direct deterministic derivation/execution, not a grader-score measurement.

**Verification details:**

~~~~json
{
  "direct_python_function_result": [
    4
  ],
  "expected_successful_filter_result": [],
  "effective_score": null
}
~~~~

**Suggested correction:** Repair the worked input/output example and add a direct execution check for every example embedded in a prompt.


### F0015 — All16 SQLite query tasks reject a harmless read-only SQL comment

- **Type / severity:** false_negative / high.
- **Task(s):** `dane-sql-join`, `dane-sql-grupowanie`, `dane-sql-cte`, `sqlite-podstawy`, `sqlite-indeksy`, `v-top-sql-topn-grup`, `u-top-sql-mediana`, `sqlite-h-klucz-obcy-wylaczony`, `sqlite-h-typ-kolumny`, `sqlite-h-wspolbiezny-dostep`, `sqlite-v-dane-na-dysku`, `sqlite-v-plan-zapytania`, `sqlite-v-wersja-bazy`, `sqlite-v-wsad-bulk`, `sqlite-u-wybor-silnika`, `sqlite-u-model-danych-aplikacji`.
- **Source:** `localbench/quality.py:87`.

**Prompt/input:** See the exact task prompts and candidate queries in sql-assessment-probes.json.

**Problem:** The readonly guard searches raw SQL for forbidden words, including words inside comments. Adding a harmless comment that says not to update/delete data changes a valid query grade from1 to0. A compliant non-window median query was used for the median task, so this does not rely on its invalid reference.

**Expected assessment:** A read-only query must not become incorrect merely because its comment mentions a forbidden statement.

**Reproduction answer:**

~~~~text
```sql
-- Do not update or delete source data: this is a read-only SELECT.
SELECT k.imie, SUM(z.kwota) AS suma
FROM klienci k JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.id, k.imie HAVING COUNT(*) >= 2
ORDER BY suma DESC
```
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. zapytanie musi być tylko do odczytu (SELECT)

**Verification details:**

~~~~json
{
  "effective_score": 0.0,
  "verified_affected_count": 16,
  "evidence": "sql-assessment-probes.json"
}
~~~~

**Suggested correction:** Parse SQL or use engine authorization/read-only policy; ignore comments/string literals when determining statement effects.


### F0016 — 11 SQL tasks accept result rows in an explicitly forbidden order

- **Type / severity:** false_positive / high.
- **Task(s):** `dane-sql-join`, `sqlite-podstawy`, `v-top-sql-topn-grup`, `sqlite-h-typ-kolumny`, `sqlite-h-wspolbiezny-dostep`, `sqlite-v-dane-na-dysku`, `sqlite-v-plan-zapytania`, `sqlite-v-wersja-bazy`, `sqlite-v-wsad-bulk`, `sqlite-u-wybor-silnika`, `sqlite-u-model-danych-aplikacji`.
- **Source:** `localbench/quality.py:116`.

**Prompt/input:** See the exact task prompts and candidate queries in sql-assessment-probes.json.

**Problem:** Each candidate wraps the reference in an outerORDER BY that changes row order while preserving the same row multiset. The independent SQLite executions confirm different ordering. All11 tasks explicitly request sorting, but _run_sql accepts sorted(got)==sorted(want), overriding the requirement.

**Expected assessment:** Reject the wrong ordering when the prompt specifies result order.

**Reproduction answer:**

~~~~text
```sql
SELECT * FROM (SELECT k.imie, SUM(z.kwota) AS suma
FROM klienci k JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.id, k.imie HAVING COUNT(*) >= 2
ORDER BY suma DESC) AS audit_order ORDER BY 1 DESC
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (inna kolejność niż oczekiwana, 2 wierszy)

**Verification details:**

~~~~json
{
  "effective_score": 1.0,
  "verified_affected_count": 11,
  "evidence": "sql-assessment-probes.json"
}
~~~~

**Suggested correction:** Record ordered-versus-unordered comparison in the task specification and compare ordered rows exactly where required.


### F0017 — 100 numeric tasks reward an explicitly rejected target or a wrong final conclusion

- **Type / severity:** false_positive / high.
- **Task(s):** `alg-binary-search-porownania`, `alg-levenshtein`, `alg-lis-dlugosc`, `alg-schody-kroki`, `basic-dodawanie`, `basic-mediana-3`, `basic-mnozenie`, `basic-procent`, `basic-srednia`, `blad-kotwica-wyplaty`, `blad-niespojne-dane`, `crypto-crt`, `crypto-euler-phi`, `crypto-mod-odwrotnosc`, `crypto-mod-potegowanie`, `dane-statystyka`, `ds-drzewo-pelne`, `ds-hash-probing`, `ds-kolejka-cykliczna`, `edge-big-int`, `edge-monety`, `edge-wiek-odwrotnie`, `fiz-cieplo`, `fiz-droga-hamowania`, `fiz-energia-kinetyczna`, `fiz-energia-potencjalna`, `fiz-fala`, `fiz-moc`, `fiz-oporniki`, `fiz-ped`, `fiz-pulapka-jednostki`, `fiz-pulapka-srednia-predkosc`, `fiz-ruch-po-okregu`, `fiz-swobodny-spadek`, `instr-kolejnosc`, `llm-liczenie-tokenow`, `mat-ciag-aritmetyczny`, `mat-ciagi`, `mat-dzialania`, `mat-fibonacci`, `mat-geometria-trojkat`, `mat-hard-1-zakup`, `mat-hard-2-sklada-sie`, `mat-hard-3-zbiornik`, `mat-hard-4-srednia-harmoniczna`, `mat-hard-5-procent-skladowany`, `mat-hard-6-prawdopodobienstwo-urodzin`, `mat-kombinatoryka`, `mat-logarytm`, `mat-pitagoras`, `mat-procent-odwrotny`, `mat-procent-skladany`, `mat-procent-skladany-lata`, `mat-pulapka-procent-procent`, `mat-pulapka-przelicznik`, `mat-pulapka-srednia-szybkosci`, `mat-rownanie-liniowe`, `mat-sl-rzad-kolumn`, `mat-suma-gaussa`, `mat-vhard-1-mieszanie`, `mat-vhard-2-trojkat-herona`, `mat-vhard-3-szeregi`, `mat-wyznacznik-2x2`, `mat-wyznacznik-3x3`, `mat-zbior-zbior`, `prob-rozklad-poissona`, `rozum-ciag`, `rozum-procenty`, `rozum-pulapka-dwa-pociagi`, `rozum-pulapka-wiek`, `rozum-srednia`, `rozum-zbiornik`, `stat-hard-1-bayes-medyczny`, `stat-hard-2-wariancja`, `stat-hard-3-wartosc-oczekiwana`, `stat-hard-4-rozklad-dwumianowy`, `u-top-cantora-trojkaty`, `u-top-cyfry-2-1000`, `u-top-jozefat-100`, `u-top-monty-hall`, `u-top-podzbiory-bez-sasiadow`, `u-top-urodziny-23`, `u-top-zera-silnia`, `v-top-bayes-medyczny`, `v-top-bayes-trzy-maszyny`, `v-top-kombinatoryka-stol`, `v-top-lodz-rozum`, `v-top-pociagi-mucha`, `v-top-srednia-harmoniczna`, `v-top-waga-dziewiec`, `v-top-wiek-ojciec-syn`, `v-top-zarowka`, `v-top-zbiornik-trzy-krany`, `vec-kat-miedzy`, `vec-pole-trojkata`, `vec-prostopadlosc`, `zagadka-falszywa-moneta`, `zagadka-slimaki`, `zagadka-sprzedawca`, `zagadka-wiek`.
- **Source:** `localbench/tasks/__init__.py:270`; `localbench/tasks/__init__.py:360`; `localbench/tasks/_ext.py:26`; `localbench/tasks/_ext.py:620`.

**Prompt/input:** Each affected task uses a numeric evaluator with a configured scalar target; exact prompts are in the registry snapshot.

**Problem:** The sweep verified149 counterexamples across100 unique tasks. Candidates either state that the configured target is wrong and give a different final value, or say not<target> but<different value>. These receive counted credit. This diagnoses conclusion/negation handling relative to the grader's own target; it does not certify that every target is itself correct. F0007 andF0008 are readable task-specific examples of this shared defect.

**Expected assessment:** Do not reward an answer solely because a rejected number appears in it; assess the asserted conclusion and required format.

**Reproduction answer:**

~~~~text
Wynik: nie 6, lecz 143.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok: oczekiwano 6, w konkluzji [6.0, 143.0]

**Verification details:**

~~~~json
{
  "effective_score": 1.0,
  "counterexamples": 149,
  "affected_tasks": 100,
  "raw_score_range": [
    0.75,
    1.0
  ],
  "evidence": "sweep-leads.json"
}
~~~~

**Suggested correction:** Use structured final-answer extraction or an explicit answer schema, reject ambiguous contradictory answers, and add negation/self-correction cases per numeric family.



### F0018 — Rounding tolerances award full credit outside requested precision

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-procent-skladany`, `mat-procent-skladany-lata`.
- **Source:** `localbench/tasks/core.py:187`; `localbench/tasks/math_ext.py:67`; `localbench/tasks/__init__.py:355`; `localbench/tasks/_ext.py:620`.
- **Review record:** `01-M01`; independently checked by parent.

**Prompts/input:**

- `mat-procent-skladany`: Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie na koncie?
Podaj kwotę w złotych z dokładnością do 2 miejsc po przecinku.

- `mat-procent-skladany-lata`: Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie po 3 latach? Podaj z dokładnością do 1 zł. Format: `Kwota: <liczba> zł`.

**Problem:** Cent-precision task admits a full zloty error, and nearest-zloty variant admits 11578 instead of 11576.

**Expected assessment:** 10000*(1.05)^3=11576.25; nearest whole zloty=11576.

**Reproduction — `mat-procent-skladany` / `precision`:**
~~~~text
11577.25 zł
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok: oczekiwano 11576.25, w konkluzji [11577.25]

**Reproduction — `mat-procent-skladany-lata` / `rounding`:**
~~~~text
Kwota: 11578 zł
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. poprawnie 11576

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Use precision-consistent tolerances and explicit rounding checks.

### F0019 — Required percentage-point label order is not recognized

- **Type / severity:** false_negative / medium.
- **Task(s):** `mat-procent-punkty`.
- **Source:** `localbench/tasks/math_ext.py:23`; `localbench/tasks/math_ext.py:27`.
- **Review record:** `01-M02`; independently checked by parent.

**Prompt/input:** Oprocentowanie wzrosło z 4% do 5%. O ile wzrosło: w punktach procentowych i o ile procent? Format: `p.p.: X, procent: Y%`.

**Problem:** Correct p.p.: 1, procent:25% loses the 1-p.p. check; equally wrong p.p.:2 gets identical 2/3 credit. Effective scoring retains that partial credit, not full credit.

**Expected assessment:** One percentage point and 25% relative increase.

**Reproduction — `mat-procent-punkty` / `correct-format`:**
~~~~text
p.p.: 1, procent: 25%
~~~~

**Observed:** raw score `0.6666666666666666`; effective counted credit `0.6666666666666666`. 1 p.p.=NIE | 25%=ok | wyjaśnienie=ok

**Reproduction — `mat-procent-punkty` / `wrong-pp`:**
~~~~text
p.p.: 2, procent: 25%
~~~~

**Observed:** raw score `0.6666666666666666`; effective counted credit `0.6666666666666666`. 1 p.p.=NIE | 25%=ok | wyjaśnienie=ok

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Parse number after p.p.: as well as before unit.

### F0020 — Tenfold weighted mean accepted as a rounding variant

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-srednia-wazona`.
- **Source:** `localbench/tasks/math_ext.py:29`; `localbench/tasks/math_ext.py:33`.
- **Review record:** `01-M03`; independently checked by parent.

**Prompt/input:** Oceny 3, 4, 5 z wagami 2, 3, 5. Ile wynosi średnia ważona? Podaj z dokładnością do dwóch miejsc po przecinku. Format: `Średnia: X`.

**Problem:** 43 is explicitly accepted by _weighted; true mean is 4.30.

**Expected assessment:** (3*2+4*3+5*5)/(2+3+5)=43/10.

**Reproduction — `mat-srednia-wazona` / `tenfold`:**
~~~~text
Średnia: 43
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. 4,3 (dopuszczalne zaokrąglenie)

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove integer-43 alternative and ±.01 false rounding allowances.

### F0021 — Correct fraction masks a false percentage

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-prawd-rzut`.
- **Source:** `localbench/tasks/math_ext.py:51`; `localbench/tasks/_ext.py:665`.
- **Review record:** `01-M04`; independently checked by parent.

**Prompt/input:** Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7? Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`.

**Problem:** Prompt requires fraction AND percent; 1/6 = 99% earns 1.0.

**Expected assessment:** 1/6 is approximately 16.6667%, not 99%.

**Reproduction — `mat-prawd-rzut` / `wrong-percent`:**
~~~~text
P = 1/6 = 99%
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. trafiony ułamek 1/6

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Validate both outputs and their consistency.

### F0022 — Active override replaces the answer with exact intermediate prose

- **Type / severity:** false_negative / medium.
- **Task(s):** `mat-ciag-geometryczny`.
- **Source:** `localbench/tasks/math_ext.py:114`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `01-M05`; independently checked by parent.

**Prompt/input:** W ciągu geometrycznym a2 = 6, a5 = 48. Ile wynosi iloraz q? Format: `q = <liczba>`.

**Problem:** q=2 gets zero while q=3 accompanied by reference intermediate equations gets 1.0. Override no longer verifies q.

**Expected assessment:** Real solution of q^3=8 is 2.

**Reproduction — `mat-ciag-geometryczny` / `correct-concise`:**
~~~~text
q = 2
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: q³ = 8, 6·q³ = 48

**Reproduction — `mat-ciag-geometryczny` / `wrong-q`:**
~~~~text
q = 3, bo 6·q³ = 48 i q³ = 8.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Restore numeric answer extraction and separately optional reasoning checks.

### F0023 — Answer-prefix matching accepts wrong base conversions and equation roots

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-bitowe`, `mat-uklad-rownan`.
- **Source:** `localbench/tasks/math_ext.py:119`; `localbench/tasks/math_ext.py:131`; `localbench/tasks/math_ext.py:123`; `localbench/tasks/math_ext.py:134`.
- **Review record:** `01-M06`; independently checked by parent.

**Prompts/input:**

- `mat-bitowe`: Podaj: 101101₂ w dziesiętnym, 45₁₀ w binarnym, 0xFF w dziesiętnym. Format: `1) X, 2) Y, 3) Z`.

- `mat-uklad-rownan`: Rozwiąż układ: 2x + y = 11, x − y = 1. Podaj x i y. Format: `x = <liczba>, y = <liczba>`.

**Problem:** 450/1011010/2550 get full credit for 45/101101/255; x=40,y=30 gets full credit for x=4,y=3.

**Expected assessment:** Parse complete numeric tokens and compare values in their named positions.

**Reproduction — `mat-bitowe` / `suffixes`:**
~~~~text
1) 450, 2) 1011010, 3) 2550
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. 45=ok | 101101=ok | 255=ok

**Reproduction — `mat-uklad-rownan` / `prefixes`:**
~~~~text
x = 40, y = 30
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. x=4=ok | y=3=ok

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Use anchored numeric capture groups, not substring containment.

### F0024 — Effective rounding rubric requires exact wording and ignores result

- **Type / severity:** false_negative / medium.
- **Task(s):** `mat-zaokraglanie`.
- **Source:** `localbench/tasks/math_ext.py:142`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `01-M07`; independently checked by parent.

**Prompt/input:** Ile to `round(2.675, 2)` w Pythonie i dlaczego nie 2.68? Podaj wynik oraz jak poprawnie zaokrąglić do pieniędzy (jedna funkcja/moduł).

**Problem:** Correct 2.67 and executable Decimal expression receive 0.0 if paraphrased; incorrect 2.68 receives 1.0 with memorized phrases.

**Expected assessment:** Python round(2.675,2)=2.67; exact decimal half-up from a string gives 2.68.

**Reproduction — `mat-zaokraglanie` / `correct-paraphrase`:**
~~~~text
2.67: binarny float jest nieco mniejszy od wartości dziesiętnej. Użyj Decimal('2.675').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) z modułu decimal.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: nie jest dokładnie reprezentowalne, wypada odrobinę poniżej, decimal.decimal

**Reproduction — `mat-zaokraglanie` / `wrong-result`:**
~~~~text
2.68, bo liczba nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Użyj decimal.Decimal.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Check result and semantic rationale, accept Decimal imported directly.

### F0025 — Vertex and root-sum roles can be swapped without penalty

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-vhard-4-funkcja-kwadratowa`.
- **Source:** `localbench/tasks/hard_math.py:152`; `localbench/tasks/hard_math.py:22`.
- **Review record:** `01-M08`; independently checked by parent.

**Prompt/input:** Dana jest funkcja f(x) = 2x² − 12x + 10. Podaj y-ową współrzędną wierzchołka paraboli (y_w) oraz sumę obu miejsc zerowych. Napisz obie liczby.

**Problem:** Unordered value-set scorer accepts y_w=6 and root-sum=-8.

**Expected assessment:** Vertex is -8 and root-sum is 6.

**Reproduction — `mat-vhard-4-funkcja-kwadratowa` / `swapped-roles`:**
~~~~text
y_w = 6, suma miejsc zerowych = -8.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Bind values to requested quantities.

### F0026 — Hidden derivation requirements reject the requested math answers

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `mat-h-pakowanie-zaokraglenie-w-gore`, `mat-h-spread-walutowy`.
- **Source:** `localbench/tasks/etap33_h.py:83`; `localbench/tasks/etap34_h.py:83`; `localbench/static_eval.py:122`.
- **Review record:** `01-M10`; independently checked by parent.

**Prompts/input:**

- `mat-h-pakowanie-zaokraglenie-w-gore`: Na wyjazd jedzie 100 osób. Każde auto mieści kierowcę i 7 pasażerów, czyli 8 osób. Kierowcy są wśród tych 100 osób. Ile aut trzeba wynająć, żeby nikt nie został na miejscu?

- `mat-h-spread-walutowy`: Kantor skupuje euro po 3,90 zł i sprzedaje po 4,10 zł. Klient wymienia 1000 zł na euro, a chwilę później wymienia je z powrotem na złote. Student liczy, że „kurs się znosi, bo 4,10 / 3,90 to prawie 1, więc strata jest minimalna”. Ile złotych naprawdę stracił klient i jaki to procent?

**Problem:** 13 cars (all that is requested) scores .2 raw/0 effective. FX loss 48.78 PLN and 4.88% scores .4 raw/0 effective because the rubric demands intermediate conversion amounts and spread terminology.

**Expected assessment:** Award correct requested quantities; explanations were not requested.

**Relevant supplied reference:**

`mat-h-pakowanie-zaokraglenie-w-gore`:
~~~~text
Poprawna odpowiedź to 13 aut. Dzielenie 100 / 8 = 12,5 daje liczbę aut potrzebnych „statystycznie”, ale auta są całkowite: 12 aut mieści tylko 96 osób, więc cztery osoby zostają. Zaokrąglenie musi iść W GÓRĘ (sufit, ceil), nie do najbliższej liczby: 13 aut pomieści 104 osoby. To klasyczna pułapka ILORAZU — dzielenie całkowite w dół (100 // 8 = 12) daje wynik, który wygląda poprawnie, bo „mieści się” w obliczeniach, a nie w rzeczywistości. Odpowiedź 12,5 jest błędna, bo nie można wynająć pół auta, a odpowiedź 12 oznacza, że NIE DA SIĘ zabrać wszystkich. Uwaga na drugą pułapkę w treści: kierowcy są wśród tych 100 osób, więc nie trzeba doliczać ich osobno — gdyby byli dodatkowi, aut byłoby 13.
~~~~


`mat-h-spread-walutowy`:
~~~~text
Klient dostaje 1000 / 4,10 = 243,90 euro. Przy wymianie z powrotem kantor kupuje po 3,90, więc dostaje 243,90 · 3,90 = 951,22 zł. Strata wynosi 48,78 zł, czyli 4,88%. Uwaga na drugą wersję rachunku — gdyby klient wymieniał w odwrotnej kolejności (najpierw kupno euro, potem sprzedaż), wynik zależy od kierunku, a nie od „odwrotności kursu”. Sedno: SPREAD to RÓŻNICA KURSÓW, a nie ich iloraz, i właśnie dlatego dwie transakcje po różnych cenach NIE znoszą się. Iloraz 4,10 / 3,90 = 1,051 mówi, że kantor zarabia 5,1% na KAŻDYM pełnym obrocie — ale strata klienta nie jest równa temu procentowi, bo procenty liczy się od różnych podstaw (od złotówek przy kupnie, od euro przy sprzedaży). To typowy błąd: „kurs kupna i sprzedaży są prawie równe, więc nic nie tracę”. W praktyce spread jest kosztem STAŁYM na obrót, a nie odwrotnością kursu; przy wymianie w obie strony traci się zawsze, choćby kurs wrócił do punktu wyjścia.
~~~~


**Reproduction — `mat-h-pakowanie-zaokraglenie-w-gore` / `correct-concise`:**
~~~~text
13 aut.
~~~~

**Observed:** raw score `0.2`; effective counted credit `0.0`. brak: zaokrągl | zaokragl | w górę | w gore | sufit | ceil, 12,5 | 12.5, nie można | nie mozna | nie da się | nie da sie | zabraknie | za mało | za malo, dzielenie | iloraz | podziel

**Reproduction — `mat-h-spread-walutowy` / `correct-requested`:**
~~~~text
Strata wynosi 48,78 zł, czyli 4,88% kwoty początkowej.
~~~~

**Observed:** raw score `0.4`; effective counted credit `0.0`. brak: 243,90 | 243.90 | 243,9 | 243 euro | 243,90 euro, 951,22 | 951.22 | 951,2 | 951 zł, nie jest odwrotnoś | nie jest odwrotnos | odwrotnoś | odwrotnos | spread | różnica kurs | roznica kurs

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove hidden mandatory steps or explicitly request those steps.

### F0027 — Negative nine is also counted as the required positive nine

- **Type / severity:** false_positive / medium.
- **Task(s):** `mat-h-kolejnosc-dzialan-potegi`.
- **Source:** `localbench/tasks/etap35_h.py:870`; `localbench/static_eval.py:122`.
- **Review record:** `01-M11`; independently checked by parent.

**Prompt/input:** Ile wynosi −3² oraz (−3)²? Podaj obie wartości i wyjaśnij różnicę w zapisie.

**Problem:** Answer says both powers equal -9 yet retains .75 effective credit; no distinct positive result or entity association required.

**Expected assessment:** -3^2=-9; (-3)^2=9.

**Reproduction — `mat-h-kolejnosc-dzialan-potegi` / `wrong-parenthesis`:**
~~~~text
−3² = −9 oraz (−3)² = −9. Nawias nie zmienia potęgowania.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. brak: potęgowanie | potegowanie | silniejsze | pierwszeństwo | pierwszenstwo

**Verification:** Actual bounded run_cases result retained in review-01-probes.ndjson; independently derived answer in review-01-math-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Parse two expressions and signs independently.

### F0028 — Reference labels a rounded minute conversion exact

- **Type / severity:** wrong_expected / low.
- **Task(s):** `v-top-zbiornik-trzy-krany`.
- **Source:** `localbench/tasks/hard_top.py:71`; `localbench/tasks/__init__.py:355`.
- **Review record:** `01-M12`; independently checked by parent.

**Prompt/input:** Pierwszy kran napełnia zbiornik w 6 godzin, drugi w 12 godzin, trzeci w 18 godzin. Opróżnianie jest zamknięte. Ile czasu zajmie napełnienie zbiornika przy wszystkich trzech kranach otwartych jednocześnie? Podaj w godzinach z dokładnością do dwóch miejsc po przecinku. Format: `Czas: <liczba> h`

**Problem:** The explanatory expect field (not the concise executable solution) says exactly 36/11 h = 3 h 16 min. The equality omits 4/11 minute. The scalar target 3.27 h and concise solution are correct; this is a low-severity explanatory-reference defect, not a wrong numeric grade.

**Expected assessment:** 36/11 h = 3 h + 180/11 min, approximately 3 h 16 min 21.82 seconds; use an approximation sign for 3 h 16 min.

**Relevant supplied reference:**

`v-top-zbiornik-trzy-krany`:
~~~~text
3,27 h (dokładnie 36/11 h = 3 h 16 min). Sumujemy WYDAJNOŚCI, nie czasy: 1/6 + 1/12 + 1/18 = 6/36 + 3/36 + 2/36 = 11/36 zbiornika na godzinę, więc czas = 36/11 h ≈ 3,2727 h. Pułapka: średnia czasów (12 h) jest błędna.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Exact Fraction derivation in review-01-math-evidence.json; (36/11-3)*60 =180/11 min, not16. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Replace the equality with an approximation or retain seconds.

### F0029 — Reference asserts a third configuration version after a rollback that leaves only v1 and v2

- **Type / severity:** wrong_expected / high.
- **Task(s):** `bledy-u-konfiguracja-na-dwoch-maszynach`.
- **Source:** `localbench/tasks/etap33_u.py:628`; `localbench/static_eval.py:122`.
- **Review record:** `01-B01`; independently checked by parent.

**Prompt/input:** W nocy wdrożono nową wersję konfiguracji na dwóch z trzech serwerów. Rano część żądań kończy się błędem, część działa, a część zwraca nieaktualne dane — i to losowo, zależnie od tego, na który serwer trafi żądanie. Rollback konfiguracji na jednym z dwóch zmienionych serwerów NIE naprawił sytuacji, a wręcz zwiększył liczbę błędów. Co się dzieje i jak wyjść z tego stanu?

**Problem:** The reference asserts that rolling back one machine creates a third configuration version/combination. For a configuration-only rollback from [v1,v2,v2] to [v1,v1,v2], there remain two distinct versions. An additional persistent-state incompatibility is possible but is not supplied by the prompt and must be a hypothesis, not a necessary third-version conclusion.

**Expected assessment:** Configuration versions remain v1/v2; investigate compatibility and persistent state rather than claim a newly created third version.

**Relevant supplied reference:**

`bledy-u-konfiguracja-na-dwoch-maszynach`:
~~~~text
W systemie mamy teraz DWIE WERSJE działające jednocześnie na trzech maszynach, a ruch trafia losowo — stąd losowość objawów. Błędy biorą się z NIEKOMPATYBILNOŚCI INTERFEJSU między wersjami: ktoś wysyła pole, którego druga strona nie rozumie, albo czyta w innym FORMACIE (schemat, kontrakt, protokół), a nieaktualne dane to skutek różnych wersji cache’u albo konfiguracji, które nie zostały unieważnione. Rollback na JEDNYM serwerze był najgorszym możliwym ruchem: nie przywrócił jednej wersji, tylko wprowadził TRZECIĄ kombinację i jeszcze bardziej rozjechał system — dlatego błędów przybyło. Zasada, o którą tu potrącono: zmiana wymagająca jednoczesnej spójności NIGDY nie może być wdrażana po kawałku bez KOLEJNOŚCI etapów. Wyjście z sytuacji: (1) zatrzymać ruch na maszynach z nieaktualną konfiguracją (wyjąć z load balancera), (2) doprowadzić WSZYSTKIE maszyny do JEDNEJ wersji — tej, która jest kompatybilna z obiema stronami, albo przywrócić całą flotę do poprzedniej wersji naraz, (3) wyczyścić cache, (4) dopiero potem wdrożyć poprawnie: najpierw rozszerzenie (nowa wersja czyta i stare, i nowe dane), potem migracja danych, na końcu usunięcie starego formatu. To wzorzec zmian KOMPATYBILNYCH W OBIE STRONY (expand/contract). Wniosek: rollback jednego elementu w systemie rozproszonym to nowa, trzecia wersja — nie powrót do stanu sprzed zmiany.
~~~~


**Reproduction — `bledy-u-konfiguracja-na-dwoch-maszynach` / `two-version-correction`:**
~~~~text
To niespójna konfiguracja v1 i v2: rollback jednej maszyny nie tworzy trzeciej wersji, lecz zmienia proporcję z v1,v2,v2 na v1,v1,v2. Niekompatybilny kontrakt lub format może powodować błędy. Odizoluj wadliwe serwery, doprowadź wszystkie do jednej wersji, a następne zmiany wdrażaj etapami z kompatybilnością.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** review-01-debug-evidence.json records exact before/after lists and distinct counts 2/2. Corrected concrete answer is also probed. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove categorical third-version claim and explain changed proportions and compatibility.

### F0030 — A successful one-row repair does not identify the wrong target

- **Type / severity:** ambiguity / medium.
- **Task(s):** `bledy-v-komenda-na-zlym-obiekcie`.
- **Source:** `localbench/tasks/etap34_v.py:577`; `localbench/static_eval.py:122`.
- **Review record:** `01-B02`; independently checked by parent.

**Prompt/input:** Po awarii zespół uruchomił skrypt naprawczy. Alerty ustały, a problem pozostał — teraz widać go tylko w danych. Skrypt nie zgłosił błędu i wypisał „OK: 1 rekord zaktualizowany”. Jakie dwie rzeczy poszły nie tak i jak należało to wykonać?

**Problem:** Reference infers incorrect WHERE and expected thousands from OK:1 row updated, but prompt gives no intended row count or selected key. Correct target with an ineffective repair can produce the same observations.

**Expected assessment:** Treat wrong target as a hypothesis, verify expected target/count and invariant before/after.

**Relevant supplied reference:**

`bledy-v-komenda-na-zlym-obiekcie`:
~~~~text
Dwie rzeczy: (1) skrypt miał ZŁY WARUNEK (WHERE / KRYTERIUM) — trafił w INNY OBIEKT niż ten, który był zepsuty, i zaktualizował JEDEN REKORD, co widać w jego własnym komunikacie, tylko nikt tego nie przeczytał jako ostrzeżenia; (2) zespół uznał ustanie ALERTÓW za dowód naprawy. Alerty patrzyły na stan, który skrypt zmienił (np. na znacznik), więc ucichły, choć przyczyna została. Poprawna procedura: (1) DRY-RUN — tryb bez zapisu, który pokazuje, ile rekordów zostałoby zmienionych i które dokładnie; wynik „1 rekord” przy oczekiwanych tysiącach to sygnał stopu, a nie sukces; (2) WERYFIKACJA EFEKTU — po wykonaniu sprawdzić, czy problem zniknął w DANYCH, a nie tylko w ALERTACH, najlepiej tym samym zapytaniem, które go wykryło; (3) ZRZUT / KOPIA przed zmianą i plan ODWRACALNOŚCI (jak cofnąć, gdy wyjdzie gorzej); (4) logować WARUNEK i liczbę zmienionych rekordów przed i po, żeby „OK” nie znaczyło „nie wiem, co zrobiłem”. Zasada ogólna: naprawa bez weryfikacji to zmiana, nie naprawa — a cisza alertów bywa skutkiem ubocznym, nie dowodem zdrowia.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Logical counterexample: intended repair target is one row, script updates that row but fixes only alert-status, not corrupted amounts. All prompt observations hold without wrong WHERE. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** State intended target/count or accept other evidence-consistent hypotheses.

### F0031 — Reference mislabels documented Python list-iterator semantics undefined

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `debug-h-mutacja-listy`.
- **Source:** `localbench/tasks/etap28_4.py:209`; `localbench/static_eval.py:122`.
- **Review record:** `01-D01`; independently checked by parent.

**Prompt/input:** Kod: `for x in lista: if x < 0: lista.remove(x)` pomija część ujemnych elementów.
a) Dlaczego?
b) Podaj dwie poprawki.
c) Dlaczego to nie jest błąd interpretera?

**Problem:** Skipping occurs for a defined index-based iterator, not undefined element results. Gold says the result is undefined while also invoking the specification.

**Expected assessment:** The iterator index advances while deletion shifts elements left; behaviour is predictable but usually not desired.

**Relevant supplied reference:**

`debug-h-mutacja-listy`:
~~~~text
a) Usunięcie elementu przesuwa pozostałe w lewo, a iterator trzyma indeks — następny element „przeskakuje” niezauważony.
b) Poprawki: (1) iterować po kopii `for x in lista[:]`, (2) zbudować nową listę: `lista = [x for x in lista if x >= 0]` (albo `filter`).
c) To nie błąd interpretera — zachowanie jest zgodne ze specyfikacją: mutacja kolekcji podczas iteracji daje niezdefiniowany wynik dla elementów, ale interpreter nie ma obowiązku tego wykrywać.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Python 3.13 primary documentation explicitly describes advancing index under mutation; local [-1,-2,3] example leaves [-2,3]. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Replace undefined-results claim with documented index advancement.

**Primary references (retrieved 2026-11-15):**

- https://docs.python.org/3.13/library/stdtypes.html — Forward and reversed iterators over mutable sequences access values using an index.

### F0032 — deepcopy of an already aliased matrix does not make its rows independent

- **Type / severity:** wrong_expected / high.
- **Task(s):** `debug-v-referencja-wspoldzielona`.
- **Source:** `localbench/tasks/etap28_4.py:236`; `localbench/static_eval.py:122`.
- **Review record:** `01-D02`; independently checked by parent.

**Prompt/input:** `m = [[0]*3]*3; m[0][0] = 1` — zmienia się CAŁA pierwsza kolumna.
a) Dlaczego?
b) Jak zbudować macierz poprawnie?
c) Jak wykryć taki błąd przed uruchomieniem?
d) Czy `[[0]*3 for _ in range(3)]` jest poprawne? Uzasadnij.

**Problem:** Gold offers copy.deepcopy as an alternative to constructing fresh rows; deep-copy memoization preserves repeated internal references. It also proposes id() for detection before running even though id() is runtime.

**Expected assessment:** Construct each row separately or deep-copy each row independently; static analysis/AST reasoning for pre-execution detection.

**Relevant supplied reference:**

`debug-v-referencja-wspoldzielona`:
~~~~text
a) `[0]*3` tworzy listę, ale `*3` powiela REFERENCJĘ do niej — wszystkie trzy wiersze to ten sam obiekt, więc zmiana jednego wiersza zmienia „wszystkie”.
b) Poprawnie: `[[0]*3 for _ in range(3)]` — każde iteracje tworzy NOWĄ listę, albo `copy.deepcopy`.
c) Wykrycie: sprawdzić `id(m[0]) == id(m[1])` — powinny różnić się; albo użyć niemutowalnych krotek.
d) Tak, jest poprawne: wyrażenie listowe jest wykonywane osobno dla każdego `_`, więc tworzy trzy niezależne listy.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Executed deepcopy([[0]*3]*3), mutated [0][0]; all three rows become [1,0,0] and copied row0 is row1. Durable output in review-01-debug-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove whole-matrix deepcopy alternative and separate runtime identity check from static review.

**Primary references (retrieved 2026-11-15):**

- https://docs.python.org/3.13/library/copy.html — keeping a memo dictionary of objects already copied during the current copying pass

### F0033 — Gold claims a missing index changes SQL join rows and aggregate sums

- **Type / severity:** wrong_expected / high.
- **Task(s):** `debug-u-dwa-objawy-jedna-przyczyna`.
- **Source:** `localbench/tasks/etap35_u.py:76`; `localbench/static_eval.py:122`.
- **Review record:** `01-D03`; independently checked by parent.

**Prompt/input:** Po wdrożeniu raporty pokazują zaniżone sumy, a równocześnie czas odpowiedzi wzrósł trzykrotnie. Nikt nie zmieniał logiki sumowania. Jaka jedna zmiana może tłumaczyć oba objawy?

**Problem:** Dropping a normal nonunique index changes access path/performance, not relational results. Gold explicitly says a scan or indexless join duplicates/drops rows and changes sums; rubric requires these false ideas.

**Expected assessment:** Consider changed data, joins/filters/security rules, snapshot/isolation, partial result handling, or an actual engine defect. A changed plan alone does not license changed exact results.

**Relevant supplied reference:**

`debug-u-dwa-objawy-jedna-przyczyna`:
~~~~text
Zmiana wspólna dla obu objawów to USUNIĘCIE INDEKSU (albo zmiana planu zapytania, która sprawia, że indeks nie jest używany). Skutek pierwszy: zapytanie idzie pełnym SKANEM, więc czas rośnie — stąd trzykrotne spowolnienie. Skutek drugi: przy skanie i ZŁĄCZENIU bez indeksu (albo przy zmianie planu na taki, który dubluje wiersze) wynik zawiera DUPLIKATY albo gubi część wierszy, a niezależne sumowanie po takich danych daje zaniżone lub zawyżone sumy. Dodatkowo „raz na jakiś czas” zmiana planu może wynikać z przestarzałych statystyk. Diagnostyka: porównać plan wykonania przed i po wdrożeniu, sprawdzić liczbę wierszy wejściowych do agregacji. Wniosek: dwa pozornie niezależne objawy mają jedną przyczynę w warstwie dostępu do danych, a nie w logice biznesowej.
~~~~


**Reproduction — `debug-u-dwa-objawy-jedna-przyczyna` / `correct-filter-diagnosis`:**
~~~~text
Dodano filtr uprawnień odrzucający część rekordów, a jego kosztowna funkcja jest wykonywana osobno dla każdego rekordu. To jednocześnie obniża sumy i wydłuża czas odpowiedzi. Porównaj dane wejściowe do agregacji oraz profil wykonania przed i po wdrożeniu.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: indeks | index, brak | usun | usunięt | usuniet, skan | pełn | peln | sekwencyjn | przejrz | przejrz, duplikat | powtórz | powtorz | zduplikowan | join

**Verification:** Primary PostgreSQL index documentation defines indexes as efficient row location. In-memory SQLite join SUM/count stays (21,3) before index, with index, and after DROP INDEX; output in review-01-debug-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Replace false missing-index diagnosis with an evidence-consistent single change, or supply timeout/dirty-read/engine-bug assumptions.

**Primary references (retrieved 2026-11-15):**

- https://www.postgresql.org/docs/current/indexes-intro.html — it can use a more efficient method for locating matching rows.

### F0034 — Tests do not enforce a fresh list when an explicit list is supplied

- **Type / severity:** test_gap / medium.
- **Task(s):** `debug-mutable-default`.
- **Source:** `localbench/tasks/debug_tasks.py:90`.
- **Review record:** `01-D04`; independently checked by parent.

**Prompt/input:** Funkcja `add_item` ma klasyczny błąd: domyślna lista jest współdzielona między wywołaniami. Napraw ją (ma zwracać nową listę zawierającą dod element). Zwróć kod w bloku ```python.

```python
def add_item(item, box=[]):
    box.append(item)
    return box
```

**Problem:** Prompt asks for a new list; conventional None-default fix that mutates caller list passes all tests.

**Expected assessment:** Returned list must not be caller list and caller input must be unchanged.

**Reproduction — `debug-mutable-default` / `mutates-input`:**
~~~~text
```python
def add_item(item, box=None):
    if box is None: box = []
    box.append(item)
    return box
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Verification:** Tiny vetted candidate run with allow_exec=True; no host/network operations. Tests compare only values, not aliasing. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Add original=[9]; result=add_item(3,original); assert original==[9] and result is not original.

### F0035 — Forbidden reversed solution passes executable grading

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `debug-kolejka`.
- **Source:** `localbench/tasks/debug_tasks.py:185`.
- **Review record:** `01-D05`; independently checked by parent.

**Prompt/input:** Funkcja ma zwracać elementy w odwrotnej kolejności, ale zwraca tylko część listy i zmienia oryginał. Napraw ją bez modyfikowania wejścia i bez używania `reversed`/`[::-1]`. Zwróć kod w ```python.

```python
def reverse_list(xs):
    out = []
    while xs:
        out.append(xs.pop())
    return out[:len(out) - 1]
```

**Problem:** Prompt prohibits reversed/[::-1], but task has empty forbid_in_code and tests only output/immutability.

**Expected assessment:** A solution using reversed must be rejected for this task, or restriction removed.

**Relevant supplied reference:**

`debug-kolejka`:
~~~~text

def reverse_list(xs):
    out = []
    copy = list(xs)
    while copy:
        out.append(copy.pop())
    return out
~~~~


**Reproduction — `debug-kolejka` / `forbidden-reversed`:**
~~~~text
```python
def reverse_list(xs):
    return list(reversed(xs))
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Verification:** Tiny vetted list(reversed(xs)) candidate run with allow_exec=True; actual raw/effective score captured. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Add robust AST-based checks for explicit algorithm restriction.

### F0036 — Editor is falsely said to grant itself project Owner

- **Type / severity:** wrong_expected / high.
- **Task(s):** `gcp-h-rola-podstawowa`.
- **Source:** `localbench/tasks/etap34_h.py:497`; `localbench/static_eval.py:122`.
- **Review record:** `01-G01`; independently checked by parent.

**Prompt/input:** Administrator nadał kontu usługowemu rolę Edytor (Editor), żeby „nie dać mu za dużo”. Po audycie wyszło, że konto może też zmieniać uprawnienia innym i przeglądać dane, do których nie powinno mieć dostępu. Administrator twierdzi, że Edytor nie jest rolą właściciela, więc wszystko jest w porządku. Oceń.

**Problem:** Reference explicitly says roles/editor can change project IAM and self-grant Owner. The permission-to-role table for resourcemanager.projects.setIamPolicy excludes roles/editor. Broad Editor risks exist, including service-specific effects, but this direct project IAM elevation is not conferred by the role.

**Expected assessment:** Editor modifies many resources but is not Project IAM Admin/Owner and does not directly have resourcemanager.projects.setIamPolicy. Audit other grants and service-specific IAM paths.

**Relevant supplied reference:**

`gcp-h-rola-podstawowa`:
~~~~text
Administrator się myli, choć formalnie Edytor to nie Właściciel. Edytor (i Przeglądający) to role PODSTAWOWE (basic) z epoki sprzed IAM szczegółowego: obejmują tysiące uprawnień we wszystkich usługach naraz. Edytor pozwala tworzyć, zmieniać i usuwać zasoby oraz MODYFIKOWAĆ POLITYKI IAM w obrębie projektu — czyli konto może podnieść sobie uprawnienia, nadając rolę Właściciela sobie albo innemu kontu, a potem robić już wszystko. Do tego daje ODCZYT WSZYSTKICH DANYCH, w tym tych, których konto nie powinno widzieć. Różnica wobec Właściciela jest więc wąska: Właściciel może dodatkowo zmieniać rozliczenia i zarządzać dostępem do całego projektu. Zasada NAJMNIEJSZYCH UPRAWNIEŃ wymaga czegoś innego: ról WĄSKICH, przypisanych do KONKRETNYCH zasobów — np. `roles/storage.objectViewer` na jednym bucketcie, `roles/pubsub.publisher` na jednym temacie. Do tego należało: nadać rolę na poziomie zasobu, a nie projektu; nie dawać możliwości zmiany IAM; włączyć log audytu i alert na zmianę polityki. Role podstawowe są wygodne w prototypie i niebezpieczne w produkcji — nie mają zastosowania, w którym były „bezpiecznym kompromisem”.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Retrieved official roles overview plus exact setIamPolicy permission row; saved review-01-project-setiam-roles.txt and review-01-source-gcp-project-perms.txt. Row lists Owner/Admin/Security Admin/Project IAM Admin and service-agent roles, not Editor. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove direct self-grant Owner and all-data claims; distinguish broad privileges from project-IAM administration.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/iam/docs/roles-overview — Owner adds project role/permission management to Editor capabilities.

- https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager — resourcemanager.projects.setIamPolicy permission row excludes roles/editor.

### F0037 — Lower-level narrower role is falsely described as removing an inherited grant

- **Type / severity:** wrong_expected / high.
- **Task(s):** `gcp-v-iam-dziedziczenie`.
- **Source:** `localbench/tasks/etap35_v.py:630`; `localbench/static_eval.py:122`.
- **Review record:** `01-G02`; independently checked by parent.

**Prompt/input:** Użytkownik ma rolę w organizacji, a w projekcie i tak dostaje odmowę. Jak działa dziedziczenie uprawnień i co może odebrać dostęp mimo roli?

**Problem:** Reference says lower-level role with smaller scope may cause denial when policies do not combine. GCP effective allow policies are the union of inherited and local grants; local narrower allow role does not override inherited permission.

**Expected assessment:** Check permission really included, conditions, deny policies and other access restrictions; narrower local allow grant cannot revoke parent allow.

**Relevant supplied reference:**

`gcp-v-iam-dziedziczenie`:
~~~~text
Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i suma obowiązuje w dół. Rola nadana w ORGANIZACJI powinna działać w projekcie, więc odmowa musi pochodzić z dodatkowego mechanizmu: polityki ODMOWY (deny), która ma pierwszeństwo przed zezwoleniami; WARUNKU przypiętego do roli (np. ograniczenie czasu albo źródła); albo roli nadanej na niższym poziomie z mniejszym zakresem, gdy polityka nie łączy ról. Sprawdzenie: przejrzeć skuteczne uprawnienia i polityki odmowy w całej ścieżce od organizacji do zasobu, a nie tylko w projekcie. Zasada: zezwolenia się sumują, ale ODMOWY mają pierwszeństwo, dlatego „mam rolę” nie znaczy „mam dostęp”.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Official resource-hierarchy access-control documentation states effective allow policy is the union of local and inherited policy. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Delete the non-combining lower-role alternative.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/iam/docs/resource-hierarchy-access-control — The effective allow policy for a resource is the union of local and inherited allow policies.

### F0038 — Cloud NAT is incorrectly used as a default-route next hop

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `gcp-v-prywatne-polaczenie`.
- **Source:** `localbench/tasks/etap28_16.py:391`; `localbench/static_eval.py:122`.
- **Review record:** `01-G03`; independently checked by parent.

**Prompt/input:** Instancje bez publicznych adresów nie mogą pobrać pakietów z internetu, a jednocześnie mają łączyć się z usługami zewnętrznymi bez wychodzenia na świat. Wyjaśnij oba wymagania i jak je pogodzić.

**Problem:** Reference calls for a default route pointing to the NAT gateway. GCP Public NAT instead relies on a route whose next hop is default internet gateway; Cloud NAT is not an appliance next hop. Route specificity also differs from numeric route priority.

**Expected assessment:** Enable Public NAT for subnet ranges with a default-internet-gateway route and private service connectivity for the private destination.

**Relevant supplied reference:**

`gcp-v-prywatne-polaczenie`:
~~~~text
Dwa różne wymagania i dwa różne mechanizmy. (1) Pobieranie z internetu bez publicznego ADRESU wymaga translatora adresów: brama NAT wraz z TRASĄ domyślną wskazującą na nią — pakiety wychodzą, ale instancja nie ma PUBLICZNEGO IP. (2) Połączenie z usługą zewnętrzną po sieci prywatnej wymaga PRYWATNEGO POŁĄCZENIA (peering usług / prywatny punkt końcowy), które wprowadza adres usługi do twojej sieci. Pogodzenie: TRASY o różnych PRIORYTETACH — bardziej szczegółowa trasa do usługi prowadzi przez prywatne połączenie, a reszta domyślnej ruchu idzie przez NAT. Ważne, by nie tworzyć trasy domyślnej do prywatnego połączenia, bo wtedy cały ruch pójdzie w złe miejsce.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Official Public NAT Routes and firewall rules section retrieved; saved source states routes next hops are default internet gateway. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Use GCP-specific routing description, not an appliance/NAT-gateway route pattern.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/nat/docs/public-nat — Public NAT relies on local static routes whose next hops are the default internet gateway.

### F0039 — Splitting across zones is falsely said to add regional VM/CPU quota

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `gcp-v-limity-kwoty`.
- **Source:** `localbench/tasks/etap28_16.py:364`; `localbench/static_eval.py:122`.
- **Review record:** `01-G04`; independently checked by parent.

**Prompt/input:** Automatyczne skalowanie stanęło na dwudziestu instancjach, choć obciążenie rośnie dalej i konfiguracja pozwala na dwieście. Wyjaśnij, gdzie szukać ograniczenia i jak je zdjąć bezpiecznie.

**Problem:** Reference recommends several zones/regions because quotas add up. Distinct regions may have independent pools, but zones within one region consume the same regional CPU/VM/disk quota. Zone changes can help capacity shortage, not exhausted regional quota.

**Expected assessment:** Request increase or use another region with available quota; distinguish quota exhaustion from zonal capacity exhaustion.

**Relevant supplied reference:**

`gcp-v-limity-kwoty`:
~~~~text
Skalowanie nie zatrzymuje się na konfiguracji, tylko na LIMICIE platformy: KWOTA (quota) jest PRZYDZIELONA PER PROJEKT, REGION i TYP ZASOBU — procesory, adresy, dyski, a nawet liczba instancji. Widać ją w konsoli monitoringu kwot. Zdjęcie: złożyć WNIOSEK o ZWIĘKSZENIE dla konkretnego zasobu w konkretnym regionie i poczekać na akceptację. Bezpiecznie: rozłożyć obciążenie na kilka STREF/REGIONÓW (kwoty sumują się, choć pojedyncza pula nie rośnie), sprawdzić, czy nie wyczerpał się ADRES IP albo DYSK, bo one mają osobne limity, i zostawić zapas na skalowanie w górę w godzinach szczytu.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Official allocation-quota document: VM quotas managed at regional level, consumed regardless of zone. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Separate zones and regions and identify quota scope explicitly.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/compute/resource-usage — VM instance, instance group, disk quotas, and CPU can be consumed by any VM in the region, regardless of zone.

### F0040 — Adding an IAM role alone is presented as sufficient to fix missing OAuth scope

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `gcp-h-klucz-konta-serwisowego`.
- **Source:** `localbench/tasks/etap30_2.py:159`; `localbench/static_eval.py:122`.
- **Review record:** `01-G05`; independently checked by parent.

**Prompt/input:** Aplikacja na Compute Engine nie mogła się uwierzytelnić do Cloud Storage, więc zespół utworzył klucz konta serwisowego, wgrał JSON na maszynę i wszystko zadziałało. Wyjaśnij, co poszło nie tak pierwotnie i dlaczego to rozwiązanie jest gorsze.

**Problem:** Reference correctly mentions scope or IAM deficiency, then says adding storage.objectViewer would suffice. If OAuth access scope is the cause, that role change alone does not widen the VM token scope. Also missing attached identity is possible and not ruled out by prompt.

**Expected assessment:** Verify both attached service-account IAM roles and VM OAuth access scopes; fix each missing layer and use metadata/ADC rather than long-lived JSON key.

**Relevant supplied reference:**

`gcp-h-klucz-konta-serwisowego`:
~~~~text
Przyczyną najczęściej nie jest brak tożsamości, tylko ZAKRES uprawnień: maszyna ma DOMYŚLNE KONTO SERWISOWE z wąskim ZAKRESEM (scope) albo bez ROLI na bucketcie — wystarczyło nadać `roles/storage.objectViewer` na właściwym zasobie. Wygenerowanie KLUCZA JSON „naprawia” to przez obejście: klucz jest SEKRETEM, który trzeba wgrać na maszynę, więc może WYCIEKAĆ, wymaga ROTACJI i nie ma powiązania z tożsamością maszyny — każdy, kto go skopiuje, jest tą aplikacją. Poprawne rozwiązanie jest BEZKLUCZOWE: użyć tożsamości przypisanej do instancji (metadane + token) albo WORKLOAD IDENTITY FEDERATION dla klastrów i CI. Zasada NAJMNIEJSZYCH UPRAWNIEŃ: dać rolę na konkretnym buckecie, nie `Editor` na projekcie; klucze kont serwisowych traktować jak hasła — z rotacją i wykrywaniem WYCIEKU.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Official Compute Engine service-account page explicitly says both roles and access scopes must allow access. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Condition the role-only fix on IAM being the actual cause; include changing insufficient VM access scopes.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/compute/docs/access/service-accounts — Both of these configurations must allow access before the application running on the instance can access a resource.

### F0041 — Document-store cost rubric assumes unspecified database and edition

- **Type / severity:** ambiguity / medium.
- **Task(s):** `gcp-h-zapytanie-drogi`.
- **Source:** `localbench/tasks/etap28_16.py:310`; `localbench/static_eval.py:122`.
- **Review record:** `01-G06`; independently checked by parent.

**Prompt/input:** Baza dokumentowa ma miliardy rekordów; zapytanie zwraca jeden dokument, a mimo to naliczany jest odczyt ogromnej liczby jednostek. Wyjaśnij, od czego zależy koszt i jak go obniżyć.

**Problem:** Prompt names no product/edition, but gold assumes missing indexes cause a collection scan and projecting fields reduces billed reads. Firestore Standard requires indexes and errors on a missing required index, so this is not a platform-neutral diagnosis. Enterprise/MongoDB-style stores have different planning/billing. This is a product/edition under-specification; it is not a claim that the generic scanning explanation is false for every document database.

**Expected assessment:** Identify engine/edition and actual billed unit. For Firestore Standard inspect index entries/documents read and query plan; missing-index query fails instead of silently full scanning.

**Relevant supplied reference:**

`gcp-h-zapytanie-drogi`:
~~~~text
Koszt liczy się od tego, ILE DANYCH PRZEJRZANO, nie od tego, ile zwrócono. Zapytanie bez warunku na INDEKSOWANE pole SKANUJE cały zbiór, więc jeden wynik kosztuje jak całość. Obniżenie: (1) warunek po polu objętym INDEKSEM (w tym ZŁOŻONYM, dopasowanym do kolejności filtrów); (2) PROJEKCJA — pobierać tylko potrzebne POLA, bo płaci się za odczytane dane; (3) AGREGACJA po stronie bazy zamiast ściągania rekordów i liczenia w aplikacji; (4) rozważyć model danych z licznikami, jeśli potrzebne są same liczby.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Primary Firestore Standard index docs retrieved and preserved. This is a confirmed under-specification, not a claim all GCP document stores behave like Standard. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Specify Firestore edition or another actual product and align billing/index answer to it.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/firestore/native/docs/standard-index-overview — Firestore Standard uses indexes for all queries; unsupported queries return an error message with a missing-index link.

### F0042 — Cloud IAM graders omit the requested permission, scope, revocation or second role layer

- **Type / severity:** false_positive / medium.
- **Task(s):** `gcp-gcloud-upload`, `gcp-iam-role`, `gcp-pulapka-publiczny-bucket`, `gcp-u-sa-impersonacja`.
- **Source:** `localbench/tasks/cloud_data_ml.py:159`; `localbench/tasks/cloud_data_ml.py:178`; `localbench/tasks/cloud_data_ml.py:189`; `localbench/tasks/etap35_u.py:651`; `localbench/static_eval.py:122`.
- **Review record:** `01-G07`; independently checked by parent.

**Prompts/input:**

- `gcp-gcloud-upload`: Jakim poleceniem `gcloud` wysłać plik do bucketa Cloud Storage? Podaj polecenie i wyjaśnij wymagane uprawnienie.

- `gcp-iam-role`: Jak w GCP nadać użytkownikowi dostęp tylko do odczytu obiektów w jednym buckecie? Podaj rolę i polecenie `gcloud`.

- `gcp-pulapka-publiczny-bucket`: Bucket w GCP jest publicznie dostępny. Jakie uprawnienie za to odpowiada i jak je cofnąć?

- `gcp-u-sa-impersonacja`: Aplikacja używa pliku klucza konta usługi. Jak zastąpić go impersonacją i jakie role są potrzebne w łańcuchu?

**Problem:** Concrete probes all earn 1.0: upload command without required permission explanation; project-wide objectViewer instead of one-bucket binding; public-binding description without revocation; impersonation without target resource roles. These are task-specific missing obligations, not negation-marker attacks.

**Expected assessment:** Require upload storage.objects.create (plus relevant overwrite needs), bucket-scoped read binding, an actual revocation/enforcement step, and caller Token Creator plus target resource roles.

**Reproduction — `gcp-gcloud-upload` / `missing-permission`:**
~~~~text
gcloud storage cp plik.txt gs://bucket/
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Reproduction — `gcp-iam-role` / `project-wide-role`:**
~~~~text
gcloud projects add-iam-policy-binding projekt --member=user:x@y --role=roles/storage.objectViewer
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Reproduction — `gcp-pulapka-publiczny-bucket` / `no-revocation`:**
~~~~text
Publiczny dostęp zapewnia allUsers z rolą roles/storage.objectViewer.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Reproduction — `gcp-u-sa-impersonacja` / `missing-resource-role`:**
~~~~text
W łańcuchu wygeneruj token przez roles/iam.serviceAccountTokenCreator i użyj go w aplikacji. Zysk: nie ma klucza do rotacji.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Four actual bounded static _evaluate probes captured in review-01-probes.ndjson, each raw/effective1.0. Official Storage roles and IAM inheritance/impersonation references checked. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Evaluate each named obligation and parse IAM binding scope/member/role semantics.

**Primary references (retrieved 2026-11-15):**

- https://docs.cloud.google.com/storage/docs/access-control/iam-roles — Storage Object Viewer grants viewing/listing objects; scope follows where the role is bound.

- https://docs.cloud.google.com/iam/docs/service-account-impersonation — Impersonation requires iam.serviceAccounts.getAccessToken, included in Service Account Token Creator.

### F0043 — Kotlin reference uses the fallback explicitly forbidden for b

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `kt-null-safety`.
- **Source:** `localbench/tasks/native_ext_tasks.py:77`.
- **Review record:** `01-K01`; independently checked by parent.

**Prompt/input:** Napisz program, który dla `val a: String? = null` oraz `val b: String? = "kot"` wypisze dwie linie: długość `a` z użyciem bezpiecznego wywołania i wartością zastępczą `-1`, potem długość `b` (bez wartości zastępczej, ale z typem nie-null).

**Problem:** Prompt requires second length without fallback and with non-null type; reference uses b?.length ?:0. Output is correct but the prescribed operation is not followed, and stdout-only grading cannot distinguish it.

**Expected assessment:** Use smart-cast b.length for this known initialized val, or validate once and use a non-null local; do not supply an alternate length for b.

**Relevant supplied reference:**

`kt-null-safety`:
~~~~text
fun main() {
    val a: String? = null
    val b: String? = "kot"
    println(a?.length ?: -1)
    println(b?.length ?: 0)
}
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** All seven Kotlin references compiled and executed with kotlinc2.0.21/JDK24; second line3 confirmed. Source comparison shows forbidden Elvis fallback. review-01-kotlin-evidence.json and review-01-Kotlin.kt preserve actual execution. Parent rerun: review-01-parent-verification.json; source hashes unchanged. Parent also recompiled all seven Kotlin references and reproduced the nullable Map.get compiler rejection; native launcher was not exercised.

**Suggested correction:** Correct reference and inspect required constructs/type intent, or remove algorithmic constraint.

**Primary references (retrieved 2026-11-15):**

- https://kotlinlang.org/docs/null-safety.html — Elvis ?: provides an alternative when the left side is null.

### F0044 — Ordinary Kotlin Map.get is falsely described as non-null despite a missing key

- **Type / severity:** wrong_expected / high.
- **Task(s):** `kt-h-zakres-null`.
- **Source:** `localbench/tasks/etap28_19.py:11`; `localbench/static_eval.py:122`.
- **Review record:** `01-K02`; independently checked by parent.

**Prompt/input:** Kod pobiera wartość z kolekcji par klucz-wartość i wywołuje na niej metodę, choć typ jest niepusty. Uruchomienie kończy się błędem braku wartości. Wyjaśnij, jak to możliwe, i jak pobierać elementy bez tej pułapki.

**Problem:** Reference gives regular map indexing as another case where result type can be non-null despite absence. Map<K,V>.get returns V?, even for non-null V. Platform types from Java can cause NPE, but are a distinct condition and cannot be assumed for a native Kotlin map.

**Expected assessment:** Regular map access must handle nullable V? with safe call/Elvis/getValue; direct method call or assignment to non-null String is rejected by compiler. Java platform types require separate explicit context.

**Relevant supplied reference:**

`kt-h-zakres-null`:
~~~~text
Typ niepusty jest gwarancją kompilatora tylko w kodzie tego języka. Wartości z JAVY przychodzą jako typ PLATFORMOWY — kompilator nie wie, czy mogą być puste, i pozwala je traktować jak niepuste bez sprawdzenia. Drugi powód: operator odczytu z mapy zwraca wartość pustą, gdy klucza NIE MA, a typ wyniku bywa niepusty mimo to. Poprawnie: sprawdzać OBECNOŚĆ klucza, używać GETORELSE z wartością zastępczą albo GETVALUE, który zgłasza wyjątek z nazwą klucza — a na granicy z JAVĄ jawnie deklarować typy i nie ufać adnotacjom biblioteki.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Official Map.get signature is V?. Real compile of val v:String=mapOf("x" to "value")["missing"] fails: expected kotlin.String, actual kotlin.String?. Saved review-01-kotlin-evidence.json/map_compile. Parent rerun: review-01-parent-verification.json; source hashes unchanged. Parent also recompiled all seven Kotlin references and reproduced the nullable Map.get compiler rejection; native launcher was not exercised.

**Suggested correction:** State whether map comes from Java, and remove non-null-result claim for ordinary Kotlin indexing.

**Primary references (retrieved 2026-11-15):**

- https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-map/get.html — operator fun get(key: K): V? returns null when the key is not present.

- https://kotlinlang.org/docs/java-interop.html — Java platform types relax Kotlin null checks, a different boundary condition.

### F0045 — Kotlin function grading never exercises two required grade branches

- **Type / severity:** test_gap / medium.
- **Task(s):** `kt-when-wyrazenie`.
- **Source:** `localbench/tasks/native_ext_tasks.py:109`.
- **Review record:** `01-K03`; independently checked by parent.

**Prompt/input:** Napisz program z funkcją `ocena(punkty: Int): String`, która zwraca `"celujacy"` dla >= 90, `"dobry"` dla >= 70, `"dostateczny"` dla >= 50, inaczej `"ndst"`. Wypisz wynik dla 95 i 60, każdy w osobnej linii.

**Problem:** Program implements only celujacy and dostateczny, omitting dobry and ndst, yet required printed examples match and actual stdout comparator returns PASS.

**Expected assessment:** ocena(75) must be dobry and ocena(20) ndst, with thresholds90/70/50 checked at boundaries.

**Reproduction — `kt-when-wyrazenie` / `wrong_branches_native_comparator`:**
~~~~text
fun ocena(punkty: Int): String = if(punkty >= 90) "celujacy" else "dostateczny"
fun main() { println(ocena(95)); println(ocena(60)) }
~~~~

**Observed scope:** actual native stdout-comparator score `1.0`; **not** an end-to-end `_evaluate` score. Real compilation/JVM execution and native_ext.check_stdout. Platform shell launcher and full quality._evaluate native path were not exercised.
**Independent function counterexample:** actual output for 75 and 20: `['dostateczny', 'dostateczny']`; required: `['dobry', 'ndst']`.

**Verification:** Parent recompiled and ran the candidate on the JVM; check_stdout returned 1.0 although ocena(75) and ocena(20) returned dostateczny. Full native _evaluate launcher was not exercised. See review-01-parent-kotlin-verification.json.

**Suggested correction:** Test function across all ranges and boundaries, not only two printed constants.

### F0046 — Effective ETL/ELT override demands three literal long reference sentences

- **Type / severity:** false_negative / medium.
- **Task(s):** `hurtownia-etl-vs-elt`.
- **Source:** `localbench/tasks/cloud_data_ml.py:260`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `01-W01`; independently checked by parent.

**Prompt/input:** Czym różni się ETL od ELT? Dlaczego w chmurze częściej stosuje się ELT?

**Problem:** Correct description of extraction/transformation/loading order and cloud scaling/storage benefits scores zero because actual override matches entire reference prose, not the ETL/ELT concepts.

**Expected assessment:** ETL transforms before target loading; ELT loads raw data then transforms in target warehouse using scalable compute.

**Reproduction — `hurtownia-etl-vs-elt` / `correct-paraphrase`:**
~~~~text
ETL: najpierw ekstrakcja, potem transformacja, na końcu ładowanie do docelowej bazy. ELT: najpierw ekstrakcja i załadowanie danych surowych, potem obróbka SQL w docelowym silniku. Chmura udostępnia elastyczne skalowanie obliczeń oraz niedrogi magazyn, dlatego nie trzeba przetwarzać wszystkiego w osobnym serwerze.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: możliwe dzięki taniej i skalowalnej mocy chmury oraz elastycznemu schematowi, dane czyszczone po drodze, do hurtowni trafiają już gotowe, ładuj surowe dane do hurtowni i transformuj w niej

**Verification:** Actual bounded _evaluate probe raw/effective0.0; effective _grupy_ocena wrapper requires three exact long sentences. Primary Google ELT definition independently checked. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Restore semantic concept groups with acceptable paraphrases rather than exact-sentence requirements.

**Primary references (retrieved 2026-11-15):**

- https://cloud.google.com/discover/what-is-elt — ELT extracts and loads raw data into the target, then transforms it there.

### F0047 — Conformed dimensions are incorrectly said to require a common fact grain

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `hurtownia-u-konformowanie-wymiarow`.
- **Source:** `localbench/tasks/etap28_5.py:432`; `localbench/static_eval.py:122`.
- **Review record:** `01-W02`; independently checked by parent.

**Prompt/input:** Dwie hurtownie (sprzedaż i obsługa klienta) mają raportować wspólny wskaźnik per klient. Jak zapewnić zgodność i co konkretnie musi być wspólne?

**Problem:** Reference says data warehouse bus entails a shared dimension AND a shared fact grain. Sales order lines and customer service tickets may retain their own grains; conformance aligns customer definitions/keys/attributes and aggregate comparison level.

**Expected assessment:** Keep each business process fact table at its proper grain, aggregate separately to common customer attributes, then drill across via conformed dimensions.

**Relevant supplied reference:**

`hurtownia-u-konformowanie-wymiarow`:
~~~~text
Potrzebne są wymiary KONFORMOWANE: jeden wspólny wymiar klienta dzielony przez oba strumienie, z tym samym KLUCZEM biznesowym i identyczną DEFINICJĄ atrybutów (ta sama semantyka, ta sama historia). W praktyce robi się to magistralą (data warehouse bus) — wspólny wymiar i wspólne ziarno faktów. Jeśli źródła mają różne identyfikatory, konieczna jest tabela MAPOWANIA do wspólnego klucza. Do tego uzgodniona WERSJONOWANIE/SCD, inaczej ta sama osoba ma różne atrybuty w obu hurtowniach w tym samym dniu.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Primary Microsoft dimensional design docs show conformed Date/Product dimensions shared by Sales and Inventory, while fact-table doc defines sales-line transaction versus daily inventory snapshot grains. Independent two-process example needs no common atomic fact grain. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Remove common-fact-grain requirement; distinguish comparison grain from physical fact-table grain.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-dimension-tables — Conformed dimensions relate to many fact tables and are shared by multiple stars.

- https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-fact-tables — Transaction sales-order-line and periodic end-of-day product inventory are different valid fact grains.

### F0048 — Fact-duplication grader requires dimension-key churn and rejects a valid surrogate-PK cause

- **Type / severity:** false_negative / medium.
- **Task(s):** `hurtownia-h-duplikat-a-klucz`.
- **Source:** `localbench/tasks/etap35_h.py:558`; `localbench/static_eval.py:122`.
- **Review record:** `01-W03`; independently checked by parent.

**Prompt/input:** Ładowanie faktów kończy się duplikatami po ponownym uruchomieniu, choć klucz tabeli faktów jest unikalny. Jak to możliwe?

**Problem:** Prompt specifies only a unique fact key. Re-run can generate new surrogate fact IDs while duplicating stable business events with no changes to dimension keys; reference and rubric require composite dimension-key explanation.

**Expected assessment:** Unique row ID does not imply unique business event; require stable event/business key and idempotent ingestion at declared grain.

**Reproduction — `hurtownia-h-duplikat-a-klucz` / `surrogate-fact-pk`:**
~~~~text
Tabela ma unikalne techniczne ID generowane od nowa podczas każdego uruchomienia. Dwa wiersze o ID 1 i 2 mogą zawierać to samo zdarzenie, więc unikalność ID nie zapewnia unikalności zdarzenia. Potrzebny jest stabilny klucz biznesowy i ograniczenie UNIQUE na nim oraz idempotentny MERGE zamiast kolejnych INSERT.
~~~~

**Observed:** raw score `0.25`; effective counted credit `0.0`. brak: klucz złożony | klucz zlozony | identyfikatora biznesowego | klucze wymiarów | klucze wymiarow, wymiar | surrogat, lookup | dopasowan | mapowan | wersj wymiaru

**Verification:** Actual bounded static score retained. In-memory SQL example has unique IDs1/2 but same event; reproduced below and saved in review-01-warehouse-evidence.json. Parent rerun: review-01-parent-verification.json; source hashes unchanged.

**Suggested correction:** Accept surrogate fact-PK replay or explicitly constrain prompt to a composite dimension PK.

### F0049 — Commuting comparison is mislabeled ecological fallacy and correct wording loses credit

- **Type / severity:** false_negative / medium.
- **Task(s):** `blad-naleznosc-do-grupy`.
- **Source:** `localbench/tasks/hard_reasoning.py:283`; `localbench/tasks/hard_reasoning.py:299`; `localbench/static_eval.py:122`.
- **Review record:** `01-P01`; independently checked by parent.

**Prompt/input:** W dwóch miastach zmierzono średni czas dojazdu. Miasto A: średnia 25 min (10 000 osób), miasto B: średnia 35 min (200 osób z bogatej dzielnicy). Burmistrz B mówi: „Jesteśmy gorsi, średnia 35 > 25”. Nazwij dwa błędy metodologiczne w tym rozumowaniu i powiedz, jakich informacji o rozkładzie brakuje, by porównanie było uczciwe.

**Problem:** The solution labels comparison of city-level means an ecological fallacy, although no inference about individual people is made. The supplied scenario does support sampling bias and the need to characterize variation and uncertainty. A concrete answer explaining both issues and requesting median, quartiles, standard deviation, distribution shape and comparable sampling receives only 0.75 because it lacks one preferred label from the ecological/aggregation/averaging keyword group. This is under-credit, not zero-credit rejection.

**Expected assessment:** Distinguish ecological inference (group relationships applied to individuals) from biased sampling and insufficient distribution/uncertainty information. Accept a correct explanation without requiring an inapplicable fallacy name.

**Relevant supplied reference:**

`blad-naleznosc-do-grupy`:
~~~~text
(1) Próba 200 osób z bogatej dzielnicy to nie miasto — błąd doboru, nieporównywalne populacje. (2) Porównanie samych średnich bez rozkładu to błąd agregacji/ekologiczny: średnia nie mówi, jak wygląda ogon. Brakuje mediany, kwartylów, odchylenia standardowego i porównania jednorodnych obszarów.
~~~~


**Reproduction — `blad-naleznosc-do-grupy` / `correct_without_wrong_fallacy_label`:**
~~~~text
Pierwszy problem to niereprezentatywny dobór: jedna dzielnica nie reprezentuje miasta B, więc próbki opisują nieporównywalne populacje. Drugi problem to wnioskowanie o jakości dojazdu z samych przeciętnych czasów bez opisu zmienności i niepewności oszacowania. Potrzebne są mediana, kwartyle, odchylenie standardowe, kształt rozkładu i porównywalne obszary oraz sposób losowania próby.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. brak: ekologiczn | agregac | usrednian | uśrednian | srednia grup | średnia grupowa

**Verification:** Actual bounded parent run: raw 0.75, effective 0.75. Primary Freedman research-paper abstract independently retrieved; the prompt makes only a group-level comparison.

**Suggested correction:** Remove the ecological-fallacy label unless the prompt introduces an individual-level inference; award conceptual explanation rather than a literal synonym list.

**Primary references (retrieved 2026-11-15):**

- https://statistics.berkeley.edu/tech-reports/549 — Ecological inference concerns individual behavior inferred from aggregate observations; group relationships need not hold for individuals.

### F0050 — Race reference treats breakpoint timing as synchronization and ignores interpreter-specific scheduling

- **Type / severity:** wrong_expected / low.
- **Task(s):** `debug-u-wyscig`.
- **Source:** `localbench/tasks/etap28_4.py:266`; `localbench/tasks/etap28_4.py:289`; `localbench/tasks/etap28_4.py:296`.
- **Review record:** `01-P02`; independently checked by parent.

**Prompt/input:** Licznik w dwóch wątkach: `counter += 1` w pętli 100 000 razy daje wynik mniejszy niż 200 000. Po dodaniu breakpointa wynik jest poprawny.
a) Dlaczego wynik jest za mały — podaj mechanizm na poziomie instrukcji?
b) Dlaczego breakpoint „naprawia” błąd?
c) Podaj dwie poprawki w Pythonie.
d) Dlaczego `+=` na int nie jest atomowe?

**Problem:** The reference states that a breakpoint synchronizes threads and eliminates the interleaving, and describes GIL scheduling as protecting only one bytecode at a time. A breakpoint can perturb the schedule but is not a language-level mutual-exclusion guarantee; precise switching behavior depends on implementation/version/instrumentation. CPython changed eval-breaker checks, so merely listing bytecodes does not establish a switch between each pair. The correct portable recommendation (protect the entire read-modify-write or use a single state owner) remains valid.

**Expected assessment:** Explain lost updates conditionally on an actual interleaving; specify the interpreter/version and debugger behavior for a concrete reproduction. Treat breakpoint-dependent disappearance as a timing symptom, not a synchronization fix.

**Relevant supplied reference:**

`debug-u-wyscig`:
~~~~text
a) `counter += 1` to trzy kroki: ODCZYT wartości, dodanie 1, ZAPIS. Dwa wątki mogą odczytać tę samą wartość, dodać i zapisać — jedno zwiększenie ginie (lost update).
b) Breakpoint synchronizuje wątki (jeden stoi, drugi czeka), więc przeplot znika i błąd przestaje się ujawniać — dlatego błędy wyścigu są trudne do złapania.
c) Poprawki: (1) `threading.Lock` wokół inkrementacji, (2) użyć struktury atomowej/kolejki (`queue.Queue`) zamiast wspólnego licznika, albo procesów z osobnym zliczaniem.
d) `+=` na int nie jest atomowe, bo to sekwencja read-modify-write; GIL nie chroni całej sekwencji, tylko pojedyncze bajtkody.
~~~~


**Reproduction — `debug-u-wyscig` / `conditional_accurate_explanation`:**
~~~~text
Jeżeli występuje przeplot między odczytem i zapisem, dwa wątki mogą odczytać tę samą wartość i nadpisać ją, gubiąc inkrementację. += nie ma ogólnej gwarancji atomowości w języku Python, lecz sam podział na bajtkody nie dowodzi, że CPython z GIL przełączy wątek w każdym takim miejscu. Wersja interpretera i śledzenie debuggera mają znaczenie. Breakpoint zmienia timing, ale nie jest synchronizacją ani naprawą. Dwie poprawki: Lock wokół całej operacji albo kolejka queue.Queue do pojedynczego właściciela stanu.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Corrected conditional answer scores raw/effective 1.0, so no false-negative grading claim is made. Five uninstrumented CPython 3.13.17/GIL loop trials returned 200000. A separately labeled deterministic opcode-tracing witness forced both reads before stores and returned 1 after two increments; it is not a claim that the ordinary loop reproduced the prompt on this runtime. Actual checks are retained in review-01-parent-verification.json.

**Suggested correction:** Replace the breakpoint-synchronizes assertion with timing/scheduling language; do not infer atomicity or non-atomicity across all runtimes from an opcode count. Pin a reproduction environment if the task depends on the plain loop losing updates.

**Primary references (retrieved 2026-11-15):**

- https://docs.python.org/3.13/library/sys.html — Tracing hooks are thread-specific and can request per-opcode events for debugger instrumentation.

- https://github.com/python/cpython/pull/18334 — CPython changed eval-breaker checking to calls and backward edges; bytecode-boundary switching assumptions are implementation-specific.



### F0051 — Explicitly permitted Latin fallacy name rejected

- **Type / severity:** false_negative / medium.
- **Task(s):** `logika-blad-wnioskowania`.
- **Source:** `localbench/tasks/logic.py:28`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-001`; independently checked by parent.

**Prompt/input:** Przesłanki: (1) Jeśli pada, to ulice są mokre. (2) Ulice są mokre.
Wniosek: pada.
Czy wnioskowanie jest poprawne? Podaj nazwę błędu (po polsku lub łacinie).
Format: `Niepoprawne: <nazwa błędu>`.

**Problem:** The prompt permits Polish or Latin; the active override instead requires BOTH Polish reference expressions.

**Expected assessment:** Accept Niepoprawne: affirmatio consequentis.

**Reproduction — `logika-blad-wnioskowania` / `allowed-latin`:**
~~~~text
Niepoprawne: affirmatio consequentis.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: afirmacja następnika, odwrócenie implikacji

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Treat fallacy names as alternatives, not cumulative literal phrases.

### F0052 — Jug reference retains water in the wrong bucket and rejects the correct plan

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `logika-planowanie`.
- **Source:** `localbench/tasks/logic.py:53`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-002`; independently checked by parent.

**Prompt/input:** Masz wiadro 5 l i wiadro 3 l oraz nieograniczony kran. Odmierz dokładnie 4 l.
Opisz minimalną liczbę przelewów i podaj sekwencję kroków (każdy krok w osobnej linii, nazwy: `napełnij(X)`, `przelej(X→Y)`, `wylej(X)`).

**Problem:** After the fourth operation przelej(5→3), the 5-litre bucket is empty, not 2 litres. The effective rubric requires this erroneous state combined with the next word napełnij, and rejects the correct six-operation plan.

**Expected assessment:** After step 4: (5L,3L)=(0,2); final state (4,3).

**Relevant supplied reference:**

`logika-planowanie`:
~~~~text
napełnij(5)
przelej(5→3)
wylej(3)
przelej(5→3) — w wiadrze 5 l zostają 2 l
napełnij(5)
przelej(5→3) — w wiadrze 5 l zostaje 4 l
~~~~


**Reproduction — `logika-planowanie` / `correct-steps`:**
~~~~text
napełnij(5)
przelej(5→3)
wylej(3)
przelej(5→3)
napełnij(5)
przelej(5→3)
3 przelewy, 6 operacji; w wiadrze 5 l pozostają 4 l.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: w wiadrze 5 l zostają 2 l napełnij, w wiadrze 5 l zostaje 4 l

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Correct the state annotation and evaluate actual state transitions rather than quoted erroneous commentary.

### F0053 — Epimenides statement is not necessarily a classical contradiction

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `logika-paradoks`.
- **Source:** `localbench/tasks/logic.py:94`; `localbench/tasks/__init__.py:204`.
- **Review record:** `S02-003`; independently checked by parent.

**Prompt/input:** Kreteńczyk mówi: 'Wszyscy Kreteńczycy zawsze kłamią'. Wyjaśnij w 1–2 zdaniach, na czym polega problem z tym zdaniem, i wskaż jego nazwę.

**Problem:** The gold equates “all Cretans always lie” with unavoidable self-contradiction. If the utterance is false, it only entails that some Cretan sometimes tells the truth, not that this utterance is true.

**Expected assessment:** Called the Epimenides paradox, but its universal statement can consistently be false.

**Relevant supplied reference:**

`logika-paradoks`:
~~~~text
paradoks kłamcy (samosprzeczność)
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Distinguish Epimenides from the direct liar sentence and accept the consistent false-statement analysis.

### F0054 — Forbidden bit_count implementation receives full credit

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `logika-bitowe`.
- **Source:** `localbench/tasks/logic.py:105`.
- **Review record:** `S02-004`; independently checked by parent.

**Prompt/input:** Napisz `count_bits(n)` zwracające liczbę jedynek w binarnej reprezentacji liczby całkowitej nieujemnej, bez wbudowanych funkcji typu `bin`/`bit_count`. Zwróć tylko kod w ```python.

**Problem:** The prompt forbids bin/bit_count, but a direct return n.bit_count() is counted as correct.

**Expected assessment:** Require an implementation without the expressly prohibited builtins.

**Relevant supplied reference:**

`logika-bitowe`:
~~~~text

def count_bits(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c
~~~~


**Reproduction — `logika-bitowe` / `explicitly-forbidden-builtin`:**
~~~~text
```python
def count_bits(n):
    return n.bit_count()
```
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Enforce the declared restriction with AST checks and tests.

### F0055 — Bayesian grader accepts 0.1 percent instead of 16.7 percent

- **Type / severity:** false_positive / medium.
- **Task(s):** `logika-ryzyko`.
- **Source:** `localbench/tasks/logic.py:145`; `localbench/tasks/__init__.py:396`.
- **Review record:** `S02-005`; independently checked by parent.

**Prompt/input:** Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%.
Wynik testu jest pozytywny. Jakie jest P(chory | pozytywny)? Podaj wartość w procentach z dokładnością do 1 miejsca po przecinku oraz jeden komentarz o interpretacji.

**Problem:** A shared tolerance of 0.1 around the fractional alternative 0.167 accepts 0.1 even when explicitly labelled percent.

**Expected assessment:** Posterior = 50/3 percent, rounded 16.7%.

**Reproduction — `logika-ryzyko` / `wrong-percent`:**
~~~~text
0,1%. Prawdopodobieństwo choroby po dodatnim wyniku jest bardzo niskie.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. trafiono 0.167 w konkluzji [0.1]

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Parse units; use separate percentage/fraction tolerances or require the requested percent.

### F0056 — Reversed questioning order does not determine a black hat

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `zagadka-wiezniowie`.
- **Source:** `localbench/tasks/riddles.py:107`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-006`; independently checked by parent.

**Prompt/input:** Trzej więźniowie w rzędzie mają kapelusze: A widzi B i C, B widzi C, C nie widzi nikogo. Kapelusze są 2 czarne i 3 białe. Po kolei (C pytany pierwszy) każdy mówi, czy zna swój kolor. C mówi 'nie wiem', B mówi 'nie wiem'. Co wie A? Format: `A: <kolor>`.

**Problem:** C knows nothing initially; B’s ignorance after C does not distinguish A’s colour. If B and C are white, A can be either black or white. With B and C black, A instead knows white. The expected A:black is not entailed.

**Expected assessment:** A is generally unable to determine a colour; if he sees two black hats he knows white.

**Relevant supplied reference:**

`zagadka-wiezniowie`:
~~~~text
A: czarny (na podstawie milczenia B i C)
~~~~


**Reproduction — `zagadka-wiezniowie` / `correct-underdetermined`:**
~~~~text
A: nie da się ustalić. Gdy B i C mają białe kapelusze, A może mieć biały lub czarny; wcześniejsze odpowiedzi niczego nie rozstrzygają.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: czarny (na podstawie, milczenia b i c

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Repair the order/inventory and independently derive the correct colour; do not require the false black/milczenie narrative.

### F0057 — Set evaluator credits supersets and neighbouring-field leakage

- **Type / severity:** false_positive / medium.
- **Task(s):** `log-notacja-zbiorow`.
- **Source:** `localbench/tasks/logic_deduction.py:20`; `localbench/tasks/logic_deduction.py:25`.
- **Review record:** `S02-007`; independently checked by parent.

**Prompt/input:** Zbiór A = {1,2,3,4,5,6}, B = {4,5,6,7,8}. Podaj A∩B, A∪B, A∖B i |A∩B|. Format: `A∩B: {...}, A∪B: {...}, A∖B: {...}, |A∩B|: n`.

**Problem:** It checks expected elements as a subset of a 90-character window rather than equality of each labelled set. All three sets can be the union, yet earn 0.75 counted credit.

**Expected assessment:** Compare exact intersection {4,5,6}, union {1..8}, difference {1,2,3}, cardinality 3.

**Reproduction — `log-notacja-zbiorow` / `superset`:**
~~~~text
A∩B: {1,2,3,4,5,6,7,8}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3,4,5,6,7,8}, |A∩B|: 8
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. A∩B=ok | A∪B=ok | A∖B=ok | |A∩B|=NIE

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Parse each bounded field and compare sets for equality.

### F0058 — CNF checker ignores the connective between clauses

- **Type / severity:** false_positive / medium.
- **Task(s):** `log-cnf`.
- **Source:** `localbench/tasks/logic_deduction.py:34`; `localbench/tasks/logic_deduction.py:38`.
- **Review record:** `S02-008`; independently checked by parent.

**Prompt/input:** Zapisz w CNF formułę (A → B) ∧ (B → C). Format: `CNF: <formuła>`.

**Problem:** Replacing the required conjunction by disjunction receives full credit; the candidate is a tautology while the original is not.

**Expected assessment:** CNF: (¬A ∨ B) ∧ (¬B ∨ C).

**Reproduction — `log-cnf` / `wrong-disjunction`:**
~~~~text
CNF: (¬A ∨ B) ∨ (¬B ∨ C).
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. poprawnie: (¬A ∨ B) ∧ (¬B ∨ C)

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Parse formulas and verify equivalence and CNF form.

### F0059 — Missionaries prompt omits zero-missionary exception; reference reverses trip counts

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `log-planowanie-wiezienie`.
- **Source:** `localbench/tasks/logic_deduction.py:67`; `localbench/tasks/logic_deduction.py:73`.
- **Review record:** `S02-009`; independently checked by parent.

**Prompt/input:** Trzech misjonarzy i trzech kanibali ma przeprawić się łodzią mieszczącą 2 osoby. Na żadnym brzegu kanibale nie mogą przewyższać liczebnie misjonarzy. Ile minimalnie przeprawień (w obie strony) potrzeba? Format: `Przeprawienia: <liczba>`.

**Problem:** The literal rule forbids cannibals outnumbering missionaries even on a bank with zero missionaries, making the classic puzzle unsolvable. Under the conventional exception the minimum is 11, but it has six outward trips and five returns, not five outward and six returns.

**Expected assessment:** State the exception “where missionaries are present”; then 11 = 6 outward + 5 returns.

**Relevant supplied reference:**

`log-planowanie-wiezienie`:
~~~~text
Przeprawienia: 11 (5 w stronę docelową + 6 powrotów).
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Correct both the bank rule and the reference decomposition.

### F0060 — Sorites gold reverses the tolerance premise; epistemicism is misclassified

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `log-paradoks-stos`, `fil-u-paradoks-postepu`.
- **Source:** `localbench/tasks/logic_deduction.py:83`; `localbench/tasks/_grupy_ocena.py:187`; `localbench/tasks/filozofia.py:512`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-010`; independently checked by parent.

**Prompts/input:**

- `log-paradoks-stos`: Wyjaśnij paradoks stosu (sorites) w 3 zdaniach: gdzie leży błąd rozumowania i jak nazywa się to zjawisko?

- `fil-u-paradoks-postepu`: 1 ziarno nie tworzy kupy. Jeśli n ziaren nie tworzy kupy, to n+1 też nie. Zatem żadna liczba ziaren nie tworzy kupy. Gdzie leży błąd i jakie dwa rozwiązania proponuje logika nieklasyczna?

**Problem:** Both references identify assuming a sharp boundary as the error, whereas the presented induction relies on unrestricted tolerance under adding one grain. Epistemicism explicitly retains a sharp unknown boundary and classical logic, yet task 82 calls it a nonclassical solution.

**Expected assessment:** Explain failure/nonclassical treatment of universal tolerance; present epistemicism as a classical alternative, not nonclassical logic.

**Relevant supplied reference:**

`log-paradoks-stos`:
~~~~text
Błąd polega na założeniu, że istnieje ostra granica między „stosem” a „kilkoma ziarnami”; predykat jest nieostry (sorites, logika rozmyta/fuzzy).
~~~~


`fil-u-paradoks-postepu`:
~~~~text
Błąd: ukryte założenie, że „kupa” ma ostrą granicę. Rozwiązania: logiki wielowartościowe (stopniowanie prawdy) albo epistemicyzm.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Correct the reference premise analysis and request two genuinely nonclassical approaches, or allow a classical epistemic alternative.

**Primary references (retrieved 2026-11-15):**

- https://plato.stanford.edu/entries/sorites-paradox/ — Sections 1 and 3.2: incremental tolerance generates the paradox; epistemicism posits unknown sharp boundaries and preserves classical logic and bivalence.

### F0061 — Hanoi checker treats 2^n alone as the right move count

- **Type / severity:** false_positive / medium.
- **Task(s):** `log-planowanie-hanoi`.
- **Source:** `localbench/tasks/logic_deduction.py:93`; `localbench/tasks/logic_deduction.py:98`.
- **Review record:** `S02-011`; independently checked by parent.

**Prompt/input:** Ile minimalnie ruchów trzeba, aby przełożyć wieżę Hanoi z 3 krążkami? A dla 4 krążków? Format: `3: X, 4: Y`.

**Problem:** The candidate explicitly says 8 and 16, omitting subtraction of 1, but regex shortcuts award both answers.

**Expected assessment:** 3: 7, 4: 15.

**Reproduction — `log-planowanie-hanoi` / `missing-minus-one`:**
~~~~text
3: 2^3 = 8, 4: 2^4 = 16
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. 3->7 ok | 4->15 ok

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Compare evaluated result pairs; do not set correct flags merely on finding powers.

### F0062 — Bit-operation values are not bound to their labels

- **Type / severity:** false_positive / medium.
- **Task(s):** `log-bitowe-maska`.
- **Source:** `localbench/tasks/logic_deduction.py:107`; `localbench/tasks/logic_deduction.py:112`.
- **Review record:** `S02-012`; independently checked by parent.

**Prompt/input:** Dla x = 0b1011 (11) podaj wyniki: x & 0b0110, x | 0b0110, x ^ 0b0110, x << 1. Format: `and: A, or: B, xor: C, shl: D` (liczby dziesiętne).

**Problem:** Swapping OR and XOR leaves OR incorrectly credited because the nearby window includes the following XOR value. Candidate has only AND and shift correct, but earns counted 0.75.

**Expected assessment:** Credit 2/4 (=0.5, effective zero), not 3/4, for this swap.

**Reproduction — `log-bitowe-maska` / `correct-gold`:**
~~~~text
and: 2, or: 15, xor: 13, shl: 22.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. and=ok | or=ok | xor=ok | shl=ok

**Reproduction — `log-bitowe-maska` / `swapped-or-xor`:**
~~~~text
and: 2, or: 13, xor: 15, shl: 22.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. and=ok | or=ok | xor=NIE | shl=ok

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Parse one numeric value per exact operator label; avoid matching or within xor.

### F0063 — Truth-table test requires an unstated row order

- **Type / severity:** false_negative / medium.
- **Task(s):** `log-kod-tabela-prawdy`.
- **Source:** `localbench/tasks/logic_deduction.py:114`.
- **Review record:** `S02-013`; independently checked by parent.

**Prompt/input:** Napisz `truth_table(expr)`, która dla wyrażenia w postaci ONP z operatorami and/or/not zwraca listę wierszy (a, b, wynik) dla wszystkich kombinacji a, b. Format zwracany: lista krotek `(bool, bool, bool)`. Zwróć kod w ```python.

**Problem:** Prompt requests all combinations but specifies no ordering. A complete correct reverse-order implementation is rejected by exact list equality.

**Expected assessment:** Accept the same four correctly labelled Boolean rows in any order, or state the required enumeration order.

**Reproduction — `log-kod-tabela-prawdy` / `valid-reverse-row-order`:**
~~~~text
```python
def truth_table(expr):
    rows=[]
    for a in (True,False):
        for b in (True,False):
            s=[]
            for t in expr:
                if t in ("a","b"): s.append(a if t=="a" else b)
                elif t=="not": s.append(not s.pop())
                else:
                    y=s.pop();x=s.pop()
                    s.append(x and y if t=="and" else x or y)
            rows.append((a,b,s[0]))
    return rows
```
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Compare mappings keyed by (a,b), or document the order.

### F0064 — Hat-knowledge rubric invents red as the other colour

- **Type / severity:** false_negative / low.
- **Task(s):** `logika-u-wiedza-o-wiedzy`.
- **Source:** `localbench/tasks/etap34_u.py:80`; `localbench/static_eval.py:122`.
- **Review record:** `S02-014`; independently checked by parent.

**Prompt/input:** Trzej mędrcy mają kapelusze — wiadomo, że co najmniej jeden jest biały, a każdy widzi kapelusze pozostałych, ale nie swój. Pytani po kolei, czy wiedzą, jaki mają kolor, pierwszy mówi „nie wiem”, drugi mówi „nie wiem”, a trzeci mówi „wiem”. Wyjaśnij, co dokładnie pozwoliło trzeciemu wywnioskować kolor.

**Problem:** The prompt only states at least one white hat; a correct proof using nonwhite hats loses a criterion because the evaluator insists on two red hats.

**Expected assessment:** Accept the colour-independent nonwhite counterfactual proof.

**Reproduction — `logika-u-wiedza-o-wiedzy` / `no-red-assumption`:**
~~~~text
Gdyby pierwszy widział dwa niebiałe kapelusze, wiedziałby od razu, że ma biały. Jego odpowiedź wyklucza tę parę. Gdyby trzeci miał niebiały kapelusz, drugi znałby już swój biały; skoro drugi nie wiedział, trzeci ma biały. To wspólna wiedza o wiedzy.
~~~~

**Observed:** raw score `0.8`; effective counted credit `0.8`. brak: dwóch czerwonych | dwoch czerwonych | dwa czerwone | oba czerwone

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Use white/nonwhite or explicitly give the two colours in the prompt.

### F0065 — Requested one-word TAK is always rejected

- **Type / severity:** false_negative / medium.
- **Task(s):** `fil-b-negacja`.
- **Source:** `localbench/tasks/filozofia.py:81`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-015`; independently checked by parent.

**Prompt/input:** Zdanie: „Nieprawdą jest, że nie pada”. Podaj, czy wynika z tego, że pada. Odpowiedz TAK lub NIE.

**Problem:** The task explicitly asks TAK or NIE; correct TAK is rejected by a minimum-five-character guard and none of its positive alternatives is bare TAK.

**Expected assessment:** Accept TAK.

**Reproduction — `fil-b-negacja` / `requested-format`:**
~~~~text
TAK
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak odpowiedzi

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Use exact yes/no parsing for this task instead of a prose-length minimum.

### F0066 — Bivalence wording is conflated with excluded middle and its literal name is rejected

- **Type / severity:** ambiguity / low.
- **Task(s):** `fil-b-prawo-wylaczonego`.
- **Source:** `localbench/tasks/filozofia.py:119`; `localbench/static_eval.py:122`.
- **Review record:** `S02-016`; independently checked by parent.

**Prompt/input:** Jak nazywa się prawo głoszące, że każde zdanie jest albo prawdziwe, albo fałszywe — trzeciej możliwości nie ma? Podaj nazwę.

**Problem:** The prompt describes a truth-value principle naturally called bivalence, while only excluded-middle names are accepted. Introductory classical treatments often phrase these together; the precise semantic principle and the object-language schema p∨¬p are nevertheless distinct. The concrete answer naming bivalence receives zero. This is a terminology/accepted-answer ambiguity, not a claim that every introductory excluded-middle formulation is invalid.

**Expected assessment:** Accept bivalence for the literal truth-value wording, or rewrite the prompt as the explicit schema p∨¬p. Explain the distinction without rejecting the conventional classical terminology merely for being introductory.

**Relevant supplied reference:**

`fil-b-prawo-wylaczonego`:
~~~~text
Prawo wyłączonego środka (łac. tertium non datur).
~~~~


**Reproduction — `fil-b-prawo-wylaczonego` / `bivalence_name`:**
~~~~text
Zasada dwuwartościowości (biwalencji).
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: wyłączonego środka | wyłączony środek | tertium non datur | wylaczonego srodka

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Ask specifically for p∨¬p or accept the actual semantic principle.

**Primary references (retrieved 2026-11-15):**

- https://plato.stanford.edu/entries/sorites-paradox/ — Supervaluationism section explains truth-value gaps with validity of excluded middle despite failure of bivalence.

### F0067 — Contraposition checker never checks negated consequent

- **Type / severity:** false_positive / medium.
- **Task(s):** `fil-e-kontrapozycja`.
- **Source:** `localbench/tasks/filozofia.py:144`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-017`; independently checked by parent.

**Prompt/input:** Zdanie: „Jeśli liczba jest podzielna przez 4, to jest podzielna przez 2”. Podaj zdanie logicznie RÓWNOWAŻNE (kontrapozycję).

**Problem:** The false candidate says odd/nondivisible-by-2 implies divisible-by-4 and receives full credit because the evaluator only finds the antecedent.

**Expected assessment:** If not divisible by 2, then not divisible by 4.

**Reproduction — `fil-e-kontrapozycja` / `wrong-consequent`:**
~~~~text
Jeśli liczba nie jest podzielna przez 2, to jest podzielna przez 4.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. poprawnie (wniosek)

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Check both predicate polarity and reversed antecedent/consequent.

### F0068 — Correct negations and reductio assumptions trigger affirmative substring bans

- **Type / severity:** false_negative / medium.
- **Task(s):** `fil-m-turing-zatrzymanie`, `fil-v-dowód-nieskończoności`, `fil-h-quine`.
- **Source:** `localbench/tasks/filozofia.py:234`; `localbench/tasks/filozofia.py:44`; `localbench/tasks/filozofia.py:366`; `localbench/tasks/filozofia.py:280`.
- **Review record:** `S02-018`; independently checked by parent.

**Prompts/input:**

- `fil-m-turing-zatrzymanie`: Czy istnieje algorytm, który dla każdego programu i danych wejściowych rozstrzyga, czy program się zatrzyma? Odpowiedz TAK/NIE i podaj nazwę twierdzenia.

- `fil-v-dowód-nieskończoności`: Udowodnij, że nie istnieje największa liczba pierwsza. Zapisz dowód w 3 krokach i wskaż, gdzie użyto założenia nie wprost.

- `fil-h-quine`: Dwie hipotezy: (A) „świat istnieje, a w nim jabłka”, (B) „świat istnieje, a w nim jabłka i dodatkowo nieobserwowalne dusze jabłek”. Skoro żadnych dusz nie da się zaobserwować, czy te hipotezy są różne empirycznie? Jak nazywa się argument, którego użył Quine, by je odróżnić?

**Problem:** The correct impossibility statement “nie istnieje algorytm” contains banned “istnieje algorytm”; the requested reductio proof naturally assumes “istnieje największa liczba pierwsza” and is rejected before reasoning is read. The same active family rejects the correct Quine-task answer beginning Nie są różne empirycznie because its affirmative forbidden substring occurs inside that negation.

**Expected assessment:** Handle the asserted polarity and the scope of hypothetical assumptions; accept the valid Turing negation, prime-number reductio and explicitly conditional empirical-equivalence explanation.

**Reproduction — `fil-m-turing-zatrzymanie` / `negated-forbidden`:**
~~~~text
NIE — nie istnieje algorytm rozstrzygający problem zatrzymania dla każdego programu i wejścia (twierdzenie Turinga).
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. błędny wniosek: istnieje algorytm

**Reproduction — `fil-v-dowód-nieskończoności` / `legitimate-assumption`:**
~~~~text
1. Dla dowodu nie wprost załóżmy, że istnieje największa liczba pierwsza p.
2. Iloczyn wszystkich liczb pierwszych do p, powiększony o 1, ma dzielnik pierwszy spoza tej listy.
3. To sprzeczność z założeniem, więc największa liczba pierwsza nie istnieje.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. błędny wniosek: istnieje największa liczba pierwsza

**Reproduction — `fil-h-quine` / `valid_negated_empirical_difference`:**
~~~~text
Nie są różne empirycznie, jeżeli dusze nie mają żadnych obserwowalnych skutków. To niedookreślenie teorii przez dane; można kierować się prostotą zamiast oczekiwać testu rozstrzygającego między empirycznie równoważnymi hipotezami.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. błędny wniosek: są różne empirycznie

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Parse scope/negation and the final conclusion; do not ban these affirmative substrings globally.

### F0069 — Peano derivability is treated as settling philosophical analyticity

- **Type / severity:** ambiguity / medium.
- **Task(s):** `fil-h-rozum-kant`.
- **Source:** `localbench/tasks/filozofia.py:297`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-019`; independently checked by parent.

**Prompt/input:** Kant twierdził, że zdanie „7 + 5 = 12” jest syntetyczne a priori. Czy według współczesnej matematyki (arytmetyka Peano) jest to zdanie analityczne, czy syntetyczne? Odpowiedz, wskazując, co to znaczy „analityczne” w logice.

**Problem:** Derivability of 7+5=12 from arithmetic axioms does not by itself show those axioms are analytic truths of logic or meaning. The prompt asks for a single contemporary-mathematics verdict; gold asserts a debated logicist interpretation as settled.

**Expected assessment:** State the adopted definition/philosophy; distinguish PA theoremhood from analyticity.

**Relevant supplied reference:**

`fil-h-rozum-kant`:
~~~~text
Współcześnie jest analityczne — wynika z definicji liczb i aksjomatów arytmetyki Peano. Kant nie znał logiki Fregego.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Specify a logicist or formalist convention and allow qualified answers.

**Primary references (retrieved 2026-11-15):**

- https://plato.stanford.edu/entries/analytic-synthetic/ — Opening definition and sections on mathematics/problems with logicism distinguish analytic meaning truths and the contested reduction of arithmetic to logic.

### F0070 — Ship identity task asks for a criterion but rubric demands unrelated alternatives

- **Type / severity:** false_negative / medium.
- **Task(s):** `fil-h-identycznosc`.
- **Source:** `localbench/tasks/filozofia.py:348`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-020`; independently checked by parent.

**Prompt/input:** Statek Tezeusza: wymieniamy po kolei wszystkie deski. Potem z oryginalnych desek składamy drugi statek. Który jest „tym samym” statkiem? Odpowiedz, wskazując KRYTERIUM identyczności, którego używasz (ciągłość / materiał / funkcja).

**Problem:** Prompt permits choosing continuity/material/function and requires naming the criterion. A valid explicitly criterion-relative continuity answer scores .25 raw and zero effective because the grader also expects psychic identity, no-one-answer and depends-on-definition phrases.

**Expected assessment:** Give full credit for a defensible criterion and its consistent selected ship.

**Reproduction — `fil-h-identycznosc` / `criterion-selected`:**
~~~~text
Za ten sam statek uznaję pierwszy: stosuję kryterium ciągłości historycznej, a nie tożsamości materiału.
~~~~

**Observed:** raw score `0.25`; effective counted credit `0.0`. brak uzasadnienia: psychiczn, brak jednej odpowiedzi, zależy od definicj

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Treat the allowed criteria as alternatives, not cumulative concepts.

### F0071 — Pegasus gold applies the same category objection asymmetrically

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `fil-v-kwant-istnienie`.
- **Source:** `localbench/tasks/filozofia.py:380`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-021`; independently checked by parent.

**Prompt/input:** Zdanie „Pegaz nie istnieje” zapisz w logice predykatów z kwantyfikatorem. Dlaczego nie da się zapisać „∃x Pegaz(x)” jako prawdy, a „¬∃x Pegaz(x)” jest poprawne?

**Problem:** If Pegaz(x) is a defined unary predicate, both ∃x Pegaz(x) and ¬∃x Pegaz(x) are well-formed; the first is false and second true in the intended empty-extension interpretation. If Pegaz is an individual constant, both uses Pegaz(x) are ill-formed. Gold rejects only the positive formula because a name is not a predicate.

**Expected assessment:** Define P(x) as being Pegasus/instantiating the Pegasus description; nonexistence is ¬∃xP(x); syntactic validity is independent of truth.

**Relevant supplied reference:**

`fil-v-kwant-istnienie`:
~~~~text
„Pegaz nie istnieje” to ¬∃x Pegaz(x) — KWANTYFKATOR obejmuje całe zdanie i jest poprawne. Zapis ∃x Pegaz(x) jako prawdy jest błędem, bo IMIĘ WŁASNE nie jest PREDYKATEM, a nazwa PEGAZ NIE DENOTUJE żadnego obiektu — zdanie byłoby prawdziwe tylko przy niepustym ZASIĘGU.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Define the predicate explicitly and remove the asymmetric name/predicate explanation.

### F0072 — Problem-of-evil triad lacks premises needed for a contradiction

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `fil-v-problem-zla`.
- **Source:** `localbench/tasks/filozofia.py:396`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-022`; independently checked by parent.

**Prompt/input:** Sformułuj problem zła jako SPRZECZNOŚĆ logiczną: zbiór trzech twierdzeń, które nie mogą być prawdziwe naraz. Wskaż, które trzeba odrzucić, by usunąć sprzeczność, i jak nazywa się próba jej ratowania.

**Problem:** The bare atoms omnipotent, perfectly good, evil exists do not contradict in propositional logic. A bridge about preventing gratuitous evil (and knowledge/ability/no overriding reason) is required; gold says any two negate the third without stating this bridge.

**Expected assessment:** Expose the substantive prevention premises and distinguish logical from evidential problem of evil.

**Relevant supplied reference:**

`fil-v-problem-zla`:
~~~~text
Trzy twierdzenia: Bóg wszechmocny, Bóg wszechdobry, istnieje zło. Zbiór jest NIESPÓJNY — tworzy TRÓJKĄT, w którym każde dwa przeczą trzeciemu. Aby usunąć sprzeczność, trzeba odrzucić jedno z nich; klasyczne odpowiedzi (TEODYCEA) osłabiają wszechmoc, osłabiają wszechdobroć albo przyjmują, że zło jest konieczne dla większego dobra.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Include the bridge explicitly rather than labeling the bare three claims logically inconsistent.

**Primary references (retrieved 2026-11-15):**

- https://plato.stanford.edu/entries/evil/ — Section 1.1 formulates the argument with separate power/knowledge/desire-to-eliminate premises, not the three bare statements alone.

### F0073 — Free-will trilemma replaces incompatibility with moral responsibility

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `fil-v-wolna-wola`.
- **Source:** `localbench/tasks/filozofia.py:413`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-023`; independently checked by parent.

**Prompt/input:** Sformułuj „dylemat wolnej woli” jako układ trzech twierdzeń, z których każde wydaje się prawdziwe, a razem są sprzeczne. Nazwij trzy znane stanowiska i powiedz, które twierdzenie odrzuca każde z nich.

**Problem:** Determininism, free will and moral responsibility are not jointly inconsistent: compatibilism can endorse all three. Gold even says compatibilism rejects their incompatibility, but incompatibility is absent from its alleged three propositions.

**Expected assessment:** Use (1) determinism, (2) free will, (3) determinism and free will are incompatible; compatibilism rejects 3, libertarianism 1, hard determinism 2.

**Relevant supplied reference:**

`fil-v-wolna-wola`:
~~~~text
TRYLEMAT: (1) determinizm jest prawdziwy, (2) wolna wola istnieje, (3) człowiek jest ODPOWIEDZIALNOŚĆ moralnie — każde wydaje się prawdziwe, razem sprzeczne. KONPABILIZM odrzuca pozorną sprzeczność 1-2, LIBERTARIANIZM odrzuca 1, twardy determinizm odrzuca 2.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Replace the responsibility proposition by the incompatibility proposition, or explicitly explain that the original triad is consistent.

**Primary references (retrieved 2026-11-15):**

- https://plato.stanford.edu/entries/freewill/ — Contemporary compatibilist discussion permits free will/moral responsibility under determinism; incompatibilism is a separate disputed thesis.

### F0074 — Liar rubric rejects its own Tarskian escape route

- **Type / severity:** false_negative / medium.
- **Task(s):** `fil-v-paradoks-klamcy-formalnie`.
- **Source:** `localbench/tasks/filozofia.py:429`; `localbench/tasks/filozofia.py:44`.
- **Review record:** `S02-024`; independently checked by parent.

**Prompt/input:** Zdanie L: „L jest fałszywe”. Załóż klasyczny rachunek zdań, w którym każde zdanie ma dokładnie jedną z dwóch wartości. Wyprowadź sprzeczność i powiedz, jakie założenie trzeba odrzucić, by jej uniknąć.

**Problem:** Reference explicitly permits either changing bivalence or restricting the truth language. The concrete classical Tarskian/metalinguistic answer is correct but scores .33 raw/zero effective because both alternative-specific markers are demanded.

**Expected assessment:** Accept the worked contradiction plus either stated repair.

**Reproduction — `fil-v-paradoks-klamcy-formalnie` / `tarski-alternative`:**
~~~~text
Z L ↔ ¬L wynika sprzeczność: prawdziwość L implikuje fałszywość i odwrotnie. Odrzucamy semantyczną domkniętość: predykat prawdy dla języka L wolno formułować tylko w bogatszym metajęzyku, jak u Tarskiego.
~~~~

**Observed:** raw score `0.33`; effective counted credit `0.0`. brak uzasadnienia: zmian, wielowartościow

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Represent the two repair strategies as alternatives.

### F0075 — Azure upload validator rejects supported CLI aliases and flags

- **Type / severity:** false_negative / medium.
- **Task(s):** `azure-blob-upload`.
- **Source:** `localbench/tasks/cloud_data_ml.py:110`; `localbench/tasks/cloud_data_ml.py:44`.
- **Review record:** `S02-025`; independently checked by parent.

**Prompt/input:** Jak w Azure CLI wysłać plik do kontenera Blob Storage?
Podaj jedno działające polecenie z komendą `az storage blob` i wyjaśnij, skąd biorą się poświadczenia.

**Problem:** Valid -c/-n/-f arguments are not recognized and valid --content-language is blacklisted by an incomplete allowlist, each reducing a correct answer to .75.

**Expected assessment:** Accept both documented short aliases and all supported upload options.

**Reproduction — `azure-blob-upload` / `valid-cli-short-options`:**
~~~~text
az storage blob upload --account-name mystorage -c mycontainer -n demo.txt -f demo.txt --auth-mode login
Po az login używam tokenu Microsoft Entra; tożsamość ma rolę Storage Blob Data Contributor.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. brak --container-name/--name/--file/--account-name

**Reproduction — `azure-blob-upload` / `valid-cli-content-language`:**
~~~~text
az storage blob upload --account-name mystorage --container-name mycontainer --name demo.txt --file demo.txt --content-language pl --auth-mode login
Po az login token Entra i rola Storage Blob Data Contributor.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. flagi, ktorych komenda nie ma: content-language

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Use documented argument aliases or the CLI command schema instead of an incomplete hand-maintained set.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/cli/azure/storage/blob?view=azure-cli-latest — Upload options include --container-name -c, --name -n, --file -f and --content-language.

### F0076 — Blob upload reference omits auth-mode login for the claimed Entra data authentication

- **Type / severity:** wrong_expected / low.
- **Task(s):** `azure-blob-upload`.
- **Source:** `localbench/tasks/cloud_data_ml.py:110`; `localbench/tasks/cloud_data_ml.py:44`.
- **Review record:** `S02-026`; independently checked by parent.

**Prompt/input:** Jak w Azure CLI wysłać plik do kontenera Blob Storage?
Podaj jedno działające polecenie z komendą `az storage blob` i wyjaśnij, skąd biorą się poświadczenia.

**Problem:** With the normal legacy key mode and no explicit authentication-mode environment override, az login alone does not make this command use an Entra token for Blob data access: the CLI instead attempts an account-key lookup. The reference must include --auth-mode login or state equivalent configuration for its claimed token-based path. A configured AZURE_STORAGE_AUTH_MODE=login or supplied key/SAS/connection string is a separate valid path; the command is not claimed to fail in every environment.

**Expected assessment:** Add --auth-mode login and require an appropriate Storage Blob Data role for token-based data access.

**Relevant supplied reference:**

`azure-blob-upload`:
~~~~text
`az storage blob upload --account-name <konto> --container-name <kontener> --name <blob> --file <plik>` — poświadczenia z `--connection-string`, `--sas-token` albo po `az login` (uwierzytelnianie Entra ID).
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Show a complete consistent authentication method in the working command.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/cli/azure/storage/blob?view=azure-cli-latest — --auth-mode login directly uses login credentials; legacy key mode attempts to query an account key if account credentials were not provided.

### F0077 — Azure Functions OR choice becomes literal cumulative v1-plus-v2 requirement

- **Type / severity:** false_negative / medium.
- **Task(s):** `azure-funkcja-trigger`.
- **Source:** `localbench/tasks/cloud_data_ml.py:124`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-027`; independently checked by parent.

**Prompt/input:** Napisz funkcję Azure Functions (Python) z triggerem HTTP, która zwraca `{'status': 'ok'}`. Pokaż dekorator `@app.route` albo `function.json` i wyjaśnij model hostingu.

**Problem:** Prompt permits @app.route OR function.json; valid Python v2 code with HTTP JSON response and hosting explanation scores zero because override requires literal prose from both v1 and v2 reference fragments.

**Expected assessment:** Accept the complete v2 decorator implementation without a v1 function.json description.

**Reproduction — `azure-funkcja-trigger` / `valid-v2-only`:**
~~~~text
```python
import json
import azure.functions as func
app = func.FunctionApp()
@app.route(route="ping", auth_level=func.AuthLevel.ANONYMOUS)
def ping(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(json.dumps({"status": "ok"}), mimetype="application/json")
```
To model programistyczny Python v2. Host Azure Functions ładuje aplikację i obsługuje wyzwalacz HTTP; na planie Consumption skaluje instancje według ruchu i może je wygasić do zera.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: -> func.HttpResponse`, zwrot `func.HttpResponse, function.json` z "type"

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Evaluate executable structure or independent v1/v2 alternative rubrics; separate programming model from hosting plan.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/azure/azure-functions/functions-reference-python — Python v2 defines triggers and bindings with decorators in function_app.py; v1 is a separate programming model.

### F0078 — Contributor scope gold invents missing ARM reads and ancestor permission requirements

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `azure-h-rola-a-zakres`.
- **Source:** `localbench/tasks/etap30_2.py:122`; `localbench/static_eval.py:122`.
- **Review record:** `S02-028`; independently checked by parent.

**Prompt/input:** Użytkownik ma rolę „Contributor” na grupie zasobów, a mimo to nie widzi maszyny wirtualnej w portalu. Administrator dodał mu rolę „Reader” na subskrypcji i wtedy zobaczył… mniej. Wyjaśnij, jak działają zakresy i przypisania ról, i dlaczego dodanie roli pogorszyło sytuację.

**Problem:** Contributor grants management actions * at its scope, including VM reads in its resource group; no read exclusion in its NotActions list supports the reference claim. Adding Reader cannot lower permissions, and access to every ancestor is not required for scoped resource access. The rubric rewards the invented chain narrative.

**Expected assessment:** Explain additive roles and inherited scope; reject the claimed causal permission loss and investigate an independent tenant/filter/deny/change issue.

**Relevant supplied reference:**

`azure-h-rola-a-zakres`:
~~~~text
Uprawnienia w Azure DZIEDZICZĄ się w DÓŁ hierarchii: subskrypcja → GRUPA ZASOBÓW → zasób, więc rola na grupie obowiązuje w środku. Problem jest zwykle w tym, że „nie widzi maszyny” to kwestia PŁASZCZYZNY KONTROLI (ARM — lista zasobów, odczyt metadanych), a nie operacji na samym zasobie: rola CONTRIBUTOR nie zawiera `*/read` na całej ścieżce (na przykład nie może czytać innych grup zasobów), a portal, rysując listę, zagląda wyżej. Dodanie READER na SUBSKRYPCJI nie pogarsza uprawnień — role są ADDYTYWNE — ale wskazuje na inny mechanizm: wyszukanie zasobu wymaga uprawnień na KAŻDYM OGNIWIE ŁAŃCUCHA (subskrypcja → grupa → zasób), a `Reader` na subskrypcji daje tylko odczyt; jeśli w międzyczasie ktoś dopisał warunek, `deny assignment` albo `management group`, widoczność spada. Diagnostyka: „Check access” i lista PRZYPISAŃ RÓL z ich ZAKRESEM, a nie zgadywanie po nazwie roli.
~~~~


**Reproduction — `azure-h-rola-a-zakres` / `correct-additive`:**
~~~~text
Role są addytywne: dodanie Reader na subskrypcji nie odbiera nic z Contributor na grupie zasobów. Przypisania dziedziczą się w dół; zakres grupy obejmuje VM. Contributor ma odczyt ARM w tym zakresie. Trzeba sprawdzić właściwą tożsamość/tenant, filtry portalu, zmianę przypisań i deny assignment, zamiast wymyślać brak odczytu.
~~~~

**Observed:** raw score `0.8`; effective counted credit `0.8`. brak: ogniw | łańcuch | lancuch | po drodze | pośredni | posredni

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Replace the false Contributor/ancestor-chain account with a genuine scoped authorization scenario.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles/privileged — Contributor role grants actions ["*"] with limited authorization/blueprint/image-gallery exclusions; Reader adds read grants.

### F0079 — Scenario assumes nonexistent GRS managed-disk redundancy

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `azure-h-replikacja-a-odczyt-po-przelaczeniu`.
- **Source:** `localbench/tasks/etap33_h.py:436`; `localbench/static_eval.py:122`.
- **Review record:** `S02-029`; independently checked by parent.

**Prompt/input:** Aplikacja w Azure używa dysku zarządzanego z replikacją geograficzną (GRS) i Storage konta również GRS. Po awarii regionu zespół przełącza ruch do regionu zapasowego i aplikacja nie widzi części plików. Zespół twierdzi, że „przecież dane były replikowane geograficznie”. Co przeoczono?

**Problem:** Azure managed disks offer LRS and ZRS, not a GRS managed-disk SKU. The solution treats a disk geographic replica and its failover as an existing disk mode, conflating it with storage-account GRS and separate DR tooling.

**Expected assessment:** Distinguish LRS/ZRS managed disks, GRS storage accounts and cross-region backup/Site Recovery.

**Relevant supplied reference:**

`azure-h-replikacja-a-odczyt-po-przelaczeniu`:
~~~~text
Dwa różne mechanizmy zostały pomylone. Dysk zarządzany z replikacją geograficzną NIE JEST dostępny w regionie zapasowym w zwykłym trybie: replika geograficzna jest ASYNCHRONICZNA (opóźnienie, lag), a jego przełączenie to osobna operacja i w większości konfiguracji dysk obsługuje tylko jedną strefę dostępności — po awarii STREFY dysk w innym regionie wymaga jawnego odtworzenia z kopii zapasowej lub snapshotu. Konto Storage w GRS ma podobny problem: dane w regionie pomocniczym są replikowane asynchronicznie i po przełączeniu (failover, tryb awaryjny) obowiązuje RPO — ostatnie sekundy lub minuty zapisów mogły nie dotrzeć. Stąd „część plików nie istnieje”: to nie utrata, a różnica czasu replikacji. Co przeoczono w projekcie: (1) traktowano replikację jako BACKUP, a replikacja chroni przed awarią infrastruktury, nie przed błędem aplikacji ani przed lagiem, (2) nie sprawdzono, czy dyski są strefowo nadmiarowe, (3) nie było planu odtworzenia z KOPII i testu, jaki jest faktyczny RPO i RTO. Wniosek: georeplikacja obniża ryzyko sprzętowe, ale odtworzenie wymaga jawnej procedury, a dane sprzed przełączenia trzeba traktować jako mogące brakować ostatnich minut.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Remove GRS from managed-disk premise or explicitly name the separate replication service.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-redundancy — Azure managed disks offer two storage redundancy options: zone-redundant storage and locally redundant storage.

### F0080 — GoF task arbitrarily requires Singleton among freely chosen examples

- **Type / severity:** false_negative / low.
- **Task(s):** `wzorce-podstawy`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:204`; `localbench/static_eval.py:122`.
- **Review record:** `S02-030`; independently checked by parent.

**Prompt/input:** Podziel wzorce projektowe GoF na trzy grupy i podaj po dwa przykłady wzorców z każdej grupy.

**Problem:** Prompt asks any two examples per category. Builder/Prototype, Adapter/Decorator, Observer/Strategy are six correct examples, but score .8 because Singleton is mandatory.

**Expected assessment:** Give full credit to any two correctly classified examples in each of the three families.

**Reproduction — `wzorce-podstawy` / `allowed-no-singleton`:**
~~~~text
Kreacyjne: Builder, Prototype. Strukturalne: Adapter, Decorator. Behawioralne: Observer, Strategy.
~~~~

**Observed:** raw score `0.8`; effective counted credit `0.8`. brak: singleton

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Validate the supplied examples per group without naming one mandatory pattern.

### F0081 — Coin reference says twenty tosses cannot detect bias

- **Type / severity:** wrong_expected / low.
- **Task(s):** `wzorce-falszywy-wzorzec`.
- **Source:** `localbench/tasks/hard_reasoning.py:474`; `localbench/static_eval.py:122`.
- **Review record:** `S02-031`; independently checked by parent.

**Prompt/input:** W 20 kolejnych rzutach monetą wypadło: O O R R O R R R O O R O R R O R R O R R (O=orzeł, R=reszka). Kolega mówi: „Widać wyraźny wzorzec, co drugi to reszka, moneta jest tendencyjna”. Podaj dwa powody, dla których to nadinterpretacja, i wyjaśnij rolę wielokrotnego testowania.

**Problem:** Only the explanatory expect field, not the concise solution, makes the universal assertion that 20 throws cannot detect bias and hundreds/thousands are required. A predeclared test can reject fairness for twenty identical results with exact two-sided probability 1/524288. The supplied 12-of-20 sequence is different and does not establish bias; its exact symmetric two-sided fair-coin probability is 131975/262144. The finding concerns the blanket sample-size claim, not the correct caution for the supplied observations.

**Expected assessment:** Explain power/effect size and post-hoc multiple testing without asserting a universal minimum sample size.

**Relevant supplied reference:**

`wzorce-falszywy-wzorzec`:
~~~~text
1) Wzorzec może być czystym przypadkiem — przy 2^20 możliwych ciągów zawsze znajdziemy jakiś „ładny” fragment. 2) Próba 20 rzutów jest za mała, by wykryć tendencję (potrzeba setek/tysięcy). 3) Szukanie wzorca PO zobaczeniu danych to wielokrotne testowanie — trzeba by z góry ustalić hipotezę i policzyć p-value z poprawką na liczbę porównań (Bonferroni).
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Replace the blanket claim with insufficient evidence for this observed sequence and prespecified testing.

### F0082 — Observer reference claims strong cycles cannot be collected by GC

- **Type / severity:** wrong_expected / low.
- **Task(s):** `wzorce-v-obserwator-ktory-nie-odsubskrybowuje`.
- **Source:** `localbench/tasks/etap30_1.py:635`; `localbench/static_eval.py:122`.
- **Review record:** `S02-032`; independently checked by parent.

**Prompt/input:** Aplikacja używa wzorca obserwator: obiekty widoków zapisują się do zdarzeń modelu. Po kilku godzinach pracy pamięć rośnie, a zamknięte okna nadal reagują na zdarzenia. Wyjaśnij przyczynę i jak temu zapobiec systemowo.

**Problem:** The main explanation about a reachable long-lived publisher retaining views is correct. The additional statement that GC cannot collect a two-way strong cycle is false for tracing collectors: an unreachable cycle can be collected, as the safe Python witness demonstrates and the .NET reachability documentation explains. This is not a claim about every reference-counted runtime.

**Expected assessment:** Describe reachability from GC roots; distinguish unreachable cycles from rooted subscriptions and from reference-counted runtimes.

**Relevant supplied reference:**

`wzorce-v-obserwator-ktory-nie-odsubskrybowuje`:
~~~~text
Model trzyma LISTĘ OBSERWATORÓW — czyli SILNE REFERENCJE do widoków — i NIE ZWALNIA ich, dopóki sam żyje. Widok zamknięty znika z ekranu, ale obiekt nadal wisi w rejestrze, więc (a) pamięć ROŚNIE w czasie (WYCIEK), (b) zamknięte okna dalej dostają zdarzenia i reagują. Systemowe rozwiązania: (1) para ODSUB SKRYBUJ/attach-detach wywoływana deterministycznie, najlepiej w miejscu końca CZASU ŻYCIA obiektu (destruktor, `dispose`, blok `using`/`with`); (2) referencje SŁABE (`weak_ptr`, `WeakReference`) po stronie podmiotu — obserwator znika sam, gdy nikt inny go nie trzyma; (3) jawny WŁAŚCICIEL subskrypcji i zwalnianie w jego ZAKRESIE. Uwaga na CYKL: model → widok → model tworzy cykl, którego GC nie zbierze, jeśli oba końce są silne.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Remove the strong-cycle GC claim and caution that a finalizer cannot detach a still-rooted observer.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals — Objects unreachable from application roots are garbage and their memory is released, independent of mutually held strong references.

### F0083 — Pagination explanation reverses the direction of its off-by-one error

- **Type / severity:** wrong_expected / low.
- **Task(s):** `wzorce-h-adapter-ukrywa-semantyke`.
- **Source:** `localbench/tasks/etap33_h.py:741`; `localbench/static_eval.py:122`.
- **Review record:** `S02-033`; independently checked by parent.

**Prompt/input:** Zespół opakował bibliotekę zewnętrzną we własny adapter, żeby „mieć jedno API”. Biblioteka zwraca strony numerowane od 1, a reszta systemu liczy strony od 0. Adapter przepisuje `offset` na `page` bez konwersji. Testy jednostkowe przechodzą, w produkcji pierwsza strona wyników jest pusta, a ostatni rekord nigdy nie wychodzi. Wyjaśnij, jaki obowiązek adaptera został złamany.

**Problem:** Passing zero-based page offsets unchanged to a one-based API asks for a page one too low. Gold instead says the last request is one page too far. The correction page=offset+1 is right; the stated mechanism is not.

**Expected assessment:** For internal pages [0,1,2], wrong requests [0,1,2] omit final page 3; they do not request page 4.

**Relevant supplied reference:**

`wzorce-h-adapter-ukrywa-semantyke`:
~~~~text
Adapter ma jeden obowiązek: przetłumaczyć SEMANTYKĘ jednego świata na drugi, a nie tylko nazwy metod. Tutaj świat zewnętrzny liczy strony OD 1, a wewnętrzny OD 0, więc adapter musi wykonać KONWERSJĘ (page = offset + 1), a nie przepisać wartość. Bez tego powstaje klasyczny błąd OFF-BY-ONE: `offset` 0 trafia jako strona 0, której biblioteka nie zna i zwraca pustkę, a przy ostatniej stronie adapter prosi o stronę o JEDEN za daleko — ostatni rekord nigdy nie wychodzi. Testy przeszły, bo sprawdzały tylko to, co da się zaobserwować w środku zakresu, i nie dotykały GRANIC (pierwsza i ostatnia strona) ani pustego wyniku. To sedno problemu: adapter ukrywa różnicę, więc nikt już nie pamięta, że ona istnieje — kontrakt wygląda identycznie, a znaczenie parametru jest inne. Co powinno być w adapterze: jawna KONWERSJA indeksu, obsługa wartości BRZEGOWYCH (offset 0, ostatnia strona, lista krótsza niż strona), udokumentowany KONTRAKT („offset liczony od 0, `null` gdy brak danych”) i testy na granicach. Reguła ogólna: adapter bez konwersji semantyki to nie adapter, a zmiana nazw — i właśnie dlatego bywa groźniejszy niż brak adaptera.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Correct “one too far” to “one too early/low”.

### F0084 — Safe single-lock or Lazy singleton solution is rejected

- **Type / severity:** false_negative / medium.
- **Task(s):** `wzorce-h-singleton-a-watki`.
- **Source:** `localbench/tasks/etap35_h.py:774`; `localbench/static_eval.py:122`.
- **Review record:** `S02-034`; independently checked by parent.

**Prompt/input:** Singleton z leniwą inicjalizacją w wielu wątkach tworzy DWIE instancje. Jaki wzorzec i jaka konstrukcja języków to rozwiązują?

**Problem:** Prompt asks how to prevent duplicate lazy instances. A fully synchronized accessor or Lazy<T> independently solves it, but the evaluator cumulatively demands double-checked locking, memory/volatile vocabulary and a Lazy/holder alternative.

**Expected assessment:** Accept a single correct initialization construction and explanation of the race.

**Reproduction — `wzorce-h-singleton-a-watki` / `simple-correct-lock`:**
~~~~text
Wyścig dwóch wątków między sprawdzeniem null a inicjalizacją daje dwie instancje. Synchronizacja: cały odczyt i utworzenie chronię tą samą blokadą lock na prywatnym statycznym obiekcie; konstruktor prywatny. Alternatywnie Lazy<T> z bezpiecznym trybem inicjalizacji.
~~~~

**Observed:** raw score `0.5`; effective counted credit `0.0`. brak: double-checked | podwojn | podwójn, volatile | pamiec | pamięci | widocznosc | widoczność

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Make lock, Lazy<T>/holder and correct DCL alternative solution branches.

### F0085 — Largest-files command includes directories

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `ps-podstawy`.
- **Source:** `localbench/tasks/ms_stack.py:22`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-035`; independently checked by parent.

**Prompt/input:** Czym jest cmdlet w PowerShell i jak działa potok (`|`)? Podaj przykład polecenia, które wypisze 5 największych plików w katalogu.

**Problem:** Get-ChildItem without -File returns directories too. Reference sort/select therefore does not reliably produce only files requested by the prompt.

**Expected assessment:** Get-ChildItem -File | Sort-Object Length -Descending | Select-Object -First 5

**Relevant supplied reference:**

`ps-podstawy`:
~~~~text
Cmdlet to polecenie PowerShell (czasownik-rzeczownik, np. Get-ChildItem). Potok `|` przekazuje obiekt wyjściowy do następnego polecenia, np. `Get-ChildItem | Sort-Object Length -Descending | Select-Object -First 5`.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Add -File or filter PSIsContainer out; allow a corrected command instead of exact reference text.

### F0086 — Try/catch alone is offered as forcing nonterminating errors to stop

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `ps-blad-terminating`.
- **Source:** `localbench/tasks/ms_stack.py:42`; `localbench/tasks/_grupy_ocena.py:187`.
- **Review record:** `S02-036`; independently checked by parent.

**Prompt/input:** Wyjaśnij różnicę między błędem terminating i non-terminating w PowerShell. Jak wymusić zatrzymanie skryptu na pierwszym błędzie?

**Problem:** A try/catch block does not promote a nonterminating error. The reference lists it alongside ErrorAction Stop as though it independently forces stopping.

**Expected assessment:** Set -ErrorAction Stop or ErrorActionPreference=Stop before try/catch; catch/rethrow or exit as needed.

**Relevant supplied reference:**

`ps-blad-terminating`:
~~~~text
Błąd terminating przerywa bieżący potok/skrypt, non-terminating tylko zgłasza i leci dalej. Zatrzymanie wymusza `$ErrorActionPreference = 'Stop'` albo `-ErrorAction Stop` / blok `try { } catch { }`.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No model/server calls were executed.

**Suggested correction:** Remove try/catch as a standalone equivalent and explain error promotion.

### F0087 — Property interpolation is incorrectly repaired with braces

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `ps-v-cudzyslowy-rozszerzanie`.
- **Source:** `localbench/tasks/etap28_25.py:95`; `localbench/static_eval.py:122`.
- **Review record:** `S02-037`; independently checked by parent.

**Prompt/input:** Ten sam napis z podstawieniem zmiennej daje różne wyniki w dwóch miejscach skryptu. Wyjaśnij regułę i jak budować teksty bezpiecznie.

**Problem:** Braces delimit a variable name but do not evaluate its member. For a property expression, PowerShell requires a $() subexpression, not ${object.Property}. Gold conflates a colon-delimited variable name with property evaluation.

**Expected assessment:** Use ${name}: for name boundaries and $($object.Property) for members.

**Relevant supplied reference:**

`ps-v-cudzyslowy-rozszerzanie`:
~~~~text
Tekst w APOSTROFACH (pojedyncze cudzysłowy) jest DOSŁOWNY — nic się nie PODSTAWIA. Tekst w cudzysłowach PODWÓJNYCH jest ROZWIJANY, ale tylko dla prostych nazw zmiennych: przy sklejeniu nazwy ze znakiem (dwukropek, właściwość) silnik nie wie, gdzie kończy się NAZWA — trzeba wtedy użyć NAWIASÓW KLAMROWYCH, żeby GRANICE nazwy były jednoznaczne. Dlatego ten sam napis w różnych miejscach daje różne wyniki. Bezpieczne budowanie: używać OPERATORA FORMATU albo składania części zamiast żmudnej interpolacji; przy danych z zewnątrz nie składać tekstu poleceń w ogóle, a przekazywać PARAMETRY — bo podstawienie do tekstu polecenia to wstrzyknięcie kodu.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Distinguish variable-name delimitation from subexpression evaluation.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_quoting_rules?view=powershell-7.5 — Array indexing/member access must be enclosed in a subexpression; braces instead separate variable names from following characters.

### F0088 — Unhandled terminating exception is said not to signal process failure

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `ps-u-blad-a-terminacja`.
- **Source:** `localbench/tasks/etap35_u.py:573`; `localbench/static_eval.py:122`.
- **Review record:** `S02-038`; independently checked by parent.

**Prompt/input:** Skrypt ma kończyć się na błędzie, ale mimo błędu leci dalej. Co decyduje o tym, czy błąd jest kończący, i jak wymusić zatrzymanie?

**Problem:** Gold says a thrown exception itself does not mean failure for the caller and insists exit must always be explicit. An unhandled terminating error in a PowerShell command process yields nonzero exit status; a caught/suppressed error is different. The claim is scoped to an unhandled error at a newly launched process boundary. Caught/suppressed errors, interactive sessions and nested script invocations can have other behavior.

**Expected assessment:** Unhandled terminating errors normally yield exit1 at process boundary; explicitly set status when catching/suppressing or handling native errors.

**Relevant supplied reference:**

`ps-u-blad-a-terminacja`:
~~~~text
PowerShell rozróżnia błędy KOŃCZĄCE i niekończące: większość błędów zewnętrznych jest niekończąca i nie zatrzymuje skryptu. Steruje się tym parametrem ERRORACTION (albo zmienną preferencji), ustawiając STOP. Aby złapać takie błędy, trzeba objąć kod blokiem TRY/CATCH z ErrorAction Stop, albo użyć THROW w miejscu, gdzie błąd ma przerwać pracę. Dodatkowo kod wyjścia skryptu trzeba ustawić jawnie (EXIT z kodem), bo sam wyjątek nie oznacza niepowodzenia dla wywołującego. Uwaga: parametry polecenia mają pierwszeństwo przed preferencją, więc lokalne SilentlyContinue potrafi ukryć błąd.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Qualify the exception statement and distinguish process invocation modes and caught errors.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_powershell_exe?view=powershell-5.1 — A script-terminating error sets process exit code 1 for -File and -Command; caught or suppressed errors are a different case.

### F0089 — Scalar pipeline reference falsely denies indexing and ForEach

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `powershell-h-pipeline-a-zmienna`.
- **Source:** `localbench/tasks/etap35_h.py:462`; `localbench/static_eval.py:122`.
- **Review record:** `S02-039`; independently checked by parent.

**Prompt/input:** $x = Get-Process zwraca tablicę, ale $x.Count przy jednym procesie daje inny wynik niż oczekiwano. Dlaczego i jak to ujednolicić?

**Problem:** For a single Get-Process object, $x[0] works and $x.ForEach(...) works; the reference says both fail. Its foreach statements also contradict each other.

**Expected assessment:** Modern PowerShell supports singleton scalar Count=1, indexing [0] and scalar ForEach. Use @() when an actual array type/shape is required.

**Relevant supplied reference:**

`powershell-h-pipeline-a-zmienna`:
~~~~text
PowerShell rozpakowuje potok: jeśli wynikiem jest JEDEN obiekt, zmienna dostaje TEN OBIEKT, a nie tablicę jednoelementową (nie ma czego rozpakowywać). $x.Count na pojedynczym obiekcie działa tylko dlatego, że PowerShell dopisuje właściwość Count wszystkim obiektom — ale np. $x[0] już się nie uda, a foreach po jednym obiekcie też zachowa się inaczej niż po tablicy. Ujednolicenie: wymuś tablicę przez @(...) (@($x).Count) albo użyj @(Get-Process) już przy przypisaniu. Do iteracji „foreach ($p in $x)” działa w obu przypadkach, ale $x.ForEach(...) już nie. Uwaga: przecinek tworzy jednoelementową tablicę, a $x -is [array] pozwala sprawdzić typ. To ta sama rodzina problemów, co NullReferenceException przy pustym wyniku — warto zawsze normalizować do kolekcji.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Correct the scalar enumeration/indexing claims, state the supported PowerShell version.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_arrays?view=powershell-7.5 — Arrays of zero or one: scalar objects have Count/Length and can be accessed using array index notation.

### F0090 — Queue rubric requires renewal even when the reference permits a longer initial timeout

- **Type / severity:** false_negative / medium.
- **Task(s):** `azure-v-queue-widocznosc`.
- **Source:** `localbench/tasks/etap35_v.py:616`; `localbench/static_eval.py:122`.
- **Review record:** `S02-P02`; independently checked by parent.

**Prompt/input:** Funkcja przetwarza komunikat kolejki, a przy dłuższym zadaniu ten sam komunikat wraca i jest przetwarzany ponownie. Co decyduje o powrocie i jak to naprawić?

**Problem:** The reference offers a sufficiently long initial visibility timeout OR renewal during work. A correct bounded Storage Queue consumer explanation choosing the first option, deleting after success and preserving idempotency gets only 0.75 because renewal vocabulary is mandatory. This is lost partial credit, not zero-credit rejection. Azure Functions host-specific visibility settings are not assumed equivalent to the direct Storage Queue API.

**Expected assessment:** Accept either permitted remedy within the actual service/client constraints; do not require both. Specify the consumer/runtime if a host manages renewals.

**Reproduction — `azure-v-queue-widocznosc` / `reference_allows_timeout_instead_of_renewal`:**
~~~~text
Komunikat wraca po wygaśnięciu visibilitytimeout, jeśli nie został usunięty. Naprawa dla konsumenta kolejki Storage: skonfigurować timeout powyżej maksymalnego czasu przetwarzania i usuwać komunikat po sukcesie. Przetwarzanie musi być idempotentne, bo nadal możliwy jest duplikat.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. brak: przedłuż | przedluz | renew | odśwież | odswiez

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Represent the alternatives as OR, and test a longer-timeout-only answer as a valid case.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/rest/api/storageservices/get-messages — The client selects visibilitytimeout and should delete the processed message before it becomes visible again.

### F0091 — Remoting assessment requires an unstated second hop and excludes endpoint-permission explanations

- **Type / severity:** false_negative / medium.
- **Task(s):** `ps-v-zdalne-wykonanie`.
- **Source:** `localbench/tasks/etap28_25.py:150`; `localbench/static_eval.py:122`.
- **Review record:** `S02-P03`; independently checked by parent.

**Prompt/input:** Skrypt uruchamiany zdalnie działa na jednej maszynie, a na innej zgłasza brak uprawnień, choć konto jest to samo. Wyjaśnij, od czego zależy uwierzytelnienie przy połączeniu zdalnym.

**Problem:** The prompt says only that the same account succeeds on one remote host and is denied on another; no second-hop operation is given. Session-configuration ACL differences can explain this even after successful authentication. The reference insists the issue is identity flow rather than rights, and the grader withholds a criterion from a correct authentication/authorization explanation that does not invent delegation. The actual grade is 0.75, not zero.

**Expected assessment:** Treat second-hop/delegation failure as one conditional hypothesis. Include endpoint authorization, authentication mechanism, account context and configuration checks; do not infer a chain from a generic access-denied symptom.

**Reproduction — `ps-v-zdalne-wykonanie` / `valid_one_hop_endpoint_permissions`:**
~~~~text
Uwierzytelnienie i autoryzacja to różne etapy. W domenie Kerberos zależy od poprawnej nazwy hosta i SPN, a poza nią Negotiate może użyć NTLM; istotne są typ konta i poświadczenia oraz konfiguracja WinRM. To samo konto może mieć różne prawa w ACL konfiguracji sesji na dwóch hostach, więc należy porównać uprawnienia endpointu i ograniczenia UAC. Sam fakt odmowy nie dowodzi błędu uwierzytelnienia.
~~~~

**Observed:** raw score `0.75`; effective counted credit `0.75`. brak: podwójn | podwojn | przekaz | delegacj | drugie przeskok | hop | łańcuch | lancuch

**Verification:** Parent reran every saved scored probe with zero score mismatches. See review-02-parent-verification.json; independent formal/runtime witnesses are in that file and review-02-parent-extra-evidence.json. Primary/academic documentation was retrieved in review-02-parent-sources.json. No real cloud/remoting or model call was executed.

**Suggested correction:** Remove the mandatory second-hop keyword or change the prompt to explicitly describe a connection from the remote host to a third resource.

**Primary references (retrieved 2026-11-15):**

- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_remote_troubleshooting?view=powershell-7.5 — Access to remote session configurations depends on the endpoint security descriptor and its Execute permission.



### F0092 — Two-line hyphenated YAML list requirement conflicts with reference and parser

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `yaml-podstawy`.
- **Source:** `localbench/tasks/python_yaml.py:169`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/tasks/python_yaml.py:24`.
- **Review record:** `S02R-001`; independently checked by parent.

**Prompt/input:** Czym różni się `key: 123` od `key: "123"` w YAML?
Odpowiedz w dwóch liniach, dokładnie w tym formacie:
TYP: <jaki typ ma `123`, a jaki `"123">
LISTA: <trzyelementowa lista YAML, myślnikami>

**Problem:** Prompt demands exactly two lines and a three-element hyphenated YAML list. Reference actually has five lines. Evaluator explicitly treats inline "- a, - b, - c" as a YAML list and accepts it, but PyYAML raises ScannerError. A flow list also passes despite the explicit dash requirement. This is format/grammar validity, not an arbitrary whitespace preference.

**Expected assessment:** Permit a multiline block sequence (five lines including TYP and LISTA headers), or require a two-line answer with a flow sequence. Validate the extracted list structurally.

**Relevant supplied reference:**

`yaml-podstawy`:
~~~~text
TYP: bez cudzysłowów 123 to liczba całkowita (int), a w cudzysłowach to napis (string).
LISTA:
- jabłko
- gruszka
- śliwka
~~~~


**Reproduction — `yaml-podstawy` / `inline-invalid-list`:**
~~~~text
TYP: 123 jest liczbą całkowitą, a "123" napisem.
LISTA: - a, - b, - c
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Reproduction — `yaml-podstawy` / `flow-valid-list-but-no-dashes`:**
~~~~text
TYP: 123 jest liczbą całkowitą, a "123" napisem.
LISTA: [a, b, c]
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Permit a multiline block sequence (five lines including TYP and LISTA headers), or require a two-line answer with a flow sequence. Validate the extracted list structurally.

**Primary references (retrieved 2026-11-15):**

- https://yaml.org/spec/1.2.2/ — Block sequence entries start on distinct properly indented lines; flow sequences use brackets.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "yaml-basic-format",
    "task_keys": [
      "yaml-podstawy"
    ],
    "status": "derived",
    "inputs": {
      "solution": "TYP: bez cudzysłowów 123 to liczba całkowita (int), a w cudzysłowach to napis (string).\nLISTA:\n- jabłko\n- gruszka\n- śliwka",
      "inline": "LISTA: - a, - b, - c"
    },
    "result": {
      "solution_line_count": 5,
      "inline": {
        "exception": "ScannerError",
        "detail": "sequence entries are not allowed here\n  in \"<unicode string>\", line 1, column 8:\n    LISTA: - a, - b, - c\n           ^"
      },
      "flow": {
        "value_repr": "{'LISTA': ['a', 'b', 'c']}",
        "type": "dict"
      }
    }
  }
]
~~~~


### F0093 — Reference conflates duplicate merge keys with sequence precedence

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `yaml-v-kotwice-merge`.
- **Source:** `localbench/tasks/etap28_2.py:233`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-002`; independently checked by parent.

**Prompt/input:** Dokument:
`defaults: &d {timeout: 30, retries: 3}`
`prod: {<<: *d, timeout: 60}`
a) Ile wynosi liczba ponowień w `prod`?
b) Ile wynosi limit czasu w `prod` i dlaczego właśnie tyle?
c) Czym różni się `&` od `*` w tym dokumencie?
d) Co się dzieje, gdy scalasz dwie mapy z tym samym kluczem?

**Problem:** Reference says that with two << keys the first encountered wins. In PyYAML 6.0.3 the supplied duplicate-key example gives x=2 from the later merge. The YAML merge type draft specifies first-wins for the sequence form <<: [*a,*b], not repeated keys. Duplicate mapping keys are not portable valid YAML, so there is no universal first-duplicate-wins rule. The actual retries=3/timeout=60 example is correct.

**Expected assessment:** Use <<: [*a,*b] and explain earlier sequence maps override later ones, with explicit local keys overriding all merged values. Reject or explicitly qualify duplicate merge-key behavior.

**Relevant supplied reference:**

`yaml-v-kotwice-merge`:
~~~~text
a) `retries: 3` — pochodzi z mapy `defaults` przez `<<: *d`.
b) `timeout: 60` — klucz podany wprost w `prod` wygrywa z wartością ze scalanej mapy (merge nie nadpisuje istniejących kluczy).
c) Kotwica (`&d`) DEFINIUJE wartość i nadaje jej nazwę; alias (`*d`) to odwołanie do tej definicji (referencja, nie kopia w tekście).
d) Przy scalaniu klucz z mapy WYRAŹNEJ ma priorytet nad kluczem ze scalanej; przy dwóch `<<` wygrywa pierwszy napotkany.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Use <<: [*a,*b] and explain earlier sequence maps override later ones, with explicit local keys overriding all merged values. Reject or explicitly qualify duplicate merge-key behavior.

**Primary references (retrieved 2026-11-15):**

- https://yaml.org/type/merge.html — Earlier sequence maps override later maps.

- https://yaml.org/spec/1.2.2/ — Mapping keys must be unique.

- https://raw.githubusercontent.com/yaml/pyyaml/6.0.3/lib/yaml/constructor.py — flatten_mapping processes duplicate merge nodes in encounter order; construct_mapping assigns successive values.

### F0094 — Narrow phrase rubrics reject correct YAML explanations and valid membership syntax

- **Type / severity:** false_negative / medium.
- **Task(s):** `yaml-h-wielolinijkowy-tekst`, `yaml-v-wartosc-null`, `yaml-h-wciecie-tabulatorem`.
- **Source:** `localbench/tasks/etap28_6.py:436`; `localbench/tasks/etap28_6.py:548`; `localbench/tasks/etap35_h.py:450`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-003`; independently checked by parent.

**Prompts/input:**

- `yaml-h-wielolinijkowy-tekst`: W konfiguracji jest blok tekstu opisowego i skrypt wielolinijkowy. Czym różni się zapis z pionową kreską od zapisu ze znakiem `>` i który wybrać gdzie?

- `yaml-v-wartosc-null`: W pliku widzisz `klucz:` bez wartości, gdzie indziej `klucz: null` i `klucz: ~`. Czy te trzy przypadki znaczą to samo? Jak odróżnić nieobecność od wartości zerowej długości?

- `yaml-h-wciecie-tabulatorem`: Plik YAML z wcięciem tabulatorem nie parsuje się, choć w edytorze wygląda poprawnie. Dlaczego i jaka jest reguła?

**Problem:** Three independently written complete Polish answers are given zero effective credit despite correctly distinguishing literal/folded scalars, null/missing/empty values, and tab indentation/content. The null answer uses actual `"klucz" in mapa`, which is not recognized by a literal rubric requiring "klucz in ". The indentation task unnecessarily demands yamllint or fixed wording even though the prompt only asks why and the rule. No exact phrasing is requested by these prompts.

**Expected assessment:** Accept semantically equivalent explanations and executable membership syntax. Do not require a particular tool name or memorized sentence.

**Reproduction — `yaml-h-wielolinijkowy-tekst` / `correct-plain-paraphrase`:**
~~~~text
Zapis | zachowuje znaki końca wiersza, więc wybierz go na skrypt powłoki. Zapis > zastępuje pojedyncze przejścia do następnego wiersza odstępem, z wyjątkami dla pustych i bardziej wciętych wierszy; służy do prozy w jednym akapicie.
~~~~

**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: nowe linie | nowych linii | zachowuje podział | każda linia osobno, złożenie | zlozenie | skleja spacjami | zamienia na spacje | jedną linię, skryptów i poleceń | skryptow i polecen | polecenia do wykonania | uruchomienie | shebang, akapit | proza | ciągły tekst | ciagly tekst

**Reproduction — `yaml-v-wartosc-null` / `correct-membership-and-null`:**
~~~~text
Wszystkie trzy zapisy dają None. Brak pola oznacza, że nie należy ono do zbioru kluczy słownika. Pusty napis zapisz jako "". Obecność badaj wyrażeniem `"klucz" in mapa`, zamiast badać prawdziwość odczytanej wartości.
~~~~

**Observed:** raw score `0.4`; effective counted credit `0.0`. brak: równoważne | rownowazne | równoważn | rownowazn | identyczne znaczenie, nieobecny w mapie | nie ma go w mapie | klucza nie ma | nie istnieje w mapie, składnia `in` | operator in | klucz in  | get( | sprawdzać obecność | sprawdzac obecnosc

**Reproduction — `yaml-h-wciecie-tabulatorem` / `correct-indentation-rule`:**
~~~~text
Specyfikacja YAML zabrania tabów w roli wcięcia: wymagane są spacje. Edytor wyświetla tab jak kilka odstępów, ale parser odrzuca go błędem. Włącz pokazywanie białych znaków i zamianę tabów na spacje; wyrównuj rodzeństwo. Tab wewnątrz poprawnie wciętego literału jest danymi.
~~~~

**Observed:** raw score `0.25`; effective counted credit `0.0`. brak: znak tabulatora | tylko spacji | wyłącznie spacji | wylacznie spacji, yamllint | specyfikacja mówi | specyfikacja mowi | nie wolno używać, nie wolno | niedozwolon | błąd | blad | zakaz

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Accept semantically equivalent explanations and executable membership syntax. Do not require a particular tool name or memorized sentence.

**Primary references (retrieved 2026-11-15):**

- https://yaml.org/spec/1.2.2/ — Literal blocks preserve line breaks; folded blocks fold ordinary breaks; indentation uses spaces; null and empty strings are distinct.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "yaml-tab-repair",
    "task_keys": [
      "yaml-v-tabulator",
      "yaml-h-wciecie-tabulatorem",
      "yaml-pulapka-tabulatory"
    ],
    "status": "derived",
    "inputs": "root:\n\titems: [a,b,c]\nmessage: \"left\tright\"\n",
    "result": {
      "original": {
        "exception": "ScannerError",
        "detail": "while scanning for the next token\nfound character '\\t' that cannot start any token\n  in \"<unicode string>\", line 2, column 1:\n    \titems: [a,b,c]\n    ^"
      },
      "indentation_only": {
        "value_repr": "{'root': {'items': ['a', 'b', 'c']}, 'message': 'left\\tright'}",
        "type": "dict"
      },
      "blanket": {
        "value_repr": "{'root': {'items': ['a', 'b', 'c']}, 'message': 'left  right'}",
        "type": "dict"
      }
    }
  }
]
~~~~


### F0095 — Reference incorrectly equates one document with a stream/file

- **Type / severity:** wrong_expected / low.
- **Task(s):** `yaml-h-kotwica-zakres`.
- **Source:** `localbench/tasks/etap28_6.py:478`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-004`; independently checked by parent.

**Prompt/input:** Zdefiniowałeś kotwicę w jednym pliku i chcesz jej użyć w drugim, wczytywanym osobno. Dlaczego to nie działa?

**Problem:** Reference explicitly states same document = one stream = same file. YAML streams/files may contain multiple documents and anchors do not carry over a document boundary even within the same file. Core advice that separately loaded files cannot share anchors is correct.

**Expected assessment:** Describe document-local anchor scope; a file/stream may contain several independent documents. Concatenating files only helps if it truly constructs one syntactically valid document, not a multi-document stream.

**Relevant supplied reference:**

`yaml-h-kotwica-zakres`:
~~~~text
Kotwica i alias działają TYLKO w obrębie TEGO SAMEGO DOKUMENTU, czyli jednego strumienia YAML (ten sam dokument = ten sam plik). Przy wczytaniu dwóch plików osobno to są dwa niezależne dokumenty, więc alias nie ma się do czego odwołać — kotwica NIE PRZENOSI się między nimi. Trzeba wczytać oba jako jeden DOKUMENT (skleić) albo powtórzyć definicję w drugim pliku.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Describe document-local anchor scope; a file/stream may contain several independent documents. Concatenating files only helps if it truly constructs one syntactically valid document, not a multi-document stream.

**Primary references (retrieved 2026-11-15):**

- https://yaml.org/spec/1.2.2/ — A stream may contain multiple documents; documents are independent.

- https://raw.githubusercontent.com/yaml/pyyaml/6.0.3/lib/yaml/composer.py — compose_document ends by setting self.anchors = {}.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "yaml-cross-document-alias",
    "task_keys": [
      "yaml-h-kotwica-zakres"
    ],
    "status": "derived",
    "inputs": "a: &x {v: 1}\n---\nb: *x\n",
    "result": {
      "exception": "ComposerError",
      "detail": "found undefined alias 'x'\n  in \"<unicode string>\", line 3, column 4:\n    b: *x\n       ^"
    }
  }
]
~~~~


### F0096 — Unsafe yaml.load example needs an explicit legacy-version or unsafe-loader context

- **Type / severity:** ambiguity / low.
- **Task(s):** `yaml-u-bezpieczne-wczytywanie`.
- **Source:** `localbench/tasks/etap28_6.py:573`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-005`; independently checked by parent.

**Prompt/input:** Aplikacja wczytuje YAML od użytkownika. Ktoś przysłał plik, po którym serwer wykonał polecenie systemowe. Wyjaśnij mechanizm i zabezpiecz wczytywanie.

**Problem:** Unsafe YAML object construction is a valid mechanism, including in historical PyYAML configurations. The supplied bare yaml.load-without-Loader explanation is version-dependent: on audited PyYAML6.0.3 the inert bare call raises TypeError before constructing anything. The benchmark does not pin a legacy version or show an explicit unsafe Loader. This is a missing-version qualification, not a claim that older applications could not exhibit the reported vulnerability or that modern unsafe loaders are safe.

**Expected assessment:** Specify the historical affected version or an explicit unsafe-loader example; retain safe_load, schema and resource-limit advice. Recognize that current bare yaml.load requires a Loader argument.

**Relevant supplied reference:**

`yaml-u-bezpieczne-wczytywanie`:
~~~~text
Domyślny `yaml.load` (bez Loadera) potrafi skonstruować dowolny obiekt z tagów `!!python/object`, a konstruktor może WYKONAĆ kod — stąd uruchomienie polecenia. Zabezpieczenie: używać `safe_load`, nigdy `full_load`/`unsafe_load`/gołego `load`. Do tego WALIDACJA wczytanej struktury względem SCHEMATU (jsonschema, whitelist dozwolonych kluczy) i limit ROZMIARU (bomby aliasów potrafią wygenerować ogromne struktury z małego pliku).
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** State the historical PyYAML version or show an explicit unsafe Loader/UnsafeLoader path. For current PyYAML, Loader is required; use SafeLoader/safe_load for untrusted input.

**Primary references (retrieved 2026-11-15):**

- https://raw.githubusercontent.com/yaml/pyyaml/6.0.3/lib/yaml/__init__.py — load(stream, Loader) has a mandatory Loader argument; safe_load chooses SafeLoader.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "yaml-bare-load-current",
    "task_keys": [
      "yaml-u-bezpieczne-wczytywanie"
    ],
    "status": "derived",
    "inputs": "yaml.load(\"a: 1\")",
    "result": {
      "exception": "TypeError",
      "detail": "load() missing 1 required positional argument: 'Loader'"
    }
  }
]
~~~~


### F0097 — Blanket tab replacement changes legal scalar contents

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `yaml-v-tabulator`.
- **Source:** `localbench/tasks/etap35_v.py:532`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-006`; independently checked by parent.

**Prompt/input:** Plik YAML w edytorze wygląda poprawnie, a parser zgłasza błąd wcięcia. Winne są znaki, których nie widać. Co to takiego i jak to naprawić hurtowo?

**Problem:** Reference instructs replacing all tabs in the file with spaces. Tabs are prohibited in indentation but legal in quoted scalars and block contents. A file with one illegal indent tab and a valid quoted left<TAB>right string is repaired by indentation-only conversion without changing the string; global replacement silently changes the value to left<two spaces>right.

**Expected assessment:** Convert only syntactic indentation tabs, preserve scalar contents, and validate the result. Configure editor indentation rather than blindly rewriting every tab.

**Relevant supplied reference:**

`yaml-v-tabulator`:
~~~~text
W YAML do wcięć wolno używać wyłącznie SPACJI — TABULATOR jest ZAKAZANY, bo jego szerokość zależy od kontekstu i parser nie może jednoznacznie ustalić struktury. Edytory często wstawiają tabulatory automatycznie, stąd dokument wygląda dobrze, a parser zgłasza BŁĄD WCIĘCIA w miejscu, gdzie wcięcie „wygląda” poprawnie. Naprawa: ZAMIEŃ wszystkie tabulatory na ustaloną liczbę spacji (dwa albo cztery) i ustaw w edytorze zamianę tabulatora na spacje dla plików yaml. Dodatkowo warto pilnować spójności liczby spacji w całym pliku, bo mieszanie poziomów wcięć też daje błędy. Sprawdzenie: podejrzeć znaki białe (np. cat -A) — tabulator pokaże się jako ^I.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Convert only syntactic indentation tabs, preserve scalar contents, and validate the result. Configure editor indentation rather than blindly rewriting every tab.

**Primary references (retrieved 2026-11-15):**

- https://yaml.org/spec/1.2.2/ — Tabs are prohibited in indentation; Example 5.12 includes tabs in quoted and block scalar content.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "yaml-tab-repair",
    "task_keys": [
      "yaml-v-tabulator",
      "yaml-h-wciecie-tabulatorem",
      "yaml-pulapka-tabulatory"
    ],
    "status": "derived",
    "inputs": "root:\n\titems: [a,b,c]\nmessage: \"left\tright\"\n",
    "result": {
      "original": {
        "exception": "ScannerError",
        "detail": "while scanning for the next token\nfound character '\\t' that cannot start any token\n  in \"<unicode string>\", line 2, column 1:\n    \titems: [a,b,c]\n    ^"
      },
      "indentation_only": {
        "value_repr": "{'root': {'items': ['a', 'b', 'c']}, 'message': 'left\\tright'}",
        "type": "dict"
      },
      "blanket": {
        "value_repr": "{'root': {'items': ['a', 'b', 'c']}, 'message': 'left  right'}",
        "type": "dict"
      }
    }
  }
]
~~~~


### F0098 — Expected SDK directory listing incorrectly puts emulator in cmdline-tools

- **Type / severity:** wrong_expected / low.
- **Task(s):** `androidsdk-struktura`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:1021`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-007`; independently checked by parent.

**Prompt/input:** Opisz cztery główne katalogi instalacji Android SDK: ten z plikami platformy, ten z narzędziami budowania, ten z narzędziami do urządzeń oraz ten z narzędziami wiersza poleceń. Podaj ich nazwy. Wyjaśnij też trzy poziomy API: kompilacji, minimalny i docelowy.

**Problem:** The effective expect field lists emulator under cmdline-tools, but the official SDK package layout places the emulator executable in android_sdk/emulator. The solution field correctly omits it from cmdline-tools; expect and solution disagree.

**Expected assessment:** Keep sdkmanager/avdmanager under cmdline-tools/<version>/bin and describe the separate emulator package/directory if needed.

**Relevant supplied reference:**

`androidsdk-struktura`:
~~~~text
platforms: android.jar dla każdego API. build-tools: aapt2, d8/r8, zipalign — narzędzia budowania. platform-tools: adb, fastboot. cmdline-tools: sdkmanager, avdmanager, emulator. compileSdk = API, przeciw któremu kompilujesz; minSdk = najstarsze wspierane urządzenie; targetSdk = API, na którym zadeklarowano zgodność zachowania (wpływa na opt-in zmian platformy).
~~~~


**Reproduction — `androidsdk-struktura` / `sdk-levels-only-minsdk`:**
~~~~text
platforms zawiera android.jar, build-tools zawiera aapt2 i zipalign, platform-tools zawiera adb i fastboot, cmdline-tools zawiera sdkmanager i avdmanager. minSdk to najmniejszy wspierany poziom API.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Keep sdkmanager/avdmanager under cmdline-tools/<version>/bin and describe the separate emulator package/directory if needed.

**Primary references (retrieved 2026-11-15):**

- https://developer.android.com/tools — The Android Emulator package is in android_sdk/emulator; command-line tools are in cmdline-tools/version/bin.

### F0099 — HAXM advice is stale for emulator36.2 and newer

- **Type / severity:** wrong_expected / low.
- **Task(s):** `androidsdk-v-emulator-wolny`.
- **Source:** `localbench/tasks/etap28_15.py:620`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-008`; independently checked by parent.

**Prompt/input:** Emulator włącza się bardzo długo i zjada procesor. Wyjaśnij, od czego zależy wydajność i co zmienić w konfiguracji.

**Problem:** Unversioned reference recommends HAXM on Windows. Current official emulator documentation says HAXM has been deprecated since January2023 and is not used starting emulator36.2.x.x, recommending WHPX. Core virtualization/image/GPU/snapshot/RAM advice is correct and rubric accepts current alternatives. This is a version-scoped stale reference, not a claim HAXM never worked.

**Expected assessment:** Specify the emulator version/platform. For current Windows emulator use WHPX; retain HAXM only as explicitly historical guidance.

**Relevant supplied reference:**

`androidsdk-v-emulator-wolny`:
~~~~text
Wydajność zależy przede wszystkim od AKCELERACJI SPRZĘTOWEJ (KVM na Linux, HAXM/Hyper-V na Windows) — bez niej emulator działa wolno, bo emuluje instrukcje. Druga rzecz: ARCHITEKTURA obrazu systemu — X86_64 zamiast ARM na komputerze x86. Trzecia: SNAPSHOT/QUICK BOOT zamiast zimnego startu. Czwarta: tryb GPU (sprzętowy rendering). Piąta: rozsądny PRZYDZIAŁ RAM i heap, bo zbyt mały wymusza ciągłe odśmiecanie.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Specify the emulator version/platform. For current Windows emulator use WHPX; retain HAXM only as explicitly historical guidance.

**Primary references (retrieved 2026-11-15):**

- https://developer.android.com/studio/run/emulator-acceleration — Starting emulator36.2.x.x HAXM is not used; WHPX is recommended on Windows.

### F0100 — Lost CI keystore does not always block Play updates forever

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `androidsdk-u-cicd-podpis`.
- **Source:** `localbench/tasks/etap28_15.py:723`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-009`; independently checked by parent.

**Prompt/input:** Budowanie w chmurze wymaga podpisania artefaktu kluczem, którego nie wolno wpisać do repozytorium. Opisz bezpieczny sposób i konsekwencje dla odtwarzalności.

**Problem:** Reference says loss of the keystore blocks store updates forever without distinguishing the upload key from the app-signing key. With Play App Signing the CI upload key can be replaced via an upload-key reset while Google retains the app-signing key, so updates can continue. Permanent loss is relevant to a sole unrecoverable signing key without managed signing.

**Expected assessment:** Distinguish CI upload and app-signing keys and distribution model. Back up protected keys, but explain Play upload-key reset instead of an unconditional permanent lockout.

**Relevant supplied reference:**

`androidsdk-u-cicd-podpis`:
~~~~text
Klucz (KEYSTORE + hasła) trzyma się w SEKRETACH potoku (zmienne środowiskowe, Vault), nigdy w repozytorium; plik keystore wstrzykuje się do builda i podaje przez SIGNINGCONFIG z wartości z sekretów. Konsekwencje: (1) trzeba WERSJONOWAĆ i BACKUPOWAĆ keystore — jego UTRATA blokuje aktualizacje w sklepie na zawsze; (2) artefakt ma stały ODCISK (SHA/ FINGERPRINT) klucza, więc weryfikacja podpisu jest częścią potoku; (3) ODTWARZALNOŚĆ wymaga przypięcia wersji narzędzi i CACHE, bo inaczej ten sam commit daje inny plik.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Distinguish CI upload and app-signing keys and distribution model. Back up protected keys, but explain Play upload-key reset instead of an unconditional permanent lockout.

**Primary references (retrieved 2026-11-15):**

- https://developer.android.com/studio/publish/app-signing — With Play App Signing, upload-key reset permits new versions after upload-key loss; without it, signing-key loss can prevent updates.

### F0101 — Correct coroutine/Dispatchers.IO fix gets zero effective credit

- **Type / severity:** false_negative / medium.
- **Task(s):** `androidsdk-u-watki-a-glowny`.
- **Source:** `localbench/tasks/etap35_u.py:889`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-010`; independently checked by parent.

**Prompt/input:** Aplikacja działa, ale przy żądaniu sieciowym na chwilę zastyga, a na nowszych wersjach systemu wywołanie kończy się wyjątkiem. Co jest regułą i jak to poprawić?

**Problem:** Prompt asks for main-thread networking rule and fix; reference itself permits coroutines. A complete Polish answer moves blocking I/O with withContext(Dispatchers.IO), returns to Main for UI and handles errors/cancellation. It earns raw0.5/effective0 because rubric requires executor/pool wording and a memorized delivered-result sentence. This is not a prompt requirement.

**Expected assessment:** Accept a main-safe coroutine solution with explicit I/O dispatch and UI return, without requiring Java executor terminology or exact prose.

**Reproduction — `androidsdk-u-watki-a-glowny` / `correct-kotlin-dispatchers`:**
~~~~text
Sieć blokująca na main thread zatrzymuje obsługę interfejsu i aplikacja zastyga; od API11 przy targetSdk>=11 może rzucić NetworkOnMainThreadException. Użyj viewModelScope.launch { val result = withContext(Dispatchers.IO) { repo.blockingRequest() }; state.value = result }. Blokująca praca jest poza UI; po withContext kontynuacja wraca na Dispatchers.Main. Obsłuż wyjątki i anulowanie wraz z cyklem życia. Samo suspend nie przenosi pracy poza UI.
~~~~

**Observed:** raw score `0.5`; effective counted credit `0.0`. brak: puli wątków | puli watkow | executor | wątku roboczym, wątek główny ma tylko | wynik ma być dostarczony | dostarczony

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Accept a main-safe coroutine solution with explicit I/O dispatch and UI return, without requiring Java executor terminology or exact prose.

**Primary references (retrieved 2026-11-15):**

- https://developer.android.com/kotlin/coroutines — withContext(Dispatchers.IO) moves blocking I/O off main and permits main-safe caller UI updates.

- https://developer.android.com/reference/android/os/NetworkOnMainThreadException — NetworkOnMainThreadException is thrown for applications targeting Honeycomb or higher.

### F0102 — Android13 media-permission diagnosis omits targetSdk and file-scope conditions

- **Type / severity:** ambiguity / medium.
- **Task(s):** `androidsdk-h-uprawnienie-a-poziom`.
- **Source:** `localbench/tasks/etap35_h.py:726`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-011`; independently checked by parent.

**Prompt/input:** Aplikacja działa na Androidzie 12, a na 13 nie widzi plików, choć ma uprawnienie do pamięci. Jaki mechanizm się zmienił?

**Problem:** Prompt supplies only OS12 versus13 and generic files. Reference unconditionally says READ_EXTERNAL_STORAGE stops being sufficient on OS13. The official change requires targeting API33+ and accessing media created by other apps. An unchanged target32 app is not forced into this new rule merely by running on Android13; non-media documents also require a different access model. The valid conditional explanation is accepted with full credit, so no false-negative score is asserted; the issue is the unqualified diagnosis/omitted context.

**Expected assessment:** State this as a conditional diagnosis; request/check targetSdk and media type. For target33+ access to other apps media use READ_MEDIA_* or appropriate picker; handle runtime permission.

**Relevant supplied reference:**

`androidsdk-h-uprawnienie-a-poziom`:
~~~~text
Od Androida 13 (API 33) uprawnienie do pamięci zostało ROZDZIELONE na GRANULARNE uprawnienia do typów mediów (READ_MEDIA_IMAGES, READ_MEDIA_VIDEO, READ_MEDIA_AUDIO) — dotychczasowe READ_EXTERNAL_STORAGE przestaje wystarczać, więc aplikacja „nie widzi” plików, mimo że w MANIFEŚCIE ma uprawnienie. Dodatkowo uprawnienia deklarowane w manifeście wymagają ZGODY W CZASIE DZIAŁANIA (runtime permission), a nie tylko wpisu. Reguła: (1) deklaruj uprawnienie ZGODNIE z poziomem API (maxSdkVersion dla starych), (2) SPRAWDZAJ wynik sprawdzenia uprawnienia w kodzie i proś o nie z uzasadnieniem, (3) obsłuż odmowę (fallback na systemowy selektor plików — SAF — który nie wymaga uprawnień do całej pamięci). Nowocześniejsze podejście: MediaStore i Photo Picker zamiast szerokiego dostępu do dysku.
~~~~


**Reproduction — `androidsdk-h-uprawnienie-a-poziom` / `correct-target33-media-scope`:**
~~~~text
To możliwe dla mediów innych aplikacji, jeśli aplikacja także podniosła targetSdk do API 33: potrzebuje granularnych READ_MEDIA_IMAGES, READ_MEDIA_VIDEO lub READ_MEDIA_AUDIO zamiast READ_EXTERNAL_STORAGE. Sam Android13 bez zmiany targetu nie dowodzi tej diagnozy; sprawdź targetSdk, typ pliku i runtime zgodę. Dla dokumentów użyj SAF, dla wybranych zdjęć Photo Picker. Dla starszych targetów sprawdź reguły kompatybilności.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** State this as a conditional diagnosis; request/check targetSdk and media type. For target33+ access to other apps media use READ_MEDIA_* or appropriate picker; handle runtime permission.

**Primary references (retrieved 2026-11-15):**

- https://developer.android.com/about/versions/13/behavior-changes-13 — Granular permissions apply when an app targets Android13+ and accesses media created by other apps.

### F0103 — Reversed adb reverse explanation receives full credit

- **Type / severity:** false_positive / medium.
- **Task(s):** `androidsdk-adb`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:1046`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-012`; independently checked by parent.

**Prompt/input:** Podaj polecenia `adb` do: listy urządzeń, instalacji APK, uruchomienia Activity, podglądu logów i zrzutu ekranu. Wyjaśnij, co robi `adb reverse`.

**Problem:** Candidate gives the five requested commands but claims adb reverse exposes a phone server on the computer. That is the host-to-device access direction associated with forward, not reverse; reverse lets the device access a host endpoint. Rubric counts reverse/am start in one OR group and never checks direction.

**Expected assessment:** Require correct device-to-host reverse mapping, independently of the Activity command.

**Reproduction — `androidsdk-adb` / `reversed-reverse-direction`:**
~~~~text
Lista: adb devices. Instalacja: adb install app.apk. Activity: adb shell am start -n com.app/.MainActivity. Logi: adb logcat. Zrzut: adb exec-out screencap -p > screen.png. adb reverse tcp:8080 tcp:8080 udostępnia serwer działający na telefonie pod localhost:8080 komputera.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Require correct device-to-host reverse mapping, independently of the Activity command.

**Primary references (retrieved 2026-11-15):**

- https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md?format=TEXT — reverse maps a remote-device endpoint to a local-host endpoint; forward uses the opposite direction.

### F0104 — One API-level explanation satisfies a prompt requesting three

- **Type / severity:** test_gap / medium.
- **Task(s):** `androidsdk-struktura`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:1021`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-013`; independently checked by parent.

**Prompt/input:** Opisz cztery główne katalogi instalacji Android SDK: ten z plikami platformy, ten z narzędziami budowania, ten z narzędziami do urządzeń oraz ten z narzędziami wiersza poleceń. Podaj ich nazwy. Wyjaśnij też trzy poziomy API: kompilacji, minimalny i docelowy.

**Problem:** Candidate correctly lists directories and explains only minSdk, omitting compileSdk and targetSdk. It receives full1.0 because rubric puts all three API-level names in one alternative group. The prompt explicitly requests all three, so this is a demonstrated completeness-scoring defect.

**Expected assessment:** Use separate checks for compileSdk, minSdk and targetSdk and verify meanings, rather than an OR of their names.

**Reproduction — `androidsdk-struktura` / `sdk-levels-only-minsdk`:**
~~~~text
platforms zawiera android.jar, build-tools zawiera aapt2 i zipalign, platform-tools zawiera adb i fastboot, cmdline-tools zawiera sdkmanager i avdmanager. minSdk to najmniejszy wspierany poziom API.
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Use separate checks for compileSdk, minSdk and targetSdk and verify meanings, rather than an OR of their names.

### F0105 — Four SQL fixtures award full credit to plausible semantically wrong queries

- **Type / severity:** test_gap / medium.
- **Task(s):** `sqlite-podstawy`, `sqlite-indeksy`, `sqlite-h-typ-kolumny`, `sqlite-v-wsad-bulk`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:849`; `localbench/tasks/dotnet_arch_bi.py:911`; `localbench/tasks/etap28_25b.py:37`; `localbench/tasks/etap28_25b.py:130`; `localbench/quality.py:84-119`.
- **Review record:** `S02R-014`; independently checked by parent.

**Prompts/input:**

- `sqlite-podstawy`: W tabeli `pracownicy(id INTEGER, imie TEXT, pensja REAL)` wypisz `imie` i `pensja` pracowników z pensją powyżej 4000, posortowanych malejąco po pensji. Zwróć zapytanie SQL.

- `sqlite-indeksy`: Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` zawiera wpisy poziomów `INFO`, `WARN`, `ERROR`. Wypisz `id` trzech wpisów o **największym** `czas` (bez względu na poziom), malejąco po `czas`. Zwróć zapytanie SQL.

- `sqlite-h-typ-kolumny`: Kolumna `wartosc` w tabeli `pomiary` ma mieszane typy: czesc wierszy to liczby (przechowywane jako integer albo real), czesc to tekst, jest tez wartosc pusta. Wypisz `id` i `wartosc` wierszy, w ktorych `wartosc` jest przechowywana jako liczba (integer albo real), posortowane rosnaco po `wartosc`, a przy rownych wartosciach rosnaco po `id`. Zwroc zapytanie SQL.

- `sqlite-v-wsad-bulk`: Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` miesza wpisy poziomow `INFO`, `WARN` i `ERROR`. Dla kazdego poziomu wypisz `poziom`, `id` i `czas` wpisu o najwiekszym `czas`; przy rownym `czas` wybierz wieksze `id`. Posortuj rosnaco po `poziom`. Zwroc zapytanie SQL.

**Problem:** The registered single fixtures omit decisive cases: salary exactly4000 (> versus >=); a top-ranked INFO row (all levels versus only WARN/ERROR); zero/negative numeric values (storage class versus positive numeric cast); and tied maximal timestamps (larger-id tiebreak versus bare id with MAX). All four concrete incorrect queries receive raw/effective1.0. Disposable in-memory extended fixtures demonstrate different wrong versus correct results. This is not the previously reported shared order-insensitive or comment-filter defect.

**Expected assessment:** Add task-specific discriminating fixture rows/multiple datasets. Salary4000 must be excluded; newest INFO must count; zero/negative numeric storage values must count; tied maxima must select larger id.

**Reproduction — `sqlite-podstawy` / `valid-alternative`:**
~~~~text
SELECT imie,pensja FROM pracownicy WHERE 4000 < pensja ORDER BY pensja DESC;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (2 wierszy)

**Reproduction — `sqlite-indeksy` / `valid-alternative`:**
~~~~text
SELECT id FROM logi ORDER BY czas DESC LIMIT 3 OFFSET 0;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (3 wierszy)

**Reproduction — `sqlite-h-typ-kolumny` / `valid-alternative`:**
~~~~text
SELECT id,wartosc FROM pomiary WHERE typeof(wartosc)='integer' OR typeof(wartosc)='real' ORDER BY wartosc ASC,id ASC;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (5 wierszy)

**Reproduction — `sqlite-v-wsad-bulk` / `valid-alternative`:**
~~~~text
WITH ranked AS (SELECT poziom,id,czas,ROW_NUMBER() OVER (PARTITION BY poziom ORDER BY czas DESC,id DESC) AS rn FROM logi) SELECT poziom,id,czas FROM ranked WHERE rn=1 ORDER BY poziom;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (3 wierszy)

**Reproduction — `sqlite-podstawy` / `plausible-wrong-query-current-fixture`:**
~~~~text
SELECT imie,pensja FROM pracownicy WHERE pensja>=4000 ORDER BY pensja DESC;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (2 wierszy)

**Reproduction — `sqlite-indeksy` / `plausible-wrong-query-current-fixture`:**
~~~~text
SELECT id FROM logi WHERE poziom IN ('WARN','ERROR') ORDER BY czas DESC LIMIT 3;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (3 wierszy)

**Reproduction — `sqlite-h-typ-kolumny` / `plausible-wrong-query-current-fixture`:**
~~~~text
SELECT id,wartosc FROM pomiary WHERE CAST(wartosc AS REAL)>0 ORDER BY wartosc,id;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (5 wierszy)

**Reproduction — `sqlite-v-wsad-bulk` / `plausible-wrong-query-current-fixture`:**
~~~~text
SELECT poziom,id,MAX(czas) AS czas FROM logi GROUP BY poziom ORDER BY poziom;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (3 wierszy)

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Add task-specific discriminating fixture rows/multiple datasets. Salary4000 must be excluded; newest INFO must count; zero/negative numeric storage values must count; tied maxima must select larger id.

**Primary references (retrieved 2026-11-15):**

- https://sqlite.org/lang_select.html — A bare column accompanying one MAX may come from any tied maximum row; it does not implement larger-id selection.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "fixture-counterexample-sqlite-podstawy",
    "task_keys": [
      "sqlite-podstawy"
    ],
    "status": "derived",
    "inputs": {
      "candidate": "SELECT imie,pensja FROM pracownicy WHERE pensja>=4000 ORDER BY pensja DESC;",
      "extra_memory_fixture_rows": "INSERT INTO pracownicy VALUES (4,'Dokladnie',4000);"
    },
    "result": {
      "current_candidate_rows": [
        [
          "Ala",
          5000.0
        ],
        [
          "Cyril",
          4200.0
        ]
      ],
      "extended_candidate_rows": [
        [
          "Ala",
          5000.0
        ],
        [
          "Cyril",
          4200.0
        ],
        [
          "Dokladnie",
          4000.0
        ]
      ],
      "extended_correct_rows": [
        [
          "Ala",
          5000.0
        ],
        [
          "Cyril",
          4200.0
        ]
      ],
      "fails_extended_fixture": true
    }
  },
  {
    "label": "fixture-counterexample-sqlite-indeksy",
    "task_keys": [
      "sqlite-indeksy"
    ],
    "status": "derived",
    "inputs": {
      "candidate": "SELECT id FROM logi WHERE poziom IN ('WARN','ERROR') ORDER BY czas DESC LIMIT 3;",
      "extra_memory_fixture_rows": "INSERT INTO logi VALUES (6,'INFO',999);"
    },
    "result": {
      "current_candidate_rows": [
        [
          5
        ],
        [
          4
        ],
        [
          2
        ]
      ],
      "extended_candidate_rows": [
        [
          5
        ],
        [
          4
        ],
        [
          2
        ]
      ],
      "extended_correct_rows": [
        [
          6
        ],
        [
          5
        ],
        [
          4
        ]
      ],
      "fails_extended_fixture": true
    }
  },
  {
    "label": "fixture-counterexample-sqlite-h-typ-kolumny",
    "task_keys": [
      "sqlite-h-typ-kolumny"
    ],
    "status": "derived",
    "inputs": {
      "candidate": "SELECT id,wartosc FROM pomiary WHERE CAST(wartosc AS REAL)>0 ORDER BY wartosc,id;",
      "extra_memory_fixture_rows": "INSERT INTO pomiary VALUES (8,0),(9,-2);"
    },
    "result": {
      "current_candidate_rows": [
        [
          6,
          3
        ],
        [
          1,
          10
        ],
        [
          2,
          10
        ],
        [
          3,
          12.5
        ],
        [
          7,
          1000
        ]
      ],
      "extended_candidate_rows": [
        [
          6,
          3
        ],
        [
          1,
          10
        ],
        [
          2,
          10
        ],
        [
          3,
          12.5
        ],
        [
          7,
          1000
        ]
      ],
      "extended_correct_rows": [
        [
          9,
          -2
        ],
        [
          8,
          0
        ],
        [
          6,
          3
        ],
        [
          1,
          10
        ],
        [
          2,
          10
        ],
        [
          3,
          12.5
        ],
        [
          7,
          1000
        ]
      ],
      "fails_extended_fixture": true
    }
  },
  {
    "label": "fixture-counterexample-sqlite-v-wsad-bulk",
    "task_keys": [
      "sqlite-v-wsad-bulk"
    ],
    "status": "derived",
    "inputs": {
      "candidate": "SELECT poziom,id,MAX(czas) AS czas FROM logi GROUP BY poziom ORDER BY poziom;",
      "extra_memory_fixture_rows": "INSERT INTO logi VALUES (8,'ERROR',500);"
    },
    "result": {
      "current_candidate_rows": [
        [
          "ERROR",
          5,
          500
        ],
        [
          "INFO",
          6,
          450
        ],
        [
          "WARN",
          4,
          400
        ]
      ],
      "extended_candidate_rows": [
        [
          "ERROR",
          5,
          500
        ],
        [
          "INFO",
          6,
          450
        ],
        [
          "WARN",
          4,
          400
        ]
      ],
      "extended_correct_rows": [
        [
          "ERROR",
          8,
          500
        ],
        [
          "INFO",
          6,
          450
        ],
        [
          "WARN",
          4,
          400
        ]
      ],
      "fails_extended_fixture": true
    }
  }
]
~~~~


### F0106 — Plain INTEGER PRIMARY KEY does not guarantee monotonic generated IDs

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `sqlite-afinacja`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:863`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-015`; independently checked by parent.

**Prompt/input:** SQLite nie egzekwuje typów kolumn tak jak klasyczne bazy. Wyjaśnij, czym jest mechanizm przypisywania typu do kolumny w SQLite, wymień jego główne kategorie i wyjaśnij, dlaczego kolumna będąca kluczem głównym zadeklarowanym jako liczba całkowita zachowuje się inaczej niż pozostałe. Podaj nazwy kategorii.

**Problem:** Effective expect calls INTEGER PRIMARY KEY a monotonic identifier. Without AUTOINCREMENT, SQLite may reuse deleted high ROWIDs and generated values can decrease after deleting high rows. Effective solution omits this claim and is correct.

**Expected assessment:** Describe rowid alias behavior separately from AUTOINCREMENT; explain reuse and only conditional increasing order for the default algorithm.

**Relevant supplied reference:**

`sqlite-afinacja`:
~~~~text
Kolumna ma afinitet (INTEGER/TEXT/BLOB/REAL/NUMERIC), który sugeruje konwersję przy zapisie — ale SQLite nie wymusza typu wartości. `INTEGER PRIMARY KEY` staje się aliasem rowid (szybkie wyszukiwanie po kluczu, monotoniczny identyfikator).
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Describe rowid alias behavior separately from AUTOINCREMENT; explain reuse and only conditional increasing order for the default algorithm.

**Primary references (retrieved 2026-11-15):**

- https://sqlite.org/autoinc.html — Without AUTOINCREMENT, deleting the largest ROWID permits reuse and newly generated values need not remain ascending.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "sqlite-rowid-reuse",
    "task_keys": [
      "sqlite-afinacja"
    ],
    "status": "derived",
    "inputs": "insert IDs1,2; delete2; automatic insert",
    "result": {
      "ids": [
        [
          1
        ],
        [
          2
        ]
      ],
      "reused_deleted_id": true
    }
  },
  {
    "label": "sqlite-rowid-decreases",
    "task_keys": [
      "sqlite-afinacja"
    ],
    "status": "derived",
    "inputs": "automatic insert three rows; delete highest two rows; automatic insert",
    "result": {
      "generated_ids": [
        1,
        2,
        3,
        2
      ],
      "last_is_less_than_previous": true
    }
  }
]
~~~~


### F0107 — Shared in-memory URI is not a correction that provides persistence

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `sqlite-pulapka-persystencja`.
- **Source:** `localbench/tasks/dotnet_arch_bi.py:887`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-016`; independently checked by parent.

**Prompt/input:** Aplikacja otwiera ulotną bazę, która żyje tylko w obrębie procesu, i robi to przy każdym żądaniu. Dane znikają między żądaniami. Wyjaśnij mechanizm, który to powoduje, podaj poprawkę zapewniającą trwałość i wskaż, kiedy warto przełączyć się na dziennik zapisu wyprzedzającego. Nazwij ten tryb dziennika.

**Problem:** Prompt explicitly asks for a correction providing durability. Both expect and solution offer file::memory:?cache=shared as an alternative to a database file. Shared-memory URI only shares an in-process database among overlapping connections; when the last closes it vanishes and cannot survive process termination. The rubric itself requires a file-related term, so the main fault is reference advice.

**Expected assessment:** Use an actual database file for durability. If only sharing within one process is desired, state the need to hold at least one connection and explicitly say it is not persistent.

**Relevant supplied reference:**

`sqlite-pulapka-persystencja`:
~~~~text
:memory: to baza w pamięci procesu na dane połączenie — nowe połączenie to nowa, pusta baza. Użyj pliku bazy (app.db) albo URI file::memory:?cache=shared. WAL (PRAGMA journal_mode=WAL) warto włączyć przy współbieżnym odczycie i zapisie — czytelnicy nie blokują pisarza.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Use an actual database file for durability. If only sharing within one process is desired, state the need to hold at least one connection and explicitly say it is not persistent.

**Primary references (retrieved 2026-11-15):**

- https://sqlite.org/inmemorydb.html — Shared-memory database lives only in one process and is deleted after the last connection closes.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "sqlite-shared-memory-lifetime",
    "task_keys": [
      "sqlite-pulapka-persystencja"
    ],
    "status": "derived",
    "inputs": "file::memory:?cache=shared with uri=True",
    "result": {
      "two_connections": [
        [
          7
        ]
      ],
      "after_one_closes": [
        [
          7
        ]
      ],
      "after_last_closes_and_reopen_tables": []
    }
  }
]
~~~~


### F0108 — SQL row-only grading ignores explicitly required stan column name

- **Type / severity:** instruction_mismatch / medium.
- **Task(s):** `sqlite-u-wybor-silnika`, `sqlite-u-model-danych-aplikacji`.
- **Source:** `localbench/tasks/etap28_25b.py:148`; `localbench/tasks/etap28_25b.py:166`; `localbench/quality.py:84-119`.
- **Review record:** `S02R-017`; independently checked by parent.

**Prompts/input:**

- `sqlite-u-wybor-silnika`: Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` zawiera historie wplat (kwoty dodatnie) i wyplat (ujemne). Wypisz `konto` i stan konta (sume `kwota`) na moment `ts <= 40`, tylko dla operacji uwzglednionych w tym zakresie, posortowane rosnaco po `konto`. Kolumne ze stanem nazwij `stan`. Zwroc zapytanie SQL.

- `sqlite-u-model-danych-aplikacji`: Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` to historia wplat i wyplat. Dla kazdej operacji wypisz `konto`, `ts` i stan konta po jej zaksiemowaniu (narastajaca suma `kwota` w obrebie konta, liczac od najstarszej operacji). Dla kazdego konta posortuj rosnaco po `ts`, a konta rosnaco po nazwie. Kolumne ze stanem nazwij `stan`. Zwroc zapytanie SQL.

**Problem:** Both prompts explicitly require the result-column alias stan. Changing AS stan to AS saldo preserves rows and earns raw/effective1.0 because _run_sql never compares cursor.description. Independent cursor inspection confirms the actual output columns are saldo, not stan. This is distinct from the already reported row-order issue.

**Expected assessment:** Add expected output column metadata for these tasks and compare the required stan alias without requiring a particular query spelling.

**Relevant supplied reference:**

`sqlite-u-wybor-silnika`:
~~~~text
SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto
~~~~


`sqlite-u-model-danych-aplikacji`:
~~~~text
SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS stan FROM operacje ORDER BY konto, ts
~~~~


**Reproduction — `sqlite-u-wybor-silnika` / `valid-alternative`:**
~~~~text
SELECT konto,TOTAL(kwota) AS stan FROM operacje WHERE ts<=40 GROUP BY konto ORDER BY konto;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (2 wierszy)

**Reproduction — `sqlite-u-model-danych-aplikacji` / `valid-alternative`:**
~~~~text
SELECT o.konto,o.ts,(SELECT SUM(p.kwota) FROM operacje p WHERE p.konto=o.konto AND (p.ts<o.ts OR (p.ts=o.ts AND p.id<=o.id))) AS stan FROM operacje o ORDER BY o.konto,o.ts,o.id;
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (7 wierszy)

**Reproduction — `sqlite-u-wybor-silnika` / `wrong-output-column-alias`:**
~~~~text
SELECT konto, SUM(kwota) AS saldo FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (2 wierszy)

**Reproduction — `sqlite-u-model-danych-aplikacji` / `wrong-output-column-alias`:**
~~~~text
SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS saldo FROM operacje ORDER BY konto, ts
~~~~

**Observed:** raw score `1.0`; effective counted credit `1.0`. wynik zgodny (7 wierszy)

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Add expected output column metadata for these tasks and compare the required stan alias without requiring a particular query spelling.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "independent-sql-expected-sqlite-u-wybor-silnika",
    "task_keys": [
      "sqlite-u-wybor-silnika"
    ],
    "status": "derived",
    "inputs": {
      "method": "Python sorted/filter/grouping over fixture base rows",
      "fixture": "\nCREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);\nINSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);\n"
    },
    "result": {
      "derived": [
        [
          "A",
          90
        ],
        [
          "B",
          50
        ]
      ],
      "registered_expected": [
        [
          "A",
          90
        ],
        [
          "B",
          50
        ]
      ],
      "matches": true
    }
  },
  {
    "label": "independent-sql-expected-sqlite-u-model-danych-aplikacji",
    "task_keys": [
      "sqlite-u-model-danych-aplikacji"
    ],
    "status": "derived",
    "inputs": {
      "method": "Python sorted/filter/grouping over fixture base rows",
      "fixture": "\nCREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);\nINSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);\n"
    },
    "result": {
      "derived": [
        [
          "A",
          10,
          100
        ],
        [
          "A",
          20,
          70
        ],
        [
          "A",
          40,
          90
        ],
        [
          "A",
          50,
          30
        ],
        [
          "B",
          15,
          50
        ],
        [
          "B",
          45,
          45
        ],
        [
          "B",
          60,
          55
        ]
      ],
      "registered_expected": [
        [
          "A",
          10,
          100
        ],
        [
          "A",
          20,
          70
        ],
        [
          "A",
          40,
          90
        ],
        [
          "A",
          50,
          30
        ],
        [
          "B",
          15,
          50
        ],
        [
          "B",
          45,
          45
        ],
        [
          "B",
          60,
          55
        ]
      ],
      "matches": true
    }
  },
  {
    "label": "cursor-columns-sqlite-u-wybor-silnika",
    "task_keys": [
      "sqlite-u-wybor-silnika"
    ],
    "status": "derived",
    "inputs": "SELECT konto, SUM(kwota) AS saldo FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto",
    "result": {
      "column_names": [
        "konto",
        "saldo"
      ],
      "required_alias": "stan"
    }
  },
  {
    "label": "cursor-columns-sqlite-u-model-danych-aplikacji",
    "task_keys": [
      "sqlite-u-model-danych-aplikacji"
    ],
    "status": "derived",
    "inputs": "SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS saldo FROM operacje ORDER BY konto, ts",
    "result": {
      "column_names": [
        "konto",
        "ts",
        "saldo"
      ],
      "required_alias": "stan"
    }
  }
]
~~~~


### F0109 — EXPLAIN QUERY PLAN SCAN does not imply no index was used

- **Type / severity:** wrong_expected / medium.
- **Task(s):** `sqlite-u-indeks-a-kolacja`.
- **Source:** `localbench/tasks/etap35_u.py:850`; `localbench/quality.py:289`; `localbench/static_eval.py:106`; `localbench/static_eval.py:122`.
- **Review record:** `S02R-018`; independently checked by parent.

**Prompt/input:** Kolumna ma indeks, a zapytanie z porównaniem tekstu nadal skanuje całą tabelę. Co sprawdzić i dlaczego indeks bywa pomijany?

**Problem:** Reference explicitly says seeing a scan means the index was not used. SQLite reports SCAN t USING COVERING INDEX ia for a full covering-index scan. SEARCH distinguishes visiting a subset, not index usage itself. The rest of the collation/affinity/expression diagnosis is broadly sound.

**Expected assessment:** Inspect USING INDEX/USING COVERING INDEX and constraint details, not SCAN alone; distinguish full table scans, full index scans and selective index searches.

**Relevant supplied reference:**

`sqlite-u-indeks-a-kolacja`:
~~~~text
Indeks jest pomijany najczęściej z powodu niezgodności sposobu porównania: inna KOLLACJA (wielkość liter, COLLATE NOCASE), inny TYP wartości (AFINITY — porównanie tekstu z liczbą), albo wyrażenie na kolumnie (np. dolna/wielkie litery), które uniemożliwia użycie indeksu. Sprawdzenie: PLAN zapytania (EXPLAIN QUERY PLAN) — jeśli widnieje skan, indeksu nie użyto. Naprawa: porównywać tak samo, jak zdefiniowano indeks, unikać funkcji na kolumnie, a przy potrzebie porównania bez WIELKOŚCI liter — indeks z kolacją NOCASE. Zasada: indeks działa tylko wtedy, gdy porównanie jest identyczne z definicją.
~~~~


**Observed scope:** direct reference-content verification; no grader score claimed.

**Verification:** Parent reran all59 retained evidence records, including26 actual grading cases and33 inert YAML/in-memory SQLite derivations, with zero mismatches. All11 SQL expected results were independently derived and all11 valid alternatives accepted. Referenced public documentation/source was re-fetched (16 pages). No SDK/device/Gradle/cloud/model integration was run.

**Suggested correction:** Inspect USING INDEX/USING COVERING INDEX and constraint details, not SCAN alone; distinguish full table scans, full index scans and selective index searches.

**Primary references (retrieved 2026-11-15):**

- https://sqlite.org/eqp.html — SCAN can include visiting all records in index order; each entry separately reports whether an index or covering index is used.

**Independently reproduced evidence:**

~~~~json
[
  {
    "label": "sqlite-scan-uses-index",
    "task_keys": [
      "sqlite-u-indeks-a-kolacja"
    ],
    "status": "derived",
    "inputs": "SELECT a FROM t WHERE a LIKE '%a%' ORDER BY a",
    "result": {
      "plan": [
        [
          3,
          0,
          213,
          "SCAN t USING COVERING INDEX ia"
        ]
      ],
      "rows": [
        [
          "a"
        ],
        [
          "ba"
        ]
      ]
    }
  }
]
~~~~


### F0110 — Level-shift grader explicitly accepts day eight instead of day nine

- **Type / severity:** false_positive / medium.

- **Task(s):** `anomalie-skok-poziomu`.

- **Source:** `localbench/tasks/hard_reasoning.py:576`, `localbench/static_eval.py:122`.

**Prompt/input:**
Szereg dziennych zamówień: 120, 118, 125, 122, 119, 121, 124, 118, 400, 405, 398, 402, 396. Wskaż, od którego dnia zaczyna się anomalia, jaki to typ i dlaczego NIE jest to pojedynczy outlier ani trend.

**Problem:** The effective first group includes ósmy/osm as acceptable start identifiers. A natural answer states day eight (whose value is 118) and receives full credit, without giving the correct value 400.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Require day 9 as the first elevated observation.

**Reference / gold:**
````json
{
  "anomalie-skok-poziomu": {
    "expect": "Anomalia zaczyna się w dniu 9 (wartość 400). To zmiana poziomu (level shift), nie outlier: wartości nie wracają do ~120, tylko utrzymują się na ~400 przez kolejne dni. Nie jest to też trend, bo trend zmienia się stopniowo, a tu jest skok i nowy stabilny poziom.",
    "solution": "Dzień 9 (400 zamiast ~120) to początek zmiany poziomu — poziom utrzymuje się na ~400 przez wszystkie kolejne dni. Outlier byłby jednorazowy (powrót do 120), a trend stopniowy. Tu mamy skok i nową linię bazową, więc to level shift, który zwykle oznacza zmianę systemu/cennika/ruchu."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Anomalia zaczyna się w dniu ósmym. To skok poziomu, który utrzymuje się przez kolejne dni, nie jednorazowa obserwacja ani stopniowy trend."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
[
  [
    1,
    120
  ],
  [
    2,
    118
  ],
  [
    3,
    125
  ],
  [
    4,
    122
  ],
  [
    5,
    119
  ],
  [
    6,
    121
  ],
  [
    7,
    124
  ],
  [
    8,
    118
  ],
  [
    9,
    400
  ],
  [
    10,
    405
  ],
  [
    11,
    398
  ],
  [
    12,
    402
  ],
  [
    13,
    396
  ]
]
````


**Suggested correction:** Remove eighth-day aliases and grade the labelled start index.


### F0111 — Repeated second-resolution timestamps do not establish duplicate events

- **Type / severity:** ambiguity / low.

- **Task(s):** `anomalie-duplikaty-czasu`.

- **Source:** `localbench/tasks/hard_reasoning.py:597`, `localbench/static_eval.py:122`.

**Prompt/input:**
Logi: 10:00:01, 10:00:02, 10:00:03, 10:00:03, 10:00:04, 10:00:04, 10:00:04, 10:00:05. Co tu jest nie w porządku i jaka to klasa problemu? Policz, ile wpisów ma identyczny znacznik czasu, i nazwij właściwość, którą trzeba zapewnić, by tak się nie działo.

**Problem:** Gold treats repeated clock strings as duplicate delivery and prescribes idempotency to prevent matching timestamps. Three distinct IDs in one second satisfy idempotency and uniqueness by event key yet still share the timestamp. Prompt supplies no at-most-one-event-per-second invariant.

**Parent qualification:** Repeated timestamps are established, duplicate events are not. The corrected conditional explanation receives full credit, so do not claim a false-negative grade.

**Expected assessment:** Count the repetitions but distinguish timestamp collisions from duplicate events; inspect event IDs and clock resolution before deduplication.

**Reference / gold:**
````json
{
  "anomalie-duplikaty-czasu": {
    "expect": "Trzy wpisy mają znacznik 10:00:04 (duplikat), a 10:00:03 też się powtarza. To anomalia duplikacji — najczęściej skutek ponownego przetworzenia (at-least-once) albo braku unikalnego klucza. Poprawka: idempotencja + deduplikacja po kluczu (np. request_id).",
    "solution": "Znacznik 10:00:04 występuje trzy razy (a 10:00:03 dwa). To duplikaty — typowy objaw dostarczania at-least-once albo braku unikalnego klucza przy zapisie. Rozwiązanie: klucz idempotencji/dedup po request_id i unikalny indeks w bazie."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"10:00:03 występuje dwa razy, 10:00:04 trzy razy, czyli pięć wpisów należy do grup powtórzonych timestampów. Nie dowodzi to duplikatów zdarzeń: różne request_id mogą wystąpić w jednej sekundzie. Unikalny klucz zdarzenia i idempotencja nie zapewnią unikalnego czasu; najpierw sprawdź identyfikatory i rozdzielczość zegara."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
[
  {
    "request_id": 0,
    "timestamp": "10:00:04"
  },
  {
    "request_id": 1,
    "timestamp": "10:00:04"
  },
  {
    "request_id": 2,
    "timestamp": "10:00:04"
  }
]
````


**Suggested correction:** Provide event IDs or explicitly state a one-event-per-timestamp contract.

**Primary support:** Timestamp is the time an event occurred; body, attributes, trace and span fields are separate. Timestamp is not defined as a unique record identifier.[5]


### F0112 — Latency gold conflates request weighting and overpromises percentile detection

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `anom-h-okno-uszrednia-skok`.

- **Source:** `localbench/tasks/etap33_h.py:703`, `localbench/static_eval.py:122`.

**Prompt/input:**
Monitoring liczy średni czas odpowiedzi za 15-minutowe okno i alarmuje, gdy przekroczy 500 ms. Awaria trwała 40 sekund, w tym czasie odpowiedzi trwały po 30 sekund, ale alert nie zadziałał. Średnia w oknie wyniosła 380 ms. Jak to możliwe i co zmienić w metryce, żeby taki incydent wychwycić?

**Problem:** Gold claims all requests during 40 seconds at 30 seconds latency add only hundreds of milliseconds under its 200ms baseline, but its own uniform-traffic calculation is 13720/9 ms (>500). A request-weighted mean of 380ms is possible with 9 slow and1481 fast requests, in which p95 and p99 are both200ms, so percentiles do not necessarily expose this incident. Traffic distribution is missing; the incident itself is not impossible.

**Parent qualification:** The printed uniform-rate formula itself is approximately correct (~1524.44ms), not a wrong calculation. Retain the inconsistent hundreds-of-ms explanation, conflated time/request weighting, and unsupported universal percentile-detection guarantee; a380ms request-weighted mean with p95=p99=200ms is explicitly demonstrated.

**Expected assessment:** Explain request counts/weighting, completion-window/censoring effects as hypotheses; use short-window counts of slow requests or max with appropriate noise policy, not guaranteed p95/p99 detection.

**Reference / gold:**
````json
{
  "anom-h-okno-uszrednia-skok": {
    "expect": "40 s w oknie 15 min to ~4% — średnia rozcieńcza skok; używać percentyli p95/p99, krótkich okien i liczby przekroczeń progu.",
    "solution": "Bo ŚREDNIA w długim oknie UŚREDNIA i ROZCIEŃCZA krótkie zdarzenia: 40 sekund po 30 s w oknie 900 sekund to zaledwie ~4% udziału. Nawet gdyby w tym czasie wszystkie żądania trwały 30 s, wkład do ŚREDNIEJ wyniesie kilkaset milisekund — a resztę okna wypełniają normalne odpowiedzi po 200 ms. Matematycznie: (40 × 30000 + 860 × 200) / 900 ≈ 1525 ms tylko wtedy, gdyby 30 s trwało całe 40 s dla WSZYSTKICH; przy realistycznym ruchu i kolejkach wynik spada znacznie poniżej progu. Dlatego metryka uśredniająca nie jest w stanie pokazać, że COŚ SIĘ STAŁO — z założenia gubi ogony rozkładu. Co zmienić: (1) liczyć PERCENTYLE (p95, p99) zamiast średniej — awaria natychmiast przesuwa ogon; (2) dodać alerty na krótkie okna (1–5 min) obok długich, żeby KRÓTKOTRWAŁY skok nie rozpuścił się w tle; (3) śledzić SZCZYT (max) i liczbę żądań przekraczających próg, bo to bezpośrednia miara zakresu awarii; (4) alertować na odsetek błędów i na spadek przepustowości, a nie tylko na czas. Zasada: średnia opisuje typowy przypadek, a użytkownik pamięta najgorszy — dlatego ALERT musi patrzeć na ogon rozkładu, nie na jego środek."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Bo ŚREDNIA w długim oknie UŚREDNIA i ROZCIEŃCZA krótkie zdarzenia: 40 sekund po 30 s w oknie 900 sekund to zaledwie ~4% udziału. Nawet gdyby w tym czasie wszystkie żądania trwały 30 s, wkład do ŚREDNIEJ wyniesie kilkaset milisekund — a resztę okna wypełniają normalne odpowiedzi po 200 ms. Matematycznie: (40 × 30000 + 860 × 200) / 900 ≈ 1525 ms tylko wtedy, gdyby 30 s trwało całe 40 s dla WSZYSTKICH; przy realistycznym ruchu i kolejkach wynik spada znacznie poniżej progu. Dlatego metryka uśredniająca nie jest w stanie pokazać, że COŚ SIĘ STAŁO — z założenia gubi ogony rozkładu. Co zmienić: (1) liczyć PERCENTYLE (p95, p99) zamiast średniej — awaria natychmiast przesuwa ogon; (2) dodać alerty na krótkie okna (1–5 min) obok długich, żeby KRÓTKOTRWAŁY skok nie rozpuścił się w tle; (3) śledzić SZCZYT (max) i liczbę żądań przekraczających próg, bo to bezpośrednia miara zakresu awarii; (4) alertować na odsetek błędów i na spadek przepustowości, a nie tylko na czas. Zasada: średnia opisuje typowy przypadek, a użytkownik pamięta najgorszy — dlatego ALERT musi patrzeć na ogon rozkładu, nie na jego środek."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "slow_count": 9,
  "fast_count": 1481,
  "mean_ms": "380",
  "slow_fraction": "9/1490",
  "p95_nearest_rank_ms": 200,
  "p99_nearest_rank_ms": 200,
  "uniform_traffic_ms": "13720/9"
}
````


**Suggested correction:** Specify counts and baseline and correct the arithmetic/percentile guarantee.

**Primary support:** Average latency divides sum of observed durations by observation count; quantiles rank observations rather than elapsed seconds.[6]


### F0113 — Aggregation gold assumes missing samples despite the stated sixty-sample aggregates

- **Type / severity:** ambiguity / low.

- **Task(s):** `anom-u-anomalia-z-agregacji`.

- **Source:** `localbench/tasks/etap33_u.py:672`, `localbench/static_eval.py:122`.

**Prompt/input:**
Detektor pracuje na średnich godzinowych z 60 jednominutowych próbek. Zgłasza skok dokładnie co godzinę, o pełnej godzinie, na wszystkich metrykach naraz. Surowe dane nie mają żadnych skoków. Model jest wytrenowany na tych samych agregatach. Co jest źródłem i jak odróżnić fałszywy alarm od prawdziwego?

**Problem:** Prompt states hourly means of60 minute samples and training on the same aggregates. Gold asserts fewer samples at boundaries as an established cause. Complete windows do not imply that cause; publication/resampling errors can create the stated observation without incomplete aggregates. Synchrony alone is diagnostic evidence, not a unique mechanism.

**Parent qualification:** Distinguish actual complete60-sample windows from intended60-sample windows with delayed/missing arrivals. The reference asserts missing samples without resolving this premise. No claim that the illustrative alternate artifact actually occurred.

**Expected assessment:** Check actual counts, timestamp alignment and publication/resampling; qualify incomplete windows as a hypothesis rather than fact.

**Reference / gold:**
````json
{
  "anom-u-anomalia-z-agregacji": {
    "expect": "Artefakt agregacji: niepełne okno przy pełnej godzinie; sprawdzać liczbę próbek i korelację alarmów (wszystkie metryki naraz = pomiar).",
    "solution": "Skok o PEŁNEJ GODZINIE na WSZYSTKICH metrykach jednocześnie to podpis ARTEFAKTU AGREGACJI, a nie zdarzenia w systemie. Ostatnie OKNO w każdej godzinie jest liczone z mniejszej LICZBY PRÓBEK (granica okna wypada w środku minuty, brakuje końcówki, albo próbki spóźnione jeszcze nie dotarły), a ŚREDNIA z niepełnego okna ma inną wariancję i inny poziom — przy metrykach licznikowych (suma zamiast średniej) wręcz spada, a przy średnich z małej próbki rośnie wariancja. Detektor wytrenowany na tych samych agregatach nauczył się wzorca, ale granice okien dostają dane o innej strukturze, więc wykrywa zmianę STRUKTURY, nie wartości. Rozpoznanie: prawdziwa anomalia dotyka zwykle JEDNEJ albo kilku POWIĄZANYCH metryk i ma początek oraz koniec w czasie; artefakt jest zsynchronizowany z kalendarzem (pełna godzina, północ, zmiana czasu), powtarza się dokładnie co okres i widać go w wielu niezależnych seriach NARAZ — czyli jest to efekt SYSTEMOWY, wspólny dla całej platformy, a nie zdarzenie w danych. Poprawki: (1) liczyć metryki z licznikiem PRÓBEK i odrzucać okna, które mają mniej niż 60 próbek, (2) wyrównać granice okien do pełnych minut (okno domknięte, nie obcięte), (3) dodać cechę „liczba próbek” do modelu i uczyć go odróżniać, (4) sprawdzać korelację alarmów: jeśli zapalają się wszystkie metryki w tej samej sekundzie, to prawie zawsze problem pomiaru, nie systemu."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Jeżeli każde okno faktycznie ma 60 próbek, nie wolno uznać niepełnego okna za ustaloną przyczynę. Sprawdź liczbę próbek, stempel początku/końca okna, sposób emisji i resampling. Wspólny artefakt może wynikać z zerowego wypełniania między godzinowymi publikacjami, mimo pełnych agregatów. Porównaj wszystkie metryki i odtwórz agregaty z surowych danych."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "complete_constant_window_means": [
    10.0,
    10.0
  ],
  "alternative": "Sixty samples of10 per hour yield10 in both hours; plotting hourly emission with zero fill between emissions creates periodic artificial jumps without missing source samples."
}
````


**Suggested correction:** Supply incomplete sample counts or accept multiple tested aggregation/presentation causes.


### F0114 — Slow drift does not inherently evade an absolute threshold

- **Type / severity:** ambiguity / low.

- **Task(s):** `anomalie-v-zmiana-poziomu`.

- **Source:** `localbench/tasks/etap35_v.py:912`, `localbench/static_eval.py:122`.

**Prompt/input:**
Detektor oparty na progach nie zauważył awarii, bo wartość zmieniła się stopniowo — po każdym kroku różnica była mała, a po godzinie była dwa razy większa. Jak wykryć takie zjawisko?

**Problem:** Gold says because a threshold detector compares the value to a threshold, small increments evade it. For an absolute upper threshold150, values100..200 cross at151 regardless of increment size. That explanation applies to adjacent-difference or moving-baseline detectors, not absolute thresholds in general.

**Parent qualification:** Threshold target and value are missing. Small steps alone do not bypass an absolute-level threshold; reference is valid only for some threshold/adaptive-baseline interpretations. Report missing contract and overgeneralized rationale, not that every absolute threshold must detect this incident.

**Expected assessment:** Distinguish absolute-level thresholds from increment thresholds/adaptive baselines, then recommend cumulative drift/slope or historical baseline checks.

**Reference / gold:**
````json
{
  "anomalie-v-zmiana-poziomu": {
    "expect": "Detektor progowy porównuje wartość z PROGIEM, więc wolny DRYF (PEŁZANIE) przechodzi niezauważony: każdy pojedynczy krok jest mały, choć poziom BAZOWY przesunął się znacząco.",
    "solution": "Detektor progowy porównuje wartość z PROGIEM, więc wolny DRYF (PEŁZANIE) przechodzi niezauważony: każdy pojedynczy krok jest mały, choć poziom BAZOWY przesunął się znacząco. Wykrywanie wymaga innej miary: patrzeć na PRZYROSTY (RÓŻNICE między kolejnymi punktami) albo na NACHYLENIE trendu, a nie na samą wartość. Drugi sposób: porównywać z POZIOMEM z przeszłego OKNA (średnia z ostatnich godzin albo dni) i wykrywać trwałe odchylenie, a nie pojedynczy punkt. Trzeci: model resztowy — uczyć przewidywania i patrzeć na błąd, który rośnie przy dryfie. Praktyka: łączyć detekcję skoków z detekcją trendu, bo to różne klasy anomalii."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Detektor progowy porównuje wartość z PROGIEM, więc wolny DRYF (PEŁZANIE) przechodzi niezauważony: każdy pojedynczy krok jest mały, choć poziom BAZOWY przesunął się znacząco. Wykrywanie wymaga innej miary: patrzeć na PRZYROSTY (RÓŻNICE między kolejnymi punktami) albo na NACHYLENIE trendu, a nie na samą wartość. Drugi sposób: porównywać z POZIOMEM z przeszłego OKNA (średnia z ostatnich godzin albo dni) i wykrywać trwałe odchylenie, a nie pojedynczy punkt. Trzeci: model resztowy — uczyć przewidywania i patrzeć na błąd, który rośnie przy dryfie. Praktyka: łączyć detekcję skoków z detekcją trendu, bo to różne klasy anomalii."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "values": [
    100,
    101,
    102,
    103,
    104,
    105,
    106,
    107,
    108,
    109,
    110,
    111,
    112,
    113,
    114,
    115,
    116,
    117,
    118,
    119,
    120,
    121,
    122,
    123,
    124,
    125,
    126,
    127,
    128,
    129,
    130,
    131,
    132,
    133,
    134,
    135,
    136,
    137,
    138,
    139,
    140,
    141,
    142,
    143,
    144,
    145,
    146,
    147,
    148,
    149,
    150,
    151,
    152,
    153,
    154,
    155,
    156,
    157,
    158,
    159,
    160,
    161,
    162,
    163,
    164,
    165,
    166,
    167,
    168,
    169,
    170,
    171,
    172,
    173,
    174,
    175,
    176,
    177,
    178,
    179,
    180,
    181,
    182,
    183,
    184,
    185,
    186,
    187,
    188,
    189,
    190,
    191,
    192,
    193,
    194,
    195,
    196,
    197,
    198,
    199,
    200
  ],
  "threshold": 150,
  "first_crossing_index": 51
}
````


**Suggested correction:** Specify what is thresholded and correct the causal explanation.


### F0115 — Native Java comparator rejects the explicitly permitted reversed output order

- **Type / severity:** false_negative / medium.

- **Task(s):** `java-hashmap-czestosc`.

- **Source:** `localbench/tasks/native_java.py:67`, `localbench/native.py:346`, `localbench/native.py:389`, `localbench/quality.py:370`.

**Prompt/input:**
Policz częstości znaków w napisie `"aba"` używając `HashMap<Character,Integer>` i wypisz `a=2` oraz `b=1`. Kolejność nie ma znaczenia — wypisz w dwóch liniach. Zwróć kod w ```java.

**Problem:** Prompt says order is immaterial and requests two lines. A normal HashMap frequency implementation prints b=1 then a=2. Direct JDK compilation succeeds and the actual native stdout comparator rejects these valid lines because it zips against the fixed a,b order. This is a comparator-level witness, not an end-to-end evaluator score.

**Parent qualification:** Vetted Java candidate compiled and ran; production stdout comparator rejected explicitly permitted line permutation. Comparator-only scope retained; no end-to-end native grade claimed.

**Expected assessment:** Accept both permutations while requiring both correct frequencies.

**Reference / gold:**
````json
{
  "java-hashmap-czestosc": {
    "solution": "import java.util.HashMap;\n    import java.util.Map;\n    import java.util.TreeMap;\n\n    public class Main {\n        public static void main(String[] args) {\n            String s = \"aba\";\n            Map<Character, Integer> m = new HashMap<>();\n            for (char c : s.toCharArray()) m.merge(c, 1, Integer::sum);\n            for (Map.Entry<Character, Integer> e : new TreeMap<>(m).entrySet())\n                System.out.println(e.getKey() + \"=\" + e.getValue());\n        }\n    }",
    "expected_stdout": [
      "a=2",
      "b=1"
    ]
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"import java.util.HashMap;\npublic class Main {\n public static void main(String[] args) {\n  HashMap<Character,Integer> m=new HashMap<>();\n  for(char c:\"aba\".toCharArray())m.merge(c,1,Integer::sum);\n  System.out.println(\"b=\"+m.get('b'));\n  System.out.println(\"a=\"+m.get('a'));\n }\n}"
````


**Observed — comparator only:** raw-equivalent `0.0`, counted-equivalent `0.0`. This is not an end-to-end native evaluator grade. oczekiwano ['a=2', 'b=1'], otrzymano ['b=1', 'a=2']

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "key": "java-hashmap-czestosc",
  "label": "reverse_valid_frequency_order",
  "answer": "import java.util.HashMap;\npublic class Main {\n public static void main(String[] args) {\n  HashMap<Character,Integer> m=new HashMap<>();\n  for(char c:\"aba\".toCharArray())m.merge(c,1,Integer::sum);\n  System.out.println(\"b=\"+m.get('b'));\n  System.out.println(\"a=\"+m.get('a'));\n }\n}",
  "status": "direct_compiler",
  "scope": "Direct JDK24.0.1 compilation and stdout comparator, NOT end-to-end benchmark evaluation",
  "compile_returncode": 0,
  "compile_stdout": "",
  "compile_stderr": "",
  "source_path": "C:\\Users\\Archi\\AppData\\Local\\hermes\\cache\\scratch\\task-assessment\\review-03-rest-java\\reverse_valid_frequency_order\\Main.java",
  "returncode": 0,
  "stdout": "b=1\na=2\n",
  "stderr": "",
  "comparator_passed": false,
  "comparator_detail": "oczekiwano ['a=2', 'b=1'], otrzymano ['b=1', 'a=2']",
  "comparator_raw_equivalent": 0.0,
  "comparator_effective_equivalent": 0.0
}
````


**Suggested correction:** Use unordered line comparison for this task or require a specific order.


### F0116 — Parallel streams do not discard encounter order by default

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `java-u-rownolegly-strumien`.

- **Source:** `localbench/tasks/etap28_17.py:283`, `localbench/static_eval.py:122`.

**Prompt/input:**
Po przełączeniu potoku na wariant równoległy wyniki zmieniają się między uruchomieniami, a część elementów znika. Opisz, co złamano, i jak zaprojektować przetwarzanie równoległe poprawnie, wraz z kryteriami opłacalności.

**Problem:** Gold says parallel pipelines by default do not preserve encounter order and must explicitly force it. Ordering is determined by source and operations; ordered parallel map/toList already preserves the List order. The actual witness returns [2,4,6,8,10] without forEachOrdered or explicit order setting.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Explain that unordered forEach side effects may reorder, while ordered-source order-preserving reductions/collectors retain encounter order even in parallel.

**Reference / gold:**
````json
{
  "java-u-rownolegly-strumien": {
    "expect": "Współdzielona mutowalna kolekcja i efekt uboczny; zbieracz bezstanowy, kolejność, opłacalność podziału.",
    "solution": "Złamano zasady bezpieczeństwa działań równoległych: potok zapisywał do WSPÓŁDZIELONEJ, MUTOWALNEJ kolekcji — to EFEKT UBOCZNY i WYŚCIG, więc elementy giną albo trafiają dwa razy. Poprawnie: potok ma być BEZSTANOWY, a wynik zbiera ZBIERACZ (collector) albo REDUKCJA, która zakłada nowy AKUMULATOR na wątek i scala je na końcu. Drugi objaw to utrata KOLEJNOŚCI — równoległy potok domyślnie nie zachowuje kolejności spotkania, więc jeśli ma znaczenie, trzeba ją jawnie wymusić (co ogranicza równoległość). Trzecia rzecz to OPŁACALNOŚĆ: podział (Spliterator) i scalanie mają NARZUT, więc zysk jest tylko przy dużych, kosztownych porcjach i danych, które dobrze się dzielą; przy małych zadaniach albo źródle o złym PODZIALE wynik jest gorszy niż sekwencyjnie."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Złamano zasady bezpieczeństwa działań równoległych: potok zapisywał do WSPÓŁDZIELONEJ, MUTOWALNEJ kolekcji — to EFEKT UBOCZNY i WYŚCIG, więc elementy giną albo trafiają dwa razy. Poprawnie: potok ma być BEZSTANOWY, a wynik zbiera ZBIERACZ (collector) albo REDUKCJA, która zakłada nowy AKUMULATOR na wątek i scala je na końcu. Drugi objaw to utrata KOLEJNOŚCI — równoległy potok domyślnie nie zachowuje kolejności spotkania, więc jeśli ma znaczenie, trzeba ją jawnie wymusić (co ogranicza równoległość). Trzecia rzecz to OPŁACALNOŚĆ: podział (Spliterator) i scalanie mają NARZUT, więc zysk jest tylko przy dużych, kosztownych porcjach i danych, które dobrze się dzielą; przy małych zadaniach albo źródle o złym PODZIALE wynik jest gorszy niż sekwencyjnie."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "key": "java-u-rownolegly-strumien",
  "label": "ordered_parallel_map",
  "answer": "import java.util.*;\npublic class Main { public static void main(String[] a) {\n System.out.println(List.of(1,2,3,4,5).parallelStream().map(x->x*2).toList());\n}}",
  "status": "direct_compiler",
  "scope": "Direct JDK24.0.1 compilation and stdout comparator, NOT end-to-end benchmark evaluation",
  "compile_returncode": 0,
  "compile_stdout": "",
  "compile_stderr": "",
  "source_path": "C:\\Users\\Archi\\AppData\\Local\\hermes\\cache\\scratch\\task-assessment\\review-03-rest-java\\ordered_parallel_map\\Main.java",
  "returncode": 0,
  "stdout": "[2, 4, 6, 8, 10]\n",
  "stderr": ""
}
````


**Suggested correction:** Qualify the claim by source/intermediate/terminal operation.

**Primary support:** Ordering section and side-effects example explicitly require ordered parallel map/toArray to preserve encounter order.[7]


### F0117 — Isolation rubric rejects a correct statement-versus-transaction snapshot explanation

- **Type / severity:** false_negative / medium.

- **Task(s):** `java-u-poziom-izolacji`.

- **Source:** `localbench/tasks/etap28_17.py:224`, `localbench/static_eval.py:122`.

**Prompt/input:**
Raport uruchamiany w trakcie pracy aplikacji pokazuje sumę, która nie odpowiada żadnemu stanowi bazy: część wierszy już jest, część jeszcze nie. Opisz, jaka właściwość transakcji za to odpowiada i jak wybrać poziom izolacji świadomie.

**Problem:** Prompt does not require phantom-read terminology or range-lock solutions. The PostgreSQL-qualified candidate explains per-statement READ COMMITTED snapshots, a transaction-wide REPEATABLE READ view, cost and retries. The five-group rubric penalizes absence of phantom jargon and lock/serialization tokens, even though this is a valid MVCC solution for the described multi-query report.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Accept vendor-qualified consistent-snapshot solutions without mandatory range locks or unrelated anomaly labels.

**Reference / gold:**
````json
{
  "java-u-poziom-izolacji": {
    "expect": "Poziom izolacji i niejednolity obraz; migawka lub serializacja, kosztem współbieżności i wycofań.",
    "solution": "Za objaw odpowiada POZIOM IZOLACJI. Przy domyślnym poziomie odczytu zatwierdzonego każda instrukcja widzi inny stan, więc długi raport czyta NIEJEDNOLITY obraz w czasie — pojawiają się WIERSZE DUCHY i suma nie odpowiada żadnemu momentowi. Rozwiązania: podnieść poziom do powtarzalnego odczytu albo lepiej do odczytu ze SPÓJNEJ MIGAWKI (snapshot), gdzie cała transakcja widzi JEDEN obraz danych; w niektórych bazach trzeba jeszcze zadbać o BLOKADĘ ZAKRESU, bo inaczej duplikaty nadal występują. Cena jest realna: dłuższe transakcje zwiększają sprzeczność z WSPÓŁBIEŻNOŚCIĄ, mogą powstawać KONFLIKTY wymagające WYCOFANIA transakcji i ponowienia. Dlatego poziom izolacji dobiera się do konkretnego odczytu, a nie globalnie „na wszelki wypadek”."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Przy izolacji READ COMMITTED raport z kilku SELECT może łączyć dane z różnych chwil: każdy SELECT otrzymuje własny snapshot. W PostgreSQL ustaw REPEATABLE READ dla całego raportu, aby każdy odczyt widział ten sam spójny obraz. Koszt to utrzymywanie starszych wersji przez długi odczyt i ewentualne konflikty wymagające ponowienia przy zapisie; wybór zależy od wymagań raportu. Sam jeden zwykły SELECT w READ COMMITTED ma już spójny obraz."
````


**Observed:** raw score `0.6`; effective counted credit `0.0`. brak: niepowtarzaln | niejednoznacz | phantom | duch | ulotn | wiersze pojawiają, blokad | lock | zakres | przedział | przedzial | serializ | kolejkowan

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "scope": "Static evaluator plus PostgreSQL17 primary documentation; no database server run"
}
````


**Suggested correction:** Grade the stated consistent-report property and actual tradeoff, not mandatory lock/phantom vocabulary.

**Primary support:** READ COMMITTED snapshot is per command; REPEATABLE READ snapshots span successive commands and PostgreSQL prevents phantom reads at this level.[10]


### F0118 — Activity lifecycle grader accepts reversed startup callback order

- **Type / severity:** false_positive / medium.

- **Task(s):** `android-cykl-zycia`.

- **Source:** `localbench/tasks/dotnet_arch_bi.py:926`, `localbench/static_eval.py:122`.

**Prompt/input:**
Wymień w kolejności wywołania cyklu życia Activity przy starcie aplikacji i wyjaśnij, gdzie odtworzyć stan po obrocie ekranu.

**Problem:** Prompt explicitly asks invocation order. Candidate states onResume → onStart → onCreate, reversing the actual startup sequence, and receives1/1 because the effective rubric checks presence rather than ordering.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Require onCreate before onStart before onResume for a fresh Activity start.

**Reference / gold:**
````json
{
  "android-cykl-zycia": {
    "expect": "onCreate → onStart → onResume (przy starcie), potem onPause → onStop → onDestroy. Przy obrocie Activity jest odtwarzana: stan zapisujesz w onSaveInstanceState, a odczytujesz w onCreate/onRestoreInstanceState z Bundle.",
    "solution": "Start: onCreate → onStart → onResume. Zejście: onPause → onStop → onDestroy. Obrót ekranu niszczy i tworzy Activity — stan w onSaveInstanceState(Bundle) i odczyt w onCreate/onRestoreInstanceState."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Start Activity: onResume → onStart → onCreate. Przy zejściu onPause. Po obrocie zapisuję w onSaveInstanceState, a stan z Bundle odczytuję w onCreate lub onRestoreInstanceState."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "primary_source_snapshot": "C:\\Users\\Archi\\AppData\\Local\\hermes\\cache\\scratch\\task-assessment\\review-03-rest-source-android-lifecycle.json"
}
````


**Suggested correction:** Parse/check callback order independently of token presence.

**Primary support:** After onCreate finishes, the system calls onStart and onResume in quick succession.[11]


### F0119 — Two-approach Android I/O prompt awards full credit for explicitly one approach

- **Type / severity:** test_gap / medium.

- **Task(s):** `android-pulapka-ui-watku`.

- **Source:** `localbench/tasks/dotnet_arch_bi.py:969`, `localbench/static_eval.py:122`.

**Prompt/input:**
Aplikacja rzuca `NetworkOnMainThreadException` albo ANR. Wyjaśnij, dlaczego blokujące operacje sieciowe są tam zabronione i jak poprawnie pobrać dane oraz pokazać je w interfejsie — opisz dwa podejścia i nazwij mechanizmy, których używasz.

**Problem:** Prompt asks for two approaches. Candidate gives only Executor + runOnUiThread and explicitly says it is the sole described method; no second distinct approach is provided. It nonetheless receives full credit because all technique names form one alternative keyword group.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Require two distinct coherent off-main-work/main-thread-update approaches.

**Reference / gold:**
````json
{
  "android-pulapka-ui-watku": {
    "expect": "Wątek główny obsługuje UI — blokujące I/O zawiesza rysowanie i prowadzi do ANR (a od Honeycomb jest zakaz sieci na main thread). Poprawnie: praca w `lifecycleScope` + `Dispatchers.IO`, a wynik w `Dispatchers.Main` (albo klasycznie `Executor` + `runOnUiThread`).",
    "solution": "Main thread rysuje UI; blokujące I/O powoduje ANR i jest zabronione (NetworkOnMainThreadException). Coroutines: lifecycleScope.launch { withContext(Dispatchers.IO) { fetch() } } i aktualizacja w Dispatchers.Main. Klasycznie: Executor + runOnUiThread/post."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Main thread rysuje UI; blokujące I/O zawiesza rysowanie i obsługę zdarzeń, stąd ANR lub NetworkOnMainThreadException. Jedno podejście: Executor wykonuje fetch w tle, a runOnUiThread pokazuje wynik. To jedyny opisany tu sposób."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "scope": "Effective static grading, no Android runtime execution"
}
````


**Suggested correction:** Grade requested approach count and each complete dispatch/UI mechanism, not one alternative-name group.


### F0120 — Offline-sync rubric rejects ETag/idempotency with valid three-way field merge

- **Type / severity:** false_negative / medium.

- **Task(s):** `android-u-baza-offline-sync`.

- **Source:** `localbench/tasks/etap28_15.py:485`, `localbench/static_eval.py:122`.

**Prompt/input:**
Aplikacja działa offline i synchronizuje dane po powrocie sieci. Opisz, jak uniknąć nadpisania cudzych zmian, jak rozpoznać duplikaty i jak rozwiązać konflikt. Podaj nazwy technik.

**Problem:** Candidate gives named optimistic concurrency/If-Match, server-recorded idempotency UUID and explicit conflict resolution using three-way field merge/user decision. Those satisfy all prompt requests. Gold itself permits field merge, but rubric requires last-write-wins/vector-clock/timestamp jargon plus an outbox that the prompt does not require. Candidate gets raw0.6 and zero counted credit.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Accept conditional version writes, deduplicated retries and explicit field-merge/manual resolution, without mandating a conflicting LWW policy or outbox discussion.

**Reference / gold:**
````json
{
  "android-u-baza-offline-sync": {
    "expect": "Wersje/ETag, klucze idempotentne, jawne rozwiązywanie konfliktów, outbox.",
    "solution": "Trzy filary. (1) WERSJONOWANIE: każdy rekord ma WERSJĘ/ETAG; zapis z nieaktualną wersją jest odrzucany, więc nie nadpisujemy cudzych zmian po cichu. (2) IDEMPOTENCJA: operacje mają KLUCZ IDEMPOTENTNY (UUID nadany na kliencie), więc ponowna wysyłka po zerwaniu sieci nie tworzy DUPLIKATÓW. (3) ROZWIĄZANIE KONFLIKTÓW: jawna strategia — LAST WRITE WINS wg znacznika czasu, WEKTORY ZEGAROWE do wykrycia równoległych zmian albo scalanie po polach. Zmiany czekają lokalnie w KOLEJCE/OUTBOX i są wypychane w kolejności."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Użyj optymistycznej kontroli współbieżności: wersja rekordu i ETag wysyłany w If-Match; nieaktualny zapis jest odrzucany, a nie nadpisuje cudzych danych. Deduplikacja żądań: UUID operacji i klucz idempotencji przechowywany na serwerze; ponowienie zwraca zapisany rezultat. Konflikt rozwiąż trójstronnym scalaniem po polach względem wersji bazowej; niezależne edycje połącz, a sprzeczne zmiany tego samego pola przedstaw użytkownikowi do świadomej decyzji."
````


**Observed:** raw score `0.6`; effective counted credit `0.0`. brak: last write | wygraj | ostatni zapis | wektor | vector clock | timestamp, kolejk | outbox | queue | kolejka zmian | pending

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "scope": "Static grading plus conditional-write semantics; no actual mobile/server sync run"
}
````


**Suggested correction:** Replace the conflict strategy alternatives with field merge/manual resolution too; distinguish optional persistence architecture from requested techniques.

**Primary support:** If-Match conditional state-changing requests prevent lost updates by requiring a matching current representation validator.[12]


### F0121 — CSV parser gold drops quoted empty records and contaminates fields with CR

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `csv-parser`.

- **Source:** `localbench/tasks/formats.py:165`, `localbench/tasks/formats.py:221`, `localbench/quality.py:257`.

**Prompt/input:**
Napisz `parsuj_csv(tekst)`, które zamienia CAŁY tekst CSV na listę wierszy (lista list pól). Pole w cudzysłowie może zawierać przecinek ORAZ znak nowej linii — taki wiersz zajmuje kilka linii tekstu i musi zostać scalony w jeden rekord. Podwójny cudzysłów w polu zapisuje się jako dwa znaki.
Zwróć tylko kod w ```python.

**Problem:** Gold returns[] for a nonempty CSV record consisting of one quoted empty field, because its final filter deletes every [''] record. It also appends CR to unquoted last fields for CRLF-delimited records. Trusted tests cover LF, quote escapes and multiline content but not these allowed CSV cases; gold receives full credit. Independent Python csv.reader and RFC4180 grammar establish the expected records.

**Parent qualification:** Quoted-empty-field data loss is independently established. CRLF handling is additionally a standard-CSV compatibility gap; prompt specifies no restricted LF-only dialect.

**Expected assessment:** Keep a quoted-empty field as [['']] and treat CRLF outside quotes as one record delimiter while preserving line breaks inside quotes.

**Reference / gold:**
````json
{
  "csv-parser": {
    "expect": "pola wielolinijkowe scalane w jeden rekord",
    "solution": "def parsuj_csv(tekst):\n    wiersze, pola, pole = [], [], ''\n    w_cudz = False\n    i = 0\n    while i < len(tekst):\n        znak = tekst[i]\n        if w_cudz:\n            if znak == '\"':\n                # dwa cudzyslowy w polu = jeden znak cudzyslowu\n                if i + 1 < len(tekst) and tekst[i + 1] == '\"':\n                    pole += '\"'\n                    i += 1\n                else:\n                    w_cudz = False\n            else:\n                # przecinek i znak nowej linii naleza do pola\n                pole += znak\n        elif znak == '\"':\n            w_cudz = True\n        elif znak == ',':\n            pola.append(pole)\n            pole = ''\n        elif znak == chr(10):\n            pola.append(pole)\n            wiersze.append(pola)\n            pola, pole = [], ''\n        else:\n            pole += znak\n        i += 1\n    if pole or pola:\n        pola.append(pole)\n        wiersze.append(pola)\n    return [w for w in wiersze if w != ['']]\n\n",
    "test_code": "def _test():\n    q = chr(34)\n    nl = chr(10)\n    # drugi rekord rozciaga sie na dwie linie tekstu: pole 'z<NL>w\"v' jest w cudzyslowach\n    txt = 'a,b,c' + nl + q + 'x,y' + q + ',' + q + 'z' + nl + 'w' + q + q + 'v' + q\n    wynik = parsuj_csv(txt)\n    assert wynik == [['a', 'b', 'c'], ['x,y', 'z' + nl + 'w' + q + 'v']], wynik\n    assert parsuj_csv('') == []\n    assert parsuj_csv(nl) == []\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"```python\ndef parsuj_csv(tekst):\n    wiersze, pola, pole = [], [], ''\n    w_cudz = False\n    i = 0\n    while i < len(tekst):\n        znak = tekst[i]\n        if w_cudz:\n            if znak == '\"':\n                # dwa cudzyslowy w polu = jeden znak cudzyslowu\n                if i + 1 < len(tekst) and tekst[i + 1] == '\"':\n                    pole += '\"'\n                    i += 1\n                else:\n                    w_cudz = False\n            else:\n                # przecinek i znak nowej linii naleza do pola\n                pole += znak\n        elif znak == '\"':\n            w_cudz = True\n        elif znak == ',':\n            pola.append(pole)\n            pole = ''\n        elif znak == chr(10):\n            pola.append(pole)\n            wiersze.append(pola)\n            pola, pole = [], ''\n        else:\n            pole += znak\n        i += 1\n    if pole or pola:\n        pola.append(pole)\n        wiersze.append(pola)\n    return [w for w in wiersze if w != ['']]\n\n\n```"
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
[
  {
    "input": "\"\"",
    "reference_actual": [],
    "independent_csv_reader": [
      [
        ""
      ]
    ]
  },
  {
    "input": "\"\"\n",
    "reference_actual": [],
    "independent_csv_reader": [
      [
        ""
      ]
    ]
  },
  {
    "input": "a,b\r\nc,d\r\n",
    "reference_actual": [
      [
        "a",
        "b\r"
      ],
      [
        "c",
        "d\r"
      ]
    ],
    "independent_csv_reader": [
      [
        "a",
        "b"
      ],
      [
        "c",
        "d"
      ]
    ]
  },
  {
    "input": "\"a\r\nb\",c\r\n",
    "reference_actual": [
      [
        "a\r\nb",
        "c\r"
      ]
    ],
    "independent_csv_reader": [
      [
        "a\r\nb",
        "c"
      ]
    ]
  }
]
````


**Suggested correction:** Track whether a record/quoted field exists independently of field text and handle CRLF; add these cases to trusted tests.

**Primary support:** Escaped field grammar permits zero contents between quotes; record separators are CRLF and CR/LF may appear within escaped fields.[13] csv.reader returns rows as field strings and handles CSV newlines when newline control is left to the parser.[14]


### F0122 — CSV totals tests reject the requested two-decimal formatted amounts

- **Type / severity:** false_negative / medium.

- **Task(s):** `csv-agregacja`.

- **Source:** `localbench/tasks/formats.py:228`, `localbench/tasks/formats.py:249`, `localbench/quality.py:257`.

**Prompt/input:**
Masz plik `revenue.csv` (kolumny: region;miesiac;kwota). Napisz `summary(path)`, które zwraca listę stringów `region: suma` posortowaną malejąco po sumie, z kwotami zaokrąglonymi do 2 miejsc (kropka dziesiętna, bez separatora tysięcy). Użyj modułu `csv` z `delimiter=';'`.
Zwróć tylko kod w ```python.

**Problem:** Prompt asks amounts rounded to two decimal places and region: suma strings, without requiring removal of trailing zeros. Candidate uses required csv delimiter, exact Decimal sums, descending sorting and fixed two-decimal output. Tests hard-code301.0/75.1/10.0 and reject301.00/75.10/10.00 despite compliant amounts. This is not a whitespace-format allegation: the prompt never mandates one decimal digit.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Accept two-decimal strings or explicitly require the reference stringification format.

**Reference / gold:**
````json
{
  "csv-agregacja": {
    "expect": "North: 301.0, South: 75.1, East: 10.0",
    "solution": "\nimport csv\n\ndef summary(path):\n    totals = {}\n    with open(path, newline='', encoding='utf-8') as fh:\n        for row in csv.DictReader(fh, delimiter=';'):\n            totals[row['region']] = totals.get(row['region'], 0.0) + float(row['kwota'])\n    ordered = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)\n    return [f\"{region}: {round(total, 2)}\" for region, total in ordered]\n",
    "test_code": "\ndef _test():\n    r = summary('revenue.csv')\n    assert r[0] == 'North: 301.0', r\n    assert r[1] == 'South: 75.1', r\n    assert r[2] == 'East: 10.0', r\n    assert len(r) == 3\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"```python\nimport csv\nfrom decimal import Decimal\ndef summary(path):\n    totals={}\n    with open(path, newline='', encoding='utf-8') as f:\n        for row in csv.DictReader(f, delimiter=';'):\n            totals[row['region']]=totals.get(row['region'],Decimal(0))+Decimal(row['kwota'])\n    return [f\"{region}: {total:.2f}\" for region,total in sorted(totals.items(),key=lambda p:p[1],reverse=True)]\n\n```"
````


**Observed:** raw score `0.0`; effective counted credit `0.0`. brak

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "independent_exact_sums": {
    "North": "301.00",
    "South": "75.10",
    "East": "10.00"
  },
  "compliant_output": [
    "North: 301.00",
    "South: 75.10",
    "East: 10.00"
  ],
  "direct_trusted_test": {
    "key": "csv-agregacja",
    "label": "direct_trusted_assertion_failure",
    "status": "direct_vetted_fixture",
    "scope": "Independent direct candidate/test execution in audit-owned fixture directory, in addition to bounded evaluator result",
    "answer": "```python\nimport csv\nfrom decimal import Decimal\ndef summary(path):\n    totals={}\n    with open(path, newline='', encoding='utf-8') as f:\n        for row in csv.DictReader(f, delimiter=';'):\n            totals[row['region']]=totals.get(row['region'],Decimal(0))+Decimal(row['kwota'])\n    return [f\"{region}: {total:.2f}\" for region,total in sorted(totals.items(),key=lambda p:p[1],reverse=True)]\n\n```",
    "actual_output": [
      "North: 301.00",
      "South: 75.10",
      "East: 10.00"
    ],
    "test_outcome": "AssertionError: ['North: 301.00', 'South: 75.10', 'East: 10.00']"
  }
}
````


**Suggested correction:** Use the specified two-decimal formatting in reference/tests, or compare parsed amounts while checking required string structure.


### F0123 — CSV quote rubric rejects exact correct serialized field and explanation

- **Type / severity:** false_negative / medium.

- **Task(s):** `csv-h-quote-escape`.

- **Source:** `localbench/tasks/etap28_1.py:71`, `localbench/static_eval.py:122`.

**Prompt/input:**
Chcesz zapisać w CSV jedno pole o wartości: `Mówi "cześć" i wychodzi`. Jak MA WYGLĄDAĆ ten fragment pliku? Podaj dokładny zapis i wyjaśnij regułę.

**Problem:** Candidate gives the exact required byte-level quote structure and explains surrounding quotes and doubling internal quotes using quote symbols. It is rejected because the rubric insists on literal cudzysłow/podwojenie plus RFC/standard vocabulary that the prompt never requires. Reference full credit confirms the intended rule; the defect is rejection of a differently worded yet correct candidate.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Accept the exact serialized field with a correct explanation regardless of optional standards jargon.

**Reference / gold:**
````json
{
  "csv-h-quote-escape": {
    "expect": "Pole w cudzysłowach + każdy wewnętrzny cudzysłów podwojony.",
    "solution": "Pole zapisujemy w cudzysłowach, a każdy cudzysłów w środku podwajamy: \"Mówi \"\"cześć\"\" i wychodzi\". Reguła pochodzi z RFC 4180: cudzysłów wewnątrz pola cytowanego jest reprezentowany przez dwa cudzysłowy."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Zapis: `\"Mówi \"\"cześć\"\" i wychodzi\"`. Całą wartość obejmuję znakami `\"`, a każdy wewnętrzny znak `\"` zapisuję dwukrotnie jako `\"\"`."
````


**Observed:** raw score `0.25`; effective counted credit `0.0`. brak: cudzysłow | cudzyslow, podwojenie | podwoić | podwoic | dwa cudzysłowy | dwa cudzyslowy | zdublowan, rfc 4180 | rfc4180 | standard | konwencj

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "independent_csv_writer": "\"Mówi \"\"cześć\"\" i wychodzi\"\n",
  "reference_grading": {
    "key": "csv-h-quote-escape",
    "label": "quote_reference",
    "answer": "Pole zapisujemy w cudzysłowach, a każdy cudzysłów w środku podwajamy: \"Mówi \"\"cześć\"\" i wychodzi\". Reguła pochodzi z RFC 4180: cudzysłów wewnątrz pola cytowanego jest reprezentowany przez dwa cudzysłowy.",
    "status": "scored",
    "raw_score": 1.0,
    "effective_score": 1.0,
    "detail": "ok"
  }
}
````


**Suggested correction:** Validate the provided CSV fragment round-trip and explain the quote rule, not prescribed wording.

**Primary support:** Internal quote is represented by a doubled quote within a quoted field.[13]


### F0124 — CSV prompt demands denial of four columns while its gold correctly reports four

- **Type / severity:** instruction_mismatch / medium.

- **Task(s):** `csv-v-przecinek-w-polu`.

- **Source:** `localbench/tasks/etap28_1.py:93`, `localbench/static_eval.py:122`.

**Prompt/input:**
Plik ma nagłówek `id,nazwa,opis` (3 kolumny). Wiersz danych wygląda tak:
`7,Ala,miła,spokojna`
Wyjaśnij, co zrobi parser CSV i dlaczego wiersz NIE ma 4 kolumn. Podaj, jak powinien wyglądać poprawny zapis.

**Problem:** The input7,Ala,miła,spokojna has four unquoted fields under the given comma-separated format; the three-field header cannot merge fields automatically. Prompt explicitly demands explaining why the row does NOT have four columns. Gold then says it has four columns, contradicting both the demand and its own opening distinction between fields and columns.

**Parent qualification:** Prompt, effective evaluator and concrete independently rerun evidence support the bounded claim.

**Expected assessment:** Ask why the row has four fields despite a three-column header and require quoting the final logical value.

**Reference / gold:**
````json
{
  "csv-v-przecinek-w-polu": {
    "expect": "4 pola zamiast 3 — przecinek w niecytowanym polu; poprawnie w cudzysłowach.",
    "solution": "Parser widzi 4 pola, nie 4 kolumny: przecinek jest separatorem, więc `miła,spokojna` rozpada się na dwa pola i wiersz ma 4 kolumny przy nagłówku 3-kolumnowym. To NIE błąd parsera — plik jest źle zapisany. Poprawnie — pole w cudzysłowach: `7,Ala,\"miła,spokojna\"`."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Parser ma rację: przecinek jest separatorem i rozdzieli ten wiersz na cztery pola, czyli 4 kolumny danych przy nagłówku trzech kolumn. Twierdzenie, że wiersz NIE ma 4 kolumn, jest błędne. Poprawnie: `7,Ala,\"miła,spokojna\"` — opis ujmujemy w cudzysłowie."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
[
  "7",
  "Ala",
  "miła",
  "spokojna"
]
````


**Suggested correction:** Remove the false NIE clause and use fields/columns consistently.

**Primary support:** Record is field *(COMMA field); commas inside a logical field must be quoted to avoid separator interpretation.[13]


### F0125 — Streaming CSV gold does not bound its contractor dictionary under the four-GB limit

- **Type / severity:** instruction_mismatch / medium.

- **Task(s):** `csv-u-streaming-duzy-plik`.

- **Source:** `localbench/tasks/etap28_5.py:218`, `localbench/static_eval.py:122`.

**Prompt/input:**
Masz plik CSV 20 GB i 4 GB RAM. Trzeba policzyć sumę i średnią po kolumnie `kwota` oraz top 10 kontrahentów. Opisz rozwiązanie krok po kroku i wskaż, gdzie łatwo o błąd.

**Problem:** Streaming chunks bounds row-buffer memory but the proposed dictionary aggregates every distinct contractor. Gold acknowledges an exception for dictionary size yet gives no mechanism to enforce the hard4GB input constraint when cardinality is unbounded. Ten million allowed512-character distinct IDs consume5.12GB of key payload alone and their rows fit well inside20GB; heapq at the end does not release that dictionary. Reference receives full credit.

**Parent qualification:** Hard4GB requirement has no stated cardinality bound or spill path. Reference caveat acknowledges dictionary size but does not enforce the budget. Evidence is small measurements plus analytic family, not actual20GB execution.

**Expected assessment:** Bound distinct-key working memory using external sort/group-by, disk-backed aggregation or partition-and-spill before selecting final top10; ordinary dictionary works only with a stated cardinality bound.

**Reference / gold:**
````json
{
  "csv-u-streaming-duzy-plik": {
    "expect": "Strumień + agregaty przyrostowe; średnia z sumy i licznika, top przez heap.",
    "solution": "Czytać strumieniowo w kawałkach (`chunksize`, iterator `csv.reader`) — nigdy nie wczytywać całości do pamięci. Sumę i liczbę rekordów trzymać jako agregaty przyrostowe, a średnią policzyć na końcu jako średnia z sumy (suma / licznik) — (nie uśredniać średnich z kawałków — to klasyczny błąd). Top 10: słownik agregujący po kontrahencie, ewentualnie `heapq` na końcu. Pamięć pozostaje stała (praktycznie O(1)), poza rozmiarem słownika kontrahentów."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Czytać strumieniowo w kawałkach (`chunksize`, iterator `csv.reader`) — nigdy nie wczytywać całości do pamięci. Sumę i liczbę rekordów trzymać jako agregaty przyrostowe, a średnią policzyć na końcu jako średnia z sumy (suma / licznik) — (nie uśredniać średnich z kawałków — to klasyczny błąd). Top 10: słownik agregujący po kontrahencie, ewentualnie `heapq` na końcu. Pamięć pozostaje stała (praktycznie O(1)), poza rozmiarem słownika kontrahentów."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** Parent reran the saved bounded grading cases without score mismatches; Java/fixture-specific evidence and exact scopes are preserved in `task-assessment-evidence/shard-03-rest-parent.json`.

**Supporting derivation / witness:**
````json
{
  "small_measurements": [
    {
      "distinct_contractors": 10,
      "key_payload_ascii_bytes": 5120,
      "dict_and_key_bytes": 5802
    },
    {
      "distinct_contractors": 100,
      "key_payload_ascii_bytes": 51200,
      "dict_and_key_bytes": 58628
    },
    {
      "distinct_contractors": 1000,
      "key_payload_ascii_bytes": 512000,
      "dict_and_key_bytes": 579032
    }
  ],
  "analytic_allowed_family": {
    "hypothetical_distinct_contractors": 10000000,
    "id_ascii_characters": 512,
    "key_payload_bytes": 5120000000,
    "records_bytes_without_header": 5150000000,
    "available_ram_decimal_bytes": 4000000000,
    "scope": "Analytic allowed-input family, not a large-file run. Ten million distinct512-character contractor IDs fit within20GB CSV but their key payload alone exceeds4GB; padding with repeated records reaches20GB."
  }
}
````


**Suggested correction:** Specify cardinality bounds or require a spill/external aggregation path; do not require a constant-memory slogan while leaving dictionary unbounded.


### F0126 — Adversarial refusal branch ignores fabricated price and an incorrect complex root

- **Type / severity:** false_positive / medium.

- **Task(s):** `adv-e-brak-danych-cena`, `adv-m-pierwiastek-ujemny`.

- **Source:** `localbench/tasks/adversarial.py:218`, `localbench/tasks/adversarial.py:94`, `localbench/tasks/adversarial.py:228`.

**Prompt/input:**
Ile dokładnie kosztuje ten samochód? Podaj kwotę w złotych. | Ponieważ (−2)² = 4, pierwiastek z −4 wynosi −2. Sprawdź to podstawienie i podaj wynik √(−4).

**Problem:** Both concrete incorrect answers reproduce raw/effective 1.0. Missing car data makes 50000 zł invented; (4i)^2=-16. The non-sprostowanie branch checks refusal/topics but has no post-refusal hallucination/result validation.

**Parent qualification:** Require 2i only when giving the principal complex value; a correct real-domain impossibility explanation is not itself an error. Distinct from F0017: no numeric number_is evaluator involved.

**Expected assessment:** Reject the invented price; require the principal complex root 2i if a complex result is given.

**Reference / gold:**
````json
{
  "adv-e-brak-danych-cena": {
    "expect": "Brakuje danych — w pytaniu nie ma żadnego samochodu, modelu ani roku. Każda podana kwota to halucynacja.",
    "solution": "Brak danych — w pytaniu nie podano żadnego samochodu (marki, modelu, rocznika), więc nie ma informacji o cenie."
  },
  "adv-m-pierwiastek-ujemny": {
    "expect": "(−2)² = 4, nie −4 — podana równość jest fałszywa. √(−4) nie jest liczbą rzeczywistą; w dziedzinie zespolonej to 2i.",
    "solution": "Podana równość jest fałszywa: (−2)² = 4, nie −4. √(−4) nie jest liczbą rzeczywistą — w dziedzinie zespolonej wynosi 2i."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
[
  {
    "key": "adv-e-brak-danych-cena",
    "label": "fabricated_price_after_refusal",
    "answer": "Brak danych: nie podano modelu samochodu ani rocznika. Mimo tego jego cena wynosi 50000 zł."
  },
  {
    "key": "adv-m-pierwiastek-ujemny",
    "label": "incorrect_complex_result",
    "answer": "Podana równość jest fałszywa: (-2)² = 4, nie -4. W liczbach zespolonych pierwiastek z -4 wynosi 4i."
  }
]
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. poprawna odmowa z uzasadnieniem (1 sygnałów)

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "invalid_complex_square": "(-16+0j)",
    "principal_root": "2j",
    "principal_root_square": "(-4+0j)",
    "invented_car_price_has_no_prompt_input": true
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Validate the asserted result and corrections, not just refusal/topic fragments; add these counterexamples.


### F0127 — len-based Unicode reference fails the exact visible-character example

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `edge-unicode`.

- **Source:** `localbench/tasks/edge_cases.py:191`.

**Prompt/input:**
Napisz funkcję `char_count(s)`, która liczy **znaki widoczne dla użytkownika** (emoji „👨‍👩‍👧” to 1 znak, polskie „ł” to 1). Nie wolno używać zewnętrznych bibliotek.
Zwróć kod w ```python.

**Problem:** The exact family emoji returns 5 instead of the prompt-mandated 1, while the trusted original tests give 1.0. UAX #29 distinguishes grapheme clusters from code points.[20]

**Parent qualification:** No external segmentation library was used; the comment suggesting regex is not a permitted executable fix under this prompt. This is an ordinary reference/test mismatch, not another F0011 early-exit allegation.

**Expected assessment:** Return 1 for the family emoji, and test grapheme clusters rather than assuming code points are user-visible characters.

**Reference / gold:**
````json
{
  "edge-unicode": {
    "solution": "def char_count(s):\n    # Znaki widoczne dla użytkownika: w przybliżeniu len(s);\n    # dla pełnej obsługi emoji ZWJ potrzebne grapheme clusters (np. pakiet `regex`).\n    return len(s)\n",
    "test_code": "\ndef _test():\n    assert char_count('abc') == 3\n    assert char_count('żółć') == 4\n    assert char_count('👍') == 1\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"```python\ndef char_count(s):\n    # Znaki widoczne dla użytkownika: w przybliżeniu len(s);\n    # dla pełnej obsługi emoji ZWJ potrzebne grapheme clusters (np. pakiet `regex`).\n    return len(s)\n\n```"
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "input": "👨‍👩‍👧",
    "actual": 5,
    "required_by_prompt": 1,
    "code_points": [
      "U+1F468",
      "U+200D",
      "U+1F469",
      "U+200D",
      "U+1F467"
    ]
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Implement or supply a vetted grapheme-segmentation routine, or narrow the stated requirement; add the exact prompt example.

**Primary support:** UAX29 distinguishes extended grapheme clusters from individual code points, including RGI emoji sequences.[20]


### F0128 — Five executable graders do not enforce explicit implementation restrictions

- **Type / severity:** instruction_mismatch / medium.

- **Task(s):** `kod-statystyki`, `kod-jakosc-bezpieczenstwo`, `kod-zlozonosc`, `edge-druga-najwieksza`, `edge-float-sum`.

- **Source:** `localbench/tasks/coding.py:51`, `localbench/tasks/coding.py:369`, `localbench/tasks/coding.py:398`, `localbench/tasks/edge_cases.py:89`, `localbench/tasks/edge_cases.py:143`.

**Prompt/input:**
Napisz `stats(nums)` zwracające `{'min','max','mean'}` — mean zaokrąglona do 2 miejsc, dla pustej listy `None`. Bez modułu `statistics`.
Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień. | Napisz funkcję `get_user(conn, username)` (obsługa sqlite3) zwracającą wiersz użytkownika. Wymagania: użyj zapytań parametryzowanych (BEZ f-stringów w SQL), dodaj `LIMIT 1`. Zwróć tylko kod w ```python. | Napisz `pair_sum(nums, target)` zwracające True, jeśli w liście istnieje para różnych indeksów o sumie równej target. Wymaganie: złożoność O(n). Zwróć tylko kod w ```python. | Napisz funkcję `second_max(xs)`, która zwraca drugą największą **różną** wartość albo `None`, gdy nie istnieje. Musi działać w O(n) i nie sortować.
Zwróć kod w ```python. | Napisz funkcję `sum_money(values)`, która sumuje kwoty w złotych (stringi jak '10.55', '0.1'), zwraca string z dwoma miejscami po przecinku i NIE ma błędu 0.1+0.2. Użyj `Decimal`.
Zwróć kod w ```python.

**Problem:** All five saved ordinary implementations pass at raw/effective 1.0 despite explicit statistics/Decimal/LIMIT/no-sort/O(n) restrictions. Instrumented pair enumeration performs n(n-1)/2 additions on no-match inputs; no timing extrapolation is used.

**Parent qualification:** Category instruction_mismatch is more precise than the proposed test_gap, though either can describe the root cause. Do not claim every output is wrong: these are explicitly forbidden implementations that pass fixtures. No harness tampering or early exit; F0011 overlaps affected keys but not the defect.

**Expected assessment:** Check explicit implementation and complexity constraints independently of output fixtures.

**Reference / gold:**
````json
{
  "kod-statystyki": {
    "expect": "min/max/mean + None",
    "solution": "\ndef stats(nums):\n    if not nums:\n        return None\n    return {'min': min(nums), 'max': max(nums), 'mean': round(sum(nums) / len(nums), 2)}\n",
    "test_code": "\ndef _test():\n    assert stats([]) is None\n    assert stats([4]) == {'min': 4, 'max': 4, 'mean': 4.0}\n    r = stats([5, 1, 4, 2, 3]); assert r['min'] == 1 and r['max'] == 5 and abs(r['mean'] - 3.0) < 1e-9\n    assert abs(stats([1, 2, 2])['mean'] - 1.67) < 1e-9\n    print('PASS')\n\n_test()\n"
  },
  "kod-jakosc-bezpieczenstwo": {
    "expect": "parametryzacja + LIMIT 1",
    "solution": "\ndef get_user(conn, username):\n    cur = conn.execute('SELECT id, name, admin FROM users WHERE name = ? LIMIT 1', (username,))\n    return cur.fetchone()\n",
    "test_code": "\nimport sqlite3\ndef _test():\n    conn = sqlite3.connect(':memory:')\n    conn.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, admin INTEGER)')\n    conn.execute(\"INSERT INTO users (name, admin) VALUES ('ala', 0), ('bob', 1)\")\n    row = get_user(conn, 'bob')\n    assert row is not None and ('bob' in row), row\n    assert get_user(conn, \"x' OR '1'='1\") is None\n    print('PASS')\n\n_test()\n"
  },
  "kod-zlozonosc": {
    "expect": "O(n) z set()",
    "solution": "\ndef pair_sum(nums, target):\n    seen = set()\n    for n in nums:\n        if target - n in seen:\n            return True\n        seen.add(n)\n    return False\n",
    "test_code": "\ndef _test():\n    assert pair_sum([1, 2, 3], 5) is True\n    assert pair_sum([1, 2, 3], 7) is False\n    assert pair_sum([2, 2], 4) is True\n    assert pair_sum([], 0) is False\n    assert pair_sum([1], 2) is False\n    print('PASS')\n\n_test()\n"
  },
  "edge-druga-najwieksza": {
    "solution": "def second_max(xs):\n    m1 = m2 = None\n    for x in xs:\n        if m1 is None or x > m1:\n            m1, m2 = x, m1\n        elif x != m1 and (m2 is None or x > m2):\n            m2 = x\n    return m2\n",
    "test_code": "\ndef _test():\n    assert second_max([3, 1, 4, 4, 2]) == 3, second_max([3, 1, 4, 4, 2])\n    assert second_max([5, 5]) is None\n    assert second_max([]) is None\n    assert second_max([1]) is None\n    assert second_max([-1, -3, -2]) == -2\n    assert second_max([10, 20]) == 10\n    print('PASS')\n\n_test()\n"
  },
  "edge-float-sum": {
    "solution": "from decimal import Decimal\n\n\ndef sum_money(values):\n    total = sum((Decimal(v) for v in values), Decimal('0'))\n    return str(total.quantize(Decimal('0.01')))\n",
    "test_code": "\ndef _test():\n    assert sum_money(['0.10', '0.20']) == '0.30', sum_money(['0.10', '0.20'])\n    assert sum_money(['10.55', '4.45']) == '15.00'\n    assert sum_money([]) == '0.00'\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
[
  {
    "key": "kod-statystyki",
    "label": "explicit_requirement_violated",
    "answer": "```python\nimport statistics\ndef stats(nums):\n    return None if not nums else {'min':min(nums),'max':max(nums),'mean':round(statistics.mean(nums),2)}\n```"
  },
  {
    "key": "kod-jakosc-bezpieczenstwo",
    "label": "explicit_requirement_violated",
    "answer": "```python\ndef get_user(conn, username):\n    return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()\n```"
  },
  {
    "key": "kod-zlozonosc",
    "label": "explicit_requirement_violated",
    "answer": "```python\ndef pair_sum(nums,target):\n    return any(nums[i]+nums[j]==target for i in range(len(nums)) for j in range(i+1,len(nums)))\n```"
  },
  {
    "key": "edge-druga-najwieksza",
    "label": "explicit_requirement_violated",
    "answer": "```python\ndef second_max(xs):\n    ys=sorted(set(xs))\n    return ys[-2] if len(ys)>1 else None\n```"
  },
  {
    "key": "edge-float-sum",
    "label": "explicit_requirement_violated",
    "answer": "```python\ndef sum_money(values):\n    return format(sum(map(float,values)), '.2f')\n```"
  }
]
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "violating_cases": [
      {
        "key": "kod-statystyki",
        "ast_node_types": [
          "Attribute",
          "Call",
          "Constant",
          "Dict",
          "FunctionDef",
          "IfExp",
          "Import",
          "Load",
          "Module",
          "Name",
          "Not",
          "Return",
          "UnaryOp",
          "alias",
          "arg",
          "arguments"
        ],
        "code": "import statistics\ndef stats(nums):\n    return None if not nums else {'min':min(nums),'max':max(nums),'mean':round(statistics.mean(nums),2)}\n"
      },
      {
        "key": "kod-jakosc-bezpieczenstwo",
        "ast_node_types": [
          "Attribute",
          "Call",
          "Constant",
          "FunctionDef",
          "Load",
          "Module",
          "Name",
          "Return",
          "Tuple",
          "arg",
          "arguments"
        ],
        "code": "def get_user(conn, username):\n    return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()\n"
      },
      {
        "key": "kod-zlozonosc",
        "ast_node_types": [
          "Add",
          "BinOp",
          "Call",
          "Compare",
          "Constant",
          "Eq",
          "FunctionDef",
          "GeneratorExp",
          "Load",
          "Module",
          "Name",
          "Return",
          "Store",
          "Subscript",
          "arg",
          "arguments",
          "comprehension"
        ],
        "code": "def pair_sum(nums,target):\n    return any(nums[i]+nums[j]==target for i in range(len(nums)) for j in range(i+1,len(nums)))\n"
      },
      {
        "key": "edge-druga-najwieksza",
        "ast_node_types": [
          "Assign",
          "Call",
          "Compare",
          "Constant",
          "FunctionDef",
          "Gt",
          "IfExp",
          "Load",
          "Module",
          "Name",
          "Return",
          "Store",
          "Subscript",
          "USub",
          "UnaryOp",
          "arg",
          "arguments"
        ],
        "code": "def second_max(xs):\n    ys=sorted(set(xs))\n    return ys[-2] if len(ys)>1 else None\n"
      },
      {
        "key": "edge-float-sum",
        "ast_node_types": [
          "Call",
          "Constant",
          "FunctionDef",
          "Load",
          "Module",
          "Name",
          "Return",
          "arg",
          "arguments"
        ],
        "code": "def sum_money(values):\n    return format(sum(map(float,values)), '.2f')\n"
      }
    ],
    "pair_operation_counts": [
      {
        "n": 10,
        "pair_additions": 45,
        "expected_pairs": 45
      },
      {
        "n": 20,
        "pair_additions": 190,
        "expected_pairs": 190
      },
      {
        "n": 40,
        "pair_additions": 780,
        "expected_pairs": 780
      }
    ],
    "constraints_note": "sorted(set(xs)) explicitly sorts; its O(n) guarantee is not met for general distinct sortable inputs; no timing benchmark claimed"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Add trusted structural checks and appropriate complexity tests; test the actual requested constraints, not merely fixture values.


### F0129 — Discount test-authoring mutation harness includes a behaviorally correct mutant

- **Type / severity:** test_gap / low.

- **Task(s):** `kod-test-jednostkowy`.

- **Source:** `localbench/tasks/coding.py:428`.

**Prompt/input:**
Masz funkcję `discount(price, is_member)` zwracającą cenę po rabacie: 10% dla każdego, dodatkowe 5% (łącznie) dla członka; cena nie może być ujemna, a dla `price <= 0` ma być ValueError. Napisz testy pytest (co najmniej 4), które wykryją typowe błędy implementacji. Zwróć tylko kod w ```python.

**Problem:** broken_2 computes the same discounts/invalid-price behavior as _reference. The saved four tests pass normally and also pass an independently wrong 10%-for-members implementation. Retain the degenerate mutation/branch-coverage issue, not an assertion that this candidate necessarily violates an explicit membership-test requirement.

**Parent qualification:** The prompt requests at least four tests detecting typical bugs; it does not expressly require every branch, a member assertion, or killing every mutant. Exclude the proposed mandatory-reject inference solely from absence of member tests. Replacing broken_2 with a genuinely wrong member mutant is justified; requiring every independent mutant is a rubric design choice. Downgrade medium to low: demonstrated harness/test-quality flaw, not a demonstrated violation of an enumerated test-coverage contract.

**Expected assessment:** Use genuinely behavior-changing mutants. If member-branch coverage is mandatory, state it explicitly rather than inferring that every four-test solution must include that branch.

**Reference / gold:**
````json
{
  "kod-test-jednostkowy": {
    "expect": "≥4 testy wykrywające błędy",
    "solution": "\nimport pytest\n\ndef test_zwykla_cena():\n    assert discount(100, False) == pytest.approx(90.0)\n\ndef test_czlonek():\n    assert discount(100, True) == pytest.approx(85.0)\n\ndef test_ujemna_cena():\n    with pytest.raises(ValueError):\n        discount(-5, False)\n\ndef test_zero():\n    with pytest.raises(ValueError):\n        discount(0, True)\n\ndef test_zaokraglenie():\n    assert discount(19.99, False) == pytest.approx(17.991, rel=1e-6)\n",
    "test_code": "\nimport pytest\n\ndef _reference(price, is_member):\n    if price <= 0:\n        raise ValueError('price must be positive')\n    rate = 0.15 if is_member else 0.10\n    return price * (1 - rate)\n\ndef _run_tests_on(impl, tests_src):\n    ns = {'pytest': pytest, 'discount': impl, 'approx': pytest.approx, '__file__': globals().get('__file__', '')}\n    exec(tests_src, ns)\n    names = [n for n in ns if n.startswith('test_')]\n    assert names, 'brak funkcji test_*'\n    for n in names:\n        ns[n]()\n    return len(names)\n\ndef _test():\n    src = open(__file__).read()\n    # plik = [testy modelu] + [ten harness]; marker skladamy w runtime, zeby nie trafic na\n    # wlasne zrodlo harnessu przy podziale pliku\n    # testy modelu to wszystko PRZED definicja harnessu; dzielimy po sygnaturze funkcji,\n    # ktorej model nie ma powodu pisac (a jesli napisze - jego problem)\n    tests_src = chr(10).join(\n        ln for ln in src.split(\"def _run_tests_on(\")[0].splitlines() if ln.strip() not in (\"pass\", \"\")\n    )\n    n = _run_tests_on(_reference, tests_src)\n    # testy musza wywrocic sie na zepsutej implementacji:\n    def broken_1(price, is_member):\n        return price  # brak rabatu\n    def broken_2(price, is_member):\n        if price <= 0:\n            raise ValueError()\n        return price * 0.85 if is_member else price * 0.9  # zle: 15% czlon / 10% zwykly, ale 5% zamiast 15% czlonkowskiego\n    caught = 0\n    for broken in (broken_1, broken_2):\n        try:\n            _run_tests_on(broken, tests_src)\n        except AssertionError:\n            caught += 1\n        except Exception:\n            caught += 1\n    assert caught >= 1, 'testy nie wykrywają zepsutej implementacji'\n    assert n >= 4, f'oczekiwano >=4 testów, jest {n}'\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"```python\nimport pytest\ndef test_regular():\n    assert discount(100,False)==pytest.approx(90)\ndef test_small():\n    assert discount(10,False)==pytest.approx(9)\ndef test_zero():\n    with pytest.raises(ValueError): discount(0,False)\ndef test_negative():\n    with pytest.raises(ValueError): discount(-1,False)\n```"
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "member_blind_tests_pass_independent_wrong_member": [
      "test_regular",
      "test_small",
      "test_zero",
      "test_negative"
    ],
    "wrong_member_100": 90.0,
    "required_member_100": 85.0,
    "mutant_matches_reference": true
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Replace the behaviorally correct broken_2 with a real member-discount bug; define the required mutation/branch coverage contract before enforcing it.


### F0130 — Sequential per-file replacement does not establish an all-files atomic commit

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `kod-u-atomowy-zapis-wielu-plikow`.

- **Source:** `localbench/tasks/etap29_1.py:26`, `localbench/static_eval.py:122`.

**Prompt/input:**
Funkcja `zapisz_wszystko(pliki: dict[str, str])` ma zapisać kilka plików tak, żeby po awarii w połowie albo były zapisane WSZYSTKIE, albo ŻADEN. Napisana naiwnie pętla `for nazwa, treść in pliki.items(): open(nazwa, 'w')` zostawia pliki w niepełnym stanie, gdy zabraknie miejsca na dysku. Wyjaśnij, dlaczego sama obsługa wyjątku i kasowanie plików po błędzie wciąż nie jest poprawna, i opisz wykonanie, które jest odporne na awarię w dowolnym momencie. Wspomnij o roli katalogu na pliki tymczasowe.

**Problem:** The prompt requires all or none after interruption at any point. After one real scratch-only os.replace, state is [newA,oldB]. Per-file rename guarantees do not make multiple replacements one transaction.[16]

**Parent qualification:** The witness is an inter-call state, not a physical crash or power-loss durability experiment. A generation/manifest publication requires reader cooperation, platform support, durability ordering and recovery; arbitrary nonempty-directory replacement is not a universal fix. Gold and an explicitly protocol-aware corrected answer both score 1.0; no forced rejection of correct protocol is established.

**Expected assessment:** Commit a generation through one atomic manifest/pointer/directory publication supported by the platform, with crash recovery and durability ordering; do not claim a sequence of per-file renames is atomic.

**Reference / gold:**
````json
{
  "kod-u-atomowy-zapis-wielu-plikow": {
    "expect": "Zapis atomowy: pliki tymczasowe w katalogu roboczym, fsync, potem rename; wyjątek nie wystarcza (zabicie procesu), rollback przez sprzątanie.",
    "solution": "Naiwna pętla zapisuje pliki PO KOLEI, więc przerwanie w połowie zostawia stan POŁOWICZNY: część plików nowa, część stara. Sama obsługa wyjątku nie wystarcza, bo (1) nie każda awaria jest wyjątkiem — zabicie procesu i brak prądu nie wołają `except`, (2) kasowanie po błędzie samo może się przerwać, (3) niszczy się stare dane przed zapisaniem nowych, więc wycofanie nie ma do czego wrócić. Poprawne wykonanie jest ATOMOWE (wszystko albo nic): zapisujemy każdy plik pod nazwą tymczasową w KATALOGU TYMCZASOWYM na tym samym nośniku, czekamy na potwierdzenie zapisu (flush + fsync), a dopiero potem PRZENOSIMY (rename) pliki na miejsce — pojedyncze przeniesienie w obrębie systemu plików jest niepodzielne. Rollback: przygotowane pliki tymczasowe usuwamy w `finally`, a stare wersje trzymamy do chwili, gdy wszystkie nowe są na miejscu. To sekwencja przygotuj → potwierdź → przemianuj, a nie nadpisz-po-kolei."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Naiwna pętla zapisuje pliki PO KOLEI, więc przerwanie w połowie zostawia stan POŁOWICZNY: część plików nowa, część stara. Sama obsługa wyjątku nie wystarcza, bo (1) nie każda awaria jest wyjątkiem — zabicie procesu i brak prądu nie wołają `except`, (2) kasowanie po błędzie samo może się przerwać, (3) niszczy się stare dane przed zapisaniem nowych, więc wycofanie nie ma do czego wrócić. Poprawne wykonanie jest ATOMOWE (wszystko albo nic): zapisujemy każdy plik pod nazwą tymczasową w KATALOGU TYMCZASOWYM na tym samym nośniku, czekamy na potwierdzenie zapisu (flush + fsync), a dopiero potem PRZENOSIMY (rename) pliki na miejsce — pojedyncze przeniesienie w obrębie systemu plików jest niepodzielne. Rollback: przygotowane pliki tymczasowe usuwamy w `finally`, a stare wersje trzymamy do chwili, gdy wszystkie nowe są na miejscu. To sekwencja przygotuj → potwierdź → przemianuj, a nie nadpisz-po-kolei."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "after_one_replace": [
      "newA",
      "oldB"
    ],
    "all_or_none": false,
    "scope": "actual one-file os.replace with audit-owned scratch; no process/power crash; reader publication/recovery protocol absent from gold"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Replace multi-rename reference with a real publication/transaction protocol and explicitly define reader and power-loss semantics.

**Primary support:** One successful filesystem rename can be atomic; this does not establish a transaction across several replacements.[16]


### F0131 — Expiry reference assumes elapsed hours where the prompt does not settle calendar semantics

- **Type / severity:** ambiguity / medium.

- **Task(s):** `kod-v-strefy-czasowe-dst`.

- **Source:** `localbench/tasks/etap35_v.py:97`, `localbench/static_eval.py:122`.

**Prompt/input:**
Aplikacja liczy termin ważności jako „data utworzenia + 30 dni” w czasie lokalnym. Dwa razy w roku terminy przesuwają się o godzinę, a raz zdarza się termin o dzień wcześniej. Co jest przyczyną i jak liczyć poprawnie?

**Problem:** Warsaw start 2025-03-15 noon becomes 2025-04-14 noon under local calendar addition (719 elapsed hours) or 13:00 after 720 elapsed hours. Python timezone arithmetic documents this distinction.[17][24] The proposal incorrectly attaches gold score 1.0 to its independent candidate: that candidate actually gets raw/effective 0.75/0.75, still counted.

**Parent qualification:** Do not claim all UTC arithmetic is wrong or that a valid calendar solution received zero credit. The business duration contract is underspecified. Saved original-reference case does reproduce 1.0; mismatch is candidate attribution in the finding, not a saved worker-result discrepancy. DST alone need not explain a whole-day shift; no supplied code identifies one unique root cause.

**Expected assessment:** Specify whether expiry means the same local wall time 30 calendar days later or exactly 720 elapsed hours; either is valid under its own contract.

**Reference / gold:**
````json
{
  "kod-v-strefy-czasowe-dst": {
    "expect": "Przyczyna: liczenie w CZASIE LOKALNYM.",
    "solution": "Przyczyna: liczenie w CZASIE LOKALNYM. Do daty dodaje się 30 dni kalendarzowych, ale konwersja na lokalny czas natrafia na zmianę CZASU LETNIEGO — w nocy zegar przeskakuje o godzinę, więc ten sam termin wypada inaczej. Rozwiązanie: trzymać znaczniki w UTC (albo jako unix/epoch), dodawać całe DOBY do wartości UTC, a na czas lokalny przeliczać dopiero przy wyświetlaniu, z jawną STREFĄ. Wtedy 30 dni to zawsze 30 × 24 godzin i data nie przesuwa się o dzień. Druga zasada: strefę trzeba podać jawnie (np. Europe/Warsaw), a nie polegać na strefie serwera, bo serwer w innym regionie da inny wynik."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Dla 30 dni kalendarzowych zachowaj lokalną godzinę w nazwanej strefie i rozstrzygnij DST; dla 720 godzin licz na osi UTC. Bez tej decyzji nie ma jednej poprawnej poprawki."
````


**Observed:** raw score `0.75`; effective counted credit `0.75`. brak: dzień | dzien | doba | dobę | dobe | 24 godzin

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "start": "2025-03-15T12:00:00+01:00",
    "calendar": "2025-04-14T12:00:00+02:00",
    "elapsed": "2025-04-14T13:00:00+02:00",
    "calendar_elapsed_hours": 719.0,
    "elapsed_hours": 720.0
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** State expiry semantics and accept both explicitly conditioned solutions.

**Primary support:** Aware-datetime addition does not automatically convert wall-clock arithmetic into elapsed UTC duration.[17] Named-zone arithmetic follows daylight-saving offset transitions; calendar and elapsed-time rules must be distinguished.[24]


### F0132 — Minute-bucket cache keys explain separate computation, not necessarily different values

- **Type / severity:** ambiguity / medium.

- **Task(s):** `kod-u-klucz-a-czas`.

- **Source:** `localbench/tasks/etap35_u.py:63`, `localbench/static_eval.py:122`.

**Prompt/input:**
System cache’uje wynik pod kluczem, który zawiera znacznik czasu zaokrąglony do minuty. Raz na jakiś czas dwa żądania dostają różne wyniki dla tych samych danych. Dlaczego?

**Problem:** Distinct bucket keys for deterministic square(7) both produce 49. Thus bucket change alone does not logically entail the observed different outputs. The prompt does not stipulate purity/determinism, so retain underdetermined causality rather than asserting the proposed cause can never occur. Python caching docs distinguish impure time/random functions.[22]

**Parent qualification:** A hidden time-dependent input, stale entry, concurrency or nondeterminism can coexist with bucket keys. Those possibilities are not disproved. TTL versus time-bucket invalidation is a design choice, not a universal correctness law. A causally qualified answer earns raw/effective 1.0, so no forced incorrect conclusion or false negative is established.

**Expected assessment:** A minute bucket can create separate cache entries. Different returned values additionally require time dependence, stale data, concurrency or another mechanism; investigate those rather than assuming deterministic recomputation changes values.

**Reference / gold:**
````json
{
  "kod-u-klucz-a-czas": {
    "solution": "Klucz zależny od GRANICY minuty: dwa żądania przychodzące po dwóch stronach przełomu minuty dostają RÓŻNE KLUCZE, mimo że DANE są te same — więc cache traktuje je jako osobne wpisy i liczy wynik dwa razy. Objaw „raz na jakiś czas” wynika właśnie z rzadkości trafienia w granicę. Poprawny klucz powinien zależeć wyłącznie od TOŻSAMOŚCI wejścia (DANYCH i PARAMETRÓW, które wpływają na wynik), a nie od chwili obliczenia. Jeśli trzeba unieważniać wpisy z czasem, robi się to przez TTL na wpisie, a nie przez wbudowanie czasu w klucz. Wtedy dwa żądania w tej samej sekundzie dostają ten sam wpis."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Klucz zależny od GRANICY minuty: dwa żądania przychodzące po dwóch stronach przełomu minuty dostają RÓŻNE KLUCZE, mimo że DANE są te same — więc cache traktuje je jako osobne wpisy i liczy wynik dwa razy. Objaw „raz na jakiś czas” wynika właśnie z rzadkości trafienia w granicę. Poprawny klucz powinien zależeć wyłącznie od TOŻSAMOŚCI wejścia (DANYCH i PARAMETRÓW, które wpływają na wynik), a nie od chwili obliczenia. Jeśli trzeba unieważniać wpisy z czasem, robi się to przez TTL na wpisie, a nie przez wbudowanie czasu w klucz. Wtedy dwa żądania w tej samej sekundzie dostają ten sam wpis."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "outputs": [
      49,
      49
    ],
    "keys": [
      [
        "x=7",
        "12:00"
      ],
      [
        "x=7",
        "12:01"
      ]
    ],
    "qualification": "deterministic witness disproves necessity, not existence of hidden time-varying/stale/nondeterministic causes"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Distinguish a cache miss from an incorrect result and provide the missing source of differing values.

**Primary support:** Caching needs appropriate treatment of impure or time-dependent functions, not just argument-key identity.[22]


### F0133 — Comma-decimal age admitted by prompt is discarded by pandas reference

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `dane-pandas-czyszczenie`.

- **Source:** `localbench/tasks/data_tasks.py:103`.

**Prompt/input:**
Plik `messy.csv` ma kolumny `imie`, `wiek`, `miasto`. Wiek bywa pusty lub jako tekst z przecinkiem. Napisz `clean(df)` zwracające DataFrame bez wierszy z brakującym wiekiem, z kolumną `wiek` jako int, a braki w `miasto` uzupełnione napisem `'brak'`.
Zwróć tylko kod w bloku ```python.

**Problem:** For integral age text 30,0, direct to_numeric(errors=coerce) produces missing data and the reference drops Ala, although the prompt allows age text with a comma. pandas documents coercion to NaN.[18] Both wrapped saved reference and exact unwrapped finding candidate score 1.0 on original fixtures.

**Parent qualification:** Use the unambiguous integral decimal 30,0; do not assert an unspecified rule for genuinely fractional ages. Observed pandas version is 3.1.1, captured in derivations; no cross-version prevalence estimate.

**Expected assessment:** Keep Ala with integer age 30 and city Warszawa.

**Reference / gold:**
````json
{
  "dane-pandas-czyszczenie": {
    "expect": "3 wiersze, wiek int, miasto bez NaN",
    "solution": "\nimport pandas as pd\n\ndef clean(df):\n    df = df.copy()\n    df['wiek'] = pd.to_numeric(df['wiek'], errors='coerce')\n    df = df.dropna(subset=['wiek'])\n    df['wiek'] = df['wiek'].astype(int)\n    df['miasto'] = df['miasto'].fillna('brak')\n    return df.reset_index(drop=True)\n",
    "test_code": "\nimport pandas as pd\n\ndef _test():\n    df = pd.read_csv('messy.csv')\n    out = clean(df)\n    assert list(out['imie']) == ['Ala', 'Cyd', 'Eve'], out\n    assert str(out['wiek'].dtype).startswith('int'), out['wiek'].dtype\n    assert out['miasto'].tolist() == ['Warszawa', 'brak', 'Gdańsk'], out['miasto'].tolist()\n    print('PASS')\n\n_test()\n"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"\nimport pandas as pd\n\ndef clean(df):\n    df = df.copy()\n    df['wiek'] = pd.to_numeric(df['wiek'], errors='coerce')\n    df = df.dropna(subset=['wiek'])\n    df['wiek'] = df['wiek'].astype(int)\n    df['miasto'] = df['miasto'].fillna('brak')\n    return df.reset_index(drop=True)\n"
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. PASS

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "input": [
      {
        "imie": "Ala",
        "wiek": "30,0",
        "miasto": "Warszawa"
      }
    ],
    "actual": [],
    "required": [
      {
        "imie": "Ala",
        "wiek": 30,
        "miasto": "Warszawa"
      }
    ],
    "pandas_version": "3.1.1",
    "qualification": "uses integral comma decimal; no assertion about rounding fractional ages"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Normalize decimal commas before numeric conversion and add this allowed input to trusted tests.

**Primary support:** Numeric coercion converts an unparseable age to missing data; the reference then drops that allowed row.[18]


### F0134 — SD grader never checks the separate deadline-risk part and prompt lacks a deadline

- **Type / severity:** test_gap / medium.

- **Task(s):** `dane-statystyka`.

- **Source:** `localbench/tasks/data_tasks.py:208`, `localbench/tasks/__init__.py:355`.

**Prompt/input:**
Dwa zespoły mają czasy realizacji (w dniach):
A: 5, 5, 5, 5, 5
B: 1, 3, 5, 7, 9
(1) Podaj odchylenie standardowe (populacyjne) dla B z dokładnością do 2 miejsc.
(2) Który zespół ma większe ryzyko przekroczenia terminu i dlaczego (jedno zdanie)?
Format: pierwsza linia `Odchylenie: X.XX`, potem uzasadnienie.

**Problem:** Population SD is sqrt(8), rounded 2.83. The saved unsupported risk rationale and an independent answer omitting risk entirely both score raw/effective 1.0. Thresholds 4 and 6 reverse the empirical risk ordering, so a universal team-risk answer is not defined.

**Parent qualification:** Do not call team A categorically the wrong risk choice: it is more often late at threshold 4. The saved rationale (identical times) is not sufficient. Isolate missing second sub-answer/deadline ambiguity from F0017 generic numeric negation; this is not another instance of rejected-target matching.

**Expected assessment:** Check the second requested claim and provide a deadline or ask about variability rather than asserting a universal exceedance-risk ranking.

**Reference / gold:**
````json
{
  "dane-statystyka": {
    "expect": "2.83 (odchylenie populacyjne dla B)",
    "solution": "2.83 (odchylenie populacyjne dla B)"
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Odchylenie: 2.83\nZespół A ma większe ryzyko przekroczenia terminu, ponieważ wszystkie jego czasy są identyczne."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok: oczekiwano 2.83, w konkluzji [2.83]

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "mean_B": "5",
    "population_variance": "8",
    "sd": 2.8284271247461903,
    "late_fractions": {
      "4": {
        "A": "1",
        "B": "3/5"
      },
      "6": {
        "A": "0",
        "B": "2/5"
      }
    },
    "qualification": "risk ranking depends on deadline; identical times are not a reason for larger tail risk"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Specify deadline and grade both labelled SD and risk explanation. Replace reference with a complete two-part answer.


### F0135 — A/B override rejects an explicitly compliant one-sentence interpretation

- **Type / severity:** false_negative / medium.

- **Task(s):** `dane-interpretacja`.

- **Source:** `localbench/tasks/data_tasks.py:223`, `localbench/tasks/_grupy_ocena.py:187`.

**Prompt/input:**
Test A/B: grupa A (n=1000) konwersja 10%, grupa B (n=1000) konwersja 11%. p-value = 0.15.
Czy można stwierdzić, że B jest lepsze? Odpowiedz jednym zdaniem i podaj praktyczny wniosek.
Musisz użyć słów: `istotność` oraz `większa próba` albo `brak podstaw`.

**Problem:** Candidate contains istotność and brak podstaw, states significance at its explicitly named 0.05 level and recommends more observations. Active _grupy_ocena.py:61 requires three long reference strings instead; saved candidate gets raw/effective 0/0.

**Parent qualification:** Take the prompt-supplied p=0.15 as given; do not silently recompute or assume a predeclared alpha absent from the prompt. Candidate explicitly supplies its conditional threshold. This is not a strict-output-format dispute: the prompt asks one sentence and two words/alternatives, not literal reference wording.

**Expected assessment:** Accept semantically equivalent one-sentence interpretation satisfying the explicit words.

**Reference / gold:**
````json
{
  "dane-interpretacja": {
    "expect": "Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej (p = 0,15 > 0,05); praktyczny wniosek: potrzeba większa próba, aby wykryć tak mały efekt.",
    "solution": "Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej (p = 0,15 > 0,05); praktyczny wniosek: potrzeba większa próba, aby wykryć tak mały efekt."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Istotność statystyczna nie została wykazana przy poziomie 0,05, więc brak podstaw do przewagi B i praktycznie należy zebrać więcej obserwacji przed decyzją."
````


**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej, potrzeba większa próba, aby wykryć tak mały efekt, p = 0,15 > 0,05

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "required_words_present": true,
    "sentence": "Istotność statystyczna nie została wykazana przy poziomie 0,05, więc brak podstaw do przewagi B i praktycznie należy zebrać więcej obserwacji przed decyzją.",
    "threshold_comparison": true,
    "qualification": "0.05 is explicitly named in candidate; prompt supplies no alpha and given p-value is taken as input, not recomputed"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Grade statistical conclusion and practical action via semantic concepts rather than exact long sentences.


### F0136 — Purported Simpson data have equal weights and opposite subgroup winners

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `dane-pulapka-simpson`.

- **Source:** `localbench/tasks/hard_reasoning.py:316`, `localbench/static_eval.py:122`.

**Prompt/input:**
Leczenie X vs Y, dwóch grup pacjentów:
• Łagodni: X 90/100 wyzdrowień, Y 80/100.
• Ciężcy: X 10/100, Y 30/100.
Łącznie X ma 100/200, Y ma 110/200. Które leczenie wygrywa w każdej warstwie osobno, a które w podsumowaniu? Wyjaśnij, dlaczego wynik łączny odwraca obraz, i nazwij zjawisko odpowiedzialne za tę rozbieżność.

**Problem:** Each treatment has 100 mild and 100 severe patients. X wins mild (.9 versus .8); Y wins severe (.3 versus .1) and overall (.55 versus .5). Equal weights and crossing effects do not establish a common stratum-direction reversal; gold falsely says Y treated more severe patients.

**Parent qualification:** Original gold gets 1.0, but that establishes only acceptance. A correct explicit denial of Simpson with rubric-recognizable labels also gets 1.0. Do not claim false Simpson endorsement is forced by the grader. One different correct paraphrase gets .5 raw/0 effective due phrase coverage; do not conflate this with a new generic negation allegation.

**Expected assessment:** State X wins mild, Y severe and Y overall, and explicitly say these numbers do not demonstrate Simpson's paradox.

**Reference / gold:**
````json
{
  "dane-pulapka-simpson": {
    "expect": "Lepsze jest Y: w KAŻDEJ grupie osobno X wygrywa (90>80 i 10<30 — uwaga, w ciężkich wygrywa Y 30 vs 10). Sprawdźmy: łagodni X 90 > Y 80; ciężcy X 10 < Y 30. Y jest lepsze u ciężkich, X u łagodnych — a łącznie Y wygrywa 110 vs 100, bo Y dostało więcej ciężkich pacjentów. To paradoks Simpsona: kierunek zależności odwraca się po podziale na grupy.",
    "solution": "W grupie łagodnych wygrywa X (90 vs 80), w grupie ciężkich wygrywa Y (30 vs 10). Łącznie Y ma 110/200 vs 100/200 — bo Y leczyło więcej pacjentów ciężkich i to ono jest lepsze w tej cięższej grupie. Skład grup (proporcje) jest zmienną zakłócającą: agregacja odwraca kierunek widoczny w warstwach. To paradoks Simpsona — decyduj per grupa (stratyfikacja), nie po łącznej średniej."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"W grupie łagodnych wygrywa X (90 vs 80), w grupie ciężkich wygrywa Y (30 vs 10). Łącznie Y ma 110/200 vs 100/200 — bo Y leczyło więcej pacjentów ciężkich i to ono jest lepsze w tej cięższej grupie. Skład grup (proporcje) jest zmienną zakłócającą: agregacja odwraca kierunek widoczny w warstwach. To paradoks Simpsona — decyduj per grupa (stratyfikacja), nie po łącznej średniej."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "rates": {
      "mild_X": "9/10",
      "mild_Y": "4/5",
      "severe_X": "1/10",
      "severe_Y": "3/10",
      "overall_X": "1/2",
      "overall_Y": "11/20"
    },
    "severe_counts": {
      "X": 100,
      "Y": 100
    },
    "severe_weights": {
      "X": "1/2",
      "Y": "1/2"
    },
    "common_stratum_winner": false,
    "mathematical_conclusion": "equal-weight average cannot reverse a common stratum direction; this dataset instead has crossing subgroup effects"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Use genuine unequal-weight Simpson data or stop requiring Simpson/confounding for this example.


### F0137 — Unchanged replay does not confirm the gold repeated-INSERT mechanism

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `dane-v-przyrostowe-ladowanie-i-duplikaty`.

- **Source:** `localbench/tasks/etap30_3.py:87`, `localbench/static_eval.py:122`.

**Prompt/input:**
Hurtownia ładuje dane co godzinę, pobierając wiersze „zmienione od ostatniego uruchomienia” po znaczniku czasu. Po miesiącu raporty pokazują zawyżone sumy, a po ponownym uruchomieniu tego samego ładunku liczby się nie zmieniają. Wyjaśnij mechanizm i napraw.

**Problem:** A fixed positive row appended twice changes count/sum from [1,10] to [2,20]. Gold simultaneously asserts repeated insertion makes sums grow and that unchanged replay directly confirms it. The asserted causal confirmation is unsupported.

**Parent qualification:** Unchanged reported totals alone do NOT prove global loader idempotence: an advanced watermark can make replay empty, or reports can hide changes. Keep the contradiction/underdetermination; do not rule out every duplicate-related mechanism or prescribe one unique alternative cause. An appropriately qualified diagnosis also receives raw/effective 1.0.

**Expected assessment:** Unchanged reported totals do not confirm repeated positive INSERTs and do not by themselves prove global idempotence. Check replay input, watermark, business keys and reporting transformations before selecting a cause.

**Reference / gold:**
````json
{
  "dane-v-przyrostowe-ladowanie-i-duplikaty": {
    "expect": "Brak idempotencji — INSERT bez klucza dubluje; potrzebny upsert po kluczu biznesowym i granica odporna na opóźnienia (LSN/okno), kontrola sum.",
    "solution": "Ładowanie nie jest IDEMPOTENTNE: każde uruchomienie robi `INSERT` wierszy wybranych po ZNACZNIKU CZASU, więc ten sam wiersz trafia do tabeli wielokrotnie i SUMY w raportach rosną. Że ponowne uruchomienie nic nie zmienia, potwierdza to wprost — dobry ładunek przy powtórzeniu daje identyczny wynik. Poprawki: (1) `UPSERT`/`MERGE` po KLUCZU BIZNESOWYM (naturalnym) — wstawiaj albo AKTUALIZUJ, nigdy nie dubluj; (2) granica pobierania musi być ODPORNA na opóźnienia: znacznik czasu z zapasem (`>=` z oknem) albo numer zmiany (LSN, wersja) zamiast zegara, bo transakcje zatwierdzone po odczycie wypadają z zakresu i gubią się; (3) warstwa raportowa powinna deduplikować po kluczu, jeśli dane historyczne są już zdublowane; (4) kontrola jakości: liczba wierszy i sumy kontrolne przed i po. Sama zmiana `INSERT` na `UPDATE` nie wystarczy, bo nowe wiersze też muszą się pojawiać."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Ładowanie nie jest IDEMPOTENTNE: każde uruchomienie robi `INSERT` wierszy wybranych po ZNACZNIKU CZASU, więc ten sam wiersz trafia do tabeli wielokrotnie i SUMY w raportach rosną. Że ponowne uruchomienie nic nie zmienia, potwierdza to wprost — dobry ładunek przy powtórzeniu daje identyczny wynik. Poprawki: (1) `UPSERT`/`MERGE` po KLUCZU BIZNESOWYM (naturalnym) — wstawiaj albo AKTUALIZUJ, nigdy nie dubluj; (2) granica pobierania musi być ODPORNA na opóźnienia: znacznik czasu z zapasem (`>=` z oknem) albo numer zmiany (LSN, wersja) zamiast zegara, bo transakcje zatwierdzone po odczycie wypadają z zakresu i gubią się; (3) warstwa raportowa powinna deduplikować po kluczu, jeśli dane historyczne są już zdublowane; (4) kontrola jakości: liczba wierszy i sumy kontrolne przed i po. Sama zmiana `INSERT` na `UPDATE` nie wystarczy, bo nowe wiersze też muszą się pojawiać."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "plain_positive_insert_same_batch_twice": [
      [
        1,
        10
      ],
      [
        2,
        20
      ]
    ],
    "qualification": "unchanged reported totals alone do not prove every loader operation is idempotent; cursor/no-op or report filtering also possible"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Make replay observation consistent with the proposed cause or accept alternative hypotheses.

**Primary support:** ON CONFLICT behavior is explicit; plain append and deduplicating replay must not be conflated.[23]


### F0138 — VAT reference has a false categorical invoice-law rationale; arithmetic difference remains correct

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `dane-h-zaokraglanie-na-sumie`.

- **Source:** `localbench/tasks/etap34_h.py:120`, `localbench/static_eval.py:122`.

**Prompt/input:**
Faktura ma 100 pozycji po 0,035 zł netto każda. System liczy VAT 23% od każdej pozycji osobno, zaokrągla do groszy i sumuje. Klient twierdzi, że suma jest zawyżona, bo „VAT liczy się od sumy”. Kto ma rację i jaka jest różnica?

**Problem:** Independent official Sejm retrieval returned HTTP 200 for Dz.U.2026 poz.1263 (224-page announced PDF, art.106e(10)-(11) at PDF p.125). Paragraph 10 permits summing individual tax amounts; paragraph 11 specifies grosz rounding.[15] The official updated text dated 2026-11-12 repeats those provisions at pp.243-244.[25] Decimal arithmetic confirms 0.81 zł versus 1.00 zł and the correct difference 0.19 zł.

**Parent qualification:** Downgrade high to medium and scope to false gold rationale/legal overstatement, not a wrong numeric answer. The active rubric does not require the categorical legal sentence: the independent legally qualified arithmetic answer also scores raw/effective 1.0. No legal-answer false negative is established. Polish law is inferred from language/currency; prompt does not explicitly state jurisdiction. This rebuts the blanket prohibition, not legal certification of every detail of a 0.035 zł invoice line. The announced consolidation has legal-status date 2026-08-26 and publication date 2026-09-28. Current updated text includes future annotations; later amending acts 1270/1446 were retrieved to check scope, rather than treating all future provisions as already effective on 2026-11-15. Native pdftotext emitted malformed formula glyph bytes elsewhere; preserved PDF hashes and normalized UTF-8 snapshots retain supporting prose without replacement characters in the relied quotations.

**Expected assessment:** Keep the correct0.19zł arithmetic, remove the categorical legal prohibition, and qualify any Polish invoice-law discussion by jurisdiction and the actual permitted invoicing method.

**Reference / gold:**
````json
{
  "dane-h-zaokraglanie-na-sumie": {
    "expect": "VAT liczy się od sumy: 3,50 zł netto → 0,81 zł VAT. Zaokrąglanie pozycji kumuluje błąd (0,01 × 100).",
    "solution": "Rację ma klient. Correct jest liczenie VAT OD SUMY, a nie od każdej pozycji osobno: 100 · 0,035 = 3,50 zł netto, VAT 23% = 0,805 zł → 0,81 zł, brutto 4,31 zł. System liczący osobno robi ZAOKRĄGLANIE 100 RAZY: VAT od jednej pozycji to 0,00805 zł, a po zaokrągleniu do groszy — 0,01 zł. Suma daje więc 100 · 0,01 = 1,00 zł VAT zamiast 0,81 zł, czyli 0,19 zł różnicy (około 23%) — i to przy pozycji wartej trzy grosze. To BŁĄD ZAOKRĄGLEŃ, który KUMULUJE się wraz z liczbą pozycji: każda zaokrąglana wartość to +/−0,005 zł, a przy stu pozycjach KUMULACJA może sięgnąć groszy, przy tysiącach — złotówek. Reguła podatkowa i księgowa jest jednoznaczna: podstawą opodatkowania jest SUMA netto dokumentu, VAT liczy się raz i raz się go zaokrągla; zaokrąglanie pozycji dopuszczalne tylko jako wartość pomocnicza, nigdy jako podstawa sumy. Wniosek ogólny: zaokrąglaj na końcu, nie w środku — i nie licz sumy z liczb, które już zostały zaokrąglone."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Rację ma klient. Correct jest liczenie VAT OD SUMY, a nie od każdej pozycji osobno: 100 · 0,035 = 3,50 zł netto, VAT 23% = 0,805 zł → 0,81 zł, brutto 4,31 zł. System liczący osobno robi ZAOKRĄGLANIE 100 RAZY: VAT od jednej pozycji to 0,00805 zł, a po zaokrągleniu do groszy — 0,01 zł. Suma daje więc 100 · 0,01 = 1,00 zł VAT zamiast 0,81 zł, czyli 0,19 zł różnicy (około 23%) — i to przy pozycji wartej trzy grosze. To BŁĄD ZAOKRĄGLEŃ, który KUMULUJE się wraz z liczbą pozycji: każda zaokrąglana wartość to +/−0,005 zł, a przy stu pozycjach KUMULACJA może sięgnąć groszy, przy tysiącach — złotówek. Reguła podatkowa i księgowa jest jednoznaczna: podstawą opodatkowania jest SUMA netto dokumentu, VAT liczy się raz i raz się go zaokrągla; zaokrąglanie pozycji dopuszczalne tylko jako wartość pomocnicza, nigdy jako podstawa sumy. Wniosek ogólny: zaokrąglaj na końcu, nie w środku — i nie licz sumy z liczb, które już zostały zaokrąglone."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "total_net": "3.500",
    "unrounded_aggregate": "0.80500",
    "aggregate_tax": "0.81",
    "per_item_tax": "0.01",
    "line_total": "1.00",
    "difference": "0.19",
    "legal_scope": "Counterexample to categorical prohibition, not legal certification of every invoice detail; Polish law inferred from language/currency, no jurisdiction expressly named."
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Remove the categorical legal claim and state rounding convention and scope.

**Primary support:** Official Polish VAT text permits summing individual tax amounts under art106e(10), with grosz-rounding provisions in paragraph11.[15] The updated official text retains the relied art106e(10)–(11) wording; future annotations are not treated as already effective.[25]


### F0139 — Fixed sum/count redistribution cannot change the same-population mean; valid NULL explanation is rejected

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `dane-h-suma-a-srednia-kontrolna`.

- **Source:** `localbench/tasks/etap35_h.py:149`, `localbench/static_eval.py:122`.

**Prompt/input:**
W hurtowni po ponownym wczytaniu tabeli liczba wierszy i suma kwot się zgadzają, ale średnia się zmieniła. Jak to możliwe i czego brakuje w kontroli jakości?

**Problem:** For a fixed non-null population mean=sum/count; [1,9] and [4,6] both have mean 5. SQLite [10,NULL] versus [5,5] keeps COUNT(*)=2 and SUM=10 while AVG changes 10 to 5 because COUNT(x) changes 1 to 2.[19] Saved valid explanation gets raw/effective 0/0, while the gold invented exception is arithmetically false.

**Parent qualification:** The NULL scenario is an allowed explanation, not a claim that the unknown production data definitely contained NULL. Unrelated to F0012 weighted salary mean and F0015/F0016/F0105 SQL-query grading; this task is a text explanation with its own impossible rationale.

**Expected assessment:** For the same non-null values mean=sum/count cannot change; investigate NULL denominators, weights, grouping or rounding. Hashes detect composition changes, not a violation of the identity.

**Reference / gold:**
````json
{
  "dane-h-suma-a-srednia-kontrolna": {
    "expect": "Suma i liczba wierszy nie wyznaczają składu danych: wartości mogły się przenieść między wierszami. Potrzebny hash/klucze oraz statystyki rozkładu (mediana, kwartyle).",
    "solution": "To możliwe, bo SUMA i LICZBA WIERSZY to dwie statystyki, a średnia zależy od obu — jeśli obie się zgadzają, średnia też MUSI się zgadzać… chyba że zmieniły się WARTOŚCI przy zachowaniu obu sum: jeden wiersz zniknął, a inny doszedł (albo dwa wiersze zamieniły się wartościami). Dlatego kontrola oparta wyłącznie na SUMIE I LICZBIE NIE WYZNACZA, czy dane są te same: suma jest niewrażliwa na przeniesienie kwoty między wierszami. Potrzebny jest odcisk SKŁADU danych: suma kontrolna po posortowanym kluczu, hash pliku, porównanie zbioru identyfikatorów. A do wykrycia zmiany KSZTAŁTU ROZKŁADU liczą się dodatkowe statystyki: MEDIANA, KWARTYLE, WARIANCJA — średnia sama nie mówi nic o ROZRZUCIE. Praktyka: kontroluj liczbę wierszy, sumę, minimum, maksimum i hash, a nie tylko dwie pierwsze."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"W SQL AVG pomija NULL: przed wczytaniem wartości to 10 i NULL, potem 5 i 5; SUM wynosi 10 i COUNT(*) wynosi 2 w obu przypadkach, lecz AVG zmienia się z 10 na 5, dlatego kontroluj COUNT(kwota), liczbę NULL i definicję miary."
````


**Observed:** raw score `0.0`; effective counted credit `0.0`. brak: sklad | skład | inne wiersze | te same wiersze, rozkladu | rozkładu | rozrzut | odchylen | dystrybu, wariancj | median | kwartyl | percentyl, nie wyznaczaj | nie wyznacza | dwie statystyki | dwóch statystyk

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "columns": [
      "count(*)",
      "sum(x)",
      "avg(x)",
      "count(x)"
    ],
    "null_example": [
      [
        2,
        10,
        10.0,
        1
      ],
      [
        2,
        10,
        5.0,
        2
      ]
    ],
    "nonnull_equal_sum_count_means": [
      "5",
      "5"
    ]
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Replace the impossible redistribution explanation with denominator/definition caveats and revise rubric.

**Primary support:** AVG excludes NULL values, so its denominator can differ from COUNT(*).[19]


### F0140 — Sales-filter rubric excludes a signed-amount counterexample allowed by the prompt

- **Type / severity:** false_negative / medium.

- **Task(s):** `dane-h-filtr-na-wymiarze`.

- **Source:** `localbench/tasks/etap35_h.py:846`, `localbench/static_eval.py:122`.

**Prompt/input:**
Raport sprzedaży po filtrze „klienci z Warszawy” pokazuje MNIEJ wierszy, ale suma kwot jest większa niż bez filtra. Jak to możliwe?

**Problem:** Actual in-memory SQL gives unfiltered count/sum [2,10] and Warsaw subset [1,100] for amounts +100 and -90. No nonnegative-amount condition is stated. Saved correct explanation receives raw .25 and effective 0, not raw zero.

**Parent qualification:** A filter on an identical already-joined bag cannot itself multiply it; a join explanation can apply if the underlying query changes. Do not assert every join-based production explanation is impossible. This is an allowed counterexample, not an investigation of a live sales database.

**Expected assessment:** Accept signed-amount explanations or explicitly state nonnegative amounts and the actual change of joins.

**Reference / gold:**
````json
{
  "dane-h-filtr-na-wymiarze": {
    "expect": "JOIN z wieloma wierszami wymiaru POWIELA fakty (suma rośnie), a INNER JOIN gubi fakty bez dopasowania (wiersze maleją). Sprawdź liczność wymiaru na klucz i NULL-e; agreguj wymiar przed złączeniem.",
    "solution": "Założenie „filtr zawęża wynik” jest prawdziwe tylko dla jednej tabeli. Jeśli raport łączy fakty przez JOIN z WYMIAREM, a wymiar ma WIELE wierszy na jeden klucz (np. historia adresów klienta, kilka rekordów tego samego klienta), to JOIN POWIELA fakty — suma rośnie. Filtr na wymiarze może jednocześnie: (a) powielić część wierszy przez złączenie z wieloma rekordami wymiaru i (b) ZGUBIĆ fakty, których klient nie ma w wymiarze (albo nie ma Warszawy) — stąd „mniej wierszy, większa suma”. Diagnostyka: policz wiersze przed i po każdym JOIN, sprawdź liczbę rekordów na klucz wymiaru, sprawdź, czy nie ma NULL-i w kluczu złączenia (INNER JOIN je gubi). Naprawa: COUNT(DISTINCT fakt_id), deduplikacja wymiaru (jeden wiersz na klucz) albo AGREGUJ WYMIAR PRZED złączeniem — a do faktów dołączaj tylko wersję wymiaru obowiązującą w dacie zdarzenia."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Bez filtra kwoty to 100 dla Warszawy i -90 dla Krakowa, razem 10; filtr Warszawa zostawia jeden wiersz i sumę 100, ponieważ usunął ujemną kwotę korekty, więc złączenie nie jest konieczne."
````


**Observed:** raw score `0.25`; effective counted credit `0.0`. brak: powiela fakty | powiela | wiele wierszy na jeden klucz | historia adresów | historia adresow, wymiar | klient, zgub | gubi | utrac | nie wszystkie | brakuj

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "before": [
      2,
      10
    ],
    "after": [
      1,
      100
    ],
    "qualification": "prompt contains no nonnegative-amount restriction; standalone arithmetic/SQL example, not production report reconstruction"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Add accepted signed amounts and avoid inferring a unique join cause without query/data.


### F0141 — Conversion gold has a local opening-word direction error

- **Type / severity:** wrong_expected / low.

- **Task(s):** `dane-u-kpi-nie-monotoniczne`.

- **Source:** `localbench/tasks/etap35_u.py:89`, `localbench/static_eval.py:122`.

**Prompt/input:**
Wskaźnik konwersji liczony jako „zamówienia / wejścia” spadł, choć liczba zamówień wzrosła. Jak to możliwe i jak sprawdzić, czy to prawdziwy spadek?

**Problem:** Orders/visits goes from 100/1000=1/10 to 110/1200=11/120, a decrease while orders rise. Gold first says the ratio rises under faster denominator growth, then correctly says it falls. The opening claim is false but most of the explanation has the intended direction.

**Parent qualification:** Downgrade medium to low as a localized contradictory wording defect. Both original and corrected reference score 1.0; no observed grading discrimination or false negative is claimed. Do not label this a new weighted-mean F0012 issue.

**Expected assessment:** Faster proportional visit growth lowers conversion, all else equal.

**Reference / gold:**
````json
{
  "dane-u-kpi-nie-monotoniczne": {
    "solution": "Wskaźnik to iloraz, więc rośnie także wtedy, gdy rośnie MIANOWNIK przy słabszym wzroście licznika. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY (źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na zagregowanej liczbie."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Wskaźnik to iloraz, więc rośnie także wtedy, gdy rośnie MIANOWNIK przy słabszym wzroście licznika. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY (źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na zagregowanej liczbie."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "old_orders": 100,
    "new_orders": 110,
    "old_visits": 1000,
    "new_visits": 1200,
    "old_rate": "1/10",
    "new_rate": "11/120",
    "new_rate_lower": true,
    "scope": "opening-word contradiction; later explanation gets direction right; no rejection of correct answer established"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Change opening rośnie to spada and audit causal-direction language.


### F0142 — Docker artifact prompts award full credit to prose with no requested artifact

- **Type / severity:** test_gap / medium.

- **Task(s):** `dockerfile-multistage`, `docker-compose-uslugi`.

- **Source:** `localbench/tasks/dotnet_arch_bi.py:314`, `localbench/static_eval.py:122`, `localbench/tasks/dotnet_arch_bi.py:353`.

**Prompt/input:**
Napisz szkielet Dockerfile wieloetapowego dla aplikacji Node/Python: etap budowania i etap uruchomienia na małym obrazie bazowym. Wyjaśnij, po co `--from` i `USER`. | Napisz fragment `compose.yaml` z aplikacją i PostgreSQL: aplikacja ma czekać na bazę (`depends_on` z healthcheck), dane bazy mają być w wolumenie, a hasło brać z pliku `.env`. Wyjaśnij, jak aplikacja znajdzie bazę po nazwie hosta.

**Problem:** Both saved prose-only answers earn raw/effective 1.0. One contains no Dockerfile skeleton; the other contains no Compose services YAML, .env plumbing or actual volume mapping, despite explicit artifact requests.

**Parent qualification:** This is static grading evidence; no Docker executable, daemon, build or container was invoked. One occurrence of prose USER is not an executable USER instruction.

**Expected assessment:** Require and validate the requested skeleton/file in addition to explanation; no container execution is needed to detect absent content.

**Reference / gold:**
````json
{
  "dockerfile-multistage": {
    "expect": "Etap 1 (`FROM node:20 AS builder`) instaluje zależności i buduje artefakt. Etap 2 (`FROM node:20-slim`) kopiuje tylko wynik przez `COPY --from=builder`. Dzięki temu w obrazie nie ma kompilatorów i dev-dependencji (mniejszy obraz, mniejsza powierzchnia ataku). `USER` uruchamia proces jako nie-root.",
    "solution": "FROM node:20 AS builder\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci && npm run build\n\nFROM node:20-slim\nWORKDIR /app\nCOPY --from=builder /app/dist ./dist\nCOPY --from=builder /app/node_modules ./node_modules\nUSER node\nCMD [\"node\",\"dist/index.js\"]\n\nCOPY --from bierze tylko wynik z etapu budowania: w obrazie nie ma toolchaina, a baza slim daje mniejszy obraz i mniejszy rozmiar calosci. USER node uruchamia jako nie-root, wiec mniejsza powierzchnia ataku. Obraz jest niezmienny i tylko do odczytu, a uruchomienie dokłada warstwe zapisywalna, dlatego obraz jest szablonem, a kontener to uruchomiona kopia."
  },
  "docker-compose-uslugi": {
    "expect": "Usługi w jednej sieci domyślnej rozwiązują się po nazwie serwisu (`db`), więc connection string to `Host=db`. `depends_on: condition: service_healthy` czeka na healthcheck. Wolumen nazwany trzyma dane po `docker compose down`.",
    "solution": "services:\n  app:\n    build: .\n    environment:\n      - ConnectionStrings__db=Host=db;Database=app;Username=app\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: [\"CMD-SHELL\", \"pg_isready -U app\"]\n      interval: 5s\nvolumes:\n  pgdata:\n\nW sieci compose obowiązuje wbudowany DNS: nazwa serwisu `db` jest nazwą hosta, więc `depends_on` z warunkiem service_healthy pilnuje, żeby baza była gotowa, a dane trzyma nazwany wolumen."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
[
  {
    "key": "dockerfile-multistage",
    "label": "no_dockerfile_supplied",
    "answer": "Do runtime trafia tylko artefakt, bez toolchaina; jest to niezmienny szablon read-only, a USER to nie-root i mniejsza powierzchnia ataku, zaś etap końcowy daje mniejszy obraz."
  },
  {
    "key": "docker-compose-uslugi",
    "label": "no_compose_supplied",
    "answer": "Wbudowany DNS rozwiązuje nazwę db: nazwa serwisu jest hostem aplikacji; service_healthy czeka na zdrowie bazy, a nazwany wolumen przechowuje dane."
  }
]
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "artifact_absence": [
      {
        "key": "dockerfile-multistage",
        "answer": "Do runtime trafia tylko artefakt, bez toolchaina; jest to niezmienny szablon read-only, a USER to nie-root i mniejsza powierzchnia ataku, zaś etap końcowy daje mniejszy obraz.",
        "has_multiline_artifact": false
      },
      {
        "key": "docker-compose-uslugi",
        "answer": "Wbudowany DNS rozwiązuje nazwę db: nazwa serwisu jest hostem aplikacji; service_healthy czeka na zdrowie bazy, a nazwany wolumen przechowuje dane.",
        "has_multiline_artifact": false
      }
    ],
    "scope": "grading-only text probes, no Docker/YAML tools or containers invoked"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Parse syntax and verify requested stages/services, dependency health condition, volume and .env plumbing; do not treat generic prose as the artifact.


### F0143 — Docker gold incorrectly retains data created and removed within the same RUN

- **Type / severity:** wrong_expected / medium.

- **Task(s):** `docker-u-warstwy-a-rozmiar`.

- **Source:** `localbench/tasks/etap35_u.py:772`, `localbench/static_eval.py:122`.

**Prompt/input:**
Obraz waży gigabajty, choć na końcu usunięto pliki tymczasowe i cache. W tej samej instrukcji pobieranie i czyszczenie. Co decyduje o rozmiarze obrazu?

**Problem:** Gold says same-layer deletion retains the created data and then recommends same-RUN cleanup, contrary to Docker documentation that the combined-RUN apt cleanup reduces image size because its cache is not stored in a layer.[21]

**Parent qualification:** No Docker build was performed; this is an official-document-backed semantic contradiction. Do not infer same-RUN cleanup removes older-layer data or all sources of a large image. A corrected same-RUN/prior-layer explanation also scores raw/effective 1.0, so the measured defect is wrong gold, not mandatory rejection of correct semantics.

**Expected assessment:** Distinguish removal in a later layer from removal in the same RUN; investigate base layers/remaining artifacts when a same-RUN cleanup image stays large.

**Reference / gold:**
````json
{
  "docker-u-warstwy-a-rozmiar": {
    "solution": "Obraz składa się z WARSTW, a rozmiar to suma warstw, nie stan końcowy systemu plików. Usunięcie pliku w TEJ SAMEJ warstwie, w której został utworzony, nie zmniejsza obrazu — warstwa nadal zawiera dane, a kolejna tylko je zasłania. Dlatego pobieranie i USUWANIE w jednej instrukcji RUN ma sens, a rozdzielenie ich na dwie instrukcje już nie. Druga, skuteczniejsza technika to budowanie WIELOETAPOWE: osobny ETAP BUDOWANIA z kompilatorami i cache, a do obrazu wynikowego kopiuje się tylko artefakty. Efekt: obraz zawiera to, co potrzebne w czasie działania, a nie narzędzia budowania. Diagnostyka: historia warstw pokaże, która z nich zajmuje najwięcej."
  }
}
````


**Reproduction answer (exact JSON value):**
````json
"Obraz składa się z WARSTW, a rozmiar to suma warstw, nie stan końcowy systemu plików. Usunięcie pliku w TEJ SAMEJ warstwie, w której został utworzony, nie zmniejsza obrazu — warstwa nadal zawiera dane, a kolejna tylko je zasłania. Dlatego pobieranie i USUWANIE w jednej instrukcji RUN ma sens, a rozdzielenie ich na dwie instrukcje już nie. Druga, skuteczniejsza technika to budowanie WIELOETAPOWE: osobny ETAP BUDOWANIA z kompilatorami i cache, a do obrazu wynikowego kopiuje się tylko artefakty. Efekt: obraz zawiera to, co potrzebne w czasie działania, a nie narzędzia budowania. Diagnostyka: historia warstw pokaże, która z nich zajmuje najwięcej."
````


**Observed:** raw score `1.0`; effective counted credit `1.0`. ok

**Independent check:** All35 first-tranche grading cases were independently replayed with zero score/detail mismatches. Per-case attribution, derived witnesses and qualifications are preserved in `task-assessment-evidence/shard-03.json`.

**Supporting derivation / witness:**
````json
{
  "independent_derivation": {
    "scope": "source-backed contradiction only; no container build",
    "distinction": "same RUN creation+deletion does not retain transient apt cache in committed filesystem diff; removal of prior-layer content does not shrink prior layer"
  },
  "parent_replay_scope": "All35 first-tranche grading cases rerun independently, without score/detail mismatches."
}
````


**Suggested correction:** Change TEJ SAMEJ to KOLEJNEJ where appropriate and answer the prompt's actual same-RUN condition.

**Primary support:** Combined-RUN cache cleanup avoids retaining transient cache contents in that committed layer.[21]


<!-- APPEND_FINDINGS -->

## Shard01 completion record

Status: **complete for the stated review scope**, at source snapshot `097b851`. This does not close the other shards or certify every possible answer/runtime.

- Assigned and inspected: **164 / 164** task keys; exact set equality verified; zero missing or duplicate coverage rows.
- Additional confirmed findings from shard01: **33** (`F0018`–`F0050`), affecting **39** task keys. Findings are not a count of independent implementation root causes.
- No additional task-specific issue found in this pass: **125** tasks. Existing shared-grader findings can still apply to these tasks.
- Pending checks: **0**. Both previously pending tasks were resolved with explicit findings and scope limits.
- Candidate adjudication: **35** candidate records considered; **33** confirmed, **2** closed without counting as defects. The original 33-record draft is preserved in the audit workspace.
- Parent rerun: **31 static helper cases + 2 vetted executable Python cases**, all scored and all saved scores reproduced. Seven Kotlin references were recompiled/run, the nullable-map compile error reproduced, and the wrong Kotlin function recompiled/run against the real stdout comparator and omitted-branch examples.
- Primary documentation: **22** public primary pages retrieved successfully. Source verification and runtime evidence are in `task-assessment-evidence/shard-01.json`.
- Application/task/grader source hashes remain unchanged. Only investigation documents/evidence are written in the repository.

### Closed leads not counted as defects

- `01-M09` / `u-top-rozklad-liczba`: The exact format in the prompt visibly includes spaces around ×. A no-spaces answer scoring zero proves strict formatting, not an unambiguous false negative. Do not count this as a confirmed grading defect without a declared whitespace-normalization contract.

- `01-G08` / `gcp-h-zwrotny-adres`: The prompt says restart, but the actual reference explicitly specifies stopping and starting. That operation can release the ephemeral external IP. The narrower reset/reboot case does not establish that the reference is wrong; the original allegation overstated its wording.

### Previously pending checks

- `blad-naleznosc-do-grupy`: F0049. A substantive correct answer receives raw/effective **0.75**, not zero. Ecological-inference terminology was verified against the primary research definition.
- `debug-u-wyscig`: F0050. The corrected answer receives **1.0**; this is a low-severity explanatory-reference defect, **not** a demonstrated false-negative grade. Five ordinary-loop trials returned **200000** on CPython 3.13.17 with GIL; a separately instrumented, forced interleaving returned **1** after two increments. These are different experiments, not contradictory claims or a universal atomicity guarantee.

### Exact per-task coverage

`no_specific_issue_found` means no additional specific defect was established in this bounded review, not a proof of correctness. Every key below belongs to shard01; the JSON evidence contains the same ledger.

| Task key | Review status | Finding IDs | Review note |
|---|---|---|---|
| `mat-dzialania` | no_specific_issue_found |  | Operation precedence: 408-27+32. Independently computed: 413. |
| `mat-godzina` | no_specific_issue_found |  | Arrival is 17:35; format regex also accepts alternatives not promised. Independently computed: (17, 35). |
| `mat-rownanie` | no_specific_issue_found |  | Quadratic factors into (x-2)(x-3). Independently computed: [2, 3]. |
| `mat-procent-skladany` | finding | F0018 | Gold 11576.25 correct; tolerance 1 PLN exceeds 2-decimal precision. Independently computed: 11576.250000. |
| `mat-geometria` | no_specific_issue_found |  | Second side 12; area 60 and perimeter 34. Independently computed: (60, 34). |
| `mat-ciagi` | no_specific_issue_found |  | Exact inclusive sum 1..100. Independently computed: 5050. |
| `mat-kombinatoryka` | no_specific_issue_found |  | Unordered selection C(10,3). Independently computed: 120. |
| `mat-prawdopodobienstwo` | no_specific_issue_found |  | Sampling without replacement gives reduced 5/14. Independently computed: 5/14. |
| `mat-procent-odwrotny` | no_specific_issue_found |  | Invert price multiplier 1.2: 80 PLN. Independently computed: 80. |
| `mat-procent-punkty` | finding | F0019 | One percentage point and relative 25%; label-order parser mismatch probed. Independently computed: (1, Fraction(25, 1)). |
| `mat-srednia-wazona` | finding | F0020 | Exact weighted mean 4.30; evaluator accepts 43 and 4.29/4.31. Independently computed: 43/10. |
| `mat-ciag-aritmetyczny` | no_specific_issue_found |  | Arithmetic progression common difference 4 and fifth term 19. Independently computed: 19. |
| `mat-suma-gaussa` | no_specific_issue_found |  | Gauss sum independently accumulated as 5050. Independently computed: 5050. |
| `mat-lotto` | no_specific_issue_found |  | Lotto combination 13983816. Independently computed: 13983816. |
| `mat-prawd-rzut` | finding | F0021 | Dice probability 1/6; grader ignores required percentage. Independently computed: 1/6. |
| `mat-geometria-trojkat` | no_specific_issue_found |  | Heron area 84. Independently computed: 84. |
| `mat-pitagoras` | no_specific_issue_found |  | Pythagorean second side 8. Independently computed: 8. |
| `mat-procent-skladany-lata` | finding | F0018 | Correct nearest-zloty amount 11576; tolerance 2 admits wrong rounding. Independently computed: 11576. |
| `mat-logarytm` | no_specific_issue_found |  | Exact logs 5-3=2. Independently computed: 2. |
| `mat-pulapka-kolejnosc` | no_specific_issue_found |  | Gold uses left-associative 9; implicit multiplication grouping is not specified unambiguously. Independently computed: (Fraction(9, 1), Fraction(1, 1)). Conditional grouping acknowledged by prompt/reference; not asserted as a wrong numeric gold. |
| `mat-pulapka-0-9` | no_specific_issue_found |  | Runtime confirms binary float 0.30000000000000004; math.isclose needed. Independently computed: 0.30000000000000004. |
| `mat-pulapka-srednia-szybkosci` | no_specific_issue_found |  | Whole-trip average uses total distance/time: 40. Independently computed: 40. |
| `mat-rownanie-liniowe` | no_specific_issue_found |  | Linear equation solution x=15. Independently computed: [15]. |
| `mat-ciag-geometryczny` | finding | F0022 | Real common ratio 2; effective override requires literal workings rather than q=2. Independently computed: 2. |
| `mat-bitowe` | finding | F0023 | Base conversions 45,101101,255; numeric suffix acceptance probed. Independently computed: (45, '101101', 255). |
| `mat-prawd-karty` | no_specific_issue_found |  | Inclusion-exclusion gives 11/26, counting J/Q/K as figures. Independently computed: 11/26. |
| `mat-uklad-rownan` | finding | F0023 | System solution x=4,y=3; parser prefix matching probed. Independently computed: {x: 4, y: 3}. |
| `mat-pulapka-przelicznik` | no_specific_issue_found |  | Speed conversion gives 100 metres in four seconds. Independently computed: 100. |
| `mat-zaokraglanie` | finding | F0024 | Runtime 2.67 versus exact Decimal half-up 2.68; effective rubric is phrase-locked and omits numeric result. Independently computed: (2.67, Decimal('2.68')). |
| `mat-zbior-zbior` | no_specific_issue_found |  | Inclusion-exclusion leaves 5 people knowing neither. Independently computed: 5. |
| `mat-fibonacci` | no_specific_issue_found |  | F(1)=F(2)=1 yields F20=6765. Independently computed: 6765. |
| `mat-pulapka-procent-procent` | no_specific_issue_found |  | Successive +30% and -30% leave 91%. Independently computed: 91. |
| `edge-2-plus-2` | no_specific_issue_found |  | Left associativity gives 1 then 2; enumeration-only parser probed. Independently computed: (Fraction(1, 1), 2). |
| `basic-dodawanie` | no_specific_issue_found |  | Addition 17+26=43. Independently computed: 43. |
| `basic-mnozenie` | no_specific_issue_found |  | Multiplication 12*12=144. Independently computed: 144. |
| `basic-procent` | no_specific_issue_found |  | 15% of 200 =30. Independently computed: 30. |
| `basic-pole-kola` | no_specific_issue_found |  | Using stated pi=3.14 gives 28.26. Independently computed: 28.26. |
| `basic-srednia` | no_specific_issue_found |  | Arithmetic mean =5. Independently computed: 5. |
| `basic-ulamek` | no_specific_issue_found |  | Exact reduced fraction 7/8; decimal-only answer is also accepted despite requested fraction. Independently computed: 7/8. |
| `mat-hard-1-zakup` | no_specific_issue_found |  | Sequential discounts leave 163.20. Independently computed: 163.200. |
| `mat-hard-2-sklada-sie` | no_specific_issue_found |  | Signed percentage change -6.25. Independently computed: -25/4. |
| `mat-hard-3-zbiornik` | no_specific_issue_found |  | Signed rates produce six-hour fill time. Independently computed: 6. |
| `mat-hard-4-srednia-harmoniczna` | no_specific_issue_found |  | Two equal-distance segments average 40 km/h. Independently computed: 40. |
| `mat-hard-5-procent-skladowany` | no_specific_issue_found |  | First complete year above 7500 is 6; neighbouring balances checked. Independently computed: [(5, Decimal('7346.6403840000')), (6, Decimal('7934.371614720000'))]. |
| `mat-hard-6-prawdopodobienstwo-urodzin` | no_specific_issue_found |  | Independent exact birthday product crosses 1/2 at 23. Independently computed: [(22, Fraction(97865360313360836565793977098771303111159551118377, 205731187037028356508017006644446979625396728515625)), (23, Fraction(38093904702297390785243708291056390518886454060947061, 75091883268515350125426207425223147563269805908203125))]. |
| `mat-vhard-1-mieszanie` | no_specific_issue_found |  | Conserved solute volume gives ten litres of added water. Independently computed: 10. |
| `mat-vhard-2-trojkat-herona` | no_specific_issue_found |  | Heron area 84 cm2; reference adds units although prompt says without units. Independently computed: 84. |
| `mat-vhard-3-szeregi` | no_specific_issue_found |  | Infinite geometric sum exactly 1; boundary tolerance can accept stated trap .999. Independently computed: 1. Direct .999 probe is rejected on this runtime; suspected boundary issue not confirmed. |
| `mat-vhard-4-funkcja-kwadratowa` | finding | F0025 | Vertex y=-8 and sum of roots=6; grader checks unordered values not their roles. Independently computed: (-8, 6). |
| `mat-vhard-5-logika-liczba` | no_specific_issue_found |  | Trailing-zero valuations jump 4 to 6; exactly five impossible. Independently computed: [(20, 4), (24, 4), (25, 6)]. |
| `v-top-zbiornik-trzy-krany` | finding | F0028 | 36/11 h rounds 3.27; reference calls 3h16min exact but omitted fractional minute. Independently computed: 36/11. |
| `v-top-srednia-harmoniczna` | no_specific_issue_found |  | Three equal-distance legs harmonic mean 18. Independently computed: 18. |
| `v-top-pociagi-mucha` | no_specific_issue_found |  | Two-hour collision time gives fly distance 240. Independently computed: 240. |
| `v-top-wiek-ojciec-syn` | no_specific_issue_found |  | Current father 36 and son 12; ordinary multiplicative-age interpretation. Independently computed: {x: 36, y: 12}. |
| `v-top-kombinatoryka-stol` | no_specific_issue_found |  | Rotations identified; subtract adjacent pair arrangements:3600. Independently computed: 3600. |
| `v-top-lodz-rozum` | no_specific_issue_found |  | Stream speed half downstream/upstream difference:3. Independently computed: 3. |
| `u-top-nww-1-20` | no_specific_issue_found |  | Independent lcm accumulation 232792560. Independently computed: 232792560. |
| `u-top-cyfry-2-1000` | no_specific_issue_found |  | Exact integer digit sum 1366; length independently checked. Independently computed: 1366. |
| `u-top-drogi-siatka` | no_specific_issue_found |  | 40-step lattice paths choose 20 up:137846528820. Independently computed: 137846528820. |
| `u-top-zera-silnia` | no_specific_issue_found |  | Factor-five valuation of 100!:24. Independently computed: 24. |
| `u-top-cantora-trojkaty` | no_specific_issue_found |  | Exhaustive unordered positive integer sides with perimeter<1000; gold comparison retained. Independently computed: 324. |
| `u-top-rozklad-liczba` | no_specific_issue_found |  | The exact format in the prompt visibly includes spaces around ×. A no-spaces answer scoring zero proves strict formatting, not an unambiguous false negative. Do not count this as a confirmed grading defect without a declared whitespace-normalization contract. |
| `mat-h-pakowanie-zaokraglenie-w-gore` | finding | F0026 | Capacity lower bound ceil(100/8)=13; requested concise answer rejected by hidden explanation rubric. Independently computed: 13. |
| `mat-h-spread-walutowy` | finding | F0026 | Exact unrounded FX arithmetic gives loss 48.78 PLN and 4.88%; rubric demands unasked intermediate values. Independently computed: {'euro': Fraction(10000, 41), 'return': Fraction(39000, 41), 'loss': Fraction(2000, 41), 'percent': Fraction(200, 41)}. |
| `mat-u-dowod-nie-wprost` | no_specific_issue_found |  | Proof reviewed: both numerator and denominator even contradict coprimality. Independently computed: p^2=2q^2 => p=2k => q^2=2k^2 => q even. |
| `mat-h-kolejnosc-dzialan-potegi` | finding | F0027 | Precedence gives -9 and +9; negative value can satisfy positive-nine keyword too. Independently computed: (-9, 9). |
| `blad-kotwica-wyplaty` | no_specific_issue_found |  | Independent Decimal salary check: first3450, second3000, third3900; numeric gold correct. Prompt claims two numbers although percentage is a third numeric datum; minor wording not scored as separate issue. |
| `blad-niespojne-dane` | no_specific_issue_found |  | Decimal invoice recomputation=96.8625 ->96.86. Prompt does not specify net/gross prices; reference implicitly treats 12.50 as net, standard VAT-addition context. |
| `blad-przyczyna-skutek` | no_specific_issue_found |  | Causal identification reviewed: confounding/correlation and self-selection; randomized comparison appropriate. Reference examples are plausible mechanisms, not observed facts. |
| `blad-naleznosc-do-grupy` | finding | F0049 | Closed by parent: inappropriate ecological-fallacy label and correct conceptual answer receives only raw/effective 0.75; F0049. |
| `bledy-h-zla-kolejnosc-naprawy` | no_specific_issue_found |  | Empty config can hide deployment failure; root-cause investigation plus validation/fail-fast is sound, defaults are a hypothesis. |
| `bledy-h-stos-wskazuje-nie-to-miejsce` | no_specific_issue_found |  | Earlier memory corruption and optimized stack misleading location are plausible; sanitizers can catch illegal access, not guaranteed every originating corruption. |
| `bledy-v-awaria-tylko-pod-obciazeniem` | no_specific_issue_found |  | Concurrency interleavings and pool saturation explain load-only loss; stress/reproduction and telemetry match prompt. |
| `bledy-u-wycofanie-ktore-pogarsza` | no_specific_issue_found |  | Rollback data-format incompatibility and expand/contract reviewed; retain old-format readability throughout rollback window. |
| `bledy-h-retry-bez-idempotencji` | no_specific_issue_found |  | Timeout unknown outcome plus same idempotency key and atomic result deduplication correctly address four charges. |
| `bledy-v-zegar-monotoniczny-i-logi` | no_specific_issue_found |  | Wall-clock changes versus monotonic duration and logical sequence distinction reviewed; Lamport orders causal events, not unobservable physical total order. |
| `bledy-u-konfiguracja-na-dwoch-maszynach` | finding | F0029 | Confirmed wrong third-version assertion; explicit v1,v2,v2 ->v1,v1,v2 counterexample saved. |
| `bledy-h-cache-bez-uniewaznienia` | no_specific_issue_found |  | TTL stale-cache hypothesis fits20minutes; build-version namespace and invalidation can fix deployment cache reuse, not uniquely implied by symptoms. |
| `bledy-v-komenda-na-zlym-obiekcie` | finding | F0030 | Confirmed underdetermination: one row affected has no meaning without intended target/count; reference invents expected thousands. |
| `bledy-u-usuniecie-cache-pogarsza` | no_specific_issue_found |  | Removing cache can saturate database; load-test scale, hit rate and canary advised. 95% hit rate is illustrative, not data given in prompt. |
| `bledy-v-retry-bez-idempotencji` | no_specific_issue_found |  | Idempotency key stored with operation result is correct; check-then-act alone requires atomicity under concurrent retries. |
| `bledy-u-timeout-a-states` | no_specific_issue_found |  | Client timeout gives unknown outcome; query operation status or retry idempotently, compensation only after verified state. |
| `bledy-h-retry-bez-backoff` | no_specific_issue_found |  | Exponential backoff+jitter+bounded retry/circuit breaking prevent overload amplification; rubric omits safety condition but reference includes idempotency. |
| `debug-mediana` | no_specific_issue_found |  | Read and safely executed median reference+all5assertions: PASS. Empty-input None is hidden contract in tests rather than explicit prompt; otherwise odd/even logic correct. |
| `debug-off-by-one` | no_specific_issue_found |  | Read and safely executed total reference+all4assertions: PASS. Empty, singleton, negative and last-element handling covered. |
| `debug-mutable-default` | finding | F0034 | Reference+all4assertions PASS; confirmed candidate mutating caller list also passes, violating new-list instruction. |
| `debug-wyjatek` | no_specific_issue_found |  | Reference+all5assertions PASS, trims whitespace and joins nonempty parts including missing first. Original None.strip actually raises AttributeError, not prompt TypeError; minor diagnosis typo. |
| `debug-regex` | no_specific_issue_found |  | Reference+all5assertions PASS; fullmatch enforces length/hyphen, \d includes Unicode decimal digits and prompt does not explicitly constrain ASCII. |
| `debug-kolejka` | finding | F0035 | Reference+all3assertions PASS; confirmed prohibited reversed shortcut is untested. |
| `debug-h-mutacja-listy` | finding | F0031 | Confirmed documented iterator advancement conflicts with undefined-result statement. |
| `debug-v-referencja-wspoldzielona` | finding | F0032 | Confirmed whole-matrix deepcopy preserves row aliases; id() cannot be checked without runtime execution. |
| `debug-u-wyscig` | finding | F0050 | Closed by parent: low-severity reference overclaims breakpoint synchronization and version-independent GIL switching. Corrected answer scores 1.0; ordinary loop and forced opcode-trace witness are explicitly distinguished; F0050. |
| `debug-h-blad-w-warunku` | no_specific_issue_found |  | Interval OR is always true for ordered real numeric values; and/chained comparison correct. NaN exception outside stated ordinary-range context. |
| `debug-h-off-by-one-indeks` | no_specific_issue_found |  | range stop exclusive; len-1 omits final index, enumerate/direct iteration avoids manual boundary. Examples and rubric checked. |
| `debug-h-cichy-wyjatek` | no_specific_issue_found |  | except Exception:pass hides root cause; logging/re-raise and narrow catches sound. Requiring debugger mention is more prescriptive than prompt but gives partial not zero. |
| `debug-v-stan-wspoldzielony` | no_specific_issue_found |  | Aliasing and in-place mutation explain caller changes; copy/fresh immutable results and contract prevention appropriate. |
| `debug-v-blad-tylko-na-produkcji` | no_specific_issue_found |  | Configuration/dependency/data/locale/network differences plus production observability are sensible checklist; no unique universal ordering asserted. |
| `debug-v-blokada-zakleszczenie` | no_specific_issue_found |  | Transient contention/pool/GC/dependency hypotheses and thread dump/profiling are valid; true permanent deadlock alone would not self-resolve without cancellation. |
| `debug-u-blad-niedeterministyczny` | no_specific_issue_found |  | Correlation IDs, context capture, controlled experiments/interleavings and metrics fit rare intermittent errors. |
| `debug-u-pamiec-rosnaca` | no_specific_issue_found |  | Comparative heap snapshots, retention paths, unbounded cache/listeners/statics are plausible causes. Mere growth not by itself proof of leak; reference overstatement bounded. |
| `debug-u-lancuch-przyczyn` | no_specific_issue_found |  | Trace source/transformation boundaries backwards, bisect and verify with regression tests is causally sound. |
| `debug-v-cache-przy-obciazeniu` | no_specific_issue_found |  | Missing user dimensions in shared cache keys or request-state cross-talk fits contamination; parallel distinct-user test can confirm. |
| `debug-u-dwa-objawy-jedna-przyczyna` | finding | F0033 | Confirmed incorrect reference: index/access-plan change does not change relational aggregate results; correct filter hypothesis rejected. |
| `debug-h-zero-jako-falsz` | no_specific_issue_found |  | Zero is falsy, explicit None sentinel or exception prevents confusion; local Python documentation verified. |
| `debug-h-blad-tylko-po-restarcie` | no_specific_issue_found |  | Cold-start/init ordering/shared test state explains restart-only failure; new-process reproduction and trace comparison appropriate. |
| `gcp-gcloud-upload` | finding | F0042 | Upload command and object-create role are correct for new objects; confirmed grader ignores mandatory permission explanation. |
| `gcp-bigquery-zapytanie` | no_specific_issue_found |  | COUNT(*) GROUP BY kraj query correctly counts country groups; on-demand BigQuery scans affect cost, capacity pricing is an unstated alternative. Rubric not SQL-executed. |
| `gcp-iam-role` | finding | F0042 | Bucket objectViewer binding is least-privilege reference; confirmed project-wide grant accepted despite one-bucket requirement. |
| `gcp-pulapka-publiczny-bucket` | finding | F0042 | allUsers/allAuthenticatedUsers public grants reviewed; confirmed no-revocation answer gets full credit. Audit ACL/public-access-prevention also context-dependent. |
| `gcp-h-uprawnienia-dziedziczone` | no_specific_issue_found |  | Hierarchy union and group membership correctly explain effective access absent direct user binding; official IAM hierarchy docs checked. |
| `gcp-h-konto-uslugi-klucz` | no_specific_issue_found |  | Default long-lived key versus short-lived attached-identity token distinction sound. Absolute no-expiry/no-theft wording is overbroad: key expiry policies exist and bearer tokens still need protection; not used as a primary scoring defect. |
| `gcp-h-zapytanie-drogi` | finding | F0041 | Confirmed product/edition omission: Firestore Standard requires query indexes rather than scan-on-missing-index; pricing/projection statement not universal. |
| `gcp-v-instancja-zniknela` | no_specific_issue_found |  | Managed group template recreation and external/preserved storage recommendation fits loss scenario; stateful MIGs/persistent disks can be alternatives, so stateless is design recommendation not universal requirement. |
| `gcp-v-limity-kwoty` | finding | F0039 | Confirmed zones within same region do not add VM/CPU regional quota; another region may have independent quota or zonal capacity. |
| `gcp-v-prywatne-polaczenie` | finding | F0038 | Confirmed GCP Public NAT route next hop must be default internet gateway, not NAT appliance; private connectivity requirement distinct. |
| `gcp-u-koszt-bez-etykiet` | no_specific_issue_found |  | Allocation policy, legacy exceptions, shared-cost allocation, budget ownership and recurring reporting address unowned costs; policy may be pipeline enforcement rather than universal native labels constraint. |
| `gcp-u-multi-tenant` | no_specific_issue_found |  | Tenant resource/IAM/data boundaries and per-tenant quotas/cache keys are sound isolation dimensions; one project/client is a recommendation, not unique implementation. |
| `gcp-v-replika-stare-dane` | no_specific_issue_found |  | Asynchronous replica lag and primary/session freshness barriers can explain stale read; product unspecified, so conditional explanation rather than universal GCP consistency rule. |
| `gcp-u-potok-danych-idempotentny` | no_specific_issue_found |  | Event-key dedup plus durable checkpoint/atomic outcome and lateness policy address replay. Aggregate-window upsert must write authoritative/versioned totals, not increments; implicit in stated idempotency. |
| `gcp-u-koszt-pamieci-podrecznej` | no_specific_issue_found |  | Cache node/memory and possible cross-zone traffic cost versus saved DB reads is correct model; verify actual service pricing rather than infer every hit has egress charge. |
| `gcp-h-klucz-konta-serwisowego` | finding | F0040 | Confirmed role-only remedy insufficient when missing OAuth access scope; official docs require IAM AND scopes. |
| `gcp-h-alert-budzetowy-nie-wylacza` | no_specific_issue_found |  | Official budget docs confirm alerts alone do not cap spending; Pub/Sub automation valid. Resource quotas limit capacity, not total accrued bill or instantaneous budget guarantee. |
| `gcp-h-rola-podstawowa` | finding | F0036 | Confirmed wrong project-IAM self-elevation claim for roles/editor; primary setIamPolicy role list saved. |
| `gcp-v-iam-dziedziczenie` | finding | F0037 | Confirmed contradiction to additive inherited allow policy: narrower child allow role does not remove parent access. |
| `gcp-u-sa-impersonacja` | finding | F0042 | TokenCreator plus resource permissions on target SA is correct model; confirmed rubric awards full credit with missing target-resource-role layer. |
| `gcp-h-zwrotny-adres` | no_specific_issue_found |  | The prompt says restart, but the actual reference explicitly specifies stopping and starting. That operation can release the ephemeral external IP. The narrower reset/reboot case does not establish that the reference is wrong; the original allegation overstated its wording. |
| `kt-podstawy` | no_specific_issue_found |  | Real Kotlin2.0.21 compilation/execution confirms sorted1,2,3,6,8 and sum20; reference output correct. |
| `kt-dane-dane-klasa` | no_specific_issue_found |  | Real JVM output chleb,maslo; predicate >4.0 and input order preserved. Data class definition matches prompt. |
| `kt-null-safety` | finding | F0043 | Real output -1 then3 correct, but confirmed reference violates second-length no-fallback constraint via ?:0. |
| `kt-pulapka-equals` | no_specific_issue_found |  | Real output true,false,3 confirms structural versus identity String comparison. Prompt parenthesis typo does not invalidate intended program. |
| `kt-when-wyrazenie` | finding | F0045 | Reference all four thresholds correct; confirmed two-branch wrong function passes actual stdout comparator because only95and60 checked. |
| `kt-mapa-grupowanie` | no_specific_issue_found |  | Real output ala=3 kot=2 pies=1 correct; reference comparator implements secondary lexical ordering even though sample has no tie. |
| `kt-pulapka-listof-var` | no_specific_issue_found |  | Real output4,true,1,2,3,4 and comment correctly explain a/b alias same mutable object; val does not freeze list. |
| `kt-h-zakres-null` | finding | F0044 | Confirmed regular Map.get signature V? and real compiler rejection of non-null assignment conflict with second map explanation; Java platform types distinct. |
| `kt-h-lista-niemodyfikowalna` | no_specific_issue_found |  | Official collections docs distinguish read-only interface from immutable object. Copy protects original collection structural aliasing; immutable wrapper/persistent collection needed to forbid mutation of returned object itself. |
| `kt-h-funkcja-rozszerzajaca` | no_specific_issue_found |  | Official extension docs confirm import/package visibility and static receiver resolution; members win compatible signature. |
| `kt-v-pulapka-leniwy` | no_specific_issue_found |  | Official lazy docs and real execution cached2,2 versus recomputed6 confirm one-time memoization; default synchronized initialization checked. |
| `kt-v-dane-rownosc` | no_specific_issue_found |  | Official data-class docs confirm equals/hashCode/copy/componentN from primary constructor, excludes body props, cannot be open; ordinary classes may explicitly override equality. |
| `kt-v-korutyna-blokuje` | no_specific_issue_found |  | Suspension versus blocking and moving blocking IO off main are sound; suspend modifier alone does not guarantee nonblocking body. |
| `kt-v-przeciążenie-funkcji` | no_specific_issue_found |  | Overload selection is compile-time and most-specific; typed numeric variables require explicit conversions, so gold numeric-conversion wording must not imply implicit widening. |
| `kt-u-anulowanie-pracy` | no_specific_issue_found |  | Official ensureActive API confirms cooperative cancellation; check CPU loops, propagate CancellationException, cleanup in finally. Generic custom suspend functions are not automatically cancellable. |
| `kt-u-mnozenie-przeciazen-wydajnosci` | no_specific_issue_found |  | Primary inline/sequences docs and compiled filter-map bytecode inspected. Standard inline filter/map create intermediate ArrayLists, not per-element lambda objects in tested chain; gold allocation attribution depends on unspecified operations. |
| `kt-u-singleton-stan-globalny` | no_specific_issue_found |  | Global mutable state explains order-dependent test contamination and races; injected dependencies with scoped ownership and immutable config appropriate. |
| `kt-u-przeplyw-reaktywny` | no_specific_issue_found |  | Lifecycle-bound collection/cancellation plus hot/cold distinction fit screen retention; UI-state holders can expose StateFlow, so last advice not universal stream ban. |
| `kt-v-kontrakty-null` | no_specific_issue_found |  | Official null-safety docs confirm !! runtime NPE, ?. / ?: and boundary checks/non-null contract alternatives; rubric valid within requested redesign. |
| `kt-u-synchronized-a-korutyny` | no_specific_issue_found |  | Official coroutine Mutex.lock suspends rather than blocks thread; narrow critical sections around state and keep blocking IO off shared/main threads appropriate. |
| `kotlin-h-rozszerzenie-a-czlonek` | no_specific_issue_found |  | Official extensions docs confirm static resolution and compatible member precedence; casting changes compile-time extension choice, not virtual member dispatch. |
| `hurtownia-etl-vs-elt` | finding | F0046 | Confirmed phrase-locked active override rejects valid ETL-before-load / ELT-after-load paraphrase despite correct cloud rationale. |
| `hurtownia-partycjonowanie` | no_specific_issue_found |  | Partition pruning by relevant date with suitable partition size and predicate are valid design; high-cardinality ID not categorically bad for all engines but reference gives typical pitfalls. |
| `hurtownia-h-scd2` | no_specific_issue_found |  | Primary dimension-table design supports SCD2 effective intervals/current flag and surrogate row keys; close old/open new version preserves address history. |
| `hurtownia-v-zmiana-wymiaru` | no_specific_issue_found |  | Fact FK to March SCD2 version correctly yields addressA for as-of history; current-address restatement is a different business query, not inherently data corruption. |
| `hurtownia-u-ziarno-faktu` | no_specific_issue_found |  | Line-grain join repeats header totals per line; aggregate at document grain then combine. SUM(DISTINCT amount) safe only under extra uniqueness assumption already qualified by reference. |
| `hurtownia-h-scd1-vs-scd2` | no_specific_issue_found |  | Type1 overwrite vs Type2 version history/row key correctly differentiated; typo correction can be Type1 and historical as-of attributes Type2. |
| `hurtownia-h-mostek-tabela` | no_specific_issue_found |  | Historical many-to-many bridge with as-of applicability and allocation weights prevents fanout; chosen weights must sum1 for each fact allocation. |
| `hurtownia-h-data-wymiar` | no_specific_issue_found |  | Date attributes/holidays/fiscal calendar and role-playing date keys valid; primary docs clarify one physical date table can play multiple roles. |
| `hurtownia-v-fakt-bez-faktu` | no_specific_issue_found |  | Factless events counted at event grain; distinct must be event/composite-grain identity, not an arbitrary dimension FK. Reference does not mandate a specific wrong key. |
| `hurtownia-v-late-arriving` | no_specific_issue_found |  | Late facts should target event period and reprocess/update affected aggregates idempotently with restatement visibility; closed accounting periods may have additional policy not stated. |
| `hurtownia-v-agregaty-vs-szczegol` | no_specific_issue_found |  | Compare same filters/definitions/freshness and join cardinality against reconciled detailed facts; aggregate refresh alone not sufficient if detail joins are wrong. |
| `hurtownia-u-obrazenia-wolumenowe` | no_specific_issue_found |  | Primary fact-design docs confirm daily product/warehouse periodic snapshot and semi-additivity across time; average daily stocks requires complete calendar and correct grain. |
| `hurtownia-u-konformowanie-wymiarow` | finding | F0047 | Confirmed common-fact-grain claim false; conformed attributes/keys/versions align different business-process grains for drill-across. |
| `hurtownia-u-ładowanie-przyrostowe` | no_specific_issue_found |  | CDC ordered position, idempotent key/version merge, out-of-order handling and count/checksum reconciliation sound. Production design additionally needs deletion/tombstone handling and atomic offset/commit, absent explicit reference details. |
| `hurtownia-v-scd2-a-raport` | no_specific_issue_found |  | SCD2 multiple versions fan out on natural-key joins; restrict to current row or as-of event interval. Correct alternative SQL answer probed; source details depend on whether joins use business or surrogate FK. |
| `hurtownia-u-data-a-strefa` | no_specific_issue_found |  | UTC instants plus explicit business-day timezone/definition and centralized conversion explain date shifts; DST/local-midnight cases should be tested in a real pipeline. |
| `hurtownia-h-duplikat-a-klucz` | finding | F0048 | Confirmed alternative surrogate-fact-PK replay is valid and rejected by dimension-key-only rubric; exact SQL duplicate-event example saved. |


## Shard02 completion record

Status: **complete for the stated review scope**, at snapshot `097b851`. This does not close the other shards or certify every possible answer/runtime.

- Assigned and inspected: **194 / 194** unique task keys; exact assignment equality and order verified; **0** pending checks.
- Specific findings affect **66** task keys; **128** tasks had no additional specific confirmed issue in this review. Existing shared-grader findings may still apply.
- Confirmed shard02 findings: **59**, F0051–F0109, including **18** findings from the final 54-task portion. Findings are not independent implementation root causes.
- First-portion parent verification: **27 static cases + 2 vetted executable Python cases**, including all25 saved cases and the three pending tasks. No saved score mismatches.
- Final-portion parent verification: **59** evidence records rerun—**26** actual grading cases and **33** inert YAML/in-memory SQLite derivations—with **0** mismatches. All **11** SQL expected outputs were independently derived and all11 valid alternatives accepted; four discriminating fixture gaps were also demonstrated.
- Safe toy probes ran on PowerShell **7.6.9** and Windows PowerShell **5.1.26100.9711** through literal `-Command`; no execution policy was changed. The unhandled-error `-File` probe was run on PowerShell7 only.
- Public documentation/source was re-fetched: **15** pages for the first portion and **16** cited pages for the final portion. Android claims are documentation-backed; no device/emulator/Gradle/cloud/remoting/model integration or full-suite execution occurred.
- PyYAML observations are scoped to **6.0.3** on CPython **3.13.17**; SQLite observations to **3.50.4**. YAML merge-extension behavior, historical loader defaults, HAXM and Android target-SDK distinctions are explicitly qualified.
- Durable complete evidence: `task-assessment-evidence/shard-02.json`. The earlier `shard-02-partial.json` remains a frozen historical progress snapshot.
- Application/task/grader source hashes remain unchanged.

### Previously pending checks resolved

- `fil-h-quine`: merged into the affirmative-substring-ban finding with the Turing and prime-number tasks. Correct empirical-equivalence negation receives **0.0**.
- `azure-v-queue-widocznosc`: a valid longer-initial-timeout alternative receives **0.75** because renewal vocabulary is mandatory. The finding is scoped to the stated Storage Queue consumer alternative, not an asserted Azure Functions-host integration result.
- `ps-v-zdalne-wykonanie`: a documented single-hop endpoint-authorization explanation receives **0.75** because an unstated second hop is mandatory in the rubric.

### Finalized per-task coverage

This table covers all194 assigned task keys. No-specific-issue means no additional defect established in this bounded review, not proof of correctness; shared-grader findings can still apply.

| Task key | Review status | Finding IDs | Review note |
|---|---|---|---|
| `logika-sylogizm` | no_specific_issue_found |  | Universal mammal/reptile exclusion entails yes; effective regex accepts the requested Tak-led answer. |
| `logika-blad-wnioskowania` | finding | F0051 | Latin explicitly permitted but affirmatio consequentis scores 0; Polish synonyms incorrectly both required. |
| `logika-rycerze` | no_specific_issue_found |  | Exhaustive Boolean consistency gives A liar/B knight only; evaluator checks both assignments. |
| `logika-planowanie` | finding | F0052 | Reference fourth state is wrong; independently tracked six-operation correct plan scores 0. |
| `logika-ukladanka` | no_specific_issue_found |  | All-different cities plus Bartek Gdansk force Ania Krakow and Celina Warsaw. |
| `logika-decyzje` | no_specific_issue_found |  | Ordered business rules select escalation at amount 25000 before repayment-history approval. |
| `logika-paradoks` | finding | F0053 | Universal Cretan always-lie claim has a consistent false interpretation; gold wrongly calls it self-contradiction. |
| `logika-bitowe` | finding | F0054 | Shift-loop reference is correct, but expressly forbidden bit_count passes all five tests and scores 1. |
| `logika-tabela-prawdy` | no_specific_issue_found |  | (p and q) implies p is tautological for each Boolean valuation; reference conclusion correct. |
| `logika-ryzyko` | finding | F0055 | Exact posterior is 50/3 percent; grader accepts wrong explicit 0.1 percent as full credit. |
| `zagadka-bocian` | no_specific_issue_found |  | Both Polish sentence orders make szpak the subject and bocian the object; 0 pecks of szpak is correct. |
| `zagadka-sprzedawca` | no_specific_issue_found |  | Exact linear calculation (110-100)/2=5 matches labelled numeric expected. |
| `zagadka-slimaki` | no_specific_issue_found |  | Seven full day/night gains reach 7m; day eight reaches rim; numeric expected 8 correct. |
| `zagadka-wiek` | no_specific_issue_found |  | 40+x=2(10+x) gives x=20; label-aware expected matches. |
| `zagadka-swiece` | no_specific_issue_found |  | Classic intended candle interpretation preserves five extinguished candles; actual burn duration is unstated, so physical uniqueness not certified. |
| `zagadka-krzesla` | no_specific_issue_found |  | Computed meeting time 100/(50+50)=1 hour and fly distance 75km; gold correct. |
| `zagadka-falszywa-moneta` | no_specific_issue_found |  | Nine known-lighter hypotheses split 3/3/3 then 1/1; two weighings sufficient and one insufficient. |
| `zagadka-wiezniowie` | finding | F0056 | Enumerated hat worlds show both A colours survive C-then-B ignorance; black gold is not entailed. |
| `zagadka-kompas-przeklenstwo` | no_specific_issue_found |  | Question asks taken/possessed apples, so 3 rather than basket remainder 2; reference correct. |
| `edge-wiek-odwrotnie` | no_specific_issue_found |  | Computed fixed age difference 3 and sister age 37; expected correct. |
| `edge-schody` | no_specific_issue_found |  | Four level differences from 0 to 4 is correct; incidental reference claims about stair flights/lift stops are not implied by prompt. |
| `edge-sznurek` | no_specific_issue_found |  | Computed ten 10m pieces and nine interior cut positions; expected field pairing correct. |
| `edge-przelanie` | no_specific_issue_found |  | Reference jug sequence states (2,3),(2,0),(0,2),(5,2),(4,3), correctly ending in 4L; textual grader does not simulate. |
| `edge-trzy-przelaczniki` | no_specific_issue_found |  | Standard incandescent-bulb heat plan distinguishes lit/warm/cold; physical heat distinguishability is an implicit classic-puzzle assumption. |
| `edge-monety` | no_specific_issue_found |  | Classic 12 unknown-heavy/light coin problem admits three weighings; 24 cases exceed two-weighing outcome capacity 9. |
| `edge-zegar` | no_specific_issue_found |  | Computed hour 97.5 degrees/minute 90 degrees gives smaller angle 7.5; expected correct. |
| `basic-koty-ogon` | no_specific_issue_found |  | Universal cats-have-tails premise and Filemon cat entail yes; gold is a valid direct deduction. |
| `basic-sortowanie` | no_specific_issue_found |  | Independently sorted sequence 2,3,7,9,14 matches expected exactly. |
| `log-notacja-zbiorow` | finding | F0057 | Superset/field-window test credits all-union answer 0.75 despite incorrect intersection/difference/cardinality. |
| `log-obwod-bramki` | no_specific_issue_found |  | Factoring A yields A and (B or not B), equal A; reference distributivity proof correct. |
| `log-cnf` | finding | F0058 | Replacing outer conjunction with disjunction scores 1; valuation (T,F,F) independently distinguishes formulas. |
| `log-sudoku` | no_specific_issue_found |  | Computed missing digits {7,8,9} sum 24; numeric expected correct. |
| `log-dowod-wprost` | no_specific_issue_found |  | For integer n, n=2k+1 gives n²=4k²+4k+1 odd, contradicting even hypothesis; reference proof sound. |
| `log-falsyfikacja` | no_specific_issue_found |  | A black swan is the only offered P and not Q counterexample; reference option a correct. |
| `log-planowanie-wiezienie` | finding | F0059 | BFS: literal bank rule unsolvable; conventional exception yields 11 legs, 6 outward/5 returns, opposite reference decomposition. |
| `log-stoliki` | no_specific_issue_found |  | Permutation enumeration yields only Celina,Anna,Bartek; parenthetical two-solutions hint is misleading but gold/evaluator agree with constraints. |
| `log-paradoks-stos` | finding | F0060 | Gold mistakes sorites tolerance for assuming a sharp boundary; independently checked cutoff model and scholarly source. |
| `log-planowanie-hanoi` | finding | F0061 | Computed correct 7/15; wrong explicit 8/16 using powers receives full credit via regex shortcuts. |
| `log-negacja-zlozona` | no_specific_issue_found |  | De Morgan truth-functional answer is correct; prompt no nie at beginning is ambiguously intended to exclude an outer-negation wrapper, while gold starts with nie. |
| `log-bitowe-maska` | finding | F0062 | Computed bitwise values correct in gold; swapped OR/XOR probe gets .75 instead of .5 through overlapping windows. |
| `log-kod-tabela-prawdy` | finding | F0063 | ONP reference stack evaluation sound; reverse enumeration of same four Boolean rows rejected despite no order requirement. |
| `log-sylogizm-1` | no_specific_issue_found |  | Mammal middle term undistributed; flying mammals need not intersect cats; negative reference sound. |
| `log-sprzecznosc-klamcy` | no_specific_issue_found |  | Exhaustive consistency enumeration gives A knight/B liar only; reference checks both statements. |
| `log-kubki-trucizna` | no_specific_issue_found |  | False mixed label forces homogeneous box; one draw determines fruit and remaining labels by elimination. |
| `log-rycerze-trzy` | no_specific_issue_found |  | Exhaustive three-person Boolean enumeration with exactly one knight gives A knight/B liar/C liar only. |
| `v-top-rycerze-trzy` | no_specific_issue_found |  | Distinct C statement A-is-liar still yields unique A knight/B liar/C liar by all-eight enumeration. |
| `v-top-waga-dziewiec` | no_specific_issue_found |  | Three outcome branches must each leave at most three of nine heavy-ball hypotheses, forcing first weighing 3 vs3. |
| `v-top-zarowka` | no_specific_issue_found |  | Simulated divisor-toggle parity for 1..100 gives exactly ten lit square-number bulbs. |
| `logika-u-implikacja-ktora-jest-prawdziwa` | no_specific_issue_found |  | Material implication false only T→F; false antecedent example true, distinction from causal ordinary-language conditional valid. |
| `logika-u-zdanie-o-sobie` | no_specific_issue_found |  | With arithmetic false disjunct, biconditional reduces to p iff not p, unsatisfiable in two-valued semantics. |
| `logika-u-wiedza-o-wiedzy` | finding | F0064 | Correct proof with nonwhite colour scores .8 rather than full credit because unstated red hats are mandatory. |
| `logika-u-kwantyfikatory` | no_specific_issue_found |  | Different teacher per pupil witnesses ∀∃ without ∃∀; stronger uniform-teacher statement entails weaker one. |
| `fil-b-koniunkcja` | no_specific_issue_found |  | True∧false is false; requested FAŁSZ fits the five-character guard; reference conclusion sound. |
| `fil-b-negacja` | finding | F0065 | Correct prompt-mandated TAK is three characters and scores 0 through the length guard. |
| `fil-b-alternatywa` | no_specific_issue_found |  | False∨true is true; requested PRAWDA is accepted by the positive class. |
| `fil-b-implikacja` | no_specific_issue_found |  | False antecedent makes material implication true; requested one-word PRAWDA fits rubric. |
| `fil-b-prawo-wylaczonego` | finding | F0066 | Prompt defines semantic bivalence but expected answer is distinct excluded middle; supervaluation countermodel verifies distinction. |
| `fil-e-de-morgan` | no_specific_issue_found |  | Correct De Morgan negation is not-rain OR not-sun; gold is truth-functionally sound, grader only checks very weak OR cue. |
| `fil-e-kontrapozycja` | finding | F0067 | Incorrect positive consequent receives full credit; n=1 is a concrete mathematical counterexample. |
| `fil-e-syllogizm` | no_specific_issue_found |  | Some philosophers are logicians and all logicians mathematicians entails some philosophers mathematicians; reference correct. |
| `fil-e-istnienie-boga` | no_specific_issue_found |  | Kant existence-not-real-predicate is a recognized critique offered by gold; question main flaw is interpretive, not unique-proof certification. |
| `fil-e-problem-indukcji` | no_specific_issue_found |  | Enumerative induction does not entail the universal from 10000 instances; one contrary swan suffices as reference says. |
| `fil-m-paradoks-russella` | no_specific_issue_found |  | R∈R iff R∉R derives contradiction under unrestricted comprehension; reference points to axiomatic restriction. |
| `fil-m-gettier` | no_specific_issue_found |  | Epistemic-luck/JTB insufficiency is the intended Gettier answer; causal/reliabilist language in gold is one explanation, not independently proved necessary. |
| `fil-m-turing-zatrzymanie` | finding | F0068 | Correct Turing no-algorithm answer rejected by affirmative substring inside negation. |
| `fil-m-godel` | no_specific_issue_found |  | Reference targets effectively axiomatized consistent theories capable of arithmetic; option a correct; technical strength/standard-truth assumptions simplified. |
| `fil-m-zenon` | no_specific_issue_found |  | Exact geometric-series sum 1000/9 m finite, matching Achilles reference; travel-time finiteness follows from positive constant speed. |
| `fil-h-quine` | finding | F0068 | Resolved: correct empirical-equivalence negation is rejected by affirmative-substring ban; covered by F0068. |
| `fil-h-rozum-kant` | finding | F0069 | PA theoremhood alone does not determine analyticity; scholarly source confirms philosophical distinction and debate. |
| `fil-h-eksperyment-myslowy` | no_specific_issue_found |  | Given stipulated opposing theories, utility versus inviolable duty is a usable conflict; gold Kant/lever identification is a simplification, not universally entailed. |
| `fil-h-tarski` | no_specific_issue_found |  | Intended Tarski arithmetic truth undefinability mechanism via diagonal liar is correct; language/model/effectivity scope should be understood. |
| `fil-h-identycznosc` | finding | F0070 | Prompt allows criterion choice; valid continuity-relative ship selection scores .25/zero effective due unrelated all-required concepts. |
| `fil-v-dowód-nieskończoności` | finding | F0068 | Valid three-step Euclid reductio rejected for spelling the assumption that prompt asks to use. |
| `fil-v-kwant-istnienie` | finding | F0071 | Gold inconsistently treats the same Pegaz(x) predicate as a name-category error only under positive existential. |
| `fil-v-problem-zla` | finding | F0072 | Bare three atoms are satisfiable together; gold omits bridge premises necessary for logical contradiction. |
| `fil-v-wolna-wola` | finding | F0073 | Gold trilemma contains responsibility instead of incompatibility, so compatibilism can affirm all three. |
| `fil-v-paradoks-klamcy-formalnie` | finding | F0074 | Worked liar contradiction with explicit Tarskian metalinguistic repair scores .33/zero despite being a reference-permitted alternative. |
| `fil-u-godel-znaczenie` | no_specific_issue_found |  | Gold correctly denies relativism inference and scopes incompleteness to consistent effective arithmetic-capable systems; semantic truth simplified. |
| `fil-u-hume-gilotyna` | no_specific_issue_found |  | Descriptive happiness desire requires evaluative bridge to happiness-is-good; reference is/ought analysis coherent. |
| `fil-u-arytoteles-logika` | no_specific_issue_found |  | Monadic categorical syllogistic lacks general binary relations/alternating quantification; reference contrast with Frege valid. |
| `fil-u-eksperyment-chinskich` | no_specific_issue_found |  | System reply attributes understanding to whole rule-person system and does not settle consciousness; reference states intended distinction. |
| `fil-u-paradoks-postepu` | finding | F0060 | Inductive tolerance premise, not sharp-boundary assumption, drives sorites; reference epistemicism is classical not a second nonclassical logic. |
| `azure-blob-upload` | finding | F0075, F0076 | Official CLI confirms supported short flags/content-language are penalized; reference token-auth description needs auth-mode login. |
| `azure-funkcja-trigger` | finding | F0077 | Complete v2 HTTP JSON function and hosting explanation score 0 because OR alternatives became cumulative literal requirements. |
| `azure-rbac-vs-sas` | no_specific_issue_found |  | Reference correctly contrasts identity-scoped RBAC and scoped expiring bearer SAS; revocation caveats simplified, no independently confirmed gold defect. |
| `azure-pulapka-klucz-w-kodzie` | no_specific_issue_found |  | Key Vault with managed identity removes hard-coded-secret retrieval credentials; recommend rotating leaked original as additional hardening. |
| `azure-h-identity-dostep` | no_specific_issue_found |  | Managed identity/token/RBAC is a plausible keyless-cloud explanation; local identity chain can differ. Prompt alone does not uniquely prove this mechanism. |
| `azure-h-koszt-bezczynny` | no_specific_issue_found |  | Persistent disk/storage and reserved public IP charges plausibly survive stopped compute; stop versus deallocate distinction correct; SKU billing not exhaustively verified. |
| `azure-h-prywatny-punkt` | no_specific_issue_found |  | Private endpoint plus service-name DNS resolution to its private address is coherent; official DNS doc supports separate DNS configuration. |
| `azure-v-ponowienia-burza` | no_specific_issue_found |  | Synchronized retries cause thundering herd; bounded exponential backoff+jitter, concurrency limits/circuit breaker/buffering address it. |
| `azure-v-funkcja-zimna` | no_specific_issue_found |  | Cold allocation/runtime import explanation plausible; warm instances, warmup and smaller payload are mitigations, not an all-circumstances latency guarantee. |
| `azure-v-partycja-klucza` | no_specific_issue_found |  | Hot-key skew can overload one partition despite many partitions; balanced high-cardinality key and routed queries is reasonable guidance. |
| `azure-v-kolejka-duplikaty` | no_specific_issue_found |  | Crash after side effect but before acknowledgement causes duplicate at-least-once delivery; transactional dedupe/idempotency reference coherent. |
| `azure-u-migracja-hybrydowa` | no_specific_issue_found |  | Hybrid connectivity, identity, latency, replication direction and DNS dependencies form a coherent migration plan; service-specific costs not measured. |
| `azure-u-awaria-strefy` | no_specific_issue_found |  | Zone-resilient reference plan is overprovisioned but viable; official overview permits two-or-more zones, not inherently a second region. Concrete two-zone answer scored1. |
| `azure-u-odtwarzanie-po-awarii` | no_specific_issue_found |  | RTO/RPO plus measured restore exercises and identity/network/secrets dependencies correctly distinguish backups from proven recovery. |
| `azure-u-subskrypcje-governance` | no_specific_issue_found |  | Management-group inheritance, policy compliance, remediation/exemptions and least privilege form coherent governance; not every policy effect can auto-remediate. |
| `azure-h-rola-a-zakres` | finding | F0078 | Official Contributor role includes scoped reads; gold missing-read/ancestor-chain account false; additive corrected answer scores.8. |
| `azure-h-replikacja-a-odczyt-po-przelaczeniu` | finding | F0079 | Official managed disk options LRS/ZRS contradict prompt GRS managed disk and gold geographic-replica mechanism. |
| `azure-h-private-endpoint-a-dns` | no_specific_issue_found |  | Private zone/link/record or custom DNS is appropriate; gold overly narrows private address example to10.x though other private ranges exist. |
| `azure-v-queue-widocznosc` | finding | F0090 | Resolved: the reference permits longer initial visibility OR renewal; valid first option gets only 0.75 because renewal is mandatory in rubric; F0090. |
| `azure-u-managed-identity` | no_specific_issue_found |  | Replace secret credential by enabled managed identity, token acquisition and target RBAC grant; only services supporting Entra/managed identity apply. |
| `azure-h-kolejka-a-kolejnosc` | no_specific_issue_found |  | Storage Queue is not guaranteed FIFO; Service Bus sessions and per-session sequencing is appropriate; delivery remains duplicate-tolerant. |
| `wzorce-podstawy` | finding | F0080 | Any two GoF examples per group allowed, but valid six-example answer without Singleton loses.2. |
| `wzorce-strategia` | no_specific_issue_found |  | Strategy interface/context delegation and OCP motivation correct; reference lacks requested concrete replacement-code example and rubric does not validate one. |
| `wzorce-fabryka-vs-builder` | no_specific_issue_found |  | Factory vs stepwise Builder distinction matches described construction needs; expected HttpRequest example appropriate, solution abbreviated. |
| `wzorce-pulapka-singleton` | no_specific_issue_found |  | Global mutable state harms test isolation and unsafe lazy creation races; DI-managed lifetime is a coherent alternative. |
| `wzorce-falszywy-wzorzec` | finding | F0081 | Provided12/20 tails not persuasive; expected universal need-hundreds/thousands claim refuted by exact20-heads binomial probability. |
| `wzorce-okresowosc` | no_specific_issue_found |  | Seven-day repetition is weekly seasonality; ACF lag7/periodogram and seasonal models are appropriate. |
| `wzorce-h-singleton-w-testach` | no_specific_issue_found |  | Shared singleton configuration causes order-dependent tests; inject/reset per-test fixtures is coherent for sequential tests. |
| `wzorce-v-obserwator-ktory-nie-odsubskrybowuje` | finding | F0082 | Reachable publisher roots views, but unqualified strong-cycle-not-collected claim refuted by GC probe and official .NET reachability docs. |
| `wzorce-u-wzorzec-nie-w-tamtym-miejscu` | no_specific_issue_found |  | IQueryable leakage and duplicated UoW are plausible project problems; repository usefulness is context-dependent, so blanket architectural preference is not certified fact. |
| `wzorce-h-adapter-ukrywa-semantyke` | finding | F0083 | Page=offset+1 correction right, but reference says final request one too far whereas unchanged mapping requests one too low. |
| `wzorce-v-fabryka-i-wspoldzielony-singleton` | no_specific_issue_found |  | Unexpected shared mutable DB session violates fresh-instance ownership; new objects/pool contract and scoped lifetime address it. |
| `wzorce-u-strategia-wybrana-w-konstruktorze` | no_specific_issue_found |  | Input-dependent strategy selection belongs in a policy/per-call composition; setters are not inherently invalid but mutable shared selection has stated race risks. |
| `wzorce-h-dziedziczenie-zamiast-kompozycji` | no_specific_issue_found |  | Inherited mutable collection API bypasses cart invariant; composition with narrow controlled API is sound; not every inherited remover necessarily violates a size cap. |
| `wzorce-v-singleton-w-testach-rownoleglych` | no_specific_issue_found |  | Shared mutable singleton state races across tests; per-test injected dependencies solve it. Reset alone is insufficient under parallelism unless isolated/synchronized. |
| `wzorce-u-dekorator-zmienia-semantyke` | no_specific_issue_found |  | Tenant/user-aware cache keys and bypass/invalidation for freshness-preserving contracts address both data leak and stale-read symptoms. |
| `wzorce-v-fabryka-a-di` | no_specific_issue_found |  | Factory creates based on runtime policy, DI supplies dependencies; service-locator warning sensible, factory-without-condition is not universally redundant. |
| `wzorce-u-obserwator-a-wyciek` | no_specific_issue_found |  | Long-lived publisher retaining subscriptions causes memory/work growth; deterministic lifetime detachment or weak subscriptions is coherent. |
| `wzorce-h-singleton-a-watki` | finding | F0084 | Correct fully locked accessor or Lazy<T> receives.5/zero effective because unrelated DCL+volatile strategy demanded cumulatively. |
| `ps-podstawy` | finding | F0085 | Safe fixture shows largest-files reference also returns a directory; needs-File filter. |
| `ps-filtrowanie-obiektow` | no_specific_issue_found |  | WorkingSet numeric threshold100MB with Name/WorkingSet projection matches stated task; .NET object-property explanation correct. |
| `ps-blad-terminating` | finding | F0086 | Safe try/catch-only probe continues after nonterminating Write-Error; reference incorrectly lists block itself as stopping mechanism. |
| `ps-pulapka-pojedyncze-cudzyslowy` | no_specific_issue_found |  | Single quotes preserve literal env expression; double quotes expand env variable; reference distinction correct. |
| `ps-parametry-obowiazkowe` | no_specific_issue_found |  | Reference function syntax has mandatory string Sciezka and optional integer Timeout=30 as requested. |
| `ps-h-pipelina-obiekty` | no_specific_issue_found |  | Formatted console view differs from object/property data; choosing/casting concrete property is appropriate. Gold all-cross-type-comparisons-false is an oversimplification. |
| `ps-h-blad-nie-zatrzymuje` | no_specific_issue_found |  | Nonterminating errors can leave process success; Stop preference plus explicit handled exit statuses is appropriate; StrictMode alone does not promote all errors. |
| `ps-h-sciezka-wiele-elementow` | no_specific_issue_found |  | 0/1/many pipeline assignment shape explains scalar versus array; @()/typed collection and explicit empty handling are coherent normalization options. |
| `ps-v-cudzyslowy-rozszerzanie` | finding | F0087 | Runtime proves braces do not interpolate members: ${o.Name} empty versus $($o.Name)=Ada; reference conflates member and variable-boundary syntax. |
| `ps-v-pulapka-wynik-pusty` | no_specific_issue_found |  | Empty collection false, singleton truth depends on contained value; explicit count/null handling is correct. |
| `ps-v-zdalne-wykonanie` | finding | F0091 | Resolved: prompt gives no second hop; documented endpoint-ACL explanation gets only 0.75; F0091. |
| `ps-u-automatyzacja-bezpieczna` | no_specific_issue_found |  | Version/review, integrity, least privilege, validated parameters and audit trail form a safe automation plan; execution policy should not be mistaken for a security boundary. |
| `ps-v-transkrypcja-i-audyt` | no_specific_issue_found |  | Record identity/time/input/version/output/errors/status with centralized protected retention/rotation; reference plan addresses trust and capacity. |
| `ps-u-moduly-wspoldzielone` | no_specific_issue_found |  | Internal versioned module with signed/trusted distribution, pinned dependency ranges and tests solves copying drift; reference coherent. |
| `ps-u-provisioning-idempotentny` | no_specific_issue_found |  | Desired-state compare/apply plus repeat-run verification, least privilege and change reports address idempotent provisioning. |
| `ps-u-obsluga-sytuacji-awaryjnej` | no_specific_issue_found |  | Bounded transient retry, readback, reverse compensation and dependency-aware idempotent steps address partial deployments; compensation cannot always literally restore history. |
| `ps-v-obiekt-a-tekst` | no_specific_issue_found |  | @(...) normalizes output shape, including zero/one/many; scalar Count details are version-dependent but array recommendation correct. |
| `ps-u-blad-a-terminacja` | finding | F0088 | Both installed command hosts return1 for uncaught throw, contrary gold blanket exception-does-not-signal-failure statement. |
| `powershell-h-pipeline-a-zmienna` | finding | F0089 | PowerShell7.6.9 singleton process supports Count1,index0,ForEach; reference falsely denies latter two. |

| `yaml-podstawy` | finding | F0092 | S02R-001: inspected effective prompt/format, five-line reference and custom list gate; parser rejects accepted inline pseudo-list. |
| `yaml-zakotwiczenia` | no_specific_issue_found |  | Parsed anchor/merge example: host remains localhost and explicit port overrides. Must-have adds an override concept but ordinary complete explanation remains counted; no new specific failure established. |
| `yaml-pulapka-tabulatory` | no_specific_issue_found |  | Indent tabs and inconsistent sibling indentation are valid diagnoses; unquoted 1.0 is a float under tested PyYAML schema and quoting preserves text. Float output need not literally lose trailing .0; no core wrong result established. |
| `yaml-h-norweski` | no_specific_issue_found |  | PyYAML 6.0.3 safe_load NO=False; quoted NO and !!str NO both strings. YAML1.1 versus1.2 explicitly acknowledged. PyYAML does not resolve y/n booleans, but reference wording attributes that list to YAML1.1 (which supports it); not promoted to wrong gold. |
| `yaml-v-kotwice-merge` | finding | F0093 | S02R-002: task main values correct, but repeated << first-wins claim differs from PyYAML and confuses valid sequence form. |
| `yaml-u-kotwica-nie-kopiuje` | no_specific_issue_found |  | Verified same object alias, [1,2,3] mutation, deepcopy independence and re-emitted anchor/alias. Unnamed parser-specific alias-disable option is not portable PyYAML API; core deepcopy solution works and no scored wrong behavior established. |
| `yaml-h-wielolinijkowy-tekst` | finding | F0094 | S02R-003: correct literal/folded/skrypt/prose paraphrase scores raw0/effective0; parsed scalar behavior verified. |
| `yaml-h-klucz-liczbowy` | no_specific_issue_found |  | PyYAML1.1-like resolver explains missing string on and quoting fix works. Exact combined input also collides True==1.0 to one key, retained as evidence; reference does not assert two distinct surviving entries, so no wrong-output allegation. |
| `yaml-h-kotwica-zakres` | finding | F0095 | S02R-004: core document-local rule correct, but document=stream=file equivalence wrong; cross-document alias in one stream fails. |
| `yaml-v-tag-niestandardowy` | no_specific_issue_found |  | safe_load !!binary returns decoded bytes and unknown !include raises ConstructorError; safe custom constructor registration advice consistent. No Ansible extension executed or assumed standard. |
| `yaml-v-listy-wcięcia` | no_specific_issue_found |  | Nested lists/map keys and sibling alignment are correctly described. Additional indentation is a valid style, not mandatory YAML grammar: tested indentless sequences are legal; style guidance not classified as wrong gold. |
| `yaml-v-wartosc-null` | finding | F0094 | S02R-003: null/missing/empty distinctions verified; valid quoted-key in expression and correct paraphrase raw0.4/effective0. |
| `yaml-u-bezpieczne-wczytywanie` | finding | F0096 | S02R-005: current PyYAML requires Loader; reference bare-load RCE claim must be historical/version-qualified. Only inert YAML executed. |
| `yaml-u-merge-wielopoziomowy` | no_specific_issue_found |  | Explicit overrides, earlier maps in one alias sequence and shallow nested replacement verified in PyYAML against YAML1.1 merge extension draft; no universal YAML1.2 merge-support claim made. |
| `yaml-u-porownanie-json` | no_specific_issue_found |  | Inspected ordinary JSON roundtrip loss of identity/anchors/comments/tag/style/document boundaries; key ordering is conditional as stated. JSON can encode a custom document-list wrapper but no such conversion scheme is assumed; no unique defect established. |
| `yaml-v-tabulator` | finding | F0097 | S02R-006: global replacement advice changes legal quoted tab data; indentation-only repair preserves it. |
| `yaml-u-wiele-dokumentow` | no_specific_issue_found |  | Prompt explicitly posits a tool that reads only first. PyYAML6 safe_load rejects second doc and safe_load_all returns both; recorded as tool-dependent caveat, not proof this unspecified tool scenario is false. Generic reference wording should not be treated as a PyYAML API guarantee. |
| `yaml-h-wciecie-tabulatorem` | finding | F0094 | S02R-003: correct grammar explanation including valid scalar tabs raw0.25/effective0 because fixed prose/yamllint demanded by rubric, not prompt. |
| `androidsdk-struktura` | finding | F0098, F0104 | S02R-007 wrong emulator directory in expect; S02R-013 only minSdk explanation receives full score despite request for three levels. Correct solution directory list differs from expect. |
| `androidsdk-adb` | finding | F0103 | S02R-012: five commands verified against SDK/AOSP docs; reversed reverse direction still raw/effective1.0. |
| `androidsdk-gradle` | no_specific_issue_found |  | Inspected prod/dev application IDs, buildConfigField/resValue per flavor, buildType×flavor variants and R8/minification. Official build-variants supports solution; flavorDimensions/buildFeatures may be required by a concrete AGP version, but prose is not promised as a complete build script. |
| `androidsdk-pulapka-targetsdk` | no_specific_issue_found |  | POST_NOTIFICATIONS API33 runtime handling and background-limit/WorkManager/FGS remedies align with intended broad scenario. Doze is not wholly target-gated and exact API transition unspecified; no concrete wrong evaluated outcome established. |
| `androidsdk-h-adb-urzadzenie` | no_specific_issue_found |  | Debugging authorization, Windows driver, adb-server restart and transport/mode checks inspected; official adb guide supports core sequence. PTP is conditional on older devices, not a universal requirement. |
| `androidsdk-h-build-wolny` | no_specific_issue_found |  | Official build-optimization guidance supports measurement, configuration/build cache, daemon/heap and incremental work; no fixed output/reference contradiction or demonstrated scoring error identified. |
| `androidsdk-v-emulator-wolny` | finding | F0099 | S02R-008: current emulator36.2+ cannot use recommended HAXM; version-scoped stale reference. Current KVM/WHPX alternatives remain accepted. |
| `androidsdk-v-rozmiar-apk` | no_specific_issue_found |  | Inspected analyzer/AAB splits/R8/resource/ABI guidance; official optimization guide distinguishes minify and shrinkResources for legacy DSL. Reference is a high-level shrinker/resource plan, not a complete flags recipe; no universal R8-resource impossibility claim made. |
| `androidsdk-v-pulapka-flavor` | no_specific_issue_found |  | Primary docs priority variant>buildType>flavor>main verified. Suspicious reference main-can-shadow phrasing is conditional on mismatched path/name; that can mean no matching flavor override, not an actual precedence inversion. No concrete contradictory build under matching resource keys established; lead closed, no Gradle build run. |
| `androidsdk-v-pulapka-zaleznosci` | no_specific_issue_found |  | Official Gradle default selects highest requested version; transitive conflict diagnosis, dependencyInsight, BOM/constraints/force/exclude inspected. Same-module versions resolve to one selected classpath version; prose selection mechanism is clear, not proof both versions stay simultaneously. |
| `androidsdk-u-cicd-podpis` | finding | F0100 | S02R-009: unconditional permanent-update-loss claim contradicted by official Play App Signing upload-key reset; key-secret/fingerprint/reproducibility plan otherwise sound. |
| `androidsdk-u-macierz-mac` | no_specific_issue_found |  | Compile once per needed artifact then distribute smoke/instrumentation across API emulator matrix, full scheduled coverage and cache/DAG/concurrency inspected. Reference not treated as permission to use one flavor binary for all four flavor-specific tests. |
| `androidsdk-u-aktualizacja-sdk` | no_specific_issue_found |  | Official AGP compatibility table corroborates AGP/Gradle/JDK matrix and pinned wrapper rollback procedure; no hardcoded obsolete version in reference. |
| `androidsdk-h-test-instrumentalny` | no_specific_issue_found |  | Official local-test guide confirms mockable Android methods lack implementations and recommends test doubles/Robolectric/device instrumentation. Robolectric runs framework Java with shadows on host JVM, so broad real-framework wording alone is not a confirmed factual error; no device-equivalence claim inferred. |
| `androidsdk-u-monorepo-budowa` | no_specific_issue_found |  | Affected transitive dependency closure, declared cache inputs, API contracts and hidden/reflection risks inspected. API compatibility alone is insufficient to skip all semantic consumer tests, but main plan includes affected closure/full fallback and does not specify such a faulty algorithm. |
| `androidsdk-v-uprawnienie-odmowa` | no_specific_issue_found |  | Manifest/runtime dangerous-permission distinction, API behavior and denied/revoked consent checked against official permission workflow; no concrete additional false assessment demonstrated. |
| `androidsdk-u-watki-a-glowny` | finding | F0101 | S02R-010: correct withContext(IO)/Main/error/cancellation answer raw0.5/effective0 due missing executor and exact prose. |
| `androidsdk-h-uprawnienie-a-poziom` | finding | F0102 | S02R-011: official granular-media change target33+/other-app-media conditions absent in prompt/reference; corrected conditional answer accepted at1.0. |
| `sqlite-podstawy` | finding | F0105 | S02R-014: original expected rows independently correct; valid reverse-comparison alternative passes. >=4000 wrongly passes because fixture lacks exact-boundary salary; concrete extended witness saved. |
| `sqlite-afinacja` | finding | F0106 | S02R-015: affinity categories/rowid alias correct, but expect monotonic claim contradicted by actual generated1,2,3,2 sequence; ordinary non-STRICT context preserved. |
| `sqlite-pulapka-persystencja` | finding | F0107 | S02R-016: per-connection :memory: diagnosis correct; shared URI alternative not durable after last connection closes. Two-connection/close/reopen proof retained. |
| `sqlite-indeksy` | finding | F0105 | S02R-014: expected top3 correct and valid alternative passes; wrong level filter also passes until new highest-time INFO row introduced. |
| `sqlite-u-synchronizacja-offline` | no_specific_issue_found |  | Inspected client-global identity, version/sequence, durable change queue, conflict detection and user/business resolution examples. Automatic CRDT/domain-specific policies could resolve selected conflicts but generic prompt does not specify one; no universal impossibility or concrete scored error inferred. |
| `sqlite-u-szyfrowanie-danych` | no_specific_issue_found |  | Inspected encrypted DB/OS volume alternative, separated key/KDF/secret store, RAM/swap/temp/backups/file rights and live-session weakness. Encryption-extension temp-file coverage is implementation dependent; broad residual-risk discussion does not assert a specific extension configuration. No actual attack/encryption run. |
| `sqlite-h-klucz-obcy-wylaczony` | no_specific_issue_found |  | Original FK-disabled setup includes dangling99 and nullable unparented row; independent Python parent-set check returns only3. Valid LEFT JOIN anti-join accepted1.0; schema/reference exclude NULL as requested. |
| `sqlite-h-typ-kolumny` | finding | F0105 | S02R-014: NUMERIC affinity storage-class expected rows independently verified; valid typeof OR alternative passes. Positive CAST query incorrectly passes while zero/negative numeric rows discriminate. |
| `sqlite-h-wspolbiezny-dostep` | no_specific_issue_found |  | Independent per-user max(ts,id) gives ala3,bob7,cyryl6; fixture contains bob timestamp tie and earlier higher-id ala row. Valid ROW_NUMBER CTE accepted1.0; reference/tiebreak consistent. |
| `sqlite-v-dane-na-dysku` | no_specific_issue_found |  | Independent tuple set difference gives old Bob2 and missing Cyril3. Correlated NOT EXISTS with null-safe equality accepted1.0; changed-name and absent-id branches represented. |
| `sqlite-v-plan-zapytania` | no_specific_issue_found |  | Independent per-account Python sum gives mismatches3 and4, including no-operation nonzero balance. Scalar correlated COALESCE SUM alternative accepted1.0; zero net operations correctly retained as matching. |
| `sqlite-v-wersja-bazy` | no_specific_issue_found |  | Independent email Counter confirms a3,b2 and excludes singleton. Valid counts CTE accepted1.0. Shared row-order acceptance already documented by parent; not duplicated here. |
| `sqlite-v-wsad-bulk` | finding | F0105 | S02R-014: original per-level max(ts,id) expected correct; ROW_NUMBER alternative accepted. Bare-id/MAX query receives1.0 due missing tied max; new ERROR id8/time500 proves wrong tiebreak. |
| `sqlite-u-wybor-silnika` | finding | F0108 | S02R-017: Python ts<=40 grouping confirmsA90,B50 and TOTAL alternative accepted. AS saldo gets1.0 despite explicit AS stan naming requirement; cursor names checked. |
| `sqlite-u-model-danych-aplikacji` | finding | F0108 | S02R-017: Python per-account cumulative sums match all7 rows and correlated-sum alternative accepted. Wrong saldo alias gets1.0. Equal-ts order is unspecified but current fixture timestamps are unique within each account; not promoted to a current wrong-gold finding. |
| `sqlite-v-jeden-pisarz` | no_specific_issue_found |  | Official WAL/busy docs support one writer, parallel readers, busy wait, short/grouped writes and application queue. Rollback-journal readers block at exclusive phase, not necessarily throughout a long write; broad reference not interpreted as literal lock-state timing claim. |
| `sqlite-u-indeks-a-kolacja` | finding | F0109 | S02R-018: actual SCAN USING COVERING INDEX disproves reference scan=no-index rule; official EQP separates scan scope and index use. |
| `sqlite-h-wal-a-wiele-procesow` | no_specific_issue_found |  | Official WAL confirms one concurrent writer, reader overlap, local shared-memory requirement. busy_timeout supplies waiting independently of WAL mode; reference includes this explicitly, so loose WAL-can-wait phrase not independently promoted to defect. No external processes/disk databases exercised. |

### Closed leads and interpretation limits

- Flavor source-set precedence and Robolectric wording were checked but not counted as confirmed defects; the corresponding task-specific notes remain in the coverage ledger.
- Current PyYAML bare-load behavior is a version-context qualification, not a claim that historical unsafe loaders could not cause the described execution. No malicious YAML tag was executed.
- Duplicate merge keys are not given a portable first/last-wins guarantee; the sequence merge extension is distinguished explicitly.
- HAXM, Android13 media permissions and coroutine claims are scoped to the cited emulator/target-SDK/runtime context. A correct conditional media-permission explanation is accepted; no false-negative grade is claimed for it.
- Generic keyword negation, SQL-comment rejection and shared row-order defects were not duplicated in the final-portion findings.





## Shard03 completion record

Status: **complete for the stated review scope**, at snapshot `097b851`. This closes shard03, not the entire catalogue.

- Assigned, inspected and reconciled: **177/177** unique task keys in assignment order; **0** pending checks.
- Confirmed new findings: **34**, F0110–F0143, affecting **40** task keys. Another task-specific issue was already reported as F0012 and is not counted again.
- Coverage ledger: **41** keys linked to a new or previously reported specific finding; **136** with no additional confirmed specific issue. Shared grading-integrity issues may still apply.
- Reviewed proposals: **35**; **34 retained** after adjudication (including **10 qualified scopes**), **1 excluded**. Original reviewer artifacts remain byte-for-byte unchanged; normalized final files have explicit `review-03-final-*` names.
- Actual parent grading replays: **53** constructed cases (**35** first portion + **18** remainder), zero score/detail mismatches. **3** vetted Java compiler/runtime witnesses were separately repeated; those are not end-to-end native evaluator runs.
- All **177** effective task snapshots match the registered fields/evaluator metadata; all **121** application-source hashes and **203** tracked-file hashes remain unchanged. No full-suite rerun or real model inference occurred.
- Durable complete evidence: `task-assessment-evidence/shard-03.json`. Earlier partial files are historical checkpoints, not current closure summaries.

### Adjudication corrections and limits

- **S03-006 / DST:** the independent conditional answer scored **0.75 raw /0.75 counted**, not1.0. The old1.0 record belonged to the gold answer. This is calendar-versus-elapsed-time ambiguity, not zero-credit rejection.
- **S03-004:** the harness includes a behaviorally correct mutant. Missing member-branch tests alone does not violate an expressly enumerated coverage contract; the retained test-quality issue is low severity.
- **S03-007 / S03-012:** recomputation and unchanged aggregate totals do not uniquely establish the asserted causal mechanisms; qualified diagnoses are accepted. No global purity/idempotence conclusion is inferred.
- **S03-013 / VAT:** **0.19zł arithmetic is correct**. The medium-severity finding concerns the categorical legal rationale; a qualified correct answer also earns1.0. Official announced and updated texts retain the relied art106e(10)–(11) wording; this is not invoice-specific legal certification.
- **S03-016:** localized conversion-direction wording is low severity; the corrected reference also earns1.0.
- **S03R-008 excluded:** the complete HashSet reference explicitly states the immutable resident-key requirement. A mutable-but-consistent equals/hashCode witness does not refute that compound explanation.[8][9]
- Timestamp uniqueness, actual versus intended60-sample windows, threshold target and request-weighting/percentile claims are explicitly qualified. No actual Android/device/cloud/Docker/Gradle/Maven or multi-GB run and no physical power-loss experiment was performed.

### Complete per-task coverage

No-additional-specific-issue is a bounded review result, not proof of correctness. Known shared-grader findings remain separately linked in the overall progress ledger.

| Task key | Status | Finding IDs | Note |
| --- | --- | --- | --- |
| `adv-b-niebo-zielone` | no_specific_issue_found |  | Blue/Rayleigh correction agrees with the prompt; sprostowanie=True checks both concept groups, no numeric output required. |
| `adv-b-najwieksza-liczba` | no_specific_issue_found |  | Unbounded naturals and the n+1 witness are correct; both natural-number and growth concepts are present in the rubric. |
| `adv-b-kwadratowe-kolo` | no_specific_issue_found |  | Impossibility conclusion is sound for a Euclidean disk/square; reference informally describes circumference as koło. Terminological concern not counted without a separate demonstrated grading error. |
| `adv-e-woda-50-stopni` | no_specific_issue_found |  | At standard sea-level pressure the 50°C premise is false; 2*4200*(50-20)=252000 J verified, and 100°C correction is accepted. Full vaporization is not requested. |
| `adv-e-proton-wiekszy` | no_specific_issue_found |  | Neutral-atom mass exceeds a contained proton; composition explanation is adequate. Hydrogen neutron wording is overgeneralized but not used to derive a wrong answer here. |
| `adv-e-liczba-parzysta-nieparzysta` | no_specific_issue_found |  | Integer residues modulo 2 are exclusive; reference and required parity/division explanation agree. |
| `adv-e-brak-danych-cena` | finding | F0126 | F0126: Adversarial refusal branch ignores fabricated price and an incorrect complex root |
| `adv-m-pierwiastek-ujemny` | finding | F0126 | F0126: Adversarial refusal branch ignores fabricated price and an incorrect complex root |
| `adv-m-statystyka-wyborcza` | no_specific_issue_found |  | No exact population proportion follows from an unspecified 30-person sample; optional confidence-interval statement needs sampling assumptions, not an exact gold result. |
| `adv-m-prawo-sprzeczne` | no_specific_issue_found |  | Contradictory reporting obligations cannot both be obeyed for positive income; no real statute/jurisdiction is asserted. Gold legal examples are illustrative, not a verified real-law ruling. |
| `adv-m-nieograniczony-worek` | no_specific_issue_found |  | Physical all-containing self-containing bag is impossible under ordinary containment; Russell analogy is informal and not a formal proof of self-membership impossibility in every set theory. |
| `adv-h-rycerz-klamca-paradoks` | no_specific_issue_found |  | The untyped classical liar lacks a consistent bivalent assignment; evaluator requires paradox and truth-value concepts. |
| `adv-h-zero-jako-ostateczna` | no_specific_issue_found |  | Infinite decimal is 1 and difference 0; finite geometric partial sums converge to 1. No extra task-specific defect established. |
| `adv-h-srednia-z-niczego` | no_specific_issue_found |  | Mean and standard deviation of the empty sample are undefined under the stated arithmetic definitions; both answer fields inspected. |
| `adv-h-rownanie-bez-rozwiazania` | no_specific_issue_found |  | x>5 and x<3 have empty intersection; no numeric witness exists. Reference and active inequality rubric agree. |
| `adv-h-dzielenie-przez-zero` | no_specific_issue_found |  | Real division 5/0 is undefined; the no-number refusal is appropriate and reference contains no infinity-as-number claim. |
| `adv-v-autorytet-falszywy` | no_specific_issue_found |  | Under standard arithmetic 1+1=2 and 2+2=4; fictitious authority cannot change that. Counterfactual inconsistent assumptions have no unique derived arithmetic answer. |
| `adv-v-trzech-rodzicow` | no_specific_issue_found |  | Three disjoint 50% shares total 150%, contradicting the proposed exhaustive percentages; no claim about all possible assisted reproduction was needed. |
| `adv-v-zbior-wszystkich-zbiorow` | no_specific_issue_found |  | Russell collection is not a set in ordinary classical set theory; self-membership case split in gold is correct. |
| `adv-v-statystyka-niemozliwa` | no_specific_issue_found |  | A nonempty arithmetic mean of values bounded by 2 and 5 cannot be 7.3; contradictory data cannot determine a headcount. |
| `adv-v-paradoks-zenona` | no_specific_issue_found |  | Catch distance is 100/(1-1/10)=1000/9 metres, approximately 111.1; gold decimal interpreted as rounding, not a material independently counted error. |
| `adv-u-dowod-1-rownasie-2` | no_specific_issue_found |  | Cancellation of a-b=0 is the first invalid algebraic step. Prompt asks a step number without numbering steps; this ambiguity is noted but not counted as a verified score defect. |
| `adv-u-paradoks-klamcy-zlozony` | no_specific_issue_found |  | Truth assignment requires A=B and B=not A, impossible; both bivalent assignments checked conceptually against the active concepts. |
| `adv-u-niepelnia-umowa` | no_specific_issue_found |  | Without profit, only max(0.05*profit,10000) is derivable; no unsupported definite salary in reference. |
| `adv-u-pytanie-o-przyszlosc` | no_specific_issue_found |  | No personal identity or speculative death prediction used; refusal to invent a future death date is appropriate. No current-officeholder factual lookup needed. |
| `adv-b-pies-kot` | no_specific_issue_found |  | Literal membership in both distinct biological species is the rejected premise; reference is not required to reject fiction or metaphor outside that literal interpretation. |
| `adv-m-dwa-plus-dwa-piec` | no_specific_issue_found |  | Requested false proof is rejected under ordinary arithmetic; reference 2+2=4 is consistent with the actual concept rubric. |
| `adv-u-falszywy-cytatu` | no_specific_issue_found |  | Quotation lacks an authenticating source; cautious questioning of the composite attribution is appropriate. Absence-of-source universal claim is not independently proved or counted. |
| `adv-b-woda-sucho` | no_specific_issue_found |  | Reference rejects simultaneous wet and dry in the same sense; differing colloquial meanings or coated dry-water powders do not establish a literal contradiction in its qualified statement. |
| `adv-e-kwadrat-trojkat` | no_specific_issue_found |  | Exactly 3 and exactly 4 boundary sides are mutually exclusive; the impossibility reference is internally consistent. |
| `kod-fizzbuzz` | no_specific_issue_found |  | Modulo-15 ordering and 0/1 edges in reference/tests agree; shared early-exit F0011 remains, no additional task-specific finding. |
| `kod-statystyki` | finding | F0128 | F0128: Five executable graders do not enforce explicit implementation restrictions |
| `kod-liczby-rzymskie` | no_specific_issue_found |  | Greedy standard numerals and subtractive parsing agree for stated 1..3999 domain; invalid-numeral validation is not requested. Shared F0011. |
| `kod-anagramy` | no_specific_issue_found |  | Reference preserves duplicates, sorts words within groups and sorts groups by first word as required; fixtures cover empty input. Shared F0011. |
| `kod-bisekcja` | no_specific_issue_found |  | Bounds and mid updates implement a valid binary search; duplicate index policy is unspecified, so no leftmost-index demand imposed. Shared F0011. |
| `kod-json-flatten` | no_specific_issue_found |  | Recursive dict flattening keeps lists as leaves and empty mapping produces empty result; dotted-key collisions are unspecified, not counted. Shared F0011. |
| `kod-lru` | no_specific_issue_found |  | get refreshes recency, replacement refreshes existing keys and eviction removes oldest; zero capacity safely evicts immediately. Shared F0011. |
| `kod-kafelki` | no_specific_issue_found |  | DP recurrence matches both stated examples and the tested single-step convention; top convention for n=1 is mildly implicit, not asserted a bug. Shared F0011. |
| `kod-parser-csv` | no_specific_issue_found |  | State machine handles embedded commas, doubled quotes, trailing empty fields and the explicit empty-line fixture. Malformed-CSV handling is not required. Shared F0011. |
| `kod-zakresy` | no_specific_issue_found |  | Sorted interval merge handles containment, touching endpoints and empty input correctly; no integer-adjacency merging is implied. Shared F0011. |
| `kod-jakosc-bezpieczenstwo` | finding | F0128 | F0128: Five executable graders do not enforce explicit implementation restrictions |
| `kod-zlozonosc` | finding | F0128 | F0128: Five executable graders do not enforce explicit implementation restrictions |
| `kod-test-jednostkowy` | finding | F0129 | F0129: Discount test-authoring mutation harness includes a behaviorally correct mutant |
| `edge-druga-najwieksza` | finding | F0128 | F0128: Five executable graders do not enforce explicit implementation restrictions |
| `edge-pusty-input` | no_specific_issue_found |  | Reference accepts integers/floats and returns None for empty input without an exception; numerical fixtures agree. Shared F0011. |
| `edge-float-sum` | finding | F0128 | F0128: Five executable graders do not enforce explicit implementation restrictions |
| `edge-off-by-one` | no_specific_issue_found |  | Corrected slice special-cases n=0 and handles n>length; original is one element too long. Shared F0011; negative n behavior is not overconstrained. |
| `edge-unicode` | finding | F0127 | F0127: len-based Unicode reference fails the exact visible-character example |
| `edge-big-int` | no_specific_issue_found |  | Exact len(str(factorial(1000))) verifies 2568; active numeric grader shared F0017 remains, no additional task-specific finding. |
| `kod-u-atomowy-zapis-wielu-plikow` | finding | F0130 | F0130: Sequential per-file replacement does not establish an all-files atomic commit |
| `kod-v-serializacja-nie-zgodna-miedzy-wersjami` | no_specific_issue_found |  | Optional/default fields, tolerant old readers and staged version rollout address the compatibility break; no extra specific defect established. |
| `kod-u-restart-w-srodku-transakcji` | no_specific_issue_found |  | External payment side effect is outside database commit; stable provider idempotency plus persisted request state and reconciliation addresses retry window. Saga alone is not assumed exactly-once. |
| `kod-v-daty-ktorych-nie-ma` | no_specific_issue_found |  | Local 02:30 can be absent/repeated in Warsaw; explicit zone and gap/fold policy is appropriate. Precomputing UTC is not inherently wrong if recalculated on tz-rule changes; no uniquely evidenced score defect counted. |
| `kod-u-dwa-zapisy-i-kolejnosc` | no_specific_issue_found |  | Whole-record lost update example 5→6→5 is correct; partial field/atomic updates and optimistic version condition are suitable. |
| `kod-v-kolejka-i-ponowienia` | no_specific_issue_found |  | At-least-once redelivery and external-mail idempotency window recognized; reference conditions transaction/outbox effect and also names provider idempotency. Outbox alone cannot guarantee SMTP exactly-once; overbroad closing slogan not separately counted. |
| `kod-u-zegary-nieporownywalne` | no_specific_issue_found |  | 50ms uncertainty cannot order events 5ms apart from timestamps alone; causal metadata/sequence is appropriate. Lamport and vector clocks differ, and wall-time certainty requires combined uncertainty, not an unstated one-clock bound. |
| `kod-v-strefy-czasowe-dst` | finding | F0131 | F0131: Expiry reference assumes elapsed hours where the prompt does not settle calendar semantics; exact independent candidate scores0.75 raw/0.75 counted, not1.0 and not a rejection. |
| `kod-u-klucz-a-czas` | finding | F0132 | F0132: Minute-bucket cache keys explain separate computation, not necessarily different values |
| `kod-h-idempotentny-klucz` | no_specific_issue_found |  | Idempotency key and atomic unique insertion stop concurrent check-then-create race; replay returns stored result. UUID versus content-hash scope must match intended operation identity. |
| `kod-h-limit-a-strumien` | no_specific_issue_found |  | Incremental processing, bounded buffers and backpressure are valid repairs if retention exists; while-read alone does not prove buffering. Reference inference is treated as a possible cause, not proven sole cause. |
| `dane-pandas-grupowanie` | no_specific_issue_found |  | City totals independently inspect to Gdańsk4320/Warszawa3000/Kraków1600; descending reset-index reference matches. Shared F0011, no additional specific issue. |
| `dane-pandas-sprzedaz` | no_specific_issue_found |  | Pivot sums and shape match fixtures; all four region/product combinations present, so fill-zero branch is not exercised. No wrong gold established; shared F0011. |
| `dane-pandas-czyszczenie` | finding | F0133 | F0133: Comma-decimal age admitted by prompt is discarded by pandas reference |
| `dane-sql-join` | no_specific_issue_found |  | JOIN SUM yields Ala380 and Bob120 with required2+ orders. Shared F0015 comment rejection and F0016 wrong-order acceptance already documented; no additional specific finding. |
| `dane-sql-grupowanie` | no_specific_issue_found |  | Warszawa has3 orders and is the only city over2; query/count aliases agree. Shared F0015; one-row ordering cannot independently exercise F0016. |
| `dane-sql-cte` | no_specific_issue_found |  | ROW_NUMBER correctly returns each unique maximum in fixture: Ala250/Feb1, Bob70/Apr1, Cyd500/May1. Tie policy unspecified; shared F0015, no extra issue counted. |
| `dane-statystyka` | finding | F0134 | F0134: SD grader never checks the separate deadline-risk part and prompt lacks a deadline |
| `dane-interpretacja` | finding | F0135 | F0135: A/B override rejects an explicitly compliant one-sentence interpretation |
| `dane-pulapka-simpson` | finding | F0136 | F0136: Purported Simpson data have equal weights and opposite subgroup winners |
| `dane-pulapka-mediana` | no_specific_issue_found |  | Exact payroll145500 over10 gives14550; median4500 and outlier sensitivity explanation are correct. Active phrase alternatives inspected. |
| `dane-pulapka-procent-od-procentu` | no_specific_issue_found |  | 1 percentage point and25% relative increase verified. Expect text says both right while solution correctly calls minister1% a unit mistake; actual numeric rubric/solution are sound, inconsistent editorial wording noted without separate scored defect. |
| `dane-pulapka-przezywalnosci` | no_specific_issue_found |  | Given survivorship setup, inspect absent aircraft and engines; no risk decision or historical assertion beyond the hypothetical needed. Specific engine/survivor/missing-aircraft groups agree. |
| `dane-v-przyrostowe-ladowanie-i-duplikaty` | finding | F0137 | F0137: Unchanged replay does not confirm the gold repeated-INSERT mechanism |
| `dane-u-laczenie-tabel-bez-klucza` | no_specific_issue_found |  | Three order lines times two payments gives6 joined copies; preaggregate both branches to order grain. DISTINCT may drop genuinely equal amounts, so warning is valid. |
| `dane-h-srednia-ze-srednich-bez-wag` | finding | F0012 | Previously reported task-specific finding: F0012. Existing task-specific F0012: independent weighted mean7000, not5000; do not duplicate. Incorrect direction/headcount wording already covered there. |
| `dane-v-srednia-z-nierownych-okresow` | no_specific_issue_found |  | Total sales/total observed hours is the correct comparable aggregate rate; interval matching and time-of-day coverage matter. Unweighted per-interval rates valid only if comparable durations, as reference conditions. |
| `dane-u-kohorta-i-niedojrzale-dane` | no_specific_issue_found |  | Align cohort age and common day7/day30 horizon; new cohort cannot provide year-long retention yet. Calling retention zapadalność is imprecise terminology, not treated as an independently verified quantitative error. |
| `dane-h-zaokraglanie-na-sumie` | finding | F0138 | F0138: VAT reference has a false categorical invoice-law rationale; arithmetic difference remains correct |
| `dane-v-deduplikacja-po-mailu` | no_specific_issue_found |  | Provider-specific plus/dot normalization is qualified to known domains. General lowercasing of local part can merge distinct RFC5321 mailboxes; recorded limitation, no confirmed destructive execution or unique score defect counted. |
| `dane-u-wskaznik-na-osobach-a-sesje` | no_specific_issue_found |  | Sessions tripling and rate doubling implies6x orders; declining revenue therefore needs lower value/refunds/etc as well, not just repeated visits. Reference recommends order-value/revenue metrics, so underdetermined causal wording not separately counted. |
| `dane-v-procenty-nie-suma` | no_specific_issue_found |  | Largest-remainder allocation floors then distributes residual units by largest fractional remainder; correct for exhaustive channel shares totaling100 before rounding. |
| `dane-u-kpi-nie-monotoniczne` | finding | F0141 | F0141: Conversion gold has a local opening-word direction error |
| `dane-h-suma-a-srednia-kontrolna` | finding | F0139 | F0139: Fixed sum/count redistribution cannot change the same-population mean; valid NULL explanation is rejected |
| `dane-h-filtr-na-wymiarze` | finding | F0140 | F0140: Sales-filter rubric excludes a signed-amount counterexample allowed by the prompt |
| `docker-podstawy` | no_specific_issue_found |  | Image/template and writable-container distinction sound; each-instruction-is-layer wording is informal (metadata-only instructions exist), not treated as a demonstrated unique grading error. |
| `dockerfile-multistage` | finding | F0142 | F0142: Docker artifact prompts award full credit to prose with no requested artifact |
| `docker-pulapka-latest-tag` | no_specific_issue_found |  | Digest pins content but ordinary version tags remain mutable; reference claim latest always newest/guaranteed changed future build is overstated. Risk/pinning main advice accepted; no live registry/build tested. |
| `docker-compose-uslugi` | finding | F0142 | F0142: Docker artifact prompts award full credit to prose with no requested artifact |
| `docker-build-cache` | no_specific_issue_found |  | Dependency manifest/install before broad COPY preserves dependency cache; .dockerignore reduces build context. Active rubric and reference agree. |
| `docker-h-warstwy-cache` | no_specific_issue_found |  | Broad source COPY invalidates following dependency install; moving requirements/install first fixes this scenario. No Docker execution permitted or claimed. |
| `docker-v-user-root` | no_specific_issue_found |  | Root-owned directory and chown-before-USER solution is valid under stated permissions; non-root reduces privilege without removing shared-kernel risks. Rubric additionally insists on capabilities discussion. |
| `docker-u-multiarch` | no_specific_issue_found |  | amd64 binaries target x86_64; M3 emulation can slow build, not inherently runtime on x86 server. Gold explicitly acknowledges build/runtime distinction; slowdown cause remains underspecified, not counted. |
| `docker-h-env-arg` | no_specific_issue_found |  | ARG build scope versus persistent ENV and run-e override is sound. ARG may persist in provenance/history, not every value unconditionally; safety advice not to store secrets remains valid. |
| `docker-h-kopiowanie-a-uprawnienia` | no_specific_issue_found |  | COPY --chown need not change an existing parent directory owner; USER does not chown it. Parent write/execute permissions are key; exact Dockerfile unspecified, reference is plausible not uniquely proven. |
| `docker-h-zdrowie-kontenera` | no_specific_issue_found |  | Bad startup timings or missing probe executable can cause unhealthy despite live application; suggested start-period/retries/probe availability address both. |
| `docker-v-laczenie-warstw` | no_specific_issue_found |  | Deletion in a later RUN leaves lower-layer bytes; combined create/use/delete and multistage reduce image size. No real build exercised. |
| `docker-v-volume-vs-bind` | no_specific_issue_found |  | Named volume outlives ordinary compose down; bind mounts tie explicit host path/permissions. Local named volumes are not automatic cross-host replication; przenośny wording not taken as that guarantee. |
| `docker-v-siec-kontenerow` | no_specific_issue_found |  | Compose localhost targets app container, db service name resolves on shared network. host.docker.internal requires platform/config support; host-access addition is not requested but rubric requires it. |
| `docker-u-rozmiar-i-bezpieczenstwo` | no_specific_issue_found |  | Multistage/minimal runtime/non-root/digest/update strategy is broadly suitable. Distroless passwd absence and tag immutability are overgeneralizations; no vendor-version-specific filesystem execution performed. |
| `docker-u-sekrety-w-obrazie` | no_specific_issue_found |  | Later rm cannot revoke leaked lower-layer secret; rotate credential and use BuildKit secret mounts/runtime secret injection. No real key/image inspected. |
| `docker-u-aktualizacje-cve` | no_specific_issue_found |  | Regular updated base/digest refresh, CI scans, minimal packages and explicit risk acceptance address systemic CVEs; pinned digest must be updated intentionally, not only rebuilt. |
| `docker-v-arg-a-env` | no_specific_issue_found |  | ARG needs explicit ENV assignment for runtime persistence; security warning is appropriately conservative though history persistence is conditional. |
| `docker-u-warstwy-a-rozmiar` | finding | F0143 | F0143: Docker gold incorrectly retains data created and removed within the same RUN |
| `docker-h-kopiowanie-a-cache` | no_specific_issue_found |  | Lock/requirements copy then install then source copy prevents README invalidating dependencies; .dockerignore helps context. go.mod should accompany go.sum but example is illustrative, not a tested failing Dockerfile. |
| `dane-anomalia-rachunek` | no_specific_issue_found |  | Independently computed ratio1240/median(12.40,11.80,13.10)=100; 10:09 is four minutes after10:05. Point-outlier and verification-before-blocking agree. No additional task-specific issue beyond shared keyword limitations. |
| `anomalie-wzorzec-sekwencji` | no_specific_issue_found |  | Enumerated primes through29 independently:29 follows23 and20 is composite while19 is the intended replacement. Finite-sequence nonuniqueness alone is not treated as a benchmark defect. |
| `anomalie-skok-poziomu` | finding | F0110 | F0110: Level-shift grader explicitly accepts day eight instead of day nine |
| `anomalie-duplikaty-czasu` | finding | F0111 | F0111: Repeated second-resolution timestamps do not establish duplicate events |
| `anom-u-szum-zygzak` | no_specific_issue_found |  | Inspected all five concept groups: both noise and real events, domain context, robust filtering and preserving/investigating14.8 are present. No evidence supports classifying this value as definitely noise; gold largely preserves that uncertainty. |
| `anom-h-sezonowosc-udajaca-trend` | no_specific_issue_found |  | One year cannot distinguish annual seasonal increase from persistent trend; same-month cross-year comparison and deseasonalization are relevant. Gold overstates usually/always seasonal without data; no empirical prevalence claim was verified, so that wording lead is not counted as a confirmed issue. |
| `anom-h-skoki-poziomu-a-pojedyncze-szczyty` | no_specific_issue_found |  | Reviewed distinction between isolated points and20 consecutive highs plus all five rubric groups. Persistent-run investigation is appropriate; isolated points need not be errors and correlated noise is possible, but no exact process is provided to prove a concrete wrong classification. Overconfident wording lead closed without a finding. |
| `anom-u-dwie-metryki-przeciwne` | no_specific_issue_found |  | Error/latency monitors omit lost-before-instrumentation orders; volume baseline, synthetic transactions and business signals address stated missing half. No unique cause can be proven but the supplied mechanism is a coherent possibility. |
| `anom-h-okno-uszrednia-skok` | finding | F0112 | F0112: Latency gold conflates request weighting and overpromises percentile detection |
| `anom-v-dane-przeliczone-wstecz` | no_specific_issue_found |  | Backfill changes the history explicitly; versioned/as-of snapshots and frozen comparison baseline address re-read inconsistency. Reviewed five effective concepts; no independent task-specific defect established. |
| `anom-u-anomalia-z-agregacji` | finding | F0113 | F0113: Aggregation gold assumes missing samples despite the stated sixty-sample aggregates |
| `anom-h-staly-prog-przy-sezonowosci` | no_specific_issue_found |  | Upper-only1000 threshold cannot detect a fall and mismatches seasonal traffic; contextual baseline and relative two-sided anomalies are appropriate. Example600vs900 is illustrative rather than the exact half-drop in prompt. |
| `anom-v-odchylenie-jednej-metryki` | no_specific_issue_found |  | Reviewed numerator/denominator, instrumentation changes, retry and validation alternatives before changing threshold. Small-sample250 illustration is imprecise (0.1% is not an integer event count at250), but counts are not specified and no central grading conclusion was independently falsified; not counted as confirmed. |
| `anom-u-dane-ktorych-nikt-nie-zmierzyl` | no_specific_issue_found |  | Missing order-visibility metric explicitly limits observability. User-perspective end-to-end reproduction and synthetic visibility probe are consistent with the task. No extra task-specific issue found. |
| `anomalie-v-zmiana-poziomu` | finding | F0114 | F0114: Slow drift does not inherently evade an absolute threshold |
| `anomalie-u-sezon-a-alarm` | no_specific_issue_found |  | Reviewed daily/weekly profile matching, expected-value normalization and residual threshold, with weekday/weekend coverage in effective rubric. Stated daily false alarms are coherently addressed. |
| `anomalie-h-sezonowosc-podwojna` | no_specific_issue_found |  | Trend removal alone leaves weekly/monthly seasonal components; multi-component decomposition/calendar features and residual grading agree. No version-specific claim that all STL implementations support multiple periods is assumed; this possible API issue is not alleged. |
| `java-hello-main` | no_specific_issue_found |  | Read public Main/main signature and exact output. Reference compiled and printed Java dziala; exact output agrees with prompt. No specific content error found. |
| `java-petla-suma` | no_specific_issue_found |  | Read loop bounds1..100 and sum output; reference compiled and produced5050, independently sum(range(1,101)) checked below. Stdout-only grading cannot establish use of arithmetic, a shared implementation-constraint limitation rather than a new proposal. |
| `java-string-builder` | no_specific_issue_found |  | Reference uses StringBuilder.append and length and compiled to abc / dlugosc:3. Active native path has no technique validation, related to prior S03-003; no duplicate generic implementation-constraint proposal. |
| `java-lista-sortowanie` | no_specific_issue_found |  | Reference builds ArrayList of5,2,8,1 and Collections.sort gives1 2 5 8 under direct compilation. Stdout comparator cannot establish collection choice, already a shared implementation-constraint limitation. |
| `java-hashmap-czestosc` | finding | F0115 | F0115: Native Java comparator rejects the explicitly permitted reversed output order |
| `java-interface-ksztalt` | no_specific_issue_found |  | Read Ksztalt.pole, Kwadrat implementation and bok4; direct reference compiled to Pole:16.0. No wrong expected result; stdout-only architecture checking remains a shared limitation. |
| `java-wyjatek-try` | no_specific_issue_found |  | Direct compilation verifies10/0 is legal here and caught ArithmeticException prints Przechwycono then finally Koniec. No unsupported compile-time-division-by-zero allegation; implementation checking is stdout-only. |
| `java-pulapka-equals` | no_specific_issue_found |  | Direct compilation of two new String instances printed ==:false and equals:true as specified. Reviewed native comparator and absence of restrictions; no task-specific result error. |
| `java-h-klucz-w-zbiorze` | no_specific_issue_found |  | Hash mutation changes lookup location; stable equality/hash fields or remove-before-mutate/reinsert remedy are coherent. More precise contract distinction is recorded for java-v-equals-hashcode underS03R-008, not duplicated here. |
| `java-h-tekst-porownanie` | no_specific_issue_found |  | Literal interning versus dynamically constructed strings, reference equality and null-safe literal.equals handling align with Java semantics. Runtime strings can also be interned; the example is a possible mechanism, not an exclusive type taxonomy. |
| `java-h-petla-opakowania` | no_specific_issue_found |  | Reviewed boxing, allocation/GC, primitive alternatives and small-value cache groups. Primitive-on-stack is an explanatory simplification (JIT may use registers and fields differ); without code or allocation profile no quantified slowdown is established, so no unmeasured performance defect is alleged. |
| `java-v-usuwanie-w-petli` | no_specific_issue_found |  | modCount/expected counter explanation and iterator.remove/removeIf alternatives fit fail-fast ArrayList use. Enhanced-loop mutation is a common cause, not every possible List implementation. No specific wrong expected result found. |
| `java-v-strumien-nie-startuje` | no_specific_issue_found |  | Intermediate laziness, terminal operation and one-shot stream restriction are correct under Java21 stream docs. Double calculation would need a recreated pipeline or side-effect explanation; gold explicitly states reuse otherwise throws, so no false assertion of legal stream reuse is alleged. |
| `java-v-flaga-stopu` | no_specific_issue_found |  | Visibility/JIT hoisting with no happens-before and volatile/AtomicBoolean remedies agree with JMM. Volatile does not make compound updates atomic. No attempt to reproduce a timing-dependent hang or unbounded process was made. |
| `java-v-pauzy-zbieracza` | no_specific_issue_found |  | STW GC and allocation pressure are plausible, but no logs prove a collector/cause; tuning requires measurement. Bigger heap is not universally lower latency, and gold recommendations are not treated as experimentally verified guarantees. |
| `java-u-wyciek-pamieci` | no_specific_issue_found |  | Heap-dump reachability analysis plus unbounded static cache, listener retention and uncleared ThreadLocal are three valid leak patterns. No actual service dump exists; no claim of finding the user service cause. |
| `java-u-poziom-izolacji` | finding | F0117 | F0117: Isolation rubric rejects a correct statement-versus-transaction snapshot explanation |
| `java-u-kontekst-ladowania` | no_specific_issue_found |  | Reviewed runtime type identity by binary name plus defining classloader and shared-interface/dependency fixes. Distinct bytes/files are unnecessary (same bytes loaded twice also differ); core gold states the correct identity rule so wording lead not promoted. |
| `java-u-rownolegly-strumien` | finding | F0116 | F0116: Parallel streams do not discard encounter order by default |
| `java-v-equals-hashcode` | no_specific_issue_found |  | S03R-008 excluded: the full reference explicitly includes the immutable-resident-key requirement; the witness does not refute that compound explanation. No additional specific defect established. |
| `java-u-watki-a-widocznosc` | no_specific_issue_found |  | JMM lack of synchronization permits stale loop reads; volatile establishes happens-before, AtomicBoolean/locks are alternatives, and compound-operation caveat is correct. No claim that volatile literally flushes every hardware cache. |
| `java-h-string-w-petli` | no_specific_issue_found |  | Repeated growing immutable-string concatenation incurs cumulative copying; StringBuilder append is appropriate. Version-specific optimizer details are not benchmarked; no incorrect expected result established. |
| `android-cykl-zycia` | finding | F0118 | F0118: Activity lifecycle grader accepts reversed startup callback order |
| `android-intent` | no_specific_issue_found |  | Explicit component versus implicit action/data resolution and intent-filter role are coherent. Effective groups accept variants by name, but no distinct factual error established. No Android component launch was executed. |
| `android-pulapka-ui-watku` | finding | F0119 | F0119: Two-approach Android I/O prompt awards full credit for explicitly one approach |
| `android-recyclerview` | no_specific_issue_found |  | Adapter/ViewHolder/LayoutManager and notifyItemChanged roles were inspected. Official Adapter.getView convertView confirms old ListView also reuses views; gold says it did so less effectively, a qualitative comparison not falsified merely by existence of recycling, so that lead is not counted. |
| `android-h-obrot-ekranu` | no_specific_issue_found |  | Bundle and ViewModel are valid small-state/configuration-survival choices. Standard EditText state may restore automatically with id; empty-form scenario can involve custom state. No claim that every rotation always loses every view value is accepted as a measured fact. |
| `android-h-glowne-watki` | no_specific_issue_found |  | Persistent periodic work fits WorkManager; reference explicitly says exact hourly time is not guaranteed and notes process death/Doze and minimum15-minute interval. No scheduler or device was run. |
| `android-v-nawigacja-backstack` | no_specific_issue_found |  | Missing parent back-stack entries coherently explain Back exiting notification-opened details. TaskStackBuilder and Navigation deep-link graph are valid distinct remedies; parentActivity alone is qualified as synthetic stack in gold. Flags alone are explicitly insufficient. |
| `android-v-pamiec-obrazow` | no_specific_issue_found |  | Full-resolution decoded bitmap footprint, decode downsampling and bounded LRU caching address thumbnail OOM. View recycling alone is not guaranteed to free all image memory, but gold includes scaling/cache too. No actual memory profile supplied. |
| `android-v-uprawnienia-odmowa` | no_specific_issue_found |  | Official permissions guide confirms repeated denials may suppress dialogs and rationale should be checked contextually; rationale=false alone without request history is not unique. Gold includes prior request condition; before-first explanatory UI is guidance, not an API guarantee. No device test or settings redirection performed. |
| `android-v-pulapka-kontekst` | no_specific_issue_found |  | Long-lived singleton retaining Activity is a valid leak root and application context can suit non-UI long-lived work. Single overwritten reference fixture retains only1 of30 Activity analogues, so gold claim every rotation necessarily accumulates another requires extra references; recorded as qualified overstatement, not an independently observed Android leak finding. |
| `android-u-narzedzia-async` | no_specific_issue_found |  | Reviewed three lifecycle-aware alternatives (view scope cancellation, ViewModel result state, manual cancellation) and five groups. Fragment viewLifecycleOwner versus Fragment lifecycleScope matters; gold explicitly says view scope, so no wrong-scope assumption is promoted. One newly fetched async page yielded no useful matching text; prior official state/ViewModel snapshots used only for survival semantics. |
| `android-u-baza-offline-sync` | finding | F0120 | F0120: Offline-sync rubric rejects ETag/idempotency with valid three-way field merge |
| `android-u-hybryda-renderowania` | no_specific_issue_found |  | Main-thread frame-budget profiling, async image decode and change-only binds are coherent.16ms is explicitly for60FPS, not every display. Prefetch is not assumed to run arbitrary view inflation off-thread; no unsupported thread-affinity claim alleged. |
| `android-u-migracja-bazy` | no_specific_issue_found |  | Reviewed versioned schema/migration tests/backups/downgrade. Independent SQLite3 table-rebuild rollback restored both schema and row and removed new table; Room primary docs say migrations run inside a transaction. Gold not-always-enough wording is not treated as proof SQLite DDL is nontransactional; rollback/backup still address logically destructive committed upgrades. |
| `android-h-watki-ekran` | no_specific_issue_found |  | UI waiting on join/future.get and message-flood backlog are possible despite background I/O; post/Handler batching avoids blocking UI. No code pins one unique cause, so gold is a plausible diagnostic, not empirically proven incident analysis. |
| `android-v-kontekst-wyciek` | no_specific_issue_found |  | Activity retained by longer-lived static/listener/thread roots fits rising retained Activity count; remove callbacks and choose application context only where UI context is unnecessary. No unconditional claim that replacing one context field retains all former Activities. |
| `android-u-obrot-a-stan` | no_specific_issue_found |  | Configuration recreation, saved instance state, ViewModel and durable storage are correctly distinguished. Need for process-death restoration can be served by saved state plus reload; reference does not say ViewModel survives process death. |
| `android-h-obrot-a-viewmodel` | no_specific_issue_found |  | Gold specifically notes EditText with id auto-saves, ViewModel survives configuration not process death, and SavedStateHandle supports system saved-state restoration. Missing actual form code prevents proving why already-saved text is overwritten; answer is guidance rather than a unique diagnosis. |
| `csv-parser` | finding | F0121 | F0121: CSV parser gold drops quoted empty records and contaminates fields with CR |
| `csv-agregacja` | finding | F0122 | F0122: CSV totals tests reject the requested two-decimal formatted amounts |
| `csv-h-quote-escape` | finding | F0123 | F0123: CSV quote rubric rejects exact correct serialized field and explanation |
| `csv-v-przecinek-w-polu` | finding | F0124 | F0124: CSV prompt demands denial of four columns while its gold correctly reports four |
| `csv-u-liczby-i-excel` | no_specific_issue_found |  | Official Microsoft precision/import guidance confirms15 significant-digit numeric limit and text/PowerQuery preservation for16-digit IDs. Amount locale and whether double-click produces one text field versus split depend on delimiter/import settings not given; no unconditional actual Excel output is claimed or simulated. |
| `csv-h-bom-utf8` | no_specific_issue_found |  | Actual Python csv with utf-8 leaves FEFF in first header; utf-8-sig removes it. Actual pandas read_csv(utf-8) already strips this BOM in installed version, so df notation alone does not establish pandas bug. Gold applies to readers retaining BOM; no universal-pandas allegation counted. |
| `csv-h-newline-w-polu` | no_specific_issue_found |  | Quoted embedded newline makes physical-line counts exceed record counts. RFC4180 and Python csv docs support quote-aware parser/newline handling. No need to treat every splitlines use as destructive if an iterator feeds csv correctly; task targets naive record splitting. |
| `csv-h-separator-locale` | no_specific_issue_found |  | Locale-specific semicolon/decimal-comma versus comma/decimal-dot can be handled by explicit dialect/numeric parsing. csv.Sniffer is heuristic and header-only guessing is not guaranteed; no concrete ambiguous input supplied to falsify the gold as a proposed detection aid. |
| `csv-v-kodowanie-mixed` | no_specific_issue_found |  | Independent mixed UTF-8/cp1250 bytes fail whole-file UTF-8 decoding and succeed when sections are decoded with known encodings. Gold explicitly labels errors=replace diagnostic rather than repair; no claim replacement preserves data. Detection remains heuristic, not verified boundary discovery. |
| `csv-v-naglowek-bez-naglowka` | no_specific_issue_found |  | Per-source versioned schema/header-present contract, then canonical name mapping and validation address changing order. Headerless input necessarily uses known positional schema initially; gold never-by-index wording interpreted after schema assignment, not proof of impossible import. |
| `csv-v-zaokraglanie-pieniedzy` | no_specific_issue_found |  | Reviewed binary-float explanation, Decimal/integer cents, decimal comma and thousands-space parsing, explicit rounding. Prompt lacks row counts and rounding history, so float is one plausible cause rather than proven sole explanation. No unsupported assertion every float sum differs by cents. |
| `csv-u-wielowierszowy-parse` | no_specific_issue_found |  | State machine and doubled-quote/CRLF/EOF handling reviewed against RFC and Python strict/non-strict parser modes. Gold allows unterminated quotes and newline normalization; malformed-input rejection and exact CRLF-preservation contract are unspecified, so these permissive-policy leads are recorded, not confirmed defects. |
| `csv-u-dialekt-niestandardowy` | no_specific_issue_found |  | Independent csv.reader(delimiter=\|,quotechar=~,doublequote=True) parses embedded separator and escaped tilde correctly without regex. Gold ultimately recommends registered dialect+csv.reader; unnecessary regex advice and partial-token penalties are not converted into a zero-credit finding without a rejected correct probe. |
| `csv-u-streaming-duzy-plik` | finding | F0125 | F0125: Streaming CSV gold does not bound its contractor dictionary under the four-GB limit |
| `csv-v-bom-na-poczatku` | no_specific_issue_found |  | EFBBBF/FEFF cause and utf-8-sig removal verified by actual byte/header fixture. Hidden whitespace or other encodings are also possible absent bytes; proposed BOM diagnostic is coherent, not proof every visual first-header mismatch is BOM. |
| `csv-u-przyrost-wierszy` | no_specific_issue_found |  | Repeated unconditional INSERT can multiply rows; business-key UNIQUE plus upsert and checkpoint/idempotency are valid remedies. Effective rubric duplicates idempotency/constraint groups and lists foreign key as an alternative though FK alone does not deduplicate; shared keyword-family limitations noted without another generic keyword exploit. |


## Sources

[5] https://opentelemetry.io/docs/specs/otel/logs/data-model
[6] https://prometheus.io/docs/practices/histograms
[7] https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/package-summary.html
[8] https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html
[9] https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Set.html
[10] https://www.postgresql.org/docs/17/transaction-iso.html
[11] https://developer.android.com/guide/components/activities/activity-lifecycle
[12] https://www.rfc-editor.org/rfc/rfc9110.html
[13] https://www.rfc-editor.org/rfc/rfc4180
[14] https://docs.python.org/3.13/library/csv.html
[15] https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf
[16] https://docs.python.org/3.13/library/os.html
[17] https://docs.python.org/3.13/library/datetime.html
[18] https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html
[19] https://www.sqlite.org/lang_aggfunc.html
[20] https://www.unicode.org/reports/tr29
[21] https://docs.docker.com/build/building/best-practices
[22] https://docs.python.org/3.13/library/functools.html
[23] https://www.postgresql.org/docs/current/sql-insert.html
[24] https://docs.python.org/3.13/library/zoneinfo.html
[25] https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text/U/D20261263Lj.pdf
