# Benchmark task assessment investigation — shard08

## Scope and verdict

Reviewed all **201 assigned tasks**. Confirmed **77 findings** (F0317–F0393) affecting **84 distinct tasks**. No pending dispositions in this bounded review.

Fix the demonstrated incorrect references and grading rules before using shard08 scores to distinguish semantic correctness. In particular, accepting correct tokens under incorrect labels can reward wrong answers, while exact wording requirements can reject an answer in the format the prompt requests.

Snapshot: `097b8513894005ab05312b5c794bbff0136944db`. Earlier reports and tracked benchmark files are unchanged.

Domains: programowanie (41), macierze (29), bash (26), wiedza (26), polski (27), orm (17), xml (17), vbnet (18).

Static checks: 303 labeled observations across two matching runs, including 192 reference cases. 7 focused tests passed. 20 independent witness records; 38 primary-source captures cited.

Overall: 1,435/1,786 tasks finalized; 351 remain.

Evidence: [bundle](task-assessment-evidence/shard-08.json), [task coverage](task-assessment-evidence/shard-08-coverage.ndjson), [findings](task-assessment-evidence/shard-08-findings.ndjson), [citation ledger](task-assessment-evidence/shard-08-citations.json).

A raw score below 2/3 counts as zero; a score at or above the threshold can still lose partial credit. Exact submissions, raw scores, effective scores and detail are in the bundle.

## Confirmed findings

### F0317 — HTTP status rubric rejects the required four-line answer

false_negative. Tasks: `prog-http`.

Source: `localbench/tasks/_grupy_ocena.py:101`, `localbench/tasks/_uzupelnienia.py:365`, `localbench/tasks/prog_knowledge.py:45`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The effective rubric expects adjacent comma-separated reference clauses instead of the requested labeled lines. The reference also omits the four examples.[1][2]

- `prog-http` / `labeled-four-lines`: 0 raw → 0 effective (static).

Suggested correction: Bind each status code to its semantics and example independently.

### F0318 — HTTP unit tests are not necessarily network tests

wrong_reference. Tasks: `prog-testowanie`.

Source: `localbench/tasks/_grupy_ocena.py:102`, `localbench/tasks/_uzupelnienia.py:367`, `localbench/tasks/prog_knowledge.py:84`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

A pure request parser or handler with a fake dependency can be tested in-process; testing a real network boundary is integration. The reference and grader instead require a blanket claim about the HTTP layer.

- `prog-testowanie` / `handler-vs-integration`: 0 raw → 0 effective (static).

Witnesses: `in-process-http`.

Suggested correction: Ask which behavior belongs at each test level and accept concrete in-process examples.

### F0319 — READ COMMITTED is incorrectly credited with permitting dirty reads

wrong_reference. Tasks: `prog-baza-danych`.

Source: `localbench/tasks/_grupy_ocena.py:100`, `localbench/tasks/_uzupelnienia.py:359`, `localbench/tasks/prog_knowledge.py:97`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

READ COMMITTED prevents dirty reads; nonrepeatable reads and phantoms can still occur. The effective rubric literally asks for the combined phantom/dirty phrase and join/eager.[3]

- `prog-baza-danych` / `correct-isolation`: 0 raw → 0 effective (static).

Suggested correction: Bind allowed and prohibited anomalies to the isolation level, and accept batching or join strategies.

### F0320 — Big-O grading may not bind costs to operations

false_positive. Tasks: `prog-big-o`.

Source: `localbench/tasks/_uzupelnienia.py:361`, `localbench/tasks/prog_knowledge.py:71`, `localbench/tasks/prog_knowledge.py:80`.

Swapped costs retain all distinct formula strings but answer the wrong operations.

- `prog-big-o` / `swapped-complexities`: 1 raw → 1 effective (static).

Suggested correction: Parse the three numbered fields separately and distinguish expected average dictionary lookup.

### F0321 — Async rubric checks workload labels rather than the requested distinction

false_negative. Tasks: `prog-async`.

Source: `localbench/tasks/_grupy_ocena.py:41`, `localbench/tasks/_uzupelnienia.py:358`, `localbench/tasks/prog_knowledge.py:119`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The literal labels miss a correct explanation of cooperative suspension and compute-heavy use cases.[4]

- `prog-async` / `mechanism-not-jargon`: 0 raw → 0 effective (static).

Suggested correction: Grade event-loop suspension, operating-system threads, and both workload conditions independently.

### F0322 — An illustrative cleanup is treated as mandatory

false_negative. Tasks: `clean-naming`.

Source: `localbench/tasks/_grupy_ocena.py:59`, `localbench/tasks/_uzupelnienia.py:68`, `localbench/tasks/engineering.py:149`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The prompt requests three concrete changes; three valid naming, comment and control-flow changes need not include naming the numeric constant.

- `clean-naming` / `three-concrete-edits`: 0 raw → 0 effective (static).

Suggested correction: Score any three nonredundant corrections or require specific classes of changes in the prompt.

### F0323 — CLI answers omit required fields or change the requested set

incomplete_reference. Tasks: `gh-znajdz-mechanizm-retry`, `gh-znajdz-konfiguracje`, `gh-pr-analiza`.

Source: `localbench/tasks/_grupy_ocena.py:26`, `localbench/tasks/_uzupelnienia.py:144`, `localbench/tasks/engineering.py:355`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`, `localbench/tasks/_uzupelnienia.py:143`, `localbench/tasks/engineering.py:369`, `localbench/tasks/engineering.py:379`, `localbench/tasks/_uzupelnienia.py:142`, `localbench/tasks/engineering.py:383`, `localbench/tasks/engineering.py:391`.

The retry reference omits the example count and exact adapter path; the Flask reference contains ellipses instead of a working extraction; the PR reference filters to merged PRs even though closed-but-unmerged PRs are also in scope, and lacks requested listing fields. These are source checks, not live queries.[5][6][7][8]

Suggested correction: Pin documentation/config versions and examples, give complete commands and distinguish closed from merged.

### F0324 — Daylight-saving explanation graded as a literal reference copy

false_negative. Tasks: `edge-timezone`.

Source: `localbench/tasks/_grupy_ocena.py:64`, `localbench/tasks/_uzupelnienia.py:109`, `localbench/tasks/edge_cases.py:217`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The gap from 02:00 through 02:59:59 on that date is correctly identified with alternate notation, alongside timezone-aware UTC storage, without the literal reference wording.

- `edge-timezone` / `gap-and-aware-utc`: 0 raw → 0 effective (static).

Witnesses: `warsaw-gap`.

Suggested correction: Grade the date, nonexistent local time and a sound storage practice.

### F0325 — HTTP method semantics can lose credit without URL/body keywords

false_negative. Tasks: `basic-http-get`.

Source: `localbench/tasks/_uzupelnienia.py:47`, `localbench/tasks/basics.py:85`, `localbench/tasks/_ext.py:104`.

A valid answer can contrast GET retrieval/safety and POST resource-specific processing/non-guaranteed idempotence. URL and body conventions are not the requested mandatory terms.[1]

- `basic-http-get` / `semantics-not-routing`: 0.5 raw → 0 effective (static).

Suggested correction: Accept valid pairs of semantic differences without requiring a URL reference.

### F0326 — The supposedly successful list input leaves an even number

wrong_reference. Tasks: `prog-h-usuwanie-z-listy-w-petli`.

Source: `localbench/tasks/etap33_h.py:145`, `localbench/static_eval.py:122`.

Running the supplied loop on [2, 4, 6] returns [4], not an empty list. It skips the moved value for the same reason as on [2, 4, 5].

- `prog-h-usuwanie-z-listy-w-petli` / `both-fail`: 1 raw → 1 effective (static).

Witnesses: `list-iteration`.

Suggested correction: Replace the initial control with one that genuinely works, or show both failures; keep copy and nonmutating approaches distinct.

### F0327 — C float comparison premise is not portable

wrong_prompt. Tasks: `prog-h-porownanie-float`.

Source: `localbench/tasks/etap34_h.py:156`, `localbench/static_eval.py:122`.

With round-to-nearest binary32 and evaluation rounded to that format, the computed 0.1f+0.2f equals the stored 0.3f. This refutes the blanket premise, without asserting all C configurations behave identically.

Witnesses: `float-precision`.

Suggested correction: Specify storage and evaluation format, compiler semantics and rounding mode, or limit the example to Python.

### F0328 — Await does not release a shared async lock

wrong_reference. Tasks: `prog-h-lock-po-await`.

Source: `localbench/tasks/etap35_h.py:161`, `localbench/static_eval.py:122`.

The reference claims another task can enter the same protected region simply because the holder suspends. When both use the same asyncio.Lock, other tasks may run but cannot acquire it until release. Different locks or incomplete protection could explain loss; the prompt does not identify which.[9]

- `prog-h-lock-po-await` / `properly-shared-lock`: 0 raw → 0 effective (static).

Witnesses: `held-async-lock`.

Suggested correction: Provide actual locking code and distinguish lock correctness from holding it across I/O.

### F0329 — Float dictionary equality is not a bitwise-key rule

wrong_reference. Tasks: `prog-h-float-w-kluczu`.

Source: `localbench/tasks/etap35_h.py:858`, `localbench/static_eval.py:122`.

The lookup fails because the evaluated numbers are unequal, not because a dictionary compares raw bits. Python float signed zeros have different bits but compare equal, hash equal and retrieve the same key.

Witnesses: `float-dict`.

Suggested correction: Explain numeric equality and the hash contract; use exact decimal/integer values where decimal equivalence is required.

### F0330 — Rank grading ignores the requested rank

false_negative. Tasks: `mat-rzad`.

Source: `localbench/tasks/_grupy_ocena.py:89`, `localbench/tasks/_uzupelnienia.py:287`, `localbench/tasks/linear_alg.py:145`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The prompt only requests the labeled numeric rank. The grader requires two verbatim reference explanation fragments and does not require the label to contain 2.

- `mat-rzad` / `correct-labeled-only`: 0 raw → 0 effective (static).
- `mat-rzad` / `wrong-number-with-true-reasons`: 1 raw → 1 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Check rank = 2, and ask for reasons explicitly if they will contribute to grading.

### F0331 — Identity matrix task rejects an equivalent definition and product

false_negative. Tasks: `mat-macierz-jednostkowa`.

Source: `localbench/tasks/_grupy_ocena.py:37`, `localbench/tasks/_uzupelnienia.py:262`, `localbench/tasks/linear_alg.py:170`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The same identity-matrix definition and exact requested product can be written without the reference sentences.

- `mat-macierz-jednostkowa` / `definition-and-product`: 0 raw → 0 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Check diagonal entries and equality to A semantically; accept a direct equivalent definition.

### F0332 — Matrix order labels may not be validated

false_positive. Tasks: `mat-mnozenie-nieprzemienne`.

Source: `localbench/tasks/_uzupelnienia.py:266`, `localbench/tasks/linear_alg.py:100`, `localbench/tasks/linear_alg.py:105`.

The two correct arrays with swapped labels misstate both products.

- `mat-mnozenie-nieprzemienne` / `product-labels-swapped`: 1 raw → 1 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Parse matrices per labeled product and compare dimensions and entries.

### F0333 — Flat values can get credit with the wrong shape

false_positive. Tasks: `mat-mnozenie`, `mat-transpozycja`.

Source: `localbench/tasks/_uzupelnienia.py:264`, `localbench/tasks/linear_alg.py:93`, `localbench/tasks/_ext.py:773`, `localbench/tasks/_uzupelnienia.py:291`, `localbench/tasks/linear_alg.py:126`.

One row with the expected flattened numbers is not the 2×2 product or the 3×2 transpose required by the prompt.

- `mat-mnozenie` / `single-row-product`: 1 raw → 1 effective (static).
- `mat-transpozycja` / `single-row-transpose`: 1 raw → 1 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Parse the shape at the requested answer label; do not accept a single row with the correct flattened entries.

### F0334 — Greedy matrix-chain advice fails beyond the stated example

wrong_reference. Tasks: `mac-u-mnozenie-macierzy-kolejnosc`.

Source: `localbench/tasks/etap30_4.py:239`, `localbench/static_eval.py:122`.

The sample costs are correct. The advice to choose the cheapest immediate product is not a general rule. With sizes 5×2, 2×40, 40×6 the cheaper immediate product leads to a higher total.

Witnesses: `matrix-chain`.

Suggested correction: Distinguish parenthesization from factor permutation and choose minimum total cost; use dynamic programming for general chains.

### F0335 — Reference gives the same eigenvector for distinct eigenvalues

wrong_reference. Tasks: `mac-v-wektory-wlasne-macierzy-osobliwej`.

Source: `localbench/tasks/etap34_v.py:262`, `localbench/static_eval.py:122`.

For λ=0, x+2y=0, e.g. (−2,1), not (2,1). The latter belongs to λ=4. The image is a line but A is not a projection: it scales the image by 4.

- `mac-v-wektory-wlasne-macierzy-osobliwej` / `correct-eigenspaces`: 0.8 raw → 0.8 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Verify A v = λ v for nonzero candidates grouped by eigenvalue, and distinguish rank from idempotence.

### F0336 — Diagonalization is not necessary for eigenvalue powers

wrong_reference. Tasks: `mac-u-wartosci-wlasne-potegi`.

Source: `localbench/tasks/etap34_u.py:352`, `localbench/static_eval.py:122`.

A^5v=λ^5v holds directly, including on a defective matrix. The reference first makes it conditional on diagonalizability, then contradicts that condition. A Jordan decomposition is only one option for computing the whole power.

- `mac-u-wartosci-wlasne-potegi` / `induction-no-condition`: 0.8 raw → 0.8 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Separate spectral mapping from actually computing the entries of A^5.

### F0337 — Determinant magnitude does not justify numerical conditioning

wrong_reference. Tasks: `mac-v-transpozycja-a-obrot`.

Source: `localbench/tasks/etap35_v.py:420`, `localbench/static_eval.py:122`.

For a rotation, singular values are 1 because the matrix is orthogonal. Determinant 1 alone does not prevent norm amplification; a determinant-one diagonal counterexample suffices.

- `mac-v-transpozycja-a-obrot` / `orthogonality-sufficient`: 0.25 raw → 0 effective (static).

Witnesses: `matrix-checks`.

Suggested correction: Use orthogonality and norm preservation for the conditioning explanation; accept answers confined to the requested inverse.

### F0338 — Two blanks disagree with the literal expected words

wrong_prompt. Tasks: `pl-ortografia`.

Source: `localbench/tasks/_uzupelnienia.py:333`, `localbench/tasks/lang_pl.py:17`, `localbench/tasks/__init__.py:192`.

Inserting letters into ma_ż cannot delete a, and inserting into wie_ż cannot append the required a after the fixed ending. These are malformed exercises rather than alternative spellings.

Witnesses: `orthography-skeletons`.

Suggested correction: Use skeletons such as m_ż and wie_a for the intended answers, and compare ordered spellings exactly.

### F0339 — Polish graders accept correct tokens bound to the wrong entities

false_positive. Tasks: `pl-gramatyka-przypadki`, `pl-czesci-mowy`, `pl-antonimy`.

Source: `localbench/tasks/_uzupelnienia.py:329`, `localbench/tasks/lang_pl.py:28`, `localbench/tasks/__init__.py:192`, `localbench/tasks/_uzupelnienia.py:327`, `localbench/tasks/lang_pl.py:39`, `localbench/tasks/__init__.py:204`, `localbench/tasks/_uzupelnienia.py:326`, `localbench/tasks/lang_pl.py:116`.

Swapping case labels, part-of-speech labels or antonym partners yields incorrect answers even though all expected tokens still appear.

- `pl-gramatyka-przypadki` / `swapped-nominative-genitive`: 1 raw → 1 effective (static).
- `pl-czesci-mowy` / `swapped-categories`: 1 raw → 1 effective (static).
- `pl-antonimy` / `wrong-pairings`: 1 raw → 1 effective (static).

Suggested correction: Bind each grammatical or source-word label to its own expected answer and check repeated forms.

### F0340 — Polish proofreading accepts a spelling error and changed meaning

false_positive. Tasks: `pl-poprawnosc`.

Source: `localbench/tasks/_uzupelnienia.py:334`, `localbench/tasks/lang_pl.py:50`, `localbench/tasks/__init__.py:204`.

The expected form of the verb and a numeral token do not certify preservation of subject, time, or object; explicitly allowing unaccented piec permits a remaining orthographic error.

- `pl-poprawnosc` / `incorrect-accent`: 1 raw → 1 effective (static).
- `pl-poprawnosc` / `changed-meaning`: 1 raw → 1 effective (static).

Suggested correction: Check the corrected sentence or meaning-preserving variants and require diacritics for orthography.

### F0341 — Three valid senses receive less credit when none concerns firearms

partial_false_negative. Tasks: `pl-homonimy`.

Source: `localbench/tasks/_uzupelnienia.py:330`, `localbench/tasks/lang_pl.py:94`, `localbench/tasks/__init__.py:204`.

The prompt allows any three senses, but the grade groups a door lock and a defensive structure together and requires a firearm-related sense for full credit.

- `pl-homonimy` / `three-other-senses`: 0.666667 raw → 0.666667 effective (static).

Suggested correction: Count distinct dictionary senses and require three lines without a prescribed third sense.

### F0342 — Exact formatted syntax answer fails a slash-separated rubric

false_negative. Tasks: `pl-skladnia`.

Source: `localbench/tasks/_grupy_ocena.py:98`, `localbench/tasks/_uzupelnienia.py:336`, `localbench/tasks/lang_pl.py:127`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The grammatical elements are correct and formatted as requested, but rubric requires the slash-separated subject/verb fragment.

- `pl-skladnia` / `required-labeled-format`: 0.5 raw → 0 effective (static).

Suggested correction: Bind subject, predicate and both complements to their labels and accept arbitrary answer punctuation within fields.

### F0343 — Impersonal weather clause incorrectly given a syntactic subject

wrong_reference. Tasks: `pl-v-imieslow`.

Source: `localbench/tasks/etap28_3.py:140`, `localbench/static_eval.py:122`.

Zaczęło padać is impersonal, not a clause with deszcz as the performer. The sibling pl-v-imieslowy-okolicznikowy correctly states this and gives matching repairs.

- `pl-v-imieslow` / `impersonal-and-two-repairs`: 1 raw → 1 effective (static).

Suggested correction: Explain the lack of a shared subject without positing a subject absent from the clause.

### F0344 — References misstate the clause count and a part of speech

wrong_reference. Tasks: `pl-u-skladnia-zlozona`, `pl-u-stylistyka-urzędowa`.

Source: `localbench/tasks/etap28_8.py:488`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_8.py:531`.

