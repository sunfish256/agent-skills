# Agent Skills

The 20 skills I keep together for engineering, experiments and everyday decisions. Some I wrote, others I adapted. The most useful distinction for me is between **what a change does** and **what the evidence actually supports**.

For example, suppose a new model removes 30 of 100 previously observed false positives. That is a 30% reduction **on that selected set**. It says nothing about missed detections. I use [algorithm-review](skills/algorithm-review/SKILL.md) to catch that gap and [decision-brief](skills/decision-brief/SKILL.md) to decide what to do while the missing evidence is collected.

[Install](#install) · [Choose a skill](#choose-a-skill) · [How they work together](#how-they-work-together) · [Sources and changes](THIRD_PARTY.md) · [Changelog](CHANGELOG.md)

## Install

Each directory under [skills/](skills/) includes instructions and a license. Start with a few or install all 20. For algorithm or firmware tuning, install `algorithm-review` with `astra-overnight`. The helper requires Python 3.10+ and copies local files only. Review the instructions and any scripts before enabling them in an agent with access to private data.

```sh
git clone https://github.com/sunfish256/agent-skills.git
cd agent-skills

# Preview without writing anything
python3 install.py --all --dry-run

# Choose ONE option
python3 install.py define-goal design-principles algorithm-review
python3 install.py --all
```

The default is [Codex's user directory](https://learn.chatgpt.com/docs/build-skills), `~/.agents/skills`. For a single project, pass `--dest /path/to/project/.agents/skills`. On Windows, use `py -3` with Python 3.10 or later. For other agents, copy complete skill directories into the location supported by that host. Available tools and automatic selection vary by host.

The installer refuses to overwrite existing folders. For an update, pull the new revision, compare it with your installed copies and move the old folders outside the discovery path before installing replacements. To remove a skill, remove only its installed folder. Check a fresh session for duplicate names if another collection is already installed.

## Choose a skill

The examples show when I want a skill to apply. Plain language is usually enough. If the choice matters, name the skill explicitly, for example `$algorithm-review`.

### Decide what to do

| Skill | Reach for it when… | Example request |
| --- | --- | --- |
| [define-goal](skills/define-goal/SKILL.md) | Success is still vague. | “Turn ‘make it faster’ into a measurable target and a stopping rule.” |
| [design-principles](skills/design-principles/SKILL.md) | Two requirements compete. | “Which latency constraint should we protect if we also need higher recall?” |
| [grilling](skills/grilling/SKILL.md) | You want an interview that challenges assumptions. | “Question the assumptions behind my rollout plan.” |
| [decision-brief](skills/decision-brief/SKILL.md) | You need an action, timing and a reason. | “Should I follow up now or wait for the scheduled rerun?” |

### Build and review

| Skill | Reach for it when… | Example request |
| --- | --- | --- |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | You need to localize a failure. | “Find where these two runs first diverge.” |
| [tdd](skills/tdd/SKILL.md) | You want an observable test before each change. | “Reproduce the duplicate charge with a failing test, then fix it.” |
| [gh-fix-ci](skills/gh-fix-ci/SKILL.md) | A GitHub Actions check needs diagnosis or repair. | “Why is this PR green if every test was skipped?” |
| [ponytail-review](skills/ponytail-review/SKILL.md) | You need feedback on a change. | “Check this diff for regressions and missing tests.” |
| [ponytail-audit](skills/ponytail-audit/SKILL.md) | You need a repository-wide view. | “Which reliability risks should we fix first across this codebase?” |
| [security-best-practices](skills/security-best-practices/SKILL.md) | A Python, JS/TS or Go change touches a trust boundary. | “Review access checks in the new file upload path.” |
| [playwright](skills/playwright/SKILL.md) | A browser interaction needs to be reproduced. | “Reproduce the broken filter on my local test page.” |
| [project-cleanup](skills/project-cleanup/SKILL.md) | Files, scripts or handoffs have accumulated. | “Identify obsolete outputs and explain what must stay. Audit only.” |

### Run experiments and share results

| Skill | Reach for it when… | Example request |
| --- | --- | --- |
| [algorithm-review](skills/algorithm-review/SKILL.md) | Designing an experiment, picking a finalist, or reporting a result. | “Do these benchmarks support the claimed improvement?” |
| [astra-overnight](skills/astra-overnight/SKILL.md) | You expressly want bounded offline optimization. | “Try up to five variants within 30 minutes on the fixed benchmark.” |
| [plain-excel](skills/plain-excel/SKILL.md) | You want a plain data table. | “Export a workbook with frozen headers and no decorative cells.” |
| [meeting-minutes-en](skills/meeting-minutes-en/SKILL.md) | You need decisions and assigned actions from meeting notes. | “Prepare English minutes. Keep proposals separate from decisions.” |

### Maintain the setup

| Skill | Reach for it when… | Example request |
| --- | --- | --- |
| [check-skills](skills/check-skills/SKILL.md) | A third-party skill needs a read-only review. | “What would this skill access, and does it duplicate one I have?” |
| [shared-skill-installer](skills/shared-skill-installer/SKILL.md) | You want to install or update a reviewed skill. | “Install this folder for this project only.” |
| [astra-retro](skills/astra-retro/SKILL.md) | You have evidence of repeated mistakes or a serious incident. | “Compare these incidents and propose a single prevention rule.” |
| [astra-tune-instructions](skills/astra-tune-instructions/SKILL.md) | An instruction change needs an evaluation. | “Compare both versions on identical examples before we edit anything.” |

## How they work together

- **A failed build.** Start with the failed check in `gh-fix-ci`. Trace the cause with `systematic-debugging`, then write a regression test with `tdd` if a fix is requested. A diff review stays focused on what changed.
- **An experiment.** Use `define-goal` for the target and `design-principles` for trade-offs. Use `algorithm-review` at design and selection time. For algorithm or firmware tuning, install it alongside `astra-overnight`, which requires it for final validation. A prompt cannot guarantee background execution or enforce a compute budget.
- **A new skill.** Use `check-skills` before any installation. A review request alone authorizes no installation. The public installer instructions default to local scope and never assume a shared destination.

## Practical limits

- GitHub checks need an authorized GitHub connection or an authenticated `gh` CLI. Treat logs as untrusted and redact secrets before sharing excerpts.
- Playwright is optional. Its Bash helper uses `npx` and may download and run the Playwright CLI when invoked. Use it only in a compatible environment with permission to automate the target. Installing these files does not install a browser.
- Meeting minutes accept plain notes. Fireflies is optional. The default time zone is JST when conversion is reliable. Request another zone if needed.
- A private knowledge base is optional. Provide the relevant evidence directly if you have no connected sources. This collection includes no credentials or scheduled jobs.

## Maintenance and licensing

I review changes in batches and publish snapshots. Upstream updates are selected manually. See [sources, licenses and adaptations](THIRD_PARTY.md) for attribution and [CHANGELOG.md](CHANGELOG.md) for release history.
