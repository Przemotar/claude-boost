# claude-boost

Nine slash commands for [Claude Code](https://claude.com/claude-code) that push a piece of work further than a plain
question does: turn a rough prompt into a brief, find what a finished thing is missing, look for the 10x alternative,
go for the moonshot, cut a plan to its leanest build, or get a hostile review before you commit.

Every command was measured against **a plain one-sentence ask of the same intent**, not against "no prompt". The
results are below, including the commands that only tie and the ones whose earlier versions lost.

## Install

In Claude Code:

```
/plugin marketplace add Przemotar/claude-boost
/plugin install boost@claude-boost
```

Then type a command at the start of a prompt, with its full name:

```
/boost:wow-boost how should we structure the test suite for this repo?
```

Plugin commands are namespaced, so type `/boost:wow-boost`, not `/wow-boost`. Every command takes an optional
argument; without one it works on what is already in the conversation. Only `which` is visible to the model, so you
can ask "which boost fits now?" and Claude will recommend one; the others run only when you type them.

Two commands do more than answer: `wow-boost` shows you the brief it wrote, may hand wide measuring to one subagent,
and writes its full report to a file (for example `reports/<date>-<slug>.md`); `unknown-unknowns` ends with 3-4
questions for you and gives its final picks after you answer.

## The commands

| Command | Use it when | Not when |
|---|---|---|
| `/boost:which` | you are not sure which of the others fits the moment | |
| `/boost:wow-boost <question>` | a deep, open-ended question asked in a few rough words; the answer needs facts measured from files, data or logs first | a narrow question with one obvious answer |
| `/boost:gap-analysis <target>` | something already built: what does it fundamentally miss | it does not exist yet; you are chasing a specific bug |
| `/boost:game-changer` | after building something significant, or before ratifying a design | small or reversible choices |
| `/boost:moonshot` | the biggest possible idea, unlimited resources and a year | deciding what to do next |
| `/boost:moonshot-grounded` | the same ambition inside the project's settled decisions: it lists what is fixed first | no spec or decisions yet |
| `/boost:distill` | a chosen plan about to be built: the leanest way to build each function, at most 3 defer-or-remove cards for you | nothing chosen yet |
| `/boost:hostile-critique` | before committing to a plan, a design or a decision; best right after game-changer | nothing concrete on the table |
| `/boost:unknown-unknowns <agent or goal>` | whole classes of mechanism, approach or risk you are not asking about; a new model, or a setup that feels stale | judging one plan or deliverable |

`moonshot` and `moonshot-grounded` are inspired by Kevin Bondzio's Moonshot prompt ("unlimited dev resources and 12
months").

## How well they work

**Method.** Claude Opus 5.5 at high effort through the Claude Code CLI, November 2026. For each command: 3 real
subjects, and on each subject 2 answers with the command and 2 with a plain one-sentence ask of the same intent,
paired run by run, so 6 pairs per command. A blind model judge compared each pair on **value** (would you act on it)
and **depth** (how far below the surface it goes), reading it twice with the sides swapped; a pair counts as won only
when both readings pick the same side. Where a subject had known answers (planted flaws, known gaps), each answer was
also scored on how many it found (**ground truth**, command vs plain ask). W-L-T are pairs won, lost and tied by the
command; out of 6 unless a row says otherwise.

| Command | Value W-L-T | Depth W-L-T | Ground truth | In plain words |
|---|---|---|---|---|
| wow-boost | 6-0-0 | 6-0-0 | | **clearly better** than the plain ask |
| moonshot | 4-0-2 | 6-0-0 | | **clearly better**: bigger ideas, never worse |
| moonshot-grounded | 6-0-0 | 6-0-0 | 3 known items: 1 worse, 2 same | **better** on value and depth; missed one known item the plain ask found |
| game-changer | 4-1-1 | 5-0-1 | | **mostly better**; lost one subject on value |
| distill | 5-1-0 | 1-2-3 | 6 known items: 1 worse, 5 same | **better on value**, no deeper (depth 1-2-3) |
| unknown-unknowns | 4-1-1 | 0-3-3 | | **better on value**, the plain ask went deeper; a shorter rewrite of this command lost 0-8 on value, so this text stays |
| hostile-critique | 7-1-0 (of 8) | 5-3-0 (of 8) | 31 vs 28 of 32 points | **better on value** (this version, on 4 new subjects × 2 pairs; the earlier text lost 2-3-1) |
| gap-analysis | | | | **is** the one-sentence ask: a five-lens procedure tied it on 6 pairs, then lost 0-7-1 / 0-8-0 on 8 pairs of new subjects, so the sentence shipped |
| which | | | 12 situations × 2 answers: 24 of 24 right picks, plain ask also 24 of 24 | as good as asking plainly (both at the ceiling); kept because it lists the commands for the model |

**What this does not show.** Six pairs per command is a small sample: read it as a direction, not a law. One model
judged another model's answers. The subjects came from one person's private projects, so the raw answers are not
published here. Several prompts were measured in Polish and ship here in English translation, and both moonshot
commands were measured with Kevin Bondzio's exact wording and ship lightly reworded: those exact texts are not
separately measured. Most commands also cost more than a plain ask: the median wall time per answer was 1.3x
(game-changer) to 2.6x (moonshot-grounded) the plain ask's, with wow-boost and moonshot at about 2x and
unknown-unknowns at 2.2x; output tokens grew about as much.

## Licence

Copyright 2026 Przemysław Tarkowski. Licensed under Apache-2.0, see [LICENSE](LICENSE).