The syntax reference identifies three subordinate clauses but concludes there are two. In the style reference, zaistnieniem is a nominalized noun, not a participle; uniemożliwiających is the participial form.

- `pl-u-skladnia-zlozona` / `all-three-subordinates`: 1 raw → 1 effective (static).
- `pl-u-stylistyka-urzędowa` / `nominalization-vs-participle`: 1 raw → 1 effective (static).

Suggested correction: Provide a dependency tree for the five finite clauses and classify the two forms separately.

### F0345 — Polish punctuation reference misclassifies lub and understates complex conjunctions

wrong_reference. Tasks: `pl-u-interpunkcja-przecinek`.

Source: `localbench/tasks/etap28_8.py:513`, `localbench/static_eval.py:122`.

Lub is disjunctive, not copulative. A complex conjunction such as chyba że takes a comma before the whole expression in the ordinary construction; the reference mentions it but does not state the rule.[10]

- `pl-u-interpunkcja-przecinek` / `disjunctive-and-complex`: 0.83 raw → 0.83 effective (static).

Suggested correction: Distinguish disjunctive from copulative conjunctions and state the complex-conjunction exception directly.

### F0346 — Flushing is incorrectly equated with durable commit

wrong_reference. Tasks: `orm-v-transakcja-i-zapis`.

Source: `localbench/tasks/etap28_24.py:325`, `localbench/static_eval.py:122`.

Statements sent by a flush inside an open transaction still roll back. A partial persistent change instead calls for an earlier commit, autocommit, separate transaction/connection or another mechanism. SQLite fixture isolates executed DML from committed DML; it is not an ORM integration run.[11]

- `orm-v-transakcja-i-zapis` / `flush-is-not-commit`: 0.75 raw → 0.75 effective (static).

Witnesses: `sql-rollback`.

Suggested correction: Separate SQL execution and transaction durability; diagnose why the atomic boundary failed.

### F0347 — 500 order rows do not imply exactly 501 queries

wrong_reference. Tasks: `orm-h-lazy-w-petli`.

Source: `localbench/tasks/etap35_h.py:666`, `localbench/static_eval.py:122`.

With shared customer identity and a session that resolves already-loaded customers locally, additional queries depend on distinct uncached keys, not strictly on number of orders. The reference states 501 unconditionally.[12]

Suggested correction: Use a worst-case bound under explicit assumptions and measure distinct referenced customers or actual query count.

### F0348 — Valid compare-original-values form may lose credit

partial_false_negative. Tasks: `orm-u-wspolbieznosc-optymistyczna`.

Source: `localbench/tasks/etap28_24.py:1010`, `localbench/static_eval.py:122`.

Checking a predicate on the originally read value is a valid optimistic concurrency strategy in this example, and is acknowledged in the reference but not among version-like rubric terms.[13]

- `orm-u-wspolbieznosc-optymistyczna` / `original-fields-predicate`: 0.8 raw → 0.8 effective (static).

Suggested correction: Accept a checked original-value predicate for the described changed field and score conflict handling separately.

### F0349 — Log count reference counts lines rather than occurrences and splits filenames

wrong_expected. Tasks: `bash-logi-bledow`.

Source: `localbench/tasks/shells.py:111`, `localbench/tasks/shells.py:56`.

Gold uses grep -c (matching lines) and parses unquoted command substitution from ls. A file `a b.log` is two words, and the literal line `ERROR ERROR` is two occurrences, not one. The existing sample cannot discriminate either. This is independent of, and does not re-report, shard07 Windows launch F0295.

Witnesses: `bash-pure`.

Suggested correction: Test exact sorted stdout with a spaced name, repeated ERROR on one line, and a zero-match file; define what counts as an ERROR occurrence.

### F0350 — Host-count fixture does not check descending stdout

false_positive. Tasks: `bash-przetwarzanie`.

Source: `localbench/tasks/shells.py:163`, `localbench/tasks/shells.py:56`.

The effective native checks are out_contains for three strings, so they cannot discriminate reversed host rows. This is a static check contract observation, not a sandbox or launch claim.

Witnesses: `host-output-contract`.

Suggested correction: Compare exact structured stdout, including count order and unique total; add a second frequency distribution.

### F0351 — A complete glob solution loses implementation-specific checks

false_negative. Tasks: `bash-bezpieczny-skrypt`.

Source: `localbench/tasks/shells.py:137`, `localbench/tasks/shells.py:146`.

The prompt does not require find or storing a command substitution in a variable. The effective grader is static and checks both; it also cannot establish behavior for missing or invalid directory arguments. The flat glob witness checks filenames directly instead of counting newline-delimited output.

- `bash-bezpieczny-skrypt` / `glob-file-loop`: 0.5 raw → 0 effective (static).

Suggested correction: Check the stated literal shell option requirement separately, then verify missing, invalid, and valid directory behavior on safe fixtures. Accept more than one counting algorithm.

### F0352 — PowerShell process gold returns bytes as WS rather than MB

wrong_expected. Tasks: `pwsh-procesy`.

Source: `localbench/tasks/_grupy_ocena.py:110`, `localbench/tasks/_uzupelnienia.py:376`, `localbench/tasks/shells.py:184`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

PowerShell display can show megabytes by default, but the reference uses Select-Object to project raw WS. The two effective keyword groups do not measure the calculated MB property and the sort shorthand is literal.[14]

- `pwsh-procesy` / `effective-reference`: 1 raw → 1 effective (static).
- `pwsh-procesy` / `select-calculated-megabytes`: 0.5 raw → 0 effective (static).

Witnesses: `cmd-and-powershell-fixtures`.

Suggested correction: Verify explicit conversion on synthetic process-like rows; name the unit convention if decimal MB is intended.

### F0353 — PowerShell file reference also admits directories

instruction_mismatch. Tasks: `pwsh-pliki`.

