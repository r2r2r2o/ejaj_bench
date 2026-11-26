# Shard grading remediation: residual replay audit

This follow-up starts from `3c29c90` plus its working-tree helper and regression file. It adjudicates the 27 rows flagged by the previous replay of the 10-shard evidence. Each replay row was joined to its exact saved answer by finding ID, task key, case label and SHA-256. The historical direction heuristic is not the oracle.

## Disposition of the 27 exact cases

| Finding | Archived case | Disposition | Verified score |
| --- | --- | --- | ---: |
| F0165 | `equivalent_fraction_and_approximation` | Correct equivalent cosine fraction and approximation; already accepted. | 1.0 |
| F0297 | `constructed` | Accept the timer-callback explanation of the event-loop order. | 1.0 |
| F0302 | `explicit-project` | Correct explicit project paths; already accepted. | 1.0 |
| F0321 | `mechanism-not-jargon` | Accept waiting for connections as the I/O use case. | 1.0 |
| F0324 | `gap-and-aware-utc` | Accept the DST gap plus saving the instant in UTC. | 1.0 |
| F0348 | `original-fields-predicate` | Accept comparison against previously read values, rather than requiring a version column. | 1.0 |
| F0387 | `declarative-and-csharp-only` | Correct declarative VB plus C# equivalent; already accepted. | 1.0 |
| F0397 | `different-builder-name` | Correct declared Docker build-stage alias; already accepted. | 1.0 |
| F0403 | `unnamed-api` | The prompt requires the API; correct surrounding prose alone cannot pass. | 0.5 |
| F0404 | `tracked-requery` | Correct tracked requery and update; already accepted. | 1.0 |
| F0411 | `batched-no-n-plus-one-label` | Correct batching with preserved order and multiplicity; already accepted. | 1.0 |
| F0423 | `success-only-read` | Accept reading the C variable only after successful conversion. | 1.0 |
| F0436 | `valid-scaled-three-point-example` | Accept the scaled counterexample with conditional and marginal probabilities. | 1.0 |
| F0438 | `valid-b-and-coverage-paraphrase` | Accept `B` plus the three frequency/parameter/observation explanations. | 1.0 |
| F0440 | `wrong-median-with-correct-rationale` | Incorrect median stays below threshold despite the correct reasoning. | 0.5 |
| F0471 | `if-chain-with-never-assertion` | An exhaustive early-return chain plus `never` works without `switch`. | 1.0 |
| F0492 | `async-only-monitor-in-body` | Accept `202`, a polling monitor, and the resource URI after success. | 1.0 |
| F0493 | `complete-outbox-with-no-alternatives` | Correct outbox and delivery implications; already accepted. | 1.0 |
| F0497 | `guarded-formatting` | Accept length guards on trimmed, coalesced strings. | 1.0 |
| F0500 | `appendjoin` | Correct `StringBuilder.AppendJoin`; already accepted. | 1.0 |
| F0502 | `three-registrations` | Correct scoped, typed-client and options registrations; already accepted. | 1.0 |
| F0503 | `lock-counter` | Correct coherent locking; already accepted. | 1.0 |
| F0514 | `direct-explanation-with-first-two-cues` | Accept copying the struct data versus copying the reference. | 1.0 |
| F0518 | `grand-total` | Correct `CALCULATE` with `REMOVEFILTERS()`; already accepted. | 1.0 |
| F0518 | `visual-total-not-grand` | `ALLSELECTED` alone cannot produce an unconditional grand total. | 0.5 |
| F0525 | `active-arrow-only` | Accept the actual `Single` dimension-to-fact propagation explanation. | 1.0 |
| F0538 | `defensive-binding-summary` | Accept the inflected description of binary TCP. | 1.0 |

Sixteen rows required fixes (13 correct alternatives and three wrong/incomplete answers); eleven were already correctly scored. The 13 residual labels still emitted by the automatic replay now all identify correct answers expected to score 1.0. Two additional negative tests cover `TrackAll` and a correct DAX function mentioned outside the submitted measure.

The 1,786-key replay returned full credit on all 1,624 scorable reference checks (1,621 normal dispatches and three direct static evaluator calls), 162 blocked reference checks, 686 scored historical cases and 90 blocked historical cases. All 28 earlier independent witnesses still met their oracle. The selected Windows regression suite finished with 1,009 passed and 31 skipped. These are different evidence classes: a reference passing is not validation against arbitrary model answers.

## Linux verification and release blockers

Ubuntu on WSL2 passed the exact 25 previously failing non-isolation tests from the Windows run: trusted POSIX, MSBuild, VB, and PowerShell witnesses. The VB runtime test now uses its own pytest temporary directory rather than a hard-coded `/home/user` directory. The Linux tools were extracted only under an audit-owned scratch directory.

