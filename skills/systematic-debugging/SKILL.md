---
name: systematic-debugging
description: "Investigate a technical bug, failing test, unexpected regression or implementation mismatch before fixing it. Use for reproducible or intermittent software and firmware faults, 原因調査, 再現不具合 or 実装差の切り分け. Skip translations, summaries, routine review, feature design and standalone metric or release judgments."
---

# Systematic Debugging

<!-- Modified 2026-12-21 from https://github.com/openai/plugins/tree/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/superpowers/skills/systematic-debugging (MIT, Jesse Vincent). Adapted scope, evidence gathering, tests and handoffs. -->

Trace the first meaningful divergence before choosing a corrective change. Scale the investigation to the issue. For diagnosis-only requests, keep the target read-only and report findings without implementing changes. A request to fix includes verification.

## 1. Isolate the failure

- Capture the expected and observed results, exact error, relevant versions, inputs and smallest reproducer. Track frequency and conditions for intermittent failures. Review recent code, dependencies, configuration and environment changes.
- Prefer existing logs and tests. In a multi-stage system, compare inputs, outputs and effective configuration at each boundary. Narrow to the first stage where a matched working and failing run differ. Trace unexpected values to their origin using `root-cause-tracing.md` when useful.
- Add temporary, narrowly scoped diagnostics only when authorized and necessary. Use sanitized examples and presence checks. Never dump credentials, raw environment values or sensitive payloads. Avoid production side effects.
- If blocked, give the best supported finding, what remains unknown and the smallest discriminating check. A missing reproduction is not evidence of a fix.

## 2. Compare against a working case

Find a known-good implementation or run. Hold inputs, versions, state, timing and configuration constant where practical. List differences, dependency assumptions and missing evidence. For two implementations, align identical test vectors and intermediate values before attributing the discrepancy to either side.

## 3. Test one hypothesis

State a falsifiable cause, supporting evidence and what would refute it. Change one variable in an isolated test and compare outcomes. Remove failed probes before testing another explanation. After repeated failures (especially three unsuccessful changes), reconsider the reproducer, hidden coupling and architectural assumptions. Continue independent investigation. Ask only when a scope change or consequential decision requires it.

## 4. Correct and verify within scope

- Preserve the smallest failing case first. Use the existing `tdd` skill if available for a regression test. If automation is infeasible, record a repeatable manual check and its limitations.
- Change the cause with the smallest justified patch. Consult `condition-based-waiting.md` for intermittent timing and `defense-in-depth.md` for additional protection when multiple independent entry points warrant it. Treat reference examples as illustrative, never as commands to run blindly.
- Replay the original case and nearby controls, then run relevant regression tests. Compare observed results, exit status and failures. Verify the intended revision and actual execution counts. Zero executed cases or skipped required checks leave verification open. For a flaky issue report repetitions, failures and residual uncertainty. If it still fails, revisit the evidence before trying a new fix.
- Use existing CI tooling for CI-specific logs. Leave algorithm performance and release judgments to `algorithm-review` when applicable. Do not infer a broad quality improvement from a single repaired case.
- Report the result first, then the cause and evidence, changes if any, checks actually run and remaining risk. Label hypotheses and unverified outcomes clearly.
