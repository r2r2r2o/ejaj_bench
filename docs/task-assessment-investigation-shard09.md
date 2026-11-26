# Benchmark task assessment investigation — shard09

## Scope and verdict

Reviewed all **168 assigned tasks**. Confirmed **64 findings** (F0394–F0457) affecting **91 distinct tasks**. No pending dispositions.

Do not use the demonstrated cases to distinguish correct from incorrect answers until the incorrect references and graders are corrected. Prioritize exact labeled rational values, conditional assumptions, and the geometric properties the Logo prompts actually request.

Source snapshot: `097b8513894005ab05312b5c794bbff0136944db`. Earlier reports and tracked files are unchanged.

Domains: prawdopodobienstwo (33), statystyka (28), logo (27), terraform (21), entityframework (17), python (20), c (22).

Two matching static runs: 204 observations (143 references, 61 controls); 25 excluded reference cases. 9 focused tests passed. 30 independent witness records and 20 quoted public sources retained.

Overall: 1,603/1,786 tasks finalized; 183 remain.

Evidence: [bundle](task-assessment-evidence/shard-09.json), [coverage](task-assessment-evidence/shard-09-coverage.ndjson), [findings](task-assessment-evidence/shard-09-findings.ndjson), and [quoted sources](task-assessment-evidence/shard-09-citations.json).

## Confirmed findings

### F0394 — State and locking explanation loses all credit without literal separators

false_negative. Tasks: `tf-state`.

Source locations: `localbench/tasks/_grupy_ocena.py:119`, `localbench/tasks/_uzupelnienia.py:407`, `localbench/tasks/iac_rest.py:142`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

A normal three-sentence answer covers shared state, serialization of writes, and access and encryption. The groups instead require exact plus and slash fragments.

- `tf-state` / `locked-backend-natural-prose`: 0 raw → 0 effective (static_text).

Suggested correction: Check shared state, locking and security controls as three independent propositions.

### F0395 — Terraform plan task fails to distinguish replacement from engine downtime

false_negative. Tasks: `tf-plan-review`.

Source locations: `localbench/tasks/_grupy_ocena.py:118`, `localbench/tasks/_uzupelnienia.py:406`, `localbench/tasks/iac_rest.py:154`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

An in-place PostgreSQL major engine upgrade is not an availability guarantee; AWS RDS documents an outage during the upgrade. The answer also has to reconcile the two action markers for the same address in the question. A cautious three-sentence explanation with backup, restore verification and a maintenance window earns zero.[1]

- `tf-plan-review` / `major-upgrade-can-interrupt`: 0 raw → 0 effective (static_text).

Suggested correction: Show an unambiguous resource action and require an upgrade-specific outage assessment rather than the literal slash phrase.

### F0396 — Terraform variable validator accepts the wrong allowed list

false_positive. Tasks: `tf-module-inputs`.

Source locations: `localbench/tasks/iac_rest.py:166`, `localbench/tasks/iac_rest.py:23`.

Replacing staging with qa preserves every regex requirement. This is an incorrect allowed-values set in otherwise ordinary HCL, not an applied configuration.

- `tf-module-inputs` / `wrong-allowed-environment`: 1 raw → 1 effective (static_regex).

Suggested correction: Check that validation binds the exact expected set to the environment variable and test positive and negative inputs.

### F0397 — Dockerfile score depends on the name of the build stage

accepted_partial_credit_defect. Tasks: `dockerfile`.

Source locations: `localbench/tasks/iac_rest.py:297`, `localbench/tasks/iac_rest.py:23`.

Changing both occurrences of the build-stage alias from build to dependencies keeps the inter-stage link but reduces counted credit. The answer was compared as text, not built, and carries the same application assumptions as the frozen reference.

- `dockerfile` / `different-builder-name`: 0.85714286 raw → 0.85714286 effective (static_regex).

Suggested correction: Resolve the COPY stage alias to its declaration instead of requiring the literal name build.

### F0398 — Normal planning does check remote objects

wrong_reference. Tasks: `terraform-h-plan-nie-zmienia`.

Source locations: `localbench/tasks/etap28_6.py:651`, `localbench/static_eval.py:122`.

Normal planning first reads already-known remote objects. Empty state alone cannot explain no changes if the same active configuration declares an absent instance. A normal refresh-and-scope diagnosis earns zero counted credit; refresh-only and import are not substitutes for establishing the active scope.[2]

- `terraform-h-plan-nie-zmienia` / `refresh-and-scope`: 0.5 raw → 0 effective (static_text).

Suggested correction: Separate disabled refresh, wrong configuration or credentials scope, and genuinely empty effective configuration.

### F0399 — Interpolating a resource attribute does not hide its dependency

wrong_reference. Tasks: `terraform-v-depends-on`.

Source locations: `localbench/tasks/etap35_v.py:209`, `localbench/static_eval.py:122`.

A Terraform expression within a resource argument, including a heredoc interpolation that actually references a resource attribute, is visible to dependency inference. Inserting a literal ID or generating it externally is different. The natural correction earns zero counted credit.[3]

- `terraform-v-depends-on` / `actual-template-reference`: 0.25 raw → 0 effective (static_text).

Suggested correction: Differentiate HCL interpolation from out-of-band text and discuss explicit dependencies only for hidden relationships.

### F0400 — Changing list entries changes retained arguments, not their count addresses

wrong_reference. Tasks: `terraform-u-for-each-pulapka`, `terraform-h-licznik-indeks`, `terraform-v-licznik-a-for-each`, `terraform-h-licznik-na-mapie`.

Source locations: `localbench/tasks/etap28_2.py:353`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_6.py:673`, `localbench/tasks/etap28_6.py:718`, `localbench/tasks/etap35_h.py:221`.

For inputs A,B,C replaced with A,C, [0] and [1] remain declared and [2] disappears. The stored object at [1] does not become [2]; its desired arguments change. Updates versus replacement depend on the resource/attribute. The conditional scenario where replacement is actually shown remains possible.[4]

Compare the address sets {0,1,2} and {0,1}, and their value maps before and after. No Terraform/provider operation.

Suggested correction: Explain the removed slot, retained slot and provider-dependent actions separately; use keyed instances when identity is meaningful.

### F0401 — Independent Terraform state does not require a distinct backend configuration

wrong_reference. Tasks: `terraform-u-srodowiska-jeden-kod`.

Source locations: `localbench/tasks/etap28_6.py:814`, `localbench/static_eval.py:122`.

CLI workspaces are named states within the same backend configuration. This can separate state, not necessarily credentials and access policy; the reference demands distinct backends while presenting workspaces as an example.[5]

Suggested correction: Distinguish state separation from security isolation and choose separate root/backend configuration when separately scoped credentials are required.

### F0402 — External secret origin alone does not determine state persistence

wrong_reference. Tasks: `terraform-v-sekret-w-stanie`.

Source locations: `localbench/tasks/etap28_6.py:767`, `localbench/static_eval.py:122`.

Referencing a secret ID and retrieving its plaintext into an ordinary persisted resource attribute are not equivalent. The reference does not specify that distinction. Sensitive marking hides displays; omitting values depends on configuration and version/provider support.[6]

Suggested correction: Separate identifiers, redaction, persisted values and any supported ephemeral or write-only features. Retain the encryption and access-control guidance.

### F0403 — The explicit EF Core API name is not graded

false_positive. Tasks: `ef-podstawy`.

Source locations: `localbench/tasks/dotnet_arch_bi.py:692`, `localbench/static_eval.py:122`.

The prompt asks to name the no-tracking method. The supplied answer discusses context, sets, tracking and memory without naming it and earns full credit.

- `ef-podstawy` / `unnamed-api`: 1 raw → 1 effective (static_text).

Suggested correction: Require AsNoTracking or a specifically accepted equivalent API choice, not only generic tracking terms.

### F0404 — Tracked requery receives only partial credit

accepted_partial_credit_defect. Tasks: `ef-pulapka-tracking-zapis`.

Source locations: `localbench/tasks/dotnet_arch_bi.py:757`, `localbench/static_eval.py:122`.

Restoring tracking on a requery, updating the desired fields and calling SaveChanges is a complete remedy. No detached attach or Update call is required for that route.[7]

- `ef-pulapka-tracking-zapis` / `tracked-requery`: 0.75 raw → 0.75 effective (static_text).

Suggested correction: Accept tracked requery and selective patch as distinct remedies with their own predicates.

### F0405 — A nested ToList does not intrinsically force a query per parent

wrong_reference. Tasks: `ef-u-n-plus-jeden-projekcja`.

Source locations: `localbench/tasks/etap29_1.py:208`, `localbench/static_eval.py:122`.

Microsoft gives a navigation collection ToList inside Select that translates to a single LEFT JOIN query in EF Core 5 and 6 using SQL Server. This refutes the categorical explanation, not the possibility of N+1 in another provider/version or client pipeline.[8]

Suggested correction: Pin provider and version, inspect generated SQL and materialization boundaries, and allow paging and a suitable projection.

### F0406 — Default tracked changes do not overwrite disjoint fields by themselves

wrong_reference. Tasks: `ef-v-tracking-nadpisuje-zmiany`, `ef-u-konflikt-wspolbieznosci`.

Source locations: `localbench/tasks/etap29_2.py:274`, `localbench/static_eval.py:122`, `localbench/tasks/etap33_u.py:528`.

Default change tracking works at property level and compares against the context snapshot, not a newly fetched database price. An unchanged stale local price is not marked modified merely because another writer changed it. The property-level correction for the first prompt received zero counted credit. Full detached updates and explicit marking are different cases.[7]

- `ef-v-tracking-nadpisuje-zmiany` / `property-level-update`: 0.5 raw → 0 effective (static_text).

Suggested correction: Require an actual mechanism that includes the stale field in SET or a shared-field conflict, then discuss concurrency tokens and handling.

### F0407 — EF Core 5 introduced filtered Include

wrong_reference. Tasks: `ef-v-include-i-filtrowanie-nawigacji`.

Source locations: `localbench/tasks/etap33_v.py:485`, `localbench/static_eval.py:122`.

The EF Core 5 release notes explicitly show Include with Where; older-provider handling of an unsupported expression need not be a C# compiler error. Tracking fixup may add nonmatching tracked rows and declare the navigation loaded. The version-correct alternative retains only partial credit.[9][10]

- `ef-v-include-i-filtrowanie-nawigacji` / `introduced-in-five`: 0.8 raw → 0.8 effective (static_text).

Suggested correction: Correct the version premise and distinguish compiler behavior, query translation and tracked fixup.

### F0408 — AsEnumerable does not immediately materialize the results

wrong_reference. Tasks: `ef-h-asenumerable-przed-where`.

Source locations: `localbench/tasks/etap33_h.py:588`, `localbench/static_eval.py:122`.

AsEnumerable changes the subsequent operator binding, whereas ToList buffers by materializing. The original example can enumerate and track rows; this does not make AsEnumerable itself a materializer or prove a particular memory total.[11]

Suggested correction: Distinguish client operator binding, streaming, tracking and explicit buffering.

### F0409 — A separate writer context does not refresh a stale tracked reader

wrong_reference. Tasks: `ef-v-executeupdate-i-tracker`.

Source locations: `localbench/tasks/etap34_v.py:496`, `localbench/static_eval.py:122`.

A separate writer and reader is not enough if the reader already tracks the target entity. A tracking query can issue SQL yet return the same instance with old properties; it is not necessarily served entirely from memory.[12]

Suggested correction: Specify a fresh/no-tracking read or explicit reloading of the existing reader object.

### F0410 — Projection type is not a guarantee that entities are untracked

wrong_reference. Tasks: `ef-v-tracking-a-projekcja`.

Source locations: `localbench/tasks/etap35_v.py:814`, `localbench/static_eval.py:122`.

The reference is sound for scalar-only, server-projected DTOs, but not all DTOs or anonymous objects. Projections that materialize/include an entity can track it. The prompt explicitly asks when the remedy is insufficient.[12]

Suggested correction: Use scalar DTOs and distinguish projected entity instances and changes already tracked elsewhere.

### F0411 — Correct batch alternative loses credit for not alleging N+1

accepted_partial_credit_defect. Tasks: `ef-u-async-w-petli`.

Source locations: `localbench/tasks/etap35_u.py:837`, `localbench/static_eval.py:122`.

A loop of 100 individual lookups is 100 queries, not necessarily one parent query plus 100. The correct batch solution preserves input order, repetition and missing-key behavior, yet loses the jargon group.

- `ef-u-async-w-petli` / `batched-no-n-plus-one-label`: 0.75 raw → 0.75 effective (static_text).

Suggested correction: Grade round trips and preservation of result semantics without requiring an extra unshown query.

### F0412 — Row copies are not independent for arbitrary mutable cells

wrong_reference. Tasks: `py-pulapka-plytka-kopia`.

Source locations: `localbench/tasks/python_yaml.py:152`, `localbench/quality.py:289`.

The reference and tested integers support independent rows. A list-valued cell is still shared with the original under the row-copy expression, so the unrestricted wording is stronger than what is implemented or tested.

Witnesses: `copying`.

Suggested correction: Constrain the exercise to scalar cells or require recursive copy semantics and include a nested-mutable-cell fixture.

### F0413 — Eight checked values do not establish continued generator output

fixture_gap. Tasks: `py-generator-fib`.

Source locations: `localbench/tasks/python_yaml.py:98`, `localbench/quality.py:289`.

The test only takes the first eight values. It never asks whether the ninth value exists or whether the callable returns a generator rather than another finite iterable.

python_yaml.py:103–106 takes islice(fib(), 8) and compares the eight results. No alternate submission executed.

Suggested correction: Verify the requested generator interface and multiple longer prefixes; state that finite samples do not prove infinitude.

### F0414 — Closure explanation includes an invalid lambda and confuses binding with copying

wrong_reference. Tasks: `py-u-domkniecie-petla-pozniej`.

Source locations: `localbench/tasks/etap29_1.py:170`, `localbench/static_eval.py:122`.

The suggested mutable-default lambda repeats the parameter i and fails compilation. A valid default expression saves a reference to the evaluated object, not a cloned object, as the mutable-list control demonstrates.

Witnesses: `closure`.

Suggested correction: Use separate valid examples for late binding, binding a default at definition time, and sharing a mutable default.

### F0415 — Threading explanation must state the GIL-enabled interpreter assumption

wrong_reference. Tasks: `py-v-gil-i-watki`, `py-u-gil-a-watki`.

Source locations: `localbench/tasks/etap29_2.py:246`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_u.py:547`.

