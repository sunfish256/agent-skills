---
name: astra-tune-instructions
description: Audit and improve named instruction files, skill behavior and selection triggers using matched task evaluations. Protect operational requirements, prepare a diff and wait for approval before replacement.
---

# Tune instructions for Astra 6.3

Scope: edit only the instruction files the user names (AGENTS.md, custom instructions, prompt files, SKILL.md and associated selection metadata). Touch no code.

## Protect required behavior

Inventory effective global, project, override and nested instructions relevant to each named target. Only edit named targets. Record original hashes and effective precedence. Build a protected checklist before trimming. Preserve user preferences and required wording, evidence and knowledge-base lookup, identity and timestamp verification, recipient and thread checks, real mentions, draft formatting, duplicate prevention, explicit send authorization, permissions, access restrictions, privacy, safety, reporting, scope, commands and completion criteria. Treat domain-specific formatting as functional. Keep uncertain requirements. Do not copy private instructions into another scope.

## Compare controlled variants

1. Preserve a unique private backup before edits. Do not overwrite earlier backups or proposals. Keep originals in place. Group candidates by duplication, obsolete guidance, generic style or redundant process. Explain each proposed cut and its intended benefit. Keep project facts accurate.
2. Select 3–5 representative real tasks with known outcomes and negative cases. Include boundary cases for protected workflows, such as a missing source, ambiguous recipient or prior send. Use redacted fixtures, mocked tools and isolated sessions. Never replay real sends, external writes or production actions.
   For skills include intended prompts, nearby non-triggers, scope conflicts and the affected regression cases (use local evaluation cases when available). Test selection separately from behavior. Prefer a deterministic check for mechanical rules. For subjective differences, shuffle outputs and hide variant identity from the judge before scoring. An inspection of text is not a runtime test.
3. Establish a baseline. Change one group at a time in isolated copies. Verify each session loaded the intended variant. Match model, reasoning effort, tools, inputs and context. Compare against baseline and last accepted version using a per-task rubric for correctness, evidence, required format, permissions, completion and cost. Repeat noisy comparisons.
4. Reject any protected-rule loss or task regression. Restore the group and test individual edits if useful. For uncertain or unavailable tests, give a specific retest plan and mark the proposal unverified. Never infer success from shorter text. Recheck all protected requirements and rerun the combined final candidate.
   For consequential changes, review the combined diff and failed cases separately. For high-impact work, use a separate read-only reviewer if permitted and available. Give the task, evidence and criteria without suggesting a verdict. No recursive delegation, duplicate reviews or external writes. If unavailable, label the check as self-review. If independence was required, leave that requirement open. Recheck material fixes. P2 alone never requires another round. Rank findings by impact: P0 critical harm or data loss, P1 material defect or unmet requirement, P2 minor improvement. Resolve P0/P1 or obtain an explicit decision before endorsing the affected outcome.
5. Organize retained text around goal, context, constraints and verifiable completion where useful. Save a sibling .proposed file only where supported and permitted, otherwise show the proposed diff inline. Report before/after size, protected checklist, task results, skipped checks and unified diff. Do not auto-apply, including unattended runs.
6. Replace only after explicit approval of the exact diff and a verified backup. Recheck hashes and refuse stale edits. Verify saved content and effective scope. Do not change application code, publish or commit as part of this audit.

Adapted from https://github.com/51bodila/101-percent-of-astra-6.3/tree/9a169a78d07850f09da5a276dd472f3ea27cb02a/skills/astra-tune-instructions (MIT, see LICENSE).
