---
name: grilling
description: Stress-test a plan, decision or idea through a focused interview when the user asks for grilling, assumption testing or a challenge to their reasoning. Skip routine advice, translations, implementation and code review unless an interview is requested.
---

Focus on choices that change the outcome. Treat resolved or delegated routine choices as settled. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Find facts from available evidence yourself. Use a delegate only if permitted and useful. For a consequential assumption, look for contrary evidence and suggest the smallest test that could disprove it. Ask only about material unknowns or decisions the user needs to make.

When no material questions remain, summarize decisions, assumptions and the next test. An interview alone authorizes no implementation. If work was already requested, continue within that scope without asking again unless an important decision is still open.
