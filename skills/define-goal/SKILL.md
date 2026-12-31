---
name: define-goal
description: "Turn an intention into a measurable objective with evidence, scope and stopping conditions. Use for explicit goal setting, goal refinement, ゴール設計 or 完了条件の明確化. Skip routine work, general brainstorming, translations and experiment execution."
---

# Define Goal

<!-- Modified 2026-12-21 from https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/define-goal (Apache-2.0). Adapted triggers and goal registration for ChatGPT and Codex. Updated 2026-12-31 to reject empty validation. -->

## Overview

Shape the user's intent into an objective an agent can pursue honestly. Prefer measurable outcomes, explicit evidence, and bounded scope over activity descriptions.

This skill covers goal definition and goal-tool creation only. Do not create intermediate planning artifacts, durable snapshots, ledgers, decision logs, or resume files from this skill.

## Workflow

For high-cost or uncertain work, separate the desired outcome from its proxy. Name a likely false success and the smallest check that would expose it. If a key assumption is unsettled, propose a falsifiable pilot before full implementation. Use established priorities for trade-offs. Do not invent new constraints or run the pilot during goal drafting.

1. Confirm that goal definition is actually needed.
   - Use this skill when the user asks for `$define-goal`, asks to create or set a goal, asks for the goal tool, or wants help turning an intention into a clear objective.
   - If the user only asks for ordinary implementation work, do the work directly instead of forcing goal creation.

2. Restate the likely goal in concrete terms.
   A usable goal names:
   - the specific outcome that will be true
   - the main artifact, system, repo, environment, or user-facing behavior involved
   - how completion will be verified
   - what is in scope
   - what is out of scope when ambiguity would matter
   - the stop condition for asking the user instead of grinding

3. Make it quantitative when the domain supports it.
   Prefer numbers that represent real success, not decorative precision:
   - pass/fail validators: exact tests, checks, CI jobs, evals, commands, or acceptance criteria
   - quality thresholds: latency, error rate, cost, accuracy, recall, precision, coverage, flake rate, bundle size, memory, uptime, completion rate, or manual review criteria
   - artifact constraints: file paths, affected modules, allowed commands, output formats, target environments, deadlines, or maximum blast radius
   - evidence counts: number of reproduced failures, successful reruns, reviewed examples, migrated records, addressed comments, or verified cases

4. Repair weak goals before setting them.
   - Rewrite vague goals into measurable objectives when local context makes the rewrite safe.
   - Ask one concise clarification question when the missing detail changes the intended outcome or validation.
   - Reject pure activity goals such as "make progress," "keep investigating," "improve things," or "work on X" unless they are sharpened into a verifiable outcome.

5. Return the objective first, in the user's language. Include the evidence, pass criterion, bounds and stop condition in the objective. A draft or a request for criteria alone ends here. If another task is also requested, continue that task within its authorized scope. Leave broad requirements interviews to `grilling` and explicitly requested optimization runs to `astra-overnight` when available.

6. Register only on an explicit request to start, set or change an active goal. Discover the host's actual goal capabilities and follow their contracts.
   - Check the active goal with a supported reader (such as `get_goal`) or reliable thread state. Reuse a matching goal. Never silently replace a different one.
   - If no goal exists, use an available creation tool such as `create_goal`. Where only a combined setter such as `codex_goals.set_goal` is exposed, it may replace or resume a goal. Use it only if the thread is known to be clear or the user authorized that effect. Ask once if replacing a potentially active goal needs a decision. Do not assume missing read access means no goal exists.
   - Provide one concise objective. Include a token budget only if requested and supported. Verify the result through the tool response or a fresh read. If unsupported, unavailable or unconfirmed, give the usable objective and accurately describe registration status. Never simulate registration or retry an uncertain write blindly.

## Goal Quality Bar

Before registration, the objective should answer:

- What concrete thing will be true when this is done?
- What evidence will prove it?
- What quantitative or binary threshold defines success?
- What scope boundaries matter?
- What should cause the agent to stop and ask?

Good:

> Reduce checkout API p95 latency below 250 ms for the documented slow path by making the smallest safe server-side change, then verify with `npm run test:checkout` and the existing local latency benchmark showing p95 under 250 ms across 3 consecutive runs.

Good:

> Resolve the open review comments on PR 123 that request code changes, update only the affected auth files and tests, and verify with the targeted auth test command plus `gh pr view 123` showing no unresolved change-request threads.

Weak:

> Make checkout faster.

Weak:

> Keep investigating the PR comments.

## Quantification Heuristics

- For bugs, define success as reproduction first, fix second, and a failing-then-passing validator when possible.
- For tests, fix the required scope, revision, command and pass condition up front. Require evidence of actual execution. Zero collected tests, skipped required checks, stale output or a weakened benchmark cannot prove success.
- For performance, name the metric, target threshold, measurement method, and number of runs.
- For quality work, define an observable acceptance bar such as reviewed examples, lint/typecheck/test pass, or user-approved artifact.
- For research, define the decision the research must enable, the sources or systems in scope, and the evidence standard.
- For operations, define healthy state, monitoring window, failure threshold, and rollback or escalation trigger.

## Clarifying Questions

Ask only when a reasonable rewrite would risk pursuing the wrong outcome. Keep the question short and oriented around the missing validator or scope boundary.

Useful question shapes:

- "What metric should define success here: latency, cost, accuracy, or user-visible behavior?"
- "Which environment should I verify against: local, staging, or production?"
- "What is the minimum evidence you want before I mark this goal complete?"

When a metric is missing, use a verifiable binary criterion if it follows from the request. Label proposed thresholds as proposals. Ask only when a material choice is unresolved.