The familiar serialization diagnosis applies under a GIL-enabled CPython for Python-bytecode work. CPython 3.13 documents a free-threaded build. This is a missing scope qualifier, not a claim that threads always speed up the given workload.[13]

Suggested correction: State interpreter, GIL and workload assumptions and retain process/native-code options.

### F0416 — Blocking sleep explains event-loop starvation but not CPU saturation

wrong_reference. Tasks: `py-u-asycon-oczekuje-w-petli`.

Source locations: `localbench/tasks/etap30_4.py:275`, `localbench/static_eval.py:122`.

The reference says time.sleep blocks progress and attributes a busy core to it. A fixed control stalled the scheduled callback for about 0.2 seconds without measurable CPU consumption at the observed clock resolution. Corrected text still retains partial credit.[14]

- `py-u-asycon-oczekuje-w-petli` / `sleep-stalls-but-does-not-burn-cpu`: 0.8 raw → 0.8 effective (static_text).

Witnesses: `sleep_check`.

Suggested correction: Separate synchronous sleeping from CPU work and awaits that do not suspend.

### F0417 — The shown one-line form can reuse the literal 257 in CPython

wrong_reference. Tasks: `py-h-is-a-rowne`.

Source locations: `localbench/tasks/etap33_h.py:399`, `localbench/static_eval.py:122`.

The single semicolon-separated input compiled as one interactive unit gave True on the tested interpreter; compiling the assignments separately gave False. The reference treats the same-line form as necessarily unequal for 257.

Witnesses: `identity`.

Suggested correction: Show separate interactive inputs explicitly and describe constant reuse as an implementation detail, not a language promise.

### F0418 — An equality-only class cannot be inserted as a dict key as stated

inconsistent_prompt. Tasks: `py-u-eq-bez-hash`.

Source locations: `localbench/tasks/etap33_u.py:447`, `localbench/static_eval.py:122`.

The reference correctly recognizes the insertion TypeError but later says hashing is performed once on insertion. The local fixed CPython key was hashed on insert, membership and retrieval. The original scenario requires an additional hash definition or a different premise.

Witnesses: `hash_contract`.

Suggested correction: Ask to diagnose the TypeError or supply an explicitly inconsistent hash implementation for the conceptual scenario.

### F0419 — Built-in container cycles are memoized by deepcopy

wrong_reference. Tasks: `py-v-kopiowanie-obiektu`.

Source locations: `localbench/tasks/etap34_v.py:376`, `localbench/static_eval.py:122`.

The reference both suggests standard copying can loop on cycles and acknowledges memo. The built-in self-referential-list control made an independent copy preserving the cycle. No general reliability claim is made for arbitrary custom copying hooks or resource objects.[15]

Witnesses: `copying`.

Suggested correction: Use memo-supported cyclic containers as the ordinary case, and discuss custom copying separately.

### F0420 — A why-only answer is penalized for not providing a fix

false_negative. Tasks: `py-v-domyslny-argument-mutowalny`.

Source locations: `localbench/tasks/etap35_v.py:518`, `localbench/static_eval.py:122`.

The prompt asks why repeated calls grow the list. The exact answer explains definition-time evaluation and the reused list, with no requested fix omitted; it got zero counted credit.

- `py-v-domyslny-argument-mutowalny` / `why-only-as-asked`: 0.25 raw → 0 effective (static_text).

Suggested correction: Check definition-time evaluation and mutation persisting across calls; require a fix only if the prompt asks for one.

### F0421 — C division reference omits the requested cast

wrong_reference. Tasks: `c-pulapka-dzielenie`.

Source locations: `localbench/tasks/native_c_cpp.py:138`, `localbench/quality.py:289`, `localbench/native.py:346`.

The floating result is correct, but 7.0 / 2.0 uses floating literals, not a C cast. Native checks compare only the two output lines and do not prove the requested expression form.

Compare the cast instruction to the exact frozen printf expression in native_c_cpp.py:138 onward; no C submission executed.

Suggested correction: Use an explicit conversion in the reference or stop requiring a cast. If keeping the requirement, use a syntax-aware check.

### F0422 — Valid C can still receive a compiler diagnostic for sizeof array parameters

wrong_reference. Tasks: `c-h-sizeof-tablicy-w-funkcji`.

Source locations: `localbench/tasks/etap33_h.py:322`, `localbench/static_eval.py:122`.

Array parameter adjustment is correct. The claim that semantically legal syntax explains no warning with -Wall is not general; GCC documents a dedicated diagnostic. Particular byte and warning outcomes depend on compiler and ABI.[16]

Suggested correction: Pin the compiler if the observation matters; pass array length explicitly or preserve the array type.

### F0423 — Successful-assignment guards do not additionally require zero initialization

accepted_partial_credit_defect. Tasks: `c-v-scanf-i-niezainicjalizowana-zmienna`.

Source locations: `localbench/tasks/etap33_v.py:310`, `localbench/static_eval.py:122`.

If control returns or skips printing when the conversion count is not 1, n is read only after a successful assignment. Initialization can be useful but is not necessary in that control flow. The exact diagnostic answer scored partial credit.

- `c-v-scanf-i-niezainicjalizowana-zmienna` / `success-only-read`: 0.8 raw → 0.8 effective (static_text).

By construction the failed conversion path performs no read of n. No uninitialized read was executed.

Suggested correction: Check dominance of successful assignment over all reads; accept guard-and-return without a redundant initializer.

### F0424 — A bounded byte write solves the C output problem but receives zero credit

false_negative. Tasks: `c-h-brak-zakonczenia-nul`.

Source locations: `localbench/tasks/etap34_h.py:339`, `localbench/static_eval.py:122`.

The five bytes are not a C string; a length-delimited fwrite preserves all five without consulting adjacent data. The reference itself lists this remedy, but the lexical groups require other constructions and six-byte vocabulary.

- `c-h-brak-zakonczenia-nul` / `bounded-byte-output`: 0.6 raw → 0 effective (static_text).

Frozen reference explicitly allows fwrite with an explicit length; fixture is semantic text only.

Suggested correction: Accept a checked byte-count output or a properly terminated string as separate remedies.

### F0425 — Unconditional double-mod normalization can overflow signed int

wrong_reference. Tasks: `c-v-modulo-dla-ujemnych`.

Source locations: `localbench/tasks/etap34_v.py:300`, `localbench/static_eval.py:122`.

For positive size equal to INT_MAX and hash INT_MAX−1, the first remainder is INT_MAX−1. Adding size is outside int before the second remainder. A conditional addition only when r is negative is representable for any positive int size and keeps partial grading credit.

- `c-v-modulo-dla-ujemnych` / `one-safe-normalization`: 0.8 raw → 0.8 effective (static_text).

For negative r, −size < r < 0, so 0 < r+size < size. Algebra only: no signed overflow executed.

Suggested correction: Use r = hash % size, then add size only for negative r; state the positive signed-size precondition.

### F0426 — The machine-B Bayes reference and numeric target are wrong

wrong_expected. Tasks: `prob-bayes-maszyny`.

Source locations: `localbench/tasks/_uzupelnienia.py:339`, `localbench/tasks/prob_extra.py:76`, `localbench/tasks/_ext.py:885`.

Per 1000 items, A contributes six defective items and B contributes twenty. Among 26 defects the B share is 20/26=10/13. The frozen reference has incompatible 2/13 and 0,02/0,032 values, and the effective prob_set target is 2/13.

- `prob-bayes-maszyny` / `correct-machine-b-posterior`: 0 raw → 0 effective (static_text).
- `prob-bayes-maszyny` / `wrong-configured-posterior`: 1 raw → 1 effective (static_text).

Witnesses: `prob-counting`, `checked-counting`.

Suggested correction: Set the posterior to 10/13 and bind an equivalent rational/decimal to the answer field.

### F0427 — Conditioning distractors are rewarded while correct posteriors miss required groups

wrong_expected. Tasks: `prawd-u-warunkowanie-na-niezajsciu`, `prawd-u-warunkowanie-na-sumie`.

Source locations: `localbench/tasks/etap33_u.py:281`, `localbench/static_eval.py:122`, `localbench/tasks/etap34_u.py:315`.

Second white leaves two white of four other balls, hence 1/2; two lexical groups both accept 3/4 instead. Given sum 8 exactly one of five ordered pairs has first die 3: 1/5. Its intersection has mass 1/36, not 5/36, which is mass of the conditioning event; the rubric checks 5/36 and the disclaimed 1/6, not 1/5. Both long solutions contain false statements before correction; their compact expectations name the right answer.

- `prawd-u-warunkowanie-na-niezajsciu` / `correct-second-white-conditioning`: 0.4 raw → 0 effective (static_text).
- `prawd-u-warunkowanie-na-niezajsciu` / `wrong-second-white-conditioning`: 1 raw → 1 effective (static_text).
- `prawd-u-warunkowanie-na-sumie` / `correct-first-three-conditioning`: 0.4 raw → 0 effective (static_text).
- `prawd-u-warunkowanie-na-sumie` / `wrong-first-three-conditioning`: 1 raw → 1 effective (static_text).

Witnesses: `prob-conditional`, `prob-counting`, `checked-counting`.

