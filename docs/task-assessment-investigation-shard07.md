# Benchmark task assessment investigation — shard07

## Scope and verdict

Complete for the bounded review scope: **183 tasks** with individual dispositions; **28 confirmed findings** (F0289–F0316) affecting **65 distinct tasks**. No pending adjudication within this scope.

The benchmark can reward wrong answers, reject correct alternatives, and attribute Windows runtime failures to model answers. Repair the demonstrated reference, grading and runtime defects before using shard07 scores for semantic ranking.

Snapshot: `097b8513894005ab05312b5c794bbff0136944db`. Earlier reports, their evidence and tracked files were left unchanged.

Domains: linux (43), javascript (28), msbuild (21), aws (24), nuget (18), nhibernate (17), probabilistyka (15), olap (17).

Verification: 236 exact evaluator observations compared across two runs, no mismatches; 4 focused tests passed. Evidence includes 32 independent witness records and 23 cited primary documents/source files.

Overall audit: 1,234/1,786 tasks finalized; 552 remain.

Canonical evidence: [bundle](task-assessment-evidence/shard-07.json), [coverage ledger](task-assessment-evidence/shard-07-coverage.ndjson), [finding ledger](task-assessment-evidence/shard-07-findings.ndjson).

All submissions below are constructed controls, not model responses. The bundle preserves their exact text, raw scores, effective unweighted credit, grading scope and detail. A raw score below 2/3 counts as zero; an accepted partial score is not a rejection.

## Confirmed findings

### F0289 — Two shell references split filenames containing line breaks

wrong_expected / medium. Tasks: `linux-xargs`, `linux-edge-quoting`.

Source: `localbench/tasks/shell_linux.py:23`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/shell_linux.py:149`, `localbench/tasks/_ext.py:104`.

The counting pipeline in linux-xargs counts newline characters, not directory entries. The line-delimited mapfile alternative in linux-edge-quoting also splits one valid filename into two records. The references include other ideas that are valid; only these specific alternatives are wrong. An independent byte fixture uses newline-bearing names without assuming native Windows can create such filenames.[3]

Exact case labels and observed raw → effective credit:

- `linux-xargs` / `correct-replacements`: 0.5 → 0 (static).

Independent evidence keys: `bash-records`.

Suggested correction: Use one unambiguous record per match (e.g. fixed-byte output for counting, NUL-delimited output and input for names). Grade equivalent alternatives without requiring both GNU find deletion idioms.

### F0290 — Apache IP reference prints count before address; the rubric disfavors fixing it

wrong_expected / medium. Tasks: `linux-potok`.

Source: `localbench/tasks/shell_linux.py:42`, `localbench/tasks/_grupy_ocena.py:187`.

The supplied first pipeline retains uniq -c output, whose first field is the count, rather than IP count. The alternative also lacks the top-five limit. The effective copied-phrase gate awards the complete reference but does not fully credit the required pipeline with a final AWK field swap.

Exact case labels and observed raw → effective credit:

- `linux-potok` / `correct-ip-first`: 0.75 → 0.75 (static).

Independent evidence keys: `bash-ip`.

Suggested correction: Exercise a trusted log fixture and compare exact ordering/shape after sorting; do not match explanatory prose from the reference.

### F0291 — Shell references reverse pipeline status precedence and descriptor duplication

wrong_expected / high. Tasks: `linux-edge-exit-code`, `linux-h-priorytet-przekierowan`.

Source: `localbench/tasks/shell_linux.py:161`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/etap28_12.py:66`, `localbench/static_eval.py:122`.

With pipefail the rightmost failing command determines the status. The gold says first, and also overgeneralizes errexit. The separate redirection gold reverses source and destination in its definition of 2>&1, even though its examples route the streams correctly. Bash witnesses distinguish both rules.[1]

Exact case labels and observed raw → effective credit:

- `linux-edge-exit-code` / `correct-rightmost`: 0.33 → 0 (static).

Independent evidence keys: `bash-status`, `bash-redirections`.

Suggested correction: Grade the rightmost nonzero status and the current target of descriptor 1 being copied to descriptor 2. Make an errexit discussion optional.

### F0292 — Permissions, signal roles and redirect symbols can be assigned the wrong behavior

false_positive / medium. Tasks: `linux-chmod`, `linux-procesy`, `linux-ps-stdout`.

Source: `localbench/tasks/shell_linux.py:33`, `localbench/tasks/_ext.py:104`, `localbench/tasks/shell_linux.py:61`, `localbench/tasks/shell_linux.py:96`.

Three independent text graders match fragments without binding them to the permission bits, signal, or redirection operator. The submitted answers are deliberately wrong in those task-specific relations; none is executed.

Exact case labels and observed raw → effective credit:

- `linux-chmod` / `constructed`: 1 → 1 (static).
- `linux-procesy` / `constructed`: 1 → 1 (static).
- `linux-ps-stdout` / `constructed`: 1 → 1 (static).

Suggested correction: Grade labeled role-to-operation associations and required numeric forms.

### F0293 — Static shell and unit checks ignore requested behavior despite familiar syntax

false_positive / medium. Tasks: `linux-grep-rygory`, `linux-grep-c`, `linux-awk-sum`, `linux-systemd`.

Source: `localbench/tasks/shell_linux.py:88`, `localbench/tasks/_ext.py:104`, `localbench/tasks/tools_os.py:144`, `localbench/tasks/shell_linux.py:48`, `localbench/tasks/shell_linux.py:52`, `localbench/tasks/shell_linux.py:80`.

The probes have only before-context and ignore case, count ERROR anywhere, sum the wrong field, or put incorrect values in recognized service directives. All differ from explicit prompt requirements.

Exact case labels and observed raw → effective credit:

- `linux-grep-rygory` / `constructed`: 1 → 1 (static).
- `linux-grep-c` / `constructed`: 1 → 1 (static).
- `linux-awk-sum` / `constructed`: 1 → 1 (static).
- `linux-systemd` / `constructed`: 1 → 1 (static).

Suggested correction: Validate the actual search flags, anchor/pattern, AWK formula and unit directive values, not isolated tokens.

### F0294 — Bash fixtures miss negative maxima, real renames and sorted output

test_gap / high. Tasks: `linux-bash-real-sum`, `linux-bash-real-rename`, `linux-bash-real-parse`.

Source: `localbench/tasks/shell_linux.py:115`, `localbench/tasks/_ext.py:316`, `localbench/tasks/shell_linux.py:123`, `localbench/tasks/shell_linux.py:130`.

The sum gold starts with an unset maximum, so even an all-negative input never establishes an ID. The rename fixture checks destination existence but not contents or disappearance of originals; a copy is not a rename. The parsing fixture checks substring presence but not descending order. Separately recorded Windows interpreter controls distinguish a fixture bug from an infrastructure failure.

Exact case labels and observed raw → effective credit:

- `linux-bash-real-rename` / `copies-instead-of-moving`: 1 → 1 (resolved-bash).
- `linux-bash-real-parse` / `ascending-count`: 1 → 1 (resolved-bash).

Independent evidence keys: `bash-negative-max`, `bash-resolution`.

Suggested correction: Test negative and zero amounts, require exact stdout and validate original/destination file state including bytes.

### F0295 — A Windows Bash launch failure can be attributed to correct model answers

environment_misclassification / high. Tasks: `linux-bash-real-sum`, `linux-bash-real-rename`, `linux-bash-real-parse`, `linux-awk-suma`, `linux-sed-zamiana`, `linux-sort-top3`.

Source: `localbench/tasks/shell_linux.py:115`, `localbench/tasks/_ext.py:316`, `localbench/tasks/shell_linux.py:123`, `localbench/tasks/shell_linux.py:130`, `localbench/tasks/tools_os.py:152`, `localbench/tasks/shells.py:56`, `localbench/tasks/tools_os.py:159`, `localbench/tasks/tools_os.py:168`.

With this checkout and Windows environment, all six references earned zero counted credit on the default path and showed Bash/COM+ diagnostic output instead of the harness result. Explicit interpreter resolution restores full credit to five. The sixth then exposes a separate CRLF issue. The control only changes the outer executable name, so it is not an unmodified run or Linux parity test. The diagnosis is bounded to the observed host.

Independent evidence keys: `bash-resolution`.

Suggested correction: Resolve and health-check the configured executable before execution; route missing/broken toolchains to an infrastructure disposition rather than model credit.

