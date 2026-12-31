---
name: astra-retro
description: Review recurring agent mistakes using supplied incidents or authorized records or review a serious first incident manually or investigate two verified occurrences of a similar agent mistake and propose one targeted prevention rule only if needed. Never install a rule without approval.
---

# Retrospective after a repeated mistake

## Evidence and optional knowledge sources

Start with evidence supplied by the user. If an authorized knowledge base is available, consult only relevant records within the same domain. Use stable incident IDs, source locators, time, expected vs observed behavior and cause. Verify original evidence before counting. Never treat a summary, mirrored packet, retry, quotation, test or changed preference as another incident. Never copy private records into a repository. If inaccessible, report missing evidence without claiming recurrence.

For scheduled runs, return a proposal only to the authorized caller. Do not write KB records yourself, change rules or send messages. Suppress already reported pairs and previous pending proposals for the same cause unless materially new evidence changes the remedy. A manual review may revisit a prior proposal on request.

## Diagnose before editing

For a manually requested first review of a verified severe incident (e.g. unintended disclosure or irreversible loss), label it a single incident, not a pattern. Explain impact and offer a minimal containment proposal and an anonymized regression case with a legitimate counterexample. No edits, new records or sends. This exception does not change the scheduled two-incident threshold.


1. Verify two distinct occurrences using authorized source records. Cite one concise, redacted evidence line per incident including expected and observed behavior. Repeated descriptions of one event do not count. If fewer than two or causes differ, stop without editing.
2. Identify the shared cause. Check effective instructions, overrides, scope and whether the agent could access the required context or tools. Distinguish a missing or ambiguous rule from failure to follow a clear rule.
3. For a clear existing rule, do not add or rephrase a duplicate. Explain why it was missed. Recommend a targeted test, hook, configuration fix or enforcement step if useful. Do not implement those changes here. For tool failures or genuinely missing data, address the cause in the report.
4. Only for a real instruction gap, propose one concrete line that prevents both incidents. Sharpen an ambiguous existing line in place. Use the narrowest relevant AGENTS.md or the responsible SKILL.md for a skill-specific defect. Verify the active version and ownership first. If unavailable, provide a tentative remedy only, with no invented diff. Check configured instruction size and precedence. If it would be truncated, report that first. Keep private incident details out of shared rules.
5. Propose a reusable synthetic case with expected behavior and a negative control. Dry-run both incidents plus one legitimate counterexample. Show expected behavior and a unified diff in the response. If a line cannot prevent both failures without blocking legitimate work, explain why and leave files unchanged.
6. Wait for explicit approval of this exact diff before any write, including backups. In unattended mode report only. After approval verify original content is unchanged, preserve a recoverable snapshot, apply just the approved line, re-read and check the diff. If stale, propose again. No unrelated edits, commits or publication.

Adapted from https://github.com/51bodila/101-percent-of-astra-6.3/tree/9a169a78d07850f09da5a276dd472f3ea27cb02a/skills/astra-retro (MIT, see LICENSE).
