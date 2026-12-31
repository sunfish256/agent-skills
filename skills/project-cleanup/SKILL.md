---
name: project-cleanup
description: Audit and clean up project files, scripts, documents, and handoffs using the project's AGENTS.md conventions. Use when asked to organize files, remove leftovers, or decide what is still needed.
---

# Project cleanup

Treat a cleanup request as a request to actively simplify the project, not merely list possible improvements. Begin with a project-wide view of its purpose, maintained outputs, directory structure, documentation, tests, and recurring workflows; then prioritize changes that reduce maintenance effort and make the next task easier. Respect an explicitly narrower scope or an audit-only question.

Determine what the project still needs before changing its structure. A file being old, unreferenced, generated, or under work/ does not by itself make it disposable. Equally, do not retain clutter merely because it might someday be useful: establish its concrete purpose, dependency, or recovery value and act on the evidence.

This is a global skill. Resolve the target project from the user's request or working directory; never assume a particular project, domain, date, or local path. Treat the layout below as an example. Follow the target project's instructions and explicit user choices. Do not edit shared templates or propagate rules to other projects unless requested.

## Establish the current purpose

Read project instructions and the current handoff, if present. Verify their claims against actual files, configurations, entry commands, and relevant execution state. Distinguish current deliverables, provisional outputs, test fixtures, and unfinished work. Preserve paused jobs; inspecting a project does not authorize restarting them.

If the request only asks whether files are needed, provide an audit. If organization is requested, carry out authorized changes. A request to execute a previously reviewed cleanup authorizes that concrete scope; do not ask for the same approval again. Resolve uncertainty before deleting unique source data or user work. If further approval is necessary, first finish unaffected work and present the exact candidates and consequences.

For an authorized cleanup, carry justified consolidation, relocation, removal of verified disposable files, and stale-document corrections through execution without seeking approval for each routine step. Look across directory boundaries for duplicate responsibilities, competing instructions, abandoned workflows, and unnecessary retained intermediates. Prefer a coherent simplification over isolated cosmetic moves, while avoiding unrelated redesign. Isolate unresolved candidates and continue the rest; ask only when missing information affects correctness, scope, or irreversible loss of unique work.

## Trace dependencies

Inventory meaningful directory groups and sizes without following junctions or symlinks into external runtimes. Inspect nested repositories and local modifications; do not prune an imported checkout as though it were a scratch directory. Do not print credentials from configuration files.

For each candidate, check:

- Its reader, generator, command-line entry point, configuration reference, and document links. Text search is evidence, not proof of non-use: inspect dynamically constructed paths and manual procedures where relevant.
- Whether it is an original input, an expensive or unavailable remote acquisition, a resume marker, a calculation record, a human review input, or a final artifact.
- Whether another file actually supersedes it. Matching names or overlapping periods are insufficient; compare hashes for exact duplication, and inspect content before claiming semantic equivalence.
- Whether it is required to reproduce or verify the current result. A before-edit workbook and its package-check script may be a useful pair even after the edit is complete.
- Whether removal would discard the only evidence supporting a documented claim or unresolved issue.

Do not fetch remote data, run mutating generators, or rerun expensive workflows merely to classify files. Prefer existing receipts and read-only inspection. Record uncertainty when those are insufficient.

## Classify by purpose

Honor the project's layout and explicit user choices. When no layout exists, these are useful defaults:

| Location | Purpose |
| --- | --- |
| deliverables/ | Final artifacts intended for recipients to read or use, and only their required runtime/display dependencies |
| data/ | Original inputs, retained acquisitions, review inputs, and reproducibility evidence |
| scripts/ | Maintained collection, generation, and verification tools |
| docs/ | Durable explanations, operating instructions, and decision rationale |
| work/ | Scratch exports, exploratory probes, intermediate files, and QA artifacts |

A requested assessment can be a deliverable; an internal source investigation may fit docs/ better. Decide from intended use, not extension. A report's machine calculation evidence can live in data/ without accompanying the report if it is not needed to open, display, or use it. Explicitly identify dependencies on work/ that ought to be retained or relocated.

Apply the handover test to every file in deliverables/: is this an intended final artifact, or does its recipient need it to open, use, or display one? Generation, verification, and traceability alone do not qualify. Keep scratch calculations, intermediate exports, QA reports, verification images, and execution logs in work/ unless requested as final outputs. Keep source/reference evidence in data/ and maintained reproduction tools in scripts/.

Keep the root for instructions, configuration, the handoff, and entry documents. Preserve legitimate application/repository layouts instead of forcing all source code into scripts/. Create directories only when needed, avoid equivalent aliases and per-session folders, and use matching work-item subdirectories where useful. Keep stable filenames for maintained outputs and period-based names for recurring outputs.

