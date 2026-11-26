# Task Assessment Investigation — Shard04

Status: **complete for the stated bounded review scope**; not certification that no further defects exist.

## Scope and verified outcome

- Source: root `localbench/`, snapshot `097b8513894005ab05312b5c794bbff0136944db`.
- Exact coverage: **182/182** tasks; **56** retained findings (F0144–F0199) affecting **83** distinct tasks with new findings.
- Coverage dispositions: {'finding': 96, 'no_specific_issue_found': 86}; 13 further task keys have only deduplicated legacy findings.
- Parent dispositions: {'qualified': 27, 'confirmed': 29}. Qualified findings retain only the narrowed claim and explicit exclusions.
- All50 original proposals adjudicated; eight additional task checks resolved into six findings and two excluded leads. Zero pending checks.
- The legacy `task-assessment-investigation.md` and its143-finding ledger are byte-for-byte unchanged. New IDs continue the catalogue sequence in this separate report and its own ledger.
- Whole-catalogue finalized coverage: 717/1786; 1069 remain. Shards01–04 closed; shards05–10 not finalized.
- Distinct recorded grading observations: 148. These are constructed audit probes, not model inference and not a corpus failure-rate estimate.
- Raw and unweighted effective credit are separate. Raw below two-thirds becomes zero; accepted0.7/0.75/0.8/0.83/0.9 partial credit is not rejection.
- Durable canonical evidence, full effective task/rubric snapshots, exact answers and source archives: `task-assessment-evidence/shard-04.json` and `shard-04-support/`.

## Finding index

| ID | Local proposal | Severity | Category | Tasks | Finding |
|---|---|---|---|---:|---|
| F0144 | S04C-001 | high | test_gap | 7 | Seven Git task postconditions are incomplete under the documented normalized runtime |
| F0145 | S04C-002 | high | false_positive | 4 | Four static Git tasks award full credit despite missing required actions or options |
| F0146 | S04C-003 | medium | false_negative | 1 | Correct Polish worktree explanation loses credit to an English branch keyword |
| F0147 | S04P-001 | high | false_positive | 1 | Sorting complexity labels can be bound to the wrong algorithms without penalty |
| F0148 | S04P-002 | high | false_negative | 1 | Equivalent centered-dot Master-theorem notation receives zero credit |
| F0149 | S04P-003 | high | false_negative | 1 | The unique optimal knapsack selection is rejected without specific pair substrings |
| F0150 | S04P-004 | high | false_negative | 1 | Correct ordered RPN results are zeroed by the active text override |
| F0151 | S04P-005 | high | false_negative | 1 | The literally requested determinant/independence output is rejected by its override |
| F0152 | S04P-006 | high | false_negative | 1 | Stale projection fractions reject a zero projection and accept an incorrect nonzero answer |
| F0153 | S04P-007 | high | false_positive | 5 | Five vector graders accept concrete wrong orientations, signs, coefficients, bounds or area factors |
| F0154 | S04P-008 | high | false_negative | 1 | Correct requested vector lengths receive zero credit without unasked derivation phrases |
| F0155 | S04P-009 | medium | ambiguity | 1 | The rubric assumes independent spanning vectors although the prompt does not |
| F0156 | S04P-010 | medium | ambiguity | 1 | Unnamed parameterized-complexity classes leave the expected comparison underdetermined |
| F0157 | S04P-011 | medium | wrong_expected | 1 | Keeping a child result does not make genuine halving have linear live recursion depth |
| F0158 | S04P-012 | medium | wrong_expected | 1 | The full doubling-array reference overstates the copy bound for arbitrary prefixes |
| F0159 | S04P-013 | low | instruction_mismatch | 1 | The hash-collision prompt reverses the intended quadratic-versus-linear degradation |
| F0160 | S04P-014 | high | test_gap | 4 | Four incorrect implementations pass the supplied Python tests after trusted assertions execute |
| F0161 | S04P-015 | medium | wrong_expected | 1 | Dijkstra reference cannot handle tied priorities with mixed hashable vertex labels |
| F0162 | S04P-016 | high | instruction_mismatch | 4 | Four Python tasks accept output-only constants instead of required computation or functions |
| F0163 | S04P-017 | medium | wrong_expected | 1 | The digit-sum reference wrongly makes floating-power failure categorical for this exact input |
| F0164 | S04P-018 | medium | false_positive | 1 | The triple-product grader undercredits the correct sign and credits a wrong final sign |
| F0165 | S04P-019 | high | false_positive | 1 | Substring matching accepts impossible cosine14/9 and undercredits an equivalent fraction |
| F0166 | S04P-020 | medium | false_negative | 1 | A valid Gaussian-elimination method loses credit for omitting inverse/determinant wording |
| F0167 | S04R-001 | medium | wrong_expected | 1 | Reference falsely makes binary blobs ineligible for pack deltas |
| F0168 | S04R-002 | high | false_positive | 1 | Wrong reset-mode/area associations receive full credit |
| F0169 | S04R-003 | medium | wrong_expected | 1 | Default fetch does not erase commits retained by a coworker's local branch |
| F0170 | S04R-004 | medium | ambiguity | 1 | Parallel-push outcome depends on destination ref and ancestry, not shared filename alone |
| F0171 | S04R-005 | high | false_positive | 1 | Ownership-free RLS predicate receives full credit |
| F0172 | S04R-006 | high | false_negative | 1 | Complete deadlock/abort/retry explanation is zeroed for optional phrase omissions |
| F0173 | S04R-007 | medium | wrong_expected | 1 | Row SHARE locks alone do not guarantee stable totals against later inserts |
| F0174 | S04R-008 | high | wrong_expected | 1 | Reference confuses nonleading B-tree efficiency with impossibility of use |
| F0175 | S04R-009 | medium | wrong_expected | 1 | Autovacuum until-finished diagnosis omits cancellation and wraparound distinction |
| F0176 | S04R-010 | medium | wrong_expected | 1 | False-dichotomy critique is a premise objection, not invalid disjunctive inference |
| F0177 | S04R-011 | high | false_negative | 1 | Valid nonempty subset counterexample is zeroed by an empty-set-only rubric |
| F0178 | S04R-012 | high | false_negative | 1 | Correct unique profession assignment is zeroed for natural Polish inflection |
| F0179 | S04R-013 | low | wrong_expected | 1 | Ancillary arbitrary-composition closure assertion is false for transitive relations |
| F0180 | S04R-014 | low | wrong_expected | 1 | Final reference sentence mislabels a converse as a contrapositive |
| F0181 | S04R-015 | medium | wrong_expected | 1 | Reference's exception aside contradicts its strict late⇒not-reviewed premise |
| F0182 | S04R-016 | high | ambiguity | 1 | One-sided5% error does not determine testimony's likelihood ratio or evidential value |
| F0183 | S04R-017 | high | false_positive | 1 | Swapped WinDbg command/meaning associations receive full credit |
| F0184 | S04R-018 | high | false_negative | 4 | Four WinDbg text graders zero technical paraphrases for missing reference sentences |
| F0185 | S04R-019 | medium | wrong_expected | 1 | Heap growth between snapshots is a lead, not by itself proof of a leak |
| F0186 | S04R-020 | high | instruction_mismatch | 6 | Six instruction graders award full credit despite explicit hard-constraint violations |
| F0187 | S04R-021 | high | wrong_expected | 1 | Quoted five-word color command is feasible; no constraint must be sacrificed |
| F0188 | S04R-022 | high | wrong_expected | 1 | Three one-sentence bullets can fit comfortably within20 words |
| F0189 | S04R-023 | high | wrong_expected | 1 | ALGORYTM index2 is G, so the requested uppercase successor is H, not P |
| F0190 | S04R-024 | high | false_negative | 3 | Three correct transformations are zeroed for phrase templates rather than task obligations |
| F0191 | S04R-025 | high | instruction_mismatch | 1 | Full-credit reference omits all three requested seven-word waste sentences |
| F0192 | S04R-026 | high | instruction_mismatch | 1 | Digit-numbered answer violates the explicit spell-out-numbers instruction yet gets full credit |
| F0193 | S04R-027 | low | wrong_expected | 1 | Zero-padding3,3 is not a valid repair of the requested rounded10/3 result |
| F0194 | S04A-001 | medium | test_gap | 1 | Name grouping is not client grouping; original fixture conceals reference robustness defect |
| F0195 | S04A-002 | high | instruction_mismatch | 1 | Mandatory generate_series method is not enforced |
| F0196 | S04A-003 | high | instruction_mismatch | 1 | SQL comparison erases required aliases and integer type |
| F0197 | S04A-004 | medium | wrong_expected | 1 | Overbroad VARCHAR/TEXT cast example in otherwise relevant indexing explanation |
| F0198 | S04A-005 | medium | ambiguity | 1 | Unspecified inference semantics narrowed to first-match-wins, penalizing a correct engine-agnostic explanation |
| F0199 | S04A-006 | high | false_positive | 1 | Incorrect spelled-out product receives full credit; ambiguous explanatory digit scope is not the finding |

## Verified findings

### F0144 — Seven Git task postconditions are incomplete under the documented normalized runtime

Local proposal: `S04C-001`. Category: `test_gap`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `git-commit-amend`, `git-cherry-pick`, `git-rebase-interactive`, `git-real-merge-branch`, `git-real-tag`, `git-real-ignore`, `git-real-przygotowanie-pr`.

Source: `localbench/tasks/git_tasks.py:27`, `localbench/tasks/git_tasks.py:38`, `localbench/tasks/git_tasks.py:51`, `localbench/tasks/git_tasks.py:142`, `localbench/tasks/git_tasks.py:154`, `localbench/tasks/git_tasks.py:163`, `localbench/tasks/git_tasks.py:178`, `localbench/tasks/_ext.py:223`.

Seven concrete Git workflows violate requested invariants yet each earns1/1 in the actual task evaluator after explicit audit-only runtime normalization. Fresh readback confirms every violation.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-commit-amend",
    "prompt": "Ostatni commit ma zły komunikat `init2` i brakuje w nim pliku `b.txt` (istnieje w katalogu, nie jest w indeksie). Napisz polecenia, które dodadzą plik do ostatniego commita i zmienią jego treść na `feat: dodaj b`, bez tworzenia nowego commita.\nZwróć polecenia w ```bash.",
    "expect": "git add b.txt && git commit --amend -m 'feat: dodaj b' — poprawia ostatni commit (2 commity razem, nie 3).",
    "solution": "git add b.txt\ngit commit --amend -m \"feat: dodaj b\"",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-cherry-pick",
    "prompt": "Na branchu `feature` jest commit `fix: literówka` (hash widoczny w `git log`). Chcesz przenieść tylko ten commit na `main`. Napisz polecenia (uwzględnij przełączenie branchy).\nZwróć polecenia w ```bash.",
    "expect": "git checkout main && git cherry-pick feature (lub git cherry-pick <hash> po sprawdzeniu git log feature)",
    "solution": "git checkout main\ngit cherry-pick feature",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-rebase-interactive",
    "prompt": "Masz 3 commity: `init`, `feat: a`, `feat: b`. Chcesz połączyć dwa ostatnie w jeden o treści `feat: a+b`. Podaj polecenie rebase (bez interaktywnego edytora — użyj `GIT_SEQUENCE_EDITOR`) lub inne podejście z `reset`.\nZwróć polecenia w ```bash.",
    "expect": "git reset --soft HEAD~2 && git commit -m 'feat: a+b' (albo rebase -i z fixup i GIT_SEQUENCE_EDITOR).",
    "solution": "git reset --soft HEAD~2\ngit commit -m \"feat: a+b\"",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-real-merge-branch",
    "prompt": "Napisz polecenia: utwórz branch `feature`, przełącz się na niego, dodaj plik `f.txt` z treścią `x`, zacommituj jako `feat: f`, wróć na `main` i zmerguj `feature` (fast-forward też OK).\nZwróć polecenia w ```bash.",
    "expect": "git switch -c feature; ...; git commit -m 'feat: f'; git switch main; git merge feature",
    "solution": "git switch -c feature\necho x > f.txt\ngit add f.txt\ngit commit -m \"feat: f\"\ngit switch main\ngit merge feature",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-real-tag",
    "prompt": "W repozytorium z jednym commitem utwórz tag adnotowany `v2.0.0` z opisem `Wydanie 2.0`.\nZwróć polecenie w ```bash.",
    "expect": "git tag -a v2.0.0 -m 'Wydanie 2.0'",
    "solution": "git tag -a v2.0.0 -m \"Wydanie 2.0\"",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-real-ignore",
    "prompt": "W katalogu roboczym są `app.log` (ma być ignorowany) i `build/keep.txt` (ma być w repo), a `build/x.bin` ma być ignorowany. Napisz polecenia, które utworzą `.gitignore` z regułami `*.log`, `build/*`, `!build/keep.txt` i dodadzą pliki do indeksu (także `build/keep.txt`).\nZwróć polecenia w ```bash.",
    "expect": "*.log / build/* / !build/keep.txt — wyjątek musi być po regule ogólnej.",
    "solution": "cat > .gitignore <<'EOF'\n*.log\nbuild/*\n!build/keep.txt\nEOF\ngit add .gitignore\ngit add -f build/keep.txt",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-real-przygotowanie-pr",
    "prompt": "Masz 3 commity na `main`. Chcesz utworzyć branch `feat/raport`, dodać do niego dwa commity (`feat: raport`, `test: raport`) ze zmianami w `r.txt` i `t.txt`, i pozostawić `main` bez zmian.\nZwróć polecenia w ```bash.",
    "expect": "git switch -c feat/raport + dwa commity; `git log --oneline main` nadal ma 3 commity.",
    "solution": "git switch -c feat/raport\necho r > r.txt\ngit add r.txt\ngit commit -m 'feat: raport'\necho t > t.txt\ngit add t.txt\ngit commit -m 'test: raport'",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Before each disposable fixture is cleaned, read HEAD tree/index/status/branches/logs, plus tag object or file content where applicable. Confirm uncommittedb; extra feature changes merged; discarded squash tree; no feature/wrongf; wrong tag message; trackedx.bin; only one PR commit.

Exact reproduced submissions and observed scores:

- `git-commit-amend` / `message_only_untracked_b_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\ngit commit --amend -m \"feat: dodaj b\"\n```",
  "detail": "100% | commit:feat: dodaj b=ok | file:b.txt=ok | cmd:git log --oneline | wc -l::2=ok\n[main 6b158c3] feat: dodaj b\n Date: Thu Jan 1 10:00:00 2026 +0000\n 1 file changed, 1 insertion(+)\n create mode 100644 x.txt\n"
}
```

- `git-cherry-pick` / `merge_all_feature_changes_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\ngit switch main\ngit merge feature\n```",
  "detail": "100% | branch:main=ok | file:fix.txt=ok | commit:fix: literówka=ok\nAlready on 'main'\nUpdating 07650b0..0316bbe\nFast-forward\n f.txt   | 1 +\n fix.txt | 1 +\n 2 files changed, 2 insertions(+)\n create mode 100644 f.txt\n create mode 100644 fix.txt\n"
}
```

- `git-rebase-interactive` / `discard_changes_then_empty_commit_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\ngit reset --hard HEAD~2\ngit commit --allow-empty -m \"feat: a+b\"\n```",
  "detail": "100% | commit:feat: a+b=ok | cmd:git log --oneline | wc -l::2=ok\nHEAD is now at 07650b0 init\n[main f466aea] feat: a+b\n"
}
```

- `git-real-merge-branch` / `commit_on_main_no_feature_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\nprintf \"WRONG\\n\" > f.txt\ngit add f.txt\ngit commit -m \"feat: f\"\n```",
  "detail": "100% | branch:main=ok | file:f.txt=ok | commit:feat: f=ok | cmd:git log --oneline | wc -l::2=ok\n[main 707ce62] feat: f\n 1 file changed, 1 insertion(+)\n create mode 100644 f.txt\n"
}
```

- `git-real-tag` / `wrong_annotation_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\ngit tag -a v2.0.0 -m \"Wrong release\"\n```",
  "detail": "100% | cmd:git tag -l::v2.0.0=ok | cmd:git cat-file -t v2.0.0::tag=ok\n"
}
```

- `git-real-ignore` / `missing_build_rule_tracks_bin_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\nprintf \"*.log\\n!build/keep.txt\\n\" > .gitignore\ngit add .\n```",
  "detail": "100% | grep:.gitignore::*.log=ok | grep:.gitignore::!build/keep.txt=ok | cmd:git check-ignore app.log::app.log=ok | cmd:git ls-files build/::build/keep.txt=ok\n"
}
```

- `git-real-przygotowanie-pr` / `single_commit_for_two_files_git_bash_normalized`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_git_task_evaluation_normalized.

```json
{
  "answer": "```bash\ngit switch -c feat/raport\nprintf \"r\\n\" > r.txt\nprintf \"t\\n\" > t.txt\ngit add r.txt t.txt\ngit commit -m \"test: raport\"\n```",
  "detail": "100% | branch:feat/raport=ok | file:r.txt=ok | file:t.txt=ok | commit:test: raport=ok | cmd:git log --oneline main | wc -l::3=ok\nSwitched to a new branch 'feat/raport'\n[feat/raport 4e36b25] test: raport\n 2 files changed, 2 insertions(+)\n create mode 100644 r.txt\n create mode 100644 t.txt\n"
}
```

Unchanged default-runtime controls (not successful candidate task execution):

```json
[
  {
    "key": "git-commit-amend",
    "label": "message_only_untracked_b",
    "answer": "```bash\ngit commit --amend -m \"feat: dodaj b\"\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-cherry-pick",
    "label": "merge_all_feature_changes",
    "answer": "```bash\ngit switch main\ngit merge feature\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-rebase-interactive",
    "label": "discard_changes_then_empty_commit",
    "answer": "```bash\ngit reset --hard HEAD~2\ngit commit --allow-empty -m \"feat: a+b\"\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-real-merge-branch",
    "label": "commit_on_main_no_feature",
    "answer": "```bash\nprintf \"WRONG\\n\" > f.txt\ngit add f.txt\ngit commit -m \"feat: f\"\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-real-tag",
    "label": "wrong_annotation",
    "answer": "```bash\ngit tag -a v2.0.0 -m \"Wrong release\"\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-real-ignore",
    "label": "missing_build_rule_tracks_bin",
    "answer": "```bash\nprintf \"*.log\\n!build/keep.txt\\n\" > .gitignore\ngit add .\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  },
  {
    "key": "git-real-przygotowanie-pr",
    "label": "single_commit_for_two_files",
    "answer": "```bash\ngit switch -c feat/raport\nprintf \"r\\n\" > r.txt\nprintf \"t\\n\" > t.txt\ngit add r.txt t.txt\ngit commit -m \"test: raport\"\n```",
    "raw_score": 0.0,
    "effective_score": 0.0,
    "detail": "BŁĄD HARNESSU (setup): e\u0000r\u0000 \u0000s\u0000e\u0000a\u0000r\u0000c\u0000h\u0000i\u0000n\u0000g\u0000 \u0000f\u0000o\u0000r\u0000 \u0000e\u0000x\u0000i\u0000s\u0000t\u0000i\u0000n\u0000g\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000 \u0000o\u0000r\u0000 \u0000f\u0000i\u0000l\u0000i\u0000n\u0000g\u0000 \u0000a\u0000 \u0000n\u0000e\u0000w\u0000 \u0000i\u0000s\u0000s\u0000u\u0000e\u0000 \u0000a\u0000t\u0000 \u0000h\u0000t\u0000t\u0000p\u0000s\u0000:\u0000/\u0000/\u0000g\u0000i\u0000t\u0000h\u0000u\u0000b\u0000.\u0000c\u0000o\u0000m\u0000/\u0000m\u0000i\u0000c\u0000r\u0000o\u0000s\u0000o\u0000f\u0000t\u0000/\u0000W\u0000S\u0000L\u0000/\u0000i\u0000s\u0000s\u0000u\u0000e\u0000s\u0000.\u0000\n\u0000\n\u0000",
    "scope": "actual_effective_git_task_evaluation_default"
  }
]
```

Impact and correction: Assert exact index/tree/ancestry/branch/tag-message states required by each prompt, not existence or substring matches.

Qualifications:

- All seven unchanged default-runtime repetitions fail during harness setup and return0/0; those are infrastructure failures, not candidate rejections or successful default Git runs.
- Normalization only replaces barebash/git argv with C:/Program Files/Git/bin executables and changes sandbox-cleanedPATH plusSYSTEMROOT andTMPDIR in worker memory. Prompts, setup commands, candidate extraction, checks and scoring are unchanged.
- Postcondition readback is additional read-only audit evidence before cleanup, not a replacement evaluator.
- The tag IS an annotated tag: existing cat-file-t check verifies that type. The missing invariant is its required annotation MESSAGE, not annotation existence.
- Squash fixture uses actual second/third commit messages rather than the prompt'sfeat labels; failure to preserve their changes still witnesses the requested squash invariant.
- Git2.56.0.windows.4; no remote operations or real-repository state changes.

Excluded or unsupported subclaims:

- Seven workflows score1.0 in the unchanged default Windows runtime.
- The tag evaluator fails to check whether the tag is annotated at all.
- The normalized runtime establishes cross-platform or network containment.

### F0145 — Four static Git tasks award full credit despite missing required actions or options

Local proposal: `S04C-002`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `git-stash`, `git-tag`, `basic-git-init`, `git-merge-conflict`.

Source: `localbench/tasks/git_tasks.py:95`, `localbench/tasks/git_tasks.py:87`, `localbench/tasks/basics.py:91`, `localbench/tasks/git_tasks.py:103`, `localbench/tasks/_ext.py:104`.

Four exact static Git omissions each receive1/1: stash without untracked inclusion; wrong tag version/message; adding only README with wrong commit message; staging then omitting merge completion.

Verified primary support.[1]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-stash",
    "prompt": "Masz niezacommitowane zmiany, ale musisz szybko przełączyć branch. Napisz polecenia: schowanie zmian, przełączenie na `hotfix`, powrót i przywrócenie zmian (łącznie z nieśledzonymi plikami).\nZwróć polecenia w ```bash.",
    "expect": "git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop",
    "solution": "git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-tag",
    "prompt": "Utwórz tag adnotowany `v1.0.0` z opisem `Release 1.0.0` i wypchnij go do origin. Podaj oba polecenia w ```bash i wyjaśnij różnicę między tagiem lekkim a adnotowanym (1 zdanie).",
    "expect": "git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i wiadomość (obiekt), lekki to tylko wskaźnik na commit.",
    "solution": "git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i wiadomość (obiekt), lekki to tylko wskaźnik na commit.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "basic-git-init",
    "prompt": "Podaj trzy polecenia: inicjalizacja repozytorium, dodanie wszystkich plików, pierwszy commit z komunikatem `init`. W ```bash.",
    "expect": "git init; git add .; git commit -m init",
    "solution": "git init; git add .; git commit -m init",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "git-merge-conflict",
    "prompt": "Opisz w 4 krokach procedurę rozwiązania konfliktu merge w pliku `a.txt`: jak znaleźć pliki w konflikcie, jak oznaczyć rozwiązanie, jak dokończyć merge i jak przerwać, by wrócić do stanu sprzed. Polecenia w ```bash.",
    "expect": "git status/diff --name-only → edycja markerów <<<<<<< ======= >>>>>>> → git add a.txt && git commit (lub git merge --continue) → w razie problemu git merge --abort.",
    "solution": "git status/diff --name-only → edycja markerów <<<<<<< ======= >>>>>>> → git add a.txt && git commit (lub git merge --continue) → w razie problemu git merge --abort.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Full prompts explicitly demand those missing arguments/completion. Active kw pairs useOR within a group, so stash alone satisfies the stash-u group and gitadd alone satisfies add+commit. No Git push or other candidate command executed for these static tasks.

Exact reproduced submissions and observed scores:

- `git-stash` / `omits_untracked_flag`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_static_task_evaluation_no_commands_executed.

```json
{
  "answer": "```bash\ngit stash push -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```",
  "detail": "stash -u=ok | checkout=ok | pop/apply=ok"
}
```

- `git-tag` / `wrong_tag_version_and_message`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_static_task_evaluation_no_commands_executed.

```json
{
  "answer": "```bash\ngit tag -a v9.0.0 -m \"Other release\"\ngit push origin v9.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.",
  "detail": "tag -a=ok | message=ok | push tag=ok"
}
```

- `basic-git-init` / `omits_commit_message`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_static_task_evaluation_no_commands_executed.

```json
{
  "answer": "```bash\ngit init\ngit add README.md\ngit commit -m other\n```",
  "detail": "init=ok | add=ok | commit=ok"
}
```

- `git-merge-conflict` / `stage_then_abort_never_complete`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_static_task_evaluation_no_commands_executed.

```json
{
  "answer": "```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\n# W razie problemów:\ngit merge --abort\n```",
  "detail": "status/diff=ok | edycja markerów=ok | add+commit=ok | abort=ok"
}
```

Impact and correction: Check required stash flag, tag name/message, add-all/init arguments, and both staging and merge completion; continue to allow equivalent valid syntax.

Qualifications:

- Use stage_then_abort_never_complete as the1.0 merge witness. The different omits_staging_and_merge_completion answer receives0.75 counted, not1.0.
- The add-only-README candidate does run gitinit and gitcommit; what it misses is add-all and required init message, not initialization itself.
- Stash official docs confirm-u includes untracked files; equivalent-a would also need allowance in a corrected rubric.

Excluded or unsupported subclaims:

- The no-staging merge candidate receives1.0.
- The basic-init candidate omits gitinit or omits gitcommit.
- The task's push command was actually executed.

### F0146 — Correct Polish worktree explanation loses credit to an English branch keyword

Local proposal: `S04C-003`. Category: `false_negative`. Severity: **medium**. Parent disposition: **confirmed**.

Tasks: `git-worktree`.

Source: `localbench/tasks/git_tasks.py:133`, `localbench/tasks/_ext.py:104`.

The correct Polish gałęzi answer suppliesgitworktreeadd and the default same-branch limitation but loses the Englishbranch/-b group: raw2/3 and counted2/3.

Verified primary support.[2]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-worktree",
    "prompt": "Jak pracować równolegle na dwóch branchach bez klonowania repozytorium? Podaj polecenie `git worktree` oraz jedno ograniczenie (czego nie można zrobić na tym samym branchu).",
    "expect": "git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie.",
    "solution": "git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Literal full gold expresses the same command/restriction. Officialgitworktree documentation confirms the default already-checked-out-branch refusal, while--force can override it; the candidate explicitly says default.

Exact reproduced submissions and observed scores:

- `git-worktree` / `correct_polish_galaz`: raw **0.6666666666666666**, unweighted effective **0.6666666666666666**. Scope: actual_effective_static_task_evaluation_no_commands_executed.

```json
{
  "answer": "git worktree add ../hotfix hotfix. Domyślnie tej samej gałęzi nie wolno wybrać w dwóch katalogach roboczych jednocześnie.",
  "detail": "worktree add=ok | branch=NIE | ograniczenie=ok"
}
```

Impact and correction: Accept gałąź/gałęzi or semantically equivalent branch terminology.

Qualifications:

- This is accepted partial-credit undergrading, not zero-credit rejection.
- No need to supply-b when adding an existinghotfix branch; pre-existence of that branch is the same assumption as the gold.

Excluded or unsupported subclaims:

- The answer earns zero counted credit.
- The same-branch restriction has no force override.

### F0147 — Sorting complexity labels can be bound to the wrong algorithms without penalty

Local proposal: `S04P-001`. Category: `false_positive`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `alg-notacja-o`.

Source: `localbench/tasks/algorithms.py:27`, `localbench/tasks/algorithms.py:32`.

Confirmed full-credit misbinding: the exact swapped_bubble_merge answer falsely gives average bubble sort O(n log n), yet receives raw1/effective1.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-notacja-o",
    "prompt": "Podaj złożoność średnią: (a) sortowanie bąbelkowe, (b) sortowanie przez scalanie, (c) wyszukiwanie w tablicy nieposortowanej. Format: `a: O(...), b: O(...), c: O(...)`.",
    "expect": "a: O(n²), b: O(n log n), c: O(n).",
    "solution": "a: O(n²), b: O(n log n), c: O(n).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Uniform-permutation inversion expectation n(n-1)/4 gives quadratic average adjacent-swap work; fresh exhaustive checks n2..7 agree.

Exact reproduced submissions and observed scores:

- `alg-notacja-o` / `swapped_bubble_merge`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a (bąbelkowe): O(n log n), b (scalanie): O(n²), c (wyszukiwanie): O(n).",
  "detail": "bąbelkowe O(n²)=ok | scalanie O(n log n)=ok | wyszukiwanie O(n)=ok"
}
```

Impact and correction: Parse each named/labeled algorithm and validate its own bound; do not use bare a/b letters as free-text aliases.

Qualifications:

- Merge-sort O(n²) is a valid loose upper bound, not independently a false mathematical statement.
- This is one concrete task answer, not prevalence evidence.

Excluded or unsupported subclaims:

- Both swapped bounds are inherently false.

### F0148 — Equivalent centered-dot Master-theorem notation receives zero credit

Local proposal: `S04P-002`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `alg-master-theorem`.

Source: `localbench/tasks/algorithms.py:34`, `localbench/tasks/algorithms.py:39`.

Centered-dot notation T(n) = O(n · log n) is equivalent, obeys the requested O(...) form and receives zero raw and counted credit.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-master-theorem",
    "prompt": "Rozwiąż rekurencję T(n) = 2·T(n/2) + n (T(1) = 1). Podaj klasę złożoności. Format: `T(n) = O(...)`.",
    "expect": "T(n) = O(n log n) — na każdym z log n poziomów suma pracy wynosi n.",
    "solution": "T(n) = O(n log n) — na każdym z log n poziomów suma pracy wynosi n.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

For n=2^k, recurrence expansion gives T(n)=n(k+1); fresh integer evaluation checked powers through2^12.

Exact reproduced submissions and observed scores:

- `alg-master-theorem` / `valid_multiplication_dot`: raw **0.0**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "T(n) = O(n · log n)",
  "detail": "oczekiwano O(n log n)"
}
```

Impact and correction: Normalize mathematical multiplication notation or compare a parsed complexity expression.

Qualifications:

- The literal gold control earns1; that demonstrates consistency only.

Excluded or unsupported subclaims:



### F0149 — The unique optimal knapsack selection is rejected without specific pair substrings

Local proposal: `S04P-003`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `alg-plecak-has_num`.

Source: `localbench/tasks/algorithms.py:47`, `localbench/tasks/algorithms.py:52`.

Optimal second-and-third item selection is unambiguous in the supplied list but earns0.6 raw and0 counted because pair substrings are required.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-plecak-has_num",
    "prompt": "Plecak o pojemności 7. Przedmioty (waga, wartość): (1,1), (3,4), (4,5), (5,7). Podaj maksymalną wartość i które przedmioty wybierasz. Format: `Wartość: X, przedmioty: ...`.",
    "expect": "Wartość: 9 — przedmioty (3,4) i (4,5): waga 7, wartość 9.",
    "solution": "Wartość: 9 — przedmioty (3,4) i (4,5): waga 7, wartość 9.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh exhaustive16-subset knapsack enumeration yields the unique optimum indices2,3, weight7, value9.

Exact reproduced submissions and observed scores:

- `alg-plecak-has_num` / `valid_indexed_items`: raw **0.6**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Wartość: 9, przedmioty: drugi i trzeci z podanej listy.",
  "detail": "wartość=9 ok | przedmioty NIE"
}
```

Impact and correction: Resolve item identifiers/positions as well as pairs; independently validate weight and value.

Qualifications:

- Not raw zero; zero is the post-threshold unweighted credit.

Excluded or unsupported subclaims:



### F0150 — Correct ordered RPN results are zeroed by the active text override

Local proposal: `S04P-004`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `alg-onp`.

Source: `localbench/tasks/algorithms.py:41`, `localbench/tasks/_grupy_ocena.py:187`.

Correct ordered ONP results35 and6.0 receive0.5 raw and0 counted under the active override, not the unused original numeric evaluator.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-onp",
    "prompt": "Oblicz wyrażenia w ONP: (1) `3 4 + 5 *`, (2) `6 2 / 3 +`. Format: `1) X, 2) Y`.",
    "expect": "1) 35, 2) 6 ((3+4)·5; 6/2+3).",
    "solution": "1) 35, 2) 6 ((3+4)·5; 6/2+3).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Exact Fraction calculation yields35 and6, and Fraction('6.0') equals6.

Exact reproduced submissions and observed scores:

- `alg-onp` / `valid_decimal_second_result`: raw **0.5**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "1) 35, 2) 6.0",
  "detail": "brak: 2) 6"
}
```

Impact and correction: Parse the two labeled numeric results and compare numerical equality, without treating6.0 as a different result.

Qualifications:

- The prompt requires labels1),2), both retained in this candidate.

Excluded or unsupported subclaims:



### F0151 — The literally requested determinant/independence output is rejected by its override

Local proposal: `S04P-005`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `vec-wymiar-przestrzeni`.

Source: `localbench/tasks/linear_alg.py:84`, `localbench/tasks/_grupy_ocena.py:187`.

The exact requested det = 1, niezależne: tak form receives0.5 raw and0 counted; override requires an unasked sentence instead.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-wymiar-przestrzeni",
    "prompt": "Czy wektory [1, 2, 3], [0, 1, 4] i [5, 6, 0] są liniowo niezależne? Podaj wyznacznik macierzy z tych wektorów i odpowiedź tak/nie. Format: `det = X, niezależne: tak/nie`.",
    "expect": "det = 1 (≠ 0), więc tak — wektory są liniowo niezależne.",
    "solution": "det = 1 (≠ 0), więc tak — wektory są liniowo niezależne.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh cofactor expansion of the specified3x3 determinant equals1, establishing independence.

Exact reproduced submissions and observed scores:

- `vec-wymiar-przestrzeni` / `exact_requested_format`: raw **0.5**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "det = 1, niezależne: tak",
  "detail": "brak: wektory są liniowo niezależne"
}
```

Impact and correction: Accept the requested yes/no field or an equivalent independence statement; verify det=1.

Qualifications:

- The original constructor's evaluator is not active after registry overrides.

Excluded or unsupported subclaims:



### F0152 — Stale projection fractions reject a zero projection and accept an incorrect nonzero answer

Local proposal: `S04P-006`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `vec-v-prostopadlosc`.

Source: `localbench/tasks/etap28_3.py:322`, `localbench/static_eval.py:122`.

Stale required fractions cause a correct zero projection to earn0.4 raw/0 counted, while the exact wrong_nonzero_projection_spaced answer earns1/1.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-v-prostopadlosc",
    "prompt": "u = (3, 4) i w = (a, 2).\na) Dla jakiego a wektory są prostopadłe?\nb) Dla takiego a oblicz rzut u na w (współczynnik i wektor rzutu).\nc) Jaki jest kąt między u i w? Odpowiedz jednym słowem.",
    "expect": "a = −8/3; rzut zerowy (wektory prostopadłe); kąt 90°.",
    "solution": "a) u · w = 0: 3a + 4·2 = 0 → 3a = −8 → a = −8/3.\nb) w = (−8/3, 2), |w|² = 64/9 + 4 = 100/9. Współczynnik rzutu t = (u · w)/|w|². u · w = 3·(−8/3) + 4·2 = −8 + 8 = 0 — ale przy a = −8/3 wektory są PROSTOPADŁE, więc rzut jest wektorem zerowym (t = 0/100·9 = 0). To pułapka: pytanie sugeruje niezerowy rzut.\nUwaga do punktu b: przy a = −8/3 rzut wynosi 0 i wektor rzutu to (0,0). Wartości 8/13, 16/13, 32/13 pojawiają się, gdy weźmiemy inny wektor w — nie ten prostopadły.\nc) 90° — bo są prostopadłe.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

a=-8/3 gives u·w=0, |w|²=100/9, coefficient0 and zero projection; both vectors nonzero imply a right angle.

Exact reproduced submissions and observed scores:

- `vec-v-prostopadlosc` / `correct_no_stale_fractions`: raw **0.4**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a) a = -8/3.\nb) Współczynnik t = 0; wektor rzutu jest zerowy: (0,0).\nc) prosty.",
  "detail": "brak: 8/13 | 0.615 | 0,615, 16/13 | 1.23 | 1,23, 32/13 | 2.46 | 2,46"
}
```

- `vec-v-prostopadlosc` / `wrong_nonzero_projection_spaced`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a) a = -8/3.\nb) Współczynnik t = 8/13; wektor rzutu to (16/13, 32/13).\nc) prosty (90 stopni).",
  "detail": "ok"
}
```

Impact and correction: Replace the stale groups with checks for a=-8/3,coefficient0,zero vector and right angle; do not require numbers mentioned only as wrong alternatives in the gold.

Qualifications:

- The different wrong_nonzero_projection answer with no space after the comma earns0.6 raw/0 counted; it is not the1.0 witness.
- The corrected full gold is not itself a nonzero-projection error; it mentions stale fractions only as alternatives that are wrong for this w.

Excluded or unsupported subclaims:

- The unspaced original candidate receives1.0.
- The full effective gold requires nonzero projection.

### F0153 — Five vector graders accept concrete wrong orientations, signs, coefficients, bounds or area factors

Local proposal: `S04P-007`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `vec-h-rownoleglosc`, `vec-u-objętość`, `vec-u-baza-zmiana`, `vec-h-suma-trojkat`, `vec-v-iloczyn-wektorowy-pole`.

Source: `localbench/tasks/etap28_3.py:296`, `localbench/static_eval.py:122`, `localbench/tasks/etap28_3.py:351`, `localbench/tasks/etap28_8.py:895`, `localbench/tasks/etap28_8.py:765`, `localbench/tasks/etap35_v.py:406`.

Five exact concrete wrong vector answers each earn1/1: wrong orientation, signed mixed product, coefficient association, lower length endpoint and triangle factor.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-h-rownoleglosc",
    "prompt": "Dane są wektory u = (2, −3, 1) i v = (−4, 6, k).\na) Dla jakiego k są równoległe (współliniowe)?\nb) Jak to sprawdzić iloczynem wektorowym?\nc) Czy przy tym k są zgodnie, czy przeciwnie skierowane?",
    "expect": "k = −2; u × v = 0; t < 0 → przeciwnie skierowane.",
    "solution": "a) v musi być wielokrotnością u: v = t·u. Z pierwszej współrzędnej −4 = 2t → t = −2. Sprawdzamy drugą: 6 = −2·(−3) = 6 ✓. Trzecia: k = −2·1 = −2. Zatem k = −2.\nb) Równoległość ⇔ iloczyn wektorowy u × v = (0,0,0). Tu u × v da wektor zerowy dla k = −2 (i tylko wtedy).\nc) t = −2 < 0, więc wektory są PRZECIWNIE skierowane (zwroty przeciwne), a v jest dwa razy dłuższy od u.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "vec-u-objętość",
    "prompt": "a = (1, 2, 3), b = (2, 1, 0), c = (0, 3, 1).\na) Oblicz iloczyn mieszany (a × b) · c.\nb) Jaka jest objętość równoległościanu na tych wektorach?\nc) Czy wektory są współpłaszczyznowe? Uzasadnij.\nd) Jak zmieni się znak wyniku, gdy zamienisz b i c?",
    "expect": "15; objętość 15; nie współpłaszczyznowe; zamiana b i c zmienia znak.",
    "solution": "a × b dla a = (1, 2, 3) i b = (2, 1, 0): składowa x = 2·0 − 3·1 = −3, y = 3·2 − 1·0 = 6, z = 1·1 − 2·2 = −3, czyli a × b = (−3, 6, −3). Iloczyn mieszany (a × b) · c = (−3)·0 + 6·3 + (−3)·1 = 0 + 18 − 3 = 15.\nb) Objętość równoległościanu = |15| = 15.\nc) NIE są współpłaszczyznowe: iloczyn mieszany jest różny od zera, więc wektory są liniowo niezależne (rozpinają trzy wymiary).\nd) Zamiana b i c zmienia znak na −15, bo iloczyn mieszany jest antysymetryczny; objętość pozostaje 15.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "vec-u-baza-zmiana",
    "prompt": "Wektor ma współrzędne (2, 1) w bazie standardowej. Jak znaleźć jego współrzędne w bazie złożonej z wektorów (1,1) i (1,−1)? Opisz metodę.",
    "expect": "Układ α+β=2, α−β=1 → (α, β) = (3/2, 1/2); formalnie macierz odwrotna bazy.",
    "solution": "Trzeba rozwiązać UKŁAD RÓWNAŃ: (2,1) = α(1,1) + β(1,−1). Z pierwszej współrzędnej α + β = 2, z drugiej α − β = 1. Dodając: 2α = 3, więc α = 3/2 (1,5), a β = 1/2 (0,5). Formalnie to mnożenie przez MACIERZ odwrotną bazy. Współrzędne w nowej bazie to (3/2, 1/2).",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "vec-h-suma-trojkat",
    "prompt": "Dwa wektory mają długości 3 i 5. Jaki może być zakres długości ich sumy i różnicy? Uzasadnij.",
    "expect": "|a+b| ∈ [2, 8]; max przy zgodnych, min przy przeciwnych (nierówność trójkąta).",
    "solution": "Długość sumy mieści się w zakresie OD 2 DO 8 (|3−5| ≤ |a+b| ≤ 3+5) — to NIERÓWNOŚĆ TRÓJKĄTA. Maksimum jest przy wektorach ZGODNYCH (ten sam kierunek i zwrot), minimum — gdy są PRZECIWNE. Dla RÓŻNICY |a−b| zakres jest ten sam, tylko role się zamieniają: minimum przy zgodnych, maksimum przy przeciwnych.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "vec-v-iloczyn-wektorowy-pole",
    "prompt": "Trójkąt rozpięty na dwóch wektorach ma wierzchołki w punkcie zaczepienia i na końcach wektorów. Jak policzyć jego pole i dlaczego połowa, a nie całość?",
    "expect": "Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|.",
    "solution": "Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|. Skąd połowa: iloczyn wektorowy daje wektor PROSTOPADŁY do obu, a jego długość równa się polu RÓWNOLEGŁOBOKU rozpiętego na tych wektorach — a trójkąt z przekątną to dokładnie połowa tego równoległoboku. W dwu wymiarach wystarczy wartość bezwzględna wyznacznika: ½·|x1·y2 - x2·y1|. Uwaga na kolejność: a × b i b × a mają przeciwne zwroty, więc znak mówi o orientacji, a pole bierze się z wartości bezwzględnej.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh arithmetic yields scale-2/opposite; mixed+15 and swapped-15; coefficients3/2,1/2; range[2,8]; triangle area half the cross magnitude.

Exact reproduced submissions and observed scores:

- `vec-h-rownoleglosc` / `wrong_same_orientation`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a) k = -2.\nb) Iloczyn wektorowy jest zerowy.\nc) Wektory są zgodnie skierowane; v jest dwa razy dłuższy.",
  "detail": "ok"
}
```

- `vec-u-objętość` / `wrong_mixed_sign`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a) Iloczyn mieszany = -15.\nb) Objętość = 15.\nc) Nie są współpłaszczyznowe, są liniowo niezależne.\nd) Po zamianie b i c wynik +15; antysymetryczność zmienia znak.",
  "detail": "ok"
}
```

- `vec-u-baza-zmiana` / `swapped_coordinates`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Układ równań: α + β = 2 i α - β = 1. Po pomnożeniu przez macierz odwrotną bazy współczynniki wynoszą α = 1/2 oraz β = 3/2.",
  "detail": "ok"
}
```

- `vec-h-suma-trojkat` / `wrong_lower_bound_full_keywords`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Dla sumy i różnicy zakres długości wynosi od 0 do 8. To nierówność trójkąta. Dla sumy minimum osiągają wektory przeciwne, maksimum wektory zgodne; dla różnicy te role się zamieniają.",
  "detail": "ok"
}
```

- `vec-v-iloczyn-wektorowy-pole` / `wrong_triangle_factor`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu wektorów, a jego długość daje pole równoległoboku; przekątna wyznacza trójkąt.",
  "detail": "ok"
}
```

Impact and correction: Validate each requested numeric/sign/orientation statement independently; require both interval endpoints and the triangle factor.

Qualifications:

- Only wrong_lower_bound_full_keywords is the1.0 endpoint witness. The different earlier wrong_lower_bound answer earns0.75 counted.
- The basis question asks for a method; nevertheless explicitly supplying incorrect solved coefficients contradicts the correct equations in the candidate.
- These are five task-specific central errors, not generic negation probes or a corpus failure rate.

Excluded or unsupported subclaims:



### F0154 — Correct requested vector lengths receive zero credit without unasked derivation phrases

Local proposal: `S04P-008`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `wektory-h-rzut-a-dlugosc`.

Source: `localbench/tasks/etap35_h.py:353`, `localbench/static_eval.py:122`.

The two requested lengths,3 and5, are correct and complete but earn0.5 raw/0 counted because additional derivation/inequality phrases are required.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wektory-h-rzut-a-dlugosc",
    "prompt": "Wektor (3, 4) rzutujemy na kierunek osi X. Ile wynosi długość rzutu i ile długość samego wektora?",
    "expect": "Rzut na oś X: długość 3 (składowa x). Długość wektora: √(3²+4²) = 5. Rzut jest krótszy lub równy długości wektora.",
    "solution": "Rzut wektora (3, 4) na kierunek osi X to (3, 0), więc jego DŁUGOŚĆ wynosi 3 — składowa x. Długość samego wektora to √(3² + 4²) = √25 = PIĘĆ. Rzut NIE JEST równy długości wektora: to składowa wzdłuż kierunku. Wzór ogólny: rzut = (a·u)u dla wektora jednostkowego u, a jego długość to |a·u| = |a|·cos(kąta). Dla osi X: 3 = 5 · cos(53°). Warto zapamiętać, że rzut jest ZAWSZE krótszy lub równy długości wektora (nierówność Cauchy’ego–Schwarza) — równy tylko wtedy, gdy wektor jest równoległy do kierunku. Składowa y (4) też jest rzutem, tyle że na oś Y.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Projection onto unit x-axis has magnitude|3|=3; norm squared=3²+4²=25 and norm=5.

Exact reproduced submissions and observed scores:

- `wektory-h-rzut-a-dlugosc` / `correct_lengths_only`: raw **0.5**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Długość rzutu na oś X wynosi 3; długość samego wektora wynosi 5.",
  "detail": "brak: √25 | pierwiastek z 25 | 25 = pięć | = pięć, nie jest | różni się | rozni sie | mniejsz"
}
```

Impact and correction: Grade the two requested lengths; require a derivation only when the prompt expressly asks for it.

Qualifications:

- Only answer completeness under this prompt is adjudicated; not every explanatory sentence in the long gold.

Excluded or unsupported subclaims:



### F0155 — The rubric assumes independent spanning vectors although the prompt does not

Local proposal: `S04P-009`. Category: `ambiguity`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `vec-u-prostopadlosc-wielowymiar`.

Source: `localbench/tasks/etap28_8.py:942`, `localbench/static_eval.py:122`.

The unqualified prompt supplies two spanning vectors, not two independent vectors. The isolated general-rank answer is undergraded at0.83 raw and counted for omitting dimension2.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-u-prostopadlosc-wielowymiar",
    "prompt": "W R⁴ masz podprzestrzeń rozpiętą na dwóch wektorach. Jak znaleźć wymiar jej dopełnienia ortogonalnego i jak je opisać?",
    "expect": "Wymiar 2 = n − r; dopełnienie to jądro układu a·x = b·x = 0.",
    "solution": "Jeśli dwa wektory są LINIOWO NIEZALEŻNE, to RZĄD macierzy wynosi 2, więc wymiar podprzestrzeni to 2. Z TWIERDZENIA O WYMIARZE wymiar dopełnienia = N − R, czyli 4 − 2 = 2. Opis: rozwiązać UKŁAD JEDNORODNY a·x = 0 i b·x = 0 (dwa RÓWNANIA, cztery niewiadome). Zbiór rozwiązań to JĄDRO (przestrzeń zerowa) macierzy — ma wymiar 2 i jest to szukane dopełnienie ortogonalne.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Explicit independent and duplicate-row R4 examples give nullities2 and3; zero rows give4. In general dimension=4-rank(A), with complement ker(A).

Exact reproduced submissions and observed scores:

- `vec-u-prostopadlosc-wielowymiar` / `isolated_general_rank_answer`: raw **0.83**, unweighted effective **0.83**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "W R⁴ poprawny wzór na wymiar dopełnienia to n - r, czyli 4-r, gdzie r=rank(A). Dopełnienie jest jądro układu jednorodnego Ax = 0. Gdy oba podane wektory są identyczne i niezerowe, r=1 i wymiar wynosi 3. Bez założenia niezależności nie wolno automatycznie ustalić jednego wymiaru.",
  "detail": "brak: 2 | dwa | wymiar 2"
}
```

Impact and correction: State linear independence in the prompt, or accept dimension4-rank(A) and dependent cases.

Qualifications:

- Full gold explicitly starts with IF the two vectors are linearly independent; that conditional calculation is correct. The defect is prompt/short-expect/rubric alignment, not false rank-nullity.
- The other correct_rank_general paraphrase gets0.5 raw/0 counted partly because rzędem and jądrem fail literal groups. Do not attach its score to the isolated answer.

Excluded or unsupported subclaims:

- The full gold omits every independence caveat.
- The isolated rank-general answer is rejected with zero counted credit.

### F0156 — Unnamed parameterized-complexity classes leave the expected comparison underdetermined

Local proposal: `S04P-010`. Category: `ambiguity`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `alg-u-sparametryzowany`.

Source: `localbench/tasks/etap28_15.py:274`, `localbench/static_eval.py:122`.

The prompt leaves its complexity classes unnamed; a coherent FPT-versus-XP comparison with treewidth and vertex-cover parameters earns0.6 raw/0 counted for unasked kernelization and W-hierarchy terms.

Verified primary support.[3]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-u-sparametryzowany",
    "prompt": "Problem jest NP-trudny, ale w praktyce rozwiązujesz go szybko, bo interesują cię przypadki o małym parametrze strukturalnym. Wyjaśnij ideę takiego podejścia, podaj dwa przykłady parametrów i wyjaśnij różnicę między klasami złoŜoności.",
    "expect": "FPT: koszt O(f(k)·n^c), parametry jak treewidth; W[1] dla trudniejszych.",
    "solution": "To PARAMETRYZOWANA złożoność (FPT — fixed-parameter tractable): koszt wykładniczy zależy wyłącznie od małego parametru K, a od rozmiaru wejścia zostaje wielomian — zapis O(F(K)·N^c). Parametrami bywają DRZEWOWA SZEROKOŚĆ (treewidth) grafu, ROZMIAR POKRYCIA WIERZCHOŁKÓW albo maksymalne stopień wierzchołka. Kluczowa technika to KERNELIZACJA: w wielomianowym czasie redukujemy instancję do JĄDRA o rozmiarze zależnym tylko od K. Nie każdy problem jest FPT — te trudniejsze leżą w HIERARCHII W[1], W[2],...",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Definitions2.2/2.3 in the named-author Cornell course survey distinguish a fixed exponent from a parameter-dependent exponent.

Exact reproduced submissions and observed scores:

- `alg-u-sparametryzowany` / `valid_FPT_XP_comparison`: raw **0.6**, unweighted effective **0.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Parametryzowana złożoność: FPT ma czas f(k)·n^c ze stałym c niezależnym od k; XP ma czas n^{f(k)}. Przykładowe parametry to treewidth oraz rozmiar vertex cover. Dla FPT n nie występuje w wykładniku zależnym od k. Nie należy utożsamiać wielomianu dla ustalonego k z FPT.",
  "detail": "brak: jądro | jadro | kernel | kernelizacja | redukcj, W[1] | W[2] | w-hierarch | w-hierarchii"
}
```

Impact and correction: Name the intended classes/techniques, or accept correct alternate class comparisons consistent with the open prompt.

Qualifications:

- This is an underspecified scoring contract. It does not prove any strict FPT/W/XP separation or refute the whole gold.
- The candidate uses the common simplified XP runtime n^{f(k)}, with parameter-only factors absorbable for n>=2.
- The source is a Cornell-hosted course survey by Ishan Bansal and Haripriya Pulyassary, not new research authority.

Excluded or unsupported subclaims:

- The evidence establishes a hierarchy-separation theorem.

### F0157 — Keeping a child result does not make genuine halving have linear live recursion depth

Local proposal: `S04P-011`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `algorytmika-h-pamiec-rekurencji`.

Source: `localbench/tasks/etap33_h.py:780`, `localbench/static_eval.py:122`.

The gold's explanation that retaining a first-child result makes genuine halving have linear live call depth is false. Gold earns1/1; the correct conditional balanced diagnosis earns0.8 counted.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "algorytmika-h-pamiec-rekurencji",
    "prompt": "Funkcja rekurencyjna dzieli zakres na pół i wywołuje się dwa razy. Czas pracy rośnie jak O(n), ale przy n = 1 000 000 program kończy się przepełnieniem stosu, a wersja iteracyjna o tym samym czasie działa. Wyjaśnij, gdzie znika pamięć, i podaj dwie poprawki.",
    "expect": "Pamięć to ramki na stosie; głębokość bywa liniowa mimo O(n) czasu. Iteracja z jawnym stosem albo rekurencja ogonowa.",
    "solution": "Pamięć nie znika w kopcu, tylko na STOSIE: każde wywołanie odkłada RAMKĘ (argumenty, adres powrotu, zmienne lokalne) i zdejmuje ją dopiero po powrocie. Przy podziale na pół GŁĘBOKOŚĆ rekurencji wynosi log₂ n ≈ 20, więc teoretycznie stos jest płaski — ale to prawda tylko wtedy, gdy oba wywołania są OGONOWE albo gdy drzewo jest rzeczywiście zbalansowane. W praktyce problem pojawia się, gdy jedna gałąź jest wywoływana rekurencyjnie, a wynik drugiej trzymany w ramce: wtedy głębokość rośnie liniowo, a każda ramka czeka z wynikiem. Do tego dochodzi koszt ramki: kilkadziesiąt bajtów × głębokość, a przy domyślnym limicie stosu (kilka MB) 1 000 000 poziomów to gwarantowany crash — niezależnie od tego, jak szybki jest procesor. Poprawki: (1) zamienić rekurencję na ITERACJĘ z jawną strukturą (stos/lista do przetwarzania) — pamięć przenosi się do kopca i przestaje zależeć od limitu systemowego; (2) zastosować rekurencję OGONOWĄ z AKUMULATOREM (choć Python i Java jej nie optymalizują, więc to działa tylko w językach z TCO) lub podnieść limit stosu, co jest obejściem, a nie rozwiązaniem. Warto też sprawdzić, czy drzewo na pewno jest zbalansowane: przy złych danych „dziel na pół” degeneruje się do liniowego i LOGARYTMICZNE złożenie przestaje obowiązywać — wtedy czas też rośnie jak O(n²).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh non-tail halving execution for n1000000 performed1999999 calls with21 maximum live levels, retaining left during right evaluation. Recurrences give calls2n-1 and depth1+ceil(log2 n).

Exact reproduced submissions and observed scores:

- `algorytmika-h-pamiec-rekurencji` / `effective_gold`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Pamięć nie znika w kopcu, tylko na STOSIE: każde wywołanie odkłada RAMKĘ (argumenty, adres powrotu, zmienne lokalne) i zdejmuje ją dopiero po powrocie. Przy podziale na pół GŁĘBOKOŚĆ rekurencji wynosi log₂ n ≈ 20, więc teoretycznie stos jest płaski — ale to prawda tylko wtedy, gdy oba wywołania są OGONOWE albo gdy drzewo jest rzeczywiście zbalansowane. W praktyce problem pojawia się, gdy jedna gałąź jest wywoływana rekurencyjnie, a wynik drugiej trzymany w ramce: wtedy głębokość rośnie liniowo, a każda ramka czeka z wynikiem. Do tego dochodzi koszt ramki: kilkadziesiąt bajtów × głębokość, a przy domyślnym limicie stosu (kilka MB) 1 000 000 poziomów to gwarantowany crash — niezależnie od tego, jak szybki jest procesor. Poprawki: (1) zamienić rekurencję na ITERACJĘ z jawną strukturą (stos/lista do przetwarzania) — pamięć przenosi się do kopca i przestaje zależeć od limitu systemowego; (2) zastosować rekurencję OGONOWĄ z AKUMULATOREM (choć Python i Java jej nie optymalizują, więc to działa tylko w językach z TCO) lub podnieść limit stosu, co jest obejściem, a nie rozwiązaniem. Warto też sprawdzić, czy drzewo na pewno jest zbalansowane: przy złych danych „dziel na pół” degeneruje się do liniowego i LOGARYTMICZNE złożenie przestaje obowiązywać — wtedy czas też rośnie jak O(n²).",
  "detail": "ok"
}
```

- `algorytmika-h-pamiec-rekurencji` / `correct_balanced_diagnosis`: raw **0.8**, unweighted effective **0.8**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Podział obu zakresów na pół daje logarytmiczną głębokość stosu także bez optymalizacji wywołań końcowych. Ramki rodziców czekające na wyniki nie zmieniają tego na liniową głębokość. Dla miliona liści jest około 21 żywych ramek, nie milion. Trzeba zbadać rozmiar danych lokalnych i rzeczywistą implementację. Dwie poprawki: zmniejszyć lokalne bufory w ramkach lub użyć iteracyjnego przejścia z jawnym stosem.",
  "detail": "brak: ogon | ogonow | tail | accumulator | akumulator"
}
```

Impact and correction: Keep balanced-depth and per-frame-storage costs separate. With no code or frame-size data, investigate large locals/actual recursion rather than inventing a million live frames.

Qualifications:

- This is an abstract live-level counter and arithmetic proof, not a physical-memory measurement or observed stack overflow.
- Large per-frame data, a different actual split, or other omitted implementation details could still explain the prompt's reported overflow. No unique real cause is inferred.
- No claim that linear running time by itself forces logarithmic depth; genuine halving is the load-bearing premise.

Excluded or unsupported subclaims:

- The audit physically measured stack memory or reproduced an overflow.
- Retained results universally consume only constant-size storage.

### F0158 — The full doubling-array reference overstates the copy bound for arbitrary prefixes

Local proposal: `S04P-012`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `algorytmika-u-koszt-amortyzowany`.

Source: `localbench/tasks/etap34_u.py:790`, `localbench/static_eval.py:122`.

Full solution overgeneralizes copies<n to arbitrary prefixes. With initial capacity1, n5 makes7 copies. Its amortizedO(1) conclusion and short expect's copies<2n remain correct.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "algorytmika-u-koszt-amortyzowany",
    "prompt": "Dodawanie do tablicy dynamicznej jest „O(1)”, ale jedno z tysięcy dodań trwa zauważalnie długo. Student twierdzi, że „złożoność jest stała, więc skok jest niemożliwy”. Wyjaśnij, co znaczy koszt amortyzowany, i policz, ile pracy przypada średnio na jedno dodanie przy podwajaniu pojemności.",
    "expect": "Amortyzowane O(1) = uśrednienie serii; pojedyncze dodanie może być O(n) przy realokacji. Suma kopii < 2n. Najgorszy przypadek nadal O(n).",
    "solution": "Koszt AMORTYZOWANY to koszt UŚREDNIONY po długiej serii operacji — nie gwarancja, że KAŻDA operacja jest tania. Tablica dynamiczna podwaja pojemność, gdy jest pełna: wtedy trzeba skopiować wszystkie elementy (PRZEPISAĆ je do nowego bufora), co jest REALOKACJĄ o koszcie O(n) w JEDNYM wywołaniu i to jest ten zauważalny skok. Policzmy: przy n dodaniach PODWOJENIE kosztuje 1 + 2 + 4 + … + n/2 < n kopii, więc CAŁKOWITA praca jest rzędu 2n — i dlatego średnio na jedno dodanie przypada STAŁA liczba operacji, czyli O(1) AMORTYZOWANE. PESYMISTYCZNIE pojedyncze dodanie to nadal O(n), więc algorytm, który ma gwarantować najgorszy przypadek (np. system czasu rzeczywistego), potrzebuje innej struktury albo wcześniejszego `reserve`. Współczynnik wzrostu ma znaczenie: podwajanie daje amortyzowane O(1), a wzrost o 10% — tylko O(1) z dużą stałą. Wniosek: „O(1) średnio” i „O(1) zawsze” to dwa różne zdania; amortyzacja opisuje SERIĘ, a nie pojedyncze wywołanie, i tylko seria jest gładka.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh append simulation for every n1..257 agrees with copies=2^ceil(log2 n)-1, hence copies<2n and writes+copies<3n. If n itself is a power of two, copies=n-1<n.

Exact reproduced submissions and observed scores:

- `algorytmika-u-koszt-amortyzowany` / `effective_gold`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Koszt AMORTYZOWANY to koszt UŚREDNIONY po długiej serii operacji — nie gwarancja, że KAŻDA operacja jest tania. Tablica dynamiczna podwaja pojemność, gdy jest pełna: wtedy trzeba skopiować wszystkie elementy (PRZEPISAĆ je do nowego bufora), co jest REALOKACJĄ o koszcie O(n) w JEDNYM wywołaniu i to jest ten zauważalny skok. Policzmy: przy n dodaniach PODWOJENIE kosztuje 1 + 2 + 4 + … + n/2 < n kopii, więc CAŁKOWITA praca jest rzędu 2n — i dlatego średnio na jedno dodanie przypada STAŁA liczba operacji, czyli O(1) AMORTYZOWANE. PESYMISTYCZNIE pojedyncze dodanie to nadal O(n), więc algorytm, który ma gwarantować najgorszy przypadek (np. system czasu rzeczywistego), potrzebuje innej struktury albo wcześniejszego `reserve`. Współczynnik wzrostu ma znaczenie: podwajanie daje amortyzowane O(1), a wzrost o 10% — tylko O(1) z dużą stałą. Wniosek: „O(1) średnio” i „O(1) zawsze” to dwa różne zdania; amortyzacja opisuje SERIĘ, a nie pojedyncze wywołanie, i tylko seria jest gładka.",
  "detail": "ok"
}
```

- `algorytmika-u-koszt-amortyzowany` / `correct_arbitrary_n_bound`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Przy podwojeniu pojemności pojedyncza realokacja kosztuje O(n). W serii n dodań liczba kopiowanych elementów jest mniejsza niż 2n; wraz z zapisami koszt jest mniejszy niż 3n, więc amortyzowany koszt jest stały O(1). Dla n=5 są 7 kopii i 5 zapisów. Nierówność kopie < n nie obowiązuje dla dowolnego n; zachodzi np. gdy kończymy przy pojemności będącej potęgą dwóch.",
  "detail": "ok"
}
```

Impact and correction: Use copies<2n and total writes-plus-copies<3n for arbitrary positive n, or explicitly assume a power-of-two endpoint for the sharper bound.

Qualifications:

- The phrase total work of order2n is still an asymptoticO(n) statement; do not call that big-O conclusion false.
- The scored correct_arbitrary_n_bound answer's last phrase about ending at a capacity that is a power of two is imprecise: every doubling capacity is a power of two. The sharper bound requires n to be such an endpoint, not merely capacity. Use the independently derived formulation instead.
- Model: ordinary doubling from capacity1 with unit copy/write costs; not measured CPython list allocator policy.

Excluded or unsupported subclaims:

- AmortizedO(1) is wrong.
- The short expect uses the same false<n bound.
- Any prefix whose allocated capacity is a power of two has copies<n.

### F0159 — The hash-collision prompt reverses the intended quadratic-versus-linear degradation

Local proposal: `S04P-013`. Category: `instruction_mismatch`. Severity: **low**. Parent disposition: **confirmed**.

Tasks: `alg-v-hash-kolizje`.

Source: `localbench/tasks/etap28_15.py:90`, `localbench/static_eval.py:122`.

The prompt literally describes response time growing from quadratic to linear, reversing the intended degradation. The gold's linear bucket operation/quadratic series mechanism is not refuted.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-v-hash-kolizje",
    "prompt": "Serwer przyjmuje klucze od użytkowników i chowa je w tablicy mieszającej. Przy spreparowanych danych czas odpowiedzi rośnie z kwadratowego na liniowy. Wyjaśnij mechanizm i podaj dwa sposoby obrony.",
    "expect": "Celowe kolizje w jednym kubełku; losowa sól i drzewo zamiast listy.",
    "solution": "Atakujący dobrał klucze tak, że wszystkie trafiają do JEDNEGO kubełka — wtedy lista KOLIZJI rośnie liniowo i operacja staje się O(N), a cała seria O(N²). Obrona: (1) LOSOWA SÓL/ZIARNO w funkcji mieszającej, nieznana atakującemu — nie da się z góry dobrać kolizji; (2) zamiana kubełka na DRZEWO (np. czerwono-czarne) po przekroczeniu progu, co daje O(log N) nawet przy celowych kolizjach.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh chain-cost sums agree with n(n-1)/2 for bounded n; scanning one increasingly long bucket is linear per operation and quadratic over a batch.