Source: `localbench/tasks/_grupy_ocena.py:109`, `localbench/tasks/_uzupelnienia.py:375`, `localbench/tasks/shells.py:198`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The filesystem filter does not restrict matches to files. An old .log directory can also meet the date predicate. The bounded directory/file fixture shows both names without -File and only the file with it; it did not test the date cut-off.

- `pwsh-pliki` / `effective-reference`: 1 raw → 1 effective (static).
- `pwsh-pliki` / `file-only-name-length`: 1 raw → 1 effective (static).

Witnesses: `powershell-file-filter`.

Suggested correction: Grade filesystem files only and project Name and Length; test an old .log directory beside an old .log file.

### F0354 — PowerShell script task was overridden with unrelated prose fragments

false_negative. Tasks: `pwsh-erroraction`.

Source: `localbench/tasks/_grupy_ocena.py:108`, `localbench/tasks/_uzupelnienia.py:374`, `localbench/tasks/shells.py:212`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The effective solution is prose and omits the actual try/catch/finally, message logging, and exit 1 script. The grader asks for three sentences taken from that prose, one of which attributes Ignore behavior to SilentlyContinue.[15]

- `pwsh-erroraction` / `script-with-message-and-exit`: 0 raw → 0 effective (static).
- `pwsh-erroraction` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Restore a complete script as reference and score the three requested behaviors independently.

### F0355 — Batch reference checks caller ERRORLEVEL rather than the DIR subprocess result

wrong_expected. Tasks: `cmd-zmienne`.

Source: `localbench/tasks/_grupy_ocena.py:60`, `localbench/tasks/_uzupelnienia.py:73`, `localbench/tasks/shells.py:242`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

FOR /F executes its quoted command in a child Cmd.exe and extracts stdout lines. The reference updates one variable per line and checks the caller status, with no separate exit status contract. Thus successful-looking caller status is not proof DIR succeeded.[16]

- `cmd-zmienne` / `effective-reference`: 1 raw → 1 effective (static).

Witnesses: `cmd-and-powershell-fixtures`.

Suggested correction: Require returning the actual DIR status using an explicit status channel or separate capture step; define whether output means one line or the full listing.

### F0356 — jq grader requires one descending-sort spelling

false_negative. Tasks: `cli-jq`.

Source: `localbench/tasks/_grupy_ocena.py:19`, `localbench/tasks/_uzupelnienia.py:70`, `localbench/tasks/shells.py:256`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

For numeric size, sorting by negative size is descending; raw interpolation still delivers the exact format. The effective reverse[] fragment penalizes this equivalent implementation.[17]

- `cli-jq` / `negative-size-sort`: 0.5 raw → 0 effective (static).
- `cli-jq` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Execute only vetted jq expression fixtures or safely assess parsed results across thresholds, duplicates and order independently of syntax.

### F0357 — Ripgrep count-only mode suppresses the requested line numbers

prompt_ambiguity. Tasks: `cli-grep-ripgrep`.

Source: `localbench/tasks/_uzupelnienia.py:69`, `localbench/tasks/shells.py:267`, `localbench/tasks/shells.py:275`.

The prompt simultaneously wants line numbers and only per-file match counts. `rg -n --count-matches` emits count only; the grader checks -n spelling but does not require --count-matches. In a harmless stdin fixture, count mode prints 3 and normal mode prints two numbered lines.

- `cli-grep-ripgrep` / `effective-reference`: 1 raw → 1 effective (static).
- `cli-grep-ripgrep` / `line-mode-without-counts`: 1 raw → 1 effective (static).

Witnesses: `rg-stdin`.

Suggested correction: Choose a single output mode, or explicitly require both separate outputs; use a fixture with multiple matches per line.

### F0358 — Top-ten selection is absent from xargs reference and effective checks

instruction_mismatch. Tasks: `cli-xargs`.

Source: `localbench/tasks/_uzupelnienia.py:71`, `localbench/tasks/shells.py:279`, `localbench/tasks/shells.py:84`.

The reference contains a literal placeholder and omits sorting, selection and output. Static checks only inspect a few command/transport fragments; use a print-only variant as an intentionally incomplete, non-destructive counterexample.

- `cli-xargs` / `no-ranking-print-only`: 1 raw → 1 effective (static).
- `cli-xargs` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Replace the reference and use controlled synthetic metadata to verify ranking, exact count and selection; verify deletion intent only with a fake sink, not on external files.

### F0359 — Bash pipefail uses the rightmost, not leftmost, failed stage

wrong_expected. Tasks: `bash-h-kod-wyjscia-potoku`.

Source: `localbench/tasks/etap28_7.py:43`, `localbench/static_eval.py:122`.

Without pipefail the last stage controls the if. The reference instead gives an unqualified first nonzero for pipefail, the grader requires it, and the safe 3|7|0 exit fixture returns 7.[18]

- `bash-h-kod-wyjscia-potoku` / `rightmost-pipefail`: 0.75 raw → 0.75 effective (static).
- `bash-h-kod-wyjscia-potoku` / `effective-reference`: 1 raw → 1 effective (static).

Witnesses: `bash-pure`.

Suggested correction: Require the default grep status and treat the optional pipefail note as correct only if it says rightmost nonzero status (or 0 if all succeed).

### F0360 — Errexit explanation does not distinguish subshell syntax from tested contexts

wrong_expected. Tasks: `bash-v-set-e`.

Source: `localbench/tasks/etap28_4.py:51`, `localbench/static_eval.py:122`.

A parenthesized subshell is not a general exemption: the local failing subshell aborted the enclosing errexit shell. Pipeline status and the contexts that suppress errexit must be analyzed separately. The reference also switches to the case without pipefail although the prompt enables it.[18]

- `bash-v-set-e` / `effective-reference`: 1 raw → 1 effective (static).
- `bash-v-set-e` / `checked-contexts-and-mask`: 1 raw → 1 effective (static).

Witnesses: `bash-pure`.

Suggested correction: Give the actual errexit exemptions, distinguish a status masked by the loop itself from absence of pipefail, and distinguish command substitution inheritance from a parenthesized subshell.

### F0361 — find -exec plus batches to avoid the argument-size limit

wrong_expected. Tasks: `bash-v-cytowanie-w-find-exec`.

Source: `localbench/tasks/etap28_7.py:110`, `localbench/static_eval.py:122`.

The gold presents ARG_MAX failure as the normal consequence of large file count and treats separated pathname arguments as if a shell split them. The standard bounds generated sets by ARG_MAX and directly passes each selected pathname to the utility. A specific failure requires more evidence.[19]

- `bash-v-cytowanie-w-find-exec` / `direct-argv-batching`: 1 raw → 1 effective (static).
- `bash-v-cytowanie-w-find-exec` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Teach batched versus one-per-file execution and request diagnostics rather than assuming a cause; use a display-only utility for any fixture.

### F0362 — Bash cleanup rubric requires an unnecessary trap reset

wrong_expected. Tasks: `bash-v-pulapka-trap`.

Source: `localbench/tasks/etap28_7.py:133`, `localbench/static_eval.py:122`.

An EXIT trap calling exit in the local control ran once. A generic cleanup guarantee must exclude uncatchable termination. The concrete bounded answer receives zero effective credit; the rubric includes an explicit trap-reset group even though a reset is not required for this simple handler.

- `bash-v-pulapka-trap` / `effective-reference`: 1 raw → 1 effective (static).
- `bash-v-pulapka-trap` / `bounded-exit-cleanup`: 0.6 raw → 0 effective (static).

Witnesses: `bash-pure`.

Suggested correction: Scope guarantees to normal/catchable exits and ask whether the cleanup can be idempotent; no mandatory trap reset for simple EXIT handlers.

### F0363 — A three-answer science task scores only the cell-magnitude line

false_positive. Tasks: `wiedza-nauka`.

Source: `localbench/tasks/_grupy_ocena.py:125`, `localbench/tasks/_uzupelnienia.py:433`, `localbench/tasks/core.py:43`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The three active requirements all recognize expressions from the third reference line, e.g. `rzędu 10^13`, so the first two questions can both be wrong at full credit. Representative adult models are of order 10^13 cells; symbol and unit must be scored separately.[20]

- `wiedza-nauka` / `wrong-symbol-and-unit`: 1 raw → 1 effective (static).
- `wiedza-nauka` / `three-correct-lines`: 0 raw → 0 effective (static).

Suggested correction: Parse three nonempty lines; score K, wat/W and a defensible adult order of magnitude independently.

### F0364 — Geography names are not tied to their numbered categories

false_positive. Tasks: `wiedza-geografia`.

Source: `localbench/tasks/_uzupelnienia.py:431`, `localbench/tasks/core.py:56`, `localbench/tasks/__init__.py:204`.

Unlike the F0004/F0005 legacy keys this is a separate task, but the measurement mechanism is the same independent-presence check. A three-way permutation is all wrong despite containing all expected names.

- `wiedza-geografia` / `three-way-geography-permutation`: 1 raw → 1 effective (static).

Suggested correction: Parse and grade each numbered position, preserving diacritic aliases.

### F0365 — The complexity definition is replaced by a sorting example

wrong_expected. Tasks: `wiedza-informatyka`.

Source: `localbench/tasks/_uzupelnienia.py:432`, `localbench/tasks/core.py:67`, `localbench/tasks/__init__.py:204`.

O(n log n) is an asymptotic upper bound, not a particular sorting algorithm. The evaluator asks for unrelated example vocabulary, global word matches, and does not enforce per-concept answer lines.

- `wiedza-informatyka` / `definitions-no-sort-example`: 0 raw → 0 effective (static).
- `wiedza-informatyka` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Use a mathematical definition or clear verbal equivalent; score the three explanations in their own lines.

### F0366 — Planet-list vocabulary gives full credit for reverse order or extra Pluto

false_positive. Tasks: `basic-planety`.

Source: `localbench/tasks/_uzupelnienia.py:56`, `localbench/tasks/basics.py:20`, `localbench/tasks/_ext.py:104`.

The requested order and exclusion are explicit. The scorer checks only independent names, not sequence or list cardinality.[21]

- `basic-planety` / `reverse-eight-planets`: 1 raw → 1 effective (static).
- `basic-planety` / `pluto-appended`: 1 raw → 1 effective (static).

Suggested correction: Parse the requested comma-separated list, normalize aliases, and compare the full eight-entry sequence.

### F0367 — Molecular mass substring accepts a tenfold error

false_positive. Tasks: `basic-pierwiastek-h2o`.

Source: `localbench/tasks/_uzupelnienia.py:55`, `localbench/tasks/basics.py:28`, `localbench/tasks/basics.py:30`.

The grader checks the formula and substring 18. In the requested format, 180 u is a realistic tenfold error: the supplied rounded atomic masses give 18 u.

- `basic-pierwiastek-h2o` / `mass-180-units`: 1 raw → 1 effective (static).

Witnesses: `arithmetic`.

Suggested correction: Parse the mass in its named field and compare its value/unit; retain alternate subscript spellings.

### F0368 — Unit conversions are not bound to their labeled quantities

false_positive. Tasks: `basic-jednostki`.

Source: `localbench/tasks/_uzupelnienia.py:48`, `localbench/tasks/basics.py:31`, `localbench/tasks/basics.py:34`.

The accepted 2048-byte answer is wrong under both ordinary kilobyte conventions. The rubric can reuse the presence of 1000 from the metres answer as evidence for the bytes answer. The 1024 control separately shows that a KB-versus-KiB convention must be made explicit.

- `basic-jednostki` / `decimal-kilobyte-1024`: 1 raw → 1 effective (static).
- `basic-jednostki` / `wrong-byte-number-despite-metre-1000`: 1 raw → 1 effective (static).

Suggested correction: Specify kB (SI, decimal) versus KiB unambiguously; parse and grade each numbered slot separately.

### F0369 — HTML explanation grader cannot connect roles to the correct element

false_positive. Tasks: `basic-html`.

Source: `localbench/tasks/_uzupelnienia.py:46`, `localbench/tasks/basics.py:35`, `localbench/tasks/_ext.py:104`.

The answer can reverse metadata and visible section heading while matching both broad groups; two-sentence format does not fix the semantic inversion.

- `basic-html` / `reversed-html-elements`: 1 raw → 1 effective (static).

Suggested correction: Bind metadata to head and introductory section content to header; assess exactly two sentences if format matters.

