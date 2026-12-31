---
name: "gh-fix-ci"
description: "Use when a user asks to debug or fix failing GitHub PR checks that run in GitHub Actions; use `gh` to inspect checks and logs, summarize failure context and implement the fix directly when requested. A diagnosis or plan alone is read-only. Treat external providers (for example Buildkite) as out of scope and report only the details URL."
---


# GitHub PR checks

<!-- Modified 2026-12-31: scope, verification and diagnostic status handling. -->

## Overview

Inspect the failing GitHub Actions checks, identify the cause and verify any requested repair. An explicit request to fix the failure already authorizes the in-scope repair. Honor narrower instructions, including requests to review a plan first.

## Inputs

- `repo`: path inside the repo (default `.`)
- `pr`: PR number or URL (optional; defaults to current branch PR)
- An authenticated GitHub connector or authenticated `gh` access for the repo host

## Quick start

- `python "<path-to-skill>/scripts/inspect_pr_checks.py" --repo "." --pr "<number-or-url>"`
- Add `--json` if you want machine-friendly output for summarization.

## Workflow

1. Use the available authenticated GitHub integration for checks and logs. For the CLI route, verify `gh auth status`. If one route is unavailable, use the other before requesting help.
2. Resolve the PR.
   - Prefer the current branch PR: `gh pr view --json number,url`.
   - If the user provides a PR number or URL, use that directly.
3. Inspect failing checks (GitHub Actions only).
   - For the CLI route, run the bundled script (handles gh field drift and job-log fallbacks):
     - `python "<path-to-skill>/scripts/inspect_pr_checks.py" --repo "." --pr "<number-or-url>"`
     - Add `--json` for machine-friendly output.
   - Manual fallback:
     - `gh pr checks <pr> --json name,state,bucket,link,startedAt,completedAt,workflow`
       - If a field is rejected, rerun with the available fields reported by `gh`.
     - For each failing check, extract the run id from `detailsUrl` and run:
       - `gh run view <run_id> --json name,workflowName,conclusion,status,url,event,headBranch,headSha`
       - `gh run view <run_id> --log`
     - If the run log says it is still in progress, fetch job logs directly:
       - `gh api "/repos/<owner>/<repo>/actions/jobs/<job_id>/logs" > "<path>"`
4. Scope non-GitHub Actions checks.
   - If `detailsUrl` is not a GitHub Actions run, label it as external and only report the URL.
   - Do not attempt Buildkite or other providers; keep the workflow lean.
5. Summarize failures for the user.
   - Provide the failing check name, run URL (if any), and a concise log snippet.
   - Call out missing logs explicitly.
6. Match the requested scope.
   - For investigation, explanation or a proposed plan only, report the cause and suggested change without editing.
   - If a fix was requested, proceed with the smallest justified change and relevant regression coverage. Ask only about unresolved consequential decisions or additional permissions. Keep publishing, merging, deployment and unrelated changes outside the scope unless authorized.
7. Verify the repair.
   - Do not make a check green by skipping it, narrowing required coverage, changing the expected result or ignoring exit codes. Treat a legitimate contract change separately. Confirm required jobs ran and the expected tests actually executed on the proposed revision. Empty, all-skipped or incomplete evidence is unverified. Run the relevant tests and check the resulting diff. Check CI for the exact revision when available. Distinguish local results, pending or stale checks and confirmed remote success. Report any remaining failures and verification gaps.

## Bundled Resources

### scripts/inspect_pr_checks.py

Fetch failing PR checks, pull GitHub Actions logs, and extract a failure snippet. This diagnostic is not a merge gate. Exit 1 indicates failure or an error, 2 indicates incomplete or ambiguous checks, and 0 indicates observed successful statuses only. Always verify required scope, revision and actual test execution separately.

Usage examples:
- `python "<path-to-skill>/scripts/inspect_pr_checks.py" --repo "." --pr "123"`
- `python "<path-to-skill>/scripts/inspect_pr_checks.py" --repo "." --pr "https://github.com/org/repo/pull/123" --json`
- `python "<path-to-skill>/scripts/inspect_pr_checks.py" --repo "." --max-lines 200 --context 40`
