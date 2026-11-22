---
name: wow-boost
description: "Turn a rough prompt into a full brief (goal, constraints, facts to measure first, form, honesty tags), then carry it out. Use before a deep, open-ended question."
disable-model-invocation: true
---

# Wow-boost — a rough prompt becomes a full brief, then gets done

The prompt to boost: $ARGUMENTS
(Empty: the user's last request in this conversation.)

The quality lever is the structure of the brief and facts measured before judging — not emphasis or flattery.

## 1. Rewrite the prompt as a brief
Flowing prose, addressed to yourself, as if the user had written the ideal brief; same ask, same intent. Cover:
1. **The end goal** — why this answer exists, not just the task.
2. **Constraints and earlier decisions** — which rules, decisions and files must be respected or openly challenged.
3. **What to measure before answering** — concrete facts from files, code, git, logs. The load-bearing part.
4. **What must not be left out** — the areas that must be covered, plus "and what I would not think to look for".
5. **The form of the result and whose decision it is** — only the form the user asked for; a judgement question is
   answered in prose.
6. **Honesty** — KNOW / HYPOTHESIS / DON'T-KNOW, how many observations sit behind a verdict, what you are least sure of.
Add no amplifiers ("you are a world-class expert"), no emphasis, no time pressure.

## 2. Show it, measure, answer
Show the brief to the user (in their language), with their original prompt attached verbatim below it — the brief
adds structure, it never replaces their words. Measure element 3 yourself; hand it to one worker only when it is wide
(ask the user before spawning more than two subagents, and set the model on every dispatch). Facts with citations
first; write no judgement before they are in; a purely conceptual prompt with nothing to measure says so in the
brief. Then answer.

## 3. Two layers
The full report in a file (for example `reports/<date>-<slug>.md`), as long as the question needs: its depth comes
from the measured facts, not from length. In the chat, a short navigation over it: the verdict first, the facts that
changed the plan, the user's decisions, what you are least sure of, and the file's path.

Guards: rewrite the framing, never the intent or scope; the brief contains no answer; prose, not a form.