Classify candidates as retain, relocate, consolidate, delete candidate, or unresolved. Give the reason and affected dependency. Keep expensive caches until replacement completeness, resume requirements, and retention needs are established. Overlapping trial and production caches are not automatically interchangeable.

## Review document content

For a general project cleanup, review AGENTS.md, SESSION_HANDOFF.md (or the project's equivalent), and maintained project documentation for content as well as placement and links. Respect a narrower user-requested scope. In a small project, cover all maintained documents; in a large project, prioritize instructions, entry documents, current operating procedures, and documents affected by the cleanup, and disclose what was not reviewed. Distinguish maintained guidance from original references, third-party material, and historical evidence; preserve their provenance.

- AGENTS.md: check whether durable rules are still applicable, consistent with explicit user decisions, and free of redundant or conflicting instructions. Move temporary progress to the handoff when needed; do not silently weaken constraints to match an implementation defect.
- Handoff: make current state, unfinished work, blockers, and next actions easy to find. Consolidate completed history and repeated verification results, retaining outcomes that affect future work and links to necessary evidence. Distinguish results from different versions or dates; an old test count is not current validation. Check information density as well as line count; long packed lines do not make a concise snapshot.
- Other maintained documents: establish each document's reader and purpose, and check commands, configuration names, paths, and behavioral claims against available implementation and evidence. Identify stale instructions, contradictory descriptions, and unnecessary duplication. Choose an authoritative home for shared details and link to it, retaining useful audience-specific summaries and essential decision rationale.
- Navigation: ensure the README or equivalent entry document leads to the relevant setup, operation, and reference material. Keep each procedure coherent enough to follow without reconstructing it from scattered fragments.

Content review is required within that scope; rewriting is only needed when it improves correctness or usability. Apply justified corrections and consolidation when cleanup is authorized; for an audit-only request, report proposals. A successful link check alone does not establish that documentation is current or organized. Resolve contradictions from evidence and user decisions, or report them as unresolved instead of guessing.

## Review tests and verification effort

Include maintained tests, verification scripts, and recurring validation instructions in a general cleanup. Assess the failure each check detects, whether that protection is still relevant, overlap with other checks, and execution cost. Consider consolidating redundant coverage, removing obsolete checks for retired behavior, and replacing blanket full-suite runs with checks appropriate to the changed behavior. Test count or runtime alone does not establish waste.

Before removing or weakening a check, identify the detection capability lost and whether retained coverage protects the same meaningful behavior. Preserve regression coverage for known failures and checks protecting data integrity, isolation, reproducibility, and release contracts. Do not weaken checks merely to make failures disappear; distinguish an implementation defect from an obsolete expectation. Honor project-required validation unless its revision is within the authorized scope and supported by evidence.

Use existing test definitions, callers, configuration, and prior results to guide the review; do not run an expensive suite merely to inventory it. After changes, run affected checks and broaden only when shared behavior, failures, or unresolved risk justify it. Avoid creating extra tests or verification artifacts that only restate the cleanup implementation. Report consequential coverage or execution-frequency changes and any unresolved gaps.

## Execute and verify authorized changes

Use a concrete source-to-destination mapping. Update consumers, generators, configuration, README links, and the handoff together so the next run does not recreate the old structure. Avoid overwriting destinations. Before deletion, resolve paths, check project boundaries and links, and operate only on the authorized set. Avoid broad cleanup commands across nested repositories or linked runtimes.

Verify moved artifact bytes where preservation is intended, resolve changed references, and perform the smallest meaningful offline check. Inspect affected deliverables in their native format when content or rendering changed; mere relocation does not require regenerating them. Report pre-existing broken paths separately from cleanup regressions.

Keep the handoff a current snapshot only when future work needs the new context. Update sections in place, remove resolved or duplicate items, and retain the objective, constraints, decisions, unfinished work, blockers, next steps, and essential verification references. Aim for at most 80 concise lines when the project uses short handoffs; do not drop unresolved context to meet that target. Re-read before saving if concurrent edits are possible. Keep durable rules in AGENTS.md and progress in the handoff. Do not create an archive, manifest, cleanup report, or extra documentation just to record a finished cleanup unless requested or needed for recovery or reproducibility.

## Report

Lead with what stays and what can be simplified. Use a compact path/action/reason table when helpful. Separate verified duplicates from likely stale outputs, and distinguish proposed moves or deletions from completed ones. State what was validated and what remains unresolved. Do not claim a directory is safe to delete from its name or a failed reference search alone.

Briefly report the documentation reviewed and its coverage limits. For AGENTS.md and the handoff, state what changed or why no change was needed; note if either is absent or outside scope. Summarize other document corrections or consolidations and any unresolved inconsistencies.