### F0370 — Positive absolute-zero conversion still earns partial credit

accepted_partial_credit_defect. Tasks: `wiedza-h-przeliczniki`.

Source: `localbench/tasks/etap28_3.py:206`, `localbench/static_eval.py:122`.

The Celsius magnitude group can match 273.15 without its required negative sign. The supplied positive answer earns .75 counted credit; an unrelated horsepower spelling is the missing group in the exact replay.

- `wiedza-h-przeliczniki` / `positive-celsius-absolute-zero`: 0.75 raw → 0.75 effective (static).

Suggested correction: Require a parsed signed Celsius value and evaluate each reason independently.

### F0371 — Historical date prompt presupposes a second mismatch it does not establish

prompt_ambiguity. Tasks: `wiedza-v-daty`.

Source: `localbench/tasks/etap28_3.py:235`, `localbench/static_eval.py:122`.

The Julian/Gregorian example changes the named month, not the year. As its own reference concedes, a different Columbus voyage does not establish a mismatch for the named event. The grader also accepts the alternative that says there is no second demonstrated mismatch.

- `wiedza-v-daty` / `effective-reference`: 1 raw → 1 effective (static).
- `wiedza-v-daty` / `dates-and-no-second-discrepancy`: 1 raw → 1 effective (static).

Suggested correction: Ask for the four dates and calendar conventions without assuming two wrong years; score exact days and a coherent explanation of actual ambiguities.

### F0372 — Two-significant-digit year rubric includes an incorrect rounding alias

false_positive. Tasks: `wiedza-u-pierwiastek`.

Source: `localbench/tasks/etap28_3.py:266`, `localbench/static_eval.py:122`.

Exact arithmetic gives 31,536,000 seconds, which rounds to 3.2×10^7. An answer deliberately rounding to 3.1×10^7 can match the dedicated 3.1 alias and all other requirements.

- `wiedza-u-pierwiastek` / `rounds-down-incorrectly`: 1 raw → 1 effective (static).

Witnesses: `arithmetic`.

Suggested correction: Parse the rounded result as a number and compare with 3.2×10^7; assess the other subparts separately.

### F0373 — Decibel reference mistakes power doubling for loudness doubling

wrong_expected. Tasks: `wiedza-h-skala-log`.

Source: `localbench/tasks/etap28_8.py:555`, `localbench/static_eval.py:122`.

The 30 dB intensity-ratio explanation is correct. A 3 dB increase approximately doubles intensity, not perceived loudness; the latter is often approximated by a 10 dB change in comparable conditions, not an exact universal mapping.[22]

- `wiedza-h-skala-log` / `effective-reference`: 1 raw → 1 effective (static).
- `wiedza-h-skala-log` / `sound-intensity-versus-perception`: 0.75 raw → 0.75 effective (static).

Witnesses: `arithmetic`.

Suggested correction: Score logarithmic ratio and the power/perception distinction independently; do not hard-code 3 dB as perceived doubling.

### F0374 — Closest event pair contradicts the printing date range in gold

wrong_expected. Tasks: `wiedza-h-daty-porzadek`.

Source: `localbench/tasks/etap28_8.py:598`, `localbench/static_eval.py:122`.

At every integer date in the gold range 1440–1455, printing is at most 13 years from 1453. The proposed closest pair 1453–1492 is 39 years apart. The range straddles 1453, so a specific convention is also needed for unambiguous order.

- `wiedza-h-daty-porzadek` / `effective-reference`: 1 raw → 1 effective (static).
- `wiedza-h-daty-porzadek` / `chronology-under-gutenberg-1440`: 1 raw → 1 effective (static).

Witnesses: `arithmetic`.

Suggested correction: State a printing convention in the prompt (e.g. Gutenberg’s development c. 1440) or allow justified alternatives; choose printing and Constantinople for that range.

### F0375 — Pool task requires a number without giving numeric dimensions

prompt_ambiguity. Tasks: `wiedza-u-fizyka-szacowanie`.

Source: `localbench/tasks/etap28_8.py:696`, `localbench/static_eval.py:122`.

The exercise supplies variable quantities but no metre values. Gold introduces 25×10×2 without labeling it as an example, and grading includes 500 as a required group. The symbolic answer is complete as far as the supplied data allow.

- `wiedza-u-fizyka-szacowanie` / `symbolic-pool-capacity`: 0.6 raw → 0 effective (static).
- `wiedza-u-fizyka-szacowanie` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Give numerical dimensions and specify a rectangular pool, or grade the formula and density reasoning without the spurious 500 constant.

### F0376 — Newton–joule–watt reference shows only one lift time

instruction_mismatch. Tasks: `wiedza-u-jednostki-pochodne`.

Source: `localbench/tasks/etap28_8.py:742`, `localbench/static_eval.py:122`.

The prompt explicitly requests an example of lifting to one metre in different times. Gold keeps one lift time, and the grader has no independent comparison criterion. A single example deserves partial, not full, credit.

- `wiedza-u-jednostki-pochodne` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Show two durations at fixed mass and height; assess invariant work and inverse dependence of average power on duration.

### F0377 — XPath grading keys on the combined predicate spelling

false_negative. Tasks: `xml-xpath`.

Source: `localbench/tasks/_grupy_ocena.py:43`, `localbench/tasks/_uzupelnienia.py:445`, `localbench/tasks/formats.py:110`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The alternate query uses absolute path, double quotes, two equivalent filter predicates and legal expression whitespace. Both queries return Dune then Solaris in the prompt structure and exclude a 1960 boundary book in the independent lxml fixture.[23]

- `xml-xpath` / `two-equivalent-predicates`: 0 raw → 0 effective (static).
- `xml-xpath` / `combined-predicate-formatted`: 1 raw → 1 effective (static).

Witnesses: `xml-in-memory`.

Suggested correction: Compare selected nodes in controlled sample documents; preserve the required `XPath:` wrapper independently of syntax.

### F0378 — XPath reference confuses a descendant query with a mandatory full traversal

wrong_expected. Tasks: `xml-v-xpath-os-pulapka`.

Source: `localbench/tasks/etap28_1.py:355`, `localbench/static_eval.py:122`.

Both XPath expressions return one node in the prompt. The standard supplies semantics and no fixed optimizer rule; a BaseX implementation documents descendant-to-child rewrites based on database statistics. `//item` is convenient, not syntactically required if the descendant axis is written explicitly.[24]

- `xml-v-xpath-os-pulapka` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-v-xpath-os-pulapka` / `implementation-conditional-optimization`: 1 raw → 1 effective (static).

Suggested correction: Teach the possible traversal cost and unknown-depth use case without a guarantee about scans or index use.

### F0379 — XSD all restrictions depend on schema version

wrong_expected. Tasks: `xml-v-xsd-sequence-all`.

Source: `localbench/tasks/etap28_5.py:764`, `localbench/static_eval.py:122`.

The reference asserts all members must appear at most once and grouping cannot be nested, without stating XSD 1.0. XSD 1.1 relaxes maxOccurs for particles and permits constrained references to other all groups, not arbitrary nested choice or sequence.[25][26]

- `xml-v-xsd-sequence-all` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-v-xsd-sequence-all` / `xsd-10-and-11-distinguished`: 1 raw → 1 effective (static).

Suggested correction: Pin XSD 1.0 in the prompt and the rubric, or expect the two version-specific answers.

### F0380 — Formatting whitespace can be real XPath text nodes

wrong_expected. Tasks: `xml-v-xpath-atrybut-tekst`.

Source: `localbench/tasks/etap28_5.py:787`, `localbench/static_eval.py:122`.

The reference correctly distinguishes direct text and descendants, then wrongly generalizes that whitespace-only input gives an empty answer. The independent lxml fixture returns two indentation text nodes for a book containing only a nested title plus indentation. Whitespace stripping performed before XPath is a separate condition.[23]

- `xml-v-xpath-atrybut-tekst` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-v-xpath-atrybut-tekst` / `xpath-direct-text-including-indent`: 1 raw → 1 effective (static).

Witnesses: `xml-in-memory`.

Suggested correction: State that there must be no direct text nodes in the input tree; add compact versus indented fixtures.

### F0381 — Failed XInclude resource is not silently ignored under the recommendation

wrong_expected. Tasks: `xml-v-xinclude`.

Source: `localbench/tasks/etap28_5.py:834`, `localbench/static_eval.py:122`.

Ordinary parsing and XInclude processing are separate; a schema may allow the unexpanded element but validation is schema-dependent. After inclusion is enabled, a resource error uses an allowed fallback or gives a fatal error if there is none. The last active group favors silent ignoring. No resource access was tested.[27]

- `xml-v-xinclude` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-v-xinclude` / `explicit-processing-and-fallback`: 1 raw → 1 effective (static).

Suggested correction: Explain how validation order and schema determine the original symptom, then test resource-error/fallback behavior only on controlled in-memory fixtures.

### F0382 — The minimal XPath tree is not a uniquely recovered original

prompt_ambiguity. Tasks: `xml-u-rekonstrukcja-dokumentu`.

Source: `localbench/tasks/etap28_5.py:858`, `localbench/static_eval.py:122`.

The reference tree is a valid minimal construction for the three paths. A distinct tree with two siblings named b exposes the same three paths. Arbitrary XPath can include axes or predicates outside the name-segment algorithm, so require a restricted input language and state that the result is a minimal representative.

- `xml-u-rekonstrukcja-dokumentu` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-u-rekonstrukcja-dokumentu` / `minimal-tree-with-nonuniqueness`: 0.83 raw → 0.83 effective (static).

Witnesses: `xml-nonuniqueness`.

Suggested correction: Define simple absolute child-name inputs and ask for a minimal realizing tree; provide positions/values/order if faithful reconstruction is required.

### F0383 — The XSD mixed-content example blurs text and an element named text

wrong_expected. Tasks: `xml-u-mieszany-model`.

Source: `localbench/tasks/etap28_5.py:883`, `localbench/static_eval.py:122`.

The schematic text branch in the reference is misleading. A mixed complex type already permits interleaved character data; its element particles describe child elements, not a synthetic text child.[26]

- `xml-u-mieszany-model` / `effective-reference`: 1 raw → 1 effective (static).

Suggested correction: Use a valid XSD example with only b and i in the choice, and preserve meaningful whitespace/order during processing.

### F0384 — ElementTree clear alone leaves processed records attached

wrong_expected. Tasks: `xml-u-streaming-bardzo-duzy`.

Source: `localbench/tasks/etap28_5.py:909`, `localbench/static_eval.py:122`.

Streaming alternatives can be bounded; the concern is specifically the reference’s interchangeable recommendation to free a node with `elem.clear()`. In a 1,000-record synthetic ElementTree witness, clear-only leaves 1,000 empty children attached; clear-plus-remove leaves zero with the same sum. This is not a measured 5 GB memory ceiling.[28]

- `xml-u-streaming-bardzo-duzy` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-u-streaming-bardzo-duzy` / `tree-free-record-stream`: 0.83 raw → 0.83 effective (static).

Witnesses: `xml-in-memory`.

Suggested correction: Name the chosen XML library and its retention management explicitly; support SAX/StAX without requiring an element-clearing method, or test detachment when iterparse builds a tree.

### F0385 — CDATA reference prints a malformed terminator

wrong_expected. Tasks: `xml-h-cdata-a-encje`.

Source: `localbench/tasks/etap35_h.py:894`, `localbench/static_eval.py:122`.

The sample prints `]]` without the final `>`, despite later naming the correct terminator. Parsing the minimal form gives an unclosed CDATA error; adding `>` yields the expected text.[29]

- `xml-h-cdata-a-encje` / `effective-reference`: 1 raw → 1 effective (static).
- `xml-h-cdata-a-encje` / `valid-cdata-and-entities`: 1 raw → 1 effective (static).

Witnesses: `xml-in-memory`.

Suggested correction: Fix the literal example and independently check both syntaxes and the exact forbidden terminator.

### F0386 — Option Strict On does not universally force explicit local types

wrong_expected. Tasks: `vb-podstawy`.

Source: `localbench/tasks/dotnet_arch_bi.py:561`, `localbench/static_eval.py:122`.

Option Infer On enables a local initialized by `Dim x = 42` to infer Integer even with Strict On. No initializer or Infer Off has separate rules. The compiled VB witness confirms System.Int32 under both options On.[30]