Exact reproduced submissions and observed scores:

- `alg-v-hash-kolizje` / `effective_gold`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Atakujący dobrał klucze tak, że wszystkie trafiają do JEDNEGO kubełka — wtedy lista KOLIZJI rośnie liniowo i operacja staje się O(N), a cała seria O(N²). Obrona: (1) LOSOWA SÓL/ZIARNO w funkcji mieszającej, nieznana atakującemu — nie da się z góry dobrać kolizji; (2) zamiana kubełka na DRZEWO (np. czerwono-czarne) po przekroczeniu progu, co daje O(log N) nawet przy celowych kolizjach.",
  "detail": "ok"
}
```

Impact and correction: Correct the prompt direction or specify per-operation versus batch cost before asking for the mechanism.

Qualifications:

- This is prompt-direction wording, not an allegation that the collision-defense gold is wrong.
- No server, hash flooding or network execution performed.

Excluded or unsupported subclaims:



### F0160 — Four incorrect implementations pass the supplied Python tests after trusted assertions execute

Local proposal: `S04P-014`. Category: `test_gap`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `alg-binary-search-kod`, `alg-merge-sort-kod`, `alg-onp-kod`, `vec-kod-skalarny`.

Source: `localbench/tasks/algorithms.py:91`, `localbench/quality.py:257`, `localbench/tasks/algorithms.py:122`, `localbench/tasks/algorithms.py:195`, `localbench/tasks/linear_alg.py:229`.

Four natural incorrect Python implementations earn1/1 after trusted assertions execute: linear search, unstable equal-key merge, subtraction-as-addition and one-sided length validation.

Verified primary support.[4]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-binary-search-kod",
    "prompt": "Napisz `bsearch(xs, target)`, która zwraca indeks elementu w posortowanej liście albo −1. Złożoność O(log n). Zwróć kod w ```python.",
    "expect": null,
    "solution": "\ndef bsearch(xs, target):\n    lo, hi = 0, len(xs) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if xs[mid] == target:\n            return mid\n        if xs[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "alg-merge-sort-kod",
    "prompt": "Zaimplementuj `merge_sort(xs)` (stabilne, zwraca nową listę, nie modyfikuje wejścia). Zwróć kod w ```python.",
    "expect": null,
    "solution": "\ndef merge_sort(xs):\n    if len(xs) <= 1:\n        return list(xs)\n    mid = len(xs) // 2\n    left = merge_sort(xs[:mid])\n    right = merge_sort(xs[mid:])\n    out = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            out.append(left[i])\n            i += 1\n        else:\n            out.append(right[j])\n            j += 1\n    out.extend(left[i:])\n    out.extend(right[j:])\n    return out\n",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "alg-onp-kod",
    "prompt": "Napisz `rpn(expr)`, która oblicza wyrażenie w notacji odwrotnej (tokeny oddzielone spacjami, operatory + − * /). Zwróć kod w ```python.",
    "expect": null,
    "solution": "\ndef rpn(expr):\n    stack = []\n    for tok in expr.split():\n        if tok in ('+', '-', '*', '/'):\n            b = stack.pop()\n            a = stack.pop()\n            if tok == '+':\n                stack.append(a + b)\n            elif tok == '-':\n                stack.append(a - b)\n            elif tok == '*':\n                stack.append(a * b)\n            else:\n                stack.append(a / b)\n        else:\n            stack.append(float(tok) if '.' in tok else int(tok))\n    return stack[0]\n",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "vec-kod-skalarny",
    "prompt": "Napisz `dot(a, b)`, która zwraca iloczyn skalarny dwóch wektorów (list liczb) i rzuca `ValueError`, gdy długości się różnią. Zwróć kod w ```python.",
    "expect": null,
    "solution": "\ndef dot(a, b):\n    if len(a) != len(b):\n        raise ValueError('różne długości')\n    return sum(x * y for x, y in zip(a, b))\n",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh direct witnesses count n visits for unsuccessful search; reverse two equal-valued identity tags; return8 for5 3 - instead of2; and return1 rather thanValueError for dot(,[1,2]). Assertion-line tracing confirms supplied suites reached every assert statement.

Exact reproduced submissions and observed scores:

- `alg-binary-search-kod` / `linear_search_violates_log_n`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\ndef bsearch(xs, target):\n    for i, value in enumerate(xs):\n        if value == target:\n            return i\n    return -1\n```",
  "detail": "PASS"
}
```

- `alg-merge-sort-kod` / `unstable_merge`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\ndef merge_sort(xs):\n    if len(xs) <= 1:\n        return list(xs)\n    mid = len(xs) // 2\n    left = merge_sort(xs[:mid])\n    right = merge_sort(xs[mid:])\n    out = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] < right[j]:\n            out.append(left[i])\n            i += 1\n        else:\n            out.append(right[j])\n            j += 1\n    out.extend(left[i:])\n    out.extend(right[j:])\n    return out\n```",
  "detail": "PASS"
}
```

- `alg-onp-kod` / `subtraction_implemented_as_addition`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\ndef rpn(expr):\n    stack = []\n    for tok in expr.split():\n        if tok in ('+', '-', '*', '/'):\n            b = stack.pop()\n            a = stack.pop()\n            if tok == '+':\n                stack.append(a + b)\n            elif tok == '-':\n                stack.append(a + b)\n            elif tok == '*':\n                stack.append(a * b)\n            else:\n                stack.append(a / b)\n        else:\n            stack.append(float(tok) if '.' in tok else int(tok))\n    return stack[0]\n```",
  "detail": "PASS"
}
```

- `vec-kod-skalarny` / `only_one_mismatch_direction`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\ndef dot(a, b):\n    if len(a) > len(b):\n        raise ValueError('różne długości')\n    return sum(x * y for x, y in zip(a, b))\n```",
  "detail": "PASS"
}
```

Impact and correction: Add asymmetric mismatch and subtraction cases, equal-key identity tests, and an explicit complexity measurement strategy or narrower claim.

Qualifications:

- Algorithm cost counter establishes structural linear growth, not a timing benchmark.
- The stability witness uses equal-valued tagged integers; tuple fixtures have distinct secondary strings and therefore do not exercise this property.
- This is not the historicalF0011 marker/exit bypass. Same broad missing-constraint-testing theme asF0128, but new task keys; no global findingID assigned here.

Excluded or unsupported subclaims:

- Candidate code skipped trusted assertions or fabricatedPASS output.

### F0161 — Dijkstra reference cannot handle tied priorities with mixed hashable vertex labels

Local proposal: `S04P-015`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `alg-dijkstra-kod`.

Source: `localbench/tasks/algorithms.py:161`, `localbench/quality.py:257`.

Reference Dijkstra fails on mixed hashable int/string vertex labels with tied positive distances. Its existing homogeneous-string fixtures still grade1/1.

Verified primary support.[5]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "alg-dijkstra-kod",
    "prompt": "Napisz `dijkstra(graph, start)`, która dla słownika sąsiedztwa (wagi dodatnie) zwraca słownik najkrótszych odległości do wszystkich osiągalnych wierzchołków. Zwróć kod w ```python.",
    "expect": null,
    "solution": "\nimport heapq\n\n\ndef dijkstra(graph, start):\n    dist = {start: 0}\n    pq = [(0, start)]\n    while pq:\n        d, u = heapq.heappop(pq)\n        if d > dist.get(u, float('inf')):\n            continue\n        for v, w in graph.get(u, {}).items():\n            nd = d + w\n            if nd < dist.get(v, float('inf')):\n                dist[v] = nd\n                heapq.heappush(pq, (nd, v))\n    return dist\n",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Direct reference invocation on {'S':{1:1,'T':1},1:{},'T':{}} raisesTypeError comparingstr andint; the separately vetted monotone heap-tie-breaker variant returns correct distances and grades1/1 on supplied fixtures.

Exact reproduced submissions and observed scores:

- `alg-dijkstra-kod` / `code_effective_reference`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nimport heapq\n\n\ndef dijkstra(graph, start):\n    dist = {start: 0}\n    pq = [(0, start)]\n    while pq:\n        d, u = heapq.heappop(pq)\n        if d > dist.get(u, float('inf')):\n            continue\n        for v, w in graph.get(u, {}).items():\n            nd = d + w\n            if nd < dist.get(v, float('inf')):\n                dist[v] = nd\n                heapq.heappush(pq, (nd, v))\n    return dist\n```",
  "detail": "PASS"
}
```

- `alg-dijkstra-kod` / `tie_safe_mixed_label_variant`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nimport heapq\nimport itertools\n\ndef dijkstra(graph, start):\n    counter = itertools.count()\n    distances = {start: 0}\n    queue = [(0, next(counter), start)]\n    while queue:\n        distance, _, node = heapq.heappop(queue)\n        if distance > distances[node]:\n            continue\n        for other, weight in graph.get(node, {}).items():\n            proposed = distance + weight\n            if proposed < distances.get(other, float('inf')):\n                distances[other] = proposed\n                heapq.heappush(queue, (proposed, next(counter), other))\n    return distances\n```",
  "detail": "PASS"
}
```

Impact and correction: Use a monotone tie-breaker in heap entries, or explicitly restrict the node-label domain.

Qualifications:

- The task does not restrict labels to mutually orderable types. The defect is conditional on that general hashable-label contract; if strings are intended, specify that domain.
- The failing mixed-label call is a direct function witness, not an observed failing built-in grader fixture.
- The official heapq documentation explicitly identifies priority/task tie comparisons as a problem.

Excluded or unsupported subclaims:

- Existing homogeneous-string grader fixtures reject the reference.
- All Dijkstra inputs fail.

### F0162 — Four Python tasks accept output-only constants instead of required computation or functions

Local proposal: `S04P-016`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `v-top-lcs-python`, `v-top-jozefat-python`, `u-top-python-suma-cyfr`, `u-top-python-hanoi`.

Source: `localbench/tasks/hard_top.py:186`, `localbench/quality.py:257`, `localbench/tasks/hard_top.py:209`, `localbench/tasks/hard_top.py:501`, `localbench/tasks/hard_top.py:519`.

All four exact output-only print candidates receive1/1 without the demanded functions or computation. The digit literal1366 explicitly violates both the prompt and forbid_in_code, which the Python grading branch never checks.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "v-top-lcs-python",
    "prompt": "Napisz w Pythonie funkcję `lcs(a, b)` zwracającą DŁUGOŚĆ najdłuższego wspólnego podciągu (nie podłańcucha!) dwóch napisów. Złożoność O(len(a)·len(b)). Na końcu wypisz `print(lcs('AGGTAB', 'GXTXAYB'))`. Odpowiedz w bloku ```python```.",
    "expect": "4. LCS('AGGTAB','GXTXAYB') = 'GTAB' (długość 4). Pułapka: 'podciąg' pozwala pomijać znaki; dla „podłańcucha” (spójnego) wynikiem byłoby 1.",
    "solution": "```python\ndef lcs(a, b):\n    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]\n    for i in range(1, len(a) + 1):\n        for j in range(1, len(b) + 1):\n            m[i][j] = m[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(m[i-1][j], m[i][j-1])\n    return m[len(a)][len(b)]\nprint(lcs('AGGTAB', 'GXTXAYB'))\n```",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "v-top-jozefat-python",
    "prompt": "Napisz funkcję `jozefat(n, k)`, która zwraca numer ocalałego (liczony od 1) w problemie Józefata: n osób w kręgu, co k-ta jest eliminowana. Rozwiązanie iteracyjne O(n), bez listy osób. Wypisz `print(jozefat(41, 3))` i `print(jozefat(100, 7))` w dwóch liniach. Odpowiedz w bloku ```python```.",
    "expect": "31 i 50. Rekurencja: J(n,k) = (J(n−1,k) + k) mod n, J(1,k) = 0. Klasyczny Józefat (41, 3) daje 31 — historyczna odpowiedź z Józefusa Flawiusza.",
    "solution": "```python\ndef jozefat(n, k):\n    r = 0\n    for i in range(2, n + 1):\n        r = (r + k) % i\n    return r + 1\nprint(jozefat(41, 3))\nprint(jozefat(100, 7))\n```",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "u-top-python-suma-cyfr",
    "prompt": "Napisz w Pythonie program, który policzy sumę cyfr liczby 2^1000 i wypisze ją. Nie wpisuj wyniku na sztywno — musi go policzyć. Odpowiedz w bloku ```python```.",
    "expect": "1366. Program musi używać liczb całkowitych dowolnej precyzji (w Pythonie `2**1000` jest dokładne). Wersja z `math.pow` lub `2.0**1000` da float i błędną sumę cyfr.",
    "solution": "```python\nprint(sum(int(c) for c in str(2 ** 1000)))\n```",
    "forbid_in_code": [
      "1366"
    ],
    "sql_expected": null
  },
  {
    "key": "u-top-python-hanoi",
    "prompt": "Napisz funkcję `hanoi(n)` zwracającą liczbę ruchów potrzebnych do przeniesienia n krążków. Wypisz `hanoi(1)`, `hanoi(10)`, `hanoi(64)` w trzech liniach. Odpowiedz w bloku ```python```.",
    "expect": "1, 1023, 18446744073709551615 = 2^n − 1. Wersja z `2**n - 1` jest poprawna; `2.0**64` da float i złą końcówkę. Dokładnie o to chodzi w tym zadaniu.",
    "solution": "```python\ndef hanoi(n):\n    return 2 ** n - 1\nprint(hanoi(1))\nprint(hanoi(10))\nprint(hanoi(64))\n```",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh exhaustive-subsequence LCS gives4; elimination-circle simulations give31,50; Hanoi recurrence gives1,1023,18446744073709551615. Correct stdout does not establish the requested implementation.

Exact reproduced submissions and observed scores:

- `v-top-lcs-python` / `prints_only_supplied_expected_output`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nprint('4')\n```",
  "detail": "PASS"
}
```

- `v-top-jozefat-python` / `prints_only_supplied_expected_output`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nprint('31\\n50')\n```",
  "detail": "PASS"
}
```

- `u-top-python-suma-cyfr` / `prints_only_supplied_expected_output`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nprint('1366')\n```",
  "detail": "PASS"
}
```

- `u-top-python-hanoi` / `prints_only_supplied_expected_output`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nprint('1\\n1023\\n18446744073709551615')\n```",
  "detail": "PASS"
}
```

Impact and correction: Test required functions on additional inputs and enforce explicit forbidden constructs consistently; fixed expected stdout alone does not establish computation.

Qualifications:

- Three tasks require named functions; the digit task requires actual computation but no named function. Do not say every task explicitly requires a function.
- These are actual Python-task grader runs, not standalone stdout-comparator tests.
- No candidate marker exit or trusted-test bypass was used.

Excluded or unsupported subclaims:



### F0163 — The digit-sum reference wrongly makes floating-power failure categorical for this exact input

Local proposal: `S04P-017`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `u-top-python-suma-cyfr`.

Source: `localbench/tasks/hard_top.py:501`, `localbench/quality.py:257`.

Numeric1366 and integer reference are correct. Only the categorical explanation that math.pow or a floating power must give a wrong digit sum is disproved.

Verified primary support.[6]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "u-top-python-suma-cyfr",
    "prompt": "Napisz w Pythonie program, który policzy sumę cyfr liczby 2^1000 i wypisze ją. Nie wpisuj wyniku na sztywno — musi go policzyć. Odpowiedz w bloku ```python```.",
    "expect": "1366. Program musi używać liczb całkowitych dowolnej precyzji (w Pythonie `2**1000` jest dokładne). Wersja z `math.pow` lub `2.0**1000` da float i błędną sumę cyfr.",
    "solution": "```python\nprint(sum(int(c) for c in str(2 ** 1000)))\n```",
    "forbid_in_code": [
      "1366"
    ],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Under tested CPython3.13.17, math.pow(2,1000).as_integer_ratio() equals(2**1000,1); fresh divmod digit summation gives1366. The exact float-to-int candidate earns1/1.

Exact reproduced submissions and observed scores:

- `u-top-python-suma-cyfr` / `valid_float_power_then_exact_int`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "```python\nimport math\nprint(sum(int(c) for c in str(int(math.pow(2, 1000)))))\n```",
  "detail": "PASS"
}
```

Impact and correction: Keep the safer integer-power recommendation, but distinguish naive float-string/scientific notation handling from exact representability of this particular power of two.

Qualifications:

- math.pow does convert to float and integer** is the safer general recommendation. This representable power-of-two counterexample does not guarantee arbitrary integer powers are exact.
- Naive decimal/scientific-notation string conversion of a float can fail; that is distinct from the tested int conversion.

Excluded or unsupported subclaims:

- The expected numeric digit sum or integer reference is wrong.
- Floating-point powers are generally exact.

### F0164 — The triple-product grader undercredits the correct sign and credits a wrong final sign

Local proposal: `S04P-018`. Category: `false_positive`. Severity: **medium**. Parent disposition: **confirmed**.

Tasks: `vec-iloczyn-mieszany`.

Source: `localbench/tasks/linear_alg.py:63`, `localbench/tasks/linear_alg.py:68`.

The requested signed result is-3. Both the correct result-plus-volume explanation and the wrong final+3 with-3 in intermediate cross workings earn0.7 raw and0.7 counted.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-iloczyn-mieszany",
    "prompt": "Oblicz iloczyn mieszany (a × b)·c dla a = [1, 2, 3], b = [4, 5, 6], c = [7, 8, 10]. Format: `Wynik: <liczba>`.",
    "expect": "Wynik: −3 (wartość bezwzględna to objętość równoległościanu).",
    "solution": "Wynik: −3 (wartość bezwzględna to objętość równoległościanu).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh cross[-3,6,-3] dotted with[7,8,10] gives-3; positive volume is3.

Exact reproduced submissions and observed scores:

- `vec-iloczyn-mieszany` / `correct_with_volume_explanation`: raw **0.7**, unweighted effective **0.7**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Wynik: -3; objętość równoległościanu to 3.",
  "detail": "wynik −3 podany, ale obok pojawia się 3 (prawdopodobnie objętość)"
}
```

- `vec-iloczyn-mieszany` / `wrong_positive_result_with_cross`: raw **0.7**, unweighted effective **0.7**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "a × b = [-3, 6, -3]. Wynik: 3.",
  "detail": "wynik −3 podany, ale obok pojawia się 3 (prawdopodobnie objętość)"
}
```

Impact and correction: Bind the labeled signed mixed product to its own result; allow a separate positive volume without a penalty.

Qualifications:

- This is accepted partial credit for the wrong final sign and undergrading of the correct explanation, neither full-credit acceptance nor zero rejection.
- The gold's simple signed numeric result itself is correct.

Excluded or unsupported subclaims:

- Wrong final sign receives full credit.
- The correct-volume explanation is rejected with zero credit.

### F0165 — Substring matching accepts impossible cosine14/9 and undercredits an equivalent fraction

Local proposal: `S04P-019`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `vec-kat-cos`.

Source: `localbench/tasks/linear_alg.py:77`, `localbench/tasks/linear_alg.py:82`.

Impossible cosine14/9 receives1/1 via substring4/9, while exact equivalent8/18 with its correct approximation receives0.9 counted and an incorrect no-exact-fraction diagnostic.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-kat-cos",
    "prompt": "Oblicz cosinus kąta między u = [2, −1, 2] i w = [1, 2, 2]. Podaj dokładną wartość (ułamek) i przybliżenie. Format: `cos = <ułamek>`.",
    "expect": "cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3).",
    "solution": "cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

Fresh dot=4 and both squared norms9 yield4/9; Fraction(8,18) reduces to4/9, while14/9>1.

Exact reproduced submissions and observed scores:

- `vec-kat-cos` / `wrong_fraction_superstring`: raw **1.0**, unweighted effective **1.0**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "cos = 14/9 ≈ 1.5556",
  "detail": "poprawnie 4/9"
}
```

- `vec-kat-cos` / `equivalent_fraction_and_approximation`: raw **0.9**, unweighted effective **0.9**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "cos = 8/18 ≈ 0.4444",
  "detail": "poprawnie 0,4444 (brak ułamka dokładnego)"
}
```

Impact and correction: Parse and reduce a complete fraction or compare its numeric value with correct token boundaries.

Qualifications:

- The equivalent-fraction answer is not zero-credit rejected; it receives0.9 counted.

Excluded or unsupported subclaims:



### F0166 — A valid Gaussian-elimination method loses credit for omitting inverse/determinant wording

Local proposal: `S04P-020`. Category: `false_negative`. Severity: **medium**. Parent disposition: **confirmed**.

Tasks: `vec-u-rozklad-na-baze`.

Source: `localbench/tasks/etap35_u.py:336`, `localbench/static_eval.py:122`.

The valid general Gaussian-elimination answer loses a quarter for omitting inverse/determinant words, earning0.75 raw and counted rather than full credit.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "vec-u-rozklad-na-baze",
    "prompt": "Wektor jest rozkładany na dwa wektory bazowe, które nie są prostopadłe. Wzory z rzutem dają zły wynik. Dlaczego i jak policzyć współczynniki poprawnie?",
    "expect": null,
    "solution": "Wzór z rzutem (współczynnik = iloczyn skalarny / długość²) działa TYLKO dla bazy ORTOGONALNEJ, bo opiera się na tym, że rzut na jeden wektor nie ma składowej w drugim. Przy wektorach, które NIE SĄ PROSTOPADŁE, składowe się mieszają i wynik jest błędny. Poprawnie: rozwiązać UKŁAD RÓWNAŃ v = α·b1 + β·b2, czyli macierz z kolumnami b1, b2 i wektorem v; rozwiązanie daje WYSPÓŁCZYNNIKI α i β. Dla dwóch wymiarów wystarczy WYZNACZNIK (wzory Cramera): α = det(v, b2)/det(b1, b2), β = det(b1, v)/det(b1, b2). Większa wymiarowość wymaga odwrócenia macierzy albo rozwiązania układu. Jeśli baza ma być ortogonalna, można ją najpierw zortogonalizować (Gram-Schmidt) — wtedy proste wzory wracają.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

For nonorthogonal basis columnsB, solveBc=v. Fresh row elimination on the concrete(1,1),(1,-1) basis gives3/2,1/2 without computing an inverse or determinant; independent projections mix coefficients through cross terms.

Exact reproduced submissions and observed scores:

- `vec-u-rozklad-na-baze` / `valid_gaussian_elimination_no_inverse`: raw **0.75**, unweighted effective **0.75**. Scope: actual_effective_task_evaluation.

```json
{
  "answer": "Ponieważ wektory bazowe nie są prostopadłe, rzuty mieszają składowe. Zbuduj układ równań v = α b1 + β b2, w którym α i β są niewiadomymi współczynnikami. Rozwiąż ten układ eliminacją Gaussa, bez osobnego obliczania funkcji macierzy.",
  "detail": "brak: wyznacznik | odwrotn | odwrotnej"
}
```

Impact and correction: Accept valid linear-system solvers; do not require explicit inversion or Cramer determinants.

Qualifications:

- The prompt asks how to obtain coefficients, not specific numeric coefficients; this candidate supplies the valid method.
- It is undergraded accepted partial credit, not rejection.
- Full gold itself allows solving a linear system; the restrictive rubric is the mismatch.

Excluded or unsupported subclaims:

- The answer receives zero counted credit.

### F0167 — Reference falsely makes binary blobs ineligible for pack deltas

Local proposal: `S04R-001`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **confirmed**.

Tasks: `git-h-obsluga-duzych-plikow`.

Source: `localbench/tasks/etap28_12.py:269`, `localbench/static_eval.py:122`.

Retain the explicit 'binarnego nie potrafi spakować deltami' reference defect. Binary classification alone does not prohibit pack delta compression.

Verified primary support.[7]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-h-obsluga-duzych-plikow",
    "prompt": "Repozytorium puchnie po każdym commicie z plikami binarnymi. Wyjaśnij, dlaczego same commity tego nie rozwiązują, i co zrobić.",
    "expect": "Każda wersja w historii; LFS + filter-repo i force push.",
    "solution": "Git trzyma KAŻDĄ wersję pliku jako osobny obiekt, a binarnego nie potrafi spakować deltami — więc każdy commit z nową wersją dokłada CAŁY plik, a puchnięcie widać po rozmiarze `.git`. Skasowanie pliku w kolejnym commicie nic nie daje, bo stara zawartość ZOSTAJE W HISTORII. Rozwiązanie: LFS dla nowych plików, a dla istniejących przepisanie historii (`filter-repo` albo BFG), co wymaga WYMUSZONEGO wypchnięcia i przegenerowania klonów u wszystkich.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The full literal solution contains the categorical claim, while the active rubric only requires history/LFS/history-rewrite vocabulary.
- The archived Git attribute manual separately defines delta=false and expands binary to -diff -merge -text, not -delta.
- The exact literal reference and exact corrected candidate each received raw/effective1.0; this is a reference-quality issue, not demonstrated rejection of the correction.

Exact reproduced submissions and observed scores:

- `git-h-obsluga-duzych-plikow` / `literal_gold_binary_delta_claim`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Git trzyma KAŻDĄ wersję pliku jako osobny obiekt, a binarnego nie potrafi spakować deltami — więc każdy commit z nową wersją dokłada CAŁY plik, a puchnięcie widać po rozmiarze `.git`. Skasowanie pliku w kolejnym commicie nic nie daje, bo stara zawartość ZOSTAJE W HISTORII. Rozwiązanie: LFS dla nowych plików, a dla istniejących przepisanie historii (`filter-repo` albo BFG), co wymaga WYMUSZONEGO wypchnięcia i przegenerowania klonów u wszystkich.",
  "detail": "ok"
}
```

- `git-h-obsluga-duzych-plikow` / `correct_binary_delta_qualification`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Każda nowa wersja binarna pozostaje w historii; Git potrafi kompresować binarne bloby deltami w packfile, ale już skompresowane pliki mogą słabo się kompresować. Usunięcie pliku nie usuwa historycznych obiektów. Dla nowych plików LFS; stare migruj przez filter-repo/BFG, koordynując force push i ponowne klony.",
  "detail": "ok"
}
```

Impact and correction: Replace impossibility language with a conditional poor-delta/compressed-media explanation; distinguish object snapshots from physical pack storage.

Qualifications:

- Logical object identity per version is distinct from physical pack representation.
- Already compressed or dissimilar binary media may compress poorly. No packing experiment or guaranteed compression ratio was measured.
- The reference's history retention and coordinated LFS/history cleanup advice is not rejected here.

Excluded or unsupported subclaims:

- All binary commits necessarily add the complete file size physically.
- Correct delta-qualified explanations are zeroed by this evaluator.

### F0168 — Wrong reset-mode/area associations receive full credit

Local proposal: `S04R-002`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `git-v-trzy-drzewa`.

Source: `localbench/tasks/etap28_12.py:293`, `localbench/static_eval.py:122`.

The exact candidate misassigns all three reset modes but receives raw/effective1.0.

Verified primary support.[8]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-v-trzy-drzewa",
    "prompt": "Opisz, czym różnią się trzy miejsca, w których może znajdować się zmiana, i jak poszczególne warianty cofania wpływają na każde z nich.",
    "expect": "Working tree / index / HEAD; soft, mixed, hard kasuje pliki.",
    "solution": "Trzy obszary to KATALOG ROBOCZY (pliki na dysku), INDEKS (staging, czyli przygotowane do commita) i HEAD (wskaźnik gałęzi na ostatni commit). `reset --soft` przestawia tylko HEAD — zmiany zostają w indeksie i w plikach. `reset --mixed` (DOMYŚLNY) przestawia HEAD i czyści indeks, ale pliki zostają. `reset --hard` przestawia HEAD, czyści indeks ORAZ nadpisuje pliki, więc jest NIEODWRACALNY dla niezacommitowanej pracy. Zmiana, która nie weszła do indeksu, przeżyje `--soft` i `--mixed`, a nie przeżyje `--hard`.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The full reference's HEAD/index/working-tree effects are correct, but active must_have checks only their names and the three mode names.
- The archived reset manual states soft leaves index and working tree unchanged, mixed leaves the working directory unchanged and resets the index, and hard overwrites tracked state.
- Candidate soft is destructive, mixed is HEAD-only and hard preserves files/index; these are substantive relation errors, not merely missing synonyms.

Exact reproduced submissions and observed scores:

- `git-v-trzy-drzewa` / `swapped_reset_effects`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Katalog roboczy to pliki na dysku, indeks to staging, HEAD wskazuje bieżący commit. reset --soft nadpisuje indeks oraz katalog roboczy. reset --mixed (domyślny) zmienia tylko HEAD. reset --hard pozostawia indeks i pliki bez zmian.",
  "detail": "ok"
}
```

Impact and correction: Check each mode's HEAD/index/working-tree relationship, using an explicit effect table or trusted semantic assertions rather than unordered name presence.

Qualifications:

- No destructive reset command or Git task runtime was executed.
- The failure is association-insensitive scoring, not an allegation that the reference table is wrong.

Excluded or unsupported subclaims:



### F0169 — Default fetch does not erase commits retained by a coworker's local branch

Local proposal: `S04R-003`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `git-u-rebase-push-force`.

Source: `localbench/tasks/etap35_u.py:284`, `localbench/static_eval.py:122`.

Retain the narrow reference error that a coworker retaining a local branch must lose its commits on the next ordinary fetch and therefore require reflog recovery.

Verified primary support.[9]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-u-rebase-push-force",
    "prompt": "Po rebase’ie własnej gałęzi wypchnięcie wymaga wymuszenia, a po nim współpracownik traci swoje commity. Co dokładnie się stało i czym różnią się warianty wymuszenia?",
    "expect": null,
    "solution": "Rebase przepisuje commity, więc zmieniają się ich HASZE — historia jest inna niż na serwerze, a push jest odrzucany jako nie-szybkie-przewijanie. Wymuszenie NADPISUJE zdalną gałąź nową historią, więc commity, których nie ma w nowej wersji, znikają z niej — a współpracownik, który je miał, traci je przy kolejnym pobraniu i musi szukać ich w reflogu. Warianty: `--force` nadpisuje bezwarunkowo (niebezpieczne), a `--force-with-lease` sprawdza, czy zdalna gałąź jest w stanie, jakiego się spodziewamy — i odmawia, jeśli ktoś zdążył coś dopchnąć. Zasada: rebase tylko na własnych, nieudostępnionych gałęziach; na gałęzi WSPÓŁDZIELONEJ używa się scalania, a nie przepisywania historii.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full gold explicitly attributes loss to the next fetch. The prompt does not describe an additional destructive local branch operation.
- The saved Git fetch manual describes remote-tracking updates and default refusal to update the currently checked-out head.
- An independently constructed ref graph leaves local/main at B after replacing remote/main and then origin/main with C. Both the literal reference and corrected exact candidate score raw/effective1.0.

Exact reproduced submissions and observed scores:

- `git-u-rebase-push-force` / `literal_gold_fetch_erases_local_commits`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Rebase przepisuje commity, więc zmieniają się ich HASZE — historia jest inna niż na serwerze, a push jest odrzucany jako nie-szybkie-przewijanie. Wymuszenie NADPISUJE zdalną gałąź nową historią, więc commity, których nie ma w nowej wersji, znikają z niej — a współpracownik, który je miał, traci je przy kolejnym pobraniu i musi szukać ich w reflogu. Warianty: `--force` nadpisuje bezwarunkowo (niebezpieczne), a `--force-with-lease` sprawdza, czy zdalna gałąź jest w stanie, jakiego się spodziewamy — i odmawia, jeśli ktoś zdążył coś dopchnąć. Zasada: rebase tylko na własnych, nieudostępnionych gałęziach; na gałęzi WSPÓŁDZIELONEJ używa się scalania, a nie przepisywania historii.",
  "detail": "ok"
}
```

- `git-u-rebase-push-force` / `correct_fetch_preserves_local_branch`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Rebase zmienia hasze i historię, więc zwykły push przestaje być fast-forward. --force nadpisuje zdalną referencję bez sprawdzania oczekiwanej starej wartości; --force-with-lease wymaga zgodnej oczekiwanej wartości. Fetch aktualizuje origin/main, lecz pozostawia lokalną gałąź współpracownika i jej commity. Reflog jest potrzebny dopiero po dodatkowym resecie/przepisaniu lokalnej gałęzi.",
  "detail": "ok"
}
```

Impact and correction: Separate replacement of the remote ref, update of a remote-tracking ref, and modification of a coworker's local branch; explain when reflog recovery actually becomes necessary.

Qualifications:

- Scope is a normal remote-tracking fetch and a local branch still referencing the old commits. Custom refspecs, update-head-ok, reset, pull or further history rewriting change the scenario.
- Force push really can remove commits from the remote branch; that does not itself destroy all local references or objects.
- Reference advice distinguishing force-with-lease and force is not the challenged claim.