Suggested correction: Remove contradictory steps, verify the conditional probability in the conclusion, and support count-based or Bayes-style justification without forcing distractors.

### F0428 — Gambler's ruin needs a stated upper barrier and a corrected percentage

ambiguity. Tasks: `prawd-u-ruina-gracza`.

Source locations: `localbench/tasks/etap29_1.py:135`, `localbench/static_eval.py:122`.

‘Wygra 20 zł’ can mean finishing with 20 zł or gaining 20 zł above an initial 10 zł. Independent $1 steps yield 11,85005% versus 1,56803%; under the reference's final-capital convention the percent rounds to 12% (11,9% at one decimal), not 11%. Correct formula/interpretation need not share the lexical numeric target.

- `prawd-u-ruina-gracza` / `valid-win-as-net-plus-twenty`: 0.8 raw → 0.8 effective (static_text).

Witnesses: `ruin`, `checked-counting`.

Suggested correction: Clarify upper capital explicitly, state independent rounds, correct rounding and accept a correct recurrence or analytical explanation.

### F0429 — Exact equivalent fractions miss both probability graders' whitelists

false_negative. Tasks: `stat-rozklad-dwumianowy`, `prob-kostka-suma`, `prob-sum-2-kostki`, `prob-karty-as`, `prob-bayes-choroba`, `prob-bez-zwracania`.

Source locations: `localbench/tasks/_uzupelnienia.py:404`, `localbench/tasks/stats_prob.py:71`, `localbench/tasks/_ext.py:665`, `localbench/tasks/_uzupelnienia.py:345`, `localbench/tasks/stats_prob.py:85`, `localbench/tasks/_uzupelnienia.py:352`, `localbench/tasks/prob_extra.py:18`, `localbench/tasks/_ext.py:885`, `localbench/tasks/_uzupelnienia.py:344`, `localbench/tasks/prob_extra.py:25`, `localbench/tasks/_uzupelnienia.py:338`, `localbench/tasks/prob_extra.py:32`, `localbench/tasks/_uzupelnienia.py:341`, `localbench/tasks/prob_extra.py:62`.

The prompts ask for a fraction or number and do not require lowest terms. frac_or_dec and prob_set match literal fraction strings and separately search decimal tokens; neither interprets equivalent rational expressions. 198/1326, 99/594 and 20/56 arise directly from counting.

- `stat-rozklad-dwumianowy` / `valid-exact-fraction-two-eighths`: 0 raw → 0 effective (static_text).
- `prob-kostka-suma` / `valid-exact-fraction-two-twelfths`: 0 raw → 0 effective (static_text).
- `prob-sum-2-kostki` / `valid-exact-fraction-ten-seventy-seconds`: 0 raw → 0 effective (static_text).
- `prob-karty-as` / `valid-unreduced-hand-count`: 0 raw → 0 effective (static_text).
- `prob-bayes-choroba` / `valid-positive-count-ratio`: 0 raw → 0 effective (static_text).
- `prob-bez-zwracania` / `valid-ordered-draw-count`: 0 raw → 0 effective (static_text).

Witnesses: `prob-counting`.

Suggested correction: Parse each proposed answer as a complete signed rational or decimal and compare exact values/equivalent approximations; if simplification is required, state it in the prompt.

### F0430 — Literal fraction prefixes accept a different denominator

false_positive. Tasks: `stat-rozklad-dwumianowy`, `prob-iloczyn-trojki`.

Source locations: `localbench/tasks/_uzupelnienia.py:404`, `localbench/tasks/stats_prob.py:71`, `localbench/tasks/_ext.py:665`, `localbench/tasks/_uzupelnienia.py:343`, `localbench/tasks/prob_extra.py:104`, `localbench/tasks/_ext.py:885`.

The expected 1/4 is a literal prefix of 1/40 and the expected 1/8 of 1/80. These wrong, labeled probabilities satisfy the frozen whole-text substring branch, which returns before decimal checking.

- `stat-rozklad-dwumianowy` / `wrong-tenfold-smaller-probability`: 1 raw → 1 effective (static_text).
- `prob-iloczyn-trojki` / `wrong-denominator-eighty`: 1 raw → 1 effective (static_text).

Witnesses: `prob-counting`.

Suggested correction: Parse a full fraction with token boundaries and validate its exact rational value.

### F0431 — Bayes percentage grader accepts the wrong requested rounding

false_positive. Tasks: `prob-bayes-test`.

Source locations: `localbench/tasks/_uzupelnienia.py:340`, `localbench/tasks/stats_prob.py:78`, `localbench/tasks/stats_prob.py:83`.

1/6 is 16.666…% and the prompt asks for one decimal. The effective _bayes regex returns full credit for a 16 prefix anywhere; even a clean labeled 16,0% matches. Related precision symptom F0018, but this is a separate bespoke prefix predicate, not a wide numeric tolerance.

- `prob-bayes-test` / `wrong-one-decimal-posterior`: 1 raw → 1 effective (static_text).

Witnesses: `prob-counting`.

Suggested correction: Extract the labeled percentage and validate the requested rounding, not its first two digits.

### F0432 — A rejected threshold earns credit in the birthday task

false_positive. Tasks: `prob-pulapka-urodziny`.

Source locations: `localbench/tasks/_uzupelnienia.py:349`, `localbench/tasks/stats_prob.py:99`, `localbench/tasks/stats_prob.py:104`.

In the usual IID uniform 365-day model, 22 is below half and 23 is above. The open phrase “ile osób wystarczy” is conventionally read as asking for the minimum. The answer explicitly denies that 23 suffices, but the bespoke predicate gives full credit for containing 23 and an explanation cue.

- `prob-pulapka-urodziny` / `wrong-threshold-with-rejected-right-value`: 1 raw → 1 effective (static_text).

Witnesses: `prob-conditional`.

Suggested correction: Bind the threshold to Osób and assess an actual pair-growth or complement-probability explanation.

### F0433 — Multi-value graders reward explicitly swapped associations

false_positive. Tasks: `prob-wartosc-oczekiwana`, `prob-niezalezne-zdarzenia`, `stat-hard-5-mediana-parzysta`.

Source locations: `localbench/tasks/_uzupelnienia.py:354`, `localbench/tasks/prob_extra.py:48`, `localbench/tasks/_ext.py:885`, `localbench/tasks/_uzupelnienia.py:347`, `localbench/tasks/prob_extra.py:55`, `localbench/tasks/hard_stats.py:206`, `localbench/tasks/hard_stats.py:20`.

prob_set and _two_values search unordered numeric values without binding the asked quantities. Even where unlabeled numbers in either order are acceptable, explicit false associations are not. This is distinct from F0017's rejected scalar target.

- `prob-wartosc-oczekiwana` / `wrong-swapped-mean-variance`: 1 raw → 1 effective (static_text).
- `prob-niezalezne-zdarzenia` / `wrong-swapped-union-intersection`: 1 raw → 1 effective (static_text).
- `stat-hard-5-mediana-parzysta` / `wrong-swapped-median-range`: 1 raw → 1 effective (static_text).

Witnesses: `prob-counting`, `stat-calculations`.

Suggested correction: Compare each recognized label to its value; for prompts allowing an unlabeled pair either enforce prompt order or accept the order-independent pair only when labels are absent.

### F0434 — One correct representation masks an incorrect required percent

false_positive. Tasks: `basic-prawd-kostka`.

Source locations: `localbench/tasks/_uzupelnienia.py:58`, `localbench/tasks/basics.py:143`, `localbench/tasks/_ext.py:104`.

The prompt asks for both an exact fraction and a percent. The effective kw evaluator has one OR group; either token suffices, even when the two asserted representations conflict.

- `basic-prawd-kostka` / `wrong-percent-with-correct-fraction`: 1 raw → 1 effective (static_text).

Witnesses: `prob-counting`.

Suggested correction: Validate the fraction and percentage independently and require consistency.

### F0435 — Probability rubrics list wrong concrete values as correct alternatives

false_positive. Tasks: `prawd-h-niezalezne-nie-rozaczne`, `prawd-v-bez-zwracania-i-wzor`.

Source locations: `localbench/tasks/etap33_h.py:251`, `localbench/static_eval.py:122`, `localbench/tasks/etap34_v.py:229`.

For the first prompt the stated intersection {4,6} has probability 1/3, but a grading group also allows 1/6; the wrong sample retains 0.8. The two-ace probability is 12/2652=1/221, not the whitelisted 4/2652 that receives full credit.

- `prawd-h-niezalezne-nie-rozaczne` / `wrong-one-face-intersection`: 0.8 raw → 0.8 effective (static_text).
- `prawd-v-bez-zwracania-i-wzor` / `wrong-explicitly-whitelisted-fraction`: 1 raw → 1 effective (static_text).

Witnesses: `prob-conditional`, `prob-counting`.

Suggested correction: Remove invalid values and bind the final exact rational to the correct result; correct the maximum remark or remove it.

### F0436 — A valid zero-covariance counterexample need not use −1, 0 and 1

false_negative. Tasks: `prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci`.

Source locations: `localbench/tasks/etap33_v.py:235`, `localbench/static_eval.py:122`.

The prompt asks for a numerical counterexample. Scaling the support to −2, 0 and 2 preserves zero covariance and dependence. The response gets only 0.6 raw; the detail identifies missing fixed linear-relationship and implication wording, so the loss is not attributed solely to replacing the support values.

- `prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci` / `valid-scaled-three-point-example`: 0.6 raw → 0 effective (static_text).

Witnesses: `prob-conditional`.

Suggested correction: Check that the proposed joint distribution yields zero covariance and violates independence, independent of its support values.

### F0437 — Correct conceptual explanations miss near-verbatim reference fragments

false_negative. Tasks: `prob-zero-jedynka`, `stat-korelacja`.

Source locations: `localbench/tasks/_grupy_ocena.py:99`, `localbench/tasks/_uzupelnienia.py:356`, `localbench/tasks/stats_prob.py:106`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`, `localbench/tasks/_grupy_ocena.py:114`, `localbench/tasks/_uzupelnienia.py:397`, `localbench/tasks/stats_prob.py:33`.

Both effective graders are refusal-wrapped must_have rules with three fragment-only groups. A concrete uniform singleton or a three-point account of strong positive association, plausible confounder and absence of causality directly fulfills the prompt without the exact original fragments.

- `prob-zero-jedynka` / `valid-uniform-singleton`: 0 raw → 0 effective (static_text).
- `stat-korelacja` / `valid-correlation-and-confounding`: 0 raw → 0 effective (static_text).

Witnesses: `uniform-null-transform`.

Suggested correction: Evaluate the mathematical/causal propositions rather than long pieces of reference prose; do not require experimental randomization as the sole possible design for causal inference.

### F0438 — Correct answers to the requested format lack unrequested duplicate wording

false_negative. Tasks: `stat-odchylenie`, `stat-hard-6-przedzial`, `logo-v-pozycja-koncowa`.

Source locations: `localbench/tasks/_grupy_ocena.py:115`, `localbench/tasks/_uzupelnienia.py:399`, `localbench/tasks/stats_prob.py:21`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`, `localbench/tasks/hard_stats.py:241`, `localbench/tasks/hard_stats.py:91`, `localbench/tasks/hard_stats.py:45`, `localbench/tasks/etap28_10.py:386`.

Population σ=2,00 is the entire requested output but must_have asks for working fragments. For the confidence task, B plus correct long-run/parameter/individual-observation reasoning still faces a redundant declaration group even after the first-line gate; the separate paraphrase also avoids literal explanation cues. For Logo, the correct tuple already gives x/y but two extra groups expect duplicate assignments.

- `stat-odchylenie` / `valid-requested-two-decimal-sigma-only`: 0 raw → 0 effective (static_text).
- `stat-hard-6-przedzial` / `valid-b-and-coverage-paraphrase`: 0 raw → 0 effective (static_text).
- `logo-v-pozycja-koncowa` / `valid-complete-position-and-east`: 0.6 raw → 0 effective (static_text).

