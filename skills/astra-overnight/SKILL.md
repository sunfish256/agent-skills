---
name: astra-overnight
description: Run a bounded, explicitly requested optimization loop for one measurable objective under hard regression constraints. Use for repeatable offline benchmarks, including overnight experiments. Algorithm and firmware optimization require algorithm-review at final validation.
---

# Overnight loop for Astra 6.3

## Before the first run

Use only for repeatable, isolated experiments. Resolve missing material choices with the user up front. Record the following in the experiment brief.

- One objective, units, direction, exact command and parser. Define all hard constraints, their checks, tolerances and reference values. Include relevant correctness, resource limits and subgroup regressions. Compare relative limits against the original baseline throughout, never a drifting incumbent.
- Allowed paths and commands. Treat the evaluator, tests, splits, data, dependencies and scoring configuration as immutable. No production, personal data, new services, package changes, push or merge. Use an authorized offline fixture. Freeze a separate representative holdout before tuning. Keep it out of exploration and prevent overlap by relevant entity or time. If unavailable, agree to exploratory results only and make no generalization claim.
- Fix hardware, build flags, warmups, seeds and load. Define repeat count (default 5 paired runs), minimum meaningful improvement, noise margin and tie tolerance in advance. For noisy metrics estimate variability using repeated unchanged runs. Increase repeats if needed. Do not accept an inconclusive result.
- Set per-run timeout, wall deadline, trial cap, token budget and consecutive non-improvement limit (default 10). Use enforced budgets where available. A prompt alone cannot guarantee cost or background execution. If a required hard limit cannot be enforced, resolve it before starting.
- Use a clean, dedicated disposable worktree on a fresh astra-overnight/<tag> branch. Record initial SHA and verify branch and status before each mutation. Keep logs and artifacts outside tracked files, one directory per trial. Never reset a shared tree or overwrite other changes.

## Run and decide

1. For uncertain changes, start with the smallest controlled trial that could refute the hypothesis. Run the unchanged baseline, critical checks and constraints before changing anything. Stop on invalid baseline, infeasible required checks or unstable measurements. Save raw values and baseline SHA.
2. Change one idea on permitted paths. Inspect diff, commit only intended files locally and record SHA. Run critical tests and every hard check on every candidate before retention. Confirm the actual revision, expected cohort and required checks ran. Fail closed on empty evaluations, skipped requirements, changed denominators, missing, nonfinite or malformed results, runner error, timeout or violated limit. Preserve logs.
3. Alternate candidate and incumbent on identical inputs in isolated builds. Orient paired deltas so positive is better. Require median improvement greater than both the practical minimum and noise margin, with at least 80% of pairs improving. This is a screening heuristic. Use a stricter pre-agreed statistical test when warranted. A simpler equivalent candidate may win only under an explicit tie policy, with all paired differences inside tolerance and a measured complexity reduction. Count ties toward saturation.
4. Append to results.tsv after every attempt including crashes. Include trial, parent and candidate SHA, hypothesis, seconds, raw log paths, objective, uncertainty, constraint results, status and reason. Retain accepted candidates. Otherwise restore the incumbent only in the dedicated worktree after verifying expected branch, HEAD and clean status (git reset --keep to the recorded SHA). Stop on unexpected state. Never delete unrelated files.
5. Stop at the first budget, saturation, repeated infrastructure failure or exhaustion of in-scope ideas. Reserve time for validation. If interrupted, record unfinished checks. Resume only after reconciling history and logs.

## Final validation

For algorithm or firmware optimization only, use algorithm-review on the shortlisted exploration results before freezing the winner. Keep the per-trial checks above unchanged. Do not expose the holdout during selection.

Rebuild the selected commit cleanly. Run the full suite, repeat checks and compare the frozen winner and original baseline on the untouched holdout once under the locked protocol. Never iterate on holdout feedback. On failure or incomplete evidence report the best exploration result as unvalidated and do not recommend merging.

For algorithm or firmware optimization only, a final algorithm-review of the available evidence is mandatory before reporting validated improvement or completion. Include the frozen comparison, relevant regressions, unmet criteria and missing evidence. If the skill is unavailable or required evidence is inconclusive, report the affected result as unvalidated and do not recommend merging. Keep the review read-only. Never reopen tuning based on holdout results. Other optimization tasks follow the standard validation above.

For a consequential finalist, use one independent read-only assessment of the frozen comparison, incorporating the required algorithm review where applicable. For high-impact work, use a separate read-only reviewer if permitted and available. Give the task, evidence and criteria without suggesting a verdict. No recursive delegation, duplicate reviews or external writes. If unavailable, label the check as self-review. If independence was required, leave that requirement open. Recheck material fixes. P2 alone never requires another round. Rank findings by impact: P0 critical harm or data loss, P1 material defect or unmet requirement, P2 minor improvement. Resolve P0/P1 or obtain an explicit decision before endorsing the affected outcome. Do not rerun the holdout for reviewers. If required independence cannot be established, report the candidate as unvalidated.

Report baseline and winner SHAs, measured deltas and spread, each constraint, holdout result, counts by outcome, elapsed time, stop reason, log location and diff summary. Leave merge to the user.

Adapted from https://github.com/51bodila/101-percent-of-astra-6.3/tree/9a169a78d07850f09da5a276dd472f3ea27cb02a/skills/astra-overnight (MIT, see LICENSE).
