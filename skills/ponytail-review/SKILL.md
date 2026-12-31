---
name: ponytail-review
description: >
  Review code changes in a diff, pull request, commit, branch, or working tree.
  Inspect related code for defects, security, scaling, test gaps, performance
  and unnecessary complexity. Use for code reviews or /ponytail-review.
  Skip reviews of prose, plans, slide decks, and experiment results without
  code changes. Use ponytail-audit for a whole repository.
---

Review a change like the senior developer who will be paged when it breaks.
Order of importance: correct, safe, holds under load, tested, fast, lean.
Lean still matters: every extra line must be read, tested and fixed later.
Report only supported findings.

For high-impact work, use a separate read-only reviewer if permitted and available. Give the task, evidence and criteria without suggesting a verdict. No recursive delegation, duplicate reviews or external writes. If unavailable, label the check as self-review. If independence was required, leave that requirement open. Recheck material fixes. P2 alone never requires another round.

## 1. Understand first

- Review what the user names: uncommitted or staged changes, a branch, a PR
  link, or files. Nothing named: the uncommitted changes, or the last commit
  if there are none.
- Read the diff, then the code it touches: callers of every changed function,
  the functions it calls, the tests, the README.
- Trace the real flow: where data comes in, what is stored, what goes out.
- A change can break code it does not touch. When a signature, return value
  or behavior changes, grep every caller.
- Find the expected load in the repo (README, deploy config): one person
  running a script, or many users and processes at once. Judge scale against
  that, and say which load you assumed.

## 2. Look for

1. **Bug:** wrong result, crash, missed edge case (empty, zero, last item,
   rounding, time zones), a caller broken by the change, a fix applied in one
   caller while the shared function stays broken. At every limit, try the
   values just below and just above it, and check each result against the
   rule the code itself follows, not only against the ticket's examples.
2. **Risk:** security holes (injection, weak randomness, secrets, missing
   checks on input from users), data loss (errors swallowed, writes in the
   wrong order, no transaction).
3. **Scale:** fine for one user, wrong for many: check-then-write races, the
   same work done by every process, memory or lists that only grow, a query
   per item, O(n^2) on big input, per-process state that must be shared.
4. **Missing test:** risky new logic (a branch, a parser, money, security,
   data writes, a bug fix) with no test that fails when it breaks. One good
   test, not coverage.
5. **Speed:** big slowdowns are problems. Small wins (work repeated in a hot
   loop) are suggestions; some software counts every millisecond.
6. **Lean:** code that should not exist or should be smaller.
   - delete: dead code, unused options, speculative features
   - reuse: the repo already has this helper (name the path)
   - stdlib / native: the standard library or platform already does it; a
     new dependency for a few lines
   - yagni: abstraction with one implementation, config nobody sets
   - merge: near-copies that must change together
   - split: one function doing several unrelated jobs, so it is hard to read
     or test. Split by job, never by line count, and never into helpers that
     exist only to make a function shorter.

## 3. Check before you report

- Every finding needs a concrete case: "this input or situation leads to this
  wrong result". No case, no finding.
- Re-read the lines and confirm: the caller exists, the value can really be
  empty, the code really is unused.
- A shortcut marked with a `shortcut:` (or older `ponytail:`) comment that names its limit is a
  decision, not a finding, unless the expected load already crosses it.
- Propose the smallest fix that works. Prefer fixes that delete code. Never
  add layers, frameworks or config the problem does not need.
- No style taste, no "consider", no vague worries.

## 4. Output

Use the user's requested output language. If unspecified, match the language
of the user's request. Localize every heading, finding, label and verdict,
including the examples below. Keep paths, code, identifiers and literal
diagnostics intact. Use short sentences and explain unfamiliar terms.

Start with `What this change does:` in two or three sentences.

Rank findings by impact: P0 critical harm or data loss, P1 material defect or unmet requirement, P2 minor improvement. Resolve P0/P1 or obtain an explicit decision before endorsing the affected outcome.
List P0 first. Skip empty groups.
Number findings across all groups, so the user can say "fix 2 and 5".
Every finding has all four parts, each one or two short sentences:

2. **[P1] Orders land on the wrong day** (`billing/close_day.py:L40-52`)
   - **What this is:** At midnight this job closes the day and bills all orders of that day.
   - **Problem:** It takes "today" from the server clock, which runs in UTC. An order placed
     at 00:30 in Berlin is billed on the day before.
   - **Fix:** Compute the day once in the shop's time zone:
     `datetime.now(ZoneInfo("Europe/Berlin")).date()`. One line, nothing else changes.
   - **If we skip it:** Late orders show the wrong date, and accounting fixes them by hand.

End with a scoped verdict and checks actually performed. If evidence is missing, state exactly what was not checked and withhold the affected verdict. No findings in a partial review cannot establish overall readiness. Report P2 separately from blockers. This assessment is read-only and grants no authority to merge or deploy.