For the last task north 100 then east 50 adds (0,100)+(50,0); the requested final heading is east. For confidence, the random interval has repeated-sample coverage and the already specified parameter does not vary across repetitions. No Logo program in the case.

Witnesses: `stat-calculations`, `logo-parser-trace`.

Suggested correction: Accept the formatted number; replace confidence redundant lexical declaration with a first-line check and semantic reasoning; parse the Logo tuple and heading directly.

### F0439 — Descriptive-statistics graders compare only numeric prefixes

false_positive. Tasks: `stat-mediana`, `stat-percentyl`.

Source locations: `localbench/tasks/_uzupelnienia.py:398`, `localbench/tasks/stats_prob.py:15`, `localbench/tasks/stats_prob.py:19`, `localbench/tasks/_uzupelnienia.py:401`, `localbench/tasks/stats_prob.py:27`, `localbench/tasks/stats_prob.py:31`.

_desc and _iqr compare substrings of normalized text, not full labeled values. The first wrong example asserts 70 for both median and mode; the second asserts 2,55 and 6,55 instead of 2,5 and 6,5 plus IQR 40 instead of 4.

- `stat-mediana` / `wrong-prefixed-median-and-mode`: 1 raw → 1 effective (static_text).
- `stat-percentyl` / `wrong-prefixed-quartiles-and-iqr`: 1 raw → 1 effective (static_text).

Witnesses: `stat-calculations`.

Suggested correction: Parse complete labeled values and use appropriately precise numeric equality.

### F0440 — Salary-task graders can ignore wrong required numeric statistics

false_positive. Tasks: `stat-pulapka-srednia-mediana`, `stat-h-srednia-a-mediana-dochnen`.

Source locations: `localbench/tasks/_grupy_ocena.py:116`, `localbench/tasks/_uzupelnienia.py:403`, `localbench/tasks/stats_prob.py:64`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_h.py:906`.

Mean 7600 and median 4000 are fixed by the ten salaries. One effective rubric scores rationale fragments without either numeric result; the other does not require the numerical median. The exact wrong controls each score fully.

- `stat-pulapka-srednia-mediana` / `wrong-both-salary-statistics`: 1 raw → 1 effective (static_text).
- `stat-h-srednia-a-mediana-dochnen` / `wrong-median-with-correct-rationale`: 1 raw → 1 effective (static_text).

Witnesses: `stat-calculations`.

Suggested correction: Require both correct numeric outputs with labels plus a reason for preferring the median in this sample.

### F0441 — P-value graders can reward the interpretations their prompts ask to reject

false_positive. Tasks: `stat-p-wartosc`, `stat-h-pvalue-to-nie-szanse`.

Source locations: `localbench/tasks/_uzupelnienia.py:400`, `localbench/tasks/stats_prob.py:54`, `localbench/tasks/_ext.py:104`, `localbench/tasks/etap30_2.py:19`, `localbench/static_eval.py:122`.

ASA explicitly excludes posterior-null/random-chance interpretations and effect size. Both graders reward co-occurrence of keywords without verifying a tail probability conditional on the null or the direction of the conditional.[17]

- `stat-p-wartosc` / `wrong-posterior-null-and-effect-size`: 1 raw → 1 effective (static_text).
- `stat-h-pvalue-to-nie-szanse` / `wrong-chance-explanation-under-null`: 1 raw → 1 effective (static_text).

Suggested correction: Require the null-conditioned observed-or-more-extreme tail statement and test that posterior/chance interpretations are rejected rather than asserted.

### F0442 — CLT keyword groups accept a small-sample normality guarantee

false_positive. Tasks: `stat-clt`.

Source locations: `localbench/tasks/_uzupelnienia.py:396`, `localbench/tasks/stats_prob.py:42`, `localbench/tasks/_ext.py:104`.

The three-sentence wrong answer contains all four expected lexical cues but says normality is automatic and exact even for small samples. A 20-observation IID Bernoulli(0.01) sample mean has over 0.81 of its mass at zero.

- `stat-clt` / `wrong-exact-normality-for-small-samples`: 1 raw → 1 effective (static_text).

Witnesses: `clt-bernoulli`.

Suggested correction: Require an asymptotic statement with appropriate conditions and explicitly rule out guaranteed normality for small samples.

### F0443 — The A/B rubric requires wording from a weaker inference and rejects direct comparison

false_negative. Tasks: `stat-test-ab`.

Source locations: `localbench/tasks/_grupy_ocena.py:117`, `localbench/tasks/_uzupelnienia.py:405`, `localbench/tasks/stats_prob.py:117`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

Assuming independent groups, the standard error of B−A is about 1,36 percentage points, compared to each arm's ≈0,95. Comparing overlapping marginal intervals is not generally equivalent to testing the difference; the correct interval for the difference here includes zero. Active refusal-wrapped must_have requires three near-verbatim pieces, including the frozen odd 'n = 1000/próg'.

- `stat-test-ab` / `valid-three-sentence-difference-interval`: 0 raw → 0 effective (static_text).

Witnesses: `stat-calculations`, `checked-statistics`.

Suggested correction: Specify independent random assignment, accept a direct standard two-proportion comparison and grade conclusions with respect to the difference interval, not the two marginals' overlap.

### F0444 — The admission figures show opposite stratum directions and an aggregate tie, not a reversal

wrong_expected. Tasks: `stat-vhard-1-berkeley`.

Source locations: `localbench/tasks/hard_stats.py:179`, `localbench/static_eval.py:122`.

A favors men descriptively (60% vs 50%), B favors women (40% vs 10%), and both pooled rates equal 13/30. The prompt's reversal premise and reference's claim of classical Simpson reversal are false; this does not exclude broader association-change terminology.

- `stat-vhard-1-berkeley` / `correct-reject-strict-reversal-premise`: 1 raw → 1 effective (static_text).

Witnesses: `berkeley`.

Suggested correction: Either ask which direction changes or provide a genuine same-direction-within-strata reversal example; require the four rates and correct aggregate comparison.

### F0445 — Restricting to summer does not fix temperature or identify the new correlation

wrong_expected. Tasks: `stat-vhard-2-pulapka-kowariancji`.

Source locations: `localbench/tasks/hard_stats.py:219`, `localbench/static_eval.py:122`.

Yearly r=0,9 alone cannot imply that summer r becomes nearly zero. The two four-point examples both have pooled r=0,9, summer temperatures vary in both, and summer r is exactly +1 in one and −1 in the other. Heat remains a plausible confounder, not a conclusion proven by the prompt.

- `stat-vhard-2-pulapka-kowariancji` / `valid-summer-coefficient-not-identified`: 0.67 raw → 0.67 effective (static_text).

Witnesses: `summer-correlation`.

Suggested correction: Ask what could happen under explicitly stated assumptions or provide summer data. Accept underdetermination and distinguish seasonal restriction from conditioning on temperature.

### F0446 — The per-client transaction example reverses a denominator inequality

wrong_expected. Tasks: `stat-vhard-3-pulapka-sredniej`.

Source locations: `localbench/tasks/hard_stats.py:294`, `localbench/static_eval.py:122`.

For the same positive total and paying customer population, each customer makes at least one transaction. The per-customer denominator therefore cannot be larger, and its average cannot be smaller. The prompt does not define either computation, so the reference’s assignment is not uniquely inferable; the reversed roles form one consistent example.

- `stat-vhard-3-pulapka-sredniej` / `valid-reversed-per-transaction-customer-roles`: 1 raw → 1 effective (static_text).

Witnesses: `customer-averages`.

Suggested correction: Define the customer population and observation window; correct the denominator inequality and allow coherent alternate weighting examples.

### F0447 — The expected false-positive count needs no independence; 64% familywise risk does

wrong_expected. Tasks: `stat-u-wielokrotne-testowanie`.

Source locations: `localbench/tasks/etap34_u.py:277`, `localbench/static_eval.py:122`.

With 20 exact-size 0,05 all-null tests, E[V]=1 by linearity even with shared data. Exact familywise risk isn't determined: independent rejects give about 64%, identical rejects 5%, and mutually exclusive equal-probability rejects can give 100%. No claim that the current grader rejects a valid caveat.[18]

Witnesses: `many-tests`, `checked-statistics`.

Suggested correction: Separate expected count from probability of one or more; condition the 64% on independence and use the union bound or dependence-aware method otherwise.

### F0448 — Logo polygon checks do not require a continuous drawn path

false_positive. Tasks: `logo-kwadrat`, `logo-trojkat`, `logo-gwiazda`, `logo-szesciokat`.

Source locations: `localbench/tasks/logo_tasks.py:112`, `localbench/tasks/logo_tasks.py:49`, `localbench/tasks/logo_tasks.py:119`, `localbench/tasks/logo_tasks.py:126`, `localbench/tasks/logo_tasks.py:133`.

For each polygon, translating an interior stroke while restoring its direction leaves all evaluated code-level geometry values unchanged but introduces two pen-up discontinuities. A regular/star polygon needs incident consecutive sides, not merely a match between the outermost endpoints and angles between unjoined vectors.[19]

Exact construction plus numeric coordinate metrics; no Logo execution or raw/effective score observation. _turns ignores continuity, path_closed compares only endpoints, and the polygon branch never calls discontinuities.

Witnesses: `logo-parser-trace`, `logo-polygon-continuity`.

Suggested correction: Check each adjacency (including cyclic final-to-first), then validate expected polygon/star geometry; do not confuse intended pentagram intersections with unintended gaps.

### F0449 — The Logo dash reference draws four different orientations, which the grader does not detect

wrong_expected. Tasks: `logo-kreski`.

Source locations: `localbench/tasks/logo_tasks.py:139`, `localbench/tasks/logo_tasks.py:49`.

The default north-facing turtle draws the first stroke upward, then draws east, south and west after successive 90° turns. The first two starts differ by (50,50), not (50,0). The effective dashes branch checks count four, lengths ten and exactly three gaps, all compatible with this wrong geometry.[19]

Independent integer traces for the four reference strokes and a correct horizontal control. No Logo program or evaluator executed.

Witnesses: `logo-parser-trace`, `logo-dashes`, `checked-logo-geometry`.

Suggested correction: Start east, keep heading, use pen-up advance 40 after each 10 stroke for start-to-start spacing 50. Grade lengths, horizontal shared baseline, spacing from starts, and absence of connecting ink.

### F0450 — Logo output-only checks omit required procedure, recursion or square constraints

false_positive. Tasks: `logo-procedura`, `logo-rekurencja`, `logo-zmienna`.

Source locations: `localbench/tasks/logo_tasks.py:146`, `localbench/tasks/logo_tasks.py:49`, `localbench/tasks/logo_tasks.py:156`, `localbench/tasks/logo_tasks.py:163`, `localbench/tasks/logo_tasks.py:189`, `localbench/tasks/logo_tasks.py:194`.

The square procedure evaluator grades a preexisting square without inspecting definitions, or appends a missing call. The tree predicate counts multiplicity of endpoint occurrences, not distinct adjacent branches, and a straight retraced diagonal passes its geometry checks. The variable-square predicate checks presence of a make substring, four 60-unit lengths and outer endpoints; even a connected non-square rhombus meets its geometry checks.[19]

Separate source trace and coordinate witnesses for predicate sufficiency only. No candidate texts or Logo programs were executed and no observed scores asserted.

Witnesses: `logo-parser-trace`, `logo-procedure-contract`, `logo-recursion-check`, `logo-var-square`.

Suggested correction: Validate the named callable and explicit requested call; test multiple parameter values and the tree's distinct incident edges and endpoint; validate right angles, continuity and dependence on the required variable.

### F0451 — The square-turn explanation grader conflates the wrong and corrected programs' totals

false_positive. Tasks: `logo-pulapka-kat`.

Source locations: `localbench/tasks/_uzupelnienia.py:249`, `localbench/tasks/logo_tasks.py:182`, `localbench/tasks/logo_tasks.py:187`.

The original program turns 4×45=180°, corrected version 4×90=360°. _trap_angle counts either 180 or 360 for the total without binding it to the original program.[19]

- `logo-pulapka-kat` / `wrong-original-total-with-right-per-side-turn`: 1 raw → 1 effective (static_text).

Suggested correction: Check that the original total is 180° and that 90° is the required per-side turn, not just that those numbers or 360° appear.

### F0452 — The Logo basics rubric does not check the fourth requested command

false_positive. Tasks: `logo-podstawy`.

Source locations: `localbench/tasks/_grupy_ocena.py:36`, `localbench/tasks/_uzupelnienia.py:248`, `localbench/tasks/logo_tasks.py:197`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The effective refusal-wrapped groups check reference fragments crossing command boundaries and an UP phrase, but never verify the meaning of `pd`. The wrong-pd answer retains all three fragments. Primary Logo manual distinguishes UP and DOWN, in the current drawing mode. The correct paraphrase is a separate proposal.[19]

- `logo-podstawy` / `wrong-pen-down-does-not-draw`: 1 raw → 1 effective (static_text).

Suggested correction: Use four semantic checks tied to command labels; validate enabling/disabling drawing in paint mode, not punctuation or order-specific command boundaries.

### F0453 — The four correct basic Logo definitions are not accepted as an independent paraphrase

false_negative. Tasks: `logo-podstawy`.

Source locations: `localbench/tasks/_grupy_ocena.py:36`, `localbench/tasks/_uzupelnienia.py:248`, `localbench/tasks/logo_tasks.py:197`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

All four meanings are present in a natural bullet-like response, but the first two effective groups require specific multi-command string fragments; the remaining group expects 'pióro do góry'. This is a distinct correct case, not the wrong pd example.[19]

- `logo-podstawy` / `valid-four-independent-command-definitions`: 0 raw → 0 effective (static_text).

Suggested correction: Check four independent meanings, matching each specific command even if formatting and wording differ.

### F0454 — The exterior-angle rubric accepts a wrong required comment

false_positive. Tasks: `logo-h-wielokat-wewnetrzny`.

Source locations: `localbench/tasks/etap28_9.py:178`, `localbench/static_eval.py:122`.

135° is the interior angle and 45° is the turtle turn. The grader counts the code literal 45 again as comment evidence and does not inspect the comment; a comment explicitly saying that the turn is 135° still satisfies the group.[19]

- `logo-h-wielokat-wewnetrzny` / `wrong-comment-with-correct-shaped-static-code`: 1 raw → 1 effective (static_text).

This frozen task is pure must_have; the exact answer is inert text for parent static replay only, not a candidate to run through the Logo interpreter.

Suggested correction: Require a correct distinct comment and verify either direction for the magnitude of the turn.

### F0455 — Three Logo references violate their requested drawing or return invariant

wrong_expected. Tasks: `logo-v-dwiesciezny-prostokat`, `logo-u-drzewo-binarne`, `logo-u-gwiazda-zmienna`.

Source locations: `localbench/tasks/etap28_9.py:200`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_10.py:409`, `localbench/tasks/etap28_9.py:228`.

