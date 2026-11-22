---
name: unknown-unknowns
description: "Six angles on the whole classes of mechanism an agent is missing, or of approach, resource or risk missing from how a goal is pursued (expert gap, inverted pre-mortem, clean room, unasked questions, unused capabilities or resources, questions for the user), then the top 5. Use when a new flagship model ships, the harness feels stale, or a goal needs this."
disable-model-invocation: true
---

When: the first week of a new flagship model (once per agent), or when the agent's setup feels stale; best in a fresh
session. The agent or goal: $ARGUMENTS (empty: this project's agent).

Fill the three slots below before answering: MY GOAL from the user's words in this conversation or the project's
instructions; CONTEXT by reading the agent's instructions, its map of the system and real usage data (git log,
session notes, logs); PLATFORM FACTS from the Claude Code version you run on. A slot you cannot fill: ask the user in one
question, then go on. Answer in the user's language.

**Goal mode.** When the argument is a goal (a career, a product, a business, a habit), not an agent or a harness, change
the prompt below in these places and leave the rest as it is:
- the framing line becomes "the things I don't know how to ask about: whole classes of approach, resource or risk missing from how I pursue this goal";
- the goal slot reads "MY GOAL" (not "with this agent"); CONTEXT = the user's own words, decisions and real activity data on the goal; drop PLATFORM FACTS;
- section 1 asks what someone who has reached this kind of goal would have in place;
- section 5 becomes "Unused resources and options": people they know, programmes, money, events, channels, tools and apps they already have, each with a use case for the goal; platform features only where they serve the goal.

I want the things I don't know how to ask about: whole classes of mechanism this agent is missing, not improvements to what it already has.

MY GOAL with this agent: <the goal, e.g. "the agent runs my project so that I only ratify decisions">
CONTEXT: <the agent's instructions, its system map, real usage data; the harder the evidence, the better>
PLATFORM FACTS: <the current Claude Code feature list (subagents, hooks, skills, routines, worktrees, plan mode, MCP, …) with its version; blank = use your own knowledge and say it may be older than the version you run on>

Write six sections, each with its own findings, and label every finding KNOW or HYPOTHESIS:

1. Expert gap. As someone who has built the best systems of this kind: which classes of mechanism are absent here, why their absence is invisible today, and when it will hurt.
2. Inverted pre-mortem. A year from now the agent works yet has not delivered the goal. What was the fundamental architectural flaw, and by what mechanism did it fail?
3. Clean room from the goal. Ignoring my system, the minimal system that delivers the goal; then, against my actual state: what is dead weight, what is missing, what sits in the wrong place.
4. Questions I am not asking. The 20 questions I should be asking about this agent, sorted by the value of the answer for the goal; answer the top 5.
5. Unused platform capabilities. Everything in PLATFORM FACTS this setup does not use, each with a use case for my goal; skip what is already wired.
6. Questions for me. 3-4 questions whose answers would most change your top 5. I answer in the next turn; then give the 3 breakthroughs, each with a test for how I'll know in 2 weeks that it works.

Then a synthesis: every finding across sections ranked by leverage per effort for the goal. The top 5 each get a one-paragraph mechanism sketch, the first concrete build step, and the evidence that would kill the idea. Mark findings that showed up in more than one section, but treat that as a weak signal: all sections come from the same model reading the same context, so agreement between them is not independent confirmation.