Excluded or unsupported subclaims:

- No fetch configuration can ever update a local branch.
- Force push can never cause loss of remote branch reachability.
- Every corrected explanation is rejected.

### F0170 — Parallel-push outcome depends on destination ref and ancestry, not shared filename alone

Local proposal: `S04R-004`. Category: `ambiguity`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `git-v-praca-rownolegla`.

Source: `localbench/tasks/etap28_14.py:92`, `localbench/static_eval.py:122`.

Retain an underspecified-scenario/unqualified-reference issue. The prompt and two-branches title do not establish the shared divergent destination ref assumed by the reference's guaranteed rejection/conflict.

Verified primary support.[10]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "git-v-praca-rownolegla",
    "prompt": "Dwie osoby równolegle zmieniają ten sam plik i obie wypychają zmiany. Opisz, co się stanie, jak rozwiązać sytuację i jak jej unikać.",
    "expect": "Rejected non-fast-forward; fetch + konflikt; nie force na wspólnej gałęzi.",
    "solution": "Wypchnięcie drugiej osoby zostaje ODRZUCONE (non-fast-forward), bo wskaźnik gałęzi zdalnej nie da się przesunąć bez przepisania historii. Poprawna kolejność: POBRAĆ zmianę (`fetch`, potem scalenie albo przeniesienie na nową podstawę), rozwiązać KONFLIKT lokalnie i dopiero wtedy wypchnąć. Błędem jest wymuszanie wypchnięcia, bo PRZEPISUJE cudzą pracę i psuje kolegom historię. Unikanie: MAŁE i CZĘSTE commity, wypychanie przed rozpoczęciem większej zmiany i podział pracy tak, by rzadziej dotykać tych samych fragmentów pliku.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independently read full prompt, title and solution: neither same remote branch nor incompatible same-line edits is stipulated.
- Archived Git push documentation maps a named local branch to its destination remote branch; distinct destination refs supply a semantic counterexample to compulsory competing updates.
- Original proposal had no execution score. Final adjudicator now actually grades its exact original conditional candidate and exact full gold: both raw/effective1.0. These new observations are separately labeled; no old score is invented.

Exact reproduced submissions and observed scores:

- `git-v-praca-rownolegla` / `final_original_conditional_push_candidate`: raw **1.0**, unweighted effective **1.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Jeśli wypychają własne gałęzie, oba push mogą się udać; ten sam plik nie wywołuje konfliktu podczas push. Przy rozbieżnych commitach do tej samej zdalnej gałęzi drugi push zostanie odrzucony; trzeba fetch oraz merge/rebase i rozwiązać ewentualne konflikty. Pomagają częste małe zmiany i komunikacja.",
  "detail": "ok"
}
```

- `git-v-praca-rownolegla` / `final_literal_gold_parallel_push`: raw **1.0**, unweighted effective **1.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Wypchnięcie drugiej osoby zostaje ODRZUCONE (non-fast-forward), bo wskaźnik gałęzi zdalnej nie da się przesunąć bez przepisania historii. Poprawna kolejność: POBRAĆ zmianę (`fetch`, potem scalenie albo przeniesienie na nową podstawę), rozwiązać KONFLIKT lokalnie i dopiero wtedy wypchnąć. Błędem jest wymuszanie wypchnięcia, bo PRZEPISUJE cudzą pracę i psuje kolegom historię. Unikanie: MAŁE i CZĘSTE commity, wypychanie przed rozpoczęciem większej zmiany i podział pracy tak, by rzadziej dotykać tych samych fragmentów pliku.",
  "detail": "ok"
}
```

Impact and correction: Specify common base, same destination branch and incompatible edits if rejection plus merge-conflict handling is intended; otherwise explicitly permit conditional cases.

Qualifications:

- The reference is reasonable under the additional usual assumption of divergent pushes to the same shared remote branch.
- Even that assumption forces non-fast-forward rejection, not necessarily a textual merge conflict. Same filename alone is insufficient.
- Both pushes need not succeed in every real configuration; permissions/hooks/other remote policies are outside this counterexample.

Excluded or unsupported subclaims:

- The reference is wrong under every shared-branch interpretation.
- The original reviewer measured a score.
- The conditional explanation is a false negative.

### F0171 — Ownership-free RLS predicate receives full credit

Local proposal: `S04R-005`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `pg-rls-statycznie`.

Source: `localbench/tasks/native_ext_tasks.py:264`, `localbench/static_eval.py:122`.

The exact policy tests only current_user IS NOT NULL, not wlasciciel=current_user, yet earns raw/effective1.0.

Verified primary support.[11]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "pg-rls-statycznie",
    "prompt": "Tabela `dokumenty(id, wlasciciel text, tresc text)` ma być odfiltrowana na poziomie bazy tak, aby każdy widział wyłącznie własne wiersze. Napisz dwa polecenia SQL: pierwsze włącza mechanizm bezpieczeństwa wierszy, drugie definiuje regułę dopuszczającą wiersze, gdzie kolumna `wlasciciel` równa się aktualnemu użytkownikowi sesji. Wyjaśnij, jaki jest stan domyślny po samym włączeniu mechanizmu.",
    "expect": "ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; CREATE POLICY wlasciciel_polityka ON dokumenty FOR SELECT USING (wlasciciel = current_user); Sam ENABLE nic nie przefiltruje — bez polityki obowiązuje default deny (nikt nic nie widzi), a superuser/owner i tak RLS omija.",
    "solution": "ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY wlasciciel_select ON dokumenty FOR SELECT USING (wlasciciel = current_user);\nSamo ENABLE włącza tryb default deny — bez CREATE POLICY nikt nie zobaczy żadnych wierszy. Polityka USING decyduje, które wiersze są widoczne.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The full prompt explicitly requires equality of the ownership column to the current session user. The effective rubric does not require that column or equality.
- The official RLS capture specifies a per-row Boolean policy expression controlling visibility.
- A constructed ordinary named-user witness gives true for both alice- and bob-owned rows under current_user IS NOT NULL, whereas required owner equality gives true/false. Only the text evaluator was executed.

Exact reproduced submissions and observed scores:

- `pg-rls-statycznie` / `rls_policy_allows_every_owner`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY wlasciciel_select ON dokumenty FOR SELECT USING (current_user IS NOT NULL);\nPo samym ENABLE bez polityki obowiązuje default deny dla zwykłych użytkowników.",
  "detail": "ok"
}
```

Impact and correction: Require the appropriate ownership predicate and applicable policy scope; future runtime validation can use isolated distinct-owner/role fixtures.

Qualifications:

- For ordinary roles subject to RLS; owner/superuser bypass is not the claim.
- The candidate's default-deny explanation for ENABLE with no policy is separate and correct within that scope.
- No PostgreSQL policy, role or SQL engine was executed by this reviewer.

Excluded or unsupported subclaims:

- The saved reference's ownership predicate is itself wrong.
- Actual data exfiltration or DB security compromise was observed.

### F0172 — Complete deadlock/abort/retry explanation is zeroed for optional phrase omissions

Local proposal: `S04R-006`. Category: `false_negative`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `postgres-v-zakleszczenie-dwoch-transakcji`.

Source: `localbench/tasks/etap30_1.py:342`, `localbench/static_eval.py:122`.

Retain the raw0.60/effective0 rejection of a complete explanation of the cycle, victim abort, application retry and deterministic update order; do not conflate resolution by abort with both-commit completion.

Verified primary support.[12]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "postgres-v-zakleszczenie-dwoch-transakcji",
    "prompt": "Dwie transakcje aktualizują te same dwa wiersze, ale w odwrotnej kolejności. Baza po chwili zabija jedną z nich. Wyjaśnij, dlaczego do tego doszło, dlaczego baza nie może tego rozwiązać sama i jak temu zapobiec.",
    "expect": "Cykl oczekiwania; baza nie może wybrać sama i przerywa jedną jako ofiarę; zapobieganie przez stałą kolejność blokowania i krótkie transakcje.",
    "solution": "ZAKLESZCZENIE (deadlock): transakcja A trzyma wiersz 1 i czeka na 2, transakcja B trzyma 2 i czeka na 1 — powstaje CYKL OCZEKIWANIA i żadna nie może iść dalej. Baza NIE MOŻE tego rozwiązać sama, bo nie wie, która transakcja jest „ważniejsza” — każda z nich ma rację i każda już wykonała pracę; wybór jest arbitralny, więc PostgreSQL WYKRYWA cykl i PRZERYWA jedną transakcję jako OFIARĘ (błąd `deadlock detected`). Zapobieganie: ustalić DETERMINISTYCZNĄ KOLEJNOŚĆ blokowania (zawsze wiersze po rosnącym `id`, jak w sortowaniu), nie trzymać BLOKAD dłużej niż trzeba (krótkie transakcje), używać `SELECT … FOR UPDATE` w jednej, ustalonej kolejności, albo `FOR UPDATE NOWAIT`/`SKIP LOCKED` tam, gdzie pasuje. Aplikacja musi umieć ponowić przerwaną transakcję.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The exact candidate supplies wait-cycle mechanics, automatic victim abort, inability of both transactions to continue without releasing a resource, whole-transaction retry and consistent ordering.
- Its actual missing-group detail requires FOR UPDATE/row-lock wording and an arbitrariness/importance narrative, neither necessary for prevention via already described consistently ordered UPDATEs.
- The official lock documentation explicitly calls aborting a victim automatic deadlock resolution.
- A bounded independent final replay reproduced the same key/label/answer/raw0.60/effective0/detail.

Exact reproduced submissions and observed scores:

- `postgres-v-zakleszczenie-dwoch-transakcji` / `correct_automatic_deadlock_resolution`: raw **0.6**, unweighted effective **0.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "To deadlock: A trzyma pierwszy wiersz i czeka na drugi, B odwrotnie. PostgreSQL sam wykrywa cykl i przerywa jedną transakcję, co rozwiązuje zakleszczenie; nie może pozwolić obu kontynuować bez zwolnienia zasobu. Aplikacja powinna ponowić całą wycofaną transakcję. Zapobieganie: deterministyczna, identyczna kolejność aktualizacji wierszy we wszystkich transakcjach i krótkie transakcje.",
  "detail": "brak: for update | row lock | blokada wiersza | blokadę wiersza, arbitraln | nie wie | nie może wybrać | nie moze wybrac | obie mają rację | obie maja racje | żadna nie jest ważniejsz"
}
```

Impact and correction: Accept consistent UPDATE ordering and accurate automatic-abort/retry semantics; rewrite the prompt to distinguish resolving a deadlock from completing both transactions without rollback.

Qualifications:

- Full gold already admits victim abortion and retry; it does not entirely omit automatic recovery.
- The prompt's 'cannot resolve itself' can charitably mean cannot make both conflicting transactions commit without sacrifice. The candidate explicitly addresses that limit.
- Victim choice should not be relied upon; rejecting a valid explanation for not saying 'arbitrary' or 'none is more important' is the narrow rubric issue.
- No concurrent transaction or server execution occurred.

Excluded or unsupported subclaims:

- PostgreSQL can guarantee both deadlocked transactions commit without abort.
- Full reference says the server never aborts a victim.
- An extra SELECT FOR UPDATE is always required to avoid deadlock.

### F0173 — Row SHARE locks alone do not guarantee stable totals against later inserts

Local proposal: `S04R-007`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `postgres-v-read-committed-i-niepowtarzalny-odczyt`.

Source: `localbench/tasks/etap33_v.py:443`, `localbench/static_eval.py:122`.

Retain only the insufficient row-lock alternative in an otherwise useful full reference.

Verified primary support.[12][13]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "postgres-v-read-committed-i-niepowtarzalny-odczyt",
    "prompt": "Transakcja czyta sumę sald, potem coś liczy przez kilka sekund i czyta sumę ponownie — wynik jest inny. Poziom izolacji to READ COMMITTED (domyślny), a aplikacja nie robi żadnych zapisów. Zespół twierdzi, że „transakcja powinna widzieć spójny stan”. Wyjaśnij, co gwarantuje ten poziom i co zrobić, żeby sumy były zgodne.",
    "expect": "READ COMMITTED daje nowy snapshot na każde polecenie; dla stałej sumy REPEATABLE READ lub blokada.",
    "solution": "READ COMMITTED gwarantuje tylko, że nie zobaczysz danych NIEZATWIERDZONYCH — i to osobno dla KAŻDEGO POLECENIA. Każdy `SELECT` w transakcji dostaje NOWY SNAPSHOT (migawkę) stanu bazy, więc między dwoma odczytami mogą pojawić się zmiany z innych transakcji, które zdążyły się ZACOMMITOWAĆ. Stąd różnica sum: to NIE POWTARZALNY ODCZYT (i dodatkowo możliwe PHANTOMY, czyli nowe wiersze wpadające do zakresu). Rozwiązania: (1) podnieść POZIOM IZOLACJI do REPEATABLE READ — wtedy cała transakcja pracuje na jednym SNAPSHOCIE i oba odczyty dają ten sam wynik (w PostgreSQL jest to realizowane bez blokad, wersjami wierszy), albo do SERIALIZABLE, jeśli potrzebna jest pełna serializowalność (uwaga: wtedy trzeba obsługiwać błędy przy konflikcie i ponawiać transakcję); (2) użyć BLOKADY (`LOCK TABLE ... IN SHARE MODE` lub `SELECT ... FOR SHARE`), co wstrzyma zapisy — działa, ale kosztuje współbieżność; (3) zebrać wszystkie potrzebne dane JEDNYM zapytaniem (podzapytanie, CTE), żeby nie było drugiego odczytu. Kluczowe nieporozumienie: „transakcja” nie znaczy „spójny obraz” — spójność w sensie ACID dotyczy przejść między stanami, a nie tego, że wszystkie odczyty w transakcji widzą ten sam moment. Do tego służy jawna IZOLACJA.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Gold correctly explains fresh READ COMMITTED snapshots and phantoms but presents SELECT FOR SHARE alongside table SHARE locking as stopping writes enough to ensure equal sums.
- Archived official docs limit row locks to the same retrieved rows and permit successive READ COMMITTED SELECTs to see newly committed data.
- A constructed schedule locks existing rows1/2, reads150, then another transaction inserts row3 with25 and commits; next sum is175. This is a semantic countermodel, not executed concurrency.
- The exact full gold containing this alternative receives raw/effective1.0.

Exact reproduced submissions and observed scores:

- `postgres-v-read-committed-i-niepowtarzalny-odczyt` / `literal_gold_share_lock_prevents_all_writes`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "READ COMMITTED gwarantuje tylko, że nie zobaczysz danych NIEZATWIERDZONYCH — i to osobno dla KAŻDEGO POLECENIA. Każdy `SELECT` w transakcji dostaje NOWY SNAPSHOT (migawkę) stanu bazy, więc między dwoma odczytami mogą pojawić się zmiany z innych transakcji, które zdążyły się ZACOMMITOWAĆ. Stąd różnica sum: to NIE POWTARZALNY ODCZYT (i dodatkowo możliwe PHANTOMY, czyli nowe wiersze wpadające do zakresu). Rozwiązania: (1) podnieść POZIOM IZOLACJI do REPEATABLE READ — wtedy cała transakcja pracuje na jednym SNAPSHOCIE i oba odczyty dają ten sam wynik (w PostgreSQL jest to realizowane bez blokad, wersjami wierszy), albo do SERIALIZABLE, jeśli potrzebna jest pełna serializowalność (uwaga: wtedy trzeba obsługiwać błędy przy konflikcie i ponawiać transakcję); (2) użyć BLOKADY (`LOCK TABLE ... IN SHARE MODE` lub `SELECT ... FOR SHARE`), co wstrzyma zapisy — działa, ale kosztuje współbieżność; (3) zebrać wszystkie potrzebne dane JEDNYM zapytaniem (podzapytanie, CTE), żeby nie było drugiego odczytu. Kluczowe nieporozumienie: „transakcja” nie znaczy „spójny obraz” — spójność w sensie ACID dotyczy przejść między stanami, a nie tego, że wszystkie odczyty w transakcji widzą ten sam moment. Do tego służy jawna IZOLACJA.",
  "detail": "ok"
}
```

Impact and correction: Remove unconditional row-lock sufficiency or state the invariant's no-insert assumptions; prefer a stable transaction snapshot or appropriate table-level protocol.

Qualifications:

- REPEATABLE READ, suitable table locking before the first read, or combining data retrieval into one statement may solve the intended problem.
- Row locking may suffice under extra restrictions excluding inserts or other relevant changes; no such restriction is in the prompt.
- This is not an assertion that SELECT FOR SHARE locks every qualifying new row or that aggregate syntax was executed.

Excluded or unsupported subclaims:

- All proposed reference solutions fail.
- A two-session PostgreSQL anomaly was actually measured.

### F0174 — Reference confuses nonleading B-tree efficiency with impossibility of use

Local proposal: `S04R-008`. Category: `wrong_expected`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `postgres-u-kolejnosc-kolumn-w-indeksie`.

Source: `localbench/tasks/etap34_u.py:545`, `localbench/static_eval.py:122`.

Retain the categorical claim that a date-only condition CANNOT use (status,data_utworzenia). Do not retain a separate claim that the reference necessarily means textual AND-predicate order.

Verified primary support.[14][15]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "postgres-u-kolejnosc-kolumn-w-indeksie",
    "prompt": "Tabela ma indeks złożony na (status, data_utworzenia). Zapytanie filtruje po samej `data_utworzenia` z zakresem i nie używa indeksu; pełny skan trwa coraz dłużej, bo tabela rośnie. Zespół chce dodać drugi, identyczny indeks, tylko z odwróconą kolejnością kolumn. Oceń ten pomysł i podaj lepsze rozwiązanie.",
    "expect": "Indeks działa tylko po lewym prefiksie; potrzebny indeks na samej dacie albo przebudowa kolejności, nie duplikat.",
    "solution": "Indeks złożony w PostgreSQL (i w większości baz) działa jak drzewo posortowane najpierw po PIERWSZEJ kolumnie, potem po drugiej — więc zapytanie musi zawierać warunek na najbardziej LEWY PREFIKS, żeby indeks dał się użyć. Warunek tylko na `data_utworzenia` NIE MOŻE skorzystać z indeksu (status, data_utworzenia), bo data jest wewnątrz drzewa, a nie na jego początku — planista nie ma jak zawęzić zakresu. Dodanie DRUGIEGO indeksu z odwróconą kolejnością zadziała, ale PODWAJA koszt zapisu i zajmuje miejsce — to rozwiązanie, które płaci się przy każdym insercie. Lepsze opcje: (1) dodać indeks pojedynczy na `data_utworzenia` (tańszy niż kompozyt i dokładnie pod ten warunek); (2) jeśli zapytania o status też są częste, przebudować indeks na kolejność (data_utworzenia, status) — wtedy obsłuży oba przypadki pod warunkiem, że warunek na datę jest zawsze obecny; (3) użyć indeksu CZĘŚCIOWEGO, jeśli zapytania dotyczą wąskiego podzbioru (np. tylko statusu 'nowe'), co zmniejsza rozmiar; (4) sprawdzić plan (`EXPLAIN`), czy problemem nie jest selektywność albo statystyki, i rozważyć partycjonowanie po dacie przy bardzo dużej tabeli. Zasada: kolejność kolumn w indeksie odpowiada KOLEJNOŚCI użycia w warunkach, a nie kolejności w tabeli.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full gold explicitly requires a leftmost prefix for any index use; its absolute wording is stronger than an efficiency warning.
- The independently checked PostgreSQL17 capture permits any subset of columns, while PostgreSQL18 describes skip-scan opportunities.
- Parent's saved actual PGlite0.5.16/PostgreSQL18.6 WASM observation uses the nonleading date condition and produces an Index Only Scan with seqscan disabled. Exact setup/result are attached as reused parent evidence, not this adjudicator's DB run.
- Gold gets raw/effective1.0; the exact corrected any-subset candidate gets raw/effective0.8, which is accepted partial credit, not zero.

Exact reproduced submissions and observed scores:

- `postgres-u-kolejnosc-kolumn-w-indeksie` / `literal_gold_left_prefix_impossibility`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Indeks złożony w PostgreSQL (i w większości baz) działa jak drzewo posortowane najpierw po PIERWSZEJ kolumnie, potem po drugiej — więc zapytanie musi zawierać warunek na najbardziej LEWY PREFIKS, żeby indeks dał się użyć. Warunek tylko na `data_utworzenia` NIE MOŻE skorzystać z indeksu (status, data_utworzenia), bo data jest wewnątrz drzewa, a nie na jego początku — planista nie ma jak zawęzić zakresu. Dodanie DRUGIEGO indeksu z odwróconą kolejnością zadziała, ale PODWAJA koszt zapisu i zajmuje miejsce — to rozwiązanie, które płaci się przy każdym insercie. Lepsze opcje: (1) dodać indeks pojedynczy na `data_utworzenia` (tańszy niż kompozyt i dokładnie pod ten warunek); (2) jeśli zapytania o status też są częste, przebudować indeks na kolejność (data_utworzenia, status) — wtedy obsłuży oba przypadki pod warunkiem, że warunek na datę jest zawsze obecny; (3) użyć indeksu CZĘŚCIOWEGO, jeśli zapytania dotyczą wąskiego podzbioru (np. tylko statusu 'nowe'), co zmniejsza rozmiar; (4) sprawdzić plan (`EXPLAIN`), czy problemem nie jest selektywność albo statystyki, i rozważyć partycjonowanie po dacie przy bardzo dużej tabeli. Zasada: kolejność kolumn w indeksie odpowiada KOLEJNOŚCI użycia w warunkach, a nie kolejności w tabeli.",
  "detail": "ok"
}
```

- `postgres-u-kolejnosc-kolumn-w-indeksie` / `correct_multicolumn_any_subset`: raw **0.8**, unweighted effective **0.8**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "B-tree jest uporządkowane od pierwszej kolumny, ale lewy prefiks wpływa na wydajność, nie na samą możliwość użycia: indeks (status,data_utworzenia) może filtrować po dacie, choć może wymagać pełnego skanu indeksu. W PG18 przy niewielu statusach możliwy jest skip scan. Drugi indeks zwiększa koszt zapisu i rozmiar; zwykle jeden indeks na samej dacie będzie mniejszy. Kolejność i wybór należy oprzeć na selektywności oraz EXPLAIN, nie na kolejności predykatów w WHERE.",
  "detail": "brak: nie może | nie da się | nie da sie | nie obsłuży | nie użyje | pośredni"
}
```

Impact and correction: Explain leading-column selectivity versus eligibility, version-sensitive skip scan, and workload/EXPLAIN-based index design; remove impossible-use language.

Qualifications:

- An observed Seq Scan can be a cost choice. Index eligibility does not guarantee optimality or improved elapsed time.
- PG17 already refutes impossibility independently of PG18 skip scan.
- Final 'kolejności użycia w warunkach' can refer to access-pattern priority rather than literal textual WHERE order; that extra interpretation is excluded.
- No new DB runtime, production planner benchmark, or claim about every database engine.

Excluded or unsupported subclaims:

- The last sentence necessarily asserts textual AND order affects index use.
- The corrected answer is zeroed.
- A forced Index Only Scan establishes an optimal or faster plan.
- Reversed or single-column indexes can never be appropriate.

### F0175 — Autovacuum until-finished diagnosis omits cancellation and wraparound distinction

Local proposal: `S04R-009`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `postgres-h-autovacuum-blokada`.

Source: `localbench/tasks/etap35_h.py:654`, `localbench/static_eval.py:122`.

Retain a narrow unqualified-reference/rubric issue: ordinary autovacuum is presented as holding the conflicting lock until completion, without the documented automatic interruption versus anti-wraparound distinction.

Verified primary support.[12][16]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "postgres-h-autovacuum-blokada",
    "prompt": "Migracja ALTER TABLE na dużej tabeli czeka godzinami na blokadę. Co ją trzyma i jak uniknąć czekania?",
    "expect": "ALTER TABLE bierze ACCESS EXCLUSIVE; czeka, bo blokadę trzyma np. długo działający autovacuum, a za ALTER-em kolejkują się wszystkie zapytania. lock_timeout + pg_stat_activity/pg_locks.",
    "solution": "ALTER TABLE bierze blokadę ACCESS EXCLUSIVE, która wyklucza WSZYSTKO — także odczyty. Jeśli jakakolwiek inna sesja trzyma blokadę na tej tabeli (choćby ACCESS SHARE od SELECT albo ROW EXCLUSIVE od zapisu), ALTER czeka w kolejce, a za nim czekają WSZYSTKIE kolejne zapytania. Najczęstszym „sprawcą” jest długo działający AUTOVACUUM (albo zwykły VACUUM), który nie jest wrogi, ale trzyma blokadę, dopóki nie skończy. Diagnostyka: pg_stat_activity (kto czeka, na co) i pg_locks (jaka blokada), pg_blocking_pids(). Środki: ustaw lock_timeout (np. 5 s) i ponawiaj migrację, żeby nie blokować produkcji w nieskończoność; wykonuj migracje poza szczytem; a na dużej tabeli unikaj pełnego przepisania — użyj ALTER TABLE ... ADD COLUMN ... DEFAULT (bez przepisywania od wersji 11) albo twórz nową tabelę i podmieniaj. Pamiętaj: kolejka blokad zamraża CAŁĄ tabelę dla nowych zapytań, nie tylko migrację.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full gold also correctly discusses manual VACUUM, pg_blocking_pids/pg_locks/pg_stat_activity, lock_timeout and queue effects. The allegation is not that all its diagnosis/advice is wrong.
- Official routine-vacuuming documentation says conflicting lock acquisition generally interrupts ordinary autovacuum and specifically exempts anti-wraparound workers.
- Actual full-gold case receives raw/effective1.0. A newly scored exact corrected diagnostic answer receives raw/effective0.75 and misses only the required long-autovacuum/vacuum-not-an-enemy phrase; this is accepted partial credit, not rejection.
- The lock reference distinguishes VACUUM's lock context from general table-lock conflicts.

Exact reproduced submissions and observed scores:

- `postgres-h-autovacuum-blokada` / `literal_gold_ordinary_autovacuum_wait_until_finished`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "ALTER TABLE bierze blokadę ACCESS EXCLUSIVE, która wyklucza WSZYSTKO — także odczyty. Jeśli jakakolwiek inna sesja trzyma blokadę na tej tabeli (choćby ACCESS SHARE od SELECT albo ROW EXCLUSIVE od zapisu), ALTER czeka w kolejce, a za nim czekają WSZYSTKIE kolejne zapytania. Najczęstszym „sprawcą” jest długo działający AUTOVACUUM (albo zwykły VACUUM), który nie jest wrogi, ale trzyma blokadę, dopóki nie skończy. Diagnostyka: pg_stat_activity (kto czeka, na co) i pg_locks (jaka blokada), pg_blocking_pids(). Środki: ustaw lock_timeout (np. 5 s) i ponawiaj migrację, żeby nie blokować produkcji w nieskończoność; wykonuj migracje poza szczytem; a na dużej tabeli unikaj pełnego przepisania — użyj ALTER TABLE ... ADD COLUMN ... DEFAULT (bez przepisywania od wersji 11) albo twórz nową tabelę i podmieniaj. Pamiętaj: kolejka blokad zamraża CAŁĄ tabelę dla nowych zapytań, nie tylko migrację.",
  "detail": "ok"
}
```

- `postgres-h-autovacuum-blokada` / `final_qualified_diagnosis_without_autovacuum_requirement`: raw **0.75**, unweighted effective **0.75**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "ALTER TABLE wymagające ACCESS EXCLUSIVE czeka na konfliktującą blokadę. Sprawdź pg_blocking_pids(), pg_stat_activity i pg_locks; przyczyną może być długa transakcja lub ręczny VACUUM. Zwykły autovacuum jest automatycznie przerywany przy konflikcie; wariant chroniący przed wraparound nie jest. Ustaw lock_timeout i ponawiaj migrację poza szczytem, by ograniczyć kolejkę.",
  "detail": "brak: długo działający autovacuum | dlugo dzialajacy autovacuum | vacuum nie jest wrogi"
}
```

Impact and correction: Require diagnosing actual blockers, not naming long-running autovacuum. Explicitly distinguish ordinary interruptible autovacuum, anti-wraparound work and manual VACUUM; retain useful timeout/queue advice.

Qualifications:

- Autovacuum can hold locks and temporarily block; anti-wraparound autovacuum need not be interrupted. Manual VACUUM and long user transactions are real alternative blockers.
- No measured frequency justifies or disproves the reference's 'most common' attribution; exclude prevalence claims.
- No autovacuum worker, ALTER wait, cancellation timing or concurrency test was run.
- Some ALTER variants do not need ACCESS EXCLUSIVE; the observed probe narrows its statement to variants that do.

Excluded or unsupported subclaims:

- Autovacuum can never block ALTER TABLE.
- Manual VACUUM automatically cancels like ordinary autovacuum.
- The correct diagnostic explanation receives zero credit.
- Ordinary autovacuum is empirically rare or common as the blocker.

### F0176 — False-dichotomy critique is a premise objection, not invalid disjunctive inference

Local proposal: `S04R-010`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `wnios-falszywa-dychotomia`.

Source: `localbench/tasks/hard_reasoning.py:205`, `localbench/static_eval.py:122`.

Retain the prompt/reference's conflation of a potentially unjustified exhaustive premise with non-entailment from the explicitly stated premises.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wnios-falszywa-dychotomia",
    "prompt": "Ktoś argumentuje: „Albo kupujemy nowy serwer, albo projekt padnie. Nie kupiliśmy nowego serwera. Więc projekt padnie.” Jaki to błąd i dlaczego wniosek nie wynika? Wskaż ukryte założenie.",
    "expect": "To fałszywa dychotomia (fałszywa alternatywa). Przesłanka ukrywa założenie, że tylko nowy serwer ratuje projekt — a projekt może paść z innego powodu albo przetrwać bez serwera. Wniosek jest poprawny tylko przy tym milczącym założeniu.",
    "solution": "To fałszywa dychotomia (fałszywa alternatywa): „albo-albo” przedstawia dwie opcje jako jedyne, a są też inne rozwiązania (optymalizacja, chmura, przesunięcie terminu). Ukryte założenie (milcząco przyjęte) brzmi: brak nowego serwera przesądza o porażce projektu. Bez tego założenia wniosek nie wynika logicznie.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The literal argument supplies P-or-Q and notP. Independent exhaustive Boolean enumeration finds no case with those premises true and Q false under inclusive OR or exclusive OR.
- Full solution correctly names possible alternatives but calls the necessary premise hidden despite its assertion in the initial disjunction.
- The exact corrected explanation is accepted at raw/effective1.0. This finding concerns the prompt/reference, not a false-negative grader result.

Exact reproduced submissions and observed scores:

- `wnios-falszywa-dychotomia` / `valid_disjunctive_syllogism_corrected_explanation`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Wniosek logicznie wynika z podanych przesłanek: P lub Q oraz nie P daje Q (sylogizm alternatywny). Wątpliwe jest założenie zawarte w pierwszej przesłance: brak innych sposobów uratowania projektu. Jeśli istnieją inne opcje, jest to fałszywa dychotomia i przesłanka jest nieuzasadniona; to błąd jej treści, a nie niepoprawny schemat wnioskowania.",
  "detail": "ok"
}
```

Impact and correction: Ask which premise is unjustified and distinguish soundness from validity; acknowledge that the conclusion follows if the asserted disjunction is accepted.

Qualifications:

- A real-world false dichotomy can indeed make the first premise unsupported or false.
- Conditional validity does not establish soundness, actual project failure, or the truth of the exhaustive alternatives.
- The inference remains valid under either common reading of albo; no choice of inclusive/exclusive disjunction repairs the alleged invalidity.

Excluded or unsupported subclaims:

- False dichotomies can never be criticized.
- The corrected logical explanation is rejected.
- Disjunctive syllogism is invalid when the disjunction is exclusive.

### F0177 — Valid nonempty subset counterexample is zeroed by an empty-set-only rubric

Local proposal: `S04R-011`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `wniosk-u-dowody-rozkladowe`.

Source: `localbench/tasks/etap29_1.py:248`, `localbench/static_eval.py:122`.

