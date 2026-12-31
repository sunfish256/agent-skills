---
name: algorithm-review
description: "Evaluate algorithm or firmware experiment claims, model comparisons, FP reduction, regressions and technical release readiness. Use proactively during interactive or autonomous algorithm and firmware development at experiment design, finalist selection and before reporting improvement or completion, even without an explicit review request. Also use for 検証結果は妥当？ or リリースしていい？ when technical evidence matters. Skip translation, plain summary, PRD writing alone and nontechnical follow-ups."
---

# Algorithm evidence review

Start with a scoped technical judgment in the user's language. Distinguish supported, contradicted and insufficient evidence. State whether the measurements support the claim and separately whether known release criteria are met. This review grants no release authorization.

## Review at decision points

- Before experimentation, check the proposed baseline, inputs, split independence, metrics, constraints and what would count as improvement. For material uncertainty, identify a falsifier and the smallest representative pilot with a control. Flag design gaps before tuning. Do not require results at this stage.
- During exploration, use lightweight checks of comparability, the objective and relevant regressions on each trial. Keep all required tests and constraints in force. Reserve full review for shortlisted candidates, material changes to the evaluation protocol or unexpected regressions.
- Before selecting a finalist, review the evidence below using exploration data only. Before claiming improvement or reporting completion, review the final evidence and scope claims to what was measured. Reuse an unchanged review and assess any new evidence without repeating identical work.
- Return gaps to the development workflow for any authorized fixes and rechecks. Never tune against a final holdout or reuse it to validate a revised candidate. If required evidence is missing, report the limitation and withhold the affected conclusion.

## Establish comparability

Read relevant primary reports and corrections. Record date, source, versions, model/build flags, hardware, input mode, configuration, test window, cohort, sample unit, exclusions and denominator for both arms. Separate simulations, PC, device replay and live runs. Check recording identity, missing frames, calibration, triggering, concurrent workloads and selection bias. Do not pool incompatible arms. Identify changes that confound attribution.

## Check only relevant dimensions

- Recompute counts, rates, absolute percentage-point and relative changes when supported. Preserve FP, TP, FN and their plurals. Distinguish FP per exposure from reduction on a preselected FP set. Verify TPR = TP/(TP+FN) on eligible labeled events. Zero denominators are undefined. Check class and subgroup regressions, paired outcomes, holdout leakage and coverage. Never infer unchanged TPR from FP-only samples.
- Check independent units, repeated measures and uncertainty. Use paired or cluster-aware estimates when supported. Report small samples and missing raw distributions. Do not infer percentiles, significance or a population rate from aggregates that cannot support them.
- For runtime, separate calls from cycles and full-pipeline from component times. Compare mean, P95/P99 when available, maximum, deadline misses with denominator, longest streak, queued jobs and recovery. Check memory, concurrent workload and data transfer regressions where relevant. Mark unmeasured items explicitly. Keep projected speedups separate from device observations.
- Apply only documented acceptance criteria and scope. A missing optional metric is not automatically a blocker. Distinguish failed criteria, missing required evidence and residual risks. Never relax a technical criterion for delivery timing.

## Return the decision inputs

For consequential finalist or release judgments, independently recompute the key comparison from authorized evidence when possible. For high-impact work, use a separate read-only reviewer if permitted and available. Give the task, evidence and criteria without suggesting a verdict. No recursive delegation, duplicate reviews or external writes. If unavailable, label the check as self-review. If independence was required, leave that requirement open. Recheck material fixes. P2 alone never requires another round. Rank findings by impact: P0 critical harm or data loss, P1 material defect or unmet requirement, P2 minor improvement. Resolve P0/P1 or obtain an explicit decision before endorsing the affected outcome. A missing required metric, skipped check or changed cohort cannot count as a pass.

Give the strongest supported conclusion first. Include a compact baseline/candidate/delta table when useful, direct source links and the smallest next test that resolves a consequential gap. For a combined release question, pass the technical conclusion unchanged to the decision step. Do not chain another review from a delegated assessment, modify data, run new experiments, send messages or approve deployment as part of this assessment.