- `vb-podstawy` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-podstawy` / `even-sum-and-inference`: 1 raw → 1 effective (static).

Witnesses: `vb-framework-vbc`.

Suggested correction: Contrast explicit `As Integer` against initialized inference and the uninferred case; keep scoring the even-number function independently.

### F0387 — Manual VB AddHandler is not required by a declarative wiring question

accepted_partial_credit_defect. Tasks: `vb-procedury-zdarzenia`.

Source: `localbench/tasks/dotnet_arch_bi.py:584`, `localbench/static_eval.py:122`.

The prompt specifically asks for WithEvents plus Handles and the C# counterpart. The effective rubric’s AddHandler group is an extra requirement; an otherwise complete declarative solution can lose only that fraction, not be rejected.[31]

- `vb-procedury-zdarzenia` / `declarative-and-csharp-only`: 0.75 raw → 0.75 effective (static).

Suggested correction: Make AddHandler an optional contrast and independently assess legal WithEvents/Handles and C# += syntax.

### F0388 — Strict Off permits narrowing, not unconditional failure or zero for text

wrong_expected. Tasks: `vb-h-option-strict`, `vb-v-option-strict`.

Source: `localbench/tasks/etap28_9.py:415`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_v.py:772`.

Implicit conversion from Object to Integer with runtime value "42" yields 42; "0" yields zero and "abc" throws InvalidCastException in the independent VB probe. This is a conversion, not necessarily late-bound member lookup. One gold says every String fails; the other endorses an unqualified zero-on-error implication.[32]

- `vb-h-option-strict` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-h-option-strict` / `narrowing-versus-late-binding`: 1 raw → 1 effective (static).
- `vb-v-option-strict` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-v-option-strict` / `strict-off-does-not-suppress-failure`: 1 raw → 1 effective (static).

Witnesses: `vb-framework-vbc`.

Suggested correction: Explain parseable/invalid strings separately, treat Strict On as prohibiting the implicit narrowing, and ask for alternate explanations when a specific application sees zero.

### F0389 — Using guarantees an attempt to dispose, not successful resource release

wrong_expected. Tasks: `vb-v-idisposable-sr`.

Source: `localbench/tasks/etap28_9.py:440`, `localbench/static_eval.py:122`.

Gold mostly treats an exception in the method body; the prompt says release itself throws. Under a simple Using/Finally wrapper, Dispose’s exception escapes and can replace a prior body exception, as the audit-owned two-exception program demonstrates. An unconditional no-throw claim also needs a resource-specific mechanism.[33]

- `vb-v-idisposable-sr` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-v-idisposable-sr` / `using-exception-preservation`: 0.83 raw → 0.83 effective (static).

Witnesses: `vb-framework-vbc`.

Suggested correction: Distinguish body and disposal failures, explain propagation/masking and specify error recording or handling consistent with the resource contract.

### F0390 — IEnumerable does not encode deferred execution, and a closure is optional

wrong_expected. Tasks: `vb-u-linq-odroczone`.

Source: `localbench/tasks/etap28_11.py:260`, `localbench/static_eval.py:122`.

A materialized List implements IEnumerable, while some operators evaluate immediately. A change in the source without any captured variable is enough for repeated deferred queries to differ. Gold wrongly assigns the property to the signature and asks every answer for a closure.[34]

- `vb-u-linq-odroczone` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-u-linq-odroczone` / `deferred-query-without-closure`: 0.67 raw → 0.67 effective (static).

Suggested correction: Assess the actual operators, timing, mutable source and materialization; do not require a closure unless prompt data include one.

### F0391 — Generic lists do not automatically box structures

wrong_expected. Tasks: `vb-u-struktura-kopia`.

Source: `localbench/tasks/etap28_11.py:286`, `localbench/static_eval.py:122`.

The reference’s final rule says a structure in any non-array collection is boxed. Generic List(Of T) stores T, including structures, without obligatory boxing. The task requests two fixes and the rubric instead separately favors class, immutability, and a boxing mention.[35]