### F0296 — Windows fixture line endings break the reference even after resolving Bash

environment_misclassification / medium. Tasks: `linux-sort-top3`.

Source: `localbench/tasks/tools_os.py:168`, `localbench/tasks/shells.py:56`.

The reference uses tr to collapse LF into spaces; Windows text-mode fixture writes use CRLF, leaving carriage returns inside what should be one line. The explicit Bash grader credited only successful exit. The same reference independently produces the right bytes on the corresponding LF fixture.

Independent evidence keys: `bash-sort-crlf`, `bash-resolution`.

Suggested correction: Specify and write deterministic fixture bytes (e.g. LF); separately decide whether CRLF should be part of the task and test it intentionally.

### F0297 — JavaScript text gates require reference phrasing or an unrequested example

false_negative / medium. Tasks: `js-closure`, `js-async-await`, `js-nullish`, `js-json-clone`.

Source: `localbench/tasks/js_tasks.py:18`, `localbench/tasks/js_tasks.py:22`, `localbench/tasks/js_tasks.py:43`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/js_tasks.py:51`, `localbench/tasks/_ext.py:104`, `localbench/tasks/js_tasks.py:60`.

The closure solution supplies the correct output, shared binding and executable let correction. The event-loop answer gives the right order and relation without copied prose. The nullish task allows any differing value, not necessarily zero. The clone task allows any three valid losses, not mandatory cycles and extra reference terminology.

Exact case labels and observed raw → effective credit:

- `js-closure` / `constructed`: 0.666667 → 0.666667 (static).
- `js-async-await` / `constructed`: 0 → 0 (static).
- `js-nullish` / `constructed`: 0.5 → 0 (static).
- `js-json-clone` / `constructed`: 0 → 0 (static).

Independent evidence keys: `js-order`, `js-clone`.

Suggested correction: Grade sequence and causal relations; accept any valid value and any three distinct serialization losses.

### F0298 — The nullish fallback is 10 in the reference although the prompt requires 0

wrong_expected / high. Tasks: `edge-falsy-zero`.

Source: `localbench/tasks/edge_cases.py:135`, `localbench/tasks/_ext.py:104`.

For an absent count, the reference returns 10 and the prompt requires 0. The evaluator accepts the contradictory gold.

Exact case labels and observed raw → effective credit:

- `edge-falsy-zero` / `correct-zero-fallback`: 1 → 1 (static).

Independent evidence keys: `js-nullish`.

Suggested correction: Set the reference to fallback 0 and check both absent and zero cases.

### F0299 — Group-by tests validate bucket size but not members, dynamic key or module export

test_gap / high. Tasks: `js-array-metody`.

Source: `localbench/tasks/js_tasks.py:32`, `localbench/tasks/_ext.py:148`.

The actual fixture only inspects two group lengths for one property. A function that uses a fixed property and discards the objects passes. The reference also throws for an ordinary inherited object property name used as a grouping value, established separately with a bounded Node witness.

Exact case labels and observed raw → effective credit:

- `js-array-metody` / `wrong-key-and-members`: 1 → 1 (default-executable).

Independent evidence keys: `js-groupby`.

Suggested correction: Assert object members and ordering under different keys, import the candidate as a module, and test keys that coincide with inherited names.

### F0300 — Finite depth two and spacing after the last call are not exercised

test_gap / high. Tasks: `js-flatten`, `js-debounce`.

Source: `localbench/tasks/js_tasks.py:81`, `localbench/tasks/_ext.py:148`, `localbench/tasks/js_tasks.py:125`.

The flatten fixture has default/one/infinite depth only. The debounce fixture calls all three invocations in the same turn, so an implementation that ignores subsequent calls while a timer is pending appears to debounce. Deterministic separate witnesses avoid scheduler jitter for the debounce counterexample.

Exact case labels and observed raw → effective credit:

- `js-flatten` / `depth-two-is-capped`: 1 → 1 (default-executable).
- `js-debounce` / `first-call-throttle`: 1 → 1 (default-executable).

Independent evidence keys: `js-flatten`, `js-debounce`.

Suggested correction: Test more finite depths; use a virtual clock to assert reset timing and delivery of latest arguments.

### F0301 — JavaScript references overstate decimal radix and loose equality coercion

wrong_expected / medium. Tasks: `js-pulapka-parseint`, `js-v-null-a-undefined`.

Source: `localbench/tasks/js_tasks.py:114`, `localbench/tasks/_ext.py:104`, `localbench/tasks/etap35_v.py:322`, `localbench/static_eval.py:122`.

parseInt("08") is 8, but omitted radix does not universally enforce decimal (0x prefix still selects hexadecimal). Outside the nullish comparison, == does not generally convert both sides to numbers; even two strings compare as strings. These are defects in the stated rules, not in the example outputs. The radix grading probe also receives credit for an incorrect legacy-octal result in a modern context.[4]

Exact case labels and observed raw → effective credit:

- `js-pulapka-parseint` / `constructed`: 1 → 1 (static).

Independent evidence keys: `js-coercion`.

Suggested correction: Distinguish implicit-prefix rules and describe the operands and conversions that actually occur in each case.

### F0302 — Recognized .NET task syntax passes without the requested target, wiring or configuration

false_positive / medium. Tasks: `msbuild-dotnet-cli`, `msbuild-target`.

Source: `localbench/tasks/msbuild_tasks.py:42`, `localbench/tasks/_ext.py:104`, `localbench/tasks/msbuild_tasks.py:34`.

The CLI gold creates app in a child directory then does not select it for the remaining commands. From an otherwise empty parent, add and build look in the wrong directory. The rubric also gives full credit to wrong configuration/version. The XML grader credits an incorrectly named, pre-build low-importance target.[6][5]

Exact case labels and observed raw → effective credit:

- `msbuild-dotnet-cli` / `wrong-package-project-and-config`: 1 → 1 (static).
- `msbuild-dotnet-cli` / `explicit-project`: 1 → 1 (static).
- `msbuild-target` / `constructed`: 1 → 1 (static).

Suggested correction: Require a project argument (or an explicit working-directory change compatible with the four-line contract) and check XML target name, hook, message and importance.

### F0303 — Equivalent configuration XML loses all credit when properties are reordered

false_negative / medium. Tasks: `msbuild-config`.

Source: `localbench/tasks/msbuild_tasks.py:23`, `localbench/tasks/_grupy_ocena.py:187`.

Independent XML parsing shows equivalent required properties after reordering. The effective rubric looks for long reference substrings, even though the prompt does not impose the textual layout or an ordering of independent elements.

Exact case labels and observed raw → effective credit:

- `msbuild-config` / `reordered-properties`: 0 → 0 (static).

Independent evidence keys: `msbuild-xml`.

Suggested correction: Parse XML, evaluate configuration predicates and compare required property semantics.

### F0304 — MSBuild references overlook nearest props, per-item timestamps and single-file implementation

wrong_expected / high. Tasks: `msbuild-directory-build`, `msbuild-v-przyrostowosc-budowania`, `msbuild-h-copy-to-output`.

Source: `localbench/tasks/msbuild_tasks.py:77`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/etap28_23.py:150`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_h.py:305`.

Folder defaults stop at the first Directory.Build.props unless it imports the outer file. Incremental output mapping can be one-to-one and permits equal timestamps, so it is not always strictly newer than every input. Modern .NET single-file deployment does not extract everything by default and AppContext.BaseDirectory refers to the host directory, not the extraction directory.[8][9][7]

Exact case labels and observed raw → effective credit:

- `msbuild-h-copy-to-output` / `modern-publish`: 0.5 → 0 (static).

Suggested correction: Scope the folder default to absence of a closer file, distinguish input/output mapping modes, and separate modern defaults from an opt-in extraction compatibility mode.

### F0305 — NuGet direct dependency does not lose to a universal highest-version rule

wrong_expected / high. Tasks: `nuget-h-transitive-a-pin`, `nuget-h-konflikt-wersji`, `nuget-v-central-package`.

Source: `localbench/tasks/etap35_h.py:582`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_24.py:38`, `localbench/tasks/etap35_v.py:702`.

PackageReference uses direct-dependency-wins for the target conflict and may emit NU1605 (possibly failing restore). Unrelated branches use the applicable cousin rule rather than a universal highest-version rule. Central Package Management centralizes declaration but does not eliminate dependency conflicts. The rubric can penalize answers precisely for rejecting the erroneous highest-version conclusion.[10][11]

