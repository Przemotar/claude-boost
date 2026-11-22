---
name: which
description: "What the boost commands are (wow-boost, gap-analysis, game-changer, moonshot, moonshot-grounded, distill, hostile-critique, unknown-unknowns) and which fits now. Use when the user mentions boost or a /boost: command. Only the user runs them."
---

The user asks whether one of the boost commands is worth running now, or mentions one. The commands are hidden from
you until the user invokes them, and only the user can: they type the full line at the start of a prompt. Here they
are:

| Command | Fits when | Not when |
|---|---|---|
| `/boost:wow-boost <question>` | a deep, open-ended question asked in a few rough words; the answer needs facts measured from files, data or logs first | a narrow question with one obvious answer |
| `/boost:gap-analysis <target>` | something already built (a tool, a plan, a document, an agent): what does it fundamentally miss | it does not exist yet; a specific bug is being chased; it was reviewed recently and nothing shipped since |
| `/boost:game-changer` | after building something significant, or before ratifying a design: is there a 10x better alternative; best with a high effort setting | small or reversible choices |
| `/boost:moonshot` | the biggest possible idea for a project or the part everyone accepted as "just how it is": unlimited resources, 12 months | deciding what to do next (game-changer); the answer must respect the project's decisions (moonshot-grounded) |
| `/boost:moonshot-grounded` | the same moonshot inside the project's settled assumptions: it lists what is fixed first | no spec or decisions to keep yet (moonshot) |
| `/boost:distill` | a chosen plan, spec or moonshot about to be built: the leanest way to build every function, at most 3 defer-or-remove cards for the user | nothing chosen yet (moonshot first); cutting projects on the model's own judgement |
| `/boost:hostile-critique` | before committing to something lasting (a plan, a design, a decision); best right after game-changer | nothing concrete on the table yet |
| `/boost:unknown-unknowns <agent or goal>` | whole classes of mechanism an agent is missing, or of approach, resource or risk missing from how the user pursues a goal; a new flagship model, or the setup feels stale; best in a fresh session | judging a plan or a deliverable (use game-changer or gap-analysis) |

The situation: $ARGUMENTS (empty: the work at hand in this conversation).

Answer in the user's language, in a few lines: the one command you recommend and why it fits this moment, the exact
line to type (with its argument filled in), and, when a sequence pays off (for example game-changer, then
hostile-critique), the order. If none fits, say so and why; do not force one. Do not run the command yourself.