- `vb-u-struktura-kopia` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-u-struktura-kopia` / `two-fixes-generic-value-storage`: 0.83 raw → 0.83 effective (static).

Suggested correction: Accept ByRef and returning a modified value; distinguish generic storage from converting a structure to Object or an interface where boxing can occur.

### F0392 — Moving the check inside a WinForms Invoke delegate cannot create a valid handle

wrong_expected. Tasks: `vb-u-watki-a-forma`.

Source: `localbench/tasks/etap35_u.py:798`, `localbench/static_eval.py:122`.

InvokeRequired may report False before a handle exists, and Invoke can fail before calling its delegate if no valid handle is found. The latter is a separate predispatch failure, so gold’s universal in-delegate check does not close it.[36][37]

- `vb-u-watki-a-forma` / `effective-reference`: 1 raw → 1 effective (static).
- `vb-u-watki-a-forma` / `marshal-in-valid-lifetime`: 0.75 raw → 0.75 effective (static).

Suggested correction: Plan marshaling after UI handle/context establishment and coordinate shutdown; check disposal state as needed but do not treat a precheck as a lifetime guarantee.

### F0393 — VB rejects mixed On Error and Try at compile time

wrong_expected. Tasks: `vbnet-h-on-error-i-wyjatki`.

Source: `localbench/tasks/etap35_h.py:642`, `localbench/static_eval.py:122`.

Gold correctly says not to combine them in one procedure but gives an incompatible runtime explanation (ignored or disables Try). The independent audit-owned VB sample fails compilation with BC30544 on both statements.[38]

- `vbnet-h-on-error-i-wyjatki` / `effective-reference`: 1 raw → 1 effective (static).
- `vbnet-h-on-error-i-wyjatki` / `compile-time-mixing-diagnostic`: 0.75 raw → 0.75 effective (static).

Witnesses: `vb-framework-vbc`.

Suggested correction: Lead with compiler diagnostic; use separate methods for legacy isolation or migrate to structured exception handling.

## Closed leads not counted as new findings

- `v-top-macierz-fibonacci`: Neighboring integer was rejected with raw/effective 0. Exact comparison works for this control; the binary64 equality witness is not a grader defect.

## Task coverage

| Task key | Disposition | Finding IDs | Note |
|---|---|---|---|
| `prog-solid` | no_specific_issue_found |  | Reference omits the closed-to-modification half of OCP and abbreviates SRP/DIP; check whether grading binds each definition to its letter. |
| `prog-git` | no_specific_issue_found |  | Soft reset preserves the working tree, but cherry-pick/rebase and blame are not concrete commands with ranges/line selection as requested. |
| `prog-http` | finding | F0317 | Required adjacent comma fragments conflict with the prescribed four lines; reference has no usage examples. |
| `prog-wzorce` | no_specific_issue_found |  | The three fixed scenarios map to C/B/A; compare regex policy to the prescribed mapping format, not arbitrary order or punctuation. |
| `prog-big-o` | finding | F0320 | Dictionary membership is expected average O(1), not an unconditional bound; test position binding independently of numeric text. |
| `prog-testowanie` | finding | F0318 | Reference incorrectly equates HTTP unit testing with real network access; literal phrases enforce that explanation. |
| `prog-baza-danych` | finding | F0319 | Reference lists dirty read next to phantom under READ COMMITTED; those are distinct isolation guarantees. |
| `prog-bezpieczenstwo` | no_specific_issue_found |  | Reviewed only defensively: parameter binding, contextual output encoding and password hashing; no attack reproduction. |
| `prog-async` | finding | F0321 | Rough workload advice is not the requested distinction between suspension/concurrency and threads; verify grading of a concrete contrast. |
| `prog-api-design` | no_specific_issue_found |  | Reference covers the three endpoints, but exact URI/verb/status policy may penalize semantically valid alternatives; inspect effective predicate. |
| `prog-debug-strategia` | no_specific_issue_found |  | Reference proposes bounded diagnosis, reproduction, isolation and verification; keywords cannot establish sequence or confirm any production symptom. |
| `prog-czyszczenie-kodu` | no_specific_issue_found |  | Meaningful names, direct iteration and identity comparison are three independent changes; check acceptance of concrete rewrite wording. |
| `solid-srp-refactor` | no_specific_issue_found |  | Four collaborators plus thin orchestrator satisfy requested split; do not generalize a suffix/class-name match into SRP correctness. |
| `solid-ocp` | finding | F0011 | Registry supports new strategies without branching; assess callable convention and tests separately from architectural intent. |
| `solid-lsp-isp` | no_specific_issue_found |  | Robot cannot satisfy eat contract; reference interface sketch uses Protocol without import, and prose grader does not compile it. |
| `clean-refactor` | finding | F0011 | Reference preserves common valid-input behavior but lacks malformed-item handling; prompt leaves error policy and interface preservation unclear. |
| `clean-naming` | finding | F0322 | Reference and rubric favor optional naming of a specific numeric literal, even though three other concrete changes are possible. |
| `clean-bledy` | finding | F0011 | Reference wraps OSError with context, but UTF-8 decoding error is a separate distinction; check fixture scope rather than assuming a blanket exception contract. |
| `gh-znajdz-zmienna-srodowiskowa` | no_specific_issue_found |  | Historical configuration location and unpinned moving target require a source-version check; prefer documented standard-library logging if the env hook is absent. |
| `gh-znajdz-mechanizm-retry` | finding | F0323 | Reference omits a retry-count example and retry count is not inherently total attempts; vague reference to the docs needs a pinned example. |
| `gh-znajdz-konfiguracje` | finding | F0323 | Reference contains literal ellipses; fetching repository Contents metadata is not itself decoding and parsing TOML. |
| `gh-pr-analiza` | finding | F0323 | Merged-only does not cover every closed PR; reference omits required listing fields and target repo on the number-only view. |
| `edge-timezone` | finding | F0324 | Correct spring gap and useful UTC storage advice; literal-reference grading can reject alternate hour notation and a clarification about validation. |
| `edge-regex-catastrophic` | no_specific_issue_found |  | Reviewed engine semantics and defensive simplification only; did not time the pathological input. |
| `basic-fizzbuzz-slownie` | no_specific_issue_found |  | Reference distinguishes both-multiple branch in its first sentence; second sentence is imprecise in isolation given FizzBuzz precedence. |
| `basic-zmienne` | no_specific_issue_found |  | Reassignment versus object mutation is the important distinction; check whether correct answers must supply an unrequested object caveat. |
| `basic-http-get` | finding | F0325 | URL/body are conventions rather than two protocol-level requirements; HTTP method semantics give a valid alternative answer. |
| `prog-u-bariera-pamieci` | no_specific_issue_found |  | For ordinary shared C/C++ state, emphasize data-race semantics; release/acquire fixes publication. No claim about reproducing a stale read on this host. |
| `prog-h-wyszukiwanie-binarne-zla-granica` | no_specific_issue_found |  | Progress failure at mid=lo is real; a complete lower-bound membership version also needs end check, not just a loop update. |
| `prog-v-akumulacja-bledu-zmiennoprzecinkowego` | no_specific_issue_found |  | Rounding/nonassociativity explanation sound; universally better sorted summation and never using exact equality are too broad. |
| `prog-u-hash-i-degeneracja` | no_specific_issue_found |  | Reviewed capped range, load factor and defensive keyed hashing; no adversarial key generation or workload run. |
| `prog-h-usuwanie-z-listy-w-petli` | finding | F0326, F0014 | The allegedly successful input still retains an even value; compare both exact input/output pairs independently. |
| `prog-v-wyscig-przy-tworzeniu-pliku` | no_specific_issue_found |  | Atomic exclusive creation is the specific remedy for overwrite race; it is not proof that a completed file is already visible after reservation. |
| `prog-u-limit-pamieci-i-struktura` | no_specific_issue_found |  | Unbounded key state and externally killed process are distinct; SIGKILL/OOM diagnosis needs platform evidence, and LRU is not a drop-in exact aggregate. |
| `prog-h-porownanie-float` | finding | F0327 | Python double example is valid; C binary32 result can be true, so the prompt cannot assert it is always false. |
| `prog-v-timeout-nie-przerywa` | no_specific_issue_found |  | Timeout produces ambiguous outcome; cancellation is cooperative, not guaranteed rollback, and operation IDs help when offered by the service. |
| `prog-u-wspoldzielony-licznik-watki` | no_specific_issue_found |  | Read/modify/write lost updates and scoped alternatives valid; lock-free and faster are not universal properties nor is the deficit the interleaving count. |
| `prog-v-kolejnosc-blokad` | no_specific_issue_found |  | Global consistent acquisition order excludes circular waits for covered locks; timeout and retries have separate progress properties. |
| `prog-u-lock-a-await` | no_specific_issue_found |  | Holding a correctly shared lock across I/O serializes waiters; releasing it requires preserving shared-state invariants, not moving I/O blindly. |
| `prog-h-lock-po-await` | finding | F0328 | Suspension does not release a correctly shared async lock; prompt lacks details to determine lock misuse, and reference asserts wrong mechanism. |
| `prog-h-float-w-kluczu` | finding | F0329 | Unequal float values explain observed miss; dictionary key matching is not raw bit comparison, as signed zero shows. |
| `mat-mnozenie` | finding | F0333 | Independent row-dot-column result; inspect whether grader checks matrix shape and result position rather than all four numbers anywhere. |
| `mat-mnozenie-nieprzemienne` | finding | F0332 | Multiplication by the swap matrix exchanges columns on right and rows on left; check that labels bind orientation to values. |
| `mat-mnozenie-2x3` | no_specific_issue_found |  | 2×3 by 3×2 yields a 2×2 result; verify ordered rows and check whether work shown can conceal wrong final answer. |
| `mat-wyznacznik-2x2` | finding | F0017 | Independent determinant −14; test exact requested format, ASCII/Unicode minus and unordered-looking detail separately. |
| `mat-wyznacznik-3x3` | finding | F0017 | Independent determinant −3; exact regex alternatives differ only in order across hash seeds. |
| `mat-transpozycja` | finding | F0333 | Transpose maps each original column to one resulting row; check shape recognition independent of correct flattened numbers. |
| `mat-macierz-odwrotna` | no_specific_issue_found |  | Determinant 10 and rational inverse sound; decimal commas conflict visually with list element commas, and exact fractions/scaled notation need a control. |
| `mat-uklad-macierzowy` | no_specific_issue_found |  | Solution (3,1) satisfies both equations; check literal label binding. |
| `mat-rzad` | finding | F0330 | Rank 2; prompt requests just the labeled number, but evaluator requires two verbatim explanatory fragments and not the number itself. |
| `mat-sl-rzad-kolumn` | finding | F0017 | Trace of the fixed 2×2 is 5; key name mentions rank but visible prompt asks for trace. |
| `mat-wartosci-wlasne` | no_specific_issue_found |  | Eigenvalues 1 and 3 form an unordered multiset; subscript labels only impose display format unless assignment specified. |
| `mat-obrot` | no_specific_issue_found |  | Matrix maps [1,0] to [0,1]; check vector shape and literal format independently. |
| `mat-macierz-jednostkowa` | finding | F0331 | Reference multiplication and identity definition correct; literal Polish exact wording is not necessary to express them. |
| `mat-det-kod` | finding | F0011 | Recursive positive-order determinant is sound; 0×0 is a boundary and should be specified if “any size” is intended. |
| `mat-mnozenie-kod` | finding | F0011 | Reference correctly uses shared dimension for valid nonempty matrices; ragged/incompatible/empty policy is not specified. |
| `v-top-mnozenie-macierzy` | no_specific_issue_found |  | Trace equals 69; distinguish correct output from whether fixture can show that multiplication happened. |
| `u-top-det-macierz` | no_specific_issue_found |  | Determinant −1 and first inverse row (0,0,1) verified by row product with A. |
| `v-top-macierz-fibonacci` | no_specific_issue_found |  | Exact F101 via integer recurrence; test neighboring integer without float rounding. |
| `mac-h-uklad-liniowo-zalezny` | no_specific_issue_found |  | Rank comparison supplies both cases; reference final “must be parameterized” only applies to consistent case, not empty solution set. |
| `mac-u-mnozenie-macierzy-kolejnosc` | finding | F0334 | Costs 75,000 and 7,500,000 verified; cheapest immediate product is not a general optimizer. |
| `mac-h-wyznacznik-sumy-nie-jest-suma` | no_specific_issue_found |  | For I+I result 4; determinant is linear in one fixed row/column at a time, homogeneous of degree n overall. |
| `mac-v-rzad-a-istnienie-rozwiązania` | no_specific_issue_found |  | Standard rank criterion sound; zero det excludes unique solutions, not consistency. |
| `mac-u-idempotentna-i-rzut` | no_specific_issue_found |  | Projection example and square correct; prompt does not require a spectral characterization and projections need not be orthogonal. |
| `mac-h-odwrotnosc-iloczynu` | no_specific_issue_found |  | Order reversal proof sound; reference provides an example pair but not numeric products, and rubric ties proof to incidental analogy vocabulary. |
| `mac-v-wektory-wlasne-macierzy-osobliwej` | finding | F0335 | Reference assigns wrong eigenvector to zero eigenvalue; rank-one image is not in general an idempotent projection. |
| `mac-u-wartosci-wlasne-potegi` | finding | F0336 | Eigenvector power rule unconditional, diagonalization not necessary, and without dimension/source spectrum qualification do not assume only two values. |
| `mac-v-transpozycja-a-obrot` | finding | F0337 | Transpose = inverse via orthogonality; determinant ±1 alone gives no bound on norm or condition number. |
| `mac-u-macierz-odwrotna-nie-istnieje` | no_specific_issue_found |  | Distinguish exact singularity, numerical rank/condition estimates and residual; a small determinant alone is scale dependent. |
| `macierze-h-sluch-wierszy` | no_specific_issue_found |  | Four entries unconstrained; trace/determinant do not fix matrix. Eigenbasis reconstructs only when two independent eigenvectors exist. |
| `bash-logi-bledow` | finding | F0349 | Gold splits ls output and counts matching lines, not repeated ERROR occurrences on a line; fixture has neither case and checks only stdout substrings. Windows Bash launch is F0295 overlap, not a new mechanism. |
| `bash-bezpieczny-skrypt` | finding | F0351 | Static grader rewards find/assignment spellings and does not run missing-argument, invalid-path, or output cases; a glob loop can satisfy the prompt without those spellings. Gold counts newline-delimited names. |
| `bash-przetwarzanie` | finding | F0350 | Fixture has db1=2 and db2=1; substring checks do not enforce descending order or complete stdout. Windows Bash launch is F0295 overlap. |
| `pwsh-procesy` | finding | F0352 | Gold and effective phrases omit conversion of byte-valued WS to MB; a calculated WS property and -Property syntax meet the prompt but lose the exact sort phrase. |
| `pwsh-pliki` | finding | F0353 | Gold relies on default display, does not restrict filesystem results to files, and the rubric ignores explicit Name/Length projection; -File is material for a directory ending in .log. |
| `pwsh-erroraction` | finding | F0354 | The effective reference is prose about preference semantics, not the requested try/catch/finally script; a script that logs the exception message and exits 1 lacks the three prose fingerprints. |
| `cmd-petla` | no_specific_issue_found |  | Alternative full-path output with %%~ff plus %%~zf is not the same as the requested filename alone; no format-based counterexample retained. Effective groups check modifiers but not wildcard or no-match behavior. |
| `cmd-zmienne` | finding | F0355 | The FOR /F command runs in a separate command shell; the reference looks at the caller's status and overwrites PLIKI for each line. Separate status from listings and specify whether all lines must be captured. |
| `cli-jq` | finding | F0356 | Rubric hard-codes reverse[] instead of checking output; sort_by(-.size) is equivalent for numeric sizes and avoids reversing an already-sorted array. |
| `cli-grep-ripgrep` | finding | F0357 | The reference's --count-matches mode outputs counts, not line numbers, in spite of -n; prompt's count-only and line-number requests conflict for single mode. |
| `cli-xargs` | finding | F0358 | Reference contains literal ellipsis and neither sorts, selects ten, nor prints; static requirements check filename transport but not those declared outputs. No deletion executed. |
| `bash-h-ifsciezka` | no_specific_issue_found |  | Unquoted parameter expansion is split, then may be globbed; quoting or Bash [[ ]] handles the literal comparison. The stated example is sound for usual IFS. |
| `bash-v-set-e` | finding | F0360 | Reference conflates subshells with exceptions to errexit and explains a no-pipefail case despite the premise; distinguish tested contexts, inherited option state and separate aggregate pipeline status. |
| `bash-u-xargs` | no_specific_issue_found |  | The reference correctly identifies tokenization and option confusion but its *.txt example changes the selected inputs; no destructive or security probe was attempted. |
| `bash-h-ifs-rozszerzenie` | no_specific_issue_found |  | Word splitting is correct; pathname expansion follows. Quoting a whole scalar prevents splitting but does not reconstruct the original list; valid explanation need not speculate about repair. |
| `bash-h-kod-wyjscia-potoku` | finding | F0359 | Without pipefail the last stage's grep status controls if; with it the rightmost nonzero stage wins. Rubric's “pierwszy niezerowy” is unqualified and optional relative to the prompt. |
| `bash-h-glob-vs-regex` | no_specific_issue_found |  | Use nullglob with an array length check or guarded loop; with no matches ls otherwise lists cwd. Extglob alone still leaves an unmatched pattern literal; one working answer need not describe all alternatives. |
| `bash-v-pulapka-cd-w-skrypcie` | no_specific_issue_found |  | source runs in caller environment; execution in a child or grouping the sourced operations in a subshell avoids state leakage. Local variables apply within functions, not arbitrary sourced top-level code. |
| `bash-v-cytowanie-w-find-exec` | finding | F0361 | GNU find batches -exec … {} + to stay within command-line limits and passes each pathname as a distinct argument; reference implies blanket ARG_MAX failure and redundant pathname escaping. |
| `bash-v-pulapka-trap` | finding | F0362 | Cleanup cannot cover SIGKILL or abrupt power loss; a signal handler may need to exit rather than resume, and resetting EXIT is not a universal requirement. Harmless local witness only. |
| `bash-u-rownoleglosc-bezpieczna` | no_specific_issue_found |  | xargs -P bounds concurrency, but 123 summarizes a restricted set of child exits and does not give per-job status. Record status per work item; no real workload executed. |
| `bash-u-ciasteczka-bezpieczne` | no_specific_issue_found |  | The reference's inline Authorization argument conflicts with the no-process-list requirement. Note the contradiction only; no token, live request, or credential-handling probe. |
| `bash-u-bezpieczne-usuwanie` | no_specific_issue_found |  | Selection depth, name transport and nonempty variable checks are not proof of target identity; +30 is based on truncated day counts, not an exact 30-day cutoff. No deletion attempted. |
| `bash-v-domyslna-a-pusta-zmienna` | no_specific_issue_found |  | Colon form covers unset or null, non-colon form only unset. Standard explanation and examples agree with parameter expansion semantics. |
| `bash-u-while-read-podpowloka` | no_specific_issue_found |  | Default pipeline subshell explains lost counter; redirect file or use process substitution. lastpipe is qualified by job-control conditions and is not required here. |
| `bash-h-ifs-i-spacje` | no_specific_issue_found |  | Direct glob does not resplit generated pathnames; NUL-delimited traversal is another solution. Rubric asks for multiple technique phrases even though one working repair is enough. |
| `wiedza-stolice` | finding | F0004 | F0004 overlap: place-name presence cannot bind each capital to its country or enforce four lines. No independent novelty claimed for the same swapped-pairs mechanism. |
| `wiedza-daty` | finding | F0005 | F0005 overlap: the three years are correct but their set can receive full credit with wrong ordering; keep as legacy coverage. |
| `wiedza-nauka` | finding | F0363 | All three effective groups are near-duplicates for the cell magnitude; neither first nor second answer is assessed. Gold calls 10^13 a bilion even though the Polish long-scale word denotes 10^12. |
| `wiedza-geografia` | finding | F0364 | Wisła, Rysy and Śniardwy are the intended names; presence does not map them to numbered questions. Geography uses the summit on Poland's border, not the higher Slovak summit of the same massif. |
| `wiedza-informatyka` | finding | F0365 | The reference gives an example, not a definition of O(n log n); the keyword grader does not bind concepts to lines and can miss a mathematical definition without a sorting example. |
| `basic-stolica-francji` | no_specific_issue_found |  | Plain Paryż is the correct city but does not satisfy the explicit format; the single alias group also cannot distinguish a negated answer. |
| `basic-planety` | finding | F0366 | Gold order is sound, but the scorer checks presence independently; an exact-format list with reversed order or Pluto appended should not earn full credit. |
| `basic-pierwiastek-h2o` | finding | F0367 | The correct formula is H₂O and mass is 18 u with the given rounded masses; separate formula/mass checks do not establish explicit labels or units by themselves. |
| `basic-jednostki` | finding | F0368 | Decimal 1000 bytes, not 1024 bytes, is the KB result; 1024 refers to KiB. Merely recognizing the numbers does not bind them to their three conversions. |
| `basic-html` | finding | F0369 | Head metadata versus introductory header content is a good contrast, but two keyword buckets cannot enforce the difference being stated in the correct direction or in two sentences. |
| `wiedza-h-przeliczniki` | finding | F0370 | The negative Celsius sign is essential; accepting unsigned 273,15 as a substring can credit a positive absolute zero. The metric horsepower and 1024-byte KiB are consistent. |
| `wiedza-v-daty` | finding | F0371 | Only the October Revolution has the demonstrated label/calendar mismatch, and the year is still 1917. Gold's alternate Columbus expedition explicitly does not establish the second discrepancy the prompt presupposes; year keywords do not require exact days. |
| `wiedza-u-pierwiastek` | finding | F0372 | 31,536,000 seconds rounds to 3.2×10^7 at two significant digits; 3.1 is a faulty rubric alias. Exact powers and twofold comparison are otherwise sound. |
| `wiedza-h-skala-log` | finding | F0373 | The reference correctly gives a 1000-fold intensity ratio but confuses acoustic power doubling (+3 dB) with perceived loudness (often roughly +10 dB for doubling, under qualified conditions). |
| `wiedza-h-jednostki-ciśnienie` | no_specific_issue_found |  | Bar, 100000 Pa and meteorological hPa are consistent. The grader tests the identification and use, not the historical or practical motivation. |
| `wiedza-h-daty-porzadek` | finding | F0374 | Using the reference's own Gutenberg range, printing is closer to 1453 than the 39-year Constantinople–Columbus pair. The range straddles 1453; fix the intended date/convention before requiring a unique ordering. |
| `wiedza-v-wielkie-liczby` | no_specific_issue_found |  | The 12/9 zero counts are right when comparing Polish bilion with English billion. Prompt should name both terms rather than imply the same Polish word changes definition. |
| `wiedza-v-fizykа-podstawy` | no_specific_issue_found |  | Same mass in kg; lunar gravitational force is about one-sixth in N. Language explains kg weight colloquially; the strong factual core fits the task. |
| `wiedza-v-biologia-skala` | no_specific_issue_found |  | A typical-width comparison is a defensible teaching example; molecular DNA length, viral and cellular size ranges, and overlapping organelle/bacterium sizes preclude an unconditional total order. |
| `wiedza-u-fizyka-szacowanie` | finding | F0375 | No dimensions are supplied. 25×10×2 is merely an example, not derivable from the prompt; a complete symbolic litres/tonnes answer should not require 500. |
| `wiedza-u-porownanie-skal` | no_specific_issue_found |  | 150 million/384 thousand is about 391, so 390 and about 400 are both reasonable; a correct 390-based response can lose the exact 400 keyword. Near-angular equality varies, as annular eclipses show. |
| `wiedza-u-jednostki-pochodne` | finding | F0376 | Gold only illustrates one lift time although the prompt asks for different times; ~500 W at 1 s is approximately half a kW, not demonstrated to be over half. Rubric does not test comparison at constant work. |
| `wiedza-v-powietrze-litr` | no_specific_issue_found |  | Approximately 1.2 g at room temperature and standard-ish pressure follows from density × volume. Water comparison is optional and not needed for a valid explanation. |
| `wiedza-u-doba-gwiazdowa` | no_specific_issue_found |  | One extra rotation per orbital revolution yields about 236 seconds; deriving it from ~1° per solar day is also legitimate and need not say 365.24/366.24. |
| `wiedza-h-rok-przestepny-wiek` | no_specific_issue_found |  | Five exact February 29 anniversaries is correct; actual celebration and legal age convention are not implied by those dates. Avoid unqualified legal-age assertions for February 28. |
| `wiedza-h-skala-richtera` | no_specific_issue_found |  | Energy ratio is about 1000 using 10^(1.5ΔM); amplitude comparison is optional and a direct ratio solution need not list the one-unit multiplier. Damage claims need local context. |
| `pl-ortografia` | finding | F0338 | Reference words conflict with visible literal skeletons for mąż and wieża; check ordering and Polish diacritics in grading. |
| `pl-gramatyka-przypadki` | finding | F0339 | Singular forms valid; token membership cannot ensure the right grammatical case gets each form or that duplicate forms occur twice. |
| `pl-czesci-mowy` | finding | F0339 | All three classifications valid; use a swapped assignment to check entity binding. |
| `pl-poprawnosc` | finding | F0340 | Reference fixes both errors; verify whether unchanged meaning or diacritics are checked. |
| `pl-idiom` | no_specific_issue_found |  | Correct meaning is futility of talking/effort; synonyms might express it without reference roots. |
| `pl-idiom-2` | no_specific_issue_found |  | C/A/B are the fixed matchings; regex strictness should be judged against the displayed format. |
| `pl-streszczenie` | no_specific_issue_found |  | Judge summaries against the supplied text, not whether the reported policy happened; check actual word-count and topic tests. |
| `pl-homonimy` | finding | F0341 | Three senses sound, but reference is on one line and excludes another common sense if alternatives are closed. |
| `pl-rejestr` | no_specific_issue_found |  | Polite reference preserves request and recurrence; fixed formal markers are not necessary proof of registered tone or meaning preservation. |
| `pl-antonimy` | finding | F0339 | Valid opposite words, but reference omits source-to-antonym pair labels; test crossed pairs. |
| `pl-skladnia` | finding | F0342 | Reference slashes differ from required labeled format, and rubric binds the slash punctuation. |
| `pl-falszywy-przyjaciel` | no_specific_issue_found |  | “W końcu” and “ostatecznie” are suitable; scope is translation of standalone word, not every sentence context. |
| `pl-h-aspekt` | no_specific_issue_found |  | Invalid “Napisam” contrasted with futurate “Napiszę”; “piszę” means ongoing, not completed, and “już napisałem” describes prior completion. |
| `pl-v-imieslow` | finding | F0343 | Correct repairs, but impersonal weather clause does not have ‘deszcz’ as syntactic subject; compare sibling prompt. |
| `pl-u-szyk` | no_specific_issue_found |  | Has no listed four concrete variants, just constituent inventory; treat final focus as a tendency conditioned by context and prosody. |
| `pl-h-liczba-mnoga` | no_specific_issue_found |  | Examples valid; masculine nonpersonal is broader than inanimate and lexical grammatical class need not equate to referent semantics. |
| `pl-h-biernik-żywotność` | no_specific_issue_found |  | Correct for kot/stół; grammatical animacy can diverge from biological animacy, and generalization is singular only. |
| `pl-h-tryb-warunkowy` | no_specific_issue_found |  | Separate before verb, attached to finite l-form after it in examples; ‘imiesłów’ as term needs distinction from historical participial origin. |
| `pl-v-strona-bierna` | no_specific_issue_found |  | Useful resultative/eventive contrast in these examples; being explicit about an agent is not what distinguishes using zostać. |
| `pl-v-imieslowy-okolicznikowy` | no_specific_issue_found |  | Correctly calls weather clause impersonal, unlike sibling; one valid repair already answers this prompt's open wording. |
| `pl-v-szyk-zdania` | no_specific_issue_found |  | Case fixes subject/object in the provided names; reference notices but initially reverses focus in the second example. |
| `pl-v-bledy-fleksyjne` | no_specific_issue_found |  | Reference corrects spelling but retains a blended phrase; tą is informal accusative in some guidance, not a nonexistent form. |
| `pl-u-skladnia-zlozona` | finding | F0344 | There are three subordinate clauses; “gdy” attaches within the “że” clause, omitted from the final two-clause tally. |
| `pl-u-interpunkcja-przecinek` | finding | F0345 | “Lub” is disjunctive, not copulative; comma can precede the whole “chyba że” expression rather than immediately preceding że. |
| `pl-u-stylistyka-urzędowa` | finding | F0344 | Reference achieves simplification but classifies zaistnieniem as participle rather than locatable verbal noun. |
| `pl-u-imieslow-bierny` | no_specific_issue_found |  | Predicative vs attributive role is sound; reference misspells przydawka, and removing it from “zostały” does not imply no verb token remains. |
| `pl-h-strona-bierna-podmiot` | no_specific_issue_found |  | Implicit masculine singular subject is patient; omitted agent is not a nonexistent real-world actor. |
| `orm-podstawy` | no_specific_issue_found |  | Reference explains mapping and lists examples; evaluator may reward use of query/performance words without counting two distinct benefits. |
| `orm-n-plus-one` | no_specific_issue_found |  | Distinct customers can require one extra query each; with identity map the count can be smaller, and valid explicit batching is not tied to eager-join words. |
| `orm-pulapka-identity-map` | no_specific_issue_found |  | Reload is point-specific; clearing the entire context is not. Precise refresh behavior depends on ORM and tracking configuration. |
| `orm-h-zapytanie-w-petli` | no_specific_issue_found |  | Join and batched fetch are valid distinct patterns, but default lazy-loading depends on ORM settings and fixture is explanatory only. |
| `orm-h-stan-encji` | no_specific_issue_found |  | Tracking enables dirty detection; storage update/commit can require explicit save, not implied by mutating a property. |
| `orm-h-tozsamosci-encji` | no_specific_issue_found |  | Use persistent entity type/key and scope, not reference identity across contexts; transient keys need separate policy. |
| `orm-v-lazy-poza-kontekstem` | no_specific_issue_found |  | Fetch before closing or detached DTO meets requirement; reference ranking “best” is context dependent. |
| `orm-v-transakcja-i-zapis` | finding | F0346 | Flush sends DML but is not commit; a rollback on the same transaction can undo executed DML. |
| `orm-v-migracje-schematu` | no_specific_issue_found |  | Review and staged destructive change sound; snapshot versus live schema is tool-specific, and delayed deletion is not a guarantee of rollback. |
| `orm-u-warstwy-a-model` | no_specific_issue_found |  | Write rules, storage mapping, and read models can be kept independent; evaluate tradeoffs rather than require a particular layering jargon. |
| `orm-v-identyfikator-zlozony` | no_specific_issue_found |  | Complete tuple mapping and identity equality are core; key generation is not universally prohibited or mandated. |
| `orm-u-model-a-wydajnosc` | no_specific_issue_found |  | Measure first, use targeted projections/plans and separate reads as appropriate; raw SQL is an option, not automatic fix. |
| `orm-u-wspolbieznosc-optymistyczna` | finding | F0348 | Version column is one implementation; the reference itself also allows comparing original values, a useful control for required keywords. |
| `orm-u-warstwa-dostepu` | no_specific_issue_found |  | Centralize policy by construction and enforce invariants as appropriate at DB boundary; testability does not mandate mock-based tests. |
| `orm-v-n-plus-jeden` | no_specific_issue_found |  | Batch load or projection can reduce round trips without disabling ORM; require concrete remedy, not exact lazy-loading phrasing. |
| `orm-u-sekwencja-a-sesja` | no_specific_issue_found |  | Predicate on original version detects lost update; prompt does not require one particular retry/merge strategy. |
| `orm-h-lazy-w-petli` | finding | F0347 | Count 501 is an upper-case fixture scenario, not entailed by 500 orders if customers repeat and identity resolution reuses them. |
| `xml-xpath` | finding | F0377 | The reference selection is correct, but the three effective phrases all bind to one literal predicate spelling; equivalent chained filters with the requested XPath prefix can score below full. |
| `xml-parse` | finding | F0011 | F0011 overlap for the legacy Python code-evaluator finding; reference selects direct book children in order. No unvetted Python or security behavior executed or tested. |
| `xml-h-namespaces` | no_specific_issue_found |  | Both expanded element names have URI urn:x and local name t; prefix spelling is not part of expanded-name identity. Rubric may overfit to redundant alias phrasing. |
| `xml-v-xpath-os-pulapka` | finding | F0378 | Both paths find one node here. Descendant traversal may be costly, but standards do not prescribe a full scan and an indexed processor can rewrite/use indexes; // is shorthand, not mandatory syntax. |
| `xml-u-xxe` | no_specific_issue_found |  | Defensive triage only: external resource resolution and internal expansion are distinct; disabling resolution is not identical to rejecting all DTD declarations. No payloads or parser security tests. |
| `xml-h-encoding-deklaracja` | no_specific_issue_found |  | For a byte stream with no overriding encoding metadata the stated mismatch can corrupt non-ASCII characters or fail; an ASCII-only sample will not show visible mojibake. Already-decoded text is a different API case. |
| `xml-h-atrybut-vs-element` | no_specific_issue_found |  | Metadata-versus-content is a convention, not a schema law; attributes cannot carry children or repeat by expanded name on one element, while schema can type both forms. |
| `xml-h-cdata-vs-escape` | no_specific_issue_found |  | CDATA and escaping can produce identical character data, but character/entity references are not interpreted inside CDATA. A correct two-technique answer need not discuss the delimiter unless asked. |
| `xml-v-xsd-sequence-all` | finding | F0379 | At-most-once per member is XSD 1.0 behavior, not a versionless rule; XSD 1.1 element particles in all may repeat. Avoid claiming arbitrary nested groups are allowed. |
| `xml-v-xpath-atrybut-tekst` | finding | F0380 | Direct indentation is itself a child text node unless stripped upstream; therefore a whitespace-only text node is not the same as an empty result. Existing element-only compact example is fine. |
| `xml-v-przestrzenie-nazw-prefiks` | no_specific_issue_found |  | Bind URI in query static context independently of document prefix; in XPath 1.0 an unprefixed name test matches no namespace. This is query resolution, not XML reparsing. |
| `xml-v-xinclude` | finding | F0381 | Pass-through to an unconfigured processor and schema acceptance are plausible, not guaranteed; on actual inclusion a failed resource must use valid fallback or yield fatal error, not silently disappear as gold says. |
| `xml-u-rekonstrukcja-dokumentu` | finding | F0382 | Shared-prefix trie reconstructs the shown simple absolute name paths. Arbitrary XPath or repeated siblings without positional identity cannot determine one original tree. |
| `xml-u-mieszany-model` | finding | F0383 | XSD mixed=true permits text; xs:choice should list the repeatable child elements, not a magic text alternative. Preserve order and meaningful whitespace; normalization depends on the vocabulary. |
| `xml-u-streaming-bardzo-duzy` | finding | F0384 | Streaming events and a scalar accumulator fit; clearing an ElementTree child alone leaves the empty child attached to its parent. Remove processed children or use a tree-free event parser. |
| `xml-u-schema-a-typ` | no_specific_issue_found |  | Separate well-formedness, element/namespace/content-model faults and lexical or facet failures; validate against the intended schema and use the diagnostic location. Sound core, though not every schema failure is a type failure. |
| `xml-h-cdata-a-encje` | finding | F0385 | The printed CDATA example closes with ]] instead of ]]>. Prefer a well-formed sample and explicitly show the exact forbidden terminator; the prose later has it right. |
| `vb-podstawy` | finding | F0386 | Even under Option Strict On an initialized local can infer Integer with Option Infer On. Separate explicit type, inference, and the uninferred Object case; sum logic itself is sound. |
| `vb-procedury-zdarzenia` | finding | F0387 | Handles plus WithEvents provides declarative VB wiring; C# explicit subscription uses +=. Requiring AddHandler unnecessarily penalizes an answer that follows the no-manual-VB prompt. |
| `vb-pulapka-on-error` | no_specific_issue_found |  | Resume Next skips the failing statement and obscures control flow; use a typed Catch around recoverable operations, with Finally only for actual cleanup. No need to frame every exception as recoverable. |
| `vb-h-byval-byref` | no_specific_issue_found |  | ByVal copies the reference; mutating a List is observable while rebinding the parameter is not. Reassignment to a string literal need not allocate a new object; immutability is not what makes rebinding local. |
| `vb-v-event-handles` | no_specific_issue_found |  | A reachable publisher can retain its subscribers through delegate target references. Remove the handler when the subscription lifetime ends; disposal is an explicit lifecycle hook, not something GC will invoke here. |
| `vb-h-option-strict` | finding | F0388 | Implicit Object-to-Integer narrowing is not itself late-bound member lookup; a convertible numeric String can succeed and an invalid String can fail. Gold assumes all strings fail. |
| `vb-v-idisposable-sr` | finding | F0389 | Using ensures the Dispose call, not successful cleanup; a Dispose that throws can escape and mask a body exception. Gold largely analyzes a body failure, not the stated release failure. |
| `vb-u-lambda-domkniecie` | no_specific_issue_found |  | The shared For control variable is observed after increment to 4. The C# comparison is specifically foreach since C# 5, not an equivalent C# for, so keep loop forms distinct. |
| `vb-h-stringbuilder` | no_specific_issue_found |  | Repeated concatenation of a growing immutable prefix copies prior content; StringBuilder.Append and one ToString handle this workload. Quadratic statement assumes many nonempty similarly sized increments. |
| `vb-h-tablica-dynamiczna` | no_specific_issue_found |  | ReDim Preserve replaces the array and copies existing values; a List grows backing storage amortized. For multidimensional arrays Preserve changes only the last dimension; not needed for the stated task. |
| `vb-v-async-sub` | no_specific_issue_found |  | An Async Sub cannot be awaited and its exception is dispatched outside the synchronous caller catch; process termination is host/context dependent. Use inner handler protection plus an awaited Task method. |
| `vb-v-late-binding` | no_specific_issue_found |  | Runtime member lookup on Object under Strict Off explains deployment-time failure; a typed interface and Strict On catch a static mismatch earlier. Reflection implementation detail is not essential to a correct diagnosis. |
| `vb-u-linq-odroczone` | finding | F0390 | Deferred enumerable operations can reevaluate on each enumeration; IEnumerable alone does not guarantee deferred execution, as a materialized List also implements it. A closure is one possible cause, not mandatory. |
| `vb-u-struktura-kopia` | finding | F0391 | ByVal copies a structure, ByRef or returning the modified value fixes it; generic List(Of T) does not box structs merely because it isn't an array. Automatic boxing claim is false and rubric unnecessarily asks for it. |
| `vb-u-kultura-liczb` | no_specific_issue_found |  | Parse with the declared input culture and style; invariant is only correct for an invariant source contract. Culture mismatches can silently change meaning or fail, and financial type choice is a separate issue. |
| `vb-v-option-strict` | finding | F0388 | Strict Off allows implicit narrowing but does not convert arbitrary invalid text to zero. Distinguish numeric zero, a failing conversion, and error suppressing/parsing alternatives. |
| `vb-u-watki-a-forma` | finding | F0392 | InvokeRequired can be False before a handle exists, and Invoke itself can fail without a valid handle before its delegate runs; checking inside cannot fix that race. Marshal via a valid UI lifetime/context. |
| `vbnet-h-on-error-i-wyjatki` | finding | F0393 | Both styles in one method are a compile-time error, not ignored at runtime; using separate methods or migrating wholly to Try makes the example coherent. |

## Verification and limits

- Coverage is bounded inspection of prompt, reference and effective grader, not proof that remaining tasks are defect-free.
- All scored cases are constructed controls, not model outputs. Static replay does not exercise the model transport or candidate compilation.
- Non-text or excluded shell-evaluator references are listed explicitly; independent local witnesses use only manually vetted bounded fixtures. No new shell launch failure is inferred from shard07.
- No full suite, live inference, service queries, production credentials, or changed benchmark source. Do not extrapolate score prevalence from these deliberately selected controls.

For exact audit inputs and scripts, see `task-assessment-evidence/shard-08-support/`.

## Sources

[1] RFC 9110: HTTP semantics. https://www.rfc-editor.org/rfc/rfc9110.html
[2] RFC 6585: Additional HTTP status codes. https://www.rfc-editor.org/rfc/rfc6585.html
[3] PostgreSQL 18: Transaction Isolation. https://www.postgresql.org/docs/18/transaction-iso.html
[4] Python 3.13: asyncio tasks. https://docs.python.org/3.13/library/asyncio-task.html
[5] GitHub CLI: gh pr list. https://cli.github.com/manual/gh_pr_list
[6] GitHub: repository contents. https://docs.github.com/en/rest/repos/contents#get-repository-content
[7] Requests: automatic retries. https://requests.readthedocs.io/en/latest/user/advanced/#example-automatic-retries
[8] Flask 3.1.2 pyproject.toml. https://raw.githubusercontent.com/pallets/flask/3.1.2/pyproject.toml
[9] Python 3.13: asyncio Lock. https://docs.python.org/3.13/library/asyncio-sync.html
[10] RJP: Zasady pisowni i interpunkcji polskiej, section 12. https://rjp.pan.pl/app/uploads/2025/12/2-zalacznik-do-komunikatu-po-redakcji-do-druku11-25-wersja-ostateczna-jednolita.pdf
[11] SQLAlchemy 2.0: Session basics. https://docs.sqlalchemy.org/en/20/orm/session_basics.html
[12] SQLAlchemy 2.0: Relationship loading. https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html
[13] Microsoft EF Core: Handling concurrency conflicts. https://learn.microsoft.com/en-us/ef/core/saving/concurrency
[14] pwsh-procesy — primary support (processbytes). https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.process.workingset64
[15] pwsh-erroraction — primary support (prefs). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_preference_variables
[16] cmd-zmienne — primary support (cmd). https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/for
[17] cli-jq — primary support (jq). https://jqlang.org/manual/
[18] bash-h-kod-wyjscia-potoku — primary support (bashman). https://man7.org/linux/man-pages/man1/bash.1.html
[19] bash-v-cytowanie-w-find-exec — primary support (findposix). https://pubs.opengroup.org/onlinepubs/9799919799/utilities/find.html
[20] wiedza-nauka — primary support (cellpmc). https://pmc.ncbi.nlm.nih.gov/articles/PMC10523466/
[21] basic-planety — primary support (planets). https://science.nasa.gov/solar-system/planets/
[22] wiedza-h-skala-log — primary support (loudness2). https://www.fhwa.dot.gov/Environment/noise/regulations_and_guidance/analysis_and_abatement_guidance/polguide02.cfm
[23] xml-xpath — primary support (xpath). https://www.w3.org/TR/1999/REC-xpath-19991116/
[24] xml-v-xpath-os-pulapka — primary support (xpath-index). https://docs.basex.org/main/Indexes
[25] xml-v-xsd-sequence-all — primary support (xsd10). https://www.w3.org/TR/xmlschema-1/
[26] xml-v-xsd-sequence-all — primary support (xsd11). https://www.w3.org/TR/xmlschema11-1/
[27] xml-v-xinclude — primary support (xinclude). https://www.w3.org/TR/xinclude/
[28] xml-u-streaming-bardzo-duzy — primary support (etpy). https://docs.python.org/3/library/xml.etree.elementtree.html
[29] xml-h-cdata-a-encje — primary support (xml). https://www.w3.org/TR/REC-xml/
[30] vb-podstawy — primary support (vbstrict). https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-strict-statement
[31] vb-procedury-zdarzenia — primary support (vbevent). https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/handles-clause
[32] vb-h-option-strict — primary support (vbspec). https://learn.microsoft.com/en-us/dotnet/visual-basic/reference/language-specification/conversions
[33] vb-v-idisposable-sr — primary support (vbusing). https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/using-statement
[34] vb-u-linq-odroczone — primary support (vblinq). https://learn.microsoft.com/en-us/dotnet/csharp/linq/get-started/introduction-to-linq-queries
[35] vb-u-struktura-kopia — primary support (vblist). https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1
[36] vb-u-watki-a-forma — primary support (vbinvoke). https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.invokerequired
[37] vb-u-watki-a-forma — primary support (vbinvokemethod). https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.invoke
[38] vbnet-h-on-error-i-wyjatki — primary support (vberr). https://learn.microsoft.com/en-us/dotnet/visual-basic/misc/bc30544