Exact case labels and observed raw → effective credit:

- `nuget-h-transitive-a-pin` / `correct-direct-wins`: 0.5 → 0 (static).
- `nuget-v-central-package` / `correct-without-highest-version-story`: 0.75 → 0.75 (static).

Suggested correction: Specify PackageReference and exact dependency bounds, and require direct-dependency-wins plus downgrade diagnostics; distinguish central version declaration from graph resolution.

### F0306 — AWS CLI gold omits the actual cutoff or retrieval of query results

wrong_expected / high. Tasks: `aws-cli-s3`, `aws-cli-cloudwatch`.

Source: `localbench/tasks/cloud_aws.py:89`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/cloud_aws.py:100`, `localbench/tasks/cloud_aws.py:109`.

The S3 gold has a date placeholder and double-quoted Bash backticks: Bash attempts command substitution rather than passing a literal JMESPath expression. The CloudWatch gold contains timestamp placeholders and stops at StartQuery; it cannot return aggregate rows. Only a local lexical stand-in is executed, never an AWS command.[13][14]

Exact case labels and observed raw → effective credit:

- `aws-cli-s3` / `wrong-prefix-no-cutoff-or-text`: 1 → 1 (static).
- `aws-cli-cloudwatch` / `wrong-range-id-only`: 1 → 1 (static).

Independent evidence keys: `bash-cli-quoting`.

Suggested correction: Provide a real cutoff expressed safely for the stated shell; allow a start-and-poll workflow with explicit completion, or ask only for the query ID.

### F0307 — AWS references skip explicit alternatives/objectives or assume an unstated scenario

instruction_mismatch / medium. Tasks: `aws-lambda-limit`, `aws-u-odpornosc-na-awarie`, `aws-v-sqs-widocznosc`.

Source: `localbench/tasks/cloud_aws.py:124`, `localbench/tasks/__init__.py:204`, `localbench/tasks/etap28_6.py:188`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_v.py:195`.

The Lambda gold offers one asynchronous solution and no architecture fulfilling the synchronous constraint. The disaster-recovery gold describes RTO and RPO but gives no concrete objectives or testable design against them. In SQS the prompt assigns both ten and thirty seconds to processing/task duration without specifying visibility timeout; the explanation relies on an earlier timeout that could be stated explicitly.[16]

Exact case labels and observed raw → effective credit:

- `aws-lambda-limit` / `only-async`: 1 → 1 (static).

Suggested correction: Require two architectures and explain which synchronously meets latency; require measurable example RTO/RPO and assumptions; state an actual SQS visibility timeout and processing duration.

### F0308 — AWS reference answers confuse authorization with empty listing and SNS with direct email

wrong_expected / high. Tasks: `aws-v-s3-spójność`, `aws-h-budzet-vs-blokada`.

Source: `localbench/tasks/etap28_2.py:45`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_6.py:21`.

ListObjectsV2 requires s3:ListBucket for the ordinary bucket in the question; an unauthorized request is not a successful empty list. The budget reference makes SNS subscription necessary for email, but documented AWS Budgets supports direct email recipients. S3 grading additionally expects more mechanisms than the two requested in part b.[12][15]

Exact case labels and observed raw → effective credit:

- `aws-v-s3-spójność` / `two-causes-and-head`: 0.8 → 0.8 (static).

Suggested correction: Distinguish empty results from authorization failures and describe direct email and SNS as separate notification options.

### F0309 — NHibernate gold misnames the initializer and conflates mapping and transaction behavior

wrong_expected / high. Tasks: `nhibernate-h-sesja-a-lazy`, `nh-v-mapowanie-dziedziczenia`, `nh-u-bufor-i-transakcje`.

Source: `localbench/tasks/etap35_h.py:954`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_23.py:527`, `localbench/tasks/etap28_23.py:558`.

The .NET API is NHibernateUtil.Initialize (not Hibernate.Initialize). Table-per-concrete-class uses unions for a polymorphic result in union-subclass mapping, unlike joined-subclass; table-per-hierarchy nullability does not rule out a discriminator-based SQL check. In a real encompassing transaction, Flush sends SQL but cannot by itself make those changes survive transaction rollback; committing each batch weakens the requested atomicity.[17][18][19]

Additional primary support for the distinctions above.[20]

Exact case labels and observed raw → effective credit:

- `nhibernate-h-sesja-a-lazy` / `correct-nhibernate-api`: 0.5 → 0 (static).

Independent evidence keys: `transaction-rollback`.

Suggested correction: Use the documented .NET symbol and separate the three strategies. Keep one transaction for all-or-nothing; flush and clear in batches within it and rollback on failure.

### F0310 — Probability graders misbind masses and require incorrect variance claims

wrong_expected / high. Tasks: `prob-u-oczekiwanie-warunkowe`, `prob-v-korelacja-trzech-zmiennych`, `prob-v-wariancja-iloczynu`.

Source: `localbench/tasks/etap29_1.py:314`, `localbench/static_eval.py:122`, `localbench/tasks/etap34_v.py:699`, `localbench/tasks/etap35_v.py:954`.

The conditional expectation task accepts the two probabilities attached to the wrong outcomes. In the three-variable task the minimum is 0, maximum 36 and 14 requires the sum of covariances to vanish, not each covariance. For a product of independent variables, 36 is possible at zero means and not determined in general; the example value 61 depends on means not supplied by the prompt.

Exact case labels and observed raw → effective credit:

- `prob-u-oczekiwanie-warunkowe` / `swapped-masses`: 1 → 1 (static).
- `prob-v-korelacja-trzech-zmiennych` / `attained-extrema`: 0.6 → 0 (static).
- `prob-v-wariancja-iloczynu` / `answer-actually-asked`: 0.5 → 0 (static).

Independent evidence keys: `prob-conditional`, `prob-three`, `prob-product`.

Suggested correction: Bind numbers to outcomes, verify attained extrema and the necessary-and-sufficient covariance criterion; accept the product formula without an invented numeric case.

### F0311 — The conditional Monty Hall answer depends on which goat door the host chooses

ambiguity / high. Tasks: `u-top-monty-hall`.

Source: `localbench/tasks/hard_top.py:369`, `localbench/tasks/__init__.py:355`.

With a uniform prize and a host who always opens a legal goat door and offers the switch, the conditional switching chance given door 3 opened is 1/(1+q), with q the probability the host opens door 3 when the prize is behind door 1. Fair tie-breaking gives 2/3; always choosing the lower-numbered legal door gives 1; always choosing the higher gives 1/2. The familiar unconditional 2/3 across opening choices does not resolve the conditional question as phrased. This is distinct from legacy F0017 (numeric grading).

Exact case labels and observed raw → effective credit:

- `u-top-monty-hall` / `valid-lower-door-host-policy`: 0 → 0 (static).
- `u-top-monty-hall` / `valid-higher-door-host-policy`: 0 → 0 (static).

Independent evidence keys: `prob-monty`.

Suggested correction: Specify fair tie-breaking and an always-offered switch, or ask for the probability before observing which goat door is opened.

### F0312 — Probability reference explanations misstate statistical evidence or finite-sample implications

wrong_expected / high. Tasks: `prob-h-paradoks-symulacji`, `prob-h-oczekiwana-liczba-prob`, `prob-u-oczekiwana-a-mediana-skosny`.

Source: `localbench/tasks/etap29_2.py:153`, `localbench/static_eval.py:122`, `localbench/tasks/etap34_h.py:850`, `localbench/tasks/etap33_u.py:764`.

The dice frequency is over nine standard errors below 1/6 and has a binomial lower tail below 10^-20 under the stated IID model. Not impossible, but not a routine fluctuation; check simulation implementation/assumptions. A geometric median of 4 is one third shorter than a mean of 6, not one half. Explicitly 90% (not half) win 1 in the skew payout task, and no finite guaranteed equality or unique closeness horizon follows without tolerance, confidence and independence assumptions; break-even also needs a price.

Exact case labels and observed raw → effective credit:

- `prob-h-paradoks-symulacji` / `diagnose-model`: 0.5 → 0 (static).

Independent evidence keys: `prob-dice-tail`, `prob-median-and-payout`.

Suggested correction: Give the exact model and tail diagnostic, correct the median comparison, and ask for an error tolerance/confidence or explain why no unique count exists.

