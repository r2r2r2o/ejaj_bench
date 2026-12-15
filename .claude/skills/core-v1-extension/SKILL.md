---
name: core-v1-extension
description: Use when continuing the core-v1 extension in ejaj_bench - checking a queued card listed in docs/rozszerzenie-core-v1-*.md ("sprawdź kartę", "continue core v1"), or selecting the next batch of candidate tasks and creating its batch doc.
---

# core-v1 extension: batches and cards

## Overview

Each batch doc (`docs/rozszerzenie-core-v1-*.md`) lists cards; each card is one task whose grader gets an author test, a fix and a short evidence entry. Admission to the core still needs independent review — never mark anything `przyjęty`.

Core principle: **every claim in a card entry is backed by a run you did** — old-grader scores for "Błąd", test counts for "Zmiana i dowód", a replay for Qwen.

## Running anything

The Windows host Python has no pytest. Run tests and tools from WSL against the Windows tree:

```bash
wsl -e bash -lc 'cd /mnt/c/Users/Archi/Desktop/OpenCodeProjects/ejaj_bench && ~/ejaj_bench/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_core_extension_61_75.py'
```

Same prefix for `tools/*.py`. Code and SQL graders execute only there (isolation); a skip means the run proved nothing. The registry loads in ~50 s per process, so batch many probe answers into one script run.

A probe script stored outside the repo (e.g. in the scratchpad) imports the venv's editable install, which is another clone at `/home/archi/ejaj_bench`, not this tree. Run it with `PYTHONPATH=<this repo>` and print `localbench.__file__` once. To measure the old grader, extract `git archive HEAD localbench` to the scratchpad and point `PYTHONPATH` there.

## Selecting a batch