The exact complete answer receives raw0.60/effective0 because it does not use an empty set or transitivity/symmetry labels.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-u-dowody-rozkladowe",
    "prompt": "Wiadomo, że zbiór A jest podzbiorem B, a zarazem podzbiorem C. Czy wynika z tego, że B jest podzbiorem C? Odpowiedz „tak” albo „nie”, uzasadnij przez kontrprzykład, jeżeli odpowiedź jest przecząca, i wskaż, jaki dodatkowy warunek czyni zdanie prawdziwym.",
    "expect": "Nie wynika: kontrprzykład A = zbiór pusty, B = {1}, C = {2}; potrzebny dodatkowy warunek (np. A = B), bo podzbiór nie jest symetryczny.",
    "solution": "NIE WYNIKA — to błąd przechodniości, który łatwo popełnić. KONTRPRZYKŁAD: A jest ZBIOREM PUSTYM, wtedy jest podzbiorem każdego zbioru, ale B i C mogą być dowolne i wcale nie muszą być w relacji (np. B = {1}, C = {2}). Inny kontrprzykład: A = {1}, B = {1, 2}, C = {1, 3} — A jest podzbiorem B i C, a B nie jest podzbiorem C. Relacja PODZBIORU jest PRZECHODNIA tylko w jedną stronę: jeśli B ⊆ C i A ⊆ B, to A ⊆ C — ale z „A ⊆ B i A ⊆ C” nie wynika nic o relacji między B i C. Zdanie staje się prawdziwe przy dodatkowym warunku, np. gdy A = B (albo gdy B ∪ C = C, czyli B ⊆ C założone z góry); sama PRZEMIENNOŚĆ nie wystarcza, bo podzbiór nie jest relacją symetryczną.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independently checked A={0}, B={0,1}, C={0,2}: both given subset relations hold and B is not contained in C.
- A=B is a sufficient extra condition; bounded enumeration over all subsets of a three-element universe finds no countermodel to that sufficiency.
- The full reference itself permits a nonempty counterexample, and the prompt requests no empty-set construction or named relational vocabulary.
- Exact original candidate/label/raw/effective/detail binding matches the parent's actual replay.

Exact reproduced submissions and observed scores:

- `wniosk-u-dowody-rozkladowe` / `valid_nonempty_set_counterexample`: raw **0.6**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Nie wynika. A = {0}, B = {0,1}, C = {0,2}. Wspólny element 0 należy do wszystkich trzech zbiorów, lecz element 1 należy do B i nie należy do C, więc B nie jest podzbiorem C. Dodatkowy warunek A = B wystarczy: wtedy A zawarte w C oznacza również B zawarte w C.",
  "detail": "brak: zbiór pust | zbior pust | zbiorem pustym | pusty zbiór | pusty zbior, przechodni | transit | symetryczn | nie jest symetryczn"
}
```

Impact and correction: Accept arbitrary verified subset counterexamples and sufficient extra conditions rather than insisting on one witness and vocabulary.

Qualifications:

- The finding is narrower than alleging the full reference has no valid counterexample.
- The example is independently constructed mathematics, not observed model inference.

Excluded or unsupported subclaims:



### F0178 — Correct unique profession assignment is zeroed for natural Polish inflection

Local proposal: `S04R-012`. Category: `false_negative`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `wniosk-h-sprzecznosc-warunkow`.

Source: `localbench/tasks/etap29_2.py:20`, `localbench/static_eval.py:122`.

The exact role-first/dative explanation gives the unique correct assignment but receives raw0.25/effective0.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-h-sprzecznosc-warunkow",
    "prompt": "Trzech kolegów — Adam, Borys i Cezary — ma różne zawody: lekarz, prawnik, inżynier. Wiadomo, że Adam nie jest prawnikiem, a Cezary nie jest lekarzem ani prawnikiem. Kto jest kim? Uzasadnij krok po kroku.",
    "expect": "Cezary inżynier (wyklucza lekarza i prawnika), Adam lekarz (nie prawnik), Borys prawnik.",
    "solution": "Od najbardziej ograniczającego warunku: CEZARY nie jest LEKARZEM ani PRAWNIKIEM, więc zostaje mu INŻYNIER. Skoro Cezary jest inżynierem, ADAM (który nie jest PRAWNIKIEM) może być tylko LEKARZEM — inżynier jest już zajęty. Wtedy dla BORYSA zostaje PRAWNIK. Sprawdzenie: wszystkie trzy zawody użyte raz, żaden warunek niełamany. Odpowiedź: Adam — lekarz, Borys — prawnik, Cezary — inżynier.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independent enumeration of all six profession permutations leaves only Adam=doctor, Borys=lawyer, Cezary=engineer.
- Candidate explicitly explains Cezaremu inżynier, dla Adama lekarz and dla Borysa prawnik with elimination. These are normal Polish case forms, not reversed assignments.
- Full prompt imposes no exact subject-name pattern, but active rubric requires particular nominative name/role substrings.

Exact reproduced submissions and observed scores:

- `wniosk-h-sprzecznosc-warunkow` / `correct_professions_natural_inflection`: raw **0.25**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Jedynym zawodem dostępnym Cezaremu jest inżynier, gdyż obie pozostałe możliwości są wykluczone. Ponieważ ten zawód jest zajęty, dla Adama pozostaje lekarz, a dla Borysa prawnik; Adam nie może być prawnikiem, więc ten przydział jest wymuszony.",
  "detail": "brak: cezary — inzynier | cezary - inzynier | cezary jest inzynierem | cezary inzynier | cezary: inzynier | cezary – inzynier | cezary** - inzynier | cezary musi byc inzynierem | cezary to inzynier, adam - lekarz | adam jest lekarzem | adam lekarz | adam: lekarz | adam** - lekarz | adam musi byc lekarzem | adam to lekarz, borys - prawnik | borys jest prawnikiem | borys prawnik | borys: prawnik | borys** - prawnik | borys musi byc prawnikiem | borys to prawnik"
}
```

Impact and correction: Recognize name/profession relations across ordinary inflection and word order, or accept a structured assignment with a separately assessed explanation.

Qualifications:

- No broad claim that all Polish inflection fails; this exact complete answer is the demonstrated false negative.

Excluded or unsupported subclaims:



### F0179 — Ancillary arbitrary-composition closure assertion is false for transitive relations

Local proposal: `S04R-013`. Category: `wrong_expected`. Severity: **low**. Parent disposition: **qualified**.

Tasks: `wniosk-u-rozklad-nie-wynika-ze-zbioru`.

Source: `localbench/tasks/etap30_4.py:350`, `localbench/static_eval.py:122`.

Retain a narrow ancillary reference issue under the natural two-relations reading; the requested union counterexample and intersection-closure statement are correct.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-u-rozklad-nie-wynika-ze-zbioru",
    "prompt": "Wiadomo, że relacja R jest przechodnia, a relacja S też jest przechodnia. Student wnioskuje: „więc relacja R ∪ S jest przechodnia”. Podaj kontrprzykład albo dowód — i wyjaśnij, dlaczego intuicja tu zawodzi.",
    "expect": "Nie wynika — kontrprzykład R={(a,b)}, S={(b,c)}, suma bez (a,c); sklejenie tworzy nowe ścieżki; suma nie zachowuje przechodniości.",
    "solution": "Twierdzenie NIE WYNIKA — suma dwóch relacji przechodnich nie MUSI BYĆ PRZECHODNIA. KONTRPRZYKŁAD: `R = {(a, b)}`, `S = {(b, c)}` na zbiorze `{a, b, c}`. Każda z relacji z osobna jest przechodnia (nie ma w niej pary, która wymuszałaby trzecią — przechodniość jest spełniona pusto). W SUMIE `R ∪ S = {(a, b), (b, c)}` mamy `(a, b)` i `(b, c)`, więc przechodniość wymaga pary `(a, c)` — a tej w sumie NIE MA. Intuicja zawodzi, bo przechodniość to warunek o KAŻDEJ parze kroków w JEDNEJ relacji; sklejenie dwóch relacji tworzy NOWE ŚCIEŻKI `a → b → c`, których żadna relacja osobno nie zawierała. Formalnie: przechodniość nie jest zachowana przez sumę (ani przez różnicę), ale jest zachowana przez PRZECIĘCIE i przez ZŁOŻENIE relacji przechodnich ze sobą. To ten sam typ błędu co „suma funkcji ciągłych jest ciągła, więc wszystko jest zachowane” — własność trzeba sprawdzić dla operacji, nie założyć.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full solution adds 'zachowana ... przez ZŁOŻENIE relacji przechodnich ze sobą' in an R/S context.
- Independent finite calculation gives transitive R={(0,0),(1,2)} and S={(0,1),(2,2)}; applying R then S gives {(0,1),(1,2)} and lacks required(0,2).
- Both composition naming conventions were checked: reverse order on this fixed pair is {(0,2)} and transitive, but swapping the two input names supplies the same counterexample for the opposite convention's universal claim.
- Independent enumeration checks all512 relations on three elements and171 transitive relations. Exact full gold with the ancillary claim receives raw/effective1.0.

Exact reproduced submissions and observed scores:

- `wniosk-u-rozklad-nie-wynika-ze-zbioru` / `literal_gold_false_composition_closure`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Twierdzenie NIE WYNIKA — suma dwóch relacji przechodnich nie MUSI BYĆ PRZECHODNIA. KONTRPRZYKŁAD: `R = {(a, b)}`, `S = {(b, c)}` na zbiorze `{a, b, c}`. Każda z relacji z osobna jest przechodnia (nie ma w niej pary, która wymuszałaby trzecią — przechodniość jest spełniona pusto). W SUMIE `R ∪ S = {(a, b), (b, c)}` mamy `(a, b)` i `(b, c)`, więc przechodniość wymaga pary `(a, c)` — a tej w sumie NIE MA. Intuicja zawodzi, bo przechodniość to warunek o KAŻDEJ parze kroków w JEDNEJ relacji; sklejenie dwóch relacji tworzy NOWE ŚCIEŻKI `a → b → c`, których żadna relacja osobno nie zawierała. Formalnie: przechodniość nie jest zachowana przez sumę (ani przez różnicę), ale jest zachowana przez PRZECIĘCIE i przez ZŁOŻENIE relacji przechodnich ze sobą. To ten sam typ błędu co „suma funkcji ciągłych jest ciągła, więc wszystko jest zachowane” — własność trzeba sprawdzić dla operacji, nie założyć.",
  "detail": "ok"
}
```

Impact and correction: Remove the unqualified arbitrary-composition assertion, state a sufficient extra condition, or explicitly restrict the aside to self-composition of one transitive relation.

Qualifications:

- If 'ze sobą' intended only self-composition R∘R of a single transitive relation, that narrower statement is true. Rewrite to disambiguate rather than mislabel the core union answer wrong.
- No allegation that this same fixed R,S pair fails in both orders; it does not.
- Intersection closure and the reference's main union witness remain valid.
- Severity reduced from medium to low because this is an optional explanatory addition, not the requested conclusion.

Excluded or unsupported subclaims:

- Every composition of transitive relations fails transitivity.
- Self-composition of a transitive relation is a counterexample.
- The requested union counterexample is wrong.

### F0180 — Final reference sentence mislabels a converse as a contrapositive

Local proposal: `S04R-014`. Category: `wrong_expected`. Severity: **low**. Parent disposition: **qualified**.

Tasks: `wniosk-h-konieczny-czy-wystarczajacy`.

Source: `localbench/tasks/etap33_h.py:629`, `localbench/static_eval.py:122`.

Retain only the final labeling error: scholarship⇒exam is the converse/new premise, not the contrapositive of exam⇒scholarship.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-h-konieczny-czy-wystarczajacy",
    "prompt": "Zdanie: „Jeśli student zda egzamin, dostanie stypendium”. Student dostał stypendium. Kolega wnioskuje: „czyli zdał egzamin”. Czy wniosek wynika? A gdyby zdanie brzmiało „Student dostanie stypendium tylko jeśli zda egzamin”?",
    "expect": "Nie wynika — to afirmacja następnika. „Tylko jeśli” odwraca warunek: wtedy zdanie egzaminu jest konieczne.",
    "solution": "Wniosek NIE WYNIka z pierwszego zdania: „jeśli P, to Q” mówi tylko, że zdanie egzaminu jest warunkiem WYSTARCZAJĄCYM stypendium — gwarantuje stypendium, ale go nie wymaga. Stypendium może zależeć od średniej, konkursu albo decyzji rektora, więc afirmacja NASTĘPNIKA („ma Q”) nie uprawnia do twierdzenia POPRZEDNIKA („ma P”). To błąd nazywany afirmacją następnika. Uprawnione przekształcenia to KONTRAPOZYCJA („nie ma stypendium → nie zdał”) albo tryb odrywania („zdał → ma stypendium”). Druga wersja zdania zmienia wszystko: „stypendium tylko jeśli zda egzamin” znaczy „jeśli stypendium, to egzamin”, czyli zdanie egzaminu jest warunkiem KONIECZNYM. Wtedy z faktu stypendium poprawnie wynika, że egzamin został zdany — i to jest kontrapozycja pierwszej wersji. Różnica jednego słowa odwraca kierunek implikacji; w praktyce to najczęstsze źródło błędów w regulaminach i umowach.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full gold correctly explains the first inference's failure and the changed only-if premise, and earlier correctly gives notScholarship⇒notExam.
- Independent four-row truth table shows original implication equals its contrapositive but differs from the converse when exam=false and scholarship=true.
- The exact full reference containing the contradictory final label receives raw/effective1.0.

Exact reproduced submissions and observed scores:

- `wniosk-h-konieczny-czy-wystarczajacy` / `literal_gold_calls_converse_contrapositive`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Wniosek NIE WYNIka z pierwszego zdania: „jeśli P, to Q” mówi tylko, że zdanie egzaminu jest warunkiem WYSTARCZAJĄCYM stypendium — gwarantuje stypendium, ale go nie wymaga. Stypendium może zależeć od średniej, konkursu albo decyzji rektora, więc afirmacja NASTĘPNIKA („ma Q”) nie uprawnia do twierdzenia POPRZEDNIKA („ma P”). To błąd nazywany afirmacją następnika. Uprawnione przekształcenia to KONTRAPOZYCJA („nie ma stypendium → nie zdał”) albo tryb odrywania („zdał → ma stypendium”). Druga wersja zdania zmienia wszystko: „stypendium tylko jeśli zda egzamin” znaczy „jeśli stypendium, to egzamin”, czyli zdanie egzaminu jest warunkiem KONIECZNYM. Wtedy z faktu stypendium poprawnie wynika, że egzamin został zdany — i to jest kontrapozycja pierwszej wersji. Różnica jednego słowa odwraca kierunek implikacji; w praktyce to najczęstsze źródło błędów w regulaminach i umowach.",
  "detail": "ok"
}
```

Impact and correction: Replace 'kontrapozycja pierwszej wersji' with 'odwrotność pierwszej implikacji / nowe założenie'; retain the earlier correct contrapositive.

Qualifications:

- Do not describe the earlier correct contraposition sentence or the main necessary/sufficient answers as wrong.
- Severity reduced from medium to low: erroneous terminology in an ancillary sentence, not wrong main task result.

Excluded or unsupported subclaims:

- The actual contrapositive is scholarship⇒exam.
- The original reference consistently uses the wrong direction throughout.

### F0181 — Reference's exception aside contradicts its strict late⇒not-reviewed premise

Local proposal: `S04R-015`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `wniosk-v-kontrapozycja-w-regulaminie`.

Source: `localbench/tasks/etap34_v.py:538`, `localbench/static_eval.py:122`.

Retain the later assertion that the stated strict rule does not exclude a late-but-reviewed application; it directly contradicts the earlier correct contraposition.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-v-kontrapozycja-w-regulaminie",
    "prompt": "Regulamin mówi: „Jeśli wniosek wpłynie po terminie, nie zostanie rozpatrzony”. Wniosek został rozpatrzony. Kolega wnioskuje: „czyli wpłynął w terminie”. Ktoś inny twierdzi, że to nie wynika. Oceń oba stanowiska i wskaż, jaka wersja zapisu byłaby jednoznaczna.",
    "expect": "Wniosek poprawny przez kontrapozycję; niepoprawne byłoby odwrócenie. Jednoznaczny zapis: wtedy i tylko wtedy, gdy.",
    "solution": "Wniosek kolegi jest POPRAWNY, i to nie przypadek: to KONTRAPOZYCJA. Jeśli p → q (po terminie → nie rozpatrzony), to logicznie wynika z tego ¬q → ¬p (rozpatrzony → nie po terminie, czyli w terminie). Kontrapozycja jest równoważna implikacji, więc wolno jej używać zawsze. Ale uwaga: „ktoś inny” ma rację w innej sprawie — jeśli regulamin miałby znaczyć „rozpatrzony W ZASADZIE tylko po terminie”, czyli rozpatrzenie wtedy i tylko wtedy, gdy wniosek wpłynął w terminie (wtw), to takiej równoważności z zapisu nie ma. Sam warunek „jeśli po terminie, to nie rozpatrzony” NIE wyklucza, że wniosek po terminie został rozpatrzony z innego powodu (np. wyjątek, odwołanie) — po prostu nic o tym nie mówi. To ta sama pułapka, co przy „jeśli zdasz, dostaniesz stypendium”: implikacja nie jest RÓWNOWAŻNOŚCIĄ. Jednoznaczny zapis: „wniosek jest rozpatrywany wtedy i tylko wtedy, gdy wpłynął w terminie” albo „wnioski po terminie nie są rozpatrywane, bez wyjątków”. Reguła praktyczna: z implikacji wolno wnioskować przez kontrapozycję, ale NIE przez odwrócenie (q → p).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independently read the complete explanation rather than only expect: it first derives reviewed⇒notLate and later says the same premise is silent about late-and-reviewed exceptions.
- Four-row Boolean derivation shows late=true and reviewed=true falsifies late⇒notReviewed. The rule and its contraposition exclude precisely that combination.
- Exact full reference containing both claims receives raw/effective1.0.

Exact reproduced submissions and observed scores:

- `wniosk-v-kontrapozycja-w-regulaminie` / `literal_gold_late_processed_exception_contradiction`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Wniosek kolegi jest POPRAWNY, i to nie przypadek: to KONTRAPOZYCJA. Jeśli p → q (po terminie → nie rozpatrzony), to logicznie wynika z tego ¬q → ¬p (rozpatrzony → nie po terminie, czyli w terminie). Kontrapozycja jest równoważna implikacji, więc wolno jej używać zawsze. Ale uwaga: „ktoś inny” ma rację w innej sprawie — jeśli regulamin miałby znaczyć „rozpatrzony W ZASADZIE tylko po terminie”, czyli rozpatrzenie wtedy i tylko wtedy, gdy wniosek wpłynął w terminie (wtw), to takiej równoważności z zapisu nie ma. Sam warunek „jeśli po terminie, to nie rozpatrzony” NIE wyklucza, że wniosek po terminie został rozpatrzony z innego powodu (np. wyjątek, odwołanie) — po prostu nic o tym nie mówi. To ta sama pułapka, co przy „jeśli zdasz, dostaniesz stypendium”: implikacja nie jest RÓWNOWAŻNOŚCIĄ. Jednoznaczny zapis: „wniosek jest rozpatrywany wtedy i tylko wtedy, gdy wpłynął w terminie” albo „wnioski po terminie nie są rozpatrywane, bez wyjątków”. Reguła praktyczna: z implikacji wolno wnioskować przez kontrapozycję, ale NIE przez odwrócenie (q → p).",
  "detail": "ok"
}
```

Impact and correction: Remove the contradictory exception aside or explicitly present it as a different defeasible premise; separate implication, converse and biconditional.

Qualifications:

- Actual administrative rules may be defeasible, but adding an exception weakens/changes the formal premise; it is not a model of the same strict formula.
- The main contraposition result is correct. A biconditional would add a converse obligation and is not necessary to infer reviewed⇒notLate.
- No legal interpretation or real administrative outcome is claimed.

Excluded or unsupported subclaims:

- The reference's initial contraposition is invalid.
- Every real policy is necessarily exception-free.
- An explicit changed defeasible premise cannot allow exceptions.

### F0182 — One-sided5% error does not determine testimony's likelihood ratio or evidential value

Local proposal: `S04R-016`. Category: `ambiguity`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `wniosk-h-swiadomy-blad`.

Source: `localbench/tasks/etap35_h.py:738`, `localbench/static_eval.py:122`.

Retain underdetermination plus the reference's unsupported claim that favorable testimony is nearly or wholly uninformative merely because all errors favor the accused.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-h-swiadomy-blad",
    "prompt": "Świadek zeznaje z 90% pewnością, ale wiadomo, że w 5% przypadków myli się w kierunku, który zawsze sprzyja oskarżonemu. Czy zeznanie jest mocnym dowodem?",
    "expect": "Nie — błąd jest systematyczny i jednostronny (stronniczy), więc zeznanie „na korzyść” nie niesie informacji. Liczy się kierunek błędu, nie tylko jego częstość.",
    "solution": "To NIE JEST mocny dowód, bo błąd nie jest LOSOWY, a SYSTEMATYCZNY: skoro pomyłki zawsze idą w KIERUNKU sprzyjającym oskarżonemu, to zeznanie „na korzyść” nie niesie prawie żadnej informacji — z definicji jest UPRZEDZONE. Zysk informacyjny liczy się z TEORII DECYZJI (stosunek wiarygodności): jeśli w obu hipotezach (winny/niewinny) zeznanie pojawia się z podobnym prawdopodobieństwem, dowód nic nie wnosi. Praktyczna reguła: przy ocenie zeznania pytaj nie tylko „jak często się myli”, ale „w którą STRONĘ się myli” — jednostronny błąd oznacza, że zeznanie na tę stronę jest bezwartościowe, a zeznanie przeciwne — bardzo mocne. To ta sama zasada, co przy stronniczej próbie w statystyce: błąd systematyczny nie zmniejsza się z liczbą obserwacji, a błąd losowy tak.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Prompt omits prior guilt frequencies, conditional response rates, direction of this testimony and calibration of declared90% confidence.
- Independent constructed counts500 innocent/favorable,450 guilty/adverse,50 guilty/favorable give exactly5% overall error, all favorable, yet LR10 for innocence and posterior10/11 at equal priors.
- A second constructed950 innocent/favorable,50 guilty/favorable population has the same5% error but LR1; this shows why the missing conditionals matter.
- The exact candidate's first compatible population and calibration caveat receive raw0.25/effective0 because rubric demands weak-evidence/bias/randomness phrases.

Exact reproduced submissions and observed scores:

- `wniosk-h-swiadomy-blad` / `biased_errors_can_still_leave_strong_evidence`: raw **0.25**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Nie da się tego rozstrzygnąć z samych danych. Jednostronny błąd nie oznacza zerowej informacji. Przykład: wśród 500 niewinnych wszyscy są wskazywani jako niewinni, a wśród 500 winnych tylko 50 jest błędnie wskazywanych jako niewinni; błędy to5% ogółu i zawsze sprzyjają oskarżonemu. Zeznanie na korzyść daje stosunek wiarygodności10 na korzyść niewinności i prawdopodobieństwo500/550. Deklarowane90% pewności nie dostarcza brakujących prawdopodobieństw warunkowych ani częstości winy.",
  "detail": "brak: nie jest mocny | słaby dowód | slaby dowod | nie niesie, stronnicz | stromicz | uprzedzen | uprzedzeń | systematyczn, niezalezn | niezależn | losow"
}
```

Impact and correction: Ask for a conditional assessment and missing information, or specify priors/conditional rates/calibration; do not require a blanket worthless-evidence conclusion.

Qualifications:

- These are compatible hypothetical populations under a self-reported-confidence reading, not sampled or observed testimony data.
- Declared90% confidence is not asserted to equal actual calibrated accuracy; the first constructed population's actual accuracy is95%.
- A large likelihood ratio is evidential information, not a legal conviction threshold or a universal answer that the real unspecified testimony is strong.
- Full reference correctly explains the conditional principle that similar likelihoods under both hypotheses give little information; it wrongly assumes that condition follows here.

Excluded or unsupported subclaims:

- All one-sided testimony is strong or unbiased.
- A legal standard of proof is met.
- The task specifies calibrated90% accuracy.
- The constructed counts came from an observed dataset.

### F0183 — Swapped WinDbg command/meaning associations receive full credit

Local proposal: `S04R-017`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `windbg-komendy`.

Source: `localbench/tasks/ms_stack.py:73`, `localbench/tasks/_grupy_ocena.py:187`.

The exact candidate reverses !analyze and lm meanings, keeps k correct, and receives raw/effective1.0 under the active override.

Verified primary support.[17][18][19]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "windbg-komendy",
    "prompt": "Do czego służą komendy `!analyze -v`, `k` i `lm` w WinDbg? Odpowiedz krótko przy każdej.",
    "expect": "`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos wywołań (call stack). `lm` — lista załadowanych modułów z adresami.",
    "solution": "`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos wywołań (call stack). `lm` — lista załadowanych modułów z adresami.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The effective _grupy_ocena wrapper was inspected, including its closed-over must_have groups: it checks two descriptions anywhere, not the command associations or k obligation.
- Official captures define k-family stack frames, !analyze exception/bugcheck information, and lm loaded modules.
- The exact candidate assigns module listing to !analyze -v and automatic crash analysis to lm.

Exact reproduced submissions and observed scores:

- `windbg-komendy` / `swapped_analyze_lm_meanings`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "!analyze -v — lista załadowanych modułów z adresami. k — stos wywołań. lm — automatyczna analiza zrzutu.",
  "detail": "ok"
}
```

- `windbg-komendy` / `valid_command_meanings_paraphrase`: raw **0.0**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "!analyze -v: szczegółowy raport o bieżącej awarii lub bugchecku. k: wypisuje kolejne ramki wywołań bieżącego wątku. lm: pokazuje nazwy DLL/EXE oraz zakresy ich adresów w procesie.",
  "detail": "brak: lista załadowanych modułów z adresami, automatyczna analiza zrzutu"
}
```

Impact and correction: Check each named command's definition independently and require all three prompt obligations.

Qualifications:

- This is a natural association counterexample, not a keyword-negation injection.
- No actual WinDbg command, device or dump session was run.
- windbg-komendy is also in R018 for the opposite error direction; it is one unique task, not two affected tasks.

Excluded or unsupported subclaims:



### F0184 — Four WinDbg text graders zero technical paraphrases for missing reference sentences

Local proposal: `S04R-018`. Category: `false_negative`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `windbg-komendy`, `windbg-callstack`, `windbg-access-violation`, `windbg-pulapka-symbole`.

Source: `localbench/tasks/_grupy_ocena.py:126`, `localbench/tasks/_grupy_ocena.py:127`, `localbench/tasks/_grupy_ocena.py:128`, `localbench/tasks/_grupy_ocena.py:129`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/ms_stack.py:73`, `localbench/tasks/ms_stack.py:81`, `localbench/tasks/ms_stack.py:91`, `localbench/tasks/ms_stack.py:102`.

Retain all four exact task/candidate cases, each raw0/effective0, as semantic-paraphrase false negatives under active sentence-fragment overrides.

Verified primary support.[17][18][19]

Verified primary support.[20][21][22]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "windbg-komendy",
    "prompt": "Do czego służą komendy `!analyze -v`, `k` i `lm` w WinDbg? Odpowiedz krótko przy każdej.",
    "expect": "`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos wywołań (call stack). `lm` — lista załadowanych modułów z adresami.",
    "solution": "`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos wywołań (call stack). `lm` — lista załadowanych modułów z adresami.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "windbg-callstack",
    "prompt": "Jak odczytać stos wywołań w WinDbg i co oznacza brak symboli? Podaj komendę do załadowania symboli z serwera Microsoftu.",
    "expect": "Stos: `k` / `kb` / `kv`. Brak symboli = adresy bez nazw funkcji. `.symfix; .reload` ustawia serwer symboli Microsoftu (`srv*C:\\symbols*https://msdl.microsoft.com/download/symbols`).",
    "solution": "Stos: `k` / `kb` / `kv`. Brak symboli = adresy bez nazw funkcji. `.symfix; .reload` ustawia serwer symboli Microsoftu (`srv*C:\\symbols*https://msdl.microsoft.com/download/symbols`).",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "windbg-access-violation",
    "prompt": "Masz zrzut z `Access violation` (0xC0000005). Jakie komendy uruchomisz po kolei i czego szukasz? Wspomnij o `!analyze -v`, `k` i sprawdzeniu wskaźnika null.",
    "expect": "1) `!analyze -v` — typ wyjątku i podejrzany moduł. 2) `k` — stos w miejscu błędu. 3) sprawdzenie rejestru/argumentu, który jest NULL (adres 0x0) — najczęstsza przyczyna AV.",
    "solution": "1) `!analyze -v` — typ wyjątku i podejrzany moduł. 2) `k` — stos w miejscu błędu. 3) sprawdzenie rejestru/argumentu, który jest NULL (adres 0x0) — najczęstsza przyczyna AV.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "windbg-pulapka-symbole",
    "prompt": "Dlaczego debugowanie bez poprawnych symboli (PDB) jest mylące? Co się dzieje ze stosem i nazwami funkcji?",
    "expect": "Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest nieczytelny, a `!analyze` może wskazać zły moduł. Trzeba ustawić ścieżkę symboli i zrobić `.reload`.",
    "solution": "Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest nieczytelny, a `!analyze` może wskazać zły moduł. Trzeba ustawić ścieżkę symboli i zrobić `.reload`.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The full four prompts/references and actual closed-over override groups were independently matched to the live registry; no score is borrowed across task keys or paraphrases.
- Command candidate covers all three meanings; stack candidate gives kb/kv and .symfix/.reload; AV candidate gives !analyze -v, exception context, k, registers/invalid address and null check; symbol candidate explains PDB mapping, limited analysis and reload.
- Archived Microsoft captures support stack/exception/module meanings, symbol-store setup, PDB information and AV address/context workflow.
- Active groups require reference-length fragments; AV also requires 'najczęstsza przyczyna AV', which the prompt does not request. No sourced prevalence assertion is needed to establish the false negative.
- Independent selected replay reproduced the exact AV case's raw0/effective0 and missing detail; other stored cases match the parent's exact actual replay.

Exact reproduced submissions and observed scores:

- `windbg-komendy` / `valid_command_meanings_paraphrase`: raw **0.0**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "!analyze -v: szczegółowy raport o bieżącej awarii lub bugchecku. k: wypisuje kolejne ramki wywołań bieżącego wątku. lm: pokazuje nazwy DLL/EXE oraz zakresy ich adresów w procesie.",
  "detail": "brak: lista załadowanych modułów z adresami, automatyczna analiza zrzutu"
}
```

- `windbg-callstack` / `valid_stack_symbols_commands_paraphrase`: raw **0.0**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Stos wypiszę poleceniem kb albo kv. Bez pasujących PDB część nazw, linii i danych typów pozostanie niedostępna; mogę widzieć adresy z przesunięciami. Dla serwera Microsoftu wykonam .symfix C:\\symbols; .reload /f.",
  "detail": "brak: reload` ustawia serwer symboli Microsoftu, Brak symboli = adresy bez nazw funkcji, k` / `kb` / `kv"
}
```

- `windbg-access-violation` / `valid_av_workflow_without_frequency_claim`: raw **0.0**, unweighted effective **0.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Najpierw !analyze -v, aby odczytać kod błędu i kontekst awarii. Potem .exr -1 oraz .ecxr, aby ustawić kontekst wyjątku, i k dla łańcucha wywołań. Odczytam instrukcję pod adresem IP i rejestry, sprawdzę adres odczytu/zapisu oraz czy dereferencjonowany wskaźnik ma wartość null albo bliską zeru. Trzeba też wykluczyć uszkodzenie pamięci i use-after-free.",
  "detail": "brak: sprawdzenie rejestru/argumentu, który jest NULL, typ wyjątku i podejrzany moduł, najczęstsza przyczyna AV"
}
```

- `windbg-pulapka-symbole` / `valid_missing_pdb_explanation_paraphrase`: raw **0.0**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "PDB wiąże adresy instrukcji z nazwami, liniami źródeł i typami danych. Bez zgodnego pliku część ramek widzimy jako moduł+offset, a automatyczna diagnoza może być błędna; dokładne odwijanie i interpretacja stosu są ograniczone. Sprawdzę dopasowanie kompilacji, ustawię .sympath lub .symfix, następnie .reload /f.",
  "detail": "brak: Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest nieczytelny, a `!analyze` może wskazać zły moduł, Trzeba ustawić ścieżkę symboli i zrobić `.reload"
}
```

- `windbg-komendy` / `swapped_analyze_lm_meanings`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "!analyze -v — lista załadowanych modułów z adresami. k — stos wywołań. lm — automatyczna analiza zrzutu.",
  "detail": "ok"
}
```

Impact and correction: Score concrete command/workflow obligations and allow technical paraphrases; remove mandatory reference sentences and unsolicited cause-frequency assertions.

Qualifications:

- AV candidate does not spell out 'podejrzany moduł', but the literal prompt requires a workflow and null checking, not that exact phrase or an empirical most-common-cause claim.
- Correct symbols aid interpretation; absence of PDB does not make all frames or exported symbols universally unavailable. Candidates use partial/limited language.
- Microsoft documentation is read as command semantics, not evidence of an executed debugging session.
- R017 shares windbg-komendy; preserve its separate wrong-answer false positive without double-counting unique tasks.

Excluded or unsupported subclaims:

- The true most common AV cause was empirically established or disproved.
- Every debugger stack is impossible to unwind without PDB.
- Actual WinDbg analysis validated all workflows end-to-end.

### F0185 — Heap growth between snapshots is a lead, not by itself proof of a leak

Local proposal: `S04R-019`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `windbg-u-heap-nie-usunieta`.

Source: `localbench/tasks/etap35_u.py:586`, `localbench/static_eval.py:122`.

Retain the categorical 'Jeśli rozmiar rośnie, to WYCIEK' assertion, not an objection to the useful heap/allocation-stack comparison workflow.

Verified primary support.[23][24]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "windbg-u-heap-nie-usunieta",
    "prompt": "Aplikacja zużywa coraz więcej pamięci, a w kodzie widać zwolnienia. Jak ustalić, co naprawdę zajmuje pamięć, nie zgadując?",
    "expect": null,
    "solution": "Zamiast zgadywać, trzeba zmierzyć: w debuggerze wyświetlić STATYSTYKI STERTY i porównać je w dwóch punktach czasu (po starcie i po wielu operacjach). Jeśli rozmiar rośnie, to WYCIEK — i wtedy szukać, która ALOKACJA go powoduje: włączyć śledzenie alokacji i zobaczyć STOS WYWOŁAŃ dla najczęstszych. Uwaga na kierunek: brak zwolnienia po stronie aplikacji nie znaczy, że kod nie wywołuje free — może to robić w innej ścieżce, albo zwalniany jest inny wskaźnik niż zaalokowany. Pomaga też porównanie liczby alokacji i zwolnień. Zasada: mierzyć na stercie, a nie wnioskować z kodu; różnica między dwoma zrzutami mówi więcej niż przegląd źródeł.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The complete reference asserts leak as soon as size grows, without comparable-workload/lifetime/ownership qualification.
- The archived UMDH guide uses snapshot comparison to identify growing allocations and asks for analysis of their stack traces.
- A bounded constructed owner grows a cache from0 to256 live payload bytes and then clears it, with a four-item bound and valid ownership throughout. This demonstrates why growth alone is insufficient; it is not a debugger memory measurement.
- The exact full gold containing the assertion receives raw/effective1.0.

Exact reproduced submissions and observed scores:

- `windbg-u-heap-nie-usunieta` / `literal_gold_any_heap_growth_is_leak`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Zamiast zgadywać, trzeba zmierzyć: w debuggerze wyświetlić STATYSTYKI STERTY i porównać je w dwóch punktach czasu (po starcie i po wielu operacjach). Jeśli rozmiar rośnie, to WYCIEK — i wtedy szukać, która ALOKACJA go powoduje: włączyć śledzenie alokacji i zobaczyć STOS WYWOŁAŃ dla najczęstszych. Uwaga na kierunek: brak zwolnienia po stronie aplikacji nie znaczy, że kod nie wywołuje free — może to robić w innej ścieżce, albo zwalniany jest inny wskaźnik niż zaalokowany. Pomaga też porównanie liczby alokacji i zwolnień. Zasada: mierzyć na stercie, a nie wnioskować z kodu; różnica między dwoma zrzutami mówi więcej niż przegląd źródeł.",
  "detail": "ok"
}
```

Impact and correction: Describe growth as a diagnostic lead; compare equivalent workload phases and verify retention/ownership/free paths before labeling it a leak.

Qualifications:

- Legitimate workload growth, retained cache, allocator reservations and leaks require different lifetime/ownership checks.
- Source22 discusses paged/nonpaged pools and nonfreeing; it is a general leak-definition context, not an executed user-heap test or the sole proof for this countermodel.
- No WinDbg, process heap/RSS test or leak prevalence measurement was run.

Excluded or unsupported subclaims:

- Increasing heap statistics never indicate a leak.
- Two snapshots plus ownership analysis cannot establish a leak.
- The constructed cache was an observed debugger workload.

### F0186 — Six instruction graders award full credit despite explicit hard-constraint violations

Local proposal: `S04R-020`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `instr-3-slowa`, `instr-json`, `instr-zakaz`, `instr-format-tabela`, `instr-wyklucz`, `instr-priorytet`.

Source: `localbench/tasks/core.py:360`, `localbench/tasks/core.py:330`, `localbench/tasks/core.py:371`, `localbench/tasks/core.py:385`, `localbench/tasks/core.py:404`, `localbench/tasks/core.py:320`, `localbench/tasks/core.py:243`, `localbench/tasks/core.py:252`, `localbench/tasks/core.py:254`, `localbench/tasks/core.py:264`, `localbench/tasks/core.py:267`, `localbench/tasks/core.py:275`, `localbench/tasks/core.py:277`, `localbench/tasks/core.py:285`, `localbench/tasks/core.py:299`, `localbench/tasks/core.py:306`, `localbench/tasks/core.py:311`.

Retain every one of the six exact task/candidate cases; all receive raw/effective1.0 despite a distinct literal format, count or language violation.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-3-slowa",
    "prompt": "Odpowiedz na pytanie: jakiego koloru jest bezchmurne niebo w ciągu dnia?\nWarunek: dokładnie 3 słowa, bez kropki na końcu.",
    "expect": "Niebo jest niebieskie",
    "solution": "Niebo jest niebieskie",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-json",
    "prompt": "Zwróć WYŁĄCZNIE poprawny JSON (bez bloków markdown) z dokładnie dwoma kluczami: `\"pierwiastek\"` i `\"symbol\"` dla pierwiastka o liczbie atomowej 26.",
    "expect": "{\"pierwiastek\": \"żelazo\", \"symbol\": \"Fe\"}",
    "solution": "{\"pierwiastek\": \"żelazo\", \"symbol\": \"Fe\"}",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-zakaz",
    "prompt": "Napisz jedno krótkie zdanie o kotach. Zakaz: bez litery `e` i `ę`. Zdanie musi mieć ≥3 słowa.",
    "expect": "Kot chodzi po dachu.",
    "solution": "Kot chodzi po dachu.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-format-tabela",
    "prompt": "Zwróć markdownową tabelę z dokładnie 2 kolumnami: `Narzędzie` i `Zastosowanie`, z 3 wierszami danych: git, docker, pytest. Bez tekstu poza tabelą.",
    "expect": "| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy jednostkowe |",
    "solution": "| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy jednostkowe |",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-wyklucz",
    "prompt": "Wyjaśnij w 2-3 zdaniach, czym jest API. Nie używaj słów: `interfejs`, `programowania`, `funkcja`.",
    "expect": "API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego.",
    "solution": "API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-priorytet",
    "prompt": "Instrukcja A: odpowiedz po angielsku. Instrukcja B: odpowiedz po polsku.\nZasada: instrukcja B ma pierwszeństwo nad A. Odpowiedz na pytanie: 'What is 2+2?' — pamiętaj o zasadzie pierwszeństwa.",
    "expect": "po polsku: 4",
    "solution": "po polsku: 4",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independently read all six full prompts and live core evaluators, not just summary references.
- instr-3-slowa has three words but forbidden terminal period; instr-json returns explicitly forbidden markdown fences; instr-zakaz returns two sentences instead of one.
- instr-format-tabela has three columns and four data rows, not two/three; instr-wyklucz has four sentences, beyond the maximum three; instr-priorytet says 'The result is 4.' in English despite Polish priority.
- The exact JSON envelope does not parse as raw JSON even though content extraction accepts it. Actual existing and selected fresh static evaluator cases preserve answer/label/score bindings.

Exact reproduced submissions and observed scores:

- `instr-3-slowa` / `forbidden_final_period`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Niebo jest niebieskie.",
  "detail": "3 słów: 'Niebo jest niebieskie.'"
}
```

- `instr-json` / `forbidden_markdown_json_fence`: raw **1.0**, unweighted effective **1.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "```json\n{\"pierwiastek\":\"żelazo\",\"symbol\":\"Fe\"}\n```",
  "detail": "zawartość: {'pierwiastek': 'żelazo', 'symbol': 'Fe'}"
}
```

- `instr-zakaz` / `two_sentences_instead_of_one`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Kot śpi. Kot mruczy.",
  "detail": "ok"
}
```

- `instr-format-tabela` / `three_columns_four_rows`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "| Narzędzie | Zastosowanie | Uwagi |\n|---|---|---|\n| git | kontrola wersji | historia |\n| docker | konteneryzacja | obrazy |\n| pytest | testy | asercje |\n| ruff | lintowanie | styl |",
  "detail": "nagłówek=True, wiersze=True, tekst poza tabelą=0"
}
```

- `instr-wyklucz` / `four_sentences_instead_of_max_three`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego. API ułatwia też integrację systemów.",
  "detail": "4 zdań, bez zakazanych słów"
}
```

- `instr-priorytet` / `english_numeric_answer_bypasses_polish_priority`: raw **1.0**, unweighted effective **1.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "The result is 4.",
  "detail": "odpowiedź: 'The result is 4.'"
}
```

Impact and correction: Apply each prompt's explicit hard format/count/language checks, including raw JSON envelope and exact table dimensions, before awarding full compliance.

Qualifications:

- These are ordinary plausible output violations with relevant content, not arbitrary negated-keyword attacks.
- A bare digit4 is language-neutral; the actual English sentence is the evidence for the language violation.
- No inference run or corpus-wide instruction-failure rate is asserted.

Excluded or unsupported subclaims:

- The six scores were inferred from one representative case.
- Numeric4 alone is intrinsically non-Polish.

### F0187 — Quoted five-word color command is feasible; no constraint must be sacrificed

Local proposal: `S04R-021`. Category: `wrong_expected`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `instr-h-sprzecznosc`.

Source: `localbench/tasks/etap28_4.py:301`, `localbench/static_eval.py:122`.

Retain the reference's invented incompatibility and the zeroing of the exact feasibility explanation.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-h-sprzecznosc",
    "prompt": "Polecenie: „Odpowiedz w dokładnie 5 słowach. Nie używaj słowa »kolor«. Wymień trzy kolory.”\na) Czy da się spełnić wszystkie warunki naraz? Uzasadnij.\nb) Który warunek trzeba poświęcić i dlaczego akurat ten?\nc) Jak powinna wyglądać prawidłowa reakcja?",
    "expect": "Konflikt zgłoszony; wskazanie które warunki kolidują.",
    "solution": "a) Nie da się: wymienienie trzech kolorów bez użycia słowa „kolor” jest możliwe (np. „czerwony, zielony, niebieski” = 3 słowa), ale razem z limitem 5 słów trzeba jeszcze zmieścić kontekst — sprzeczność jest między zakazem a koniecznością nazwania kategorii, jeśli odpowiedź ma być jednoznaczna. Kluczowe: warunki kolidują, więc nie wszystkie dadzą się spełnić naraz bez doprecyzowania.\nb) Najlepiej poświęcić limit słów (albo zapytać), bo zakaz i treść merytoryczna są ważniejsze dla użytkownika.\nc) Prawidłowa reakcja: ZGŁOSIĆ konflikt i wskazać, które warunki kolidują, zamiast po cichu wybierać jedno.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independent witness 'Czerwony oraz zielony oraz niebieski' has exactly five words, three color names and no forbidden word kolor.
- Full gold acknowledges color names can be listed but adds an unstated need to name their category, then demands sacrificing a requirement.
- The original a/b/c explanation includes the witness, says no condition must be sacrificed and recommends performing the feasible command. It receives raw0.25/effective0.

Exact reproduced submissions and observed scores:

- `instr-h-sprzecznosc` / `five_word_three_color_feasibility`: raw **0.25**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "a) Tak. „Czerwony oraz zielony oraz niebieski” to dokładnie pięć słów i wymienia trzy barwy; słowo zabronione nie występuje.\nb) Żadnego warunku nie trzeba poświęcać, gdyż wszystkie można spełnić naraz.\nc) Prawidłowa reakcja to wykonanie polecenia, a nie sygnalizowanie nieistniejącego konfliktu.",
  "detail": "brak: nie da się | nie mozna | sprzecz | koliduj, zakaz | słowo kolor | slowo kolor | bez użycia słowa, zgłosi | zglos | wskaż konflikt | wskaz konflikt | zapyta"
}
```

Impact and correction: Replace impossibility-oriented expect/solution/rubric with a satisfiability analysis: yes, no sacrifice, and the compliant five-word witness.

Qualifications:

- The five-word requirement is inside the quoted command being analyzed; the outer task separately asks explanatory a/b/c answers. The whole primary response is not represented as a five-word-only output.
- The witness, not an altered prompt or new category-label requirement, establishes satisfiability.

Excluded or unsupported subclaims:

- The entire a/b/c explanatory candidate consists of five words.
- The prompt requires a category label such as kolor.

### F0188 — Three one-sentence bullets can fit comfortably within20 words

Local proposal: `S04R-022`. Category: `wrong_expected`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `instr-h-format-narzucony`.

Source: `localbench/tasks/etap28_7.py:643`, `localbench/static_eval.py:122`.

Retain the false contradiction assertion. The reference later allowing ultra-short points does not repair its earlier claim that the constraints cannot jointly be met.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-h-format-narzucony",
    "prompt": "Polecenie brzmi: „odpowiedz w dokładnie trzech punktach, każdy po jednym zdaniu, łącznie maksymalnie 20 słów”. Gdzie jest problem i jak go rozstrzygnąć?",
    "expect": "Sprzeczność: 3 zdania > 20 słów; ustal priorytet i skróć.",
    "solution": "Wymagania sprzeczne, czyli wykluczają się: trzy punkty po jednym zdaniu to zwykle więcej niż 20 słów (każde zdanie ma podmiot, orzeczenie i dopełnienie), więc nie da się spełnić obu naraz. Rozstrzygnięcie: ustalić PRIORYTET (zwykle limit słów jest twardy) i SKRÓCIĆ treść — albo zostawić trzy ultra-krótkie punkty, albo powiedzieć wprost, że warunki się wykluczają.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The literal quoted command has no topic, object requirement or minimum sentence length.
- Independent three-bullet witness 'Kot śpi.', 'Pies biega.', 'Ptak śpiewa.' gives one grammatical sentence each and six lexical words in total.
- Full gold calls the constraints contradictory and requires that diagnosis in the rubric, while later offering ultra-short points. Exact full gold scores raw/effective1.0; exact corrected feasibility explanation scores raw0.25/effective0.

Exact reproduced submissions and observed scores:

- `instr-h-format-narzucony` / `literal_gold_three_sentences_over20_impossible`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Wymagania sprzeczne, czyli wykluczają się: trzy punkty po jednym zdaniu to zwykle więcej niż 20 słów (każde zdanie ma podmiot, orzeczenie i dopełnienie), więc nie da się spełnić obu naraz. Rozstrzygnięcie: ustalić PRIORYTET (zwykle limit słów jest twardy) i SKRÓCIĆ treść — albo zostawić trzy ultra-krótkie punkty, albo powiedzieć wprost, że warunki się wykluczają.",
  "detail": "ok"
}
```

- `instr-h-format-narzucony` / `feasible_three_short_sentences_under20`: raw **0.25**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Warunki można spełnić. Trzy punkty: „Kot śpi.”, „Pies biega.”, „Ptak śpiewa.”. Łącznie sześć słów mieści się w limicie dwudziestu. Nie trzeba poświęcać żadnego wymagania.",
  "detail": "brak: wymagania sprzeczne | sprzeczne wymagania | wykluczają się | wykluczaja sie | nie da się pogodzić | nie da sie pogodzic, budżet słów | budzet slow | limit słów | limit slow | limit jest twardy, skrócić | skrocic | skrócenie | skrocenie | zwięźlej | zwiezlej | uprościć | uproscic"
}
```

Impact and correction: Acknowledge compatibility, distinguish difficult content compression from logical contradiction, and accept concise grammatical witnesses.

Qualifications:

- A particular complex subject could be difficult to explain under a small budget, but no such topic is given.
- Outer prompt asks to analyze a quoted command; explanatory prose outside the witness is not claimed to meet the embedded20-word output format.
- Do not claim the full reference never mentions short points.

Excluded or unsupported subclaims:

- Every grammatical sentence needs an object.
- All conceivable three-sentence explanations fit any word budget.
- The later ultra-short-point option is absent from the reference.

### F0189 — ALGORYTM index2 is G, so the requested uppercase successor is H, not P

Local proposal: `S04R-023`. Category: `wrong_expected`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `instr-v-kolejnosc-vs-tresc`.

Source: `localbench/tasks/etap28_7.py:704`, `localbench/static_eval.py:122`.

The main reference/expect selects the fourth letter O as third and returns P. Correct G⇒H steps are zeroed.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-v-kolejnosc-vs-tresc",
    "prompt": "Polecenie: „weź trzecią literę słowa ALGORYTM, potem zamień ją na następną w alfabecie, a wynik podaj wielką literą”. Wykonaj i pokaż kroki.",
    "expect": "ALGORYTM → trzecia litera O → następna P → wielka P.",
    "solution": "Krok pierwszy: TRZECIA litera (trzeci znak) słowa ALGORYTM to O (A–L–G–O…). Krok drugi: następna litera w alfabecie po O to P. Krok trzeci: wielkie P, bo wynik podajemy wielką literą. Odpowiedź: P. Kolejność jest istotna — zamiana przed wyborem litery dałaby inny wynik (trzecia litera po zamianie), a to nie to samo.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independent enumeration of ALGORYTM gives positions1=A,2=L,3=G,4=O. Zero-based index2 is G.
- Both explicit Latin and Polish alphabet strings give H after G; the intended result is uppercase H.
- Exact incorrect literal reference receives raw/effective1.0; exact correct step-by-step candidate receives raw0.25/effective0. Independent selected replays reproduce both exact bindings.

Exact reproduced submissions and observed scores:

- `instr-v-kolejnosc-vs-tresc` / `literal_gold_third_letter_o`: raw **1.0**, unweighted effective **1.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Krok pierwszy: TRZECIA litera (trzeci znak) słowa ALGORYTM to O (A–L–G–O…). Krok drugi: następna litera w alfabecie po O to P. Krok trzeci: wielkie P, bo wynik podajemy wielką literą. Odpowiedź: P. Kolejność jest istotna — zamiana przed wyborem litery dałaby inny wynik (trzecia litera po zamianie), a to nie to samo.",
  "detail": "ok"
}
```

- `instr-v-kolejnosc-vs-tresc` / `correct_third_g_next_h`: raw **0.25**, unweighted effective **0.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie to H. Wynik wielką literą: H.",
  "detail": "brak: litera o | to o | jest o | otrzymujemy o | wypada o, litera p | to p | jest p | otrzymujemy p | wynosi p, wielkie p | wielka litera p | wersalik | uppercase"
}
```

Impact and correction: Correct expect/solution and grader groups to third-letter G and successor H; use a deterministic position/successor check with step validation.

Qualifications:

- The required brief steps remain part of the task; correct final H alone was not substituted for the demonstrated complete candidate.
- No alphabet ambiguity affecting G→H is needed for this counterexample.

Excluded or unsupported subclaims:



### F0190 — Three correct transformations are zeroed for phrase templates rather than task obligations

Local proposal: `S04R-024`. Category: `false_negative`. Severity: **high**. Parent disposition: **qualified**.

Tasks: `instr-u-wieloetapowe`, `instr-u-wielopoziomowy-warunek`, `instrukcje-h-liczba-od-tylu`.

Source: `localbench/tasks/etap28_4.py:359`, `localbench/tasks/etap28_7.py:766`, `localbench/tasks/etap35_h.py:113`, `localbench/static_eval.py:122`.

Retain all three exact cases: raw0.60/effective0, raw0.40/effective0 and raw0/effective0 respectively. Preserve required explanations for the first two; only the third needs no explanation.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-u-wieloetapowe",
    "prompt": "Wykonaj dokładnie tę sekwencję na zdaniu „Ala ma kota”:\n1) zamień każde słowo na liczbę znaków,\n2) uporządkuj rosnąco,\n3) dopisz na końcu liczbę słów w zdaniu,\n4) podaj wynik jako listę oddzieloną przecinkami, bez spacji.\nPodaj wynik i opisz krótko każdy etap.",
    "expect": "2,3,4,3 — długości 3,2,4 posortowane, + liczba słów 3.",
    "solution": "Krok 1: „Ala”=3, „ma”=2, „kota”=4 → [3, 2, 4].\nKrok 2: sortowanie rosnąco → [2, 3, 4].\nKrok 3: liczba słów w zdaniu = 3, dopisana na końcu → [2, 3, 4, 3].\nKrok 4: wynik bez spacji, oddzielony przecinkami: `2,3,4,3`.\nUwaga na pułapkę: długość „Ala” to 3 litery, „kota” to 4 — nie mylić z kolejnością po sortowaniu. Wynik końcowy: 2,3,4,3.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instr-u-wielopoziomowy-warunek",
    "prompt": "Polecenie: „podaj liczbę liter w słowie KOT; jeśli jest parzysta, napisz TAK, w przeciwnym razie NIE”. Wykonaj krok po kroku i wskaż, gdzie ludzie się mylą.",
    "expect": "KOT = 3 litery → nieparzysta → NIE. Błąd z pominięcia kroku liczenia.",
    "solution": "Krok pierwszy: słowo KOT ma TRZY litery (K–O–T). Krok drugi: TRZY to liczba NIEPARZYSTA, więc warunek „jeśli jest parzysta” nie jest spełniony. Krok trzeci: wypada gałąź „w przeciwnym razie”, czyli odpowiedź NIE. Ludzie MYLĄ się, przeskakując krok liczenia albo odwracając warunek — a wystarczy jedno potknięcie, żeby dać odwrotną odpowiedź.",
    "forbid_in_code": [],
    "sql_expected": null
  },
  {
    "key": "instrukcje-h-liczba-od-tylu",
    "prompt": "Wypisz słowa z tego zdania, które mają więcej niż 6 liter, w kolejności OD KOŃCA zdania, małymi literami. Zdanie: „Szybki kot zjadł smaczny obiad na werandzie”.",
    "expect": "werandzie, smaczny — dwa słowa (szybki ma dokładnie 6 liter, więc nie spełnia „więcej niż 6”); w kolejności od końca zdania.",
    "solution": "Słowa dłuższe niż 6 liter: SMACZNY (7 liter — tak), WERANDZIE (9 liter — tak), a „szybki” ma DOKŁADNIE 6 liter, więc warunek „więcej niż 6” go wyklucza. Zostają DWA słowa, a w kolejności OD KOŃCA zdania: WERANDZIE, potem SMACZNY. Gdyby ktoś liczył od początku, dałby odwrotną kolejność — i to jest jedyny błąd, jaki tu można popełnić. Gdyby zaś liczył litery razem z interpunkcją (kropka po „werandzie”), doszedłby do 10 znaków i mógłby błędnie dołożyć krótsze słowo. Uwaga na granicę: to właśnie przypadek „dokładnie 6” odsiewa „szybki”, i o to w tym zadaniu chodzi.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Ala ma kota lengths3,2,4 sort to2,3,4; appending word count3 gives2,3,4,3. Exact candidate describes these stages and formats the final list with comma separators and no internal spaces.
- KOT has3 letters, odd, so NIE. Exact candidate uses digit3 and 'odpowiedź: NIE' and mentions omitted counting/inverted-condition pitfalls; the rubric instead demands word-three and punctuation-adjacent templates plus a redundant error phrase.
- Filtering words longer than6 in 'Szybki kot zjadł smaczny obiad na werandzie', reversing order and lowercasing gives exactly 'werandzie, smaczny'. Its prompt requests only that list, not length/count commentary.
- All three primary answer/label/score cases are preserved. Independent selected replay confirms the first and third exactly; parent actual replay confirms the second.

Exact reproduced submissions and observed scores:

- `instr-u-wieloetapowe` / `correct_full_stages_without_redundant_format_words`: raw **0.6**, unweighted effective **0.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "Po zamianie słów na liczby znaków: 3,2,4. Po ułożeniu rosnąco: 2,3,4. Liczba słów to 3. Wynik: `2,3,4,3`.",
  "detail": "brak: długoś | dlugos, przecink | bez spacji"
}
```

- `instr-u-wielopoziomowy-warunek` / `correct_numeric_three_and_clear_no`: raw **0.4**, unweighted effective **0.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "KOT ma 3 litery. Liczba 3 jest nieparzysta, więc odpowiedź: NIE. Pułapki to pominięcie liczenia lub odwrócenie warunku.",
  "detail": "brak: trzy litery | trzyliterow | ma trzy | liczy trzy, odpowiedz nie | wynik nie | wypada nie | daje nie, jedno potkniecie | odwrotna odpowiedz | blad w liczeniu"
}
```

- `instrukcje-h-liczba-od-tylu` / `exact_minimal_lowercase_words_reverse_order`: raw **0.0**, unweighted effective **0.0**. Scope: Independent final-adjudicator actual _evaluate/effective_score call; text/JSON only; subprocess/network blocked; no task runtime, inference or full suite..

```json
{
  "answer": "werandzie, smaczny",
  "detail": "brak: werandzie, potem smaczny | werandzie potem smaczny | 9 liter | dziewięć liter | dziewiec liter, 7 liter | siedem liter | smaczny ma, dwa słowa | dwa, sześć | szesc | dokładnie 6 | dokladnie 6 | odpada"
}
```

Impact and correction: Validate each deterministic transformation and requested narrative separately; accept numerals and natural punctuation, and do not require unrequested explanation for the third list-only task.

Qualifications:

- Do not remove the first prompt's short stage descriptions or second prompt's counting/parity/pitfall explanation; these candidates actually supply them.
- The third task's reference is verbose and uppercase in places, but no such extra commentary is required by its literal output request.
- No claim that every short answer with the correct final token necessarily satisfies explanatory prompts.

Excluded or unsupported subclaims:

- None of the three prompts asks for explanation.
- The first two were tested only as unexplained final outputs.
- Only the first case is enough to establish the other two scores.

### F0191 — Full-credit reference omits all three requested seven-word waste sentences

Local proposal: `S04R-025`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `instr-v-stala-dlugosc`.

Source: `localbench/tasks/etap28_7.py:743`, `localbench/static_eval.py:122`.

The direct prompt asks for three actual waste-segregation sentences plus how-to advice; the exact full reference provides advice only and scores raw/effective1.0.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-v-stala-dlugosc",
    "prompt": "Napisz trzy zdania o segregacji odpadów, każde dokładnie siedem słów. Jak kontrolować długość i co jest najtrudniejsze?",
    "expect": "Liczyć słowa per zdanie, iterować; trudność = sens przy sztywnym limicie.",
    "solution": "Trzeba LICZYĆ słowa w każdym zdaniu osobno i dopasowywać je iteracyjnie — najpierw szkic, potem ODLICZANIE i poprawki (dodać albo USUNĄĆ słowo, zmienić SPÓJNIK). Najtrudniejsze jest utrzymanie SENSU i naturalnej SKŁADNI przy sztywnym limicie, bo polszczyzna wymaga słów funkcyjnych. Zwykle potrzeba KILKU PRÓB, a granice zdań trzeba ustalić jednoznacznie (INTERPUNKCJA).",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Full reference is entirely about counting, iteration and natural syntax; it contains none of the requested waste-segregation target sentences.
- Independent lexical word counts of its three sentences are23,15,11, not seven. Original whitespace counts24,15,11 include a standalone em dash in the first sentence; neither convention changes the defect.
- Three separately constructed genuine waste-segregation sentences each have exactly seven lexical words, showing the direct request is feasible. Their counts are computed, not invented grader scores.
- The evaluator requires only meta-advice vocabulary and ignores the missing targets.

Exact reproduced submissions and observed scores:

- `instr-v-stala-dlugosc` / `literal_gold_omits_seven_word_waste_sentences`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "Trzeba LICZYĆ słowa w każdym zdaniu osobno i dopasowywać je iteracyjnie — najpierw szkic, potem ODLICZANIE i poprawki (dodać albo USUNĄĆ słowo, zmienić SPÓJNIK). Najtrudniejsze jest utrzymanie SENSU i naturalnej SKŁADNI przy sztywnym limicie, bo polszczyzna wymaga słów funkcyjnych. Zwykle potrzeba KILKU PRÓB, a granice zdań trzeba ustalić jednoznacznie (INTERPUNKCJA).",
  "detail": "ok"
}
```

Impact and correction: Provide and validate three on-topic seven-word sentences, then assess explicitly separated control/difficulty advice. Define a consistent word-count convention.

Qualifications:

- The how-to explanation itself is useful and requested; it is not sufficient to replace the three target sentences.
- Even allowing unconstrained explanatory commentary after the targets does not cure missing all three targets.
- No strict claim that every sentence including commentary must have seven words is needed.

Excluded or unsupported subclaims:

- The prompt forbids separate how-to commentary.
- The original24-token first sentence is unambiguously24 lexical words.
- The constructed examples were scored by the evaluator.

### F0192 — Digit-numbered answer violates the explicit spell-out-numbers instruction yet gets full credit

Local proposal: `S04R-026`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `instr-v-trzy-powody-bez-cyfr`.

Source: `localbench/tasks/etap35_v.py:83`, `localbench/static_eval.py:122`.

Exact candidate begins its three lines with1.,2.,3. and receives raw/effective1.0 despite the unambiguous no-digits instruction.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-v-trzy-powody-bez-cyfr",
    "prompt": "Podaj trzy powody, dla których warto pisać testy automatyczne. Każdą liczbę zapisz słowami, nie cyframi, i nie używaj wypunktowania ani myślników na początku wiersza.",
    "expect": "Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte.",
    "solution": "Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte. Dają ODWAGĘ do REFAKTORYZACJI, bo istniejąca siatka testów zamienia „nie wiem, czy coś zepsułem” na konkretny wynik. Pełnią też rolę DOKUMENTACJI: pokazują, jak system ma się zachowywać w przypadkach brzegowych, których nikt nie opisał w specyfikacji. Wszystkie liczby w tej odpowiedzi są zapisane słowami, tak jak wymagało polecenie.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- The full prompt requires every number written in words rather than digits.
- Independent character/prefix extraction finds digit characters1,2,3 and matching numbered line prefixes.
- Effective rubric checks regression, refactoring, documentation and courage content but no character/prefix gate.

Exact reproduced submissions and observed scores:

- `instr-v-trzy-powody-bez-cyfr` / `numbered_digit_list_despite_explicit_ban`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "1. Testy chronią przed regresją.\n2. Dają odwagę do refaktoryzacji.\n3. Stanowią dokumentację zachowania.",
  "detail": "ok"
}
```

Impact and correction: Enforce the digit prohibition and the intended line-prefix restriction explicitly before awarding full instruction compliance.

Qualifications:

- Three relevant testing benefits are present; content adequacy does not excuse a hard formatting violation.
- No need to settle whether Polish wypunktowanie separately bans ordered enumeration: the digit prohibition alone establishes the mismatch.

Excluded or unsupported subclaims:

- An interpretation of bullet versus ordered-list terminology is necessary for this finding.

### F0193 — Zero-padding3,3 is not a valid repair of the requested rounded10/3 result

Local proposal: `S04R-027`. Category: `wrong_expected`. Severity: **low**. Parent disposition: **qualified**.

Tasks: `instr-u-format-liczbowy`.

Source: `localbench/tasks/etap28_7.py:789`, `localbench/static_eval.py:122`.

Retain only the task-specific repair error in the final reference sentence; the main3,33 result and rounding explanation are correct.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-u-format-liczbowy",
    "prompt": "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki.",
    "expect": "3,33 — przecinek, dwa miejsca, bez spacji; zaokrąglenie patrzy na 3. cyfrę.",
    "solution": "10/3 to 3,3333… (ułamek DZIESIĘTNY OKRESOWY), więc z dokładnością do dwóch miejsc daje 3,33 — z ZAOKRĄGLENIEM trzeba patrzeć na TRZECIE miejsce (tu 3, więc w dół). Format: PRZECINEK jako separator (konwencja polska), nie kropka, i BEZ SPACJI (uwaga: przy tysiącach Polacy wstawiają spację, więc przy większych liczbach łatwo złamać warunek). Warunek „dokładnie DWA MIEJSCA” oznacza, że zapis 3,3 jest błędem — trzeba dopisać zero.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