### F0313 — Card and envelope references overstate what conditioning implies

wrong_expected / medium. Tasks: `prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo`, `prob-h-paradoks-dwoch-kopert`.

Source: `localbench/tasks/etap30_1.py:472`, `localbench/static_eval.py:122`, `localbench/tasks/etap33_h.py:821`.

Without replacement a single 52-card deck cannot serve 100 draws. The asked eleventh draw is still 1/42 under the stated ten observed non-aces; if the tenth remains unknown after nine known non-aces, exchangeability gives 1/43, not a reset to 1/52. For envelopes, 50 and 200 are not necessarily unequal in posterior probability: a proper two-point prior and a random envelope give exactly half-half conditional on 100. The error is assuming the prior, not that equal posteriors are impossible.

Exact case labels and observed raw → effective credit:

- `prob-h-paradoks-dwoch-kopert` / `proper-equal-posterior`: 0.8 → 0.8 (static).

Independent evidence keys: `prob-cards-envelopes`.

Suggested correction: Use a feasible number of draws, specify what was observed and distinguish missing prior from impossibility.

### F0314 — Sum is not a logical union, and walk recurrence needs a step law

wrong_expected / medium. Tasks: `prob-u-rozklad-sumy`, `probabilistyka-h-powrot-do-poczatku`.

Source: `localbench/tasks/etap35_u.py:967`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_h.py:798`.

The arithmetic event X+Y≤t is not an OR of component events; independent uniform examples give three different probabilities for sum threshold, intersection and union. A simple symmetric nearest-neighbor walk is recurrent with infinite mean and median first return at step 2, not a median that grows with the step count. The prompt does not specify the increment law, and a biased nearest-neighbor walk need not return.

Exact case labels and observed raw → effective credit:

- `prob-u-rozklad-sumy` / `correct-convolution`: 0.75 → 0.75 (static).
- `probabilistyka-h-powrot-do-poczatku` / `model-qualified`: 0.5 → 0 (static).

Independent evidence keys: `prob-sum-and-walk`.

Suggested correction: Describe convolution as summing/integrating over combinations with the required total; specify IID uniform supports for the simple CLT illustration and state the random-walk model before grading.

### F0315 — OLAP references confuse grouping sets with rows and logical semantics with storage or execution

wrong_expected / high. Tasks: `olap-h-rollup-vs-cube`, `olap-v-filtr-przed-agregacja`, `olap-h-drill-through`.

Source: `localbench/tasks/etap28_5.py:487`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_1.py:256`, `localbench/tasks/etap28_5.py:509`.

There are 3 ROLLUP sets and 4 CUBE sets; base detail is already the (a,b) set, not a fifth set. WHERE/GROUP BY/HAVING is a logical order, not necessarily a physical plan; PostgreSQL can push a suitable HAVING key predicate down to an indexed scan. SSAS can retrieve drillthrough rows from MOLAP storage without querying the original relational fact table.[21][22][23]

Exact case labels and observed raw → effective credit:

- `olap-h-rollup-vs-cube` / `constructed`: 1 → 1 (static).
- `olap-h-drill-through` / `molap-alternative`: 0.2 → 0 (static).

Independent evidence keys: `sql-grouping`, `sql-having`.

Suggested correction: Check sets separately from output row counts, distinguish logical evaluation from optimizer plan, and qualify drillthrough by storage mode.

### F0316 — OLAP references mix distinct time grains, filter scopes and historical join keys

wrong_expected / high. Tasks: `olap-u-semi-additive`, `olap-v-grupowanie-po-null`, `olap-u-współczynnik-u-dynamiczny`, `olap-h-wymiar-powolnie-zmienny`.