The staircase reference keeps its step length, completes the square at stroke four and retraces it. The binary tree performs both backups at depth one even though both children do nothing, leaving the branchpoint. The growing pentagram reference uses a fixed 144° turn family in which strictly increasing edge lengths cannot close; the final turn cannot restore position. Variable-angle controls demonstrate that closure with increasing lengths is possible for a nonregular star, so do not claim the overall request impossible.[19]

Coordinate and finite-prefix proofs only. The effective graders are static keyword checks; no actual candidate use through any Logo process.

Witnesses: `logo-parser-trace`, `logo-spiral-stairs`, `logo-binary-tree`, `logo-growing-star`, `checked-logo-geometry`.

Suggested correction: Change the recursive side length in the spiral, give each nonbase tree call responsibility for its own return, and specify a dialect/construction for a nonregular star or ask for an impossibility proof under fixed turns.

### F0456 — Heading restoration and positional closure are different in Logo

wrong_expected. Tasks: `logo-h-kat-zewnetrzny`, `logo-h-grubosc-piora`.

Source locations: `localbench/tasks/etap28_10.py:317`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_h.py:390`.

Twelve equal moves separated by like-signed 30° turns close by opposite-vector cancellation; twelve unequal moves need not. The twelve-turn prompt does not explicitly state equal lengths; its result is conditional. Pen width does not affect the path, but the reference also posits a universal 360° positional rule, which is neither necessary nor sufficient for ending at the same point.[19]

Closed out-and-back trace without final turn restores position with final heading flipped; a twelve-turn path with one longer move restores heading but not position. No interpreter run.

Witnesses: `logo-turn-vs-position`.

Suggested correction: State equal lengths and same-direction turns for the polygon; separate vector sum zero from net heading modulo 360°. For pen width accept a geometric position-only explanation.

### F0457 — The Logo square-root reference wrongly denies the SQRT operation

wrong_expected. Tasks: `logo-u-pierwiastek`.

Source locations: `localbench/tasks/etap35_u.py:388`, `localbench/static_eval.py:122`.

Berkeley Logo expressly documents SQRT and the benchmark's mini-interpreter also has sqrt. This does not undermine the instruction to use Heron's method. Stabilization is tolerance/start dependent; the recurrence error is quadratic near the positive solution, with no universal iteration count.[20]

Witnesses: `logo-heron`, `logo-parser-trace`.

Suggested correction: Say 'without calling SQRT' rather than 'Logo has no sqrt'; give a stopping test and define the positive-input domain.

## Closed or overlapping leads

- `prob-monty-hall`: Related mechanism already reported as F0311; no duplicate new finding counted. The named host door still requires a tie-break model.
- `stat-hard-1-bayes-medyczny`: Tolerance concern overlaps general F0018; F0017 already records a conclusion-grading issue.
- `terraform-h-stan`: The historical S3 plus DynamoDB example is not stated as the only solution; no separate wrong-reference finding.
- `c-u-cstring-a-rozmiar`: The pointer-to-array alternative kept 0.75 counted credit; exact wording differs from the expected alternative, but the stronger zero-credit lead is not supported.

## Task coverage

| Task key | Disposition | Finding IDs | Inspection note |
|---|---|---|---|
| `stat-rozklad-dwumianowy` | finding | F0429, F0430 | Four fair flips: 4/16 = 1/4. frac_or_dec checks literal substrings, not equivalent fractions or the complete denominator; see fraction proposals. |
| `prob-bayes-test` | finding | F0431 | Posterior 1/6 rounds to 16,7%. Active _bayes searches an unbounded 16 prefix, not the stated percent, sign or rounding; see 16,0% case. |
| `prob-kostka-suma` | finding | F0429 | Fair dice give 3+2+1 = 6 favorable ordered pairs, 1/6. frac_or_dec whole-text literal fraction, no rational equivalence; see fraction proposals. |
| `prob-drzewo` | no_specific_issue_found |  | Total white probability 2/3; that token is also an intermediate conditional probability from urn 1, so whole-body frac_or_dec cannot distinguish it from the conclusion. |
| `prob-pulapka-urodziny` | finding | F0432 | Standard IID 365-day model gives 22 below and 23 above half. Pair count alone is intuition rather than a proof. _birthday reads 23 and cues anywhere, even in a wrong labeled result; case supplied. |
| `prob-zero-jedynka` | finding | F0437 | Singleton under U[0,1] is nonempty but null; impossible = empty event in the model. Refusal-wrapped must_have requires three long reference fragments; explicit uniform counterexample differs semantically only in wording. |
| `basic-prawd-kostka` | finding | F0434 | 1/6 ≈16,7%; effective kw has one OR group and thus does not verify both requested representations; see inconsistent fraction/percent case. |
| `prob-sum-2-kostki` | finding | F0429 | Sum 8 has five ordered pairs of 36. prob_set checks literal fraction and unbound numeric scales; see equivalent-fraction proposal. |
| `prob-karty-as` | finding | F0429 | Complement gives 1−C(48,2)/C(52,2)=33/221. Equivalent natural raw counts 198/1326 are not on prob_set whitelist. |
| `prob-bayes-choroba` | finding | F0429 | Same 1/6 numeric truth as prob-bayes-test but active prob_set; an exact decimal is fine, while exact unsimplified natural-frequency fraction 99/594 is not whitelisted. |
| `prob-urny-bayes` | no_specific_issue_found |  | A given red = 2/(2+4)=1/3, not 2/5. prob_set literal 1/3 and decimal/percent without conclusion binding; generic wrong-mention lead not separately retained. |
| `prob-wartosc-oczekiwana` | finding | F0433 | Fair-die mean 7/2 and variance 35/12. prob_set does not bind numbers to E versus Var; swapped labeled values supplied. |
| `prob-niezalezne-zdarzenia` | finding | F0433 | Intersection 0,2; union 0,7. prob_set unordered value hits ignore A∩B and A∪B labels; swapped case supplied. |
| `prob-bez-zwracania` | finding | F0429 | 5/8 ×4/7 = 5/14 = 20/56, valid exact fraction from ordered counts; only reduced literal is configured in prob_set. |
| `prob-warunkowe-parzyste` | no_specific_issue_found |  | 5 among 18 equally likely even-sum pairs. 5/36 is unconditional; prob_set literal 5/18 plus numeric scale; no separate text-span proposal for this task. |
| `prob-bayes-maszyny` | finding | F0426 | Wrong reference and configured target: B contributes 20 per 1000 defects, A contributes 6; B posterior 10/13 not 2/13. Exact paired cases supplied. |
| `prob-monty-hall` | no_specific_issue_found |  | Named door 3 conditions on host tie-break; same defect as shard07 F0311 (u-top-monty-hall), not a new mechanism. Attach as sibling only if parent opts for additional scope; fair tie-break gives 2/3. |
| `prob-rozkład-dwumianowy` | no_specific_issue_found |  | 5 choose 2 over 32 gives 10/32=5/16, both present in prob_set. Further equivalent fractions lead subsumed by stronger natural-count cases. |
| `prob-rozklad-poissona` | finding | F0017 | 9e^-3/2≈0,224. Existing F0017 conclusion weakness not recounted. The optional has_num explanation cues can reduce raw credit for a bare result despite the prompt not requiring work; not an effective-zero claim. |
| `prob-iloczyn-trojki` | finding | F0430 | Independent fair flips give 1/8; prob_set literal substring and unbound numeric scales. Exact wrong-denominator case supplied. |
| `prob-przynajmniej-jedna-szostka` | no_specific_issue_found |  | Complement 1−(5/6)^3=91/216. prob_set exact literal and unbound decimals; separately derived in elaboration task below. |
| `prawd-u-ruina-gracza` | finding | F0428 | At upper-capital barrier 20 the exact answer is 1/(1+(11/9)^10)≈11,85%; 11% is not usual rounding. If win 20 means profit, barrier 30 gives different probability. Rubric forces a narrow set of lexical values; qualify both interpretations. |
| `prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne` | no_specific_issue_found |  | 99 true and 4995 false per 100000 give 99/5094≈1,94%. Open numeric-slot lead: lexical body groups can credit references even if final number differs; not separately retained. |
| `prawd-u-zmienna-losowa-i-jej-funkcja` | no_specific_issue_found |  | CDF √y/2, density 1/(4√y) for 0<y<4; rest zero a.e. Reference's universal linear-only preservation is false; density at y=0 need not be defined by the displayed formula. Keep proof limited to stated example and explicit nonlinear preserving counterexample. |
| `prawd-h-niezalezne-nie-rozaczne` | finding | F0435 | Intersection {4,6}, P=1/3; reference wrongly calls 1/3 maximal (can attain 1/2 for equal events). Group expressly accepts 1/6; natural wrong count case supplied. |
| `prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci` | finding | F0436 | Reference {-1,0,1} equiprobable works. Alternative X∈{−2,0,2} is equally valid; canonical-specific group and one near-literal phrasing miss it on static trace; exact alternate supplied. |
| `prawd-u-warunkowanie-na-niezajsciu` | finding | F0427 | Nonblack second means white: 6 ordered white-white placements among 12 with second white =1/2. Full solution self-corrects initial 3/4 and short expect agrees with 1/2, but active first two groups target 3/4; exact opposing cases prepared for parent static replay. |
| `prawd-h-co-najmniej-jedno` | no_specific_issue_found |  | Exact union 91/216. Direct sum of disjoint success-count events is fully valid without computing zero successes; rubric relies on complement vocabulary. No replay proposal here; reference itself also shows direct route. |
| `prawd-v-bez-zwracania-i-wzor` | finding | F0435 | 1/221 = 12/2652 = 6/1326. Active group erroneously accepts 4/2652 (1/663), with an otherwise plausible sequential rationale; case supplied. |
| `prawd-u-warunkowanie-na-sumie` | finding | F0427 | Five eligible outcomes; intersection is 1/36 (not 5/36), sum event 5/36, conditional 1/5. Long solution wrong opening and mislabels intersection before final correction; short expect right but active rubric rewards wrong result and distractor. |
| `prawd-v-pierwsza-szostka` | no_specific_issue_found |  | E=6, P(T>3)=125/216. Short expect only lists the mean while full solution is complete; rubric last group accepts any 216/58 mention, but no selected case. |
| `prawd-u-dwa-etapy-bez-zalozenia` | no_specific_issue_found |  | Conditional stage-2 hazard 5% gives 10%+0,9×5%=14,5%, no independence needed. Full reference 44% with 30%/20% also correct; group rewards explicitly restating 0,855. No separate claim. |
| `prawd-h-sito-paradoks` | no_specific_issue_found |  | Two independent sensitivity events give 99%; false alarms require assumptions on healthy cases and decision rule. Rubric's false-alarm group is not determined by the given sensitivity; no effective-zero claim or separate case. |
| `stat-mediana` | finding | F0439 | Correct (9,7,7) for mean, median, mode. _desc substring allows median/mode 70 and generic :9; use precise, labeled fields. |
| `stat-odchylenie` | finding | F0438 | Population sigma = sqrt(32/8)=2. Prompt requires only σ = 2,00, but active refusal-wrapped must_have requires unrelated explanation phrases, none contained in answer. |
| `stat-percentyl` | finding | F0439 | Median-of-halves Q1=2,5 Q3=6,5 IQR=4. _iqr checks prefixes rather than complete values (e.g. 2,55; 6,55; 40). |
| `stat-korelacja` | finding | F0437 | Strong positive association, plausible heat confounding, no causal conclusion. Refusal-wrapped must_have requires literal reference fragments, including a proof-overstatement that one needs experiment/randomization. See fully paraphrased case. |
| `stat-clt` | finding | F0442 | Standardized mean under i.i.d. finite positive variance has asymptotic normal law; unstandardized mean converges to a point mass. Reference may mean normal approximation, not literal weak limit. kw can reward universal small-sample normality; bounded Bernoulli counterexample. |
| `stat-p-wartosc` | finding | F0441 | A tail probability under the specified null model, not null truth probability or effect magnitude. Active kw overlaps cues from the incorrect inversion; wrong interpretation case supplied. |
| `stat-pulapka-srednia-mediana` | finding | F0440 | Mean 7600, median 4000 and more typical. Effective refusal-wrapped must_have checks only two exact rationale phrases, not either statistic; wrong labeled numeric case supplied. |
| `stat-test-ab` | finding | F0443 | Assuming independent users, B−A is 0,5 pp, SE≈1,36 pp for the difference, not the 0,9–1,0 pp marginal SE; direct 95% interval includes zero. Active reference phrases reject a correct three-sentence explanation. |
| `stat-pulapka-ekstrapolacja` | no_specific_issue_found |  | Linear extrapolation can fail from trend changes and model misspecification; not inherently biased when truth is linear. kw permits content-light mentions, but no separate proposal here. |
| `basic-mediana-3` | finding | F0017 | Even-size median =7; effective has_num recognizes labels and still has existing F0017 finding. No new issue counted. |
| `stat-hard-1-bayes-medyczny` | finding | F0017 | 99/5094≈1,943% →1,9%. F0017 known. The tolerance centered on 1,94 also admits 1,99 although prompt wants one decimal; general precision class F0018, no new proposal. |
| `stat-hard-2-wariancja` | finding | F0017 | Sample variance 32/7→4,57. F0017 known; overlapping generic tolerance issue F0018 not reproposed here. |
| `stat-hard-3-wartosc-oczekiwana` | finding | F0017 | Net 50/6−10=−5/3 zł; reference rounds correctly. Existing F0017 conclusion weakness not repeated. |
| `stat-hard-4-rozklad-dwumianowy` | finding | F0017 | 1−(5/6)^10≈83,8494% rounds to 83,8%. Existing F0017; oversized tolerance is general F0018 class, not repeated. |
| `stat-vhard-1-berkeley` | finding | F0444 | A: men 60%, women 50%; B: men 10%, women 40%; both aggregate 65/150. No classical same-direction reversal; strata have opposite directions and aggregate is a tie. Active must_have matches names without verifying percentages. |
| `stat-hard-5-mediana-parzysta` | finding | F0433 | Median 9, range 12. _two_values correctly allows unattached unordered values, but must reject explicitly swapped labels; case supplied. |
| `stat-vhard-2-pulapka-kowariancji` | finding | F0445 | Summer is not fixed temperature and annual r=0,9 does not determine summer r. Exact same annual correlation can coexist with summer r=+1 or −1; conditional interpretation supplied. |
| `stat-hard-6-przedzial` | finding | F0438 | B under frequentist interpretation. _wybor_litery gates wrong letters, but after correct bare B still delegates to three lexical groups; correct reasoning can lack the redundant declaration and canonical explanation phrases. Exact complete paraphrase supplied. |
| `stat-vhard-3-pulapka-sredniej` | finding | F0446 | Same nonnegative total over fewer or equal distinct paying clients implies per-client average ≥ per-transaction average. Reference reverses inequality; swapping the labels can work but roles are not identifiable from rates alone. |
| `v-top-bayes-trzy-maszyny` | finding | F0017 | 6/(5+6+10)=2/7→28,57%. Existing F0017; generic F0018 precision overlap not repeated. |
| `v-top-bayes-medyczny` | finding | F0017 | 99/(99+999)≈9,02%. Existing F0017; no separate task-specific defect selected. |
| `u-top-urodziny-23` | finding | F0017 | 1−(365)_23/365^23≈0,5073 under IID; F0017 already covers numeric conclusion. No new finding. |
| `stat-h-pvalue-to-nie-szanse` | finding | F0441 | Correct definition is a statistic at least as extreme under null; wrong interpretation can hit all active groups without that direction. Grouped with stat-p-wartosc, with ASA primary statement. |
| `stat-h-odchylenie-n-czy-n-minus-1` | no_specific_issue_found |  | √(8/5)=1,26 and √(8/4)=1,41 evaluate different estimands. Bessel makes variance unbiased, not its square root. Long reference distinguishes variance in body; short expect is ambiguous, no separate bias allegation. |
| `stat-h-korelacja-nie-przyczynowosc` | no_specific_issue_found |  | Heat is a plausible common cause but data do not identify the actual cause. Reverse causation and mediation are still causal, and request allows any two noncausal mechanisms; independent chance plus time trend example supplied. |
| `stat-u-wielokrotne-testowanie` | finding | F0447 | E[V]=1 for 20 exact-size null tests regardless of dependence; 64% FWER requires independence, unstated and unjustified for reused data. Exact common-decision control gives 5%; no rejection claim for valid caveat. |
| `stat-u-test-wielokrotny` | no_specific_issue_found |  | Number of effective test comparisons, α and joint null dependence are not specified; full reference's 64% is conditional on 20 independent exact-0,05 tests, not a guaranteed design fact. Active rubric doesn't require quantitative risk, only cues; no retained wrong-score case. |
| `stat-h-srednia-a-mediana-dochnen` | finding | F0440 | Mean 7600, median 4000 and typical. Effective groups omit literal 4000, and wrong median can pass with otherwise relevant text; grouped with salary sibling. |
| `logo-kwadrat` | finding | F0448 | Runtime-fed polygon grader validates lengths, outer endpoints and unsigned adjacent vector angles, not continuity. Exact disconnected square controls are geometry-only, not submitted/executed Logo. |
| `logo-trojkat` | finding | F0448 | 100-unit equilateral triangle uses turn 120°. Same polygon discontinuity weakness, including triangles; derived via interior-edge translation. |
| `logo-gwiazda` | finding | F0448 | Standard pentagram, five equal sides and turn 144°. Same polygon discontinuity weakness, independent of intended self-intersections; exact construction translates an interior stroke. |
| `logo-szesciokat` | finding | F0448 | Six 50-unit sides, turns 60°. Same endpoint-only closure and no continuity check; geometric family witness. |
| `logo-kreski` | finding | F0449 | Reference starts north and turns between dashes, drawing N/E/S/W at wrong spacing; grader only tests count, lengths and nonzero gaps, not orientation or offset. Bounded coordinate witnesses, no program execution. |
| `logo-procedura` | finding | F0450 | Parameter 50 square reference valid. Effective proc branch can append the call when missing, and checks geometry alone if top-level drawing already succeeds, so requested definition/explicit call are not both required. Static geometric proof only. |
| `logo-rekurencja` | finding | F0450 | Depth 2 has three nonbase calls; six pen-down segments include retracing, spans 10 and 10+5√3 (docstring/message inaccurate). _tree tests multiplicity and spans but not recursion/return/topology; independent collinear diagonal retrace control. |
| `logo-analiza-figury` | no_specific_issue_found |  | Regular hexagon, perimeter 300. _hexagon_analysis accepts 300 anywhere and name as loose substrings; no separate semantic anticipation claim. |
| `logo-analiza-obrotu` | no_specific_issue_found |  | 12 iterations and 360° total, not heading delta modulo 360. Refusal-wrapped must_have checks two near-literal labeled fragments; correct exact format works statically. |
| `logo-pulapka-kat` | finding | F0451 | Wrong program turns 180°; square version 90° per step. _trap_angle conflates original total 180° with corrected total 360°; case gives wrong original total but other correct facts. |
| `logo-zmienna` | finding | F0450 | Reference draws 60×60. _var_square tests a make substring, 4 lengths and endpoint only, no right angles, use of n or continuity. Exact non-square 3–4–5-based rhombus witness. |
| `logo-podstawy` | finding | F0452, F0453 | Reference definitions sound. Effective refusal-wrapped rubric checks forward/right via cross-command fragments and pen-up, but no pen-down fact. Exact complete paraphrase and wrong pd cases separate. |
| `logo-h-petla-kat` | no_specific_issue_found |  | Equal lengths plus eight evenly spaced headings guarantee position return (opposite pairs cancel), not global 360° alone. Static groups can accept incorrect six-side edit merely by 60 mention; no separate case retained. |
| `logo-v-rekurencja` | no_specific_issue_found |  | Intended four moves and five calls including n=0; without guard no algorithmic termination; standard iteration equivalent. Printed inline TO/END is pseudocode presentation; no interpreter claim or unbounded test. |
| `logo-u-spirala` | no_specific_issue_found |  | Ten lengths 10..100 sum 550, total heading turn 300°, endpoint nonzero by vector sum. Reference's heading-only implication is insufficient in general; separate positional/heading condition discussed with other tasks. |
| `logo-h-wielokat-wewnetrzny` | finding | F0454 | 45° exterior, 135° interior. Static rubric uses 45 twice and cannot require an actual comment; negative case has a misleading 135° comment, not assessed by executing Logo. |
| `logo-v-dwiesciezny-prostokat` | finding | F0455 | Reference passes fixed :bok=50 recursively, returns to origin after four and retraces first two strokes. Varying side lengths yields a square spiral; exact endpoints for both; static rubric does not inspect update. |
| `logo-u-gwiazda-zmienna` | finding | F0455 | Fixed 144° with strictly increasing side lengths cannot close by projection on first direction; rotating after the final move cannot alter position. Variable turns can close a nonregular star; exact rational-coordinate witness restricts the impossibility to the reference's construction. |
| `logo-h-kat-zewnetrzny` | finding | F0456 | Twelve 30° turns guarantee same heading, not positional closure unless move lengths/directions cancel. Equal lengths are implicit at best; explicit alternate with one altered length, exact displacement. |
| `logo-h-prostokat-procedura` | no_specific_issue_found |  | Alternating sides and 90° returns to start. Static rubric ignores second turn and checks no trace; no separately retained case beyond observed general cue limitation. |
| `logo-v-petla-zagniezdzona` | no_specific_issue_found |  | Under equal-length inner sides, 12 strokes, four same-origin triangles rotated by quarter turns. Shared origin is exact; do not infer edge overlap merely from total turning. No separate score claim. |
| `logo-v-pozycja-koncowa` | finding | F0438 | Cartesian endpoint (50,100), east. Static rubric demands duplicate x/y assignments as two independent hits beyond correct tuple; concise complete answer expected raw 0,60 → zero pending parent replay. |
| `logo-u-drzewo-binarne` | finding | F0455 | At n=1 children do nothing but reference backs up along both branch directions, creating nonzero displacement from branch point even at base-adjacent node. Exact depth-one coordinates and clean recursive invariant; static only. |
| `logo-u-rozeta` | no_specific_issue_found |  | Reference's equal pen-up translations create a regular 12-gon of origins around an offset center, not radial displacements about the starting point. Prompt leaves center/reset ambiguous; no categorical reference rejection or score proposal. |
| `logo-v-repcount` | no_specific_issue_found |  | Berkeley Logo REPCOUNT returns current repeat iteration. Direct forward repcount is correct without multiplier; rubric’s fourth group unnecessarily seeks an explicit multiplication cue. No effective-zero claim. |
| `logo-u-pierwiastek` | finding | F0457 | Heron update correct for a>0 with x>0; iteration count depends on start/tolerance and no fixed count. Reference claim Logo lacks a square-root operation contradicted by Berkeley SQRT and local _atom; not a requirement to use SQRT. |
| `logo-h-grubosc-piora` | finding | F0456 | PEN size changes stroke appearance, not vector displacement. Reference conflates heading restoration with positional closure; static rubric demands angle cues despite a sufficient position-only explanation. |
| `tf-s3-bucket` | no_specific_issue_found |  | Regex does not require requested bucket name or bind output to it; reference’s resource ID is the bucket name for this resource. Keep any control entirely unevaluated by Terraform/AWS. |
| `tf-locals-count` | no_specific_issue_found |  | Reference depends on undeclared subnet variable and AMI data source when treated as standalone; regex omits instance_type and does not bind the local or splat to required fields. Empty subnet list is an unstated precondition. |
| `tf-state` | finding | F0394 | Two groups require literal plus/slash wording from the reference, not normal prose about collaborative locking and state confidentiality. DynamoDB is not mandatory for the S3 backend. |
| `tf-plan-review` | finding | F0395 | Two changes are shown as different actions for one address; in-place does not mean uninterrupted service, especially a major RDS engine upgrade. Literal slash wording needs a natural-answer replay. |
| `tf-module-inputs` | finding | F0396 | Regex checks field/type/contains tokens but does not require description, the permitted pool, or use of var.environment as the tested value. |
| `dockerfile` | finding | F0397 | Regex requires COPY --from=build although a differently named build stage is legal. Also check if only stage evidence, rather than actual dependency installation, is observed. |
| `terraform-h-stan` | no_specific_issue_found |  | Correct map and jointly locked backend principle; S3+DynamoDB is one historical setup, not a universal requirement. Do not infer a defect solely from naming it as an option. |
| `terraform-v-import-drift` | no_specific_issue_found |  | CLI import versus configuration import needs distinction; detailed exit code 2 indicates a nonempty plan, not specifically external drift. Review refresh-only recommendation and scoped correction. |
| `terraform-u-for-each-pulapka` | finding | F0400 | Count addresses are stable numeric slots; shifting values does not rename surviving slots. Removed last slot is destroyed; retained slot can update or replace depending on schema. for_each key stability is a separate point. |
| `terraform-h-plan-nie-zmienia` | finding | F0398 | Default planning refreshes known remote objects. Empty state alone cannot explain no changes when actual configuration still declares resources. Wrong account/workspace/config and nondefault refresh are distinct possibilities. |
| `terraform-h-licznik-indeks` | finding | F0400 | Prompt explicitly states replacement appears; answer should explain changed arguments at retained address versus deleted tail address, not a blanket instance-identity change. |
| `terraform-h-zaleznosc-cykliczna` | no_specific_issue_found |  | Mutual value dependency and an intermediate independent association are appropriate; merely adding depends_on without removing an edge does not solve a cycle. No stronger specific issue yet. |
| `terraform-v-licznik-a-for-each` | finding | F0400 | Position indexing can be appropriate for interchangeable resources; reference generalizes from lists with meaningful identity or order changes. Candidate wording may receive partial credit without six preferred terms. |
| `terraform-v-stan-zdalny-blokada` | no_specific_issue_found |  | Two separate local states do not overwrite the same state file. Shared unlocked writes and independently managed resources are distinct concurrent failure scenarios; rubric insists on local-state words and pipeline. |
| `terraform-v-sekret-w-stanie` | finding | F0402 | Sensitivity redacts display, not persistence. External secret storage alone does not prevent state persistence if Terraform reads/passes the plaintext into ordinary attributes; scope to applicable ephemeral/write-only support or IDs. |
| `terraform-u-migracja-stanu` | no_specific_issue_found |  | A destructive plan is a stop signal but not proof of wrong address; concurrent configuration changes may require replacement. Correct move of already-managed object does not need import, which is nevertheless a grading group. |
| `terraform-u-srodowiska-jeden-kod` | finding | F0401 | Independent state does not require a different backend configuration for each CLI workspace; workspaces may share backend configuration and credentials, which matters for isolation. |
| `terraform-u-import-vs-generate` | no_specific_issue_found |  | Do not conflate CLI import with import block and plan-time generation. Exact adoption can coexist with intended harmless changes; zero change expectation is more safely stated as zero unintended resource change. |
| `terraform-v-depends-on` | finding | F0399 | Heredoc interpolation of a resource attribute remains a Terraform expression reference. Raw literal IDs or out-of-band templating have a different dependency story. Grader requires explicit recommendation words. |
| `terraform-u-modul-a-stan` | no_specific_issue_found |  | Address refactoring and moved block are valid; rubric makes moved vocabulary required even when state mv is the sole correct option described. Check exact raw/effective loss before labeling. |
| `terraform-h-licznik-na-mapie` | finding | F0400 | The answer overstates replacement upon value shifts; distinguish tail slot deletion, retained address argument changes, and explicit mapping. Import only for a suitable detached/unmanaged case, not default move. |
| `ef-podstawy` | finding | F0403 | Prompt explicitly asks to name AsNoTracking but four groups omit that method. Tracked identity resolution can sometimes use less memory when repeated rows represent one entity; avoid universal no-tracking performance guarantee. |
| `ef-migracje` | no_specific_issue_found |  | Command pair is correct; recommendation about avoiding all generated edits is too strong if independently edited snapshots conflict. Compare vendor team-migration guidance for version and severity. |
| `ef-pulapka-lazy-loading` | no_specific_issue_found |  | Relationship fixup can create a cycle without lazy loading, and no-tracking plus Include is not a general cycle prevention guarantee. Rubric admits Include/AsNoTracking as response-side criterion. |
| `ef-pulapka-tracking-zapis` | finding | F0404 | Tracked requery is a valid fix; no need to mark a whole graph modified. Rubric requires Update/Attach/Modify/Entry words even when query-tracking is correctly restored. |
| `ef-u-n-plus-jeden-projekcja` | finding | F0405 | Reference incorrectly generalizes that nested ToList in a navigation projection cannot translate and necessarily causes an extra query per parent; vendor versioned examples and paged projection matter. |
| `ef-v-tracking-nadpisuje-zmiany` | finding | F0406 | Default tracked changes are property-level; disjoint edits alone do not cause whole-row last-write loss. Distinguish detached Update/all-marked from tracked change detection and validate token advice separately. |
| `ef-v-rekurencja-i-cykl-nawigacji` | no_specific_issue_found |  | Cycles depend on actual graph and serializer; stack overflow/never-ending JSON is not inevitable. DTO projection is a valid independent remedy; count a finding only if concrete wording or score substantiates it. |
| `ef-u-dlugo-zyjacy-kontekst` | no_specific_issue_found |  | Scoped short-lived unit of work is appropriate. Tracking can preserve stale property values and retained references; never reclaimed across entire process is not unconditional. Distinguish normal retention from leak. |
| `ef-h-asenumerable-przed-where` | finding | F0408 | AsEnumerable changes operator binding, not immediate materialization. AsQueryable cannot resurrect a provider after a client-side enumerable filter; normal modern translation failure is exception outside top projection. |
| `ef-v-include-i-filtrowanie-nawigacji` | finding | F0407 | Filtered Include introduced in EF Core 5.0, not later; unsupported expression need not be compiler rejection. Tracked fixup can include previously tracked entities not matching filter and marks navigation loaded. |
| `ef-u-konflikt-wspolbieznosci` | finding | F0406 | Stale original and current price match in second tracker; database value is not consulted when deciding changed properties. Price loss needs another cause, e.g. full entity marked modified. Consider merging mechanism with prior EF row-overwrite task. |
| `ef-h-kolumna-not-null-w-migracji` | no_specific_issue_found |  | Backfill then NOT NULL addresses existing rows; distinguish NULL and empty string and database-specific defaults. No strong separate issue demonstrated yet. |
| `ef-v-executeupdate-i-tracker` | finding | F0409 | Query can still go to database while tracking returns previously tracked values. Separate writer context alone does not refresh already tracked reader; Reload or fresh/no-tracking read do. |
| `ef-u-projekcja-z-podzapytaniem` | no_specific_issue_found |  | Count() aggregate is commonly SQL-translatable; changing to property syntax is not a general cure. Need exact provider/version and query pipeline to diagnose 5000 calls. Use primary examples of translated navigation Count or projection. |
| `ef-v-tracking-a-projekcja` | finding | F0410 | Scalar-only DTO avoids tracking, but projecting an entity into anonymous type or DTO can still track it. Rubric does not check requested limitation; track unrelated context-wide SaveChanges effects separately. |
| `ef-u-async-w-petli` | finding | F0411 | One query in a loop is N, not necessarily N+1. Batched approach must preserve output order, multiplicity and any per-item semantics as applicable. Correct batching explanation need not use N+1 jargon. |
| `ef-h-zmiana-sledzenia` | no_specific_issue_found |  | Partial property marking and requery-with-modification both work; reference’s all-column wording must exclude keys and generated/non-updatable columns. Rubric wording may penalize concise tracked-only solution. |
| `py-listy-skladane` | finding | F0011 | Tests exercise n=0,1,4 and correct sequence; prompt does not require comprehensions despite key/title. No candidate code executed. |
| `py-slownik-grupowanie` | finding | F0011 | Concrete mixed-key example and empty input checked; per-key list order implied and observed only for first repeated key. No specific issue yet. |
| `py-dekorator-czas` | finding | F0011 | Tests single sync function with one positional argument, verify return on fourth call and accessible counter. No need to presume async support; consider keyword/independent-wrapper tests only if material. |
| `py-generator-fib` | finding | F0413, F0011 | Eight-item prefix does not test continuing beyond eight, generator type or sentinel termination. Finite example completing first eight is an ordinary requirement gap; static fixture analysis only until vetted test. |
| `py-wyjatki-wlasne` | finding | F0011 | Tests subclass, one invalid and two valid values; boundary below 10 not checked but broad requirement semantics clear. No specific material defect yet. |
| `py-pulapka-mutable-default` | finding | F0011 | Tests implicit isolation and explicit list equality, not mutation/identity of supplied list; returning a replacement would violate append-to-supplied-list reading. Distinguish that exact requirement from broad mutable-default protections. |
| `py-pulapka-plytka-kopia` | finding | F0412, F0011 | Row copies of integers satisfy tested fixture. Arbitrary nested mutable cell can remain shared; prompt says independent list-of-lists without cell-type qualifier. Need scope finding to unqualified contract. |
| `py-u-domkniecie-petla-pozniej` | finding | F0414 | Exact reference includes invalid duplicate lambda parameter; a default stores an object reference, not a copy. Two meaningful alternatives allowed without suggesting defaultdict as closure repair. |
| `py-v-gil-i-watki` | finding | F0415 | Claim only holds for GIL-enabled CPython; 3.13+ free-threaded build and extension release scope needed. Prompt asks I/O benefit, rubrics also demand processes. |
| `py-v-obiekt-mutowalny-w-kluczu` | no_specific_issue_found |  | Key-equivalence contract is stable equal hashes; equality is not exclusively an incidental collision resolution concept. Ordinary correctness requires both strategies; groups do not count strategies separately. |
| `py-u-asycon-oczekuje-w-petli` | finding | F0416 | Blocking sleep stalls the event loop but does not itself explain saturated CPU. Synchronous computation or awaiting without suspension can account for CPU and lack of progress; separate diagnostics. |
| `py-h-is-a-rowne` | finding | F0417 | Separate REPL compilation can produce distinct noncached ints; shown same-line semicolon form may reuse a constant. Constant pooling versus constant folding, and implementation versus language guarantee, need control. |
| `py-v-domyslny-argument-a-rekurencja` | no_specific_issue_found |  | Mutation versus concatenation and definition-time default are well identified. Reference’s absolute rule about immutable defaults is stronger than necessary; not automatically a material defect. |
| `py-u-eq-bez-hash` | finding | F0418 | Prompt’s insertion is impossible under standard __eq__-only definition. Reference recognizes TypeError, but final claim that hash is computed only once is misleading for lookup; isolate with safe call instrumentation. |
| `py-h-krotka-z-lista-w-srodku` | no_specific_issue_found |  | Tuple slots are immutable, not transitive contents; plain list element makes tuple unhashable. A mutable element with identity-based hash need not change hash on mutation; narrow reference wording if promoted. |
| `py-v-kopiowanie-obiektu` | finding | F0419 | deepcopy uses memo to preserve cycles and sharing for standard containers. It is not mandatory when a selective copy suffices, and file/socket resources are not ordinarily copied by a custom method in these built-ins. |
| `py-u-rekurencja-i-limit-glebokosci` | no_specific_issue_found |  | Cold linear chain and recursion limit are reasonable; a warm cache or different recurrence can shorten actual stack depth. Number 1000 is environment-specific; assess if rubric wrongly requires it. |
| `py-v-domyslny-argument-mutowalny` | finding | F0420 | Prompt asks why; two of four rubric groups require remediation language. A complete explanation can be scored only .5 because it does not supply an unrequested fix. |
| `py-u-gil-a-watki` | finding | F0415 | Two distinct paths asked, but GIL/process/CPU/I/O tokens can score without a second CPU remedy. Same unqualified GIL assumption as sibling; deduplicate mechanism. |
| `python-h-domyslny-argument` | no_specific_issue_found |  | Shared default and None sentinel align with task; reference appropriately notes deliberate state use. No specific material defect yet. |
| `c-hello-args` | no_specific_issue_found |  | Native launch with no extra arguments supplies argc=1 on ordinary hosted runtime; stdout comparator alone cannot prove printf. Review global duplicate on algorithm/required-API gaps before claiming new finding. |
| `c-petla-suma` | no_specific_issue_found |  | Expected stdout tests arithmetic result only. Prompt does not prescribe loop despite key, so another correct computation is acceptable; avoid comparing algorithm beyond task. |
| `c-wskazniki-zamiana` | no_specific_issue_found |  | Comparator checks only output, not required callable or actual exchange through pointers. Scope to native grading contract without executing alternate submission. |
| `c-tablica-max` | no_specific_issue_found |  | Known array and exact numeric answer consistent; comparator sees output but no extra samples. Fixed-input request, not a general array API. |
| `c-napisy-dlugosc` | no_specific_issue_found |  | forbid_in_code is a literal substring in localbench/quality.py, not a call test; a comment or innocuous identifier can falsely trigger. Check whether already reported; prompt, reference and length agree. |
| `c-malloc-tablica` | no_specific_issue_found |  | Exact displayed squares checked, malloc/free behavior not verified by output; inspect duplicate mechanism across native tasks. Do not execute candidate code. |
| `c-struct-srednia` | no_specific_issue_found |  | Output does not establish struct Punkt declaration or computation; average and requested precision independently straightforward. Group by shared contract if retained. |
| `c-pulapka-dzielenie` | finding | F0421 | Reference uses floating literals rather than the explicit cast requested; expected output comparator does not require cast. No compile-run claim about this reference yet. |
| `v-top-c-sito` | no_specific_issue_found |  | Expected count/max 25/97; comparator does not establish requested sieve algorithm. Scope as an explicit algorithm requirement, not requirement inferred from key. |
| `u-top-c-liczby-doskonale` | no_specific_issue_found |  | Expected four outputs and reference divisor enumeration agree; prompt permits multiple algorithms. No specific issue other than global output-only scope yet. |
| `c-h-przeciek-o-jeden-bajt` | no_specific_issue_found |  | Out-of-bounds element is not necessarily one byte; allocator padding and corruption are possible, not guaranteed. Documentation or static analysis only; no memory violation execution. |
| `c-v-ub-znika-przy-optymalizacji` | no_specific_issue_found |  | Effective type permits exceptions (character or compatible types); unspecified cast alone is insufficient to prove the specific narrative. Describe legal access defensively; no UB launch. |
| `c-u-funkcja-w-obsludze-sygnalu` | no_specific_issue_found |  | Correct distinction async-signal-safe versus unsafe standard I/O/allocator. write is POSIX-specific and safe for this purpose under its preconditions; do not trigger signal race. |
| `c-h-sizeof-tablicy-w-funkcji` | finding | F0422 | Array parameter adjustment is correct; no-Wall-warning justification false for compilers diagnosing sizeof array parameters. Macro at caller helps compute size, not pass it by itself. Collect diagnostics on safe isolated source. |
| `c-v-scanf-i-niezainicjalizowana-zmienna` | finding | F0423 | Checking result and returning on failure is sufficient; zero initialization not additionally mandatory. Do not read uninitialized data in any fixture. |
| `c-u-wskaznik-na-zmienna-lokalna` | no_specific_issue_found |  | Lifetime failure is real; unconditional claim that no warning without -Wall is not portable. Do not run dangling-reference case; if needed capture compiler docs, not executable UB. |
| `c-h-brak-zakonczenia-nul` | finding | F0424 | Six-byte terminated string or explicit length output solves task. A four-character precision can truncate requested text; rubric rewards named APIs and misses some valid forms. No out-of-bounds fixture execution. |
| `c-v-modulo-dla-ujemnych` | finding | F0425 | C remainder sign is correct; double-mod expression can overflow signed int near maximum for positive residues. Compute r once and add positive size only when r<0; independently prove representable range, no overflowing execution. |
| `c-u-wskaznik-na-wskaznik` | no_specific_issue_found |  | Valid output pointer plus malloc failure is immediate ordinary control for caller value remaining NULL; reference instead emphasizes invalid-pointer undefined behavior that does not promise same symptom. No unsafe fixture. |
| `c-v-printf-znak` | no_specific_issue_found |  | Plain char to int promotion with %d on common implementations is not a variadic mismatch and does not explain a huge value by itself. Without actual code, cannot know root cause. Document language/ABI scope. |
| `c-u-cstring-a-rozmiar` | no_specific_issue_found |  | Parameter adjustment accurate; valid pointer-to-array syntax can be graded below full when answer does not use structure or strlen token. Numerically 4 and 8 are examples, not ISO guarantees. |
| `c-h-znak-ze-signed-char` | no_specific_issue_found |  | Plain char signedness and representability are implementation-dependent. Conversion of 200 may give -56 on conventional 8-bit signed char, not generally mandated by C11. %u detail needs type and format caveats. |

## Verification and limits

- Each disposition covers the frozen prompt, reference and effective grader. No-specific-issue does not imply absence of defects.
- Grading observations use references and constructed controls, not model outputs. Regex scoring is not HCL/Docker validation or an infrastructure deployment.
- Eight Logo interpreter cases and seventeen executable Python/C references are outside static replay. Logo geometry conclusions use source traces and coordinate proofs; independent Python checks use fixed audit-written fixtures. No candidate execution, unsafe native examples or unsafe memory probes were used.
- Primary documentation establishes scoped behavior; no live provider, database, infrastructure or inference runs. Nine focused tests are not the full suite. Score prevalence outside the exact tested cases was not measured.
- Raw values strictly below 2/3 count as zero. Scores at or above 2/3 can retain partial credit; observations preserve the exact raw and effective scores.

Exact frozen inputs, witnesses, and replay files: `task-assessment-evidence/shard-09-support/`.

## Sources

[1] AWS RDS: PostgreSQL version upgrades. https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.PostgreSQL.html
[2] HashiCorp: terraform plan. https://developer.hashicorp.com/terraform/cli/commands/plan
[3] HashiCorp: references to named values. https://developer.hashicorp.com/terraform/language/expressions/references
[4] HashiCorp: count. https://developer.hashicorp.com/terraform/language/meta-arguments/count
[5] HashiCorp: CLI workspaces. https://developer.hashicorp.com/terraform/cli/workspaces
[6] HashiCorp: managing sensitive data. https://developer.hashicorp.com/terraform/language/manage-sensitive-data
[7] Microsoft: EF Core change tracking. https://learn.microsoft.com/en-us/ef/core/change-tracking/
[8] Microsoft: new features in EF Core 6.0. https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-6.0/whatsnew
[9] Microsoft: new features in EF Core 5.0. https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-5.0/whatsnew
[10] Microsoft: eager loading and filtered Include. https://learn.microsoft.com/en-us/ef/core/querying/related-data/eager
[11] Microsoft: client versus server evaluation. https://learn.microsoft.com/en-us/ef/core/querying/client-eval
[12] Microsoft: tracking vs. no-tracking. https://learn.microsoft.com/en-us/ef/core/querying/tracking
[13] Python 3.13: free-threading support. https://docs.python.org/3.13/howto/free-threading-python.html
[14] Python 3.13: time.sleep. https://docs.python.org/3.13/library/time.html
[15] Python 3.13: copy. https://docs.python.org/3.13/library/copy.html
[16] GCC: warning options. https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html
[17] American Statistical Association Releases Statement on Statistical Significance and P-Values. https://www.amstat.org/asa/files/pdfs/P-ValueStatement.pdf
[18] NIST/SEMATECH e-Handbook: Bonferroni’s method. https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm
[19] Berkeley Logo User Manual: Turtle Graphics. https://people.eecs.berkeley.edu/~bh/docs/html/usermanual_6.html
[20] Berkeley Logo User Manual. https://people.eecs.berkeley.edu/~bh/usermanual