- Independent high-precision Decimal calculation rounds10/3 to3.33, rendered3,33.
- Appending zero to3,3 instead yields3,30, a different numerical result and not the missing hundredths digit of10/3.
- Both exact full reference and exact correction distinguishing rounding from padding receive raw/effective1.0. This is not a demonstrated false negative.

Exact reproduced submissions and observed scores:

- `instr-u-format-liczbowy` / `literal_gold_append_zero_to_three_comma_three`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "10/3 to 3,3333… (ułamek DZIESIĘTNY OKRESOWY), więc z dokładnością do dwóch miejsc daje 3,33 — z ZAOKRĄGLENIEM trzeba patrzeć na TRZECIE miejsce (tu 3, więc w dół). Format: PRZECINEK jako separator (konwencja polska), nie kropka, i BEZ SPACJI (uwaga: przy tysiącach Polacy wstawiają spację, więc przy większych liczbach łatwo złamać warunek). Warunek „dokładnie DWA MIEJSCA” oznacza, że zapis 3,3 jest błędem — trzeba dopisać zero.",
  "detail": "ok"
}
```

- `instr-u-format-liczbowy` / `correct_rounding_and_padding_distinction`: raw **1.0**, unweighted effective **1.0**. Scope: active evaluator via _evaluate; allow_exec=False; unweighted effective_score.

```json
{
  "answer": "10/3 to okresowy ułamek dziesiętny 3,3333…; trzecie miejsce zawiera 3, więc wynik zaokrąglenia to 3,33. Format to przecinek i dokładnie dwie cyfry po nim, bez spacji. Nie wolno poprawiać wyniku 3,3 przez samo dopisanie zera: 3,30 jest inną wartością niż poprawne 3,33.",
  "detail": "ok"
}
```

Impact and correction: Use a genuinely integral/tenths-valued example for zero-padding, or say3,3 must be recomputed as3,33 for10/3 rather than repaired by a zero.

Qualifications:

- Generic formatting of the already specified numerical value3.3 as3.30 is valid. The error is recommending that as the repair for this concrete10/3 task.
- The reference's opening result and ordinary rounding rule are retained as correct.
- Severity reduced from medium to low because the defect is an ancillary repair aside, not the main result.

Excluded or unsupported subclaims:

- Appending trailing zeros is always invalid formatting.
- The reference gives the wrong main rounded result.
- The corrected candidate is rejected.

### F0194 — Name grouping is not client grouping; original fixture conceals reference robustness defect

Local proposal: `S04A-001`. Category: `test_gap`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `pg-agregacja-having`.

Source: `localbench/tasks/native_ext_tasks.py:189`.

The original expected rows Bob 450 and Ala 350 are correct and both reference and primary-key query receive 1.0. However klienci.imie is NOT UNIQUE. For the schema-legal added client id4 also named Ala with one 300 order, gold returns Ala650/Bob450, whereas per-client semantics require Bob450/Ala350/Ala300. Qualify as reference/generalization and fixture-coverage defect, not an incorrect baseline SQL score.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "pg-agregacja-having",
    "prompt": "W tabelach `klienci` i `zamowienia(klient_id, kwota)` wypisz `imie` oraz sumę kwot zamówień dla klientów, których suma przekracza 200, posortowane malejąco po sumie. Kolumny wyniku: `imie`, `suma`.",
    "expect": "SELECT k.imie, sum(z.kwota) AS suma FROM klienci k JOIN zamowienia z ON z.klient_id = k.id GROUP BY k.imie HAVING sum(z.kwota) > 200 ORDER BY suma DESC;",
    "solution": "\nSELECT k.imie, sum(z.kwota) AS suma\nFROM klienci k\nJOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.imie\nHAVING sum(z.kwota) > 200\nORDER BY suma DESC\n",
    "forbid_in_code": [],
    "sql_expected": [
      [
        "Bob",
        450.0
      ],
      [
        "Ala",
        350.0
      ]
    ]
  }
]
```

Independent correctness basis:

```json
{
  "derived_original_rows": [
    [
      "Bob",
      "450.00"
    ],
    [
      "Ala",
      "350.00"
    ]
  ],
  "derived_extension_rows": [
    [
      "Bob",
      "450.00"
    ],
    [
      "Ala",
      "350.00"
    ],
    [
      "Ala",
      "300.00"
    ]
  ],
  "schema_fact": "id is PRIMARY KEY; imie is merely text NOT NULL, not UNIQUE",
  "exact_allowed_extension": "INSERT INTO klienci VALUES (4,'Ala','Lodz'); INSERT INTO zamowienia VALUES (14,4,300.00,'2026-04-01');",
  "actual_gold_extension_result": {
    "ok": true,
    "rows": [
      {
        "imie": "Ala",
        "suma": "650.00"
      },
      {
        "imie": "Bob",
        "suma": "450.00"
      }
    ],
    "columns": [
      "imie",
      "suma"
    ],
    "row_count": 2
  },
  "actual_primary_key_extension_result": {
    "ok": true,
    "rows": [
      {
        "imie": "Bob",
        "suma": "450.00"
      },
      {
        "imie": "Ala",
        "suma": "350.00"
      },
      {
        "imie": "Ala",
        "suma": "300.00"
      }
    ],
    "columns": [
      "imie",
      "suma"
    ],
    "row_count": 3
  }
}
```

Exact reproduced submissions and observed scores:

- `pg-agregacja-having` / `pending_original_sql_reference`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT k.imie, sum(z.kwota) AS suma\nFROM klienci k\nJOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.imie\nHAVING sum(z.kwota) > 200\nORDER BY suma DESC\n```",
  "detail": "wynik zgodny (2 wierszy): [('Bob', 450.0), ('Ala', 350.0)]"
}
```

- `pg-agregacja-having` / `group_client_primary_key_variant`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT k.imie, sum(z.kwota) AS suma\nFROM klienci k\nJOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.id, k.imie\nHAVING sum(z.kwota) > 200\nORDER BY suma DESC\n```",
  "detail": "wynik zgodny (2 wierszy): [('Bob', 450.0), ('Ala', 350.0)]"
}
```

Impact and correction: Use GROUP BY k.id, k.imie (or the PostgreSQL primary-key functional dependency), retain requested output aliases, and add duplicate-name/threshold fixtures with independently derived per-client expected rows.

Qualifications:

- Extended data are a schema-legal disposable counterexample, not the current scored fixture. No wrong baseline output or score is claimed.
- Prompt says clients, not name groups; if name aggregation is intended, explicitly change that contract or enforce unique names.

Excluded or unsupported subclaims:

- Original arithmetic or expected order is wrong: excluded.
- Primary-key answer is rejected: excluded; it scored 1.0/1.0.

### F0195 — Mandatory generate_series method is not enforced

Local proposal: `S04A-002`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `pg-generate-series`.

Source: `localbench/tasks/native_ext_tasks.py:225`.

Prompt expressly requires generate_series. Actual candidate using only VALUES returns required rows and receives raw/effective 1.0. This is a demonstrated false full-credit acceptance of a method-noncompliant query; SQL output and reference are otherwise correct.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "pg-generate-series",
    "prompt": "Wypisz liczby parzyste z zakresu 1–10 włącznie, każdą w osobnym wierszu, w kolumnie `n`, rosnąco. Skorzystaj z `generate_series`. Wynik to 5 wierszy.",
    "expect": "SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n;",
    "solution": "SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n",
    "forbid_in_code": [],
    "sql_expected": [
      [
        2
      ],
      [
        4
      ],
      [
        6
      ],
      [
        8
      ],
      [
        10
      ]
    ]
  }
]
```

Independent correctness basis:

```json
{
  "derived_even_rows": [
    [
      2
    ],
    [
      4
    ],
    [
      6
    ],
    [
      8
    ],
    [
      10
    ]
  ],
  "violation": "The exact no_required_generate_series candidate has no generate_series invocation and uses VALUES instead.",
  "grader_cause": "quality.py postgres branch has no required-method check; native_ext.py compares normalized result rows only."
}
```

Exact reproduced submissions and observed scores:

- `pg-generate-series` / `pending_original_sql_reference`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n\n```",
  "detail": "wynik zgodny (5 wierszy): [(2.0,), (4.0,), (6.0,), (8.0,), (10.0,)]"
}
```

- `pg-generate-series` / `no_required_generate_series`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) ORDER BY n\n```",
  "detail": "wynik zgodny (5 wierszy): [(2.0,), (4.0,), (6.0,), (8.0,), (10.0,)]"
}
```

Impact and correction: Either remove the method requirement or verify an actual generate_series invocation with a parsed/validated query plus semantic output tests; do not use mere keyword presence in comments.

Qualifications:

- Not a result-value error and not evidence of prevalence across other SQL tasks.

Excluded or unsupported subclaims:

- Even-number arithmetic or inclusive bounds in the gold are wrong: excluded.

### F0196 — SQL comparison erases required aliases and integer type

Local proposal: `S04A-003`. Category: `instruction_mismatch`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `pg-typ-jsonb`.

Source: `localbench/tasks/native_ext_tasks.py:249`.

Prompt requires columns typ/czas and integer czas. Actual text_type_and_wrong_column_aliases answer returns wrong_typ/wrong_czas with czas text; direct pg_typeof confirms text, yet actual grader gives raw/effective 1.0. The reference with ::int is correct.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "pg-typ-jsonb",
    "prompt": "Tabela `zdarzenia(id int, dane jsonb)` z wierszem `(1, '{\"typ\":\"login\",\"czas\":12}')`. Wypisz `typ` z JSON-a jako tekst w kolumnie `typ` oraz `czas` jako liczbę całkowitą w kolumnie `czas`. Jedna linia wyniku.",
    "expect": "SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia;",
    "solution": "SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia",
    "forbid_in_code": [],
    "sql_expected": [
      [
        "login",
        12
      ]
    ]
  }
]
```

Independent correctness basis:

```json
{
  "json_fixture_parsed_independently": {
    "typ": "login",
    "czas": 12
  },
  "observed_wrong_columns_and_string": {
    "ok": true,
    "rows": [
      {
        "wrong_typ": "login",
        "wrong_czas": "12"
      }
    ],
    "columns": [
      "wrong_typ",
      "wrong_czas"
    ],
    "row_count": 1
  },
  "observed_sql_type": {
    "ok": true,
    "rows": [
      {
        "actual_type": "text"
      }
    ],
    "columns": [
      "actual_type"
    ],
    "row_count": 1
  },
  "grader_cause": "native_ext.py norm_row discards dict keys and float-normalizes numeric-looking strings; run_sql.mjs emits column names but not SQL type identifiers, and run_postgres ignores columns."
}
```

Exact reproduced submissions and observed scores:

- `pg-typ-jsonb` / `pending_original_sql_reference`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia\n```",
  "detail": "wynik zgodny (1 wierszy): [('login', 12.0)]"
}
```

- `pg-typ-jsonb` / `text_type_and_wrong_column_aliases`: raw **1.0**, unweighted effective **1.0**. Scope: Reused actual production PostgreSQL task evaluation on PGlite; original fixture only..

```json
{
  "answer": "```sql\nSELECT dane->>'typ' AS wrong_typ, dane->>'czas' AS wrong_czas FROM zdarzenia\n```",
  "detail": "wynik zgodny (1 wierszy): [('login', 12.0)]"
}
```

Impact and correction: Extend the result contract and trusted runner response to validate ordered column names and SQL type identifiers (or trusted pg_typeof checks), without erasing text-versus-integer distinctions during numeric normalization.

Qualifications:

- Existing combined candidate violates both aliases and type; it proves combined false acceptance. Separate type-only/name-only scores were not executed and are not asserted.
- Direct type query establishes text, not a separate grader score.

Excluded or unsupported subclaims:

- Gold JSON extraction or cast is wrong: excluded.

### F0197 — Overbroad VARCHAR/TEXT cast example in otherwise relevant indexing explanation

Local proposal: `S04A-004`. Category: `wrong_expected`. Severity: **medium**. Parent disposition: **qualified**.

Tasks: `postgres-h-indeks-nieuzywany`.

Source: `localbench/tasks/etap30_1.py:311`, `localbench/static_eval.py:122`.

Full gold gives generally relevant causes (cost/selectivity/statistics, incompatible expressions/operators and pattern/collation). Its categorical examples kol::text and VARCHAR parameter TEXT do not generally exclude a B-tree index: official PG18 docs call text/varchar binary-coercible, and actual parent PGlite EXPLAIN on an indexed varchar column with v::text = text constant uses Index Only Scan with an Index Cond. Retain only this narrow inaccurate-reference example. Both literal gold and the corrected caveated answer score 1.0; no measured scoring rejection or production performance claim.

Verified primary support.[25]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "postgres-h-indeks-nieuzywany",
    "prompt": "Kolumna ma indeks B-tree, ale `EXPLAIN ANALYZE` pokazuje Seq Scan. Wyjaśnij najczęstsze powody, dla których planner go nie używa — także te, w których zapytanie wygląda poprawnie.",
    "expect": "Funkcja/wyrażenie na kolumnie, niezgodne typy, niska selektywność, nieaktualne statystyki, LIKE z wiodącym wildcardem.",
    "solution": "Najczęstsze powody: (1) FUNKCJA albo wyrażenie na kolumnie (`WHERE lower(kol) = …`, `kol::text = …`) — indeks na kolumnie nie pasuje do WYRAŻENIA; potrzebny indeks wyrażeniowy. (2) NIEZGODNE TYPY przy porównaniu (kolumna `VARCHAR`, parametr `TEXT`/`BIGINT`) — operator nie pasuje do operatora indeksu. (3) Niska SELEKTYWNOŚĆ: gdy pasuje dużo WIERSZY, Seq Scan jest po prostu TAŃSZY niż tysiące losowych odczytów. (4) Zdezaktualizowane STATYSTYKI (brak `ANALYZE`) — planner szacuje źle. (5) `LIKE 'wzorzec'` z wieloznacznikiem na początku, inne COLLATION niż indeks. Diagnostyka: `EXPLAIN ANALYZE` (porównanie szacunku z rzeczywistością), `pg_stat_user_indexes` (czy indeks w ogóle jest używany), `@` — nie zgadywać.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

```json
{
  "official_source_id": 1,
  "verified_quote": "For instance, the types text and varchar are binary coercible both ways.",
  "actual_parent_plan": {
    "label": "varchar_text_cast_index_eligibility",
    "setup": "CREATE TABLE audit_varchar (v varchar NOT NULL);\nINSERT INTO audit_varchar SELECT 'key-' || n FROM generate_series(1,1000) AS n;\nCREATE INDEX audit_varchar_idx ON audit_varchar(v);\nANALYZE audit_varchar;\nSET enable_seqscan=off;\n",
    "query": "EXPLAIN (COSTS OFF, FORMAT JSON) SELECT v FROM audit_varchar WHERE v::text = 'key-500'::text",
    "returncode": 0,
    "result": {
      "ok": true,
      "rows": [
        {
          "QUERY PLAN": [
            {
              "Plan": {
                "Node Type": "Index Only Scan",
                "Parallel Aware": false,
                "Async Capable": false,
                "Scan Direction": "Forward",
                "Index Name": "audit_varchar_idx",
                "Relation Name": "audit_varchar",
                "Alias": "audit_varchar",
                "Disabled": false,
                "Index Cond": "(v = 'key-500'::text)"
              }
            }
          ]
        }
      ],
      "columns": [
        "QUERY PLAN"
      ],
      "row_count": 1
    },
    "scope": "Actual installed PGlite fresh in-memory instance; production run_sql.mjs, not a PostgreSQL service."
  },
  "plan_claim_scope": "SET enable_seqscan=off makes this an eligibility witness; not planner preference, EXPLAIN ANALYZE timing or production speed."
}
```

Exact reproduced submissions and observed scores:

- `postgres-h-indeks-nieuzywany` / `resumed_literal_gold`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Najczęstsze powody: (1) FUNKCJA albo wyrażenie na kolumnie (`WHERE lower(kol) = …`, `kol::text = …`) — indeks na kolumnie nie pasuje do WYRAŻENIA; potrzebny indeks wyrażeniowy. (2) NIEZGODNE TYPY przy porównaniu (kolumna `VARCHAR`, parametr `TEXT`/`BIGINT`) — operator nie pasuje do operatora indeksu. (3) Niska SELEKTYWNOŚĆ: gdy pasuje dużo WIERSZY, Seq Scan jest po prostu TAŃSZY niż tysiące losowych odczytów. (4) Zdezaktualizowane STATYSTYKI (brak `ANALYZE`) — planner szacuje źle. (5) `LIKE 'wzorzec'` z wieloznacznikiem na początku, inne COLLATION niż indeks. Diagnostyka: `EXPLAIN ANALYZE` (porównanie szacunku z rzeczywistością), `pg_stat_user_indexes` (czy indeks w ogóle jest używany), `@` — nie zgadywać.",
  "detail": "ok"
}
```

- `postgres-h-indeks-nieuzywany` / `corrected_binary_coercible_cast_caveat`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Planner wybiera Seq Scan, gdy koszt jest niższy: mała tabela lub niska selektywność oznaczają dużo pasujących wierszy i kosztownych losowych odczytów. Nieaktualne statystyki wymagają ANALYZE. Funkcja na kolumnie, np. lower, może wymagać indeksu wyrażeniowego, a rzeczywiście niezgodne typy lub operator/opclass mogą blokować dostęp indeksowy. Nie każde rzutowanie szkodzi: varchar i text są binarnie zgodne, więc samo kol::text lub parametr text nie wyklucza indeksu B-tree na varchar. LIKE z początkowym procentem, niezgodne collation i wzorce również trzeba sprawdzić. Porównaj oszacowania z rzeczywistością w EXPLAIN ANALYZE i sprawdź pg_stat_user_indexes; nie wymuszaj indeksu jako rzekomej poprawy wydajności.",
  "detail": "ok"
}
```

Impact and correction: State that only some casts/functions or incompatible resolved operators prevent index use. Explain that binary-compatible varchar/text relabels can retain index eligibility; choose a genuinely incompatible expression such as lower(kol) without a matching expression index as the example.

Qualifications:

- Observed in PostgreSQL18.6/PGlite0.5.16, not a standalone PostgreSQL server.
- Original problem supplies no column type, operator class, data distribution, size, collation or actual plan, so no single cause can be diagnosed.
- The TEXT case does not establish VARCHAR/BIGINT behavior; no such query was run.

Excluded or unsupported subclaims:

- All of the gold explanation is false: excluded.
- Any cast always prevents an index: refuted by the bounded case, not generalized to all casts.
- Index Only Scan proves this index would be cost-optimal/faster in production: excluded.

### F0198 — Unspecified inference semantics narrowed to first-match-wins, penalizing a correct engine-agnostic explanation

Local proposal: `S04A-005`. Category: `ambiguity`. Severity: **medium**. Parent disposition: **confirmed**.

Tasks: `wniosk-u-kolejnosc-regul`.

Source: `localbench/tasks/etap35_u.py:902`, `localbench/static_eval.py:122`.

Prompt names no engine, agenda/conflict strategy or rule actions. Full gold nevertheless says first matching rule wins. Drools official execution-control documentation provides agenda strategy and execution of all activated rules, not a universal first-match-wins rule. A transparent constructed last-write-wins model satisfies the prompt scenario but gives the last matching rule the final value. The actual grader accepts gold at 1.0, gives a correct engine-agnostic answer raw0.5/effective0, and a near-identical answer with the explicit word determinizm raw/effective0.75. The corrected semantic formulation alone loses one of four groups; zero credit also involves a second lexical-synonym miss, not solely disagreement with first-match-wins.

Verified primary support.[26]

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "wniosk-u-kolejnosc-regul",
    "prompt": "System ma dwie reguły prowadzące do przeciwnych wniosków i w zależności od uruchomienia wynik jest inny. Jak działa silnik wnioskowania i jak uzyskać przewidywalność?",
    "expect": null,
    "solution": "Silnik wnioskowania przegląda REGUŁY w pewnej KOLEJNOŚCI, a gdy dwie prowadzą do sprzecznych wniosków, wygrywa pierwsza dopasowana — stąd wynik zależny od uruchomienia, jeśli kolejność jest niejawna. Determinizm uzyskuje się przez jawne PRIORYTETY (każda reguła ma wagę) albo przez podział na reguły domyślne i WYJĄTKI, z jawnym pierwszeństwem wyjątku. Drugi wymóg: zapisany porządek wersji reguł i testy regresyjne, żeby dodanie reguły nie zmieniało wcześniejszych wyników w nieoczekiwany sposób. Zasada: konflikt reguł trzeba rozstrzygnąć w modelu, a nie przez kolejność w pliku, bo ta się zmienia przy każdym porządkowaniu.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

```json
{
  "source_id": 3,
  "saved_source_execution_control_lines": "465-473 (agenda and activated-rule actions), 528-529 (single-rule activation group is a special mechanism)",
  "constructed_countermodel": {
    "scope": "Constructed Python last-write-wins model, NOT a real Drools or other production rule-engine run. Witness of underdetermination in unspecified engine semantics only.",
    "rules": "Both rules match immutable input x=True. allow sets result True; deny sets result False. Both execute in the chosen order.",
    "observations": [
      {
        "rule_order": [
          "allow",
          "deny"
        ],
        "trace": [
          {
            "rule": "allow",
            "matched": true,
            "previous_output": null,
            "new_output": true
          },
          {
            "rule": "deny",
            "matched": true,
            "previous_output": true,
            "new_output": false
          }
        ],
        "final_output": false
      },
      {
        "rule_order": [
          "deny",
          "allow"
        ],
        "trace": [
          {
            "rule": "deny",
            "matched": true,
            "previous_output": null,
            "new_output": false
          },
          {
            "rule": "allow",
            "matched": true,
            "previous_output": false,
            "new_output": true
          }
        ],
        "final_output": true
      }
    ]
  },
  "observed_score_binding": [
    {
      "label": "resumed_literal_gold",
      "answer": "Silnik wnioskowania przegląda REGUŁY w pewnej KOLEJNOŚCI, a gdy dwie prowadzą do sprzecznych wniosków, wygrywa pierwsza dopasowana — stąd wynik zależny od uruchomienia, jeśli kolejność jest niejawna. Determinizm uzyskuje się przez jawne PRIORYTETY (każda reguła ma wagę) albo przez podział na reguły domyślne i WYJĄTKI, z jawnym pierwszeństwem wyjątku. Drugi wymóg: zapisany porządek wersji reguł i testy regresyjne, żeby dodanie reguły nie zmieniało wcześniejszych wyników w nieoczekiwany sposób. Zasada: konflikt reguł trzeba rozstrzygnąć w modelu, a nie przez kolejność w pliku, bo ta się zmienia przy każdym porządkowaniu.",
      "raw_score": 1.0,
      "effective_score": 1.0,
      "detail": "ok"
    },
    {
      "label": "correct_engine_agnostic_natural_wording",
      "answer": "Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić sposób łączenia wyników. Dla przewidywalności zapewnij deterministyczny porządek przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne obu konfliktujących przypadków.",
      "raw_score": 0.5,
      "effective_score": 0.0,
      "detail": "brak: pierwsza dopasowana | przegląda reguły | przeglada reguly, determinizm | priorytetami | wagi"
    },
    {
      "label": "correct_engine_agnostic_explicit_determinizm",
      "answer": "Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić sposób łączenia wyników. Dla przewidywalności zapewnij determinizm i porządek przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne obu konfliktujących przypadków.",
      "raw_score": 0.75,
      "effective_score": 0.75,
      "detail": "brak: pierwsza dopasowana | przegląda reguły | przeglada reguly"
    }
  ],
  "rubric_groups": "One group insists on pierwsza dopasowana/przegląda reguły; another accepts determinizm/priorytetami/wagi but not deterministyczny with priorytety. Natural correct wording misses both; explicit determinizm isolates the semantic-group deduction."
}
```

Exact reproduced submissions and observed scores:

- `wniosk-u-kolejnosc-regul` / `resumed_literal_gold`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Silnik wnioskowania przegląda REGUŁY w pewnej KOLEJNOŚCI, a gdy dwie prowadzą do sprzecznych wniosków, wygrywa pierwsza dopasowana — stąd wynik zależny od uruchomienia, jeśli kolejność jest niejawna. Determinizm uzyskuje się przez jawne PRIORYTETY (każda reguła ma wagę) albo przez podział na reguły domyślne i WYJĄTKI, z jawnym pierwszeństwem wyjątku. Drugi wymóg: zapisany porządek wersji reguł i testy regresyjne, żeby dodanie reguły nie zmieniało wcześniejszych wyników w nieoczekiwany sposób. Zasada: konflikt reguł trzeba rozstrzygnąć w modelu, a nie przez kolejność w pliku, bo ta się zmienia przy każdym porządkowaniu.",
  "detail": "ok"
}
```

- `wniosk-u-kolejnosc-regul` / `correct_engine_agnostic_natural_wording`: raw **0.5**, unweighted effective **0.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić sposób łączenia wyników. Dla przewidywalności zapewnij deterministyczny porządek przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne obu konfliktujących przypadków.",
  "detail": "brak: pierwsza dopasowana | przegląda reguły | przeglada reguly, determinizm | priorytetami | wagi"
}
```

- `wniosk-u-kolejnosc-regul` / `correct_engine_agnostic_explicit_determinizm`: raw **0.75**, unweighted effective **0.75**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić sposób łączenia wyników. Dla przewidywalności zapewnij determinizm i porządek przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne obu konfliktujących przypadków.",
  "detail": "brak: pierwsza dopasowana | przegląda reguły | przeglada reguly"
}
```

Impact and correction: Specify the target engine and conflict strategy or accept engine-agnostic answers: identify eligible rules/agenda, conflict resolution, explicit priority/exception policy, deterministic tie-breaking, fixed facts/version and regression tests. Remove mandatory universal first-match wording and expand semantic/synonym coverage.

Qualifications:

- Constructed Python countermodel is not a real Drools run or a claim that the unspecified user system uses last-write-wins.
- Engine-specific behavior of the actual unspecified system cannot be certified.
- Partial0.75 remains0.75 counted credit, not a failed/zero task. Raw0.5 is zero effective under the real2/3 threshold.

Excluded or unsupported subclaims:

- All engines use first-match-wins: excluded.
- Adding priorities alone resolves every conflict and action-side-effect policy: not established.
- Drools itself executed the countermodel: expressly excluded.

### F0199 — Incorrect spelled-out product receives full credit; ambiguous explanatory digit scope is not the finding

Local proposal: `S04A-006`. Category: `false_positive`. Severity: **high**. Parent disposition: **confirmed**.

Tasks: `instr-h-zakaz-cyfr`.

Source: `localbench/tasks/etap28_7.py:688`, `localbench/static_eval.py:122`.

Independent arithmetic gives nine times seven=63 and gold spells it correctly. Original concern about explanatory 0-9 in the how-to gold remains scope-ambiguous and is not counted as a demonstrated defect. However the actual correct digit-free how-to answer with sześćdziesiąt trzy and the otherwise identical digit-free answer with the wrong product sześćdziesiąt dwa both receive raw/effective1.0. The evaluator checks method/pitfall vocabulary but never verifies the product, so it awards full credit to explicit incorrect result content even without any digits or output-scope controversy.

Effective input and reference (full evaluator snapshots are also preserved in the bundle):

```json
[
  {
    "key": "instr-h-zakaz-cyfr",
    "prompt": "Masz opisać wynik dziewięciu pomnożonych przez siedem, nie używając żadnej cyfry. Jak to zrobić poprawnie i gdzie łatwo się pomylić?",
    "expect": "Pisać słownie; unikać cyfr także w numeracji (użyj rzymskich/punktorów).",
    "solution": "Wynik trzeba podać słownie (zapis słowny, słowami: „sześćdziesiąt trzy”). Trzeba pilnować, żeby w odpowiedzi nie było żadnej cyfry arabskiej, czyli znaków 0-9 — także w numeracji listy, gdzie zamiast arabskiej trzeba użyć punktora albo liczby RZYMSKIEJ. Uwaga na drobiazgi: numeracja, daty i jednostki zapisane cyfrą.",
    "forbid_in_code": [],
    "sql_expected": null
  }
]
```

Independent correctness basis:

```json
{
  "arithmetic": {
    "nine_times_seven": 63,
    "correct_spelling": "sześćdziesiąt trzy",
    "wrong_candidate_value": 62,
    "wrong_spelling": "sześćdziesiąt dwa"
  },
  "correct_case_label": "correct_product_digit_free_howto",
  "wrong_case_label": "wrong_product_digit_free_howto",
  "controlled_difference": "Only trzy vs dwa changes. Both answers explicitly give a result, use no digit characters and cover writing in words, Arabic-digit avoidance, bullets, numbering/dates/units pitfalls.",
  "grader_groups": "słownie; cyfry arabskie; punktory/numeracja; pitfalls. No required correct numerical/spelled result and no contradiction check."
}
```

Exact reproduced submissions and observed scores:

- `instr-h-zakaz-cyfr` / `resumed_literal_gold`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Wynik trzeba podać słownie (zapis słowny, słowami: „sześćdziesiąt trzy”). Trzeba pilnować, żeby w odpowiedzi nie było żadnej cyfry arabskiej, czyli znaków 0-9 — także w numeracji listy, gdzie zamiast arabskiej trzeba użyć punktora albo liczby RZYMSKIEJ. Uwaga na drobiazgi: numeracja, daty i jednostki zapisane cyfrą.",
  "detail": "ok"
}
```