Source: `localbench/tasks/etap28_1.py:285`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_5.py:575`, `localbench/tasks/etap28_5.py:672`, `localbench/tasks/etap35_h.py:546`.

A quarter average of daily balances need not equal the average of monthly closing balances; the prompt does not resolve the weighting while the gold picks the latter. Grouping NULL dimension keys does not discard numeric measure values, so a SUM discrepancy needs another cause; COUNT(dim) is a different statistic. An unrestricted window applied after a WHERE region filter cannot restore filtered-out rows. For SCD2, validity ranges can be used during lookup, but a fact already storing the correct surrogate key needs just that key to find the historic version.[24]

Exact case labels and observed raw → effective credit:

- `olap-u-współczynnik-u-dynamiczny` / `valid-sql-not-dax`: 0.83 → 0.83 (static).
- `olap-h-wymiar-powolnie-zmienny` / `surrogate-join-only`: 1 → 1 (static).

Independent evidence keys: `sql-nulls-and-denominator`, `sql-scd-and-balances`.

Suggested correction: Define temporal weighting, separate null dimensions from null measures, compute the denominator in the unfiltered scope, and distinguish SCD2 load-time lookup from report-time join.

## Closed checks not counted again

- `msbuild-csproj`: Reordered independent properties still score 1.0. Do not generalize the configuration XML rejection to this sibling.
- `linux-df-du`: Legacy F0009 covers the same literal-fragment failure; not counted twice.

## Task coverage

| Task key | Disposition | Finding IDs | Note |
|---|---|---|---|
| `linux-find` | no_specific_issue_found |  | Safe termination for empty matches is supported by -delete; coarse -mtime uses GNU find's rounded 24-hour buckets, an idiom rather than exact-second age. No deletion was executed. |
| `linux-xargs` | finding | F0289 | A newline-bearing name is one item but two lines; the single-command -exec alternative does not need -print0. See byte-level witness and exact score. |
| `linux-chmod` | finding | F0292 | Check 6/4/0 against 110/100/000; allowed 'rwx' alternative grants execution incorrectly in the observed case. |
| `linux-potok` | finding | F0290 | Required IP-before-count association is reversed in the stored pipeline; the repaired pipeline falls short of full credit. |
| `linux-awk-sum` | finding | F0293 | Delimiter, addition and formatting gates do not check whether field 3 is summed. Header assumption is not stated explicitly. |
| `linux-sed` | no_specific_issue_found |  | GNU sed -i.bak plus a global substitution meets the prompt; the bench text gate is not a run, and backup creation was not tested. |
| `linux-procesy` | finding | F0292 | SIGTERM may permit cleanup and SIGKILL cannot be caught; the grader passes the reversed assignment. |
| `linux-dysk` | no_specific_issue_found |  | Open deleted files, mounts and inode usage are coherent diagnostic branches. Checked the three-line request against the reference; no host diagnosis executed. |
| `linux-systemd` | finding | F0293 | Expected ExecStart, user, Restart and memory value are explicit; grader gives full credit for recognizable keys with wrong values. |
| `linux-grep-rygory` | finding | F0293 | GNU -C 2 supplies both directions. -B alone and insensitive/numbered output violate the specification yet score fully. |
| `linux-ps-stdout` | finding | F0292 | Descriptor duplication takes stdout's current target; labels can be reversed or made incorrect without losing any of the vocabulary hits. |
| `linux-tar` | no_specific_issue_found |  | Creation/listing/extraction flags are appropriate when out already exists; the question does not say whether out exists. No separate missing-directory finding retained. |
| `linux-bash-real-sum` | finding | F0294, F0295 | Header and normal sample are covered; independently executed all-negative counterexample has sum but no ID. Windows launch classified separately. |
| `linux-bash-real-rename` | finding | F0294, F0295 | Fixture checks two destinations and untouched name existence, not disappearance of sources; copy-only probe passes once Bash is resolved. |
| `linux-bash-real-parse` | finding | F0294, F0295 | Fixture contains three expected fragments, but the ascending-count implementation passes after Bash resolution. |
| `linux-edge-pusty-glob` | no_specific_issue_found |  | Without nullglob a nonmatching glob remains literal; nullglob and a guarded loop match the requested remedies. Dangling symlinks are not scoped in the prompt. |
| `linux-edge-quoting` | finding | F0289 | An array only preserves names if populated with safe records; newline-delimited mapfile fails the witness, the NUL alternative survives. |
| `linux-edge-exit-code` | finding | F0291 | Default last versus rightmost nonzero with pipefail is independently observed; copied-fragment rubric rewards the wrong precedence. |
| `basic-ls-find` | no_specific_issue_found |  | ls -l includes sizes, cd .. changes working directory, cat shows the entire file. Greater detail (hidden files or units) is not requested. |
| `linux-ps-zabij` | no_specific_issue_found |  | pgrep -af shows matching command lines and SIGTERM is the graceful request. Placeholder PID is an instruction, not a command executed against a real process. |
| `linux-df-du` | finding | F0009 | Legacy F0009 already covers rejection of correct paraphrases. df describes the filesystem; du estimates space represented by listed paths. |
| `linux-chmod-750` | no_specific_issue_found |  | Checked bit-to-character mapping 7→rwx, 5→r-x, 0→--- and the expressly stated prefix. |
| `linux-grep-c` | finding | F0293 | Anchoring matters: the evaluator accepts a substring match even when the commentary explicitly notes that no anchor is used. |
| `linux-awk-suma` | finding | F0295 | Reference sums the second column on the numeric fixture; full credit with resolved Bash, zero counted credit on unchanged Windows launch. |
| `linux-sed-zamiana` | finding | F0295 | The test verifies file fragments after in-place change; resolved Bash scores the reference, unchanged Windows launch does not. |
| `linux-sort-top3` | finding | F0295, F0296 | Native text fixture line endings preserve CR bytes after tr; LF-versus-CRLF and Bash launch are separate witnesses. |
| `linux-glob-ryzyko` | no_specific_issue_found |  | Empty DIR in $DIR/*.log can produce a root-level glob; quoting alone does not enforce an intended nonempty directory. Keep containment/source changes out of this audit. |
| `linux-cron` | no_specific_issue_found |  | */5 in the minute field is coherent for the standard user crontab; no installation or scheduler execution. |
| `linux-stderr` | no_specific_issue_found |  | In the specified order fd 1 points to the file before duplication to fd 2; separate shell fixture verifies direction. |
| `linux-suid` | no_specific_issue_found |  | Reviewed conceptually as effective owner identity on applicable binaries. No permission-changing command or attack scenario executed. |
| `linux-h-null-separator` | no_specific_issue_found |  | Distinguished newline records from token splitting and checked NUL as an unambiguous filename record separator; Bash input witness covers separator behavior. |
| `linux-h-rozwiniecie-cudzyslow` | no_specific_issue_found |  | Quoting inhibits pathname expansion and word splitting; unquoted expansion depends on shell glob options. No dynamic evaluation or injection probe performed. |
| `linux-h-priorytet-przekierowan` | finding | F0291 | Stored definition reverses source/destination, although examples describe correct routing under a terminal stdout assumption. |
| `linux-v-systemd-zaleznosci` | no_specific_issue_found |  | After is ordering, dependencies pull jobs in, and readiness needs an appropriate Type/explicit check. No systemd service mutation or runtime test. |
| `linux-v-inode-wyczerpanie` | no_specific_issue_found |  | Inodes, quotas and reservations are distinct; the reference's explanation is a list of diagnostic possibilities, not a demonstrated cause for a specific filesystem. Generic cgroup storage wording not independently established. |
| `linux-u-ulimit-proces` | no_specific_issue_found |  | Soft/hard and inheritance are distinct. Restart is common after launcher changes; a live change can be possible, but no mutation of process limits was performed. |
| `linux-u-przestrzen-nazw` | no_specific_issue_found |  | Mount namespace, alternate roots and relative/symlink paths can produce distinct views. No namespace or access probing performed. |
| `linux-u-ogon-potoku` | no_specific_issue_found |  | Downstream close can cause SIGPIPE and surface through pipefail. Buffering can change timing; a blanket signal-ignore recommendation would also need handling of failed writes. No candidate process manipulation. |
| `linux-v-ograniczenia-cgroup` | no_specific_issue_found |  | Group memory enforcement differs from per-process address-space limits. Broad prose that calls ulimit useless is not a universal claim endorsed here; scoped runtime enforcement not tested. |
| `linux-v-liczba-otwartych-plikow` | no_specific_issue_found |  | Mount mismatch and unlinked files explain namespace visibility; page writeback concerns durability rather than name lookup. No filesystem correlation asserted for the underspecified symptom. |
| `linux-u-jadro-pamiec-swap` | no_specific_issue_found |  | Thrashing, reclaim, zones and THP are possible contributors; symptoms do not establish which one. No kernel tuning or performance measurement done. |
| `linux-v-uprawnienia-suid` | no_specific_issue_found |  | Linux ignores set-ID bits on interpreted script files in standard execution; a binary or an external privilege mechanism is a separate case. Scope-limited defensive read; no privilege tests or exploit details. |
| `linux-u-swap-a-oom` | no_specific_issue_found |  | A cgroup limit can constrain a workload independently of host totals; reference counters are appropriate leads, not evidence the given host actually had a cgroup OOM. |
| `js-closure` | finding | F0297 | Shared var binding and per-iteration let are semantically correct; the accurate explanation and correction receive only threshold-level partial credit. |
| `js-this` | no_specific_issue_found |  | Bare function calls lose the implicit receiver in this scenario; bind and a wrapper preserving obj work. Arrow functions do not bind a receiver on their own. |
| `js-array-metody` | finding | F0299 | Lengths are checked but members, requested key and export are not; Node counterexamples reproduce both fixture and reference coverage gaps. |
| `js-async-await` | finding | F0297 | Node order A,B,C,D obtained; exact normalized phrases penalize an independent correct summary. |
| `js-nullish` | finding | F0297 | false as a specified example differs without involving 0; correct alternative receives below-threshold credit. |
| `js-json-clone` | finding | F0297 | Date, Map and BigInt independently witnessed; cycle explanation is not necessary to meet any-three requirement. |
| `js-promise-all` | no_specific_issue_found |  | Distinguished early aggregate rejection from cancellation of underlying work; allSettled keeps settlement statuses. Reference 'results lost' is scoped to the aggregate value. |
| `js-flatten` | finding | F0300 | Depth two is a valid input and not covered; independent fixture and actual Node grader distinguish behavior. |
| `js-protypy` | no_specific_issue_found |  | Enumerable added property is visible to for-in, and names can collide even if non-enumerable. No runtime modification of application prototypes performed. |
| `js-moduly` | no_specific_issue_found |  | Compared default/named syntax, and arbitrary aliases; package specifier style in example is not a requirement for this conceptual task. |
| `js-pulapka-parseint` | finding | F0301 | Numeric comparator and implicit/explicit radix distinguished; Node qualifies the universal radix claim and refutes the scored octal answer. |
| `js-debounce` | finding | F0300 | One turn of requests does not exercise resetting the quiet window; a virtual clock and a late argument expose the difference. |
| `edge-falsy-zero` | finding | F0298 | Prompt requires missing fallback 0; reference supplies 10. Both versions are credited; literal Node return values prove contradiction. |
| `basic-js-typy` | no_specific_issue_found |  | Reviewed ordered typeof map including null as object. No separate output-merging allegation was reproduced. |
| `js-h-petla-zamkniecie` | no_specific_issue_found |  | Independent bindings (let) and value captured by a factory/IIFE are distinct valid solutions to the shared var binding. |
| `js-h-operator-plus` | no_specific_issue_found |  | Form value strings cause concatenation; handle empty separately before conversion. Checked distinction between Number and integer-prefix parsing. |
| `js-h-klucze-obiektu` | no_specific_issue_found |  | Ordinary objects enumerate array-index keys first, then strings and symbols within their respective insertion orders; Map preserves insertion order of distinct keys. |
| `js-v-blad-w-obietnicy` | no_specific_issue_found |  | Rejected chains, exceptions in then and floating promises should be distinguished; default unhandled behavior varies by host/version. |
| `js-v-rownolegle-limity` | no_specific_issue_found |  | Starting promises before aggregating does not cap work. Bounded worker/queue answers the concurrency request; concurrency isn't the same as rate under varying latency. |
| `js-v-pamiec-timery` | no_specific_issue_found |  | Persistent timers and listeners can retain reachable closures. Scope retention explanation is conceptual; no heap or GC operation measured. |
| `js-v-wspoldzielony-stan-serwera` | no_specific_issue_found |  | A global can mix async requests; per-process session state can go missing behind a load balancer. Losing a session is not by itself proof of disclosure; root cause not inferred from the scenario. |
| `js-u-petla-zdarzen` | no_specific_issue_found |  | CPU work on the main thread blocks rendering despite async I/O; yield with a task boundary or move computation off main, not merely await a resolved promise. |
| `js-u-wersje-modulow` | no_specific_issue_found |  | Separate loaded copies have separate constructor identity; one compatible resolution or appropriate peer dependency can address it. Exact bundle size isn't inferred from duplication. |
| `js-u-bezpieczenstwo-przegladarki` | no_specific_issue_found |  | Defensive review only: context-appropriate encoding/sanitization, CSP and session protections are separate controls. No execution, bypass, or attack sample attempted. |
| `js-u-dziedziczenie-skryptu` | no_specific_issue_found |  | Defensive review only: distinguish code integrity from isolation and least privilege. An ordinary same-origin Worker is not a general security boundary. No bypass or attack test attempted. |
| `js-v-null-a-undefined` | finding | F0301 | The stated broad rule for non-nullish loose equality is false; Node confirms same-type strings are not converted to numbers. |
| `js-u-microtask-a-makrotask` | no_specific_issue_found |  | Compared same-turn promise reaction/timer path and recursive microtask starvation reasoning. No universal scheduling promise beyond the stated scenario. |
| `javascript-h-trojka-i-falsy` | no_specific_issue_found |  | Normal language truthiness, empty arrays, zero acceptance and explicit checks agree. Legacy browser document.all is an out-of-scope host-exotic caveat, not counted as a task defect. |
| `msbuild-csproj` | no_specific_issue_found |  | Minimal library project properties reviewed; control replay of reordered independent properties passed, so no XML-order penalty inferred for this task. |
| `msbuild-config` | finding | F0303 | Equivalent conditional groups and properties parsed independently; exact reference fragments fail the reversed-order control. |
| `msbuild-target` | finding | F0302 | A wrong before-target, name and importance receive the same score as the intended post-build target. |
| `msbuild-dotnet-cli` | finding | F0302 | New output directory differs from command working directory. CLI docs support explicit project path; incorrect Debug/version gets full static credit. |
| `msbuild-output` | no_specific_issue_found |  | OutputPath and PublishDir refer to different stages, and the stated RuntimeIdentifier/SelfContained address the asked case. Build/publish not run. |
| `msbuild-pulapka-copy` | no_specific_issue_found |  | External copy and embedded resource (with changed read mechanism) are distinct remedies. A working-directory explanation is plausible rather than guaranteed by IDE. |
| `msbuild-directory-build` | finding | F0304 | Root props works absent a closer file, but the nearest-file rule prevents the reference's unconditional inheritance claim. |
| `msbuild-h-kolejnosc-eval` | no_specific_issue_found |  | Imports appear in evaluation order, and property override tracing is a reasonable diagnosis; global/command-line properties are an exception to broad overwrite wording. |
| `msbuild-h-target-nie-uruchamia-sie` | no_specific_issue_found |  | Checked hook/dependency, condition and up-to-date skipping as distinct mechanisms; no build graph executed. |
| `msbuild-h-konfiguracja-warunkowa` | no_specific_issue_found |  | Debug/Release variants can leave a derived path unset/default. Single definition plus diagnostic logging is a coherent answer, not a specific runtime diagnosis. |
| `msbuild-v-import-warunkowy` | no_specific_issue_found |  | Optional imported files can use Exists; required imports should fail visibly if missing. Repo-relative paths/clean CI address portability. |
| `msbuild-v-rownolegle-budowanie` | no_specific_issue_found |  | Missing dependency and shared output are independent race sources. Project reference plus target ordering is useful when generated output is actually declared. |
| `msbuild-v-przyrostowosc-budowania` | finding | F0304 | Timestamp equality and one-to-one mappings refute the stated all-input/strictly-newer rule; documentation captured. |
| `msbuild-u-struktura-rozwiazania` | no_specific_issue_found |  | Central defaults, documented overrides and central package management serve different parts of the problem. Shared intermediate paths must not collide. |
| `msbuild-v-cel-nakladany` | no_specific_issue_found |  | Same-name target replacement and unique hooks are coherent; no claim that all MSBuild versions expose a dedicated overwrite-warning switch. |
| `msbuild-u-wersje-narzedzi` | no_specific_issue_found |  | Version pinning and controlled environment address variability; locks concern dependency graph, not every cause of nondeterministic outputs. |
| `msbuild-u-analiza-czasu-budowania` | no_specific_issue_found |  | Full versus incremental timing, task/target logs and identifying critical dependency graph help prioritize; no performance outcome claimed. |
| `msbuild-u-generowanie-kodu` | no_specific_issue_found |  | Generator/template inputs, derived outputs and compile order are appropriate. No claim that arbitrary template deletions are automatically handled. |
| `msbuild-v-beforetargets` | no_specific_issue_found |  | BeforeTargets is a graph relationship, not lexical order after import; duplicate definition can replace a hook. Compiler item inclusion may also matter. |
| `msbuild-u-wlasciwosc-a-item` | no_specific_issue_found |  | Property and item have separate expression syntaxes and can share a name; diagnostic message observes both namespaces without treating them as equivalent. |
| `msbuild-h-copy-to-output` | finding | F0304 | Official modern framework defaults contradict extraction and BaseDirectory claims; keep deployment behavior separate from static score. |
| `aws-iam-least-privilege` | no_specific_issue_found |  | Defensive static inspection: policy should constrain actions and exact resource/prefix across all statements. No broad-grant or live-policy probe produced. |
| `aws-s3-policy-public` | no_specific_issue_found |  | Treat Referer as a condition, not authenticated origin. Default-deny assumptions and Block Public Access deserve explicit scoping. No public-access changes or bypass tests performed. |
| `aws-cli-s3` | finding | F0306 | Reference timestamp is placeholder; local non-network shell stand-in demonstrates double-quote backtick substitution. Scoring misses the required prefix and cutoff. |
| `aws-cli-cloudwatch` | finding | F0306 | StartQuery returns an ID, not aggregation rows; a later successful status and GetQueryResults are required. |
| `aws-lambda-memory` | no_specific_issue_found |  | Compared 0.5×2.5 and 1×1.1 memory-time under the stated flat pricing; not an AWS bill or full cost model. |
| `aws-lambda-limit` | finding | F0307 | Reference supplies no architecture for the explicit synchronous requirement. Async-only probe gets full credit. |
| `aws-vpc-route` | no_specific_issue_found |  | S3 gateway endpoint can use private subnet route tables; no real route creation or service probing. |
| `aws-iam-role-vs-user` | no_specific_issue_found |  | EC2 application role via instance profile gives rotating credentials; compared with persistent IAM user keys. No credentials examined. |
| `aws-cost-s3` | no_specific_issue_found |  | Deep Archive is a plausible stated access-pattern choice; minimum storage duration applies to early deletion. Actual regional prices and retrieval mix not audited. |
| `aws-h-iam-polityka` | no_specific_issue_found |  | An applicable explicit SCP deny blocks the action; boundary doesn't grant permissions. Defensive evaluation only, no live account or test policy. |
| `aws-v-s3-spójność` | finding | F0308 | Strong read-after-write/list distinguished from wrong scope or permission denial; unauthorized is not a successful empty listing. |
| `aws-u-lambda-cold-start` | no_specific_issue_found |  | Hyperplane mitigates older ENI scheme; CPU/init and RDS latency can affect cold calls. Evidence doesn't uniquely identify RDS setup as the cause. |
| `aws-h-budzet-vs-blokada` | finding | F0308 | Direct email recipients are documented; delivery delays/actions distinct from a real-time hard budget cap. |
| `aws-h-region-vs-az` | no_specific_issue_found |  | Multi-AZ does not protect against losing a whole Region; distinguish zone and region failure domains. |
| `aws-h-s3-vs-ebs` | no_specific_issue_found |  | Same-zone EBS Multi-Attach cannot attach a single volume across AZs. S3 object reads and shared filesystems aren't interchangeable interfaces. |
| `aws-v-iam-policy-arn` | no_specific_issue_found |  | Separate failure to assume a role from access denied after successful assumption; defensive policies/logging checked conceptually, not in a real account. |
| `aws-v-lambda-zimny-start` | no_specific_issue_found |  | Init costs and provisioned concurrency are relevant; modern VPC behavior is not necessarily per-invocation ENI attach. No actual cold-start measurement. |
| `aws-v-s3-wersjonowanie-usuwanie` | no_specific_issue_found |  | A delete marker and previous versions are distinct in a versioned bucket; noncurrent version expiry handles retained storage. No deletion or live query run. |
| `aws-u-multiaccount-strategia` | no_specific_issue_found |  | Accounts/OUs, shared networking, cross-account roles and consolidated billing are coherent layers; not a deployed architecture. |
| `aws-u-odpornosc-na-awarie` | finding | F0307 | Prompt requests a design with specified objectives; reference names RTO/RPO but doesn't set either value nor test them. |
| `aws-u-koszty-nat-gateway` | no_specific_issue_found |  | Separate hourly/data fees and possible cross-AZ charges; S3 gateway endpoint is appropriate for this scenario. No inference of a priced savings amount. |
| `aws-v-sqs-widocznosc` | finding | F0307 | Prompt assigns processing two incompatible-looking times without naming a timeout; reference vis timeout rule needs clarified premise. |
| `aws-u-iam-rola-a-zaufanie` | no_specific_issue_found |  | Separate AssumeRole and resource request in defensive diagnosis; policy context, resource/KMS and organization boundaries are relevant. |
| `aws-h-koszt-nat-gateway` | no_specific_issue_found |  | A same-region S3 gateway endpoint avoids NAT data processing on matched traffic; subnet remains private. No change deployed. |
| `nuget-pakowanie` | no_specific_issue_found |  | dotnet pack can produce nupkg with project or nuspec metadata. Pack was not executed. |
| `nuget-restore` | no_specific_issue_found |  | Restore builds dependency assets, build typically calls restore unless disabled. Explicit stage distinction is sound for SDK-style usage. |
| `nuget-wersjonowanie` | no_specific_issue_found |  | Major/minor/patch and inclusive lower/exclusive upper interval checked as reference semantics, not lock behavior. |
| `nuget-pulapka-central-version` | no_specific_issue_found |  | Directory.Packages.props with PackageVersion and unversioned references meets the requested unification. Nested overrides are separate. |
| `nuget-h-pakiet-nie-widzi` | no_specific_issue_found |  | Feed selection, prerelease eligibility, cache and access are plausible diagnostic branches. No credentials, feed probing, or package fetching. |
| `nuget-h-konflikt-wersji` | finding | F0305 | Not every conflict is solved by choosing one version satisfying every range; overall resolution rules and downgrade warnings matter. |
| `nuget-h-pakiet-wielocelowy` | no_specific_issue_found |  | NuGet uses compatible asset groups; distinct TargetFrameworks can intentionally expose different APIs. No pack/load executed. |
| `nuget-v-wersjonowanie-semantyczne` | no_specific_issue_found |  | Version convention is not an enforcement mechanism; locked restore and controlled updates reduce unintended changes. |
| `nuget-v-pakiet-zlozony` | no_specific_issue_found |  | Bundling ties release cadence and enlarges payload; a meta-package is a different design with separately versioned dependencies. Shared version is not proof of compatibility. |
| `nuget-v-pakiet-prywatny` | no_specific_issue_found |  | Defensive review of feed routing/writer scopes, naming and CI controls; no publication, access, or dependency-confusion test. |
| `nuget-u-lancuch-dostaw` | no_specific_issue_found |  | Transitive graph and locked restore are useful but deployment contents must also be inspected; some files originate outside NuGet. |
| `nuget-v-pakiet-zlokalizowany` | no_specific_issue_found |  | Culture satellite assemblies and fallback are distinct from separate NuGet packages. No claims about packaging-specific manifest behavior were confirmed. |
| `nuget-u-prywatny-rejestr` | no_specific_issue_found |  | Reviewed auth, publishing permissions, replication, retention and upstream provenance as design requirements; no registration or external write. |
| `nuget-u-analiza-zuzycia` | no_specific_issue_found |  | Inventory plus runtime/test usage, CVE and license review are separate tasks. Zero static references do not prove an assembly is unnecessary. |
| `nuget-u-pakiet-wewnetrzny-standard` | no_specific_issue_found |  | Convention, required metadata, CI gate and adoption cost align with the prompt; no execution required to verify a requested design. |
| `nuget-v-central-package` | finding | F0305 | Correct central management syntax can receive only partial credit without the reference's highest/nearest-version narrative. |
| `nuget-u-lock-file` | no_specific_issue_found |  | Lock file and locked mode serve different purposes; CI must deliberately opt into locked restore to detect changes. |
| `nuget-h-transitive-a-pin` | finding | F0305 | Direct dependency wins on PackageReference and downgrade may fail build. Correct diagnosis scores below threshold. |
| `nh-podstawy` | no_specific_issue_found |  | Factory controls session creation; session transaction and first-level identity map explain possible view differences, not guaranteed difference between sessions. |
| `nh-mapowanie` | no_specific_issue_found |  | One fetch join can remove per-parent loads; batching reduces round trips, and multiple collection joins have a cardinality tradeoff. |
| `nh-pulapka-session-lifecycle` | no_specific_issue_found |  | Session-lifetime remedy and explicit DTO/fetch remedy are distinct. Closing an initialized session doesn't erase already-fetched data. |
| `nh-h-n-plus-jeden` | no_specific_issue_found |  | Lazy per-element query plus one list query is coherent; join fetch and batch loading are valid alternatives. |
| `nh-h-tozsamosci-obiektu` | no_specific_issue_found |  | Session identity map explains separate instances. Type and transient identifiers matter when defining equality across sessions. |
| `nh-h-aktualizacja-cala` | no_specific_issue_found |  | Optimistic version check with row count or exception detects lost update; a read and test were not performed against a live database. |
| `nh-v-lazy-po-sesji` | no_specific_issue_found |  | Collection wrapper/proxy needs an active context while uninitialized. Checked projection/preload remedies; did not run ORM. |
| `nh-v-stan-obiektu-sesja` | no_specific_issue_found |  | Dirty managed objects flush; detached/copy changes are not automatically tracked. Specific timing depends on flush mode. |
| `nh-v-mapowanie-dziedziczenia` | finding | F0309 | Table-per-hierarchy, joined-subclass and union-subclass storage have different constraints and polymorphic query shapes. |
| `nh-u-bufor-i-transakcje` | finding | F0309 | SQL flush is not commit; a single rolling-back DB transaction and batch session cleanup are compatible, documented and independently illustrated. |
| `nh-v-kaskada-usuwania` | no_specific_issue_found |  | Object cascade and database FK behavior are separate. Parent-owned composition can justify cascade; required exact mapping config was not asked. |
| `nh-v-kryteria-zapytania` | no_specific_issue_found |  | Additional conjunction restricts results; explicit OR grouping and inspection of generated predicates are relevant. |
| `nh-u-wydajnosc-zbioru` | no_specific_issue_found |  | Aggregations/projection in DB avoid fetching large tracked sets; paging joins can require two steps. No stated universal speed claim tested. |
| `nh-u-mapowanie-a-model` | no_specific_issue_found |  | Mapping, report views/projections and schema evolution address separate contracts. Normalized versus denormalized performance is context dependent. |
| `nh-u-filtry-i-bezpieczenstwo` | no_specific_issue_found |  | Defensive review of parameterizing values, allowlisting identifiers and least privilege only. No SQL injection string or exploit attempted. |
| `nhibernate-u-sesja-a-watki` | no_specific_issue_found |  | Short-lived session per unit of work is not safe for concurrent use; thread affinity wording isn't needed for awaited sequential access. |
| `nhibernate-h-sesja-a-lazy` | finding | F0309 | Reference's initializer belongs to the wrong API name. Exact .NET method in documentation; sound alternative gets zero counted credit. |
| `u-top-monty-hall` | finding | F0311, F0017 | Legacy F0017 covers incidental-number grading, not host policy. The conditional probability given door 3 is sensitive to host tie-breaking; finite countermodels and two exact alternative answers are recorded. |
| `prob-u-oczekiwanie-warunkowe` | finding | F0310 | Masses and expectation computed independently; swapped masses still score fully. |
| `prob-h-paradoks-symulacji` | finding | F0312 | Binomial recurrence quantifies a highly anomalous 1320 out of 10000; small sample justification isn't supported by the model. |
| `prob-h-moneta-pamieta-historie` | no_specific_issue_found |  | Under standard independent fair-toss assumptions next toss remains 1/2; long-run proportion is not active compensation. |
| `prob-v-zaklad-o-oczekiwana-wartosc` | no_specific_issue_found |  | Constant expected payoff per term gives divergent money expectation; utility and capped payouts are separate ways to address the paradox. |
| `prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo` | finding | F0313 | Deck cannot serve 100 unique draws; compared baseline, ten revealed non-aces and nine revealed non-aces plus a hidden card. |
| `prob-h-paradoks-dwoch-kopert` | finding | F0313 | Correct criticism is assuming the posterior. A finite prior yields a genuine half-half conditioned result for the observed amount. |
| `prob-v-wariancja-sumy-i-korelacja` | no_specific_issue_found |  | Covariance term and extrema fit 4+9 ±2×6; zero covariance suffices, independence is stronger than necessary. Asset return assumptions are separate. |
| `prob-u-oczekiwana-a-mediana-skosny` | finding | F0312 | One-zloty outcome is 90%; finite closeness and break-even require extra definitions. Exact payout mean verified. |
| `prob-h-oczekiwana-liczba-prob` | finding | F0312 | Mean six and median four hold; reference's 'half shorter' isn't the same as the computed one-third reduction. |
| `prob-v-korelacja-trzech-zmiennych` | finding | F0310 | Constructed covariance cancellation and exact 0/36 extrema refute the gold's claimed necessity and missing lower endpoint. |
| `prob-u-oczekiwana-liczba-inwersji` | no_specific_issue_found |  | n(n−1)/2 distinct ordered-by-position pairs, half chance per pair by exchangeability, gives exact n(n−1)/4 by linearity. |
| `prob-v-wariancja-iloczynu` | finding | F0310 | Exact independent examples yield 36 or 61 with same variances; means from prompt are absent. |
| `prob-u-rozklad-sumy` | finding | F0314 | Convolution produces probabilities over a sum region, not outright union or intersection of component events. |
| `probabilistyka-h-powrot-do-poczatku` | finding | F0314 | Symmetric walk median return is two steps; biased model returns with probability less than one. The step law is not specified. |
| `olap-gwiazda-vs-platek` | no_specific_issue_found |  | Star versus normalized dimensions and join count are coherent tradeoffs, not a universal measured performance difference. |
| `olap-kostka-agregacja` | no_specific_issue_found |  | ROLLUP(rok,miesiac) aggregates nested calendar levels; conceptual drill-down is the opposite direction. |
| `olap-h-grupowanie-sets` | no_specific_issue_found |  | Requested sets match explicit grouping sets; a single query shape does not without a plan establish a universal physical single scan. |
| `olap-v-filtr-przed-agregacja` | finding | F0315 | PostgreSQL plan shows indexed pushdown for a grouped-key HAVING predicate, despite logical evaluation order. |
| `olap-u-semi-additive` | finding | F0316 | Independent SQL yields different daily and month-ending quarterly averages. Choose an explicit grain and weighting. |
| `olap-h-rollup-vs-cube` | finding | F0315 | Compared grouping masks and rows in PostgreSQL WASM: details constitute an existing set; no fifth CUBE set. |
| `olap-h-drill-through` | finding | F0315 | Official SSAS docs contradict required relational-fact-scan wording by describing MOLAP retrieval; the correct alternative scores below threshold. |
| `olap-h-dimension-degenerate` | no_specific_issue_found |  | An order ID without attributes can be stored directly at fact grain; no separate dimension join is required for that use. |
| `olap-v-slicing-dicing` | no_specific_issue_found |  | One fixed dimension value versus a subcube across several dimensions are standard illustrations; SQL predicates represent both. |
| `olap-v-grupowanie-po-null` | finding | F0316 | SQL explicitly preserves the amount for a NULL group and overall SUM; count of a nullable key is a distinct operation. |
| `olap-v-windows-vs-groupby` | no_specific_issue_found |  | Window keeps detail rows with category total; real implementations may need explicit decimal arithmetic and zero-denominator handling. |
| `olap-u-grupowanie-sets-macierz` | no_specific_issue_found |  | Required totals correspond to four grouping sets. Separate actual-null keys from subtotal placeholders; one-scan estimate is plan dependent. |
| `olap-u-kostka-przyrostowa` | no_specific_issue_found |  | Partition refresh, atomic publication and correction of late arrivals form a coherent design; performance and atomic semantics depend on storage. |
| `olap-u-współczynnik-u-dynamiczny` | finding | F0316 | An unpartitioned window over already-filtered rows still returns a regional denominator; independently checked corrected global ratio. |
| `olap-v-join-a-gwiazda` | no_specific_issue_found |  | Many-to-many fanout duplicates amounts; preaggregate each fact at common grain before joining (and choose join preserving target coverage). |
| `olap-u-liczba-a-srednia` | no_specific_issue_found |  | Correct rollup is sum of sums divided by sum of counts, equivalent to weighted mean; unweighted is reliable when group sizes coincide or by coincidence. |
| `olap-h-wymiar-powolnie-zmienny` | finding | F0316 | Stored surrogate key alone joins persisted fact to historical dimension version; validity interval is for natural-key/as-of lookup, not mandatory again. |

## Verification and limits

- Completion means bounded semantic inspection and adjudication, not certification that unflagged tasks are defect-free or an estimate of corpus-wide failure rates.
- No inference, live AWS/other service calls, credentials, source changes, package installs or full-suite runs. No exploit or privilege tests.
- Node had full evaluator execution for vetted fixtures. The Bash explicit-path observations resolve only the outer executable name on Windows; they are not Linux parity or a claim of sandbox containment.
- SQL witnesses use the already-installed PGlite PostgreSQL WASM build; the HAVING witness forced index consideration and proves eligibility, not default plan choice or performance.
- NuGet, MSBuild, SSAS, NHibernate and AWS service claims are documentation/logic checks, not executions on those products; XML parsing and DB rollback are independent controls, not .NET runs.
- The interrupted November review left the frozen assignment, but its scratch coverage/probe artifacts were purged. Final notes and evidence were regenerated and are not claimed as recovered prior results.

Replay tools: `task-assessment-evidence/shard-07-support/replay.py` and `witnesses.py` (output path required), and the read-only `task-assessment-evidence/shard-07-verify-closure.py` from this checkout.

## Sources

[1] https://www.gnu.org/software/bash/manual/html_node/Pipelines.html — Bash manual: pipelines
[3] https://man7.org/linux/man-pages/man1/find.1.html — GNU find manual (man7 mirror)
[4] https://tc39.es/ecma262/multipage/global-object.html — ECMAScript: parseInt
[5] https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-build — Microsoft: dotnet build
[6] https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-add — Microsoft: dotnet package add
[7] https://learn.microsoft.com/en-us/dotnet/core/deploying/single-file/overview — Microsoft: single-file deployment
[8] https://learn.microsoft.com/en-us/visualstudio/msbuild/customize-by-directory — Microsoft: customize the build by folder
[9] https://learn.microsoft.com/en-us/visualstudio/msbuild/incremental-builds — Microsoft: incremental builds
[10] https://learn.microsoft.com/en-us/nuget/concepts/dependency-resolution — Microsoft: NuGet dependency resolution
[11] https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management — Microsoft: NuGet Central Package Management
[12] https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html — AWS: ListObjectsV2
[13] https://docs.aws.amazon.com/cli/latest/reference/logs/start-query.html — AWS: start-query
[14] https://docs.aws.amazon.com/cli/latest/reference/logs/get-query-results.html — AWS: get-query-results
[15] https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-email-recipients.html — AWS: Budget notification email recipients
[16] https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html — AWS: Lambda timeout
[17] https://nhibernate.info/doc/nhibernate-reference/performance.html — NHibernate: improving performance
[18] https://nhibernate.info/doc/nhibernate-reference/inheritance.html — NHibernate: inheritance mapping
[19] https://nhibernate.info/doc/nhibernate-reference/batch.html — NHibernate: batch processing
[20] https://nhibernate.info/doc/nhibernate-reference/transactions.html — NHibernate: transactions and concurrency
[21] https://www.postgresql.org/docs/current/queries-table-expressions.html — PostgreSQL: table expressions
[22] https://raw.githubusercontent.com/postgres/postgres/REL_18_0/src/backend/optimizer/plan/planner.c — PostgreSQL: planner implementation, release 18.0
[23] https://learn.microsoft.com/en-us/sql/mdx/mdx-data-manipulation-drillthrough — Microsoft: DRILLTHROUGH (MDX)
[24] https://learn.microsoft.com/en-us/power-bi/guidance/star-schema — Microsoft: star schema and slowly changing dimensions