1. `tools/dobor_rozszerzenia_rdzenia.py --sprawdz` (WSL prefix above) — every listed batch must be `zgodna`.
2. Ask the user for N (cards per group) unless given, and confirm before selecting while the current batch still has unchecked cards; then `--nastepna N`. `UWAGA` lines go to stderr.
3. Show the user the result and get decisions on: each `UWAGA` (an exhausted domain passed its slot to the next ranked domain, or a group came up short: shorter batch, other kind, wider domains), and any key you judge a near duplicate of an earlier card or pilot candidate (compare titles/prompts only). Record an accepted duplicate in `BLISKIE_DUPLIKATY` and rerun.
4. Never open answers or scores of candidate keys while selecting.
5. Create `docs/rozszerzenie-core-v1-<first>-<last>.md` by copying the previous batch doc's structure: source and pool (the tool's `pozostało` count), selection rule, skips and fallbacks with reasons, author-test rules, the table exactly as the tool prints it (header `| # | Grupa | Zadanie | Poziom | Stan |`, rows `| 76 | Liczby | \`key\` | 5 | kolejka |` — `--sprawdz` parses the rows), and "Karty i dowody" naming `tests/test_core_extension_<first>_<last>.py`. Add a forward link in the previous doc, append `("<doc>.md", N, 3)` (rule 3, current since 338–387: `DZIEDZINY_REGULY_2`, then `DZIEDZINY_REGULY_3` once a group's first level is exhausted) to `PARTIE`, rerun `--sprawdz`. When even rule 3 runs short, the user decides on a new level of domains.

## Checking one card

1. **Contract from the prompt only.** Independent requirements → partial credit (0.5 / 1/3 / 0.25); indivisible correctness → 0/1.
2. **Find the live grader.** Grep `localbench/tasks/_internal/` for the key: any hit may replace or wrap the evaluator after registration (e.g. `shard08_review.STRUCTURED`, `shard08_contradictions.PATTERNS`, `grupy_ocena.GRUPY_OCENA`, `fence_strip.KEYS`, `literal_requires`, `integracja_review`, `shard07_completion`). Confirm in a probe run that `get_task(key).evaluator` is the code you edit (`__module__`, `__qualname__`); otherwise edit that grader or remove the override entry. `uzupelnienia.py` may supply `solution`/`expect` — check what `reference_solution(get_task(key))` returns.
3. **Probe the old grader first.** Score the reference, correct paraphrases (bold, labels, other wording) and plausible wrong answers (alternatives, later contradiction, negation, wrong unit, keyword salad) with the unchanged grader. Only scores you observed go into "Błąd".
4. **Write the tests** in `tests/test_core_extension_<first>_<last>.py` (`_check(key, answer|None, expected)` via `evaluate_response_b`; `None` = reference; older regression tests such as `test_0408_*` use `quality._evaluate`, which reaches the same evaluator): reference, ≥2 correct variants, ≥4 negatives, partial cases. Code/SQL: guard with `require_host_isolation()`.
5. **Fix the grader.** Text: a task-local evaluator using `presentation_text` + `fold_diacritics`, binding values to declarations. Code: extend `test_code`. SQL: add `sql_fixtures` with a second database that separates orders and values the first one conflates; avoid cases the prompt leaves unspecified (ties, rounding mode).
6. **Keep the TaskSpec unchanged** — see table below.
7. **Register** a label in `pilot_text_rubrics` (`localbench/tasks_version.py`) for text graders: `<area>:<what-is-checked>-v1`, e.g. `'math:exact-final-discount-price-in-pln-v1'`; bump `-vN` when you change an already-labelled grader.
8. **Run** the card tests plus every test that greps the key, the module you edited, or the old evaluator name. Update old tests only where the contract deliberately changed, and say so in the entry.
9. **Replay Qwen** (diagnostic): in `results/bench-20261211-155835.json`, `models[0].quality.tasks` is a list — take the record whose `key` matches, score its `answer` with `evaluate_response_b(get_task(key), answer)`; the old score is the record's `score`. When a score rises, read the answer and confirm it is correct.
10. **Doc entry** (format below), table status, progress line.

Per card: steps 1–10 only. Manifests, audits and the full suite run once per batch (below); report a card as checked, the batch as done only after those.

## TaskSpec stability

| You did | Effect | Do instead |
|---|---|---|
| Set `.kind = "numeric"` on a grader that was not numeric | verifier `consistency` → `structured`; schema, leakage shape and `declaration_count` change; `v3_audyt` fails | Drop the attributes unless the old evaluator had them |
| Replaced a `must_have`/`requires` evaluator with a plain function | `rubric_judge` → `consistency` | Add the key to `_TEXT_RUBRIC_KEYS` in `localbench/v3/classification.py` |
| Wrapped the grader and lost attributes | same as above | Compare with the file's `# verifier_kind=` header |

Verify per card, in the probe script:

```python
import json
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec, channel_a_schema

runspec = json.load(open("results/runspec-9e0a390d7cb4.json", encoding="utf-8"))
spec = TaskSpec.from_task(get_task(key))
assert {**spec.to_public_dict(), "channel_a_schema": channel_a_schema(spec)} == runspec["prompts"][key]["v3"]
```

Compare with the runspec, not with `manifest/task-spec-v3.json` (that one also stores `source_path`).

At batch end, `manifest/task-spec-v3.json` must have no content diff.

## Files and line endings

Keep each file's existing line endings in the working copy (many task files are CRLF there, `quality.py` and some `_internal` files are mixed); a partial edit can leave a file mixed. `core.autocrlf=true`, so `git show HEAD:` blobs are always LF: compare with the working copy before editing, not with HEAD. Count bytes with Python (`b.count(b'\r\n')` vs `b.count(b'\n')`); `grep -c $'\r'` in Git Bash is unreliable. Edit as LF text and write back in the file's own style; in a mixed file, edit bytes in place.

## Doc entry

```markdown
### 61. `key` — sprawdzony

- **Kontrakt:** what a correct answer is, from the prompt; scale and partial criteria.
- **Błąd:** observed old-grader failures (false passes and under-credited correct answers).
- **Zmiana i dowód:** what the grader now checks; "Przeszło N prób karty i M istniejących regresji"; WSL for code/SQL. Qwen: old → new.
```

Table status: `sprawdzony; poprawiono rubrykę` / `rozszerzono próby wykonawcze` / `dodano drugą bazę testową`.

## Batch-end checks (before reporting the batch done)

1. `tools/tasks_version.py --out manifest/tasks-manifest.json` — only batch keys change.
2. `tools/v3_migracja.py --manifest` then `--check` → `zgodny`.
3. `tools/v3_audyt.py` — no errors beyond those on the previous commit.
4. `tools/rdzen_lista.py --wpisz` then `--check` — same candidate and admission counts; only the set label moves.
5. `tools/dobor_rozszerzenia_rdzenia.py --sprawdz` — all `zgodna`.
6. Full suite `-m "not toolchain" -n 4 --dist loadscope` (~65 min). Rerun each failure on a clean `git worktree` of the previous commit; report new failures separately from pre-existing ones.
7. Add "Sprawdzenia zbiorcze" to the batch doc with these results.

## Common mistakes

- Writing "Błąd" from guesses instead of old-grader runs.
- Editing a task file whose evaluator an `_internal` override replaces.
- Running pytest on the Windows host, or accepting skipped exec tests.
- Letting a verifier kind drift because a grader gained or lost attributes.
- Deciding exhausted quotas or near duplicates without the user.
- Changing a shared grader (`number_is`, `prob_set`, `has_num`) in place: every task using it changes. Wrap it per task; for single-number answers use `localbench/tasks/_internal/single_answer.py`, and copy the attributes the old evaluator had (`params`, `expected`, `kind`).
- Stem regexes that miss Polish inflection or match inside words: `kierunk\w*` misses „kierunek”, `przeslank\w*` misses „przesłance”, `(?<!nie )` also fires after „linie ”. Use `(?<!\bnie )` and check each stem against the reference and the Qwen answer.