Direct WSL refused execution: constructing the worker failed at the `/usr` bind/remount, and the installed `setpriv` 2.37.2 lacks the worker's Landlock and seccomp flags. Docker Desktop's Linux daemon was not available. The broad direct-WSL run had 201 isolation refusals; two more Node tests reached the same refusal once Node was installed. The remaining two failures from that run were EF API assertions that passed on targeted retest after the compatibility fix. Trusted fixtures run in direct WSL are not evidence of verified isolation.

The earlier candidate `ts-c495ed0bcff8` was regenerated independently on Windows and WSL2, with identical per-task fingerprints in fail-closed mode. A fresh `-X pycache_prefix` on Windows eliminated the earlier nine off-scope physics hashes. Fresh `d880024` on WSL2 matched the earlier clean Windows baseline, separating 1 inherited content hash and 23 inherited rubric hashes from the 5 content and 32 rubric changes since that baseline.

## Verified isolated worker follow-up

A separate Ubuntu guest on WSL passed the production isolation probe without an unsafe override. The NUL-delimited Bash filename witness passed once the guest had the standard `/dev/fd` symlink; the application worker already provided it. The parallel Contents API failure reproduced in the full shard suite with `fork: Resource temporarily unavailable` on stderr. The grader now admits at most two concurrent Contents evaluations per process without raising the worker's limits. A focused contention test and the original parallel regression passed. Shard 08 contradiction tests no longer read ignored audit files during collection.

All eight PostgreSQL references replayed at 1.0 once the runner's JavaScript helper was present. All 122 PostgreSQL and proof-helper regressions passed. Startup now reports missing runner files as infrastructure rather than scoring valid SQL as wrong. Six exact PostgreSQL historical answers were rerun: three scored 1.0 and three scored 0.0. The F0194 client-primary-key variant is correct; the historical grouping-by-name reference is not.

Python zero-score diagnostics are preserved rather than replaced by `brak`. They exposed that pandas 3.1 reports `pandas` as the module for DataFrame and Series; the JSON-table RPC codec now recognizes both package-root and submodule types. The discount-test grader now runs submitted test functions exclusively in the worker, not also in the grading process. The archived F0129 answer still earns credit because the prompt does not explicitly require a membership test and the submitted tests do catch a genuine mutation. The F0297 JavaScript closure grader now accepts the archived shared-binding explanation without requiring the keyword `var`; the otherwise matching wrong explanation remains below threshold.

The initial isolated historical replay produced scores for all 90 previously blocked answers. Joined to the prior ledger and updated with the six PostgreSQL reruns, 43 met the historical heuristic direction, 44 had no assigned direction and three needed adjudication (F0129, F0194 and F0297, as above). This is not a claim of general grader correctness. The repaired isolated regression run finished with 1,878 passed and 25 skipped. `tools/validate_tasks.py --min-score 1` returned full credit on all 1,786 references and found no passing prompt echoes or false points on its stock nonanswers.

Manifests now use declared rubric versions for text graders marked `requires_exec`. Previously 22 such graders were probed during fingerprinting, creating different hashes under fail-closed refusal and verified execution. Windows and the isolated guest independently generated `ts-0961b08f74d8` with all 1,786 task fingerprints identical. After isolated verification, the repository manifest was regenerated to match. The manifest regression passed in the guest and on Windows with a fresh bytecode prefix; the Windows run using its existing bytecode cache failed.

## Source-only verification

The three previous collection errors came from importing ignored audit reports. The exact replay inputs were already versioned, so only the 63-row index and its SHA-256 provenance were extracted into `tests/fixtures/replay63-index.json`. Each input still has to match its original task, label, and answer hash. The .NET regression retains all 14 predicate/expected-score pairs. Archive-only consistency checks skip missing local reports by default and fail on missing reports with `--require-audit-artifacts`; the executable regressions do not use that fallback.

The source-only guest collected 4,794 tests without `docs/audyty/`. In the seven affected test modules, 126 tests passed and nine archive-only checks skipped; strict mode correctly failed without the archive. With the archive present on Windows, 12 archive/index checks passed and one check skipped because the original uploads were not present. The duplicate `localbench/tasks.py` was removed after confirming that it was byte-identical to the archived copy. The archive regression passed on both Windows and Linux.

The untracked repair files are part of the source-only verification overlay, including the required Python probability helper and PostgreSQL JavaScript helper. Include them and the frozen replay index in any delivery of the changes. Nothing was committed or pushed.
