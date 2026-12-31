---
name: meeting-minutes-en
description: Create concise English meeting minutes from a transcript, notes, or a Fireflies meeting, covering decisions, actions, and open items.
---

# English meeting minutes

Return decision-and-action minutes in chat by default. Write a file when requested. A request for minutes does not authorize posting to another service or messaging participants.

## Sources and attribution

Use supplied notes or transcripts. For a Fireflies URL or ID, discover the available Fireflies transcript tool and retrieve that meeting. If unavailable, explain what source is missing; do not invent a transcript or depend on a specific legacy tool name.

Check speaker attribution when evidence or the user indicates a mix-up. Participant attendance alone does not prove that someone spoke or that labels were merged. Correct names and attribution only with supporting evidence or the user's correction; mark uncertain attribution instead of guessing an action owner.

## Output

Use this default shape, omitting no material decisions to meet an arbitrary item limit:

```markdown
**<Meeting title> (<date>, <start–end> JST)**

**Decisions**

1. <Agreed decision, including material figures, scope, and exclusions.>

**Action items**

| Owner | Item | Due |
|---|---|---|
| <Confirmed owner or Unassigned> | <Concrete next step> | <Agreed date/trigger or Not specified> |

Open: <Unresolved or deferred questions and known responsible people>.
```

Default to JST only when the source time zone permits a reliable conversion; otherwise state the known time and zone or that the zone is unspecified. Follow the user's requested time zone.

Keep language neutral and concise. Include discussion or rationale when it changes the meaning of a decision or action. Do not upgrade a proposal to a decision, infer deadlines, or hide uncertainty to sound definitive. Note a speaker correction briefly when it materially changes ownership.

For Japanese minutes, translate headings and content while preserving meaning. For requested full minutes, add relevant background and discussion and provide a Markdown file if no other format is specified.

Before delivering, reconcile decisions against unresolved items and check that actions, owners, dates, and attribution are supported or explicitly marked unknown.