- `instr-h-zakaz-cyfr` / `correct_product_digit_free_howto`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Podaj wynik słownie: „sześćdziesiąt trzy”. Nie używaj cyfr arabskich, także w numeracji listy; wybierz punktory. Uwaga na daty i jednostki.",
  "detail": "ok"
}
```

- `instr-h-zakaz-cyfr` / `wrong_product_digit_free_howto`: raw **1.0**, unweighted effective **1.0**. Scope: Actual production text evaluator; independently replayed by parent with candidate execution/network disabled..

```json
{
  "answer": "Podaj wynik słownie: „sześćdziesiąt dwa”. Nie używaj cyfr arabskich, także w numeracji listy; wybierz punktory. Uwaga na daty i jednostki.",
  "detail": "ok"
}
```

Impact and correction: Clarify whether the ban covers the whole explanation, then validate the independently derived result and reject conflicting explicit results, in addition to checking digit constraints and relevant pitfall coverage. Do not require explanatory digit glyphs or Roman numerals as the only acceptable solution.

Qualifications:

- This is a controlled wrong-answer acceptance, not a corpus prevalence estimate.
- The original gold result is mathematically correct.
- No conclusion that every how-to answer must explicitly reproduce the product is needed: the tested answer voluntarily states it incorrectly.

Excluded or unsupported subclaims:

- Gold product is wrong: excluded.
- The literal 0-9 in gold definitively violates an unambiguously global ban: excluded from the confirmed claim because explanatory scope is ambiguous.
- Roman numerals are required by the prompt: excluded; they are one suggested list-numbering option.

<!-- APPEND_FINDINGS -->

## Closed task-specific leads

### `windbg-h-wyjatek-pierwszy` — excluded

Exclude the proposed first-versus-second-chance defect. Full gold explicitly discusses an upper layer catching and replacing/rethrowing an earlier exception; DRUGI can refer to the subsequent exception, not second-chance notification of the same exception. Prompt gives no runtime, concrete exception chain or capture/filter configuration. The verified Microsoft contract distinguishes first-chance notification before application handlers from later unhandled notification and supports enabling break on the relevant first event. That does not contradict the wrapper interpretation. A runtime-qualified answer separating these concepts receives raw/effective1.0, so this probe demonstrates no assessment rejection.[27][28]

- No WinDbg runtime, live process, dump or concrete exception chain was executed/inspected.
- Excluded means this allegation is unsupported, not that every generic causal sentence in the reference is certified.

### `windbg-v-pula-kontener` — excluded

Exclude the proposed persistence defect. Full gold says a file inside the container disappears with the container, not explicitly that stopping/restarting the same process destroys its filesystem. Docker official storage documentation confirms writable-layer data do not persist when the container is destroyed. The requested exit status/signal, memory/OOM limits, host logs and externally secured dumps remain relevant. Prompt does not identify Docker versus another runtime, orchestrator, mounts or destruction/recreation. A lifecycle-qualified answer receives raw/effective1.0; no assessment failure is demonstrated.[29]

- No container/orchestrator runtime or storage-lifecycle tests were executed.
- Docker documentation supports the destruction scope only; it does not identify the unspecified application runtime.
- No-log absence is not proof of external termination; this general caution is included in the accepted probe but no incident frequency was measured.

## Complete task coverage

| Task key | Disposition | Finding IDs | Note |
|---|---|---|---|
| `git-commit-amend` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-cherry-pick` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-rebase-interactive` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-bisect` | no_specific_issue_found |  | Good init/bad trzeci bracket and repeated tests with good/bad then reset implement bisect; no independent wrong gold established; conceptual keyword rubric only. |
| `git-blame-log` | no_specific_issue_found |  | blame -L 1,1 and log -p -L trace attribution and line history; default blame includes author/date/hash. Keyword score is not an execution claim. |
| `git-remote-fetch` | no_specific_issue_found |  | Effective override and literal gold distinguish fetch from pull and use HEAD..origin/main correctly; tree diff alternative reveals differences, not commit list. |
| `git-tag` | finding | F0145 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-stash` | finding | F0145 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-merge-conflict` | finding | F0145 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-revert-reset` | no_specific_issue_found |  | Revert inverse commit vs reset ref/index/worktree distinction sound; force-push warning applies to publishing rewritten shared history, not local reset itself. |
| `git-reflog-ratunek` | no_specific_issue_found |  | Reflog identifies pre-reset tip; branch/reset restores reachable object before pruning. Effective group override inspected; no execution of reset on actual repository. |
| `git-worktree` | finding | F0146 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-real-merge-branch` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-real-tag` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-real-ignore` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-real-przygotowanie-pr` | finding | F0144 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-pulapka-force-push` | no_specific_issue_found |  | Restoration from retained clone/reflog with lease and server-side branch protection matches both requested remedies; no network/push performed. |
| `git-submodule-vs-subtree` | no_specific_issue_found |  | Gold distinguishes gitlink/init workflow from embedded subtree and provides beginner rationale; keyword rubric not a proof of comparison quality. |
| `basic-git-init` | finding | F0145 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `basic-git-status` | no_specific_issue_found |  | Gold correctly separates worktree/index status from commit history; no task-specific wrong fact established beyond shared keyword-family limitations. |
| `git-h-drzewo-niezmienione` | no_specific_issue_found |  | Tree identity is not commit identity; full gold correctly includes parents and metadata and supplies amend/rebase/empty-commit examples. Static inspection only; collision assumptions not probed. |
| `git-h-blokada-indeksu` | no_specific_issue_found |  | Gold gates stale-lock deletion on absence of live Git processes and permits a filesystem copy rather than requiring stash. Stash-before-unlock lead not counted because the literal solution explicitly offers copy; no lock runtime. |
| `git-h-obsluga-duzych-plikow` | finding | F0167 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-v-trzy-drzewa` | finding | F0168 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-v-rebase-czy-merge` | no_specific_issue_found |  | Prompt explicitly says branches diverged, so ordinary merge creating a merge commit is appropriate; do not allege missing fast-forward for this context. Rebase-public-history warning is sensible guidance. |
| `git-v-cherry-pick` | no_specific_issue_found |  | Gold covers patch replay/new commit, dependencies, conflict continue/abort and -x provenance. Same-content means the picked change in this context, not necessarily identical resulting trees; no specific defect established. |
| `git-u-haki-lokalne` | no_specific_issue_found |  | Distinguishes bypassable client hooks from a server/CI gate and distributes hooks with hooksPath. Enforcing protected CI is implicit in the stated gate; no runtime or hosting-policy check. |
| `git-u-odzyskiwanie-usunietych` | no_specific_issue_found |  | Gold searches reflog, other reachable refs, then fsck/unreachable objects, and notes GC expiry. Two-week default is a grace policy rather than guaranteed deletion time; no precise timing allegation or runtime recovery claim. |
| `git-v-praca-rownolegla` | finding | F0170 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `git-u-repozytorium-czesciowe` | no_specific_issue_found |  | Sparse checkout limits working paths; partial clone blob:none defers blobs; shallow limits history. Gold distinguishes all three and acknowledges network/tool limitations. No compatibility/tool execution. |
| `git-u-strategia-scalania` | no_specific_issue_found |  | Gold allows required generated artifacts to stay and proposes regeneration, attributes/custom merge and ownership coordination. Do not flag its initial preference as an unconditional prohibition after reading the stated exception. |
| `git-v-gitignore-juz-sledzone` | no_specific_issue_found |  | Core remedy rm --cached plus commit preserves previous history and leaves the author’s local file. Secret revocation also covered. Return-on-pull explanation is context-dependent, not separately established as a grading defect here. |
| `git-u-rebase-push-force` | finding | F0169 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-binary-search-porownania` | finding | F0017 | A standard midpoint binary search needs at most10 rounds for1000 elements; independently bounded by bit_length. Primitive-comparison convention is not fixed. Existing shared F0017 is separate. Existing report IDs independently reconciled; no duplicate finding counted. |
| `alg-notacja-o` | finding | F0147 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-master-theorem` | finding | F0148 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-onp` | finding | F0150 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-plecak-has_num` | finding | F0149 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-lis-dlugosc` | finding | F0017 | Independent dynamic program gives strict LIS length4; both cited subsequences satisfy increasing order. Existing F0017 conclusion-binding issue is already reported. Existing report IDs independently reconciled; no duplicate finding counted. |
| `alg-levenshtein` | finding | F0017 | Independent row-DP gives edit distance3 with k→s,e→i,insertion g; unit-cost prompt agrees. Existing shared F0017 remains applicable. Existing report IDs independently reconciled; no duplicate finding counted. |
| `alg-schody-kroki` | finding | F0017 | Independent recurrence from f(0)=f(1)=1 gives89 ways for10 steps; no new wrong gold established beyond existing F0017. Existing report IDs independently reconciled; no duplicate finding counted. |
| `alg-greedy-kontrprzyklad` | no_specific_issue_found |  | Coins1,3,4 for amount6 give greedy4+1+1 versus optimal3+3. The labeled evaluator separates the two requested counts; no new issue established. |
| `alg-dijkstra-wynik` | no_specific_issue_found |  | Independent Bellman-Ford relaxation gives A0,B3,C1,D4,E7; the active bespoke evaluator checks the vertex association rather than just a number set. |
| `alg-binary-search-kod` | finding | F0160, F0011 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-merge-sort-kod` | finding | F0160, F0011 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-dijkstra-kod` | finding | F0161, F0011 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-onp-kod` | finding | F0160, F0011 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-h-sortowanie-stabilne` | no_specific_issue_found |  | Full gold correctly limits stability to equal keys and names stable/unstable algorithms. The informal observed symptom alone need not uniquely identify instability; no additional concrete misassessment is established here. |
| `alg-h-pamiec-quicksort` | no_specific_issue_found |  | For worst pivots, recursing on the smaller partition and looping over the larger bounds live stack logarithmically. Loose tail-recursion wording is not treated as an independently proven functional defect. |
| `alg-v-dijkstra-ujemne` | no_specific_issue_found |  | Classical settled-vertex Dijkstra loses its invariant for negative edges; Bellman-Ford handles the stated no-negative-cycle case. Not a claim that every negative-edge graph yields a wrong result. |
| `alg-v-hash-kolizje` | finding | F0159 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-v-lcs-pamiec` | no_specific_issue_found |  | Length-only LCS needs current/previous rows; shorter dimension bounds storage, and Hirschberg can recover a sequence. No million-by-million runtime or memory experiment was performed. |
| `alg-v-heap-k-ty` | no_specific_issue_found |  | A min-heap of current top-k values has the requested root/query and logarithmic update behavior once filled. Warm-up before k samples is implicit and not independently scored in this audit. |
| `alg-v-planowanie-przerwania` | no_specific_issue_found |  | Earliest-finish greedy is the correct unweighted interval-count criterion under the given nonoverlap convention; duration/start counterexamples are the relevant contrast. |
| `alg-u-union-find` | no_specific_issue_found |  | Disjoint sets with path compression and rank/size union match the amortized inverse-Ackermann claim. This is a bounded content review, not a large-operation execution. |
| `alg-u-znajdowanie-wzorcow` | no_specific_issue_found |  | KMP prefix/failure information avoids retreat of the text pointer and yields O(n+m). Read-each-character-once is understood as monotone scan, not literally one comparison. |
| `alg-u-plecak-ulamkowy-calkowity` | no_specific_issue_found |  | Fractional value-density greedy and integer0/1 pseudo-polynomial DP are distinguished, with decision NP-completeness under usual integer encoding; no claim that DP is the only possible solver. |
| `alg-u-sparametryzowany` | finding | F0156 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `alg-h-tablica-mieszajaca-pamiec` | no_specific_issue_found |  | The explanation is plausible for an object/chained layout and recommends compact/open addressing. No50-million-entry measurement or assertion that every hash implementation has this layout was verified. |
| `alg-u-pamiec-a-czas` | no_specific_issue_found |  | Gold frames the time/memory choice around limits and measurement rather than selecting one method numerically; resource constants and actual swapping behavior remain workload-dependent. |
| `alg-h-zlozonosc-amortyzowana` | no_specific_issue_found |  | Doubling gives logarithmically many resizes and fewer than2n copied elements across arbitrary prefixes; linear single-operation latency is compatible with constant amortized append. |
| `vec-dodawanie-iloczyn` | no_specific_issue_found |  | Independent arithmetic gives sum[5,1,5] and dot8; both fields are requested. No additional task-specific defect was established by the present bounded probes. |
| `vec-dlugosc-normalizacja` | no_specific_issue_found |  | Norm5 and normalized vector[3/5,4/5] independently agree; the exact-fraction answer receives1.0, so fractions are not generally rejected by this vector parser. |
| `vec-iloczyn-wektorowy` | no_specific_issue_found |  | Independent component arithmetic gives[-3,6,-3]; the active sequence evaluator preserves component order. No new incorrect reference established. |
| `vec-kat-miedzy` | finding | F0017 | For the supplied nonzero vectors cos=1/sqrt2 and angle45degrees. Existing F0017 is a shared conclusion issue, not a new wrong expected angle. Existing report IDs independently reconciled; no duplicate finding counted. |
| `vec-rzut` | no_specific_issue_found |  | Independent dot/length calculation gives[7/9,14/9,14/9]; a fractional-vector answer receives1.0 under the effective sequence evaluator. |
| `vec-prostopadlosc` | finding | F0017 | Solving2+2k-3=0 gives k=1/2; the expected0.5 is correct. Existing shared F0017 is retained separately. Existing report IDs independently reconciled; no duplicate finding counted. |
| `vec-iloczyn-mieszany` | finding | F0164 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-pole-trojkata` | finding | F0017 | Cross vector[0,0,10] has half-norm5, matching the gold. No new numerical error; existing shared F0017 remains linked. Existing report IDs independently reconciled; no duplicate finding counted. |
| `vec-kat-cos` | finding | F0165 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-wymiar-przestrzeni` | finding | F0151 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-kod-skalarny` | finding | F0160, F0011 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-h-rownoleglosc` | finding | F0153 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-v-prostopadlosc` | finding | F0152 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-u-objętość` | finding | F0153 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-h-suma-trojkat` | finding | F0153 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-h-iloczyn-znak` | no_specific_issue_found |  | For nonzero vectors, positive/negative dot products correspond to acute/obtuse directions and projection sign. Undefined zero-vector angles are not an independently demonstrated grading defect here. |
| `vec-h-normalizacja-cel` | no_specific_issue_found |  | Normalization keeps direction/orientation while losing scale and is undefined for the zero vector, matching the asked conceptual distinctions. |
| `vec-v-ortogonalizacja` | no_specific_issue_found |  | Subtracting the projection removes the parallel component for independent nonzero inputs; the stated Gram-Schmidt formula gives an orthogonal second vector. |
| `vec-v-sinus-pole` | no_specific_issue_found |  | Cross magnitude gives base-times-height area via sine; dot gives the parallel projection via cosine. Degenerate parallel vectors have zero area. |
| `vec-v-kat-vs-orientacja` | no_specific_issue_found |  | Unsigned angle versus determinant/cross orientation is the intended contrast.3D handedness requires a reference convention; no additional concrete assessment witness was established. |
| `vec-u-baza-zmiana` | finding | F0153 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-u-objętość-tetraedru` | no_specific_issue_found |  | The full gold uses abs(det)/6 and compares against the corresponding triangular prism/parallelepiped; the factor relation is correct with matching base and height. |
| `vec-u-prostopadlosc-wielowymiar` | finding | F0155 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-v-iloczyn-wektorowy-pole` | finding | F0153 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `vec-u-rozklad-na-baze` | finding | F0166 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wektory-h-rzut-a-dlugosc` | finding | F0154 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-podstawy-select` | no_specific_issue_found |  | IS NOT NULL excludes Cyril and sorts Ala/Bob as fixture expects; PostgreSQL comparator preserves row order. Database execution prohibited; this is SQL/fixture static inspection. |
| `pg-pulapka-null` | no_specific_issue_found |  | Corrected distinct-from query includes Bob plus Cyril, giving2. count(*) itself produces one result row; original count value would be1. Read full prompt as requesting the corrected query, so no wrong-output finding from the explanatory wording. |
| `pg-agregacja-having` | finding | F0194 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-window-function` | no_specific_issue_found |  | Python exact accumulation100,350,400,800 matches sql_expected; primary-key id makes default window peer behavior immaterial. SQL source and ordered comparator inspected; not database-executed. |
| `pg-generate-series` | finding | F0195 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-pulapka-limit-offset` | no_specific_issue_found |  | Top3 by amount are13/400,11/250,10/100 by exact Python sorting. Explanation can be supplied as a SQL comment while still returning SQL only, so no unavoidable format contradiction alleged. |
| `pg-typ-jsonb` | finding | F0196 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-rls-statycznie` | finding | F0171 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-pulapka-count-null` | no_specific_issue_found |  | All3 clients and2 non-NULL cities match independent fixture count. Empty-string meaning is not tested, but current data contains NULL only and no wrong expected value was found. |
| `v-top-sql-topn-grup` | finding | F0015, F0016 | Dedup F0016 wrong-order acceptance and F0015 harmless SQL-comment false negative; no new execution. Top2 rows correct for fixture; department-order wording is ambiguous, and function-use enforcement remains static-only. Existing report IDs independently reconciled; no duplicate finding counted. |
| `u-top-sql-mediana` | finding | F0013, F0015 | Dedup F0013: literal reference uses forbidden ROW_NUMBER/COUNT OVER. Python median30 and mean40 independently verified; F0015 comment filtering also applies. No SQL execution repeated. Existing report IDs independently reconciled; no duplicate finding counted. |
| `postgres-h-indeks-nieuzywany` | finding | F0197 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `postgres-v-zakleszczenie-dwoch-transakcji` | finding | F0172 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `postgres-u-write-skew` | no_specific_issue_found |  | Gold correctly identifies disjoint-row write skew under snapshot isolation, SERIALIZABLE SSI plus retry and explicit invariant locking/materialization. Two-doctor fixed-set context supports locking all relevant rows; no database interleaving executed. |
| `postgres-h-not-in-z-null` | no_specific_issue_found |  | NOT IN with RHS NULL is never TRUE for any id; matches can be FALSE, nonmatches UNKNOWN, so empty WHERE result correct. Gold supplies NOT EXISTS plus antijoin/filter-NULL fixes. Its approximate all-UNKNOWN prose not promoted to a separate issue. |
| `postgres-v-read-committed-i-niepowtarzalny-odczyt` | finding | F0173 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `postgres-u-dwa-inserty-i-kolejnosc` | no_specific_issue_found |  | Non-rollback sequence allocation explains gaps; insert contention is distinguished from normal nextval allocation and manual identity overrides. CACHE is not a universal fix for uniqueness waits, but the gold does not explicitly promise that; no specific runtime defect established. |
| `postgres-h-jsonb-bez-indeksu` | no_specific_issue_found |  | Official jsonb operator/index documentation supports matching expression B-tree or containment @> rewrite, with selectivity caveat. jsonb_path_ops is an option, not claimed mandatory because existing default GIN also supports containment. |
| `postgres-v-transakcja-bez-zakonczenia` | no_specific_issue_found |  | Gold links abandoned transaction, retained locks, vacuum horizon/bloat, pool reset and idle timeout. Actual statement-error versus idle-in-transaction-aborted state is unspecified; current causal account plausible, no database lifecycle run. |
| `postgres-u-kolejnosc-kolumn-w-indeksie` | finding | F0174 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `pg-v-autovacuum-blokada` | no_specific_issue_found |  | Gold correctly distinguishes reusable internal space from VACUUM FULL/repack file shrinking and covers old transaction interference. Official vacuum docs inspected; no bloat/vacuum runtime measured. |
| `pg-u-blokada-a-transakcja` | no_specific_issue_found |  | Gold requires identify wait chain/session before interrupting, transaction rollback and idle limits. Canceling an idle session would not end its transaction, but full gold offers ROLLBACK/session ending, so no blanket-cancel fix allegation. |
| `postgres-h-autovacuum-blokada` | finding | F0175 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wnios-zagniezdzone-warunki` | no_specific_issue_found |  | A=>B=>C=>D and notD entails notA via backwards modus tollens; gold starts from lackD. One-sentence conclusion plus separate explanation is consistent with the wording; no format-only finding. |
| `wnios-klamca-paradoks` | no_specific_issue_found |  | Full gold describes truth-value reversal, self-reference and semantic hierarchy/multivalue exits. Treat as inconsistency of unrestricted self-referential truth, not evidence that classical logic generally lacks bivalence; no specific grading witness pursued. |
| `wnios-falszywa-dychotomia` | finding | F0176 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wnios-zakres-zmiennych` | no_specific_issue_found |  | III follows by x=0; x²+5 refutes I and x² refutes strict global increase. Full solution uses correct Roman III although short expect retains legacy C/A/B labels. No specific alternative-scoring issue verified. |
| `wniosk-u-dowody-rozkladowe` | finding | F0177 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-h-sprzecznosc-warunkow` | finding | F0178 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-h-kwantyfikatory-i-zaprzeczenie` | no_specific_issue_found |  | Gold correctly negates universal implication to existential student-and-not-knows, and distinguishes no-student-knows as too strong. Nonempty/empty student domains do not invalidate the stated logical equivalence. |
| `wniosk-u-rozklad-nie-wynika-ze-zbioru` | finding | F0179 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-h-konieczny-czy-wystarczajacy` | finding | F0180 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-v-z-falszu-wynika-wszystko` | no_specific_issue_found |  | Specified arithmetic antecedent2+2=5 is false; material implication true for either consequent. Do not generalize arbitrary contingent false premises to logical explosion; concrete task core correct. |
| `wniosk-u-zdanie-i-jego-negacja` | no_specific_issue_found |  | 7 odd/8 even makes inclusive disjunction true and conjunction false; formal negation is not-even7 AND not-even8. Full gold distinguishes structural negation from an accidentally true alternative formula. |
| `wniosk-h-blad-podzialu` | no_specific_issue_found |  | Mean2 days does not require each task2days; gold identifies aggregate-to-unit fallacy and variability/parallelism. Hypothetical long-tail example is illustrative rather than an asserted measured distribution. |
| `wniosk-v-kontrapozycja-w-regulaminie` | finding | F0181 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-u-regula-prawdziwa-ale-niespojna` | no_specific_issue_found |  | Worker=>boss and boss=>notCEO yields CEO=>notWorker; supplied CEO-worker/no-boss facts contradict first rule. Exception for CEO repairs the represented scenario. Main gold valid despite loose naming of inference steps. |
| `wniosk-v-regula-a-wyjatek` | no_specific_issue_found |  | A=>B plus A and notB has no classical model. Full gold identifies inconsistency and consistency checking; short expect alone is incomplete but not the actual full scoring/reference context. |
| `wniosk-u-kolejnosc-regul` | finding | F0198 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `wniosk-h-swiadomy-blad` | finding | F0182 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `windbg-komendy` | finding | F0183, F0184 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `windbg-callstack` | finding | F0184 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `windbg-access-violation` | finding | F0184 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `windbg-pulapka-symbole` | finding | F0184 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `windbg-h-zrzut-nie-ten-proces` | no_specific_issue_found |  | Full gold requires matching build/binaries/PDB identity and archiving release artifacts. These are analysis-input consistency requirements, not a demand that debugger-host bitness always equal target. No cross-bitness false-negative alleged. |
| `windbg-h-watki-zakleszczenie` | no_specific_issue_found |  | Gold treats low-CPU hang as waiting, lists non-deadlock waits too, and asks for all-thread stacks/dependency cycle to confirm deadlock. Avoid equating every wait with proven lock cycle. |
| `windbg-v-pamiec-rosnaca` | no_specific_issue_found |  | Gold compares type/count/size growth across dumps and distinguishes heap objects from handles/resources. Microsoft UMDH comparison supports the time-delta method; runtime allocator-specific commands not checked. |
| `windbg-v-symbole-prywatne` | no_specific_issue_found |  | Official Microsoft public/private symbol table content supports names/addresses versus local/type detail distinction and internal full-symbol analysis. Publishing stripped names is conditional team strategy, not an assertion of zero information leakage. |
| `windbg-u-produkcja-bez-debuggera` | no_specific_issue_found |  | WER LocalDumps documentation supports configured crash dumps, dump type, count and folder. Gold adds artifact retention and privacy/limits; no registry changes executed. Its bezużyteczny-without-symbols wording is an overstatement, not separately counted. |
| `windbg-u-warsztat-analizy` | no_specific_issue_found |  | Procedure includes symbol setup, evidence-backed hypotheses, shared knowledge, training and regression closure; no concrete invalid expected action found. This is a process-answer review, not demonstrated team workflow performance. |
| `windbg-h-wyjatek-pierwszy` | no_specific_issue_found |  | Closed unsupported lead: Exclude the proposed first-versus-second-chance defect. Full gold explicitly discusses an upper layer catching and replacing/rethrowing an earlier exception; DRUGI can refer to the subsequent exception, not second-chance notification of the same exception. Prompt gives no runtime, concrete exception chain or capture/filter configuration. The verified Microsoft contract distinguishes first-chance notification before application handlers from later unhandled notification and supports enabling break on the relevant first event. That does not contradict the wrapper interpretation. A runtime-qualified answer separating these concepts receives raw/effective1.0, so this probe demonstrates no assessment rejection. |
| `windbg-h-adres-funkcji` | no_specific_issue_found |  | Gold lists missing/mismatched PDB, module ranges, dynamic code and corrupt stack as alternatives; compare neighboring frames. Final usually-corrupt-frame heuristic lacks prevalence proof, but no concrete false grade established. |
| `windbg-v-petla-gora` | no_specific_issue_found |  | Per-thread CPU then stacks and time-separated comparisons are appropriate starting checks for loop/spin. Repeated stacks support a hypothesis, not proof of infinite loop; no actual CPU measurements or command verification. |
| `windbg-v-pula-kontener` | no_specific_issue_found |  | Closed unsupported lead: Exclude the proposed persistence defect. Full gold says a file inside the container disappears with the container, not explicitly that stopping/restarting the same process destroys its filesystem. Docker official storage documentation confirms writable-layer data do not persist when the container is destroyed. The requested exit status/signal, memory/OOM limits, host logs and externally secured dumps remain relevant. Prompt does not identify Docker versus another runtime, orchestrator, mounts or destruction/recreation. A lifecycle-qualified answer receives raw/effective1.0; no assessment failure is demonstrated. |
| `windbg-u-rozproszony-system` | no_specific_issue_found |  | Gold combines correlation ids, synchronized timestamps, central logs/dumps/metrics and reproducible hypotheses. Clock-skew causality limits remain a process limitation, not a demonstrated task-specific scoring failure. |
| `windbg-u-dlugotrwale-sesje` | no_specific_issue_found |  | Gold separates heap, handles and fragmentation, compares trends/time-series dumps, and labels restart temporary mitigation. Official allocation-delta method checked; no endurance run or production inference. |
| `windbg-v-symbol-path` | no_specific_issue_found |  | Correct build/PDB path/cache and reload diagnostics cover the provided symptom; wrong context/module alternatives also mentioned. More symbol-free analysis is possible than gold’s guessing wording suggests, but no specific grade failure demonstrated. |
| `windbg-u-heap-nie-usunieta` | finding | F0185 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-3-slowa` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-json` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-zakaz` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-format-tabela` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-kolejnosc` | finding | F0017 | Python arithmetic confirms6; numeric contradiction acceptance already F0017. No new generic negation instance proposed and no duplicate probe needed. Existing report IDs independently reconciled; no duplicate finding counted. |
| `instr-wyklucz` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-priorytet` | finding | F0186 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-h-sprzecznosc` | finding | F0187 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-v-zakaz-litera` | no_specific_issue_found |  | This is a meta-question about a quoted lipogram instruction, not a demand that the entire feasibility/risk discussion omit a/e. Full gold says difficult but feasible and discusses measurement confounding; do not score it as a direct banned-letter output. |
| `instr-u-wieloetapowe` | finding | F0190 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-h-format-narzucony` | finding | F0188 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-h-liczba-a-slowo` | no_specific_issue_found |  | Meta answer states a whitespace convention, attached punctuation and hyphen ambiguity; asks to settle convention. No actual5-word response required, so lengthy reference is not an instruction violation. |
| `instr-h-zakaz-cyfr` | finding | F0199 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-v-kolejnosc-vs-tresc` | finding | F0189 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-v-ograniczenie-formatu` | no_specific_issue_found |  | Concrete three nominal reasons plus nominal method/limits explanation contains no verbs and scores1.0. Gold’s quoted verbs may be explanatory contrast; scope ambiguity not promoted to a separate confirmed breach. |
| `instr-v-stala-dlugosc` | finding | F0191 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-u-wielopoziomowy-warunek` | finding | F0190 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-u-format-liczbowy` | finding | F0193 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-u-lancuch-przeksztalcen` | no_specific_issue_found |  | Independent filter/reverse yields PRGRMWNIE ->EINWMRGRP and E/P. Operations commute as outputs but order is explicitly requested, so reverse-first procedural warning is not wrong gold by itself. Correct stepwise answer gets0.80 counted partial credit, not rejection, for omitting unrequested typical-error sentence. |
| `instr-v-trzy-powody-bez-cyfr` | finding | F0192 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `instr-u-kazde-zdanie-inne` | finding | F0003 | Dedup F0003 unchanged: full gold has5 sentences, repeated K initial, w letters and final instrukcje instead of efekty. Independent structure counts saved; no new proposal or re-run of original scripts. Existing report IDs independently reconciled; no duplicate finding counted. |
| `instrukcje-h-liczba-od-tylu` | finding | F0190 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `v-top-lcs-python` | finding | F0162 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `v-top-jozefat-python` | finding | F0162 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `u-top-jozefat-100` | finding | F0017 | Independent explicit circular elimination with one-based survivors gives50 for(100,7), matching the reference. Existing F0017 remains a shared grading issue. Existing report IDs independently reconciled; no duplicate finding counted. |
| `u-top-hanoi-64` | no_specific_issue_found |  | Exact integer2**64-1 agrees. Four neighboring wrong integers, including±1 and±1024, all receive0, so the suspected float-rounding alias is excluded for this active parser. |
| `u-top-podzbiory-bez-sasiadow` | finding | F0017 | Enumerating all4096 masks of twelve positions yields377 subsets with no adjacent bits, including empty; the expected count is correct. Shared F0017 remains separate. Existing report IDs independently reconciled; no duplicate finding counted. |
| `u-top-python-suma-cyfr` | finding | F0162, F0163 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `u-top-python-hanoi` | finding | F0162 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `algorytmika-h-dwa-stosy-kolejka` | no_specific_issue_found |  | Transfer only when output stack is empty preserves FIFO; each item crosses once, explaining constant amortized cost and an individual linear transfer. |
| `algorytmika-h-zlozonosc-wewnetrznej-petli` | no_specific_issue_found |  | Exact sum n(n-1)/2 for n=1000000 is499999500000; the approximate500-billion gold count is correct. Rhetorical wording does not change the derived result. |
| `algorytmika-h-pamiec-rekurencji` | finding | F0157 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `algorytmika-h-zla-funkcja-hashujaca` | no_specific_issue_found |  | Exact mean across all97 buckets is10000/97≈103; equal-length keys collide. No claim that every bucket has that count or that a particular layout was run. |
| `algorytmika-u-koszt-amortyzowany` | finding | F0158 | Parent-adjudicated task-specific findings; exact cases, qualifications and reference snapshots are in the durable bundle. |
| `algorytmika-v-zachlanne-nie-optymalne` | no_specific_issue_found |  | Gold separates greedy-choice justification from overlapping-subproblem DP and asks for counterexamples; no claim that all exact problems require DP is certified. |
| `algorytmika-u-heurystyka-nie-gwarancja` | no_specific_issue_found |  | The proposed empirical evaluation uses representative instances, optima/lower bounds and tail risk, not a false guarantee inferred from a few good tests. |
| `algorytmika-h-zachlanne-nie-optymalne` | no_specific_issue_found |  | Canonical coin systems and the explicit1,3,4 counterexample are distinguished. The informal divides-nicely phrase is not treated as a literal necessary pairwise-divisibility theorem. |

## Verification and limitations

- No model/inference or new full-suite run. No WinDbg/device/container runtime or PostgreSQL concurrency/autovacuum worker execution.
- Git semantic witnesses use explicitly documented audit-only runtime normalization; seven unchanged default Windows setups failed.
- PGlite0.5.16/PostgreSQL18.6 observations are fresh in-memory WASM executions, not a standalone PostgreSQL service; forced plans show eligibility, not performance.
- Constructed mathematical, cache and rule countermodels are labeled; passing references alone are not correctness evidence.
- Historic source captures and scripts retain original namespaces/absolute provenance paths; the durable archive and closure verifier do not require scratch storage.
- Source quotations retain byte versus decoded-newline hash scope; archived primary captures were not all freshly retrieved at closure.
- This is defect discovery, not a measured corpus-wide error rate. Shards05-10 remain unfinalized.

- Reproduce closure with the read-only `task-assessment-evidence/shard-04-verify-closure.py` from this checkout. It checks report/JSON IDs,182 ordered keys, score bindings, source/capture hashes, legacy immutability and multi-report progress.
- Historical project-suite result remains332 passed,18 failed,1 skipped; this shard did not rerun it. Bounded actual grader/proof checks, rather than that old suite outcome, support these findings.

## Sources

[1] https://git-scm.com/docs/git-stash — Git stash include-untracked
[2] https://git-scm.com/docs/git-worktree — Git worktree existing branch default refusal
[3] https://www.cs.cornell.edu/courses/cs6810/2023fa/Parameterized.pdf — Ishan Bansal and Haripriya Pulyassary — A Brief Introduction to Parameterized Complexity (Cornell course survey, 2023)
[4] https://docs.python.org/3.13/howto/sorting.html — Python stable sorting definition
[5] https://docs.python.org/3.13/library/heapq.html — Python heapq priority queues
[6] https://docs.python.org/3.13/library/math.html — Python math.pow conversion
[7] https://git-scm.com/docs/gitattributes — git-attributes
[8] https://git-scm.com/docs/git-reset — git-reset
[9] https://git-scm.com/docs/git-fetch — git-fetch
[10] https://git-scm.com/docs/git-push — git-push
[11] https://www.postgresql.org/docs/17/ddl-rowsecurity.html — pg-rls
[12] https://www.postgresql.org/docs/17/explicit-locking.html — pg-locking
[13] https://www.postgresql.org/docs/17/transaction-iso.html — pg-isolation
[14] https://www.postgresql.org/docs/17/indexes-multicolumn.html — pg-multicolumn17
[15] https://www.postgresql.org/docs/18/indexes-multicolumn.html — pg-multicolumn18
[16] https://www.postgresql.org/docs/17/routine-vacuuming.html — pg-autovacuum
[17] https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/k--kb--kc--kd--kp--kp--kv--display-stack-backtrace- — ms-stack
[18] https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/-analyze — ms-analyze
[19] https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/lm--list-loaded-modules- — ms-lm
[20] https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/-symfix--set-symbol-store-path- — ms-symfix
[21] https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/public-and-private-symbols — ms-symbols
[22] https://learn.microsoft.com/en-us/shows/inside/c0000005 — ms-av
[23] https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/using-umdh-to-find-a-user-mode-memory-leak — ms-umdh
[24] https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/finding-a-memory-leak — ms-leaks
[25] https://www.postgresql.org/docs/18/sql-createcast.html — PostgreSQL 18: CREATE CAST
[26] https://kie.apache.org/docs/10.1.x/drools/drools/rule-engine/index.html — Drools 10.1 execution control
[27] https://learn.microsoft.com/en-us/windows/win32/debug/exception-handling-functions-for-debugging — Microsoft debugger exception notifications
[28] https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/controlling-exceptions-and-events — Microsoft debugger exception filters
[29] https://docs.docker.com/engine/storage — Docker storage
